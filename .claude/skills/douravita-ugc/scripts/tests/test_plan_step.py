"""Testes do scripts.steps.plan — orquestração da Call 1."""
from __future__ import annotations

import json
from pathlib import Path
from unittest.mock import patch

import pytest

from scripts.steps.plan import PlanError, generate_plan

FIXTURES = Path(__file__).parent / "fixtures"


def _valid_plan() -> dict:
    return json.loads((FIXTURES / "plan_valid.json").read_text())


def test_generate_plan_first_try_succeeds(briefing_v2_jose: dict) -> None:
    briefing_v2_jose["video"]["duration_s"] = 16
    valid = _valid_plan()
    with patch("scripts.steps.plan.call_llm", return_value=valid) as mock_llm:
        plan = generate_plan(briefing_v2_jose)
    assert plan == valid
    assert mock_llm.call_count == 1


def test_generate_plan_retry_with_feedback(briefing_v2_jose: dict) -> None:
    briefing_v2_jose["video"]["duration_s"] = 16
    invalid = _valid_plan()
    invalid["chunks"][0]["dialogue_pt_br"] = "muito curto"  # < 15 palavras
    valid = _valid_plan()

    with patch("scripts.steps.plan.call_llm",
               side_effect=[invalid, valid]) as mock_llm:
        plan = generate_plan(briefing_v2_jose)
    assert plan == valid
    assert mock_llm.call_count == 2
    second_call = mock_llm.call_args_list[1]
    # Verifica que o user_prompt da 2ª call contém os violations como feedback
    assert "viol" in second_call.kwargs["user_prompt"].lower() or \
           "fail" in second_call.kwargs["user_prompt"].lower() or \
           "tentativa anterior" in second_call.kwargs["user_prompt"].lower()


def test_generate_plan_aborts_after_2_failures(briefing_v2_jose: dict) -> None:
    briefing_v2_jose["video"]["duration_s"] = 16
    invalid = _valid_plan()
    invalid["chunks"][0]["dialogue_pt_br"] = "muito curto"

    with patch("scripts.steps.plan.call_llm", return_value=invalid):
        with pytest.raises(PlanError, match="2 tentativas|2 attempts|after.*attempt"):
            generate_plan(briefing_v2_jose)
