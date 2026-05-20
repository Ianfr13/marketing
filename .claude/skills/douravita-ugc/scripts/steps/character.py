"""
Etapa 3 — Geração do personagem ou bypass via ``--person foto.jpg``.

Provider canônico v1: Wavespeed ``openai/gpt-image-2/text-to-image``. Luma
``uni-1-max`` mantido como fallback opcional via ``IMAGE_MODEL=lumalabs`` (era
default v0 mas amplifica aging — smoke 19/05 mostrou que mesmo prompt via
Luma gera mulher de 67 parecendo 75+; gpt-image-2 entrega aparência natural).

Duas branches:

- ``person_path`` fornecido → faz upload da foto pro catbox.moe e usa como
  character keyframe. Cost = 0.
- Caso contrário → submete N candidatos em paralelo ao provider default
  (gpt-image-2, aspect 9:16, sem refs — variação por estocástica natural
  conforme `character-calibration.md`), descarta NSFW (logando), baixa o
  primeiro candidato bem-sucedido pro disco, faz upload pro host público
  e persiste no state.

A escolha do "melhor" candidato é determinística e simplificada: pega o
**primeiro candidato bem-sucedido** na ordem de submissão. TODO de produção:
substituir por scoring LLM-based ou human-in-the-loop. O total reportado em
``state.character.cost_usd`` soma TODOS os candidatos submetidos (incluindo
NSFW descartados — provider reembolsa NSFW mas o audit precisa ver o gasto bruto).

Em ``MOCK_MODE=true`` usa ``api.mock.MockLumaAPI`` + ``api.mock.mock_upload_file``
em vez de provider + catbox reais (mock mode ainda usa branch luma legacy).

Spec completa: ``references/specs/contracts.md`` (seção ``build_character_prompt``),
``references/orchestrator-spec.md`` (Etapa 3) e ``references/character-calibration.md``
(três alavancas de variação na nova stack sem seed).
"""

from __future__ import annotations

import logging
import os
from concurrent.futures import ThreadPoolExecutor, as_completed
from decimal import Decimal
from pathlib import Path
from typing import Any

from ..api import (
    APIError,
    NSFWError,
    PollTimeoutError,
    catbox,
    detect_nsfw,
    lumalabs,
    mock,
    wavespeed,
)
from ..api.upload import upload_with_fallback
from ..config import load_config
from ..state import PipelineState
from ._prompts import build_character_prompt

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------------------

# Custo por candidato Luma ``uni-1-max`` sem refs (etapa 3) — fonte: contracts.md.
_COST_PER_CANDIDATE: Decimal = Decimal("0.10")

# Custo estimado por candidato OpenAI gpt-image-2 via Wavespeed text-to-image.
# Pricing real ainda não está documentado — $0.20 é estimativa razoável,
# ajustar quando confirmar com pricing oficial.
_COST_PER_CANDIDATE_GPT_IMAGE_2: Decimal = Decimal("0.20")


# Style anchor canônico — UGC iPhone selfie. Não vem do briefing porque é
# constante da skill (toda persona Douravita usa o mesmo anchor de câmera
# pra manter coerência da stack visual). Spec: references/prompts/character.md.
_STYLE_ANCHOR: str = (
    "iPhone front-facing camera, arm's length, natural phone-sensor grain, no retouch"
)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _build_template_vars_from_briefing(briefing: dict[str, Any]) -> dict[str, str]:
    """Constrói os placeholders do `CHARACTER_TEMPLATE` a partir do briefing.

    Mapeamento canônico (Wave B — sem defaults invisíveis, sem regex no target):

    - `{age}`            ← `briefing.personagem.age` (int → str)
    - `{ethnicity}`      ← `briefing.personagem.ethnicity`
    - `{hair}`           ← `briefing.personagem.hair`
    - `{outfit}`         ← `briefing.personagem.outfit`
    - `{setting}`        ← `briefing.local.{tipo, paleta, hora_do_dia}` concat
    - `{style_anchor}`   ← constante `_STYLE_ANCHOR` (UGC iPhone selfie)

    `personagem.distinctive_features` e `personagem.vibe` NÃO viram placeholders
    — são apendados como sentenças extras ao prompt final em `run()`, pra
    preservar a calibração do template existente sem mudar o blueprint.

    Raises:
        KeyError: campo obrigatório do briefing ausente (deveria ter sido
            barrado em validate_briefing na Etapa 0 — defesa em profundidade).
    """
    pers = briefing["personagem"]
    local = briefing["local"]
    return {
        "age": str(pers["age"]),
        "ethnicity": pers["ethnicity"],
        "hair": pers["hair"],
        "outfit": pers["outfit"],
        "setting": f"{local['tipo']}, with {local['paleta']}, {local['hora_do_dia']}",
        "style_anchor": _STYLE_ANCHOR,
    }


def _submit_and_poll_one(prompt: str, idx: int, use_mock: bool) -> dict[str, Any]:
    """Submete + polla um candidato. Retorna dict com resultado tipado.

    Shape do retorno (sempre):
        {
            "candidate_idx": int,
            "status": "completed" | "nsfw" | "failed",
            "gen_id": str | None,
            "output_url": str | None,
            "nsfw_signal": str | None,
            "nsfw_request_id": str | None,
            "error": str | None,
        }

    Não levanta — captura NSFWError/APIError pra que o caller possa contar
    custos de TODOS os candidatos (NSFW também conta no audit).
    """
    result: dict[str, Any] = {
        "candidate_idx": idx,
        "status": "failed",
        "gen_id": None,
        "output_url": None,
        "nsfw_signal": None,
        "nsfw_request_id": None,
        "error": None,
    }

    # gpt-image-2 default (smoke 19/05 — Luma amplifica aging);
    # IMAGE_MODEL=lumalabs força Luma legacy.
    # TODO v2: mock gpt-image-2 separado quando branch luma virar deprecated.
    image_model = os.environ.get("IMAGE_MODEL", "gpt-image-2").lower()
    use_gpt_image_2 = image_model == "gpt-image-2" and not use_mock

    client = mock.MockLumaAPI if use_mock else lumalabs

    try:
        if use_gpt_image_2:
            # OpenAI gpt-image-2 via Wavespeed text-to-image (default v1).
            # Sem image_refs (text-to-image only — boards perdem continuidade
            # visual via ref).
            gen_id = wavespeed.submit_text_to_image(
                prompt=prompt,
                aspect_ratio="9:16",
                model_variant="openai/gpt-image-2/text-to-image",
                output_format="png",
            )
            result["gen_id"] = gen_id
            logger.info("character candidate %d submitted (gpt-image-2): pred_id=%s", idx, gen_id)

            body = wavespeed.poll(gen_id)
            data = body.get("data") or {}
            outputs = data.get("outputs") or []
            if not outputs or not isinstance(outputs[0], str):
                raise APIError(f"gpt-image-2 returned no output URL: {data!r}")
            url = outputs[0]
        else:
            # Branch legacy — usar IMAGE_MODEL=lumalabs apenas se gpt-image-2
            # estiver instável (raro). Também acionada por MOCK_MODE=true
            # (mock mode usa mock Luma; TODO v2 ter mock gpt-image-2).
            gen_id = client.submit_generation(
                prompt=prompt,
                aspect_ratio="9:16",
                model="uni-1-max",
                image_refs=None,
                web_search=False,
            )
            result["gen_id"] = gen_id
            logger.info("character candidate %d submitted: gen_id=%s", idx, gen_id)

            data = client.poll(gen_id)

            # Defensive: poll terminal state pode ser "failed" sem ter levantado
            # (mock pode retornar data["state"]=="failed" sem raise — apesar de
            # o client real levantar, espelhamos a defesa para hardening).
            if data.get("state") == "failed":
                is_nsfw, signal = detect_nsfw("lumalabs", data)
                if is_nsfw:
                    raise NSFWError(
                        provider="lumalabs",
                        item_id=f"character_candidate_{idx}",
                        tier=0,
                        raw_signal=signal,
                        request_id=gen_id,
                    )
                raise APIError(
                    f"Luma character gen failed: {data.get('failure_code')}"
                )

            # Sucesso — extrai output URL com defesa contra shape inesperado.
            outputs = data.get("output") or []
            if not outputs or not isinstance(outputs, list) or not isinstance(outputs[0], dict):
                raise APIError(f"Luma returned no output: {data!r}")
            url = outputs[0].get("url")
            if not url:
                raise APIError(f"Luma output missing url: {outputs[0]!r}")

        result["status"] = "completed"
        result["output_url"] = url
        logger.info(
            "character candidate %d completed: gen_id=%s url=%s",
            idx,
            gen_id,
            result["output_url"],
        )
        return result

    except NSFWError as exc:
        result["status"] = "nsfw"
        result["nsfw_signal"] = exc.raw_signal
        result["nsfw_request_id"] = exc.request_id or result["gen_id"]
        logger.warning(
            "character candidate %d NSFW: signal=%r gen_id=%s",
            idx,
            exc.raw_signal,
            result["gen_id"],
        )
        return result

    except PollTimeoutError as exc:
        # A4 — captura timeout para que o future não suba a exceção e o
        # caller possa contabilizar o resultado como falha estruturada.
        result["status"] = "timeout"
        result["error"] = str(exc)
        logger.error("character candidate %d PollTimeoutError: %s", idx, exc)
        return result

    except APIError as exc:
        result["error"] = str(exc)
        logger.error("character candidate %d APIError: %s", idx, exc)
        return result


def _pick_best(completed: list[dict[str, Any]]) -> dict[str, Any]:
    """Escolhe o "melhor" candidato entre os completos.

    Estratégia atual: ``completed[0]`` — primeiro bem-sucedido na ordem de
    submissão. Determinístico, simples, e não acopla scoring a este step.

    TODO: substituir por scoring LLM-based (CLIP/Gemini) ou human-in-the-loop
    (modo ``--only-character`` do orquestrador). Ver ``orchestrator-spec.md``.
    """
    return completed[0]


def _download_output(url: str, dest: Path, use_mock: bool) -> None:
    """Baixa o output do Luma pro disco. No mock, URL é ``file://...`` — copia."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    if use_mock and url.startswith("file://"):
        src = Path(url[len("file://"):] if url.startswith("file://") else url)
        if not src.exists():
            # Mock pode não ter criado o arquivo (placeholder vazio em modo MP4) —
            # garante existência mínima.
            dest.write_bytes(b"")
        else:
            dest.write_bytes(src.read_bytes())
        logger.info("[MOCK] character downloaded: %s → %s", url, dest)
        return
    lumalabs.download_output(url, dest)


def _upload_public(
    local_path: Path,
    userhash: str | None,
    use_mock: bool,
    cfg=None,
    item_id: str = "character",
) -> str:
    """Upload pro host público. Em MOCK_MODE usa ``mock.mock_upload_file``.

    Quando ``cfg`` é fornecido, usa tmpup como primário com fallback catbox (D12).
    Sem ``cfg``, cai direto no catbox (retrocompat para callers legados).
    """
    if use_mock:
        return mock.mock_upload_file(local_path, userhash=userhash)
    if cfg is not None:
        return upload_with_fallback(local_path, cfg=cfg, item_id=item_id)
    return catbox.upload_file(local_path, userhash=userhash)


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def run(
    state: PipelineState,
    person_path: Path | None = None,
    candidates: int = 3,
    output_dir: Path = Path("./output"),
) -> None:
    """Executa Etapa 3 do pipeline UGC: geração do personagem.

    Wave B — briefing-driven: lê `state.get_briefing()` ao invés de receber
    `target` como string solta. Aborta se o briefing não foi carregado na
    Etapa 0 (regressão do orquestrador).

    Args:
        state: PipelineState ativo. Deve ter `briefing` populado (Etapa 0).
        person_path: caminho local de uma foto para usar como personagem
            (bypass do Luma). Quando fornecido, ``candidates`` é ignorado.
            O briefing ainda é exigido — `visual_description` é derivada
            dele pra alimentar boards.md como fallback.
        candidates: número de candidatos a gerar (default 3 — ver
            ``character-calibration.md`` para racional de over-generate).
        output_dir: diretório onde salvar ``character.png`` localmente.

    Raises:
        RuntimeError: briefing ausente do state (etapa 0 não rodou ou state
            legacy), OU nenhum candidato gerado com sucesso.
        FileNotFoundError: ``person_path`` fornecido mas não existe.
    """
    cfg = load_config()
    output_dir = Path(output_dir)

    briefing = state.get_briefing()
    if not briefing:
        raise RuntimeError(
            "steps.character.run: briefing ausente no state — Etapa 0 "
            "(load_briefing) precisa ter rodado antes. Rode com --briefing "
            "ou descarte o state legacy e comece do zero."
        )

    pers = briefing["personagem"]
    template_vars = _build_template_vars_from_briefing(briefing)
    # `visual_description` é metadata neutra — boards.py atual usa template
    # minimalista ("the woman from IMAGE1") e NÃO injeta esse campo no
    # prompt downstream (Decisão 7 anti-aging). Mantemos texto neutro,
    # sem age/ethnicity/hair/outfit explícitos, pra prevenir aging drift
    # caso alguém reintroduza injeção em prompts futuros.
    visual_description = "the woman from IMAGE1 (character keyframe)"

    # ─────────────────────────────────────────────────────────────────────
    # Branch 1: foto fornecida pelo usuário.
    # ─────────────────────────────────────────────────────────────────────
    if person_path is not None:
        person_path = Path(person_path)
        if not person_path.exists() or not person_path.is_file():
            raise FileNotFoundError(f"Person photo não encontrada: {person_path}")

        logger.info("[ 3/9 ] Usando foto fornecida como personagem: %s", person_path)
        public_url = _upload_public(
            person_path, cfg.catbox_userhash, cfg.mock_mode, cfg=cfg, item_id="character_person"
        )

        # visual_description é metadata neutra (sem age/hair/outfit) —
        # boards.py atual ignora esse campo (Decisão 7 anti-aging) e o
        # template usa apenas "the woman from IMAGE1". Mantido neutro pra
        # prevenir aging drift se injeção downstream for reintroduzida.
        state.set_character(
            gen_id="user-provided",
            provider="user",
            local_path=str(person_path),
            public_url=public_url,
            cost_usd=Decimal("0"),
            candidate_idx=0,
            visual_description=visual_description,
        )
        state.mark_step("character")
        logger.info("Character (user-provided) registrado: %s", public_url)
        return

    # ─────────────────────────────────────────────────────────────────────
    # Branch 2: gerar via Luma uni-1-max.
    # ─────────────────────────────────────────────────────────────────────
    if candidates < 1:
        raise ValueError(f"candidates deve ser ≥ 1, recebeu {candidates}")

    base_prompt = build_character_prompt(template_vars)
    # Apêndice — distinctive_features e vibe NÃO substituem placeholders
    # (preserva calibração do template existente). Adicionados como sentenças
    # extras pra Luma usar como traços marcantes.
    extras: list[str] = []
    dist = pers.get("distinctive_features")
    if isinstance(dist, str) and dist.strip():
        extras.append(f"Distinctive features: {dist.strip()}.")
    vibe = pers.get("vibe")
    if isinstance(vibe, str) and vibe.strip():
        extras.append(f"Vibe: {vibe.strip()}.")
    prompt = base_prompt + (" " + " ".join(extras) if extras else "")

    # Provider default: gpt-image-2 (smoke 19/05 — Luma amplifica aging);
    # IMAGE_MODEL=lumalabs força Luma legacy.
    image_model_log = os.environ.get("IMAGE_MODEL", "gpt-image-2").lower()
    logger.info(
        "[ 3/9 ] Gerando personagem via %s (candidates=%d, briefing.slug=%s)",
        "wavespeed-gpt-image-2" if image_model_log == "gpt-image-2" else "lumalabs uni-1-max (legacy)",
        candidates,
        briefing.get("slug"),
    )
    logger.debug("character prompt:\n%s", prompt)

    # Submissão concorrente.
    max_workers = max(1, min(candidates, cfg.max_concurrent_images))
    results: list[dict[str, Any]] = []

    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        futures = {
            pool.submit(_submit_and_poll_one, prompt, idx, cfg.mock_mode): idx
            for idx in range(candidates)
        }
        for fut in as_completed(futures):
            results.append(fut.result())

    # Reordena por candidate_idx pra escolha determinística pelo "primeiro".
    results.sort(key=lambda r: r["candidate_idx"])

    # Log NSFW de todos os candidatos rejeitados.
    for r in results:
        if r["status"] == "nsfw":
            state.log_nsfw(
                phase="character",
                item_id=f"character_candidate_{r['candidate_idx']}",
                provider="lumalabs",
                tier=0,
                failure_code=r["nsfw_signal"] or "content_moderated",
                request_id=r["nsfw_request_id"] or "",
            )

    # Filtra completados.
    completed = [r for r in results if r["status"] == "completed"]

    # Custo total = todos os candidatos submetidos (inclui NSFW + falhas pro audit).
    # Default gpt-image-2 ($0.20/imagem); IMAGE_MODEL=lumalabs força Luma legacy ($0.10).
    image_model = os.environ.get("IMAGE_MODEL", "gpt-image-2").lower()
    cost_per = _COST_PER_CANDIDATE if image_model == "lumalabs" else _COST_PER_CANDIDATE_GPT_IMAGE_2
    total_cost = cost_per * len(results)

    if not completed:
        # Resumo dos motivos pra diagnóstico.
        reasons = [
            f"#{r['candidate_idx']}: {r['status']}"
            + (f" ({r['nsfw_signal']!r})" if r["status"] == "nsfw" else "")
            + (f" ({r['error']!r})" if r["error"] else "")
            for r in results
        ]
        raise RuntimeError(
            f"Nenhum candidato de personagem gerado com sucesso "
            f"({len(results)} submetidos): {'; '.join(reasons)}"
        )

    chosen = _pick_best(completed)
    logger.info(
        "Character candidate escolhido: idx=%d gen_id=%s (%d/%d completaram)",
        chosen["candidate_idx"],
        chosen["gen_id"],
        len(completed),
        len(results),
    )

    # Download local + upload público.
    local_path = output_dir / "character.png"
    if image_model == "gpt-image-2" and not cfg.mock_mode:
        # gpt-image-2 retorna URL pública direta — usa requests pra baixar (sem
        # depender do client lumalabs/luma).
        import requests as _rq
        _r = _rq.get(chosen["output_url"], timeout=75)
        _r.raise_for_status()
        local_path.parent.mkdir(parents=True, exist_ok=True)
        local_path.write_bytes(_r.content)
    else:
        _download_output(chosen["output_url"], local_path, cfg.mock_mode)
    public_url = _upload_public(
        local_path, cfg.catbox_userhash, cfg.mock_mode, cfg=cfg, item_id="character"
    )

    # Provider naming:
    #   - default (gpt-image-2) → "wavespeed-gpt-image-2"
    #   - IMAGE_MODEL=lumalabs → "lumalabs" (legacy fallback)
    #   - mock mode → "lumalabs" (mock branch ainda é Luma; TODO v2 mock gpt-image-2)
    provider_name = (
        "lumalabs"
        if (image_model == "lumalabs" or cfg.mock_mode)
        else "wavespeed-gpt-image-2"
    )
    state.set_character(
        gen_id=chosen["gen_id"],
        provider=provider_name,
        local_path=str(local_path),
        public_url=public_url,
        cost_usd=total_cost,
        candidate_idx=chosen["candidate_idx"],
        visual_description=visual_description,
    )
    state.mark_step("character")
    logger.info(
        "Character registrado: gen_id=%s url=%s cost=$%s",
        chosen["gen_id"],
        public_url,
        total_cost,
    )


def run_dynamic(
    state: PipelineState,
    cfg,
    *,
    character_prompt: str,
    candidates: int = 3,
    output_dir: Path = Path("./output"),
) -> None:
    """Versão dinâmica de run() — consome prompt pré-gerado pela Call 2.

    Em vez de derivar o prompt do template via build_character_prompt(template_vars),
    usa o character_prompt string passado como argumento (gerado por
    scripts.steps.character_prompt.generate_character_prompt).

    Pipeline downstream (gpt-image-2 + upload + state.set_character) é idêntico
    ao run() legacy. Apenas o ponto de origem do prompt muda.

    Args:
        state: PipelineState ativo. Deve ter `briefing` populado (Etapa 0).
        cfg: Config carregado via load_config().
        character_prompt: string do prompt gerado pela Call 2 LLM.
        candidates: número de candidatos a gerar (default 3).
        output_dir: diretório onde salvar ``character.png`` localmente.

    Raises:
        RuntimeError: briefing ausente do state, OU nenhum candidato gerado com sucesso.
    """
    output_dir = Path(output_dir)

    briefing = state.get_briefing()
    if not briefing:
        raise RuntimeError(
            "steps.character.run_dynamic: briefing ausente no state — Etapa 0 "
            "(load_briefing) precisa ter rodado antes."
        )

    if candidates < 1:
        raise ValueError(f"candidates deve ser >= 1, recebeu {candidates}")

    # visual_description neutro — boards atual usa template minimalista e NÃO
    # injeta esse campo no prompt downstream (Decisão 7 anti-aging).
    visual_description = "the woman from IMAGE1 (character keyframe)"

    image_model_log = os.environ.get("IMAGE_MODEL", "gpt-image-2").lower()
    logger.info(
        "[ 3/9 ] [DYNAMIC] Gerando personagem via %s (candidates=%d, briefing.slug=%s)",
        "wavespeed-gpt-image-2" if image_model_log == "gpt-image-2" else "lumalabs uni-1-max (legacy)",
        candidates,
        briefing.get("slug"),
    )
    logger.debug("character_prompt (dynamic):\n%s", character_prompt)

    # Submissão concorrente — mesma lógica de run().
    max_workers = max(1, min(candidates, cfg.max_concurrent_images))
    results: list[dict[str, Any]] = []

    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        futures = {
            pool.submit(_submit_and_poll_one, character_prompt, idx, cfg.mock_mode): idx
            for idx in range(candidates)
        }
        for fut in as_completed(futures):
            results.append(fut.result())

    results.sort(key=lambda r: r["candidate_idx"])

    for r in results:
        if r["status"] == "nsfw":
            state.log_nsfw(
                phase="character",
                item_id=f"character_candidate_{r['candidate_idx']}",
                provider="lumalabs",
                tier=0,
                failure_code=r["nsfw_signal"] or "content_moderated",
                request_id=r["nsfw_request_id"] or "",
            )

    completed = [r for r in results if r["status"] == "completed"]

    image_model = os.environ.get("IMAGE_MODEL", "gpt-image-2").lower()
    cost_per = _COST_PER_CANDIDATE if image_model == "lumalabs" else _COST_PER_CANDIDATE_GPT_IMAGE_2
    total_cost = cost_per * len(results)

    if not completed:
        reasons = [
            f"#{r['candidate_idx']}: {r['status']}"
            + (f" ({r['nsfw_signal']!r})" if r["status"] == "nsfw" else "")
            + (f" ({r['error']!r})" if r["error"] else "")
            for r in results
        ]
        raise RuntimeError(
            f"[DYNAMIC] Nenhum candidato de personagem gerado com sucesso "
            f"({len(results)} submetidos): {'; '.join(reasons)}"
        )

    chosen = _pick_best(completed)
    logger.info(
        "Character (dynamic) candidate escolhido: idx=%d gen_id=%s (%d/%d completaram)",
        chosen["candidate_idx"],
        chosen["gen_id"],
        len(completed),
        len(results),
    )

    local_path = output_dir / "character.png"
    if image_model == "gpt-image-2" and not cfg.mock_mode:
        import requests as _rq
        _r = _rq.get(chosen["output_url"], timeout=75)
        _r.raise_for_status()
        local_path.parent.mkdir(parents=True, exist_ok=True)
        local_path.write_bytes(_r.content)
    else:
        _download_output(chosen["output_url"], local_path, cfg.mock_mode)

    public_url = _upload_public(
        local_path, cfg.catbox_userhash, cfg.mock_mode, cfg=cfg, item_id="character"
    )

    provider_name = (
        "lumalabs"
        if (image_model == "lumalabs" or cfg.mock_mode)
        else "wavespeed-gpt-image-2"
    )
    state.set_character(
        gen_id=chosen["gen_id"],
        provider=provider_name,
        local_path=str(local_path),
        public_url=public_url,
        cost_usd=total_cost,
        candidate_idx=chosen["candidate_idx"],
        visual_description=visual_description,
    )
    state.mark_step("character")
    logger.info(
        "Character (dynamic) registrado: gen_id=%s url=%s cost=$%s",
        chosen["gen_id"],
        public_url,
        total_cost,
    )


__all__ = ["run", "run_dynamic"]
