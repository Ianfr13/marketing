"""Testes do state.py v2 (D10/D11 — plan/character_prompt/visual_prompts/retry_log)."""
from __future__ import annotations

import pytest

from scripts.state import PipelineState


def _new(tmp_path):
    """Helper: cria um PipelineState fresco no tmp_path."""
    return PipelineState.new(tmp_path / "s.json")


def test_set_plan(tmp_path) -> None:
    state = _new(tmp_path)
    state.set_plan({"n_clips": 2, "chunks": []})
    assert state.state["plan"]["n_clips"] == 2


def test_set_character_prompt(tmp_path) -> None:
    state = _new(tmp_path)
    state.set_character_prompt("A natural beautiful 62-year-old woman...")
    assert "62-year-old" in state.state["character_prompt"]


def test_set_visual_prompts(tmp_path) -> None:
    state = _new(tmp_path)
    state.set_visual_prompts({"boards": [{"board_id": 1}], "clips": [{"clip_id": 1}]})
    assert len(state.state["visual_prompts"]["boards"]) == 1


def test_log_retry(tmp_path) -> None:
    state = _new(tmp_path)
    state.log_retry("clip_gen", "clip_3", 2, "timeout", 4.0)
    assert len(state.state["retry_log"]) == 1
    entry = state.state["retry_log"][0]
    assert entry["phase"] == "clip_gen"
    assert entry["item_id"] == "clip_3"
    assert entry["attempt"] == 2
    assert entry["error"] == "timeout"
    assert entry["backoff_s"] == 4.0
    assert "timestamp" in entry


def test_retry_log_appends(tmp_path) -> None:
    state = _new(tmp_path)
    state.log_retry("a", "1", 1, "e1", 1.0)
    state.log_retry("b", "2", 2, "e2", 4.0)
    assert len(state.state["retry_log"]) == 2


def test_state_init_has_new_fields(tmp_path) -> None:
    state = _new(tmp_path)
    assert "plan" in state.state
    assert state.state["plan"] is None
    assert "character_prompt" in state.state
    assert state.state["character_prompt"] is None
    assert "visual_prompts" in state.state
    assert state.state["visual_prompts"] is None
    assert "retry_log" in state.state
    assert state.state["retry_log"] == []
