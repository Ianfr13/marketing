"""validate_board_prompts + validate_clip_prompts.

Spec: docs/superpowers/specs/2026-05-19-douravita-ugc-prompt-generator.md §7.
"""
from __future__ import annotations

import re

# Boards checks
_BOARD_ANTI_AGING: tuple[str, ...] = (
    "year-old", "Brazilian woman with",
    "chestnut hair", "warm hazel eyes", "mole on cheek",
    "senior woman", "older lady",
)
_BOARD_FRAME_INTEGRITY_BANNED: tuple[str, ...] = (
    "split-screen", "grid 2x2", "storyboard sheet", "multiple panels",
)
_BOARD_FRAMING_LITERALS: tuple[str, ...] = (
    "phone-selfie", "phone-on-tripod",
)
_BOARD_VALID_ROLES: frozenset[str] = frozenset(
    {"clip_start", "transition", "video_end"}
)

# Clips checks
_CLIP_PT_BR_LITERALS: tuple[str, ...] = (
    "Brazilian Portuguese (pt-BR)",
    "natural São Paulo accent",
    "articulating each word distinctly",
    "NOT European Portuguese",
)
_CLIP_CONTINUOUS_REQUIRED: tuple[str, ...] = (
    "Single continuous take",
    "NO hard cut", "NO scene change",
)
_CLIP_BANNED_HARD_CUT: str = "Hard cut to."
_CLIP_NEGATIVE_CLOSING: tuple[str, ...] = (
    "No background music", "no narration voiceover",
    "no on-screen captions", "no text overlay",
)
_CLIP_ANTI_SLOP: tuple[str, ...] = (
    "epic", "stunning", "cinematic",
    "dramatic", "dynamic", "mesmerizing",
)
_CLIP_SELFIE_MOTION_VARIANTS: tuple[str, ...] = (
    "handheld micro-shake",
    "handheld shake",
    "subtle handheld",
    "slight handheld",
    "natural handheld",
    "breathing wobble",
)
_CLIP_TRIPOD_MOTION_VARIANTS: tuple[str, ...] = (
    "locked-off on tripod",
    "locked off on tripod",
    "tripod, completely static",
    "tripod, static",
    "static on tripod",
    "static tripod",
)

_BOARD_WC_MIN: int = 10
_BOARD_WC_MAX: int = 60
_CLIP_WC_MIN: int = 100
_CLIP_WC_MAX: int = 600


def validate_board_prompts(
    boards: list[dict], plan: dict
) -> tuple[bool, list[str]]:
    """Checks no batch de boards emitido pela Call 3."""
    violations: list[str] = []
    chunks = plan.get("chunks", [])
    n_clips = len(chunks)

    # N+1 count
    if len(boards) != n_clips + 1:
        violations.append(
            f"N+1 boards count: got {len(boards)}, expected {n_clips + 1}"
        )

    for i, board in enumerate(boards):
        if not isinstance(board, dict):
            violations.append(f"boards[{i}] não é dict")
            continue

        prompt = board.get("board_prompt", "")
        wc = len(prompt.split())
        if wc < _BOARD_WC_MIN or wc > _BOARD_WC_MAX:
            violations.append(
                f"boards[{i}]: word count {wc} fora de "
                f"[{_BOARD_WC_MIN}, {_BOARD_WC_MAX}]"
            )

        text_lower = prompt.lower()
        for tok in _BOARD_ANTI_AGING:
            if tok.lower() in text_lower:
                violations.append(
                    f"boards[{i}]: anti-aging token {tok!r} detectado"
                )

        for tok in _BOARD_FRAME_INTEGRITY_BANNED:
            if tok.lower() in text_lower:
                violations.append(
                    f"boards[{i}]: frame integrity violation {tok!r}"
                )

        if not any(t in prompt for t in _BOARD_FRAMING_LITERALS):
            violations.append(
                f"boards[{i}]: framing literal ausente — esperado "
                f"phone-selfie OU phone-on-tripod"
            )

        # Role enum + posição
        role = board.get("role")
        if role not in _BOARD_VALID_ROLES:
            violations.append(
                f"boards[{i}].role={role!r} inválido. "
                f"Esperado um de: {_BOARD_VALID_ROLES}"
            )
        else:
            if i == 0 and role != "clip_start":
                violations.append(f"boards[0].role deve ser 'clip_start', got {role!r}")
            if 0 < i < len(boards) - 1 and role != "transition":
                violations.append(
                    f"boards[{i}].role deve ser 'transition', got {role!r}"
                )
            if i == len(boards) - 1 and role != "video_end":
                violations.append(
                    f"boards[{i}].role deve ser 'video_end', got {role!r}"
                )

        # Refs
        refs = board.get("refs", [])
        if not isinstance(refs, list) or not refs:
            violations.append(f"boards[{i}].refs vazio ou inválido")
        elif not all(r in ("IMAGE1", "IMAGE2") for r in refs):
            violations.append(
                f"boards[{i}].refs contém valor inválido: {refs}"
            )

    return (len(violations) == 0, violations)


def validate_clip_prompts(
    clips: list[dict], plan: dict
) -> tuple[bool, list[str]]:
    """Checks no batch de clips emitido pela Call 3."""
    violations: list[str] = []
    chunks = plan.get("chunks", [])

    if len(clips) != len(chunks):
        violations.append(
            f"clips count: got {len(clips)}, expected {len(chunks)}"
        )

    for k, clip in enumerate(clips):
        if not isinstance(clip, dict):
            violations.append(f"clips[{k}] não é dict")
            continue

        prompt = clip.get("clip_prompt", "")

        # PT-BR anchor literals
        for lit in _CLIP_PT_BR_LITERALS:
            if lit not in prompt:
                violations.append(
                    f"clips[{k}]: pt-br anchor literal ausente: {lit!r}"
                )

        # Continuous v3.1 required
        for lit in _CLIP_CONTINUOUS_REQUIRED:
            if lit not in prompt:
                violations.append(
                    f"clips[{k}]: continuous v3.1 literal ausente: {lit!r}"
                )

        # Hard cut to. proibido
        if _CLIP_BANNED_HARD_CUT in prompt:
            violations.append(
                f"clips[{k}]: 'Hard cut to.' proibido (cadenced morreu)"
            )

        # Closing block negativo
        for lit in _CLIP_NEGATIVE_CLOSING:
            if lit not in prompt:
                violations.append(
                    f"clips[{k}]: closing negativo ausente: {lit!r}"
                )

        # Anti-slop
        text_lower = prompt.lower()
        for tok in _CLIP_ANTI_SLOP:
            if re.search(r"\b" + re.escape(tok) + r"\b", text_lower):
                violations.append(
                    f"clips[{k}]: anti-slop token {tok!r} detectado"
                )

        # Word count
        wc = len(prompt.split())
        if wc < _CLIP_WC_MIN or wc > _CLIP_WC_MAX:
            violations.append(
                f"clips[{k}]: word count {wc} fora de [{_CLIP_WC_MIN}, {_CLIP_WC_MAX}]"
            )

        # Camera motion casado com POV (aceita variantes — Sonnet às vezes
        # parafraseia o motion literal, mas keywords semânticos têm que estar)
        chunk = chunks[k] if k < len(chunks) else {}
        slot1_pov = chunk.get("slot1", {}).get("pov", "")
        text_lower_chk = prompt.lower()
        if slot1_pov == "SELFIE":
            if not any(v in text_lower_chk for v in _CLIP_SELFIE_MOTION_VARIANTS):
                violations.append(
                    f"clips[{k}]: slot1=SELFIE mas motion vocab ausente "
                    f"(esperado pelo menos UM de: {_CLIP_SELFIE_MOTION_VARIANTS})"
                )
        if slot1_pov == "TRIPOD":
            if not any(v in text_lower_chk for v in _CLIP_TRIPOD_MOTION_VARIANTS):
                violations.append(
                    f"clips[{k}]: slot1=TRIPOD mas motion vocab ausente "
                    f"(esperado pelo menos UM de: {_CLIP_TRIPOD_MOTION_VARIANTS})"
                )

        # Dialogue literal match
        dialogue = chunk.get("dialogue_pt_br", "")
        if dialogue and dialogue not in prompt:
            violations.append(
                f"clips[{k}]: dialogue_pt_br não aparece literal no prompt"
            )

        # input_board_id check
        if clip.get("input_board_id") != k + 1:
            violations.append(
                f"clips[{k}].input_board_id={clip.get('input_board_id')} "
                f"!= esperado {k + 1}"
            )

    return (len(violations) == 0, violations)


__all__ = ["validate_board_prompts", "validate_clip_prompts"]
