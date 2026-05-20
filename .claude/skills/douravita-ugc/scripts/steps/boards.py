"""
Etapa 5 — Geração de N boards (1 frame 9:16 por board) via Wavespeed gpt-image-2/edit.

Provider canônico v1 (2026-05-19): Wavespeed `openai/gpt-image-2/edit`.
Luma `uni-1-max` removido (smoke 19/05 — amplificava aging mesmo com refs
anti-aging). gpt-image-2/edit preserva identidade da personagem fielmente quando
o prompt é curto (15-25 palavras) e a identidade vem 100% das refs.

Refs ordenados por convenção rígida (decisão 19/05):

- IMAGE1 (sempre): character_url — face/identity/wardrobe/cenário.
- IMAGE2 (se houver produto): product_url — label/packaging match.

gpt-image-2/edit entende a ordem `images=[IMAGE1, IMAGE2]` semanticamente
(diferente do Luma uni-1-max, que precisava de role labels prose inline).

NSFW handling: cada falha vira `NSFWError` no `poll`; handler externo em
`nsfw_retry.handle_nsfw_board` aplica os 3 tiers (outfit suffix → simplify poses →
regen character). Decisão 11 governa rebuild de boards anteriores quando o
character regenerou (K ≤ floor(N/3)).

Custo por board: estimativa $0.10/board (a confirmar via smoke real).
Pricing v0 (Luma) era $0.10 + $0.003/ref.

Spec canônica: references/specs/contracts.md (build_board_prompt,
build_board_image_refs) + references/orchestrator-spec.md (Etapa 5) +
references/prompts/boards.md (template + adaptação action por arc_role).
"""

from __future__ import annotations

import logging
import os
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
from decimal import Decimal
from pathlib import Path
from typing import Any

from .. import camera_table
from ..api import APIError, NSFWError, catbox, mock, wavespeed
from ..config import load_config
from ..state import PipelineState
from ._prompts import build_board_prompt as _render_board_template
from .nsfw_retry import handle_nsfw_board

logger = logging.getLogger(__name__)


# ---------------------------------------------------------------------------
# Custo
# ---------------------------------------------------------------------------
#
# Wavespeed gpt-image-2/edit: custo real a confirmar via smoke real.
# Pricing v0 (Luma) era $0.10 + $0.003/ref. gpt-image-2/edit não tem cobrança
# extra por ref dentro do limite de 4.
#
_BOARD_BASE_COST: Decimal = Decimal("0.10")  # estimativa pra gpt-image-2/edit
_REF_COST: Decimal = Decimal("0.00")  # gpt-image-2/edit não cobra por ref


def _board_cost(n_refs: int) -> Decimal:
    return _BOARD_BASE_COST + (_REF_COST * n_refs)


# ---------------------------------------------------------------------------
# Mapeamentos canônicos pra placeholders naturais do template gpt-image-2/edit
# (ver references/prompts/boards.md §Placeholders).
# ---------------------------------------------------------------------------

_DISTANCE_NATURAL: dict[str, str] = {
    "MACRO": "Macro close-up of hands",
    "TIGHT_CLOSE_UP": "Tight close-up",
    "MEDIUM_CLOSE_UP": "Medium close-up",
    "MEDIUM": "Medium",
    "MEDIUM_WIDE": "Medium-wide",
    "THREE_QUARTER": "Three-quarter",
    "FULL_BODY_WIDE": "Wide full-body",
}

_POV_NATURAL: dict[str, str] = {
    "SELFIE": "phone-selfie",
    "TRIPOD": "phone-on-tripod, locked-off",
}

# Prefixos a remover do `slot1.action` quando renderizado pra gpt-image-2/edit.
# A frase deve começar com verbo gerundivo (`Holding...`, `Leaning...`).
_ACTION_SUBJECT_PREFIXES: tuple[str, ...] = (
    "the woman from image1 is ",
    "the woman is ",
    "the woman ",
    "the creator is ",
    "the creator ",
    "she is ",
    "she ",
)


def _adapt_action_for_gpt2(action: str, produto_nome: str) -> str:
    """Adapta `camera_table.action` (calibrado pra Luma) pro template gpt-image-2/edit.

    Transformações (ver boards.md §"Adaptação de slot1.action"):
    1. Substituir `the product` (case-insensitive) por `the {produto_nome} pote from IMAGE2`.
    2. Remover prefixos do sujeito (`the woman`, `she is`, etc) — frase começa com verbo.
    3. Capitalize primeira letra do resultado.
    """
    text = action.strip()
    # 1. substituição do produto (case-insensitive)
    lower = text.lower()
    needle = "the product"
    replacement = f"the {produto_nome} pote from IMAGE2"
    out_parts: list[str] = []
    i = 0
    while i < len(text):
        if lower.startswith(needle, i):
            out_parts.append(replacement)
            i += len(needle)
        else:
            out_parts.append(text[i])
            i += 1
    text = "".join(out_parts)

    # 2. remover prefixo de sujeito (case-insensitive)
    lower = text.lower()
    for prefix in _ACTION_SUBJECT_PREFIXES:
        if lower.startswith(prefix):
            text = text[len(prefix):]
            break

    # 3. capitalize primeira letra
    if text:
        text = text[0].upper() + text[1:]
    return text


# ---------------------------------------------------------------------------
# Template vars do board
# ---------------------------------------------------------------------------
#
# `references/prompts/boards.md` (v1 gpt-image-2/edit) exige 3 placeholders:
#   slot1_action_short, slot1_distance_natural, slot1_pov_natural.
#
# Os 12 placeholders antigos (setting_*, product_*, slot1_camera_motion,
# slot1_hand_allocation, slot1_emotional_beat, etc) NÃO entram mais no prompt —
# refs cuidam de identidade, cenário, produto, outfit e luz.
#
# Política anti-aging-drift (smoke real 19/05): texto descreve só ação física.
# Toda identidade (face/idade/cabelo/wardrobe), cenário (cozinha/luz) e produto
# (label/formato) vêm 100% das image refs. Descrever identidade no texto
# degrada o output mesmo com refs corretas.


# Regex pra strip de menções ao produto quando product_visible=False.
# Cobre "the X jar from IMAGE2", "the X pote", "holding/showing the X", etc.
# Conservador — só remove fragmentos que claramente mencionam o produto.
_PRODUCT_PATTERNS_TO_STRIP: tuple[str, ...] = (
    r"\s*holding\s+the\s+[A-Za-z]+\s+(jar|pote|container)\s+from\s+IMAGE2\s*",
    r"\s*the\s+[A-Za-z]+\s+(jar|pote|container)\s+from\s+IMAGE2\s*",
    r"\s*(jar|pote|container)\s+from\s+IMAGE2\s*",
    r"\s*IMAGE2\s*",
)


def _strip_product_mentions(action: str, produto_nome: str) -> str:
    """Remove menções ao produto da `visual_action` quando produto não está visível.

    Defensivo: a regra hoje é que o LLM monologue NÃO menciona produto em
    chunks HOOK/MAIN/APPLY (ver `references/prompts/monologue.md`). Esta função
    é o segundo cinto de segurança — se o LLM slip, removemos antes do template.
    """
    import re
    text = action
    # Strip frases inteiras de "holding/showing/extending the X jar..."
    for pat in _PRODUCT_PATTERNS_TO_STRIP:
        text = re.sub(pat, " ", text, flags=re.IGNORECASE)
    # Strip nome cru do produto
    text = re.sub(rf"\b{re.escape(produto_nome)}\b", "", text, flags=re.IGNORECASE)
    # Strip "the " órfão seguido de pontuação/EOL (fragmento "Holding the , ...")
    text = re.sub(r"\b(holding|showing|extending|grabbing|pointing\s+at|presenting)\s+the\s*([,\.;]|$)", r"\2", text, flags=re.IGNORECASE)
    # Strip palavras-pote órfãs ("jar", "pote", "container") sem qualificador
    text = re.sub(r"\b(the\s+)?(jar|pote|container)\b\s*([,\.;]|$)", r"\3", text, flags=re.IGNORECASE)
    # Normalize whitespace + pontuação
    text = re.sub(r"\s+,", ",", text)
    text = re.sub(r"\s+\.", ".", text)
    text = re.sub(r",\s*,", ",", text)
    text = re.sub(r"\s+", " ", text).strip(" ,.")
    # Capitalize first letter
    if text:
        text = text[0].upper() + text[1:]
    return text


def _looks_broken(action: str) -> bool:
    """True se o action ficou inutilizável após o strip — fragmentos curtos
    ou só com conectivos (the/a/and). Caller cai pra camera-table fallback.
    """
    if not action or len(action.split()) < 4:
        return True
    # "the , smiling curiously" type fragments
    if re.search(r"\bthe\s*[,\.]", action, flags=re.IGNORECASE):
        return True
    return False


def _inject_image2_lock(action: str, produto_nome: str) -> str:
    """Injeta âncora 'from IMAGE2' no nome do produto na action, evitando duplicação
    de 'jar/pote' quando a palavra já aparece logo após o nome.
    """
    if "IMAGE2" in action or produto_nome.lower() not in action.lower():
        return action
    # Detecta se "jar"/"pote" já aparece logo após o nome — usa parenthetical pra
    # evitar "Creatina Douravita jar from IMAGE2 jar".
    import re
    pattern_with_noun = re.compile(
        rf"\b{re.escape(produto_nome)}\s+(jar|pote|container)\b",
        re.IGNORECASE,
    )
    if pattern_with_noun.search(action):
        # Já tem "Creatina X jar" — só anexa (from IMAGE2) após o noun.
        return pattern_with_noun.sub(
            lambda m: f"{produto_nome} {m.group(1)} (from IMAGE2)",
            action,
            count=1,
        )
    # Sem noun adjacente — injeta "jar from IMAGE2" depois do nome.
    return re.sub(
        rf"\b{re.escape(produto_nome)}\b",
        f"{produto_nome} jar from IMAGE2",
        action,
        count=1,
        flags=re.IGNORECASE,
    )


def _build_template_vars(
    arc_role: str,
    monologue_chunk: dict[str, Any] | None,
    state: PipelineState | None,
    briefing: dict[str, Any],
    *,
    product_visible: bool = True,
) -> dict[str, str]:
    """Monta o dict de placeholders para `_render_board_template` (template v1
    gpt-image-2/edit).

    Args:
        arc_role: HOOK / MAIN / REVEAL / APPLY / CLOSER / FULL_ARC / ...
        monologue_chunk: chunk do monólogo (apenas logado, não entra no prompt).
        state: PipelineState ativo (mantido na assinatura para compat — identidade
            do personagem vem 100% das refs, não do prompt).
        briefing: dict do briefing.yaml validado (Etapa 0). DEVE conter `produto`
            com `nome` (usado pra adaptar `the product` → `the {nome} pote from IMAGE2`).
        product_visible: se False, o produto NÃO aparece neste board. Strip de
            menções ao produto da action + product_phrase vazia. Default True
            (back-compat com chamadores legados).

    Returns:
        Dict com 4 chaves: `slot1_action_short`, `slot1_distance_natural`,
        `slot1_pov_natural`, `product_phrase`. Cadência vem de
        `camera_table.get_slot(arc_role, 1)` — fonte canônica em
        `references/specs/camera-table.yaml`.

    Raises:
        KeyError: briefing sem `produto.nome`.
        camera_table.CameraTableError: arc_role desconhecido / slot inválido.
    """
    slot1 = camera_table.get_slot(arc_role, 1)
    produto_nome = briefing["produto"]["nome"]

    # v3.3 (2026-05-19): se o chunk tem `visual_action`, é a FONTE DE VERDADE
    # pra ação física do board — o monologue writer já compõe a cena narrativa.
    # Caímos no `slot1.action` da camera-table (descrição genérica de pose) só
    # como fallback pra runs legacy sem visual_action.
    if monologue_chunk is not None:
        visual_action_raw = (monologue_chunk.get("visual_action") or "").strip()
    else:
        visual_action_raw = ""

    if visual_action_raw:
        if product_visible:
            # Trava IMAGE2 lock no nome do produto (sem duplicar 'jar' se já existe).
            action = _inject_image2_lock(visual_action_raw, produto_nome)
        else:
            # Strip defensivo de menções ao produto que o LLM possa ter slipado.
            stripped = _strip_product_mentions(visual_action_raw, produto_nome)
            if _looks_broken(stripped):
                # Strip quebrou a frase — fallback pra camera-table action stripped.
                logger.info(
                    "board template_vars: arc_role=%s strip quebrou visual_action — "
                    "fallback camera-table", arc_role,
                )
                action = _strip_product_mentions(slot1["action"], produto_nome)
                for prefix in _ACTION_SUBJECT_PREFIXES:
                    if action.lower().startswith(prefix):
                        action = action[len(prefix):]
                        break
                if action:
                    action = action[0].upper() + action[1:]
            else:
                action = stripped
        logger.info(
            "board template_vars: arc_role=%s product_visible=%s visual_action=%r",
            arc_role, product_visible, action[:120],
        )
    else:
        if product_visible:
            action = _adapt_action_for_gpt2(slot1["action"], produto_nome)
        else:
            # Fallback sem produto: usa camera-table action stripped
            action = _strip_product_mentions(slot1["action"], produto_nome)
            for prefix in _ACTION_SUBJECT_PREFIXES:
                if action.lower().startswith(prefix):
                    action = action[len(prefix):]
                    break
            if action:
                action = action[0].upper() + action[1:]
        logger.info(
            "board template_vars: arc_role=%s product_visible=%s fallback action=%r",
            arc_role, product_visible, action[:120],
        )

    # product_phrase: literal de lock IMAGE2 quando produto visível; vazio caso contrário.
    if product_visible:
        product_phrase = (
            f"The {produto_nome} jar in her hand matches IMAGE2 exactly — "
            f"same label, same colors, same typography, same shape, same cap, "
            f"same proportions across all frames where it appears."
        )
    else:
        product_phrase = ""

    return {
        "slot1_action_short": action,
        "slot1_distance_natural": _DISTANCE_NATURAL[slot1["distance"]],
        "slot1_pov_natural": _POV_NATURAL[slot1["pov"]],
        "product_phrase": product_phrase,
    }


# ---------------------------------------------------------------------------
# Public helpers — refs + role labels
# ---------------------------------------------------------------------------


# Arc_roles onde o produto APARECE visualmente. Decisão 12 (2026-05-20):
# pote-em-todo-clip era bug — pote tem que aparecer só nos momentos "show",
# não saturar a marca em todo board. REVEAL = primeira aparição, CLOSER/CTA
# = última. APPLY+CLOSER e FULL_ARC compactam reveal+cta no mesmo chunk.
_PRODUCT_VISIBLE_ARC_ROLES: frozenset[str] = frozenset({
    "REVEAL",
    "CLOSER",
    "APPLY+CLOSER",
    "FULL_ARC",
})


def _product_visible_for_board(state: PipelineState, board_idx: int) -> bool:
    """True se o board K deve incluir o produto visualmente.

    Decide pelo `arc_role` do chunk K do monólogo (1-indexed). Quando o monólogo
    ainda não foi gerado (ex: testes), default conservador = False.
    """
    chunks = (state.state.get("monologue") or {}).get("chunks") or []
    if not (1 <= board_idx <= len(chunks)):
        return False
    chunk = chunks[board_idx - 1]
    if not isinstance(chunk, dict):
        return False
    arc_role = (chunk.get("arc_role") or "").upper()
    return arc_role in _PRODUCT_VISIBLE_ARC_ROLES


def build_board_image_refs(state: PipelineState, board_idx: int) -> list[str]:
    """Constrói a lista `images` ordenada para `wavespeed.submit_image_edit`.

    Política de refs (revisão 20/05 — produto per-arc_role):

    - IMAGE1 (sempre): character URL — face/identity/cenário/luz.
    - IMAGE2 (sse `_product_visible_for_board(state, board_idx)`): produto — label match.
      Apenas em arc_roles REVEAL, CLOSER, APPLY+CLOSER, FULL_ARC. Outros chunks
      ficam sem o produto pra esconder a marca e construir curiosity.

    Retorna `list[str]` (URLs públicas) — formato esperado pelo
    `wavespeed.submit_image_edit(images=[...])`. Diferente do payload Luma
    antigo (`list[dict]` com `{"url": ...}`).

    Convenção anterior (Luma) usava `prev_board_url` (board K-1) como
    ref_position 2 para continuidade de kitchen/lighting/wardrobe. Smoke test
    19/05 mostrou drift cumulativo de idade: board K herdava a aparência
    envelhecida do board K-1, que herdava do K-2 ... compounding 3-5 anos por
    step. Solução: ancorar SEMPRE no character original. Continuidade de
    cenário vem do background do próprio character_url. `board_idx` mantido na
    assinatura para compat (pode reintroduzir multi-ref policies depois).

    Raises:
        RuntimeError: character ausente.
    """
    character_url = state.get_character_url()
    if not character_url:
        raise RuntimeError(
            "build_board_image_refs called before character keyframe"
        )

    refs: list[str] = [character_url]

    if _product_visible_for_board(state, board_idx):
        product_url = state.get_product_url()
        if product_url:
            refs.append(product_url)

    return refs


def role_labels_text(refs: list[Any]) -> str:
    """[DEPRECATED] Role labels prose — específico do Luma `uni-1-max`.

    Wavespeed `gpt-image-2/edit` entende a ordem `images=[IMAGE1, IMAGE2]`
    semanticamente — não precisa de role labels prose injetados no prompt.
    Mantido pra retrocompat (orchestrator-spec.md ainda referencia em paths
    legados). NÃO concatenar o retorno desta função ao prompt do template v1.

    Aceita tanto `list[dict]` (Luma legacy) quanto `list[str]` (gpt-image-2).
    """
    logger.debug(
        "role_labels_text: DEPRECATED — provider canônico v1 é gpt-image-2/edit, "
        "que não usa role labels prose. refs=%d", len(refs),
    )
    n = len(refs)
    if n == 0:
        return ""
    if n > 3:
        logger.warning(
            "role_labels_text: %d refs passados — convencionamos máx 3 (face/prev/product). "
            "Labels só para os 3 primeiros; refs extras ficam sem rótulo prose.",
            n,
        )
        n = 3

    # Multi-Reference Fusion labels (Luma Uni-1 official template).
    # Política revisada 19/05: refs = [character, product?]. Sem prev_board —
    # evita cascading aging. Cada board variação fresca do MESMO char original.
    parts: list[str] = []

    parts.append(
        "IMAGE1 (CHARACTER): The woman in this image. Render her with the exact "
        "same face, same age, same hair, same skin tone and same wardrobe as "
        "IMAGE1 — a fresh photo of the same person, in the same apartment, on "
        "the same day."
    )

    if n >= 2:
        parts.append(
            "IMAGE2 (PRODUCT): The exact product bottle. Match the label colors, "
            "typography, bottle shape and cap from IMAGE2. The label stays "
            "readable and faces the lens."
        )

    return "\n\n".join(parts)


# ---------------------------------------------------------------------------
# Geração de 1 board (interna)
# ---------------------------------------------------------------------------


def _generate_one_board(
    state: PipelineState,
    board_idx: int,
    n_boards: int,
    arc_role: str,
    monologue_chunk: dict[str, Any] | None,
    output_dir: Path,
    mock_mode: bool,
    briefing: dict[str, Any],
) -> None:
    """Submete N candidatos do board em paralelo, escolhe o primeiro completo OK,
    baixa, hospeda e persiste no `state`.

    N controlado por env var BOARDS_CANDIDATES_PER (default 2). Permite over-generation
    pra reduzir chance de output ruim/feio (sem seed no Luma, drift visual é alto).

    Levanta `NSFWError` se TODOS os candidatos forem moderados (caller decide tier).
    """
    candidates_n = max(1, int(os.environ.get("BOARDS_CANDIDATES_PER", "2")))

    # 1. Build template vars + render prompt do template fenced (15-25 palavras).
    product_visible = _product_visible_for_board(state, board_idx)
    template_vars = _build_template_vars(
        arc_role, monologue_chunk, state=state, briefing=briefing,
        product_visible=product_visible,
    )
    full_prompt = _render_board_template(template_vars)

    # 2. Refs ordenados: [character_url, product_url?] — list[str] pra
    #    wavespeed.submit_image_edit(images=...). gpt-image-2/edit entende a
    #    ordem semanticamente, sem precisar de role labels prose no prompt.
    refs = build_board_image_refs(state, board_idx)

    logger.info(
        "[ 5/9 ] board %d/%d arc_role=%s refs=%d candidates=%d "
        "provider=wavespeed-gpt-image-2 submitting…",
        board_idx,
        n_boards,
        arc_role,
        len(refs),
        candidates_n,
    )

    # 3. Submit N candidatos em paralelo, poll, pegar primeiro completed.
    # v3.3 (2026-05-19): retry interno pra "Could not download the input" —
    # esse erro do Wavespeed é transient (catbox ocupado), o URL volta
    # ficar acessível em 5-15s. Sem retry, board aborta e $0.40 perdidos.
    def _is_url_fetch_error(exc: Exception) -> bool:
        msg = str(exc).lower()
        return "could not download" in msg or "url is reachable" in msg

    def _submit_one(_idx: int) -> tuple[str, dict[str, Any] | None, Exception | None]:
        import time as _time
        max_url_retries = 3
        backoff = 5.0
        last_err: Exception | None = None
        for attempt in range(max_url_retries + 1):
            try:
                if mock_mode:
                    gid = mock.MockWavespeedAPI.submit_clip(
                        image=refs[0],
                        prompt=full_prompt,
                        duration=0,  # ignorado no mock
                    )
                    resp = mock.MockWavespeedAPI.poll(gid)
                else:
                    gid = wavespeed.submit_image_edit(
                        prompt=full_prompt,
                        images=refs,
                        aspect_ratio="9:16",
                        output_format="png",
                    )
                    resp = wavespeed.poll(gid)
                return gid, resp, None
            except NSFWError as exc:
                return "<error>", None, exc  # NSFW não é transient — sai
            except APIError as exc:
                last_err = exc
                if attempt < max_url_retries and _is_url_fetch_error(exc):
                    logger.warning(
                        "board %d candidate %d: URL fetch error (attempt %d/%d), "
                        "retrying in %.0fs — %s",
                        board_idx, _idx, attempt + 1, max_url_retries + 1,
                        backoff, str(exc)[:160],
                    )
                    _time.sleep(backoff)
                    backoff *= 1.5
                    continue
                return "<error>", None, exc
        return "<error>", None, last_err

    results: list[tuple[str, dict[str, Any] | None, Exception | None]] = []
    with ThreadPoolExecutor(max_workers=candidates_n) as pool:
        futures = [pool.submit(_submit_one, i) for i in range(candidates_n)]
        for fut in as_completed(futures):
            results.append(fut.result())

    # Acumula custo de TODOS os submits (provider raramente refunda; tracking honesto).
    # gpt-image-2/edit: ~$0.10/imagem estimado (a confirmar via pricing real Wavespeed).
    total_cost = _board_cost(len(refs)) * Decimal(str(len(results)))

    # Pega primeiro candidato bem-sucedido.
    chosen = next(((gid, resp) for gid, resp, err in results if err is None and resp), None)
    if chosen is None:
        # Todos falharam — re-raise o primeiro NSFW se houver, senão primeiro erro
        nsfw_errors = [err for _, _, err in results if isinstance(err, NSFWError)]
        if nsfw_errors:
            raise nsfw_errors[0]
        raise [err for _, _, err in results if err][0]

    gen_id, response = chosen
    logger.info("[ 5/9 ] board %d: %d/%d candidatos completed, escolhido gen_id=%s",
                board_idx, sum(1 for _, r, e in results if e is None), candidates_n, gen_id)

    # 4. Extrair URL de output (Wavespeed envelope: data.outputs[0] é string URL).
    wdata = response.get("data") or {}
    woutputs = wdata.get("outputs") or []
    if not woutputs or not isinstance(woutputs[0], str):
        raise APIError(
            f"gpt-image-2/edit board {board_idx}: response sem data.outputs[0] string "
            f"(gen_id={gen_id})"
        )
    output_url = woutputs[0]

    # 5. Baixar PNG para disco local.
    output_dir.mkdir(parents=True, exist_ok=True)
    local_path = output_dir / f"board-{board_idx:02d}.png"

    if mock_mode:
        # MockWavespeedAPI já gravou placeholder em /tmp/<pred_id>.mp4 — mas
        # boards são PNG. Garantimos um PNG válido placeholder no destino.
        mock_src = Path(output_url[len("file://"):] if output_url.startswith("file://") else output_url)
        if mock_src.exists() and mock_src.suffix.lower() == ".png":
            local_path.write_bytes(mock_src.read_bytes())
        else:
            local_path.write_bytes(mock._TINY_PNG)
    else:
        # gpt-image-2/edit retorna URL pública direta — baixa via requests
        # (mesmo padrão do character.py com IMAGE_MODEL=gpt-image-2).
        import requests as _rq
        _r = _rq.get(output_url, timeout=75)
        _r.raise_for_status()
        local_path.write_bytes(_r.content)

    # 6. Subir pro catbox (URL pública permanente, exigida pelo Wavespeed downstream).
    cfg = load_config()
    if mock_mode:
        public_url = mock.mock_upload_file(local_path, userhash=cfg.catbox_userhash)
    else:
        public_url = catbox.upload_file(local_path, userhash=cfg.catbox_userhash)

    # 7. Persistir no state (atômico — saída para resume).
    # cost = soma de todos N candidatos submetidos (computado lá em cima)
    state.set_board(
        idx=board_idx,
        gen_id=gen_id,
        provider="wavespeed-gpt-image-2",
        local_path=str(local_path),
        public_url=public_url,
        cost_usd=total_cost,
        arc_role=arc_role,
    )

    logger.info(
        "[ 5/9 ] board %d/%d ✓ gen_id=%s url=%s cost=$%s",
        board_idx,
        n_boards,
        gen_id,
        public_url,
        total_cost,
    )


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------


def run(
    state: PipelineState,
    n_boards: int,
    arc_roles: list[str],
    monologue_chunks: list[dict],
    output_dir: Path = Path("./output"),
) -> None:
    """Etapa 5 — gera N boards sequencialmente via Lumalabs uni-1-max.

    Sequencial (não paralelo) porque board K>1 depende do `public_url` do
    board K-1 (ref_position 2). Cada board persiste no state imediatamente
    via `state.set_board(...)`, então `--resume` pula apenas os já feitos.

    Em MOCK_MODE substitui chamadas Luma + catbox por stubs (`api.mock`).

    Tratamento NSFW: `NSFWError` (~5% no mock) é despachado para
    `nsfw_retry.handle_nsfw_board(state, board_idx)`, que aplica os 3 tiers
    (outfit suffix → simplify poses → regen character + threshold Decisão 11).
    O handler é responsável por persistir o board no state — após retorno
    bem-sucedido, o loop segue. Se o handler também falhar, propaga.

    Args:
        state: PipelineState ativo (character + monologue + product já feitos).
        n_boards: quantidade total de boards (= len(arc_roles)).
        arc_roles: 1 entry por board (HOOK/MAIN/REVEAL/APPLY/CLOSER/...).
        monologue_chunks: list[dict] do monólogo board-aligned — cada chunk
            traz `{board_id, arc_role, dialogue_pt_br, tone, estimated_seconds}`.
        output_dir: diretório para gravar os PNGs locais. Default `./output`.

    Raises:
        ValueError: tamanhos inconsistentes entre N, arc_roles, monologue_chunks.
        RuntimeError: pré-requisitos ausentes (character/product no state).
        NSFWError: handler de tier-3 falhou (cascade NSFW irrecuperável).
        APIError: erro Luma/catbox irrecuperável após retries internos.
    """
    if len(arc_roles) != n_boards:
        raise ValueError(
            f"arc_roles ({len(arc_roles)}) != n_boards ({n_boards})"
        )
    if len(monologue_chunks) != n_boards:
        raise ValueError(
            f"monologue_chunks ({len(monologue_chunks)}) != n_boards ({n_boards})"
        )
    if not state.get_character_url():
        raise RuntimeError(
            "Etapa 5 chamada sem character keyframe — rode etapa 3 antes"
        )

    briefing = state.get_briefing()
    if briefing is None:
        raise RuntimeError(
            "boards step requires briefing — run Etapa 0 first"
        )

    cfg = load_config()
    output_dir = Path(output_dir)

    logger.info(
        "[ 5/9 ] Gerando %d boards sequencialmente (mock=%s)…",
        n_boards,
        cfg.mock_mode,
    )

    for k in range(1, n_boards + 1):
        # Resume: pula boards já persistidos.
        existing = state.state.get("boards", {}).get(str(k))
        if existing and existing.get("public_url"):
            logger.info(
                "[ 5/9 ] board %d/%d ⏭ já gerado (resume): %s",
                k,
                n_boards,
                existing["public_url"],
            )
            continue

        arc_role = arc_roles[k - 1]
        chunk = monologue_chunks[k - 1] if k - 1 < len(monologue_chunks) else None

        try:
            _generate_one_board(
                state=state,
                board_idx=k,
                n_boards=n_boards,
                arc_role=arc_role,
                monologue_chunk=chunk,
                output_dir=output_dir,
                mock_mode=cfg.mock_mode,
                briefing=briefing,
            )
        except NSFWError as exc:
            logger.warning(
                "[ 5/9 ] board %d NSFW (signal=%r) — despachando para nsfw_retry",
                k,
                exc.raw_signal,
            )
            # Re-deriva prompt + refs (mesma construcao de _generate_one_board)
            # para passar contexto ao handler. Cheap o suficiente — sem
            # network/IO pesado, so dict + template render. gpt-image-2/edit
            # não usa role labels prose — prompt = template renderizado direto.
            template_vars = _build_template_vars(
                arc_role, chunk, state=state, briefing=briefing,
                product_visible=_product_visible_for_board(state, k),
            )
            original_prompt = _render_board_template(template_vars)
            refs = build_board_image_refs(state, k)
            # Handler aplica os 3 tiers e persiste o board (ou levanta se cascade falhar).
            handle_nsfw_board(
                state,
                k,
                n_boards,
                exc,
                original_prompt,
                refs,
                output_dir=output_dir,
                arc_role=arc_role,
            )

            # Sanity check pós-handler — board deve estar no state agora.
            confirmed = state.state.get("boards", {}).get(str(k))
            if not confirmed or not confirmed.get("public_url"):
                raise RuntimeError(
                    f"nsfw_retry.handle_nsfw_board não persistiu board {k} "
                    f"(state.boards[{k}] sem public_url)"
                )

    state.mark_step("boards")
    logger.info("[ 5/9 ] Todos os %d boards prontos ✓", n_boards)


def build_board_prompt(
    state: PipelineState,
    board_idx: int,
    arc_role: str,
) -> str:
    """Renderiza o prompt do board (v1 gpt-image-2/edit — sem role labels prose).

    Wrapper de alto nível canônico (contracts.md). Provider canônico v1 é
    `wavespeed.submit_image_edit`, que entende a ordem `images=[IMAGE1, IMAGE2]`
    semanticamente — não precisa de role labels prose injetados no prompt
    (diferente do Luma `uni-1-max`, removido em 19/05).

    Args:
        state: PipelineState ativo (precisa do character + boards prévios).
        board_idx: índice 1-based do board (mantido na assinatura pra compat).
        arc_role: HOOK / MAIN / REVEAL / APPLY / CLOSER / FULL_ARC / etc.

    Returns:
        Prompt final (15-25 palavras) pronto pra `wavespeed.submit_image_edit`.

    Raises:
        RuntimeError: state sem briefing (Etapa 0 não rodou).
    """
    briefing = state.get_briefing()
    if briefing is None:
        raise RuntimeError(
            "build_board_prompt requires briefing — run Etapa 0 first"
        )
    # monologue_chunk é None: o prompt do board NÃO usa diálogo (visual-only).
    # Identidade vem das refs; cadência vem de arc_role + camera_table.
    template_vars = _build_template_vars(
        arc_role, None, state=state, briefing=briefing,
        product_visible=_product_visible_for_board(state, board_idx),
    )
    return _render_board_template(template_vars)


__all__ = [
    "run",
    "build_board_image_refs",
    "build_board_prompt",
    "role_labels_text",
]
