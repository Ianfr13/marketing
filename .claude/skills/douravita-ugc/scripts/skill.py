"""
UGC Video Pipeline — Orquestrador Principal (entry point + CLI).

Stack canônica: Lumalabs ``uni-1-max`` (imagens, etapas 3 e 5) + Wavespeed
Seedance 2.0 i2v (clips com áudio sincronizado, etapa 6) + catbox.moe
(hosting público, Decisão 6) + ffmpeg + Whisper (montagem + SRT).

Este módulo orquestra as 9 etapas do pipeline em ordem sequencial, com
suporte a:

- ``--resume``: retoma a partir de ``last_completed_step`` salvo em disco.
- ``--only-character`` / ``--only-boards``: corta o pipeline cedo pra
  calibração (gera só personagem ou só personagem+boards).
- ``MOCK_MODE``: env var ``MOCK_MODE=true`` substitui APIs reais por mocks
  (zero crédito gasto). Útil pra desenvolver/debugar a lógica.

Spec completa: ``references/orchestrator-spec.md`` (1020L).
Decisões canônicas: ``references/specs/decisions.md`` (em particular
Decisão 1 — arc role atoms, Decisão 2 — ``assign_arc_roles`` determinístico).

Uso típico (Wave B — briefing-driven)::

    # Real (consome créditos):
    python -m scripts.skill --briefing briefing.yaml

    # Mock (sem gastar):
    MOCK_MODE=true python -m scripts.skill --briefing briefing.yaml

    # Resume:
    python -m scripts.skill --resume --state pipeline_state.json

    # Calibração — só personagem:
    python -m scripts.skill --briefing briefing.yaml --only-character

A CLI antiga (`--target`/`--product`/`--duration`/`--brief` como
campos primários) foi substituída pelo `briefing.yaml`. Os flags
`--product`/`--duration`/`--brief` permanecem como **deprecated overrides**
para calibração rápida em `--only-character` sem briefing — emitem warning
e devem desaparecer numa próxima major. `--target` foi removida sem
warning (era v1 interna, nunca documentada externamente).

Exit codes:
    0    sucesso (ou ``--only-*`` cortou cedo).
    1    erro genérico não classificado.
    2    NSFWError — provider rejeitou conteúdo após todos os tiers.
    3    APIError — erro de API não-NSFW (5xx persistente, payload inválido).
    4    PollTimeoutError — job não terminou antes do ``JOB_TIMEOUT``.
    5    MissingSecretError — secret obrigatório ausente fora de MOCK_MODE.
    6    BriefingError — briefing.yaml inválido (schema/asset/range).
    7    BandCoverageError — Etapa 5 abortou (band_coverage=enforce sem TIGHT+MID+WIDE).
    130  KeyboardInterrupt (use ``--resume`` pra continuar).
"""

from __future__ import annotations

import argparse
import logging
import os
import sys
from pathlib import Path

# Importações suportam tanto execução como módulo (``python -m scripts.skill``)
# quanto execução direta (``python scripts/skill.py``).
if __package__ in (None, ""):
    # Direct script execution: assegura que o parent de ``scripts/`` está em
    # sys.path e usa imports absolutos a partir de ``scripts``.
    _HERE = Path(__file__).resolve().parent
    if str(_HERE.parent) not in sys.path:
        sys.path.insert(0, str(_HERE.parent))
    from scripts.config import MissingSecretError, load_config  # type: ignore[no-redef]
    from scripts.state import PipelineState  # type: ignore[no-redef]
    from scripts.api import APIError, NSFWError, PollTimeoutError  # type: ignore[no-redef]
    from scripts.progress import emit as progress_emit  # type: ignore[no-redef]
    from scripts import briefing as briefing_mod  # type: ignore[no-redef]
    from scripts import camera_table  # type: ignore[no-redef]
    from scripts.steps import (  # type: ignore[no-redef]
        boards,
        character,
        clips,
        monologue,
        montage,
        product,
    )
else:
    from .config import MissingSecretError, load_config
    from .state import PipelineState
    from .api import APIError, NSFWError, PollTimeoutError
    from .progress import emit as progress_emit
    from . import briefing as briefing_mod
    from . import camera_table
    from .steps import boards, character, clips, monologue, montage, product

logger = logging.getLogger("ugc.skill")

# Re-exports so tests can `from scripts.skill import BriefingError, validate_briefing`
BriefingError = briefing_mod.BriefingError
validate_briefing = briefing_mod.validate_briefing


# ---------------------------------------------------------------------------
# Pipeline math — calculate_pipeline + assign_arc_roles
# ---------------------------------------------------------------------------


def assign_arc_roles(n: int) -> list[str]:
    """Mapeia ``N`` boards → lista de ``arc_role`` atoms (Decisão 2).

    Determinístico, sem chamada LLM. Os 5 schemas canônicos:

    - ``N == 1`` → ``["FULL_ARC"]``
    - ``N == 2`` → ``["HOOK+SETUP", "APPLY+CLOSER"]``
    - ``N == 3`` → ``["HOOK", "MAIN", "CLOSER"]``
    - ``N == 4`` → ``["HOOK", "REVEAL", "APPLY", "CLOSER"]``
    - ``N >= 5`` → ``["HOOK"] + ["MAIN"]*(N-2) + ["CLOSER"]`` com o
      ``MAIN`` do meio (``len(middle) // 2``) substituído por ``REVEAL``
      quando ``len(middle) >= 2`` (i.e. ``N >= 5``).

    Raises:
        ValueError: ``n < 1``.
    """
    if n < 1:
        raise ValueError(f"assign_arc_roles: n deve ser >= 1, recebeu {n}")
    if n == 1:
        return ["FULL_ARC"]
    if n == 2:
        return ["HOOK+SETUP", "APPLY+CLOSER"]
    if n == 3:
        return ["HOOK", "MAIN", "CLOSER"]
    if n == 4:
        return ["HOOK", "REVEAL", "APPLY", "CLOSER"]
    # N >= 5
    middle: list[str] = ["MAIN"] * (n - 2)
    if len(middle) >= 2:
        middle[len(middle) // 2] = "REVEAL"
    return ["HOOK"] + middle + ["CLOSER"]


def calculate_pipeline(duration: int) -> tuple[int, list[str]]:
    """Calcula ``(n_boards, arc_roles)`` a partir de ``duration`` em segundos.

    Convenção v3 (2026-05-19): ``n_boards = max(1, round(duration / 8))``.
    Cada board vira 1 clip de ~8s (default). Durações < 8s ainda geram
    1 board ``FULL_ARC`` (Seedance aceita 5-15s).

    Em v1/v2 a divisão era por 15s — substituído pra 8s porque clips longos
    estouravam o budget de lip-sync (Seedance improvisava/repetia palavras)
    e o slot2 MACRO TRIPOD do meio virava "imagem solta". Custo total não
    muda — Wavespeed cobra por segundo.

    Raises:
        ValueError: ``duration <= 0``.
    """
    if duration <= 0:
        raise ValueError(f"calculate_pipeline: duration invalida ({duration})")
    # round() arredonda 0.5 pra par; pra duração 12s queremos 2 boards (não 1),
    # então usamos (duration + 4) // 8 = teto com epsilon.
    n_boards = max(1, (duration + 4) // 8)
    arc_roles = assign_arc_roles(n_boards)
    return n_boards, arc_roles


# ---------------------------------------------------------------------------
# Helpers de fluxo (resume logic)
# ---------------------------------------------------------------------------


# Sequência canônica de steps salvos em ``last_completed_step``.
# Ordem espelha as 9 etapas executáveis. ``upload`` é o nome usado pelo
# steps/product.run() (mark_step("upload")) — ver scripts/steps/product.py.
# Os nomes "briefing" e "band_coverage" são marcos persistidos por
# `state.set_briefing()` e `state.set_bands_distribution()` (etapas 0 e 5).
# Ver references/specs/pipeline-flow.md §"Estados de retomada" para a
# tabela canônica de step names ↔ etapa numerada.
_STEP_ORDER: tuple[str, ...] = (
    "briefing",       # após etapa 0 (load_briefing → state.set_briefing)
    "upload",         # após etapa 2 (steps.product)
    "plan",           # dynamic path: após Call 1 PLAN (UGC_DYNAMIC_PROMPTS=true)
    "character",      # após etapa 3 (steps.character / run_dynamic)
    "monologue",      # após etapa 4 (steps.monologue)
    "band_coverage",  # após etapa 5 (camera_table.validate_band_coverage)
    "boards",         # após etapa 5/6 (steps.boards / run_dynamic)
    "clips",          # após etapa 6/7 (steps.clips / run_dynamic)
    "download",       # após etapa 7/8 (steps.montage.run_download)
    "montage",        # após etapa 8/9 (steps.montage.run_montage)
    "srt",            # após etapa 9 (steps.montage.run_srt)
)


def _step_index(name: str | None) -> int:
    """Retorna o índice de ``name`` em ``_STEP_ORDER`` ou ``-1`` para None /
    desconhecido. ``-1`` significa "nada concluído ainda"."""
    if name is None:
        return -1
    try:
        return _STEP_ORDER.index(name)
    except ValueError:
        return -1


def _should_run(state: PipelineState, target_step: str) -> bool:
    """Decide se a etapa ``target_step`` precisa rodar.

    Roda se o último step concluído estiver **antes** do target na sequência.
    Assim ``--resume`` automaticamente pula tudo que já foi feito e continua
    do próximo passo pendente.
    """
    last = state.state.get("last_completed_step")
    return _step_index(last) < _step_index(target_step)


def _print_banner_if_mock(mock_mode: bool) -> None:
    """Imprime banner ``MOCK MODE ACTIVE`` quando aplicável (stderr)."""
    if mock_mode:
        sys.stderr.write(
            "\n  MOCK MODE ACTIVE -- no credits consumed (provider calls mocked)\n\n"
        )
        sys.stderr.flush()


def _print_final_cost(state: PipelineState, mock_mode: bool) -> None:
    """Imprime resumo final de custo a partir do state (stderr)."""
    total = state.total_cost_usd()
    suffix = "  (MOCK MODE -- no real charges)" if mock_mode else ""
    sys.stderr.write(f"\nCusto total acumulado: ${total}{suffix}\n")
    sys.stderr.flush()


# ---------------------------------------------------------------------------
# Pipeline core
# ---------------------------------------------------------------------------


def run_pipeline(
    briefing_path: Path,
    state_path: Path,
    output_dir: Path,
    only_character: bool,
    only_boards: bool,
    person_path: Path | None = None,
    monologue_file: Path | None = None,
) -> int:
    """Executa o pipeline UGC completo (Wave B — briefing-driven).

    Args:
        briefing_path: caminho do `briefing.yaml` (schema canônico em
            references/specs/briefing-schema.yaml). Carregado e validado
            ANTES de qualquer step (Etapa 0).
        state_path: caminho do ``pipeline_state.json`` (cria se não existe).
        output_dir: diretório onde gravar PNGs/MP4s/SRT.
        only_character: para após gerar o personagem.
        only_boards: para após gerar os boards (sem clips).
        person_path: opcional — foto já pronta da pessoa (bypass do char gen).
        monologue_file: opcional — path para JSON de chunks já escritos. Quando
            fornecido, é injetado em ``state.monologue`` (com ``validated=True``)
            antes da etapa 4, que vê os chunks pré-populados e pula a chamada
            LLM. Útil pra runs script-based fora do Claude Code, ou pra testar
            monólogos customizados sem rodar o writer LLM.

    Returns:
        Exit code (0 = sucesso ou corte ``--only-*``).

    Raises:
        briefing_mod.BriefingError: schema inválido na Etapa 0.
        camera_table.BandCoverageError: cobertura ruim na Etapa 5 com
            band_coverage=enforce.
    """
    cfg = load_config()
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # ─────────────────────────────────────────────────────────────
    # ETAPA 0: Briefing load + validate (ANTES de tudo).
    # ─────────────────────────────────────────────────────────────
    # Em MOCK_MODE pulamos o check 0.2 (asset existe) — útil pra smoke
    # tests com briefing apontando pra imagem fictícia.
    briefing = briefing_mod.load_briefing(briefing_path, mock_mode=cfg.mock_mode)
    logger.info(
        "[ 0/9 ] Briefing OK: slug=%s duration_s=%d produto=%s",
        briefing["slug"],
        briefing["video"]["duration_s"],
        briefing["produto"]["nome"],
    )

    # Extrai os campos derivados do briefing — passam pelos steps (monologue
    # ainda recebe brief/language como args explícitos por compat).
    duration = int(briefing["video"]["duration_s"])
    brief = briefing["video"]["brief"]
    language = briefing["video"]["language"]
    product_path = Path(briefing["produto"]["imagem"])

    # State: load se existe (resume implícito), senão cria fresh.
    state_path = Path(state_path)
    if state_path.exists():
        state = PipelineState.load(state_path)
        logger.info("Retomando state existente: %s", state_path)
    else:
        state = PipelineState.new(state_path)

    # Persiste o briefing integral no state (Etapa 0 — fundação imutável).
    state.set_briefing(briefing)

    # Persistir args do CLI no state pra que ``--resume`` consiga reconstruir
    # contexto numa sessão futura sem depender de o usuário lembrar.
    state.state["pipeline_args"] = {
        "briefing_path": str(briefing_path),
        "person_path": str(person_path) if person_path else None,
    }
    state.save()

    # Pre-injection de monólogo via --monologue-file (Fix 4b). JSON precisa ser
    # um array de chunks no shape esperado pelo validador (board_id, arc_role,
    # dialogue_pt_br, tone, estimated_seconds). Marcado ``validated=True``
    # após passar pelo ``validate_monologue`` — etapa 4 pula o LLM call.
    if monologue_file is not None:
        import json
        mono_path = Path(monologue_file)
        if not mono_path.exists():
            raise FileNotFoundError(f"--monologue-file nao existe: {mono_path}")
        try:
            chunks = json.loads(mono_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValueError(f"--monologue-file invalido (JSON parse): {exc}") from exc
        if not isinstance(chunks, list) or not chunks:
            raise ValueError(
                f"--monologue-file deve conter array nao-vazio (recebeu: {type(chunks).__name__})"
            )
        # Pre-injection: o ficheiro É a fonte de verdade dos arc_roles (não há
        # orquestrador a montante). Extraímos arc_roles dos próprios chunks
        # pra satisfazer a nova assinatura (keyword-only obrigatório) — Check 8
        # passa trivially porque arc_roles[i] == chunks[i].arc_role by construction.
        injected_arc_roles = [
            c.get("arc_role") if isinstance(c, dict) else None for c in chunks
        ]
        passed, violations = monologue.validate_monologue(
            chunks, arc_roles=injected_arc_roles
        )
        if not passed:
            raise ValueError(
                f"--monologue-file falhou validate_monologue: {len(violations)} violation(s): {violations}"
            )
        state.set_monologue(chunks=chunks, validated=True)
        # set_monologue auto-marca step="monologue" — sobrescreve pra None pra
        # forçar etapas 2+3 a rodarem (state inicial). monologue.run detecta
        # chunks já populados+validated e skipa LLM call (pre-injection mode).
        state.state["last_completed_step"] = None
        state.save()
        logger.info(
            "Monologo pre-injetado via --monologue-file: %d chunks validados (etapas 2-3 rodam normal)",
            len(chunks),
        )

    n_boards, arc_roles = calculate_pipeline(duration)
    logger.info(
        "Pipeline planejado: duration=%ds n_boards=%d arc_roles=%s language=%s",
        duration,
        n_boards,
        arc_roles,
        language,
    )

    # ─────────────────────────────────────────────────────────────
    # ETAPA 1: Budget guard (sketch — wiring real do external_guard
    # fica para iteração futura; aqui só log estimado).
    # ─────────────────────────────────────────────────────────────
    if cfg.mock_mode:
        logger.info("[ 1/9 ] Budget guard: skipped (MOCK_MODE)")
        progress_emit(state_path, "pipeline", "start", duration=duration, n_boards=n_boards, arc_roles=arc_roles)
    else:
        est_luma = 0.10 + (0.115 * n_boards)
        # Wavespeed: $0.216/s × ~8s por clip (v3) = $1.73/clip; total ~ duration_s × 0.216.
        est_wavespeed = round(duration * 0.216, 2)
        logger.info(
            "[ 1/9 ] Budget estimate: Luma ~$%.2f + Wavespeed ~$%.2f = ~$%.2f",
            est_luma,
            est_wavespeed,
            est_luma + est_wavespeed,
        )

    # ─────────────────────────────────────────────────────────────
    # ETAPA 2: Upload do produto -> catbox
    # ─────────────────────────────────────────────────────────────
    if _should_run(state, "upload"):
        logger.info("[ 2/9 ] Hospedando produto em URL publica")
        product.run(state, Path(product_path))
    else:
        logger.info("[ 2/9 ] Produto ja hospedado -- pulando")

    # ─────────────────────────────────────────────────────────────
    # ETAPA 3: Personagem (Luma ou foto fornecida)
    # ─────────────────────────────────────────────────────────────
    if cfg.ugc_dynamic_prompts:
        # ── NEW PATH: LLM-as-orchestrator (UGC_DYNAMIC_PROMPTS=true) ──────
        # Call 1 — PLAN
        if _should_run(state, "character"):
            if __package__ in (None, ""):
                from scripts.steps.plan import generate_plan  # type: ignore[no-redef]
                from scripts.steps.character_prompt import generate_character_prompt  # type: ignore[no-redef]
                from scripts.steps.visual_prompts import generate_visual_prompts  # type: ignore[no-redef]
            else:
                from .steps.plan import generate_plan  # type: ignore[no-redef]
                from .steps.character_prompt import generate_character_prompt  # type: ignore[no-redef]
                from .steps.visual_prompts import generate_visual_prompts  # type: ignore[no-redef]

            logger.info("[ D1 ] UGC_DYNAMIC_PROMPTS=true — Call 1: PLAN")
            plan = generate_plan(briefing)
            state.set_plan(plan)
            state.mark_step("plan")
            logger.info("[ D1 ] PLAN ok — n_clips=%d", plan["n_clips"])

            # Call 2 — CHARACTER PROMPT
            logger.info("[ D2 ] Call 2: CHARACTER PROMPT")
            char_prompt = generate_character_prompt(briefing)
            state.set_character_prompt(char_prompt)
            logger.info("[ D2 ] CHARACTER PROMPT ok (%d chars)", len(char_prompt))

            # Etapa 3: personagem via prompt dinâmico (ou bypass se foto fornecida).
            logger.info("[ 3/9 ] Gerando personagem (dynamic prompt)")
            if person_path is not None:
                # Foto fornecida: bypass de geração, igual ao legacy.
                character.run(state, person_path=person_path, output_dir=output_dir)
            else:
                character.run_dynamic(state, cfg, character_prompt=char_prompt, output_dir=output_dir)
        else:
            logger.info("[ 3/9 ] Personagem ja registrada -- pulando (dynamic path)")

    else:
        # ── LEGACY PATH (UGC_DYNAMIC_PROMPTS=false) ───────────────────────
        if _should_run(state, "character"):
            logger.info("[ 3/9 ] Gerando personagem")
            character.run(
                state,
                person_path=person_path,
                output_dir=output_dir,
            )
        else:
            logger.info("[ 3/9 ] Personagem ja registrada -- pulando")

    if only_character:
        logger.info("--only-character: parando apos etapa 3.")
        _print_final_cost(state, cfg.mock_mode)
        return 0

    # ─────────────────────────────────────────────────────────────
    # ETAPA 4: Monólogo (LLM)
    # ─────────────────────────────────────────────────────────────
    if cfg.ugc_dynamic_prompts:
        # Em modo dynamic, o PLAN da Call 1 (D1) já contém os chunks com
        # dialogue_pt_br, arc_role, tone, etc. Hidrata state.monologue a
        # partir do plan pra Etapa 5 (band coverage) + steps downstream que
        # ainda leem state.state["monologue"]["chunks"].
        plan_dict = state.state.get("plan") or {}
        plan_chunks = plan_dict.get("chunks") or []
        if not plan_chunks:
            raise RuntimeError("plan vazio em state — Call 1 PLAN não rodou?")
        # Persiste como se monologue.run tivesse rodado.
        if not isinstance(state.state.get("monologue"), dict):
            state.state["monologue"] = {}
        state.state["monologue"]["chunks"] = plan_chunks
        state.state["monologue"]["validated"] = True
        state.mark_step("monologue")
        state.save()
        logger.info("[ 4/9 ] Monologo hidratado do plan (dynamic) — %d chunks", len(plan_chunks))
    elif _should_run(state, "monologue"):
        logger.info("[ 4/9 ] Escrevendo monologo")
        # Wave B: `target` foi removido — monologue.run recebe brief
        # (e product_name/product_benefit derivados do briefing.produto).
        produto_nome = briefing["produto"]["nome"]
        monologue.run(
            state,
            brief=brief,
            target=brief,  # Compat: monologue.run ainda exige target — usa brief
            product_name=produto_nome,
            product_benefit=brief,
            n_boards=n_boards,
            arc_roles=arc_roles,
            language=language,
        )
    else:
        logger.info("[ 4/9 ] Monologo ja escrito -- pulando")

    # Recupera chunks do state (usado em etapas 5/6/7).
    monologue_data = state.state.get("monologue") or {}
    monologue_chunks = monologue_data.get("chunks") or []

    # ─────────────────────────────────────────────────────────────
    # ETAPA 5: Band coverage check (NOVO — Wave B / Decisão 10)
    # ─────────────────────────────────────────────────────────────
    # Roda DEPOIS do monólogo (precisa de arc_roles dos chunks) e ANTES
    # dos boards (aborta antes de queimar crédito Luma). Modo do briefing:
    # enforce|warn|off. Persiste distribuição no state.
    if state.get_bands_distribution() is None:
        chunks_for_bands = monologue_chunks
        arc_roles_for_bands = [c["arc_role"] for c in chunks_for_bands]
        mode = briefing["camera_strategy"]["band_coverage"]
        logger.info(
            "[ 5/9 ] Band coverage check (mode=%s, N=%d)",
            mode,
            len(arc_roles_for_bands),
        )
        # validate_band_coverage levanta BandCoverageError em enforce;
        # captura no `main()` mapeia pra exit code 7.
        result = camera_table.validate_band_coverage(arc_roles_for_bands, mode)
        state.set_bands_distribution(result)
        progress_emit(state_path, "band_coverage", "ok", **result.get("distribution", {}))
    else:
        logger.info("[ 5/9 ] Band coverage ja validado -- pulando")

    # ─────────────────────────────────────────────────────────────
    # ETAPA 6: Boards
    # ─────────────────────────────────────────────────────────────
    if cfg.ugc_dynamic_prompts:
        # ── NEW PATH: boards/clips a partir dos visual_prompts da Call 3 ──
        if _should_run(state, "boards"):
            # Call 3 — VISUAL PROMPTS (precisa de character_url + product_url).
            if __package__ in (None, ""):
                from scripts.steps.visual_prompts import generate_visual_prompts  # type: ignore[no-redef]
            else:
                from .steps.visual_prompts import generate_visual_prompts  # type: ignore[no-redef]

            # Recupera plan do state (persistido na etapa D1).
            _plan = state.state.get("plan")
            if _plan is None:
                # Fallback: state foi carregado de um resume parcial sem plan —
                # re-gera. Raro mas possível se etapa 3 rodou mas state foi
                # corrompido.
                logger.warning("[ D3 ] plan ausente no state — re-gerando Call 1")
                if __package__ in (None, ""):
                    from scripts.steps.plan import generate_plan  # type: ignore[no-redef]
                else:
                    from .steps.plan import generate_plan  # type: ignore[no-redef]
                _plan = generate_plan(briefing)
                state.set_plan(_plan)

            character_url = state.get_character_url() or ""
            product_url = state.get_product_url() or ""

            logger.info("[ D3 ] Call 3: VISUAL PROMPTS")
            visual = generate_visual_prompts(
                briefing, _plan,
                character_url=character_url,
                product_url=product_url,
            )
            state.set_visual_prompts(visual)
            logger.info(
                "[ D3 ] VISUAL PROMPTS ok — boards=%d clips=%d",
                len(visual.get("boards", [])),
                len(visual.get("clips", [])),
            )

            logger.info("[ 6/9 ] [DYNAMIC] Gerando %d boards", len(visual.get("boards", [])))
            boards.run_dynamic(state, cfg, visual["boards"], output_dir=output_dir)
            progress_emit(state_path, "boards", "ok", n=len(state.state.get("boards", {})))
        else:
            logger.info("[ 6/9 ] Boards ja gerados -- pulando (dynamic path)")

        if only_boards:
            logger.info("--only-boards: parando apos etapa 6.")
            return 0

        # ─────────────────────────────────────────────────────────────
        # ETAPA 7: Clips (dynamic)
        # ─────────────────────────────────────────────────────────────
        if _should_run(state, "clips"):
            # Recupera visual_prompts do state.
            _visual = state.state.get("visual_prompts") or {}
            _clip_dicts = _visual.get("clips") or []
            if not _clip_dicts:
                raise RuntimeError(
                    "UGC_DYNAMIC_PROMPTS=true mas visual_prompts.clips está vazio no state — "
                    "etapa boards deve ter persistido o visual antes desta etapa."
                )
            logger.info("[ 7/9 ] [DYNAMIC] Gerando %d clips", len(_clip_dicts))
            clips.run_dynamic(state, cfg, _clip_dicts, output_dir=output_dir)
            progress_emit(state_path, "clips", "ok", n=len(state.state.get("clips", {})))
        else:
            logger.info("[ 7/9 ] Clips ja gerados -- pulando (dynamic path)")

    else:
        # ── LEGACY PATH ────────────────────────────────────────────
        if _should_run(state, "boards"):
            logger.info("[ 6/9 ] Gerando %d boards", n_boards)
            boards.run(
                state,
                n_boards=n_boards,
                arc_roles=arc_roles,
                monologue_chunks=monologue_chunks,
                output_dir=output_dir,
            )
            state.mark_step("boards")
            progress_emit(state_path, "boards", "ok", n=len(state.state.get("boards", {})))
        else:
            logger.info("[ 6/9 ] Boards ja gerados -- pulando")

        if only_boards:
            logger.info("--only-boards: parando apos etapa 6.")
            return 0

        if _should_run(state, "clips"):
            logger.info("[ 7/9 ] Gerando %d clips", n_boards)
            clips.run(
                state,
                n_clips=n_boards,
                monologue_chunks=monologue_chunks,
                output_dir=output_dir,
            )
            state.mark_step("clips")
            progress_emit(state_path, "clips", "ok", n=len(state.state.get("clips", {})))
        else:
            logger.info("[ 7/9 ] Clips ja gerados -- pulando")

    # ─────────────────────────────────────────────────────────────
    # ETAPA 8: Download (verificação + persistência local final)
    # ─────────────────────────────────────────────────────────────
    if _should_run(state, "download"):
        logger.info("[ 8/9 ] Baixando + verificando clips")
        montage.run_download(state, output_dir)
        state.mark_step("download")
        progress_emit(state_path, "download", "ok")
    else:
        logger.info("[ 8/9 ] Download ja concluido -- pulando")

    # ─────────────────────────────────────────────────────────────
    # ETAPA 9a: Montagem (ffmpeg concat)
    # ─────────────────────────────────────────────────────────────
    if _should_run(state, "montage"):
        logger.info("[ 9/9 ] Concatenando clips com ffmpeg")
        montage.run_montage(state, output_dir)
        state.mark_step("montage")
        progress_emit(state_path, "montage", "ok")
    else:
        logger.info("[ 9/9 ] Montagem ja concluida -- pulando")

    # ─────────────────────────────────────────────────────────────
    # ETAPA 9b: SRT (Whisper ou estimativa do monólogo)
    # ─────────────────────────────────────────────────────────────
    if _should_run(state, "srt"):
        logger.info("[ 9/9 ] Gerando legendas (SRT)")
        # Whisper espera ISO 639-1 ("pt"), não locale ("pt-BR").
        srt_lang = "pt" if language.lower() in {"pt-br", "pt_br"} else language
        montage.run_srt(state, output_dir, language=srt_lang)
        state.mark_step("srt")
        progress_emit(state_path, "srt", "ok")
    else:
        logger.info("[ 9/9 ] SRT ja gerado -- pulando")

    final_path = output_dir / "final.mp4"
    srt_path = output_dir / "subs.srt"
    logger.info("Pipeline concluido. Final: %s + %s", final_path, srt_path)
    _print_final_cost(state, cfg.mock_mode)
    progress_emit(state_path, "pipeline", "done", final_video=str(final_path), srt=str(srt_path), cost_usd=str(state.total_cost_usd()))
    return 0


def resume_pipeline(state_path: Path, output_dir: Path) -> int:
    """Retoma um pipeline interrompido a partir do ``pipeline_state.json``.

    Wave B: o briefing.yaml é a fonte de verdade. State persiste o
    `briefing_path` original (Etapa 0); resume re-carrega e re-valida o
    briefing antes de seguir.

    Raises:
        FileNotFoundError: ``state_path`` ou ``briefing_path`` não existe.
        ValueError: state não tem briefing_path registrado (state legacy).
    """
    state_path = Path(state_path)
    if not state_path.exists():
        raise FileNotFoundError(f"State nao existe: {state_path}")

    state = PipelineState.load(state_path)
    saved_args = state.state.get("pipeline_args") or {}
    briefing_raw = saved_args.get("briefing_path")
    if not briefing_raw:
        raise ValueError(
            "State nao tem briefing_path registrado (state legacy pre-Wave-B) -- "
            "impossivel retomar. Rode do zero com --briefing."
        )

    person_raw = saved_args.get("person_path")
    person_path = Path(person_raw) if person_raw else None

    logger.info("Resume: briefing=%s person=%s", briefing_raw, person_raw)

    return run_pipeline(
        briefing_path=Path(briefing_raw),
        state_path=state_path,
        output_dir=Path(output_dir),
        only_character=False,
        only_boards=False,
        person_path=person_path,
    )


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------


def _build_parser() -> argparse.ArgumentParser:
    """Constrói o ``argparse.ArgumentParser`` do CLI (Wave B — briefing-driven)."""
    parser = argparse.ArgumentParser(
        prog="skill",
        description=(
            "UGC Video Pipeline (Wave B) -- Lumalabs uni-1-max + Wavespeed Seedance 2.0 "
            "i2v. Orquestra 10 etapas (briefing, budget, upload, character, monologue, "
            "band coverage, boards, clips, download, montagem+SRT). Suporta --resume e "
            "MOCK_MODE. CLI primaria agora e --briefing <yaml>."
        ),
    )
    parser.add_argument(
        "--briefing",
        type=Path,
        default=None,
        help=(
            "Path para briefing.yaml (schema canonico: "
            "references/specs/briefing-schema.yaml). Obrigatorio fora de --resume."
        ),
    )
    parser.add_argument(
        "--person",
        type=Path,
        default=None,
        help="Opcional -- foto pronta da pessoa (bypass do character gen).",
    )
    parser.add_argument(
        "--resume",
        action="store_true",
        help="Retomar pipeline anterior a partir de --state.",
    )
    parser.add_argument(
        "--state",
        type=Path,
        default=Path("./pipeline_state.json"),
        help="Path do pipeline_state.json (default: ./pipeline_state.json).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("./output"),
        help="Diretorio de output (default: ./output).",
    )
    parser.add_argument(
        "--only-character",
        action="store_true",
        help="(calibracao) Roda so ate a etapa 3 (personagem) e para.",
    )
    parser.add_argument(
        "--only-boards",
        action="store_true",
        help="(calibracao) Roda so ate a etapa 6 (boards) e para -- sem clips.",
    )
    parser.add_argument(
        "--monologue-file",
        type=Path,
        default=None,
        help=(
            "Opcional -- path para JSON array de chunks de monologo ja escritos. "
            "Quando fornecido, injeta no state como validated=True e pula a etapa "
            "4 (LLM call). Util pra Claude Code orchestrating mode ou runs script-based."
        ),
    )
    # ─────────────────────────────────────────────────────────────────
    # DEPRECATED — overrides individuais (substituidos por --briefing).
    # Mantidos apenas para calibracao rapida em --only-character sem
    # briefing. Quando passados, emitem warning e SAO IGNORADOS se
    # --briefing tambem foi passado.
    # ─────────────────────────────────────────────────────────────────
    parser.add_argument(
        "--product",
        type=Path,
        default=None,
        help="[DEPRECATED] Use --briefing. Substituido por briefing.produto.imagem.",
    )
    parser.add_argument(
        "--duration",
        type=int,
        default=None,
        help="[DEPRECATED] Use --briefing. Substituido por briefing.video.duration_s.",
    )
    parser.add_argument(
        "--brief",
        type=str,
        default=None,
        help="[DEPRECATED] Use --briefing. Substituido por briefing.video.brief.",
    )
    return parser


def _validate_args(args: argparse.Namespace) -> tuple[bool, str | None]:
    """Valida combinações de args. Retorna ``(ok, error_message_or_None)``."""
    if args.resume:
        if not args.state:
            return False, "--state e obrigatorio com --resume"
        return True, None

    # Wave B: --briefing eh a unica fonte canonica.
    if args.briefing is None:
        return False, (
            "--briefing e obrigatorio (fora de --resume). Wave B substituiu "
            "--product/--duration/--brief/--target pelo briefing.yaml. "
            "Schema: references/specs/briefing-schema.yaml."
        )

    if args.only_character and args.only_boards:
        return False, "--only-character e --only-boards sao mutuamente exclusivos"

    # Warn em deprecated overrides.
    deprecated_used = [
        name for name, val in (
            ("--product", args.product),
            ("--duration", args.duration),
            ("--brief", args.brief),
        ) if val is not None
    ]
    if deprecated_used:
        logger.warning(
            "Args deprecated ignorados (substituidos pelo briefing.yaml): %s. "
            "Remova-os do comando -- valores vindo do --briefing.",
            ", ".join(deprecated_used),
        )

    return True, None


def main(argv: list[str] | None = None) -> int:
    """Entry point do CLI.

    Args:
        argv: Lista de args (default: ``sys.argv[1:]``).

    Returns:
        Exit code (ver módulo docstring para a tabela completa).
    """
    # Logging setup -- idempotente, só configura se não há handlers root.
    if not logging.getLogger().handlers:
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s %(levelname)s %(name)s: %(message)s",
        )

    parser = _build_parser()
    args = parser.parse_args(argv)

    ok, err = _validate_args(args)
    if not ok:
        parser.error(err or "args invalidos")
        return 1  # pragma: no cover — parser.error chama sys.exit(2)

    # Banner MOCK_MODE — lido direto do env porque load_config() pode
    # falhar (MissingSecretError) antes da gente chegar lá.
    mock_mode_env = os.environ.get("MOCK_MODE", "").strip().lower() in {
        "1", "true", "yes", "y", "on",
    }
    _print_banner_if_mock(mock_mode_env)

    try:
        if args.resume:
            return resume_pipeline(
                state_path=args.state,
                output_dir=args.output,
            )
        return run_pipeline(
            briefing_path=args.briefing,
            state_path=args.state,
            output_dir=args.output,
            only_character=args.only_character,
            only_boards=args.only_boards,
            person_path=args.person,
            monologue_file=args.monologue_file,
        )
    except briefing_mod.BriefingError as exc:
        # Etapa 0 — schema/asset/range invalido. Mensagem ja inclui [ABORT 0.X].
        sys.stderr.write(f"{exc}\n")
        sys.stderr.flush()
        logger.error("BriefingError -- pipeline abortado na Etapa 0")
        return 6
    except camera_table.BandCoverageError as exc:
        # Etapa 5 — band_coverage=enforce sem TIGHT+MID+WIDE. Aborta antes de
        # queimar credito Luma nos boards.
        sys.stderr.write(f"{exc}\n")
        sys.stderr.flush()
        logger.error("BandCoverageError -- pipeline abortado na Etapa 5")
        return 7
    except MissingSecretError as exc:
        logger.error(
            "Secret obrigatorio ausente: %s\n"
            "Verifique o Infisical global project (env=dev) ou rode com "
            "MOCK_MODE=true para desenvolvimento.",
            exc,
        )
        return 5
    except NSFWError as exc:
        logger.error("NSFWError -- pipeline abortado: %s", exc)
        return 2
    except PollTimeoutError as exc:
        logger.error("PollTimeoutError -- job nao terminou no tempo: %s", exc)
        return 4
    except APIError as exc:
        logger.error("APIError -- erro persistente de provider: %s", exc)
        return 3
    except KeyboardInterrupt:
        logger.warning("Pipeline interrompido pelo usuario (Ctrl-C). Use --resume.")
        return 130
    except Exception as exc:  # noqa: BLE001 — top-level catch-all by design
        logger.exception("Erro fatal nao classificado: %s", exc)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
