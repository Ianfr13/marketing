"""Phase 9.4: {HERO_SCENE} substitution tests (Plan 09.4-01).

Cascade verified:
  design_entry.visual_concept.scene_description
    > fmt.frontmatter.default_hero
    > empty (caught by post-render MissingVariableError when template uses it)
"""
from __future__ import annotations

from types import SimpleNamespace

import pytest

from lib.prompt_builder import _resolve_hero_scene


def _fmt(default_hero: str | None = None):
    fm = {"id": "FAKE", "name": "fake", "aspect_ratios": {"1:1": {"pixels": "1080x1080"}}}
    if default_hero is not None:
        fm["default_hero"] = default_hero
    return SimpleNamespace(
        id="FAKE",
        frontmatter=fm,
        body_md="",
        template="",
        template_color_defaults={},
        source_path=None,
    )


def test_hero_scene_uses_visual_concept_when_present() -> None:
    design = {"visual_concept": {"scene_description": "azure ocean wave at dawn"}}
    fmt = _fmt(default_hero="ignored")
    assert _resolve_hero_scene(design_entry=design, fmt=fmt) == "azure ocean wave at dawn"


def test_hero_scene_falls_back_to_frontmatter_default_hero() -> None:
    fmt = _fmt(default_hero="premium product on marble")
    assert _resolve_hero_scene(design_entry={}, fmt=fmt) == "premium product on marble"


def test_hero_scene_empty_visual_concept_falls_through_to_default() -> None:
    """visual_concept present but scene_description blank → default_hero wins."""
    design = {"visual_concept": {"scene_description": "  "}}
    fmt = _fmt(default_hero="fallback scene")
    assert _resolve_hero_scene(design_entry=design, fmt=fmt) == "fallback scene"


def test_hero_scene_returns_empty_when_neither_source() -> None:
    fmt = _fmt(default_hero=None)
    assert _resolve_hero_scene(design_entry={}, fmt=fmt) == ""


def test_hero_scene_visual_concept_non_string_ignored() -> None:
    """Defensive — non-string scene_description ignored, falls through."""
    design = {"visual_concept": {"scene_description": 123}}
    fmt = _fmt(default_hero="default fallback")
    assert _resolve_hero_scene(design_entry=design, fmt=fmt) == "default fallback"


def test_hero_scene_design_entry_not_dict_returns_default() -> None:
    """Defensive — legacy list-shaped design_entry path."""
    fmt = _fmt(default_hero="legacy default")
    assert _resolve_hero_scene(design_entry={}, fmt=fmt) == "legacy default"


# ---------------------------------------------------------------------------
# End-to-end: build_prompt with HERO_SCENE in template
# ---------------------------------------------------------------------------


def _minimal_format_with_hero_scene_template():
    """Build a Format-like with a template that consumes {HERO_SCENE}."""
    template = (
        "FORMAT_BODY_START\n"
        "Headline: {HEADLINE}\n"
        "Hero scene: {HERO_SCENE}\n"
        "FORMAT_BODY_END\n"
    )
    fm = {
        "id": "FAKE",
        "name": "fake",
        "aspect_ratios": {"1:1": {"pixels": "1080x1080", "recommended": True}},
        "default_hero": "the format default hero scene",
    }
    return SimpleNamespace(
        id="FAKE",
        frontmatter=fm,
        body_md="",
        template=template,
        template_color_defaults={
            "BG_PRIMARY": "#000000", "TEXT_PRIMARY": "#FFFFFF",
            "CTA_BG": "#FFFFFF", "CTA_TEXT": "#000000",
        },
        source_path=None,
    )

    def pixels_for(ar):  # not used here
        return "1080x1080"


def test_build_prompt_substitutes_hero_scene_from_visual_concept() -> None:
    from lib.prompt_builder import build_prompt

    fmt = _minimal_format_with_hero_scene_template()
    # SimpleNamespace lacks pixels_for — patch via attribute
    fmt.pixels_for = lambda ar: "1080x1080"

    out = build_prompt(
        criativo={"id": "C1", "aspect_ratio": "1:1"},
        copy_entry={"text_lock": {"headline": "TEST", "cta_button": "BUY"}},
        design_entry={"visual_concept": {"scene_description": "designer scene"}},
        fmt=fmt,
        briefing={"produto": {"nome": "X", "categoria": "y"}},
    )
    assert "designer scene" in out
    assert "{HERO_SCENE}" not in out


def test_build_prompt_substitutes_hero_scene_from_default_hero() -> None:
    from lib.prompt_builder import build_prompt

    fmt = _minimal_format_with_hero_scene_template()
    fmt.pixels_for = lambda ar: "1080x1080"

    out = build_prompt(
        criativo={"id": "C1", "aspect_ratio": "1:1"},
        copy_entry={"text_lock": {"headline": "TEST", "cta_button": "BUY"}},
        design_entry={},
        fmt=fmt,
        briefing={"produto": {"nome": "X", "categoria": "y"}},
    )
    assert "the format default hero scene" in out
    assert "{HERO_SCENE}" not in out
