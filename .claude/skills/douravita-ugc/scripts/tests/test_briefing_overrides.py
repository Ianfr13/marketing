"""Testes do briefing.py — boards_overrides[K].extra_refs opcional (Decisão 14)."""
from __future__ import annotations

import pytest

from scripts.briefing import BriefingError, validate_briefing


def test_overrides_absent_ok(briefing_v1_minimal: dict) -> None:
    validate_briefing(briefing_v1_minimal)


def test_overrides_with_one_extra_ref_ok(briefing_v1_minimal: dict) -> None:
    b = dict(briefing_v1_minimal)
    b["video"] = {**b["video"], "duration_s": 30}
    b["boards_overrides"] = {
        1: {
            "extra_refs": [
                {"path": "./assets/leitao.jpg", "role": "object", "name": "leitao"}
            ]
        }
    }
    validate_briefing(b)


def test_overrides_cap_2_extras(briefing_v1_minimal: dict) -> None:
    b = dict(briefing_v1_minimal)
    b["video"] = {**b["video"], "duration_s": 30}
    b["boards_overrides"] = {
        1: {
            "extra_refs": [
                {"path": "./a.jpg", "role": "object", "name": "a"},
                {"path": "./b.jpg", "role": "style", "name": "b"},
                {"path": "./c.jpg", "role": "environment", "name": "c"},  # 3 > cap=2
            ]
        }
    }
    with pytest.raises(BriefingError, match=r"ABORT 0\.15.*excede cap 2"):
        validate_briefing(b)


def test_overrides_invalid_role_aborts(briefing_v1_minimal: dict) -> None:
    b = dict(briefing_v1_minimal)
    b["video"] = {**b["video"], "duration_s": 30}
    b["boards_overrides"] = {
        1: {
            "extra_refs": [
                {"path": "./a.jpg", "role": "bogus_role", "name": "a"}
            ]
        }
    }
    with pytest.raises(BriefingError, match=r"ABORT 0\.16.*role"):
        validate_briefing(b)


def test_overrides_invalid_name_aborts(briefing_v1_minimal: dict) -> None:
    b = dict(briefing_v1_minimal)
    b["video"] = {**b["video"], "duration_s": 30}
    b["boards_overrides"] = {
        1: {
            "extra_refs": [
                {"path": "./a.jpg", "role": "object", "name": "Invalid_Name"}
            ]
        }
    }
    with pytest.raises(BriefingError, match=r"ABORT 0\.16.*name"):
        validate_briefing(b)


def test_overrides_board_out_of_range_aborts(briefing_v1_minimal: dict) -> None:
    b = dict(briefing_v1_minimal)
    b["video"] = {**b["video"], "duration_s": 30}  # N=2
    b["boards_overrides"] = {
        99: {  # K=99 fora de [1..2]
            "extra_refs": [{"path": "./a.jpg", "role": "object", "name": "a"}]
        }
    }
    with pytest.raises(BriefingError, match=r"ABORT 0\.15.*fora de"):
        validate_briefing(b)
