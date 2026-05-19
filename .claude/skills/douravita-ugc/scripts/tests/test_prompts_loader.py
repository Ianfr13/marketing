"""Testes do loader de system prompts."""
from __future__ import annotations

import pytest

from scripts.steps._prompts import (
    PHASES,
    PromptLoadError,
    load_system_prompt,
)


def test_phases_constant() -> None:
    assert PHASES == ("plan", "character", "visual")


def test_load_plan_includes_core_voice() -> None:
    out = load_system_prompt("plan")
    assert "LONGEVIDADE ATIVA" in out  # de _core_voice.md
    assert "Phase: PLAN" in out         # de plan.md
    assert "---" in out                 # separator


def test_load_character() -> None:
    out = load_system_prompt("character")
    assert "LONGEVIDADE ATIVA" in out
    assert "Phase: CHARACTER" in out


def test_load_visual() -> None:
    out = load_system_prompt("visual")
    assert "LONGEVIDADE ATIVA" in out
    assert "Phase: VISUAL" in out


def test_load_unknown_phase_raises() -> None:
    with pytest.raises(PromptLoadError, match="phase desconhecida"):
        load_system_prompt("nonexistent")
