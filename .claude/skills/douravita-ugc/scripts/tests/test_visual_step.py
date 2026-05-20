"""Testes do scripts.steps.visual_prompts — orquestração da Call 3."""
from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import patch

import pytest

from scripts.steps.visual_prompts import (
    VisualPromptsError,
    generate_visual_prompts,
)

FIXTURES = Path(__file__).parent / "fixtures"


def _plan() -> dict:
    return json.loads((FIXTURES / "plan_valid.json").read_text())


def _build_valid_visual(plan: dict) -> dict:
    """Constrói um dict {boards, clips} que passa validate_board_prompts + validate_clip_prompts."""
    n = plan["n_clips"]
    boards = []
    for i in range(n + 1):
        role = ("clip_start" if i == 0
                else "video_end" if i == n
                else "transition")
        used_by = ([1] if i == 0
                   else [n] if i == n
                   else [i, i + 1])
        boards.append({
            "board_id": i + 1,
            "role": role,
            "arc_role": plan["chunks"][min(i, n - 1)]["arc_role"],
            "board_prompt": (
                "Leaning toward the lens with brow furrowed, looking pensive. "
                "Tight close-up phone-selfie, 9:16."
            ),
            "refs": ["IMAGE1"],
            "used_by_clips": used_by,
        })

    clips = []
    for k, chunk in enumerate(plan["chunks"]):
        prompt = (
            "A 9:16 vertical UGC clip continuing from the input image. "
            "The same woman from IMAGE1, same kitchen, same lighting. "
            "She speaks in clear Brazilian Portuguese (pt-BR) with a natural São Paulo "
            "accent, articulating each word distinctly at a calm conversational pace, "
            "NOT European Portuguese. She speaks: " + chunk["dialogue_pt_br"] + " "
            "Single continuous take, 8 seconds, NO hard cut, NO scene change, NO fade. "
            "slight natural handheld micro-shake from her grip, breathing wobble only, "
            "no panning, no zoom. " * 3 +
            "No background music, no narration voiceover, no on-screen captions, "
            "no text overlay. Lip-sync precise to the spoken words."
        )
        clips.append({
            "clip_id": k + 1,
            "arc_role": chunk["arc_role"],
            "clip_prompt": prompt,
            "input_board_id": k + 1,
        })

    return {"boards": boards, "clips": clips}


def test_first_try_succeeds() -> None:
    plan = _plan()
    valid = _build_valid_visual(plan)
    with patch("scripts.steps.visual_prompts.call_llm",
               return_value=valid) as m:
        out = generate_visual_prompts(
            briefing={"slug": "test"}, plan=plan,
            character_url="https://example.com/c.png",
            product_url="https://example.com/p.png",
        )
    assert out == valid
    assert m.call_count == 1


def test_retry_then_succeeds() -> None:
    plan = _plan()
    valid = _build_valid_visual(plan)
    bad = _build_valid_visual(plan)
    bad["boards"][0]["board_prompt"] = "tiny"  # word count fail
    with patch("scripts.steps.visual_prompts.call_llm",
               side_effect=[bad, valid]):
        out = generate_visual_prompts(
            briefing={"slug": "test"}, plan=plan,
            character_url="https://example.com/c.png",
            product_url="https://example.com/p.png",
        )
    assert out == valid


def test_aborts_after_2_failures() -> None:
    plan = _plan()
    bad = _build_valid_visual(plan)
    bad["boards"][0]["board_prompt"] = "tiny"
    with patch("scripts.steps.visual_prompts.call_llm", return_value=bad):
        with pytest.raises(VisualPromptsError):
            generate_visual_prompts(
                briefing={"slug": "test"}, plan=plan,
                character_url="https://example.com/c.png",
                product_url="https://example.com/p.png",
            )
