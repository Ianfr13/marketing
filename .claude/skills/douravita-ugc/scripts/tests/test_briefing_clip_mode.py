"""Testes do briefing.py — clip_mode enum (Decisão 13, additive)."""
from __future__ import annotations

import pytest

from scripts.briefing import BriefingError, resolve_clip_mode, validate_briefing


def test_clip_mode_cadenced_legacy_ok(briefing_v1_minimal: dict) -> None:
    validate_briefing(briefing_v1_minimal)  # default = cadenced
    assert resolve_clip_mode(briefing_v1_minimal) == "cadenced"


def test_clip_mode_continuous_alias_ok(briefing_v1_minimal: dict) -> None:
    b = dict(briefing_v1_minimal)
    b["camera_strategy"] = {**b["camera_strategy"], "clip_mode": "continuous"}
    validate_briefing(b)
    assert resolve_clip_mode(b) == "cadenced"  # alias normaliza pra cadenced


def test_clip_mode_tracking_shot_ok(briefing_v1_minimal: dict) -> None:
    b = dict(briefing_v1_minimal)
    b["camera_strategy"] = {**b["camera_strategy"], "clip_mode": "tracking_shot"}
    validate_briefing(b)
    assert resolve_clip_mode(b) == "tracking_shot"


def test_clip_mode_invalid_aborts(briefing_v1_minimal: dict) -> None:
    b = dict(briefing_v1_minimal)
    b["camera_strategy"] = {**b["camera_strategy"], "clip_mode": "bogus_mode"}
    with pytest.raises(BriefingError, match=r"ABORT 0\.4.*clip_mode"):
        validate_briefing(b)
