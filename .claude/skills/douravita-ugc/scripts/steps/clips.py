"""
Etapa 6 — Geração dos clips Seedance 2.0 i2v via Wavespeed.

Para cada board ``k`` (1..N) este módulo:

1. Lê a URL pública do board (input image) e o chunk de monólogo
   correspondente (``dialogue_pt_br``, ``tone``, ``arc_role``).
2. Deriva ``template_vars`` aplicando o pacing canônico da Decisão 9
   (visual sutil, ações restritas, ambient kitchen) e renderiza o prompt
   via ``build_clip_prompt``.
3. Roda o pre-flight ``seedance_lint`` no prompt — qualquer FAIL aborta
   o clip antes de gastar crédito Wavespeed (custo ~$3/clip).
4. Monta o payload Wavespeed (``build_clip_payload``) e submete; polla;
   trata NSFW via ``nsfw_retry.handle_nsfw_clip``; baixa MP4; sobe pra
   catbox e registra em ``state.set_clip``.

Concurrency: até ``config.max_concurrent_videos`` clips em paralelo.
Custo: ~$3.24/clip standard, ~$2.70/clip fast (Seedance 2.0 Fast).
(Custos atualizados 2026-05-18 após smoke test real — antes ~$3.60/$3.00.)

Spec canônica:
- ``references/specs/contracts.md`` (``build_clip_prompt``, ``build_clip_payload``)
- ``references/orchestrator-spec.md`` (Etapa 6)
- ``references/prompts/clips.md`` (template + diálogo inline)
- ``references/specs/decisions.md`` (Decisão 9 pacing, Decisão 11 NSFW)
- ``scripts/lint/seedance_lint.py`` (lint pré-submissão)
"""

from __future__ import annotations

import logging
import os
from concurrent.futures import ThreadPoolExecutor, as_completed
from decimal import Decimal
from pathlib import Path
from typing import Any

from .. import camera_table
from ..api import APIError, NSFWError, catbox, mock, wavespeed
from ..api.upload import upload_with_fallback
from ..config import load_config
from ..lint.seedance_lint import lint as seedance_lint
from ..lint.seedance_lint import verdict_of as seedance_verdict
from ..state import PipelineState
from ._prompts import build_clip_prompt

logger = logging.getLogger(__name__)

try:
    # Implementação real vive em ``scripts/steps/nsfw_retry.py``; pode ainda
    # não estar pronta se rodando em paralelo. Fallback no-op marca Tier-3.
    from .nsfw_retry import handle_nsfw_clip  # type: ignore[attr-defined]
except ImportError:  # pragma: no cover — defensive durante co-desenvolvimento
    def handle_nsfw_clip(state: "PipelineState", clip_idx: int) -> None:  # noqa: D401
        """Fallback inerte enquanto ``nsfw_retry.handle_nsfw_clip`` não existe."""
        logger.warning(
            "handle_nsfw_clip não implementado — clip %d marcado Tier-3 sem retry",
            clip_idx,
        )


# ---------------------------------------------------------------------------
# Constantes
# ---------------------------------------------------------------------------

# Custo POR SEGUNDO Wavespeed Seedance 2.0 i2v 720p 9:16.
# Atualizado 2026-05-19: o smoke v1 hardcodava $3.24 por clip de 15s, mas a
# cobrança é proporcional à duração. Como o pipeline v3 usa clips de 8s
# (default) com possíveis remainders 5-15s, o cost agora é calculado por segundo.
# 15s standard = $3.24 / 15 = $0.216/s; fast = $2.70 / 15 = $0.180/s.
_COST_PER_SECOND_STANDARD: Decimal = Decimal("0.216")
_COST_PER_SECOND_FAST: Decimal = Decimal("0.180")

# Model variants aceitos pela Wavespeed Seedance 2.0 i2v.
_VARIANT_STANDARD: str = "bytedance/seedance-2.0/image-to-video"
_VARIANT_FAST: str = "bytedance/seedance-2.0-fast/image-to-video"
_VARIANT_KLING: str = "kwaivgi/kling-v3.0-std/image-to-video"
_VARIANT_LTX: str = "wavespeed-ai/ltx-2.3/image-to-video"

# Permite override do model standard via env var VIDEO_MODEL pra A/B testing.
# Valores aceitos: "seedance" (default), "seedance-fast", "kling", "ltx".
_VIDEO_MODEL_OVERRIDE = os.environ.get("VIDEO_MODEL", "").lower().strip()
if _VIDEO_MODEL_OVERRIDE == "kling":
    _VARIANT_STANDARD = _VARIANT_KLING
elif _VIDEO_MODEL_OVERRIDE == "ltx":
    _VARIANT_STANDARD = _VARIANT_LTX
elif _VIDEO_MODEL_OVERRIDE == "seedance-fast":
    _VARIANT_STANDARD = _VARIANT_FAST

# Parâmetros fixos do payload (alinhados com clips.md "API params").
# ``_DURATION`` é o default por clip — v3 (2026-05-19): trocado de 15s pra 8s.
# Quando ``briefing.video.duration_s`` não é múltiplo de 8, ``_distribute_durations``
# recalcula a duração por clip para casar com o total. Custo por clip é
# proporcional à duração — Wavespeed cobra $0.216/s (standard) / $0.180/s (fast).
_DURATION: int = 8
_MIN_CLIP_DURATION: int = 5  # piso do Seedance i2v (rejeita <5s)
_MAX_CLIP_DURATION: int = 15  # teto do Seedance i2v (rejeita >15s)
_ASPECT_RATIO: str = "9:16"
_RESOLUTION: str = "720p"
_GENERATE_AUDIO: bool = True


def _submit_clip_dispatch(
    *,
    client: Any,
    use_mock: bool,
    payload: dict[str, Any] | None,
    board_url: str,
    prompt: str,
    duration_s: int,
    aspect_ratio: str,
    resolution: str,
    generate_audio: bool,
    variant: str,
    extra_refs: list[str],
    state: PipelineState | None,
    clip_idx: int,
) -> tuple[str, str]:
    """Decisão 14 — escolhe submit_clip (single) ou submit_reference_clip (multi).

    Se `extra_refs` vazio → submit_clip (i2v) com endpoint_used="image-to-video".
    Se não-vazio → tenta submit_reference_clip (reference-to-video) primeiro;
    se cair em APIError 4xx persistente, fallback automático pra submit_clip
    (endpoint_used="image-to-video (fallback)") + log_warning em state.

    Returns:
        (pred_id, endpoint_used) — endpoint_used já formatado pra state.set_clip().
    """
    # Sem extras → caminho legacy, idêntico ao original.
    if not extra_refs:
        if use_mock:
            pid = client.submit_clip(
                image=board_url, prompt=prompt, duration=duration_s,
                aspect_ratio=aspect_ratio, resolution=resolution,
                generate_audio=generate_audio,
            )
        else:
            pid = client.submit_clip(
                image=board_url, prompt=prompt, duration=duration_s,
                aspect_ratio=aspect_ratio, resolution=resolution,
                generate_audio=generate_audio, model_variant=variant,
            )
        return pid, "image-to-video"

    # Com extras → tenta reference-to-video (endpoint otimista, Decisão 14).
    # Mapeia o variant fast/standard pra reference-to-video correspondente.
    ref_variant = variant.replace(
        "/image-to-video", "/reference-to-video"
    )
    try:
        if use_mock:
            pid = client.submit_reference_clip(
                first_frame_url=board_url, reference_images=extra_refs,
                prompt=prompt, duration=duration_s,
                aspect_ratio=aspect_ratio, resolution=resolution,
                generate_audio=generate_audio,
            )
        else:
            pid = client.submit_reference_clip(
                first_frame_url=board_url, reference_images=extra_refs,
                prompt=prompt, duration=duration_s,
                aspect_ratio=aspect_ratio, resolution=resolution,
                generate_audio=generate_audio, model_variant=ref_variant,
            )
        return pid, "reference-to-video"
    except APIError as exc:
        # Fallback automático: tenta i2v single-ref ignorando extras
        msg = (
            f"reference-to-video falhou ({exc}); fallback para image-to-video. "
            f"extras={len(extra_refs)} ignorados pra este clip."
        )
        logger.warning("[clip %d] %s", clip_idx, msg)
        if state is not None:
            state.log_warning("clips", clip_idx, "multiref_fallback", msg)
        if use_mock:
            pid = client.submit_clip(
                image=board_url, prompt=prompt, duration=duration_s,
                aspect_ratio=aspect_ratio, resolution=resolution,
                generate_audio=generate_audio,
            )
        else:
            pid = client.submit_clip(
                image=board_url, prompt=prompt, duration=duration_s,
                aspect_ratio=aspect_ratio, resolution=resolution,
                generate_audio=generate_audio, model_variant=variant,
            )
        return pid, "image-to-video (fallback)"


def _distribute_durations(total_s: int, n_clips: int) -> list[int]:
    """v3.2 (2026-05-19): distribuição UNIFORME — cada clip ≈ total_s/n_clips,
    arredondado pra inteiro. Sobra absorvida pelos primeiros clips (1s extra
    cada). Evita o "clip de 5s desconfortável no fim" que aparecia na v3.1
    quando a divisão tinha remainder pequeno.

    Original behavior preservado em ``_distribute_durations_v1`` (legado).

    Estratégia (preserva total exato):

    - Base ``= _DURATION`` (15s) — os primeiros ``n_base = total_s // 15``
      clips ficam com 15s.
    - ``remainder = total_s - n_base * 15``:
        * ``remainder == 0`` e ``n_clips == n_base``: todos = 15s.
        * ``remainder >= _MIN_CLIP_DURATION``: o ÚLTIMO clip recebe ``remainder``.
          Pressupõe ``n_clips == n_base + 1`` (caller já alocou um chunk a mais).
        * ``0 < remainder < _MIN_CLIP_DURATION``: soma o remainder ao ÚLTIMO
          clip de 15s (vira clip maior) — Seedance aceita até 15 oficialmente
          mas o concat downstream usa ffmpeg; se ``n_clips == n_base`` mantém
          o piso de 5s nunca violado.

    Quando ``n_clips`` diverge da derivação natural (ex: chunks pré-injetados
    com contagem fixa), apenas retorna ``[_DURATION] * n_clips`` e o caller
    fica responsável por reconciliar overflow.
    """
    if n_clips <= 0:
        return []
    if total_s <= 0:
        return [_DURATION] * n_clips

    # v3.2 — uniforme com remainder absorvido pelos primeiros clips.
    # total_s=60, n_clips=8 → base=7, rem=4 → [8,8,8,8,7,7,7,7] (sum=60)
    base, rem = divmod(total_s, n_clips)
    if base >= _MIN_CLIP_DURATION:
        durations = [base + 1 if i < rem else base for i in range(n_clips)]
        # Cada clip dentro de [_MIN, _MAX]? Se algum estourar, cai no v1 abaixo.
        if all(_MIN_CLIP_DURATION <= d <= _MAX_CLIP_DURATION for d in durations):
            return durations

    # Fallback v1: lógica antiga baseada em _DURATION fixo.
    n_base = total_s // _DURATION
    remainder = total_s - (n_base * _DURATION)

    # Caso natural: caller dimensionou n_clips a partir de total_s.
    if n_clips == n_base and remainder == 0:
        return [_DURATION] * n_clips

    if n_clips == n_base + 1 and remainder > 0:
        last = remainder if remainder >= _MIN_CLIP_DURATION else _MIN_CLIP_DURATION
        # Se remainder < piso, comprimimos o penúltimo pra preservar o total.
        durations = [_DURATION] * n_base + [last]
        deficit = total_s - sum(durations)
        if deficit != 0 and durations:
            # Ajusta o último clip (Seedance trunca/estica no concat).
            durations[-1] = max(_MIN_CLIP_DURATION, durations[-1] + deficit)
        return durations

    if n_clips == n_base and remainder > 0:
        # Caller manteve n_clips = floor(total/15) e remainder ficaria perdido.
        # Soma o remainder ao último clip (clip mais longo).
        return [_DURATION] * (n_clips - 1) + [_DURATION + remainder]

    # Fallback genérico: distribui proporcionalmente respeitando o piso.
    base = max(_MIN_CLIP_DURATION, total_s // n_clips)
    durations = [base] * n_clips
    deficit = total_s - sum(durations)
    if deficit != 0 and durations:
        durations[-1] = max(_MIN_CLIP_DURATION, durations[-1] + deficit)
    return durations

# Decisão 9 — movimento de câmera default por POV:
#   * SELFIE  → SUBTLE_SWAY (handheld micro-shake natural)
#   * TRIPOD  → STATIC (locked-off, frozen frame)
# Em cadenced v1 os strings literais vivem em `camera-table.yaml` e são
# servidos por `camera_table.get_camera_motion(pov)`. As constantes abaixo
# permanecem apenas como fallback caso o table esteja indisponível em
# fluxos de teste / mocks isolados.
_DEFAULT_VISUAL_ACTION_SUBTLE_SWAY: str = (
    "slight natural handheld micro-shake from her grip, breathing wobble only, "
    "no panning, no zoom"
)
_DEFAULT_VISUAL_ACTION_STATIC: str = (
    "locked-off on tripod, camera position fully static (no pan, no zoom, "
    "no shake, no drift), but the subject and her hands continue to move "
    "naturally inside the frame — fingers, product, facial micro-expressions "
    "all animate freely. This is a video take, not a still photograph"
)

# Ambient audio padrão (review caseiro de cozinha) — fallback final
# quando o briefing não declara `local.tipo`.
_DEFAULT_AMBIENT_AUDIO: str = "quiet room tone, no other sounds"

# Tom default por falta de pista no slot2 do camera-table.
_DEFAULT_TONE: str = "warm"

# Tamanho mínimo de MP4 aceitável após download — espelha o helper interno
# do client Wavespeed pra detectar HTML de erro / arquivo truncado.
_MIN_CLIP_BYTES: int = 100 * 1024  # 100 KB


# ---------------------------------------------------------------------------
# Helpers — derivação de template_vars + lint
# ---------------------------------------------------------------------------


def _round_half(x: float) -> float:
    """Arredonda ``x`` ao múltiplo de 0.5s mais próximo.

    ``_round_half(15/3) == 5.0``; ``_round_half(10/3) == 3.5``;
    ``_round_half(7/3) == 2.5``. Usado pra calcular boundaries
    ``cut1_end`` / ``cut2_end`` do template cadenced — `clips.md` pede
    timestamps em incrementos de 0.5s.
    """
    return round(float(x) * 2) / 2


def _derive_ambient_audio(briefing: dict[str, Any] | None) -> str:
    """Deriva ``ambient_audio`` do briefing.local.tipo.

    Mapa (case-insensitive, substring):
    - "kitchen" → soft kitchen ambience...
    - "living room" / "sala" → quiet room tone, distant city sounds...
    - "office" → quiet office room tone, faint computer fan
    - fallback → quiet room tone, no other sounds

    Briefing schema canônico: `references/specs/briefing-schema.yaml`
    (campo `local.tipo`). Não há fallback escondido — se o briefing for
    None ou faltar o campo, cai no default genérico.
    """
    if not isinstance(briefing, dict):
        return _DEFAULT_AMBIENT_AUDIO
    local = briefing.get("local") if isinstance(briefing.get("local"), dict) else {}
    tipo_raw = (local.get("tipo") or "") if isinstance(local, dict) else ""
    tipo = str(tipo_raw).lower()
    if "kitchen" in tipo or "cozinha" in tipo:
        return "soft kitchen ambience, faint refrigerator hum"
    if "living room" in tipo or "sala" in tipo:
        return "quiet room tone, distant city sounds through window"
    if "office" in tipo or "escritório" in tipo or "escritorio" in tipo:
        return "quiet office room tone, faint computer fan"
    return _DEFAULT_AMBIENT_AUDIO


def _validate_cadenced_chunk(monologue_chunk: dict[str, Any]) -> None:
    """Confere que o chunk tem o campo PT-BR exigido pelo template continuous v3.1.

    v3.1 (2026-05-19): clip é 1 take contínuo de 8s sem hard cut interno.
    Só `dialogue_pt_br` é obrigatório — o template não usa `dialogue_cut1/2`
    mais (a fala flui contínua através da transição visual). Se cut1/cut2
    estiverem populados (do monologue.py legado), são mantidos como metadata
    mas não entram no prompt.

    Chave ausente OU valor vazio para ``dialogue_pt_br`` é fatal — o anchor
    completo é o que vai pro template do Seedance.
    """
    # `dialogue_pt_br` é o anchor PT-BR completo: vazio aqui significa que
    # a Etapa 4 (monologue) rodou incompleta — o clip sairia mudo.
    full = monologue_chunk.get("dialogue_pt_br")
    if not (isinstance(full, str) and full.strip()):
        raise RuntimeError(
            "clip chunk missing dialogue_pt_br (full anchor) — monologue "
            "step likely incomplete; clip would be silent"
        )


def _build_audio_opening(is_first: bool) -> str:
    """Texto pro placeholder {audio_opening} no template clips.md.

    v3.2 (2026-05-19): clip 1 (HOOK) tem o intake of breath de abertura
    natural; clips 2+ começam falando em 0.0s — sem warm-up que atrasa
    o ritmo macro do vídeo (smoke v3.1 ficou lento no início).
    """
    if is_first:
        return (
            "She begins the clip with a brief natural intake of breath before "
            "the first word — this is the opening clip of the video, the hook "
            "needs that quick inhale to feel natural."
        )
    return (
        "She begins speaking IMMEDIATELY at 0.0 seconds — the first word is "
        "already on her lips when the clip starts, continuing the previous "
        "clip's sentence and energy without any intake of breath. Hit the "
        "ground running, no warm-up."
    )


def _build_audio_closing(is_last: bool) -> str:
    """Texto pro placeholder {audio_closing} no template clips.md.

    v3.2 (2026-05-19): clip final (CLOSER) sustenta a ending pose por
    ~1s após a última palavra, criando uma "natural end frame" que pode
    ser congelada / fade-out sem parecer corte abrupto. Clips intermediários
    apenas terminam a palavra completa antes do hard cut do concat.
    """
    if is_last:
        return (
            "She finishes the final word completely, then for the LAST 1 SECOND "
            "of the clip she holds her ending pose absolutely still and silent, "
            "smiling warmly at the lens — this is the final frame of the entire "
            "video, ready to freeze on her face. No more words, no looking away, "
            "no movement of the head. Just a held warm expression."
        )
    return (
        "She finishes the final word completely with a clean consonant — no "
        "mid-syllable cut, no fade. The clip ends right after her last spoken "
        "syllable so the next clip can pick up the sentence immediately."
    )


def _build_clip_template_vars(
    arc_role: str,
    monologue_chunk: dict[str, Any],
    duration_s: float,
    briefing: dict[str, Any] | None,
    *,
    is_first: bool = False,
    is_last: bool = False,
) -> dict[str, str]:
    """Monta o dict de placeholders esperados por ``references/prompts/clips.md``.

    v3 (2026-05-19) — 2 slots (não mais 3). Lê slot1 e slot2 de
    `camera_table.get_slot(arc_role, N)` (POV, distance, action,
    hand_allocation, emotional_beat) e deriva ``camera_motion`` por slot
    via `camera_table.get_camera_motion(pov)`. Boundary temporal é
    arredondado a 0.5s (`_round_half`) — só `cut1_end` agora. Tone é o
    `emotional_beat` do slot2 (beat de fechamento do clip). Ambient audio
    vem de `_derive_ambient_audio(briefing)`.
    """
    _validate_cadenced_chunk(monologue_chunk)

    arc_role_norm = str(arc_role or "MAIN").upper()
    slot1 = camera_table.get_slot(arc_role_norm, 1)
    slot2 = camera_table.get_slot(arc_role_norm, 2)

    cut1_end = _round_half(duration_s / 2.0)

    # slot2 = beat de fechamento (ver clips.md "Cadência interna"). O tone
    # é repetido literalmente nos 2 cuts pra evitar reset emocional no
    # hard cut.
    tone = slot2.get("emotional_beat") or _DEFAULT_TONE
    # Override opcional do chunk (raramente usado — pipeline default é
    # derivar de slot2).
    chunk_tone = monologue_chunk.get("tone")
    if isinstance(chunk_tone, str) and chunk_tone.strip():
        tone = chunk_tone

    ambient_audio = monologue_chunk.get("ambient_audio") or _derive_ambient_audio(briefing)

    # Decisão 13 — tracking_shot mode overrides camera motion pra plano-sequência.
    # Mesma estrutura de 2 slots no template; camera_motion vira tracking
    # contínuo em ambos os slots (sem transição POV mid-clip).
    s1_motion = camera_table.get_camera_motion(slot1["pov"])
    s2_motion = camera_table.get_camera_motion(slot2["pov"])
    try:
        from ..briefing import resolve_clip_mode  # local import (evita ciclo)
    except ImportError:
        from scripts.briefing import resolve_clip_mode  # type: ignore[no-redef]
    if briefing and resolve_clip_mode(briefing) == "tracking_shot":
        tracking_motion = (
            "smooth handheld tracking shot, camera follows subject through space, "
            "single continuous take, no cut transitions"
        )
        s1_motion = tracking_motion
        s2_motion = tracking_motion

    return {
        "dialogue_pt_br_full": str(monologue_chunk.get("dialogue_pt_br") or ""),
        "dialogue_cut1": str(monologue_chunk.get("dialogue_cut1") or ""),
        "dialogue_cut2": str(monologue_chunk.get("dialogue_cut2") or ""),
        "cut1_end": _fmt_seconds(cut1_end),
        "duration_s": _fmt_seconds(float(duration_s)),
        "slot1_pov": slot1["pov"],
        "slot2_pov": slot2["pov"],
        "slot1_distance": slot1["distance"],
        "slot2_distance": slot2["distance"],
        "slot1_camera_motion": s1_motion,
        "slot2_camera_motion": s2_motion,
        "slot1_action": slot1["action"],
        "slot2_action": slot2["action"],
        "slot1_hand_allocation": slot1["hand_allocation"],
        "slot2_hand_allocation": slot2["hand_allocation"],
        "tone": str(tone),
        "ambient_audio": str(ambient_audio),
        "audio_opening": _build_audio_opening(is_first),
        "audio_closing": _build_audio_closing(is_last),
    }


def _fmt_seconds(value: float) -> str:
    """Formata segundo pra string compacta: ``5.0``, ``3.5``, ``15``.

    Mantém uma casa decimal só quando há fração (.5). Inteiros saem sem
    ponto pra casar com `clips.md` exemplo (`duration_s = 15`).
    """
    if value == int(value):
        return str(int(value))
    return f"{value:.1f}"


def _lint_prompt_or_warn(prompt: str, *, clip_idx: int) -> str:
    """Roda ``seedance_lint`` e retorna o verdict (``PASS|WARN|FAIL``).

    Em ``FAIL`` o caller aborta — não submete pro Wavespeed. ``WARN`` é
    apenas logado, segue o clip (custo é alto pra over-block).
    """
    findings = seedance_lint(prompt)
    verdict = seedance_verdict(findings)
    if verdict == "FAIL":
        fail_msgs = [f.rule + ": " + f.hit for f in findings if f.severity == "FAIL"]
        logger.warning(
            "clip %d FAIL lint Seedance (%d findings): %s",
            clip_idx,
            len(fail_msgs),
            "; ".join(fail_msgs)[:500],
        )
    elif verdict == "WARN":
        warn_msgs = [f.rule for f in findings if f.severity == "WARN"]
        logger.info(
            "clip %d WARN lint Seedance: %s",
            clip_idx,
            ", ".join(warn_msgs)[:300],
        )
    return verdict


def _board_url_or_raise(state: PipelineState, board_idx: int) -> str:
    """Lê URL pública do board ``board_idx``; levanta se ausente."""
    entry = state.state.get("boards", {}).get(str(board_idx))
    if not entry or not entry.get("public_url"):
        raise RuntimeError(
            f"build_clip_payload: board {board_idx} sem public_url no state "
            f"(boards keys: {sorted(state.state.get('boards', {}).keys())})"
        )
    return str(entry["public_url"])


# ---------------------------------------------------------------------------
# API pública — build_clip_payload
# ---------------------------------------------------------------------------


def _build_clip_payload_with_prompt(
    state: PipelineState,
    board_idx: int,
    prompt: str,
    use_fast_variant: bool = False,
    duration: int = _DURATION,
) -> dict[str, Any]:
    """Implementação interna: aceita prompt pré-renderizado (caller em run()).

    Mesmo shape do payload Wavespeed Seedance 2.0 i2v de ``build_clip_payload``,
    mas sem derivar o prompt internamente — economia em testes / fluxos onde
    o lint precisa ver o prompt antes do submit. ``duration`` permite override
    do default (15s) quando ``_distribute_durations`` aloca um clip mais curto
    para casar com o ``briefing.video.duration_s`` total.
    """
    image_url = _board_url_or_raise(state, board_idx)
    return {
        "image": image_url,
        "prompt": prompt,
        "duration": int(duration),
        "aspect_ratio": _ASPECT_RATIO,
        "resolution": _RESOLUTION,
        "generate_audio": _GENERATE_AUDIO,
    }


def build_clip_payload(
    state: PipelineState,
    board_idx: int,
) -> dict[str, Any]:
    """Monta o POST body canônico para Wavespeed Seedance 2.0 i2v.

    Assinatura canônica (contracts.md): apenas ``(state, board_idx)``. O
    prompt é derivado internamente lendo o chunk de monólogo do state e
    aplicando ``build_clip_prompt(_derive_template_vars(chunk))``.

    Args:
        state: PipelineState ativo (lê a URL do board + chunk do monólogo).
        board_idx: índice 1-based do board no state.

    Returns:
        Dict shape ``{image, prompt, duration, aspect_ratio, resolution,
        generate_audio}``.

    Raises:
        RuntimeError: board ainda não gerado OU monólogo não persistido.
    """
    # Lê chunk do monólogo persistido no state (1-1 mapping board↔chunk).
    monologue = state.state.get("monologue") or {}
    chunks = monologue.get("chunks") if isinstance(monologue, dict) else None
    if not isinstance(chunks, list) or board_idx < 1 or board_idx > len(chunks):
        raise RuntimeError(
            f"build_clip_payload: monologue chunk #{board_idx} ausente no state "
            f"(precisa de etapa 4 monologue completa antes da etapa 6 clips)"
        )
    chunk = chunks[board_idx - 1] if isinstance(chunks[board_idx - 1], dict) else {}

    briefing = state.get_briefing()
    if briefing is None:
        raise RuntimeError(
            "build_clip_payload: briefing ausente no state — Etapa 0 não rodou. "
            "Cadenced template precisa de `briefing.local.tipo` pra derivar ambient_audio."
        )

    arc_role = str(chunk.get("arc_role") or "MAIN").upper()
    duration_s = float(chunk.get("duration_s") or _DURATION)

    template_vars = _build_clip_template_vars(arc_role, chunk, duration_s, briefing)
    prompt = build_clip_prompt(template_vars)
    return _build_clip_payload_with_prompt(
        state, board_idx, prompt, use_fast_variant=False, duration=int(duration_s)
    )


def model_variant_for(use_fast_variant: bool) -> str:
    """Retorna o ``model_variant`` Wavespeed correspondente."""
    return _VARIANT_FAST if use_fast_variant else _VARIANT_STANDARD


# ---------------------------------------------------------------------------
# D13 — Seedance fast toggle helpers
# ---------------------------------------------------------------------------

_SEEDANCE_VARIANTS: dict[str, str] = {
    "standard": _VARIANT_STANDARD,
    "fast": _VARIANT_FAST,
}


def _resolve_seedance_model(briefing: dict, cfg) -> str:
    """Resolve modelo Seedance: env > briefing > config > default.

    Order of precedence:
    1. SEEDANCE_MODEL env (live override at runtime)
    2. briefing.camera_strategy.seedance_model (per-video opt-in)
    3. cfg.seedance_model (skill-level default, set by config.py)
    4. "standard" (final fallback)
    """
    env = os.environ.get("SEEDANCE_MODEL", "").strip().lower()
    if env in ("standard", "fast"):
        return env
    cs = briefing.get("camera_strategy", {}) if isinstance(briefing, dict) else {}
    bm = (cs.get("seedance_model") or "").strip().lower() if isinstance(cs, dict) else ""
    if bm in ("standard", "fast"):
        return bm
    cfg_model = getattr(cfg, "seedance_model", "standard").lower()
    if cfg_model in ("standard", "fast"):
        return cfg_model
    return "standard"


def _seedance_model_variant(model_key: str) -> str:
    """Mapeia 'standard'|'fast' → URL path do Wavespeed."""
    return _SEEDANCE_VARIANTS.get(model_key, _SEEDANCE_VARIANTS["standard"])


# ---------------------------------------------------------------------------
# Submit + poll + download de um clip único
# ---------------------------------------------------------------------------


def _download_clip(url: str, dest: Path, *, use_mock: bool) -> None:
    """Baixa MP4 pro disco. No mock, URL é ``file://...`` — copia."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    if use_mock and url.startswith("file://"):
        src = Path(url[len("file://"):] if url.startswith("file://") else url)
        if not src.exists():
            dest.write_bytes(b"")
        else:
            dest.write_bytes(src.read_bytes())
        logger.info("[MOCK] clip downloaded: %s → %s", url, dest)
        return
    wavespeed.download_clip(url, dest)


def _upload_public(
    local_path: Path,
    userhash: str | None,
    *,
    use_mock: bool,
    cfg=None,
    item_id: str = "clip",
) -> str:
    """Sobe MP4 pro host público. Em MOCK_MODE usa ``mock.mock_upload_file``.

    Quando ``cfg`` é fornecido, usa tmpup como primário com fallback catbox (D12).
    """
    if use_mock:
        return mock.mock_upload_file(local_path, userhash=userhash)
    if cfg is not None:
        return upload_with_fallback(local_path, cfg=cfg, item_id=item_id)
    return catbox.upload_file(local_path, userhash=userhash)


def _process_one_clip(
    clip_idx: int,
    state: PipelineState,
    monologue_chunk: dict[str, Any],
    output_dir: Path,
    use_fast_variant: bool,
    use_mock: bool,
    userhash: str | None,
    briefing: dict[str, Any] | None,
    *,
    total_clips: int = 1,
    cfg=None,
) -> dict[str, Any]:
    """Processa um único clip — derivação, lint, submit, poll, download, upload.

    Retorna dict com status estruturado:
        {
            "clip_idx": int,
            "status": "completed" | "lint_fail" | "nsfw" | "failed",
            "gen_id": str | None,
            "cost_usd": Decimal,
            "local_path": str | None,
            "public_url": str | None,
            "error": str | None,
            "nsfw_signal": str | None,
            "nsfw_request_id": str | None,
        }

    Não levanta — caller (``run``) agrega resultados e decide quem cai em
    ``handle_nsfw_clip`` / quem aborta o pipeline.
    """
    # Custo é proporcional à duração do clip. duration_s vem do chunk
    # (calculado por _distribute_durations); fallback _DURATION (8s) se ausente.
    _duration_s = Decimal(str(monologue_chunk.get("duration_s") or _DURATION))
    _cost_per_s = _COST_PER_SECOND_FAST if use_fast_variant else _COST_PER_SECOND_STANDARD
    cost = _duration_s * _cost_per_s
    result: dict[str, Any] = {
        "clip_idx": clip_idx,
        "status": "failed",
        "gen_id": None,
        "cost_usd": Decimal("0"),
        "local_path": None,
        "public_url": None,
        "error": None,
        "nsfw_signal": None,
        "nsfw_request_id": None,
        # Contexto NSFW (preenchido apenas no path NSFWError) — handler
        # downstream (handle_nsfw_clip) precisa do prompt + board_url
        # originais pra rebuildar o submit Tier-1/2/3.
        "nsfw_error": None,
        "nsfw_prompt": None,
        "board_url": None,
    }

    # 1) Derivar template_vars + render do prompt (continuous v3.2).
    arc_role = str(monologue_chunk.get("arc_role") or "MAIN").upper()
    duration_s = float(monologue_chunk.get("duration_s") or _DURATION)
    is_first = clip_idx == 1
    is_last = clip_idx == total_clips
    try:
        template_vars = _build_clip_template_vars(
            arc_role, monologue_chunk, duration_s, briefing,
            is_first=is_first, is_last=is_last,
        )
    except RuntimeError as exc:
        # Chunks sem dialogue_cutN — Etapa 4 não rodou com split cadenced.
        result["error"] = str(exc)
        logger.error("clip %d: %s", clip_idx, result["error"])
        return result
    try:
        prompt = build_clip_prompt(template_vars)
    except KeyError as exc:
        result["error"] = f"build_clip_prompt KeyError: {exc}"
        logger.error("clip %d: %s", clip_idx, result["error"])
        return result

    # 2) Pre-flight lint — FAIL aborta antes do credit burn.
    verdict = _lint_prompt_or_warn(prompt, clip_idx=clip_idx)
    if verdict == "FAIL":
        result["status"] = "lint_fail"
        result["error"] = "seedance_lint FAIL — clip não submetido"
        return result

    # 3) Montar payload + submit (duration vem do chunk, default 15s).
    try:
        payload = _build_clip_payload_with_prompt(
            state,
            clip_idx,
            prompt,
            use_fast_variant,
            duration=int(duration_s),
        )
    except RuntimeError as exc:
        result["error"] = f"build_clip_payload: {exc}"
        logger.error("clip %d: %s", clip_idx, result["error"])
        return result

    variant = model_variant_for(use_fast_variant)
    client = mock.MockWavespeedAPI if use_mock else wavespeed

    # Decisão 14 — extras opcional. Sem extras = i2v legacy.
    _briefing = state.state.get("briefing") if isinstance(state.state.get("briefing"), dict) else None
    _extras: list[str] = (
        state.get_extra_refs_for_board(_briefing, clip_idx) if _briefing else []
    )

    try:
        pred_id, endpoint_used = _submit_clip_dispatch(
            client=client, use_mock=use_mock, payload=payload,
            board_url=payload["image"], prompt=payload["prompt"],
            duration_s=payload["duration"],
            aspect_ratio=payload["aspect_ratio"],
            resolution=payload["resolution"],
            generate_audio=payload["generate_audio"],
            variant=variant, extra_refs=_extras,
            state=state, clip_idx=clip_idx,
        )
        result["gen_id"] = pred_id
        result["endpoint_used"] = endpoint_used
        # Custo é contabilizado no momento do submit — provider cobra mesmo
        # se a fila falhar (NSFW refund UNKNOWN, ver Decisão 6/9 do clips.md).
        result["cost_usd"] = cost
        logger.info(
            "clip %d submitted: pred_id=%s variant=%s",
            clip_idx,
            pred_id,
            variant,
        )

        # 4) Poll até terminal.
        body = client.poll(pred_id)
        outputs = (body.get("data") or {}).get("outputs") or []
        if not outputs:
            result["error"] = f"wavespeed completed mas outputs vazio: {body!r}"
            logger.error("clip %d: %s", clip_idx, result["error"])
            return result

        clip_url = outputs[0]

    except NSFWError as exc:
        result["status"] = "nsfw"
        result["nsfw_signal"] = exc.raw_signal
        result["nsfw_request_id"] = exc.request_id or result["gen_id"]
        # Contexto para handle_nsfw_clip rebuildar Tier-1/2/3:
        result["nsfw_error"] = exc
        result["nsfw_prompt"] = prompt
        result["board_url"] = payload["image"]
        # Custo do submit já consumiu — mantém em result["cost_usd"].
        logger.warning(
            "clip %d NSFW: signal=%r pred_id=%s",
            clip_idx,
            exc.raw_signal,
            result["gen_id"],
        )
        return result

    except APIError as exc:
        result["error"] = f"APIError: {exc}"
        logger.error("clip %d APIError: %s", clip_idx, exc)
        return result

    # 5) Download MP4 → 6) Upload pro catbox.
    try:
        local_path = output_dir / f"clip_{clip_idx}.mp4"
        _download_clip(clip_url, local_path, use_mock=use_mock)
        result["local_path"] = str(local_path)

        public_url = _upload_public(
            local_path, userhash, use_mock=use_mock, cfg=cfg, item_id=f"clip_{clip_idx}"
        )
        result["public_url"] = public_url
    except Exception as exc:  # noqa: BLE001 — qualquer erro de I/O cai aqui
        result["error"] = f"download/upload falhou: {exc}"
        logger.exception("clip %d download/upload error: %s", clip_idx, exc)
        return result

    result["status"] = "completed"
    logger.info(
        "clip %d completed: pred_id=%s local=%s public=%s",
        clip_idx,
        result["gen_id"],
        result["local_path"],
        result["public_url"],
    )
    return result


# ---------------------------------------------------------------------------
# API pública — run
# ---------------------------------------------------------------------------


def run(
    state: PipelineState,
    n_clips: int,
    monologue_chunks: list[dict[str, Any]],
    output_dir: Path = Path("./output"),
    use_fast_variant: bool = False,
) -> None:
    """Executa Etapa 6 — gera ``n_clips`` clips Seedance via Wavespeed.

    Args:
        state: PipelineState ativo, com boards 1..n_clips já registrados.
        n_clips: total de clips a gerar (== número de boards).
        monologue_chunks: lista board-aligned de chunks do monólogo.
            ``monologue_chunks[k-1]`` corresponde ao board ``k`` (1-based).
            Cada chunk precisa pelo menos de ``dialogue_pt_br``. ``arc_role``,
            ``tone``, ``character_action``, ``visual_action``, ``ambient_audio``
            são opcionais — defaults vêm da Decisão 9.
        output_dir: diretório de saída local pros MP4s ``clip_{k}.mp4``.
        use_fast_variant: se True, usa ``seedance-2.0-fast`` (-17% custo).

    Raises:
        ValueError: ``len(monologue_chunks)`` < ``n_clips`` ou ``n_clips <= 0``.
        RuntimeError: algum clip falhou (lint, API, ou NSFW Tier-3 sem fallback).
    """
    if n_clips <= 0:
        raise ValueError(f"n_clips deve ser > 0, recebeu {n_clips}")
    if len(monologue_chunks) < n_clips:
        raise ValueError(
            f"monologue_chunks insuficiente: tem {len(monologue_chunks)}, "
            f"precisa {n_clips}"
        )

    cfg = load_config()
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # Briefing é obrigatório no cadenced v1 — derivamos `ambient_audio`
    # de `briefing.local.tipo` e a Etapa 0 sempre persiste o snapshot.
    briefing = state.get_briefing()
    if briefing is None:
        raise RuntimeError(
            "Etapa 6 (clips): briefing ausente no state — rode Etapa 0 antes. "
            "Cadenced template precisa de `briefing.local.tipo` pra `ambient_audio`."
        )

    # D13 — resolve modelo Seedance: env > briefing.camera_strategy.seedance_model
    # > cfg.seedance_model > "standard". Override do caller (use_fast_variant)
    # é respeitado apenas como fallback implícito; a precedência aqui é mais alta.
    resolved_model = _resolve_seedance_model(briefing, cfg)
    use_fast_variant = resolved_model == "fast"
    logger.info(
        "[ 6/9 ] seedance_model=%s (use_fast_variant=%s)",
        resolved_model,
        use_fast_variant,
    )

    # Distribui a duração total do briefing entre os n_clips. Pra
    # `duration_s=220` com `n_clips=14`, _distribute_durations retorna
    # [15]*13 + [25] (preserva total). Cada chunk recebe seu `duration_s`
    # antes do executor; se o chunk já vier com `duration_s` (raro — caller
    # explícito), respeitamos o valor existente.
    total_duration_s = int(briefing.get("video", {}).get("duration_s") or 0)
    if total_duration_s > 0:
        per_clip = _distribute_durations(total_duration_s, n_clips)
        for i, dur in enumerate(per_clip):
            chunk = monologue_chunks[i] if i < len(monologue_chunks) else None
            if isinstance(chunk, dict) and not chunk.get("duration_s"):
                chunk["duration_s"] = dur
        logger.info(
            "[ 6/9 ] duration distribution: total=%ds n_clips=%d per_clip=%s",
            total_duration_s,
            n_clips,
            per_clip,
        )

    # Identifica clips pendentes (resume-friendly — pula clips já completos).
    pending: list[int] = [
        k for k in range(1, n_clips + 1)
        if str(k) not in state.state.get("clips", {})
        or not state.state["clips"][str(k)].get("public_url")
    ]
    if not pending:
        logger.info("[ 6/9 ] Todos os %d clips já estão registrados — pulando", n_clips)
        state.mark_step("clips")
        return

    logger.info(
        "[ 6/9 ] Gerando %d clips Seedance via Wavespeed (variant=%s, pendentes=%d)",
        n_clips,
        "fast" if use_fast_variant else "standard",
        len(pending),
    )

    max_workers = max(1, min(len(pending), cfg.max_concurrent_videos))

    # Processa em paralelo até o limite de concurrent videos.
    results: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        futures = {
            pool.submit(
                _process_one_clip,
                k,
                state,
                monologue_chunks[k - 1],
                output_dir,
                use_fast_variant,
                cfg.mock_mode,
                cfg.catbox_userhash,
                briefing,
                total_clips=n_clips,
                cfg=cfg,
            ): k
            for k in pending
        }
        for fut in as_completed(futures):
            results.append(fut.result())

    # Reordena pra processamento determinístico do state.
    results.sort(key=lambda r: r["clip_idx"])

    # Agrega: persiste clips OK, loga lint_fail/NSFW/failed, decide se aborta.
    provider_label = "wavespeed-fast" if use_fast_variant else "wavespeed-standard"
    nsfw_failures: list[dict[str, Any]] = []
    lint_failures: list[dict[str, Any]] = []
    other_failures: list[dict[str, Any]] = []

    for r in results:
        if r["status"] == "completed":
            state.set_clip(
                idx=r["clip_idx"],
                gen_id=str(r["gen_id"]),
                provider=provider_label,
                local_path=str(r["local_path"]),
                public_url=str(r["public_url"]),
                cost_usd=Decimal(str(r["cost_usd"])),
                endpoint_used=r.get("endpoint_used"),
            )
        elif r["status"] == "lint_fail":
            # Não submeteu pro Wavespeed — sem custo. Loga em nsfw_log com
            # phase=lint_pre_clip pra rastrear que o linter bloqueou.
            state.log_nsfw(
                phase="lint_pre_clip",
                item_id=f"clip_{r['clip_idx']}",
                provider="seedance_lint",
                tier=0,
                failure_code=str(r.get("error") or "lint_fail"),
                request_id="",
            )
            state.increment_retry("clip", r["clip_idx"])
            lint_failures.append(r)
        elif r["status"] == "nsfw":
            # Submetido + rejeitado pelo Wavespeed. O retry handler
            # (``handle_nsfw_clip``) é a única autoridade pra contabilizar
            # o custo do submit consumido + dos tiers — chama ``state.set_clip``
            # com o ``total_cost`` agregado. Acumular aqui causaria
            # double-accounting (bug observado no smoke test 2026-05-18).
            state.log_nsfw(
                phase="clips",
                item_id=f"clip_{r['clip_idx']}",
                provider="wavespeed",
                tier=1,
                failure_code=str(r["nsfw_signal"] or "content_moderated"),
                request_id=str(r["nsfw_request_id"] or ""),
            )
            state.increment_retry("clip", r["clip_idx"])
            nsfw_failures.append(r)
        else:
            # Falha genérica que NÃO persiste o clip — não acumula custo aqui
            # (o ledger só registra clips persistidos via ``state.set_clip``).
            # Submit pode ter consumido crédito no provider, mas isso vai pro
            # post-mortem (nsfw_log + dashboard do provider), não pro
            # ``cost_total_usd``. Evita double-accounting com retry path.
            state.increment_retry("clip", r["clip_idx"])
            other_failures.append(r)

    # Tentativa de retry NSFW Tier-1+ via handler dedicado (nsfw_retry.py).
    # Lint failures NÃO entram aqui — exigem revisão manual do prompt /
    # monólogo (problema é estrutural, não moderação).
    if nsfw_failures:
        logger.warning(
            "clips: %d NSFW failures → delegando para handle_nsfw_clip",
            len(nsfw_failures),
        )
        for r in nsfw_failures:
            handle_nsfw_clip(
                state=state,
                clip_idx=r["clip_idx"],
                nsfw_error=r["nsfw_error"],
                original_prompt=r["nsfw_prompt"],
                board_url=r["board_url"],
                output_dir=output_dir,
            )

    # Diagnóstico final: se ainda há clips sem public_url, aborta.
    missing = [
        k for k in range(1, n_clips + 1)
        if str(k) not in state.state.get("clips", {})
        or not state.state["clips"][str(k)].get("public_url")
    ]
    if missing:
        reasons: list[str] = []
        if lint_failures:
            reasons.append(
                f"{len(lint_failures)} lint_fail "
                f"(idxs={[r['clip_idx'] for r in lint_failures]})"
            )
        if nsfw_failures:
            reasons.append(
                f"{len(nsfw_failures)} NSFW "
                f"(idxs={[r['clip_idx'] for r in nsfw_failures]})"
            )
        if other_failures:
            reasons.append(
                f"{len(other_failures)} other_failures "
                f"(idxs={[r['clip_idx'] for r in other_failures]})"
            )
        raise RuntimeError(
            f"Etapa 6 incompleta: clips ausentes {missing}. "
            f"Causas: {'; '.join(reasons) if reasons else '<unknown>'}"
        )

    logger.info("        Todos os %d clips prontos ✓", n_clips)
    state.mark_step("clips")


def _process_one_clip_dynamic(
    clip_dict: dict,
    state: PipelineState,
    output_dir: Path,
    use_fast_variant: bool,
    use_mock: bool,
    userhash: str | None,
    briefing: dict[str, Any] | None,
    *,
    total_clips: int = 1,
    cfg=None,
) -> dict[str, Any]:
    """Processa um único clip a partir de clip_dict da Call 3 (VISUAL PROMPTS).

    Usa clip_dict["clip_prompt"] diretamente (não deriva de template_vars).
    Resolve board_url via clip_dict["input_board_id"] → state.boards[id].public_url.

    Retorna dict estruturado idêntico ao de _process_one_clip().
    """
    clip_idx = clip_dict["clip_id"]
    input_board_id = clip_dict["input_board_id"]
    clip_prompt = clip_dict["clip_prompt"]
    arc_role = clip_dict.get("arc_role", "MAIN")

    _duration_s = Decimal(str(briefing.get("video", {}).get("duration_s", 0) // total_clips if briefing else _DURATION))
    _cost_per_s = _COST_PER_SECOND_FAST if use_fast_variant else _COST_PER_SECOND_STANDARD
    cost = max(_duration_s, Decimal(str(_DURATION))) * _cost_per_s

    result: dict[str, Any] = {
        "clip_idx": clip_idx,
        "status": "failed",
        "gen_id": None,
        "cost_usd": Decimal("0"),
        "local_path": None,
        "public_url": None,
        "error": None,
        "nsfw_signal": None,
        "nsfw_request_id": None,
        "nsfw_error": None,
        "nsfw_prompt": None,
        "board_url": None,
    }

    # 1) Resolve board_url via input_board_id.
    try:
        board_url = _board_url_or_raise(state, input_board_id)
    except RuntimeError as exc:
        result["error"] = f"resolve board_url: {exc}"
        logger.error("[DYNAMIC] clip %d: %s", clip_idx, result["error"])
        return result

    result["board_url"] = board_url

    # 2) Pre-flight lint — FAIL aborta antes do credit burn.
    verdict = _lint_prompt_or_warn(clip_prompt, clip_idx=clip_idx)
    if verdict == "FAIL":
        result["status"] = "lint_fail"
        result["error"] = "seedance_lint FAIL — clip não submetido"
        return result

    # 3) Build payload + submit.
    # duration: usa estimated_seconds do clip_dict se presente; senão _DURATION.
    duration_s = int(clip_dict.get("estimated_seconds") or _DURATION)

    variant = model_variant_for(use_fast_variant)
    client = mock.MockWavespeedAPI if use_mock else wavespeed

    # Decisão 14 — extras opcional pro dynamic path também.
    _briefing = state.state.get("briefing") if isinstance(state.state.get("briefing"), dict) else None
    _extras: list[str] = (
        state.get_extra_refs_for_board(_briefing, clip_idx) if _briefing else []
    )

    try:
        pred_id, endpoint_used = _submit_clip_dispatch(
            client=client, use_mock=use_mock, payload=None,
            board_url=board_url, prompt=clip_prompt,
            duration_s=duration_s,
            aspect_ratio=_ASPECT_RATIO, resolution=_RESOLUTION,
            generate_audio=_GENERATE_AUDIO,
            variant=variant, extra_refs=_extras,
            state=state, clip_idx=clip_idx,
        )
        result["gen_id"] = pred_id
        result["endpoint_used"] = endpoint_used
        result["cost_usd"] = Decimal(str(duration_s)) * _cost_per_s
        logger.info(
            "[DYNAMIC] clip %d submitted: pred_id=%s arc_role=%s variant=%s board_id=%d",
            clip_idx, pred_id, arc_role, variant, input_board_id,
        )

        # 4) Poll.
        body = client.poll(pred_id)
        outputs = (body.get("data") or {}).get("outputs") or []
        if not outputs:
            result["error"] = f"wavespeed completed mas outputs vazio: {body!r}"
            logger.error("[DYNAMIC] clip %d: %s", clip_idx, result["error"])
            return result

        clip_url = outputs[0]

    except NSFWError as exc:
        result["status"] = "nsfw"
        result["nsfw_signal"] = exc.raw_signal
        result["nsfw_request_id"] = exc.request_id or result["gen_id"]
        result["nsfw_error"] = exc
        result["nsfw_prompt"] = clip_prompt
        logger.warning(
            "[DYNAMIC] clip %d NSFW: signal=%r pred_id=%s",
            clip_idx, exc.raw_signal, result["gen_id"],
        )
        return result

    except APIError as exc:
        result["error"] = f"APIError: {exc}"
        logger.error("[DYNAMIC] clip %d APIError: %s", clip_idx, exc)
        return result

    # 5) Download + upload.
    try:
        local_path = output_dir / f"clip_{clip_idx}.mp4"
        _download_clip(clip_url, local_path, use_mock=use_mock)
        result["local_path"] = str(local_path)

        public_url = _upload_public(
            local_path, userhash, use_mock=use_mock, cfg=cfg, item_id=f"clip_{clip_idx}"
        )
        result["public_url"] = public_url
    except Exception as exc:  # noqa: BLE001
        result["error"] = f"download/upload falhou: {exc}"
        logger.exception("[DYNAMIC] clip %d download/upload error: %s", clip_idx, exc)
        return result

    result["status"] = "completed"
    logger.info(
        "[DYNAMIC] clip %d completed: pred_id=%s local=%s public=%s",
        clip_idx, result["gen_id"], result["local_path"], result["public_url"],
    )
    return result


def run_dynamic(
    state: PipelineState,
    cfg,
    clip_dicts: list[dict],
    output_dir: Path = Path("./output"),
) -> None:
    """Gera N clips Seedance a partir dos clip_dicts da Call 3 (VISUAL PROMPTS).

    Cada clip_dict tem: clip_id, arc_role, clip_prompt, input_board_id.
    O board_url é resolvido via input_board_id → state.boards[id].public_url.
    Concorrência até cfg.max_concurrent_videos (igual ao run() legacy).
    Resume-friendly: pula clips já com public_url.

    Args:
        state: PipelineState ativo (boards já persistidos).
        cfg: Config carregado via load_config().
        clip_dicts: lista de dicts da Call 3 visual["clips"].
        output_dir: diretório de saída para os MP4s.

    Raises:
        ValueError: clip_dicts vazio.
        RuntimeError: algum clip falhou (lint, API, ou NSFW Tier-3 sem fallback).
    """
    if not clip_dicts:
        raise ValueError("run_dynamic: clip_dicts não pode ser vazio")

    n_clips = len(clip_dicts)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    briefing = state.get_briefing()

    resolved_model = _resolve_seedance_model(briefing or {}, cfg)
    use_fast_variant = resolved_model == "fast"
    logger.info(
        "[ 6/9 ] [DYNAMIC] seedance_model=%s (use_fast_variant=%s)",
        resolved_model, use_fast_variant,
    )

    # Identifica clips pendentes.
    pending_dicts: list[dict] = [
        cd for cd in clip_dicts
        if str(cd["clip_id"]) not in state.state.get("clips", {})
        or not state.state["clips"][str(cd["clip_id"])].get("public_url")
    ]
    if not pending_dicts:
        logger.info("[ 6/9 ] [DYNAMIC] Todos os %d clips já registrados — pulando", n_clips)
        state.mark_step("clips")
        return

    logger.info(
        "[ 6/9 ] [DYNAMIC] Gerando %d clips Seedance (pendentes=%d, variant=%s)",
        n_clips, len(pending_dicts), "fast" if use_fast_variant else "standard",
    )

    max_workers = max(1, min(len(pending_dicts), cfg.max_concurrent_videos))

    results: list[dict[str, Any]] = []
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        futures = {
            pool.submit(
                _process_one_clip_dynamic,
                cd,
                state,
                output_dir,
                use_fast_variant,
                cfg.mock_mode,
                cfg.catbox_userhash,
                briefing,
                total_clips=n_clips,
                cfg=cfg,
            ): cd["clip_id"]
            for cd in pending_dicts
        }
        for fut in as_completed(futures):
            results.append(fut.result())

    results.sort(key=lambda r: r["clip_idx"])

    provider_label = "wavespeed-fast" if use_fast_variant else "wavespeed-standard"
    nsfw_failures: list[dict[str, Any]] = []
    lint_failures: list[dict[str, Any]] = []
    other_failures: list[dict[str, Any]] = []

    for r in results:
        if r["status"] == "completed":
            state.set_clip(
                idx=r["clip_idx"],
                gen_id=str(r["gen_id"]),
                provider=provider_label,
                local_path=str(r["local_path"]),
                public_url=str(r["public_url"]),
                cost_usd=Decimal(str(r["cost_usd"])),
                endpoint_used=r.get("endpoint_used"),
            )
        elif r["status"] == "lint_fail":
            state.log_nsfw(
                phase="lint_pre_clip",
                item_id=f"clip_{r['clip_idx']}",
                provider="seedance_lint",
                tier=0,
                failure_code=str(r.get("error") or "lint_fail"),
                request_id="",
            )
            state.increment_retry("clip", r["clip_idx"])
            lint_failures.append(r)
        elif r["status"] == "nsfw":
            state.log_nsfw(
                phase="clips",
                item_id=f"clip_{r['clip_idx']}",
                provider="wavespeed",
                tier=1,
                failure_code=str(r["nsfw_signal"] or "content_moderated"),
                request_id=str(r["nsfw_request_id"] or ""),
            )
            state.increment_retry("clip", r["clip_idx"])
            nsfw_failures.append(r)
        else:
            state.increment_retry("clip", r["clip_idx"])
            other_failures.append(r)

    if nsfw_failures:
        logger.warning(
            "[DYNAMIC] clips: %d NSFW failures → delegando para handle_nsfw_clip",
            len(nsfw_failures),
        )
        for r in nsfw_failures:
            handle_nsfw_clip(
                state=state,
                clip_idx=r["clip_idx"],
                nsfw_error=r["nsfw_error"],
                original_prompt=r["nsfw_prompt"],
                board_url=r["board_url"],
                output_dir=output_dir,
            )

    # Verifica se todos os clips foram gerados.
    all_clip_ids = {cd["clip_id"] for cd in clip_dicts}
    missing = [
        k for k in all_clip_ids
        if str(k) not in state.state.get("clips", {})
        or not state.state["clips"][str(k)].get("public_url")
    ]
    if missing:
        reasons: list[str] = []
        if lint_failures:
            reasons.append(f"{len(lint_failures)} lint_fail (idxs={[r['clip_idx'] for r in lint_failures]})")
        if nsfw_failures:
            reasons.append(f"{len(nsfw_failures)} NSFW (idxs={[r['clip_idx'] for r in nsfw_failures]})")
        if other_failures:
            reasons.append(f"{len(other_failures)} other_failures (idxs={[r['clip_idx'] for r in other_failures]})")
        raise RuntimeError(
            f"[DYNAMIC] Etapa 6 incompleta: clips ausentes {sorted(missing)}. "
            f"Causas: {'; '.join(reasons) if reasons else '<unknown>'}"
        )

    logger.info("[ 6/9 ] [DYNAMIC] Todos os %d clips prontos", n_clips)
    state.mark_step("clips")


__all__ = [
    "run",
    "run_dynamic",
    "build_clip_payload",
    "model_variant_for",
    "_resolve_seedance_model",
    "_seedance_model_variant",
]
