"""Testes do judge_phase + JudgeResult."""
from __future__ import annotations

from unittest.mock import patch

import pytest

from scripts.lint.judge import JudgeResult, judge_phase


def test_judge_result_approved_when_score_high() -> None:
    r = JudgeResult(score=8, verdict="approve", violations=[], rationale="OK")
    assert r.approved is True


def test_judge_result_not_approved_when_verdict_reject() -> None:
    r = JudgeResult(score=8, verdict="reject", violations=["x"], rationale="bad")
    assert r.approved is False


def test_judge_result_not_approved_when_score_low() -> None:
    r = JudgeResult(score=6, verdict="approve", violations=[], rationale="OK")
    assert r.approved is False


def test_judge_phase_calls_llm(briefing_v2_jose: dict) -> None:
    mock_response = {
        "score": 9,
        "verdict": "approve",
        "violations": [],
        "rationale": "Voz consistente, narrativa coerente.",
    }
    with patch("scripts.lint.judge.call_llm", return_value=mock_response) as m:
        result = judge_phase("plan", briefing_v2_jose, {"n_clips": 2})
    assert m.call_count == 1
    assert result.score == 9
    assert result.verdict == "approve"
    assert result.approved is True


def test_judge_phase_reject_path(briefing_v2_jose: dict) -> None:
    mock_response = {
        "score": 4,
        "verdict": "reject",
        "violations": ["voz feminina em persona masculina"],
        "rationale": "Briefing pede José Carlos mas dialogue usa 'minha filha'.",
    }
    with patch("scripts.lint.judge.call_llm", return_value=mock_response):
        result = judge_phase("plan", briefing_v2_jose, {"n_clips": 2})
    assert result.approved is False
    assert "feminina" in result.violations[0]
