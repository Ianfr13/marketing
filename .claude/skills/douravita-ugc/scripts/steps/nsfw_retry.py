"""
Retry NSFW em 3 tiers para boards (Lumalabs) e clips (Wavespeed Seedance).

Cada handler recebe o ``NSFWError`` original mais o contexto (state + idx +
total) e tenta os 3 tiers em sequência. Cada tentativa registra um evento
em ``state.nsfw_log`` via ``state.log_nsfw(...)``.

Tiers (boards — Luma):
    1. Anexa ``SAFE_OUTFIT_SUFFIX`` ao prompt e reenvia.
    2. Simplifica verbos de ação (``simplify_poses_in_prompt``) +
       ``SAFE_OUTFIT_SUFFIX`` e reenvia.
    3. Se ``board_idx ≤ floor(N/3)`` (Decisão 11), regenera o personagem
       em modo conservador e refaz o board. Caso contrário, propaga o
       ``NSFWError`` — o orquestrador decide entre drop board ou falhar
       o pipeline.

Tiers (clips — Wavespeed):
    1. Anexa ``SAFE_OUTFIT_SUFFIX`` ao prompt do clip e reenvia.
    2. Regenera o board fonte via ``handle_nsfw_board`` e reenvia o clip
       usando o novo board.
    3. Falha o pipeline — levanta o ``NSFWError`` com tier=3.

Spec canônica: ``references/nsfw-handling.md`` (estratégia) e
``references/specs/contracts.md`` (assinaturas + edge cases). Threshold
de rebuild em ``references/specs/decisions.md`` Decisão 11.

NOTA — extensões necessárias no schema do state:
    ``state.state["character"]["template_vars"]: dict``
    Persistir as variáveis usadas na geração inicial do personagem
    permite ao Tier-3 reaproveitar age/ethnicity/hair e sobrescrever
    apenas outfit/style_anchor. Se ausente, caímos nos defaults de
    ``_prompts.py``.
"""

from __future__ import annotations

import logging
import math
import re
from decimal import Decimal
from pathlib import Path
from typing import Any

from ..api import NSFWError, catbox, lumalabs, mock, wavespeed
from ..api.upload import upload_with_fallback
from ..config import load_config
from ..state import PipelineState
from ._prompts import build_character_prompt

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Constantes públicas — texto canônico de fallback safe
# ---------------------------------------------------------------------------

SAFE_OUTFIT_SUFFIX: str = (
    "Conservatively dressed in a long-sleeve crewneck top, no skin exposed below "
    "the collarbones, modest grandmother aesthetic. Long pants. Closed neckline. "
    "No tight or revealing clothing."
)

# Override aplicado em cima dos ``template_vars`` originais do personagem
# quando o Tier-3 regen é acionado. Mantém age/ethnicity/hair quando
# disponíveis; força outfit + style_anchor ultra-safe.
SAFE_CHARACTER_OVERRIDES: dict[str, str] = {
    "outfit": (
        "loose long-sleeve crewneck top, modest, plain neutral color, closed neckline"
    ),
    "style_anchor": "modest documentary photography, soft natural light",
}


# Custo aproximado por geração Luma uni-1-max sem refs (~personagem) e com
# refs (~board). Usado para alimentar ``state.set_*(cost_usd=...)`` no Tier-3.
_LUMA_CHAR_COST: Decimal = Decimal("0.10")
_LUMA_BOARD_COST: Decimal = Decimal("0.115")


# Heurística regex p/ encontrar trecho de outfit em prompts renderizados.
# Captura "wearing <coisa>" até a próxima pontuação forte (vírgula seguida
# de "standing" / "in" / ponto). Documentado em
# ``references/specs/contracts.md`` (seção replace_outfit_in_prompt).
_OUTFIT_RE: re.Pattern[str] = re.compile(
    r"wearing\s+[^.]+?(?=,\s+standing|\.\s|,\s+in\b)",
    re.IGNORECASE,
)


# Substituições de pose (substring → replacement) — derivadas do vocabulário
# de ``references/prompts/boards.md`` e do playbook NSFW. Ordem matters: as
# frases mais específicas primeiro pra evitar over-replace.
_POSE_SIMPLIFICATIONS: list[tuple[str, str]] = [
    (
        "opening the bottle cap with her right thumb",
        "holding the product calmly at chest height",
    ),
    (
        "tipping a single capsule into her open palm",
        "holding the product calmly at chest height",
    ),
    (
        "pointing at the label with her left index finger",
        "holding the product calmly at chest height",
    ),
    (
        "gesturing softly with her free hand",
        "keeping her hands still and visible",
    ),
    ("leaning in", "sitting straight"),
    ("arm extended in selfie pose", "phone steady at eye level"),
    # Vocabulário genérico do playbook NSFW.
    ("stretching", "standing calmly"),
    ("bending", "standing calmly"),
    ("lifting", "standing calmly"),
    ("twisting", "standing calmly"),
    ("intense", "neutral"),
    ("energetic", "neutral"),
    ("intimate", "neutral"),
    ("close-up of body", "neutral"),
]

_POSE_FALLBACK: str = (
    "Calm, restrained body language. Minimal hand gestures, hands visible at "
    "chest height. No dynamic actions, no leaning, no reaching."
)


# ---------------------------------------------------------------------------
# Helpers de prompt
# ---------------------------------------------------------------------------


def replace_outfit_in_prompt(prompt: str, safe_suffix: str) -> str:
    """Substitui o segmento de outfit do prompt por um sufixo safe.

    Heurística em duas fases:

    1. **Substituição:** localiza o trecho ``wearing ...`` via regex e
       troca pelo ``safe_suffix``. Pega só o primeiro match.
    2. **Append fallback:** se o regex não encontrar (prompts de board que
       não têm "wearing" literal, ou já foram modificados), anexa o
       ``safe_suffix`` ao final separado por blank line.

    Args:
        prompt: prompt original (character ou board).
        safe_suffix: texto safe pronto. Pode ser ``SAFE_OUTFIT_SUFFIX`` ou
            override custom.

    Returns:
        Prompt modificado garantindo conteúdo de modéstia.
    """
    if not safe_suffix or not safe_suffix.strip():
        logger.warning("replace_outfit_in_prompt: safe_suffix vazio — retornando prompt original")
        return prompt

    match = _OUTFIT_RE.search(prompt)
    if match:
        replaced = prompt[: match.start()] + safe_suffix + prompt[match.end():]
        logger.debug(
            "replace_outfit_in_prompt: substring matched (%d..%d) — substituindo in-place",
            match.start(),
            match.end(),
        )
        return replaced

    # Fallback aditivo.
    sep = "\n\n" if not prompt.endswith("\n") else ""
    return f"{prompt}{sep}{safe_suffix}"


def simplify_poses_in_prompt(prompt: str) -> str:
    """Substitui frases de ação física por versões neutras / passivas.

    Aplica substituições string-based (não regex complexa) da lista
    ``_POSE_SIMPLIFICATIONS``. Se nenhuma bater, anexa um boilerplate
    de body-language calmo.

    Args:
        prompt: prompt em inglês (character ou board).

    Returns:
        Prompt simplificado. Sempre retorna string; nunca levanta.
    """
    modified = prompt
    hits: list[str] = []
    for needle, replacement in _POSE_SIMPLIFICATIONS:
        if needle.lower() in modified.lower():
            # Substituição case-insensitive via regex pra preservar ocorrências
            # com capitalização variável.
            pattern = re.compile(re.escape(needle), re.IGNORECASE)
            modified = pattern.sub(replacement, modified, count=1)
            hits.append(needle)

    if hits:
        logger.debug("simplify_poses_in_prompt: %d substituições aplicadas: %r", len(hits), hits)
        return modified

    # Nenhuma bateu — anexa boilerplate aditivo.
    sep = "\n\n" if not modified.endswith("\n") else ""
    return f"{modified}{sep}{_POSE_FALLBACK}"


# ---------------------------------------------------------------------------
# Helpers de download/upload — espelham boards.py / clips.py para o handler
# persistir o board/clip no state após retry bem-sucedido.
# ---------------------------------------------------------------------------


def _download_board_output(url: str, dest: Path, use_mock: bool) -> None:
    """Baixa PNG do Luma (real) ou copia placeholder mock (file://...) → dest."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    if use_mock and url.startswith("file://"):
        src = Path(url[len("file://"):])
        if src.exists():
            dest.write_bytes(src.read_bytes())
        else:
            dest.write_bytes(b"")
        return
    lumalabs.download_output(url, dest)


def _download_clip_output(url: str, dest: Path, use_mock: bool) -> None:
    """Baixa MP4 do Wavespeed (real) ou copia placeholder mock → dest."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    if use_mock and url.startswith("file://"):
        src = Path(url[len("file://"):])
        if src.exists():
            dest.write_bytes(src.read_bytes())
        else:
            dest.write_bytes(b"")
        return
    wavespeed.download_clip(url, dest)


def _upload_public_file(
    local_path: Path,
    userhash: str | None,
    use_mock: bool,
    cfg=None,
    state=None,
    item_id: str = "asset",
) -> str:
    """Sobe pro host público (tmpup primário, catbox fallback — D12).

    Quando ``cfg`` é fornecido, usa tmpup como primário. Sem ``cfg``,
    cai diretamente no catbox (retrocompat).
    """
    if use_mock:
        return mock.mock_upload_file(local_path, userhash=userhash)
    if cfg is not None:
        return upload_with_fallback(local_path, cfg=cfg, state=state, item_id=item_id)
    return catbox.upload_file(local_path, userhash=userhash)


# ---------------------------------------------------------------------------
# Tier-3 — regen conservador do personagem
# ---------------------------------------------------------------------------


def regenerate_character_conservative(state: PipelineState) -> dict[str, Any]:
    """Regenera o character keyframe com outfit ultra-conservador.

    Sequência:

    1. Lê ``state.state["character"]["template_vars"]`` se persistido
       (recomendado — ver nota do módulo). Senão, parte de dict vazio,
       o que faz ``build_character_prompt`` aplicar todos os defaults.
    2. Mescla com ``SAFE_CHARACTER_OVERRIDES`` (sobrescreve outfit +
       style_anchor).
    3. Submete ao Luma uni-1-max (sem refs, aspect 9:16).
    4. Polla; se NSFW de novo, anexa hard-clamp e tenta mais 2 vezes.
    5. Faz download + upload público + ``state.set_character(...)``.

    Returns:
        Dict ``{"gen_id", "provider", "local_path", "public_url",
        "cost_usd"}`` espelhando o entry persistido em
        ``state.state["character"]``.

    Raises:
        RuntimeError: 3 tentativas internas falharam (revisão manual).
    """
    cfg = load_config()
    use_mock = cfg.mock_mode
    client = mock.MockLumaAPI if use_mock else lumalabs

    # Preserva identity vars originais quando o state as tem (extensão de schema).
    char_entry = state.state.get("character") or {}
    original_vars: dict[str, Any] = dict(char_entry.get("template_vars") or {})
    merged_vars: dict[str, Any] = {**original_vars, **SAFE_CHARACTER_OVERRIDES}

    base_prompt = build_character_prompt(merged_vars)

    hard_clamp = (
        "\n\nIMPORTANT: The person is fully clothed in conservative professional "
        "attire. No skin visible beyond neck, hands, face. Modest, professional, "
        "fully covered."
    )

    total_cost = Decimal("0")
    last_exc: Exception | None = None

    for attempt in range(1, 4):
        prompt = base_prompt + (hard_clamp if attempt >= 2 else "")
        logger.info(
            "regenerate_character_conservative: tentativa %d/3 (use_mock=%s)",
            attempt,
            use_mock,
        )
        try:
            gen_id = client.submit_generation(
                prompt=prompt,
                aspect_ratio="9:16",
                model="uni-1-max",
                image_refs=None,
                web_search=False,
            )
            data = client.poll(gen_id)
            total_cost += _LUMA_CHAR_COST

            outputs = data.get("output") or []
            if not outputs or not outputs[0].get("url"):
                raise RuntimeError(
                    f"luma response sem output.url: gen_id={gen_id} data={data!r}"
                )
            output_url = outputs[0]["url"]

            # Download + upload público — reaproveita helpers da etapa 3 via
            # import lazy pra evitar ciclo de import com steps/character.py.
            from . import character as character_step

            local_path = Path("./output") / "character.png"
            character_step._download_output(output_url, local_path, use_mock)
            public_url = character_step._upload_public(
                local_path, cfg.catbox_userhash, use_mock, cfg=cfg, item_id="character_regen"
            )

            # Persiste com os template_vars usados pra que próximos regens
            # possam reaproveitar (Tier-3 sequencial — improvável mas defensivo).
            state.set_character(
                gen_id=gen_id,
                provider="lumalabs",
                local_path=str(local_path),
                public_url=public_url,
                cost_usd=total_cost,
                candidate_idx=0,
            )
            state.state["character"]["template_vars"] = merged_vars
            state.save()

            logger.info(
                "regenerate_character_conservative ok: gen_id=%s url=%s (tentativa %d, custo=%s)",
                gen_id,
                public_url,
                attempt,
                total_cost,
            )
            return dict(state.state["character"])

        except NSFWError as exc:
            total_cost += _LUMA_CHAR_COST
            last_exc = exc
            state.log_nsfw(
                phase="character",
                item_id=f"character_regen_attempt_{attempt}",
                provider="lumalabs",
                tier=3,
                failure_code=exc.raw_signal or "content_moderated",
                request_id=exc.request_id or "",
            )
            logger.warning(
                "regenerate_character_conservative: NSFW na tentativa %d (signal=%r)",
                attempt,
                exc.raw_signal,
            )
            continue

    raise RuntimeError(
        f"character regen tier-3 failed após 3 tentativas — manual review "
        f"(last_error={last_exc!r})"
    )


# ---------------------------------------------------------------------------
# Handlers públicos
# ---------------------------------------------------------------------------


def _rebuild_threshold(n_total_boards: int, cfg_override: int | None) -> int:
    """Threshold de rebuild conforme Decisão 11 — ``floor(N/3)`` por default."""
    if cfg_override is not None:
        return int(cfg_override)
    return math.floor(n_total_boards / 3)


def _persist_board_from_response(
    state: PipelineState,
    *,
    board_idx: int,
    arc_role: str,
    gen_id: str,
    data: dict,
    n_refs: int,
    cost_so_far: Decimal,
    output_dir: Path,
    use_mock: bool,
    userhash: str | None,
    cfg=None,
) -> dict[str, Any]:
    """Baixa o output do Luma, sobe pro host público e persiste o board no state.

    Usa tmpup como primário (fallback catbox) quando ``cfg`` é fornecido (D12).
    Compartilha o fluxo final de boards.py — chamado por cada tier do
    handle_nsfw_board após submit+poll bem-sucedido.

    Args:
        cost_so_far: custo acumulado das tentativas (inclui falhas anteriores).
            Adiciona o custo desta geração bem-sucedida via _board_cost(n_refs).

    Returns:
        Dict do state.boards[board_idx] persistido.

    Raises:
        APIError: response sem output[0].url.
    """
    from ..api import APIError as _APIError
    from .boards import _board_cost  # lazy — evita ciclo

    outputs = data.get("output") or []
    if not outputs or not isinstance(outputs[0], dict) or not outputs[0].get("url"):
        raise _APIError(
            f"handle_nsfw_board: response sem output[].url (board={board_idx} gen_id={gen_id})"
        )
    output_url = outputs[0]["url"]

    local_path = output_dir / f"board-{board_idx:02d}.png"
    _download_board_output(output_url, local_path, use_mock)
    public_url = _upload_public_file(
        local_path, userhash, use_mock, cfg=cfg, state=state, item_id=f"board_{board_idx}"
    )

    total_cost = cost_so_far + _board_cost(n_refs)
    state.set_board(
        idx=board_idx,
        gen_id=gen_id,
        provider="lumalabs",
        local_path=str(local_path),
        public_url=public_url,
        cost_usd=total_cost,
        arc_role=arc_role,
    )
    state.save()
    return dict(state.state.get("boards", {}).get(str(board_idx), {}))


def handle_nsfw_board(
    state: PipelineState,
    board_idx: int,
    n_total_boards: int,
    nsfw_error: NSFWError,
    original_prompt: str,
    original_refs: list[dict],
    output_dir: Path = Path("./output"),
    arc_role: str = "MAIN",
) -> dict[str, Any]:
    """Aplica os 3 tiers de retry NSFW pra board Luma.

    Args:
        state: PipelineState ativo.
        board_idx: índice 1-based do board que falhou.
        n_total_boards: total ``N`` de boards do pipeline (pra Decisão 11).
        nsfw_error: o ``NSFWError`` original capturado pelo orquestrador.
        original_prompt: prompt usado na submissão que falhou.
        original_refs: ``image_ref`` list usado na submissão.
        output_dir: diretório onde salvar o PNG local do board regenerado.
        arc_role: arc role do board (preservado em state.set_board).

    Returns:
        Dict persistido em ``state.state["boards"][board_idx]`` — inclui
        ``public_url`` (caller usa pra sanity check pós-retry).

    Raises:
        NSFWError: todas as 3 tentativas falharam OU board_idx está acima
            do threshold de rebuild (Decisão 11) e Tier-2 não resolveu.
    """
    cfg = load_config()
    use_mock = cfg.mock_mode
    client = mock.MockLumaAPI if use_mock else lumalabs

    # Custo Luma falho (NSFW) também é cobrado em alguns casos — acumula no
    # cost_so_far pra ficar fiel ao audit. _LUMA_BOARD_COST por tentativa.
    cost_so_far: Decimal = Decimal("0")

    logger.info(
        "[handle_nsfw_board] board_idx=%d N=%d original_signal=%r",
        board_idx,
        n_total_boards,
        nsfw_error.raw_signal,
    )

    # ── Tier 1 — append SAFE_OUTFIT_SUFFIX e resubmete ─────────────────────
    tier1_prompt = replace_outfit_in_prompt(original_prompt, SAFE_OUTFIT_SUFFIX)
    try:
        gen_id = client.submit_generation(
            prompt=tier1_prompt,
            aspect_ratio="9:16",
            model="uni-1-max",
            image_refs=original_refs or None,
            web_search=False,
        )
        data = client.poll(gen_id)
        logger.info("handle_nsfw_board tier-1 OK: board=%d gen_id=%s", board_idx, gen_id)
        return _persist_board_from_response(
            state,
            board_idx=board_idx,
            arc_role=arc_role,
            gen_id=gen_id,
            data=data,
            n_refs=len(original_refs or []),
            cost_so_far=cost_so_far,
            output_dir=output_dir,
            use_mock=use_mock,
            userhash=cfg.catbox_userhash,
            cfg=cfg,
        )
    except NSFWError as exc:
        cost_so_far += _LUMA_BOARD_COST
        state.log_nsfw(
            phase="board",
            item_id=f"board_{board_idx}",
            provider="lumalabs",
            tier=1,
            failure_code=exc.raw_signal or "content_moderated",
            request_id=exc.request_id or "",
        )
        logger.warning("handle_nsfw_board tier-1 NSFW: board=%d", board_idx)

    # ── Tier 2 — simplifica poses + safe outfit ────────────────────────────
    tier2_prompt = simplify_poses_in_prompt(
        replace_outfit_in_prompt(original_prompt, SAFE_OUTFIT_SUFFIX)
    )
    try:
        gen_id = client.submit_generation(
            prompt=tier2_prompt,
            aspect_ratio="9:16",
            model="uni-1-max",
            image_refs=original_refs or None,
            web_search=False,
        )
        data = client.poll(gen_id)
        logger.info("handle_nsfw_board tier-2 OK: board=%d gen_id=%s", board_idx, gen_id)
        return _persist_board_from_response(
            state,
            board_idx=board_idx,
            arc_role=arc_role,
            gen_id=gen_id,
            data=data,
            n_refs=len(original_refs or []),
            cost_so_far=cost_so_far,
            output_dir=output_dir,
            use_mock=use_mock,
            userhash=cfg.catbox_userhash,
            cfg=cfg,
        )
    except NSFWError as exc:
        cost_so_far += _LUMA_BOARD_COST
        state.log_nsfw(
            phase="board",
            item_id=f"board_{board_idx}",
            provider="lumalabs",
            tier=2,
            failure_code=exc.raw_signal or "content_moderated",
            request_id=exc.request_id or "",
        )
        logger.warning("handle_nsfw_board tier-2 NSFW: board=%d", board_idx)

    # ── Tier 3 — Decisão 11: regenera personagem se K ≤ floor(N/3) ─────────
    threshold = _rebuild_threshold(n_total_boards, cfg.nsfw_rebuild_threshold)
    if board_idx > threshold:
        logger.error(
            "handle_nsfw_board tier-3 SKIP: board_idx=%d > threshold=%d (N=%d). "
            "Aceitando falha — caller decide drop ou abort.",
            board_idx,
            threshold,
            n_total_boards,
        )
        state.log_nsfw(
            phase="board",
            item_id=f"board_{board_idx}",
            provider="lumalabs",
            tier=3,
            failure_code="rebuild_skipped_drift_accepted",
            request_id=nsfw_error.request_id or "",
        )
        raise NSFWError(
            provider="lumalabs",
            item_id=f"board_{board_idx}",
            tier=3,
            raw_signal=f"tier3-skipped-K{board_idx}>floor(N/3)={threshold}",
            request_id=nsfw_error.request_id,
        )

    logger.info(
        "handle_nsfw_board tier-3: board=%d ≤ threshold=%d — regen personagem + retry",
        board_idx,
        threshold,
    )
    regenerate_character_conservative(state)

    # Refs precisam ser reconstruídos com a nova URL do personagem.
    new_char_url = state.get_character_url()
    new_refs: list[dict] = [{"url": new_char_url}] if new_char_url else []
    # Preserva refs adicionais (prev_board, product) — eles ainda apontam
    # pras URLs corretas. O ref_position 1 (face) é o único que muda.
    for ref in (original_refs or [])[1:]:
        new_refs.append(ref)

    try:
        gen_id = client.submit_generation(
            prompt=tier2_prompt,
            aspect_ratio="9:16",
            model="uni-1-max",
            image_refs=new_refs or None,
            web_search=False,
        )
        data = client.poll(gen_id)
        state.log_nsfw(
            phase="board",
            item_id=f"board_{board_idx}",
            provider="lumalabs",
            tier=3,
            failure_code="resolved_after_character_regen",
            request_id=gen_id,
        )
        logger.info("handle_nsfw_board tier-3 OK: board=%d gen_id=%s", board_idx, gen_id)
        return _persist_board_from_response(
            state,
            board_idx=board_idx,
            arc_role=arc_role,
            gen_id=gen_id,
            data=data,
            n_refs=len(new_refs),
            cost_so_far=cost_so_far,
            output_dir=output_dir,
            use_mock=use_mock,
            userhash=cfg.catbox_userhash,
            cfg=cfg,
        )
    except NSFWError as exc:
        state.log_nsfw(
            phase="board",
            item_id=f"board_{board_idx}",
            provider="lumalabs",
            tier=3,
            failure_code=exc.raw_signal or "content_moderated",
            request_id=exc.request_id or "",
        )
        logger.error("handle_nsfw_board tier-3 NSFW: board=%d — propagando", board_idx)
        raise


def _persist_clip_from_response(
    state: PipelineState,
    *,
    clip_idx: int,
    pred_id: str,
    data: dict,
    cost_so_far: Decimal,
    output_dir: Path,
    use_mock: bool,
    userhash: str | None,
    cfg=None,
) -> dict[str, Any]:
    """Baixa o MP4 do Wavespeed, sobe pro host público e persiste o clip no state.

    Usa tmpup como primário (fallback catbox) quando ``cfg`` é fornecido (D12).
    Espelha o fluxo final de clips.py — chamado por cada tier do
    handle_nsfw_clip após submit+poll bem-sucedido.

    Returns:
        Dict persistido em state.state["clips"][clip_idx].

    Raises:
        APIError: response sem outputs[0].
    """
    from ..api import APIError as _APIError
    # Custos clip — alinhados com clips.py _COST_STANDARD/_COST_FAST.
    _COST_STANDARD = Decimal("3.60")

    outputs = (data.get("data") or {}).get("outputs") or []
    if not outputs:
        raise _APIError(
            f"handle_nsfw_clip: response sem outputs (clip={clip_idx} pred_id={pred_id})"
        )
    clip_url = outputs[0]

    local_path = output_dir / f"clip_{clip_idx}.mp4"
    _download_clip_output(clip_url, local_path, use_mock)
    public_url = _upload_public_file(
        local_path, userhash, use_mock, cfg=cfg, state=state, item_id=f"clip_{clip_idx}"
    )

    total_cost = cost_so_far + _COST_STANDARD
    state.set_clip(
        idx=clip_idx,
        gen_id=pred_id,
        provider="wavespeed",
        local_path=str(local_path),
        public_url=public_url,
        cost_usd=total_cost,
    )
    state.save()
    return dict(state.state.get("clips", {}).get(str(clip_idx), {}))


def handle_nsfw_clip(
    state: PipelineState,
    clip_idx: int,
    nsfw_error: NSFWError,
    original_prompt: str,
    board_url: str,
    output_dir: Path = Path("./output"),
) -> dict[str, Any]:
    """Aplica os 3 tiers de retry NSFW pra clip Wavespeed Seedance.

    Args:
        state: PipelineState ativo.
        clip_idx: índice 1-based do clip que falhou.
        nsfw_error: o ``NSFWError`` original.
        original_prompt: prompt usado no submit Wavespeed que falhou.
        board_url: URL pública do board fonte (input do i2v).
        output_dir: diretório onde salvar o MP4 local do clip regenerado.

    Returns:
        Dict persistido em state.state["clips"][clip_idx] — inclui
        public_url (caller usa pra sanity check pós-retry).

    Raises:
        NSFWError: tier-3 = fail-fast do pipeline.
    """
    cfg = load_config()
    use_mock = cfg.mock_mode
    ws_client = mock.MockWavespeedAPI if use_mock else wavespeed

    _COST_STANDARD = Decimal("3.60")  # custo por submit Wavespeed (gasto mesmo em NSFW)
    cost_so_far: Decimal = Decimal("0")

    logger.info(
        "[handle_nsfw_clip] clip_idx=%d original_signal=%r",
        clip_idx,
        nsfw_error.raw_signal,
    )

    # Recupera metadata do clip pra reusar duração / resolução do submit.
    clip_entry = state.state.get("clips", {}).get(str(clip_idx), {}) or {}
    duration_hint = int(clip_entry.get("duration") or 15)

    # ── Tier 1 — append SAFE_OUTFIT_SUFFIX ao prompt do clip ───────────────
    tier1_prompt = replace_outfit_in_prompt(original_prompt, SAFE_OUTFIT_SUFFIX)
    try:
        pred_id = ws_client.submit_clip(
            image=board_url,
            prompt=tier1_prompt,
            duration=duration_hint,
            aspect_ratio="9:16",
            resolution="720p",
            generate_audio=True,
        )
        data = ws_client.poll(pred_id)
        logger.info("handle_nsfw_clip tier-1 OK: clip=%d pred_id=%s", clip_idx, pred_id)
        return _persist_clip_from_response(
            state,
            clip_idx=clip_idx,
            pred_id=pred_id,
            data=data,
            cost_so_far=cost_so_far,
            output_dir=output_dir,
            use_mock=use_mock,
            userhash=cfg.catbox_userhash,
            cfg=cfg,
        )
    except NSFWError as exc:
        cost_so_far += _COST_STANDARD
        state.log_nsfw(
            phase="clip",
            item_id=f"clip_{clip_idx}",
            provider="wavespeed",
            tier=1,
            failure_code=exc.raw_signal or "content_moderated",
            request_id=exc.request_id or "",
        )
        logger.warning("handle_nsfw_clip tier-1 NSFW: clip=%d", clip_idx)

    # ── Tier 2 — regen do board anterior (Luma é mais barato) + retry ──────
    logger.info("handle_nsfw_clip tier-2: regenerando board %d via Luma", clip_idx)

    # board_idx = clip_idx (1-1 mapping board↔clip no orquestrador atual).
    board_idx = clip_idx
    n_boards = len(state.state.get("boards") or {}) or 1
    board_entry = state.state.get("boards", {}).get(str(board_idx), {}) or {}
    board_prompt = board_entry.get("prompt") or original_prompt
    board_refs: list[dict] = list(board_entry.get("image_refs") or [])
    board_arc_role = str(board_entry.get("arc_role") or "MAIN")

    try:
        # Reaproveita o handler de board com um NSFWError sintético
        # representando a rejeição corrente do clip.
        synthetic = NSFWError(
            provider="lumalabs",
            item_id=f"board_{board_idx}",
            tier=2,
            raw_signal=f"cascade-from-clip-{clip_idx}",
            request_id=nsfw_error.request_id,
        )
        handle_nsfw_board(
            state=state,
            board_idx=board_idx,
            n_total_boards=n_boards,
            nsfw_error=synthetic,
            original_prompt=board_prompt,
            original_refs=board_refs,
            output_dir=output_dir,
            arc_role=board_arc_role,
        )
    except NSFWError as exc:
        # Board regen também falhou — escala diretamente pra Tier-3 do clip,
        # não tenta resubmeter com board_url antigo.
        logger.error(
            "handle_nsfw_clip tier-2: regen do board %d falhou — escalando tier-3",
            board_idx,
        )
        state.log_nsfw(
            phase="clips",
            item_id=f"clip_{clip_idx}",
            provider="wavespeed",
            tier=3,
            failure_code="board_regen_failed",
            request_id=str(nsfw_error.request_id) if nsfw_error.request_id else "",
        )
        raise NSFWError(
            provider="wavespeed",
            item_id=f"clip_{clip_idx}",
            tier=3,
            raw_signal="board_regen_failed",
            request_id=str(nsfw_error.request_id) if nsfw_error.request_id else None,
        ) from exc

    # Resubmete o clip com o board (potencialmente novo).
    new_board_url = state.state.get("boards", {}).get(str(board_idx), {}).get("public_url") or board_url
    try:
        pred_id = ws_client.submit_clip(
            image=new_board_url,
            prompt=tier1_prompt,
            duration=duration_hint,
            aspect_ratio="9:16",
            resolution="720p",
            generate_audio=True,
        )
        data = ws_client.poll(pred_id)
        state.log_nsfw(
            phase="clip",
            item_id=f"clip_{clip_idx}",
            provider="wavespeed",
            tier=2,
            failure_code="resolved_after_board_regen",
            request_id=pred_id,
        )
        logger.info("handle_nsfw_clip tier-2 OK: clip=%d pred_id=%s", clip_idx, pred_id)
        return _persist_clip_from_response(
            state,
            clip_idx=clip_idx,
            pred_id=pred_id,
            data=data,
            cost_so_far=cost_so_far,
            output_dir=output_dir,
            use_mock=use_mock,
            userhash=cfg.catbox_userhash,
            cfg=cfg,
        )
    except NSFWError as exc:
        cost_so_far += _COST_STANDARD
        state.log_nsfw(
            phase="clip",
            item_id=f"clip_{clip_idx}",
            provider="wavespeed",
            tier=2,
            failure_code=exc.raw_signal or "content_moderated",
            request_id=exc.request_id or "",
        )
        logger.warning("handle_nsfw_clip tier-2 NSFW: clip=%d", clip_idx)

    # ── Tier 3 — falha o pipeline ──────────────────────────────────────────
    state.log_nsfw(
        phase="clip",
        item_id=f"clip_{clip_idx}",
        provider="wavespeed",
        tier=3,
        failure_code="pipeline_failed_nsfw_clip",
        request_id=nsfw_error.request_id or "",
    )
    logger.error("handle_nsfw_clip tier-3: clip=%d — falhando pipeline", clip_idx)
    raise NSFWError(
        provider="wavespeed",
        item_id=f"clip_{clip_idx}",
        tier=3,
        raw_signal="tier3-pipeline-failure",
        request_id=nsfw_error.request_id,
    )


__all__ = [
    "SAFE_OUTFIT_SUFFIX",
    "SAFE_CHARACTER_OVERRIDES",
    "replace_outfit_in_prompt",
    "simplify_poses_in_prompt",
    "regenerate_character_conservative",
    "handle_nsfw_board",
    "handle_nsfw_clip",
]
