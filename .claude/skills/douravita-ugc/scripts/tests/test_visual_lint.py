"""Testes do validate_board_prompts + validate_clip_prompts."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from scripts.lint.visual_lint import (
    validate_board_prompts,
    validate_clip_prompts,
)

FIXTURES = Path(__file__).parent / "fixtures"


@pytest.fixture
def plan_valid() -> dict:
    return json.loads((FIXTURES / "plan_valid.json").read_text())


@pytest.fixture
def boards_valid(plan_valid: dict) -> list[dict]:
    n = plan_valid["n_clips"]
    boards = []
    for i in range(n + 1):
        role = (
            "clip_start" if i == 0
            else "video_end" if i == n
            else "transition"
        )
        used_by = (
            [1] if i == 0
            else [n] if i == n
            else [i, i + 1]
        )
        boards.append({
            "board_id": i + 1,
            "role": role,
            "arc_role": plan_valid["chunks"][min(i, n - 1)]["arc_role"],
            "board_prompt": (
                "Leaning toward the lens with brow furrowed, looking pensive. "
                "Tight close-up phone-selfie, 9:16."
            ),
            "refs": ["IMAGE1"],
            "used_by_clips": used_by,
        })
    return boards


@pytest.fixture
def clips_valid(plan_valid: dict, boards_valid: list[dict]) -> list[dict]:
    clips = []
    for k, chunk in enumerate(plan_valid["chunks"]):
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
    return clips


def test_boards_valid_passes(boards_valid: list[dict], plan_valid: dict) -> None:
    passed, violations = validate_board_prompts(boards_valid, plan_valid)
    assert passed is True, f"unexpected: {violations}"


def test_boards_wrong_count_fails(boards_valid: list[dict], plan_valid: dict) -> None:
    boards_short = boards_valid[:-1]  # tira o video_end
    passed, violations = validate_board_prompts(boards_short, plan_valid)
    assert passed is False
    assert any("N+1" in v or "count" in v.lower() for v in violations)


def test_boards_anti_aging_fails(boards_valid: list[dict], plan_valid: dict) -> None:
    boards_valid[0]["board_prompt"] = (
        "62-year-old senior woman holding the jar. Tight close-up phone-selfie, 9:16."
    )
    passed, violations = validate_board_prompts(boards_valid, plan_valid)
    assert passed is False
    assert any("anti-aging" in v.lower() or "year-old" in v.lower() for v in violations)


def test_clips_valid_passes(clips_valid: list[dict], plan_valid: dict) -> None:
    passed, violations = validate_clip_prompts(clips_valid, plan_valid)
    assert passed is True, f"unexpected: {violations}"


def test_clips_missing_pt_br_anchor_fails(clips_valid: list[dict], plan_valid: dict) -> None:
    clips_valid[0]["clip_prompt"] = clips_valid[0]["clip_prompt"].replace(
        "NOT European Portuguese", ""
    )
    passed, violations = validate_clip_prompts(clips_valid, plan_valid)
    assert passed is False
    assert any("european portuguese" in v.lower() or "pt-br" in v.lower()
               for v in violations)


def test_clips_hard_cut_string_present_fails(clips_valid: list[dict], plan_valid: dict) -> None:
    clips_valid[0]["clip_prompt"] += " Hard cut to."
    passed, violations = validate_clip_prompts(clips_valid, plan_valid)
    assert passed is False
    assert any("hard cut" in v.lower() for v in violations)
