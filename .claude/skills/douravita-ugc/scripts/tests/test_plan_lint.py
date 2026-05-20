"""Testes do validate_plan (15 checks)."""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from scripts.lint.plan_lint import validate_plan

FIXTURES = Path(__file__).parent / "fixtures"


def _load_fixture(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text())


def test_valid_plan_passes(briefing_v2_jose: dict) -> None:
    plan = _load_fixture("plan_valid.json")
    briefing_v2_jose["video"]["duration_s"] = 16
    passed, violations = validate_plan(plan, briefing_v2_jose)
    assert passed is True, f"violations inesperadas: {violations}"


def test_invalid_wordcount_fails(briefing_v2_jose: dict) -> None:
    plan = _load_fixture("plan_invalid_wordcount.json")
    briefing_v2_jose["video"]["duration_s"] = 16
    passed, violations = validate_plan(plan, briefing_v2_jose)
    assert passed is False
    assert any("word count" in v.lower() for v in violations)


def test_invalid_continuity_fails(briefing_v2_jose: dict) -> None:
    plan = _load_fixture("plan_invalid_continuity.json")
    briefing_v2_jose["video"]["duration_s"] = 16
    passed, violations = validate_plan(plan, briefing_v2_jose)
    assert passed is False
    assert any("continuity" in v.lower() for v in violations)


def test_banned_phrase_idoso_detected(briefing_v2_jose: dict) -> None:
    plan = _load_fixture("plan_valid.json")
    briefing_v2_jose["video"]["duration_s"] = 16
    plan["chunks"][0]["dialogue_pt_br"] = (
        "Idoso na minha idade não deveria mais jogar bola, mas eu voltei a jogar."
    )
    passed, violations = validate_plan(plan, briefing_v2_jose)
    assert passed is False
    assert any("idoso" in v.lower() for v in violations)


def test_claim_cura_detected(briefing_v2_jose: dict) -> None:
    plan = _load_fixture("plan_valid.json")
    briefing_v2_jose["video"]["duration_s"] = 16
    plan["chunks"][0]["dialogue_pt_br"] = (
        "Eu juro que esse aqui cura o cansaço completamente sem efeito."
    )
    passed, violations = validate_plan(plan, briefing_v2_jose)
    assert passed is False
    assert any("cura" in v.lower() for v in violations)


def test_n_clips_far_from_duration_fails(briefing_v2_jose: dict) -> None:
    plan = _load_fixture("plan_valid.json")
    briefing_v2_jose["video"]["duration_s"] = 120  # esperado N≈15; plan tem N=2
    passed, violations = validate_plan(plan, briefing_v2_jose)
    assert passed is False
    assert any("n_clips" in v.lower() or "duration" in v.lower()
               for v in violations)


def test_pt_pt_token_detected(briefing_v2_jose: dict) -> None:
    plan = _load_fixture("plan_valid.json")
    briefing_v2_jose["video"]["duration_s"] = 16
    plan["chunks"][0]["dialogue_pt_br"] = (
        "Tu estás a ver que eu cá ando bem melhor com isto agora."
    )
    passed, violations = validate_plan(plan, briefing_v2_jose)
    assert passed is False
    assert any("pt-pt" in v.lower() or "pt_pt" in v.lower() for v in violations)
