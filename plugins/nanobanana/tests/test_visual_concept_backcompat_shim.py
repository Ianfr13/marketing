"""Phase 9.4 Plan 04 — visual_concept backwards-compat shim tests.

Existing design_bank cells (pre-09.4-04 omega-3 etc.) lack visual_concept.
The shim auto-backfills from `format.frontmatter.default_hero` (set by 9.4-03
migration) and emits a `deprecated_visual_concept_missing` audit event so
operators can track legacy-data removal. Scheduled-for-removal post Phase 9.5.
"""
from __future__ import annotations

import types
from pathlib import Path

import pytest

from lib.format_loader import Format
from lib.logger import tail


def _make_fmt(default_hero: str | None = "old hero text") -> Format:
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


def test_ensure_visual_concept_backfills_from_default_hero(tmp_path):
    """Legacy entry without visual_concept gets shim-backfilled from default_hero."""
    from lib.design_compat import ensure_visual_concept

    legacy_entry = {
        "color_lock": {"fundo": "#000", "texto_principal": "#FFF",
                       "cta_bg": "#000", "cta_text": "#FFF"},
        # no visual_concept
    }
    fmt = _make_fmt(default_hero="legacy hero default text more than 30 chars long")
    out = ensure_visual_concept(legacy_entry, fmt=fmt, ws=tmp_path)
    assert "visual_concept" in out
    assert out["visual_concept"]["hero_id"] == "legacy-default"
    assert "legacy hero default text" in out["visual_concept"]["scene_description"]
    assert out["visual_concept"]["supporting_elements_used"] == []
    assert out["visual_concept"]["avoided"] == []


def test_deprecated_event_emitted_when_visual_concept_missing(tmp_path):
    from lib.design_compat import ensure_visual_concept

    legacy_entry = {"color_lock": {}}
    fmt = _make_fmt(default_hero="legacy text 40+ characters long for shim")
    ensure_visual_concept(legacy_entry, fmt=fmt, ws=tmp_path)
    events = tail(tmp_path, phase="foundation")
    assert any(e.get("event") == "deprecated_visual_concept_missing" for e in events)


def test_no_event_when_visual_concept_present(tmp_path):
    from lib.design_compat import ensure_visual_concept

    entry = {
        "color_lock": {},
        "visual_concept": {
            "hero_id": "h1",
            "scene_description": "x" * 50,
            "supporting_elements_used": [],
            "avoided": [],
        },
    }
    fmt = _make_fmt(default_hero="ignored")
    out = ensure_visual_concept(entry, fmt=fmt, ws=tmp_path)
    # Untouched
    assert out["visual_concept"]["hero_id"] == "h1"
    events = tail(tmp_path, phase="foundation") if (tmp_path / ".log").exists() else []
    assert not any(e.get("event") == "deprecated_visual_concept_missing" for e in events)


def test_shim_no_default_hero_minimal_stub(tmp_path):
    """When format has no default_hero either (ancient, pre-9.4-03), shim still
    produces a minimal valid visual_concept stub so schema validation passes."""
    from lib.design_compat import ensure_visual_concept

    fmt = _make_fmt(default_hero=None)
    legacy_entry = {"color_lock": {}}
    out = ensure_visual_concept(legacy_entry, fmt=fmt, ws=tmp_path)
    vc = out["visual_concept"]
    assert vc["hero_id"]  # truthy kebab-snake
    assert len(vc["scene_description"]) >= 30  # minLength contract
    assert len(vc["scene_description"]) <= 1000


def test_shim_returns_new_dict_not_mutates_input(tmp_path):
    from lib.design_compat import ensure_visual_concept

    legacy_entry = {"color_lock": {"fundo": "#000"}}
    fmt = _make_fmt(default_hero="legacy 30+ characters needed for valid scene_description")
    out = ensure_visual_concept(legacy_entry, fmt=fmt, ws=tmp_path)
    # Input untouched (no visual_concept added in place)
    assert "visual_concept" not in legacy_entry
    # Output has it
    assert "visual_concept" in out
