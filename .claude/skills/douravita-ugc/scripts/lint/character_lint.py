"""validate_character_prompt() — 7 checks pós-Sonnet CHARACTER call.

Spec: docs/superpowers/specs/2026-05-19-douravita-ugc-prompt-generator.md §7.
"""
from __future__ import annotations

import re

_BEAUTY_FLOOR_TERMS: tuple[str, ...] = (
    "naturally beautiful", "attractive",
    "warm friendly face", "warm, friendly face",
    "vibrant approachable", "vibrant, approachable",
    "naturally handsome", "kind face",
)
_UGC_ANCHOR_LITERALS: tuple[str, ...] = (
    "iPhone front-facing camera", "phone-sensor grain", "no retouch",
)
_MODESTY_TERMS: tuple[str, ...] = (
    "crewneck", "closed neckline", "modest",
    "long-sleeve", "three-quarter sleeve",
    "collared shirt", "polo shirt",
)
_ANTI_AGING_BANNED: tuple[str, ...] = (
    "flawless", "radiant", "glowing skin", "cinematic",
    "professional headshot", "model-quality", "salt-and-pepper",
    "Globo novela", "advertising-campaign-grade",
    "NOT a grandmother", "senior woman", "older lady",
)
_PRODUCT_IN_HAND: tuple[str, ...] = (
    "holding the product", "holding a product",
    "with the bottle", "with the jar",
    "holds the bottle", "holds the jar",
    "is holding the product",
)
_NO_TEXT_LITERALS: tuple[str, ...] = (
    "no on-image text", "no watermark", "no logo",
)

_MIN_WORDS: int = 70
_MAX_WORDS: int = 150


def validate_character_prompt(prompt: str) -> tuple[bool, list[str]]:
    """7 checks no character_prompt emitido pela Call 2.

    Returns:
        `(passed, violations)`. passed = True sse violations == [].
    """
    if not isinstance(prompt, str):
        return False, [f"prompt não é string, got {type(prompt).__name__}"]

    violations: list[str] = []
    text_lower = prompt.lower()

    # Check 1: Beauty floor presente
    if not any(t.lower() in text_lower for t in _BEAUTY_FLOOR_TERMS):
        violations.append(
            f"beauty floor ausente — esperado pelo menos UM de: {_BEAUTY_FLOOR_TERMS}"
        )

    # Check 2: UGC anchor literal presente (todos os 3)
    missing_anchor = [t for t in _UGC_ANCHOR_LITERALS if t not in prompt]
    if missing_anchor:
        violations.append(f"ugc anchor literal ausente: {missing_anchor}")

    # Check 3: Modesty preservada
    if not any(t.lower() in text_lower for t in _MODESTY_TERMS):
        violations.append(
            f"modesty ausente — esperado pelo menos UM de: {_MODESTY_TERMS}"
        )

    # Check 4: Anti-aging tokens ausentes
    for tok in _ANTI_AGING_BANNED:
        if tok.lower() in text_lower:
            violations.append(f"anti-aging token proibido detectado: {tok!r}")

    # Check 5: Produto na mão proibido
    for phrase in _PRODUCT_IN_HAND:
        if phrase.lower() in text_lower:
            violations.append(f"product in hand proibido: {phrase!r}")

    # Check 6: No-text guard presente
    if not any(t in prompt for t in _NO_TEXT_LITERALS):
        violations.append(
            f"no-text guard ausente — esperado pelo menos UM de: {_NO_TEXT_LITERALS}"
        )

    # Check 7: Word count
    wc = len(prompt.split())
    if wc < _MIN_WORDS or wc > _MAX_WORDS:
        violations.append(
            f"word count {wc} fora de [{_MIN_WORDS}, {_MAX_WORDS}]"
        )

    return (len(violations) == 0, violations)


__all__ = ["validate_character_prompt"]
