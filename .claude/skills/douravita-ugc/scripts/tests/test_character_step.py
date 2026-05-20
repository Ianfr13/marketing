"""Testes do scripts.steps.character_prompt — Call 2 CHARACTER."""
from __future__ import annotations

from unittest.mock import patch

import pytest

from scripts.steps.character_prompt import (
    CharacterPromptError,
    generate_character_prompt,
)

_VALID = (
    "A natural, beautiful 62-year-old Brazilian woman with a warm, friendly face — "
    "naturally beautiful in a vibrant approachable way. Hair: shoulder-length chestnut. "
    "Wearing: cream crewneck blouse with three-quarter sleeves, modest. "
    "Standing in modern kitchen with warm neutrals. iPhone front-facing camera, "
    "arm's length, natural phone-sensor grain, no retouch. Head and shoulders fill "
    "the frame, natural warm smile, caught mid-thought. Solo subject, no products in "
    "hand, no on-image text, no watermark, no logo on clothing."
)


def test_first_try_succeeds(briefing_v2_jose: dict) -> None:
    with patch("scripts.steps.character_prompt.call_llm",
               return_value={"character_prompt": _VALID}) as m:
        out = generate_character_prompt(briefing_v2_jose)
    assert out == _VALID
    assert m.call_count == 1


def test_retry_then_succeeds(briefing_v2_jose: dict) -> None:
    bad = {"character_prompt": "tiny prompt"}
    good = {"character_prompt": _VALID}
    with patch("scripts.steps.character_prompt.call_llm",
               side_effect=[bad, good]):
        out = generate_character_prompt(briefing_v2_jose)
    assert out == _VALID


def test_aborts_after_2_failures(briefing_v2_jose: dict) -> None:
    with patch("scripts.steps.character_prompt.call_llm",
               return_value={"character_prompt": "tiny"}):
        with pytest.raises(CharacterPromptError):
            generate_character_prompt(briefing_v2_jose)
