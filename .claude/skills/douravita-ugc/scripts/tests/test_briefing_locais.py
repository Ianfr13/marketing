"""Testes do briefing.py — locais[] opcional (Decisão 12, additive)."""
from __future__ import annotations

import pytest

from scripts.briefing import BriefingError, n_clips_for, validate_briefing


def test_locais_absent_legacy_path_ok(briefing_v1_minimal: dict) -> None:
    """Briefing sem locais[] continua válido (legacy single local)."""
    validate_briefing(briefing_v1_minimal)


def test_n_clips_for():
    # Espelha skill.calculate_pipeline: max(1, (d+4)//8)
    assert n_clips_for(15) == 2     # (15+4)//8 = 2
    assert n_clips_for(30) == 4     # (30+4)//8 = 4
    assert n_clips_for(146) == 18   # (146+4)//8 = 18
    assert n_clips_for(60) == 8     # (60+4)//8 = 8


def test_locais_disjoint_coverage_ok(briefing_v1_minimal: dict) -> None:
    """locais[] com cobertura disjunta exata válido."""
    b = dict(briefing_v1_minimal)
    b["video"] = {**b["video"], "duration_s": 15}  # N=2
    b["locais"] = [
        {
            "slug": "kitchen",
            "tipo": "kitchen",
            "paleta": "warm wood and cream",
            "ancoras_visuais": ["window left", "marble counter", "pendant lamp"],
            "hora_do_dia": "late morning daylight",
            "boards": [1],
        },
        {
            "slug": "living-room",
            "tipo": "living room",
            "paleta": "neutral beige and tan",
            "ancoras_visuais": ["bookshelf", "armchair", "floor lamp"],
            "hora_do_dia": "early evening warm light",
            "boards": [2],
        },
    ]
    validate_briefing(b)


def test_locais_overlap_aborts(briefing_v1_minimal: dict) -> None:
    b = dict(briefing_v1_minimal)
    b["video"] = {**b["video"], "duration_s": 15}  # N=2
    b["locais"] = [
        {
            "slug": "a", "tipo": "a", "paleta": "warm a a a",
            "ancoras_visuais": ["one anchor", "two anchor", "three anchor"],
            "hora_do_dia": "noon a a a",
            "boards": [1, 2],
        },
        {
            "slug": "b", "tipo": "b", "paleta": "cool b b b",
            "ancoras_visuais": ["xxx anchor", "yyy anchor", "zzz anchor"],
            "hora_do_dia": "noon b b b",
            "boards": [2],  # overlap with first
        },
    ]
    with pytest.raises(BriefingError, match=r"ABORT 0\.13.*overlap"):
        validate_briefing(b)


def test_locais_incomplete_coverage_aborts(briefing_v1_minimal: dict) -> None:
    b = dict(briefing_v1_minimal)
    b["video"] = {**b["video"], "duration_s": 15}  # N=2
    b["locais"] = [
        {
            "slug": "a", "tipo": "a", "paleta": "warm a a a",
            "ancoras_visuais": ["one anchor", "two anchor", "three anchor"],
            "hora_do_dia": "noon a a a",
            "boards": [1],  # missing 2
        }
    ]
    with pytest.raises(BriefingError, match=r"ABORT 0\.13.*incompleta"):
        validate_briefing(b)


def test_locais_board_out_of_range_aborts(briefing_v1_minimal: dict) -> None:
    b = dict(briefing_v1_minimal)
    b["video"] = {**b["video"], "duration_s": 15}  # N=2
    b["locais"] = [
        {
            "slug": "a", "tipo": "a", "paleta": "warm a a a",
            "ancoras_visuais": ["one anchor", "two anchor", "three anchor"],
            "hora_do_dia": "noon a a a",
            "boards": [1, 99],  # 99 fora de [1..2]
        }
    ]
    with pytest.raises(BriefingError, match=r"ABORT 0\.13.*fora de"):
        validate_briefing(b)


def test_locais_missing_required_field_aborts(briefing_v1_minimal: dict) -> None:
    b = dict(briefing_v1_minimal)
    b["video"] = {**b["video"], "duration_s": 8}  # N=1
    b["locais"] = [
        {
            "slug": "a",
            # missing tipo
            "paleta": "warm a a a",
            "ancoras_visuais": ["one anchor", "two anchor", "three anchor"],
            "hora_do_dia": "noon a a a",
            "boards": [1],
        }
    ]
    with pytest.raises(BriefingError, match=r"ABORT 0\.12.*tipo"):
        validate_briefing(b)
