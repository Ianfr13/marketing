"""Phase 9.4 Plan 03 — audit-event emission for hero_scene cascade fallback.

`_resolve_hero_scene` should emit `hero_scene_fallback_to_default` when
the cascade falls through to `fmt.frontmatter.default_hero` (signal of how
often the new architecture is bypassed). When `visual_concept.scene_description`
wins, no fallback event is emitted.
"""
from __future__ import annotations

import json
import types
from pathlib import Path

import pytest

from lib.format_loader import Format
from lib.logger import tail
from lib.prompt_builder import _resolve_hero_scene


def _make_fmt(default_hero: str | None = None) -> Format:
    fm: dict = {"id": "F999", "name": "Test"}
    if default_hero is not None:
        fm["default_hero"] = default_hero
    return Format(
        id="F999",
        frontmatter=types.MappingProxyType(fm),
        body_md="",
        template="",
        template_color_defaults=types.MappingProxyType({}),
        source_path=Path("/tmp/F999.md"),
    )


def test_no_fallback_event_when_visual_concept_wins(tmp_path):
    fmt = _make_fmt(default_hero="OLD_DEFAULT")
    design_entry = {
        "visual_concept": {
            "hero_id": "h1",
            "scene_description": "WINNING_SCENE",
            "supporting_elements_used": [],
            "avoided": [],
        }
    }
    out = _resolve_hero_scene(design_entry=design_entry, fmt=fmt, ws=tmp_path)
    assert out == "WINNING_SCENE"
    # Verify no fallback event was logged.
    events = tail(tmp_path, phase="foundation") if (tmp_path / ".log").exists() else []
    assert not any(e.get("event") == "hero_scene_fallback_to_default" for e in events)


def test_fallback_event_emitted_when_default_hero_wins(tmp_path):
    fmt = _make_fmt(default_hero="OLD_DEFAULT_LINE")
    out = _resolve_hero_scene(design_entry={}, fmt=fmt, ws=tmp_path)
    assert out == "OLD_DEFAULT_LINE"
    events = tail(tmp_path, phase="foundation")
    fallback_events = [e for e in events if e.get("event") == "hero_scene_fallback_to_default"]
    assert len(fallback_events) == 1
    assert fallback_events[0].get("format_id") == "F999"


def test_no_event_when_ws_is_none():
    """ws=None (default) → no logging side-effect; backwards compat for callers
    that don't have a workspace handy (e.g. unit tests, prompt builder used standalone)."""
    fmt = _make_fmt(default_hero="OLD")
    # Should not raise even though ws is missing.
    out = _resolve_hero_scene(design_entry={}, fmt=fmt)
    assert out == "OLD"


def test_no_event_when_both_branches_empty(tmp_path):
    """Cascade falls through completely → returns ""; no fallback event
    (the post-render guard catches the missing var elsewhere)."""
    fmt = _make_fmt(default_hero=None)
    out = _resolve_hero_scene(design_entry={}, fmt=fmt, ws=tmp_path)
    assert out == ""
    events = tail(tmp_path, phase="foundation") if (tmp_path / ".log").exists() else []
    assert not any(e.get("event") == "hero_scene_fallback_to_default" for e in events)
