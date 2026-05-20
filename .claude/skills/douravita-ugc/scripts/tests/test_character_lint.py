"""Testes do validate_character_prompt (7 checks)."""
from __future__ import annotations

from scripts.lint.character_lint import validate_character_prompt

_VALID_PROMPT = (
    "A natural, beautiful 62-year-old Brazilian woman with a warm, friendly face, "
    "naturally beautiful in a vibrant approachable way. Hair: shoulder-length chestnut. "
    "Wearing: cream crewneck blouse with three-quarter sleeves, modest. Standing in modern "
    "kitchen with warm neutrals. iPhone front-facing camera, arm's length, natural "
    "phone-sensor grain, no retouch. Head and shoulders fill the frame, natural warm smile, "
    "caught mid-thought. Solo subject, no products in hand, no on-image text, no watermark, "
    "no logo on clothing."
)


def test_valid_prompt_passes() -> None:
    passed, violations = validate_character_prompt(_VALID_PROMPT)
    assert passed is True, f"unexpected violations: {violations}"


def test_missing_beauty_floor_fails() -> None:
    prompt = _VALID_PROMPT.replace("naturally beautiful in a vibrant approachable way", "")
    prompt = prompt.replace("warm, friendly face, ", "")
    prompt = prompt.replace("naturally beautiful", "")
    passed, violations = validate_character_prompt(prompt)
    assert passed is False
    assert any("beauty floor" in v.lower() for v in violations)


def test_missing_ugc_anchor_fails() -> None:
    prompt = _VALID_PROMPT.replace(
        "iPhone front-facing camera, arm's length, natural phone-sensor grain, no retouch.",
        "",
    )
    passed, violations = validate_character_prompt(prompt)
    assert passed is False
    assert any("ugc anchor" in v.lower() for v in violations)


def test_anti_aging_token_flawless_fails() -> None:
    prompt = _VALID_PROMPT + " She has flawless skin and radiant glow."
    passed, violations = validate_character_prompt(prompt)
    assert passed is False
    assert any("flawless" in v.lower() or "radiant" in v.lower() for v in violations)


def test_product_in_hand_fails() -> None:
    prompt = _VALID_PROMPT.replace(
        "Solo subject, no products in hand,",
        "She is holding the product proudly,",
    )
    passed, violations = validate_character_prompt(prompt)
    assert passed is False
    assert any("product" in v.lower() for v in violations)


def test_no_modesty_fails() -> None:
    prompt = _VALID_PROMPT.replace(
        "cream crewneck blouse with three-quarter sleeves, modest",
        "low-cut top",
    )
    passed, violations = validate_character_prompt(prompt)
    assert passed is False
    assert any("modesty" in v.lower() for v in violations)


def test_word_count_too_short_fails() -> None:
    short_prompt = "A beautiful 62-year-old woman."
    passed, violations = validate_character_prompt(short_prompt)
    assert passed is False
    assert any("word count" in v.lower() for v in violations)
