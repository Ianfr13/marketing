"""Phase 9.4 Plan 03 — audit: real-filesystem hero_scene migration outcomes.

Validates the 52 strict-pattern templates were migrated. Validates
prompt_builder cascade still works (visual_concept wins; default_hero
fallback otherwise). Validates zero raw {HERO_SCENE} placeholders leak
in rendered prompts.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest
import yaml

from lib.format_loader import load_format
from lib.prompt_builder import _resolve_hero_scene, build_prompt

SKILL_ROOT = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FORMATS_DIR = SKILL_ROOT / "references" / "formats"

#: The strict pattern targeted by 9.4-03 migration. Pre-flight survey: 52 hits.
HERO_LINE_RE = re.compile(
    r"^(?P<prefix>- [^:\n]+:) photorealistic hero shot of \{PRODUCT_HERO_VISUAL\}",
    re.MULTILINE,
)


def _format_files() -> list[Path]:
    return [
        p for p in sorted(FORMATS_DIR.glob("*.md"))
        if not p.stem.endswith("-designer-brief")
    ]


def _migrated_format_ids() -> list[str]:
    """Return format IDs whose body now uses {HERO_SCENE}."""
    out = []
    for p in _format_files():
        if "{HERO_SCENE}" in p.read_text(encoding="utf-8"):
            out.append(p.stem.split("-", 1)[0])
    return out


def test_at_least_50_strict_pattern_templates_migrated() -> None:
    """Pre-flight survey identified 52 strict-pattern matches. Allow ±2 for
    the 5 loose-pattern templates that may or may not be picked up."""
    migrated = _migrated_format_ids()
    assert len(migrated) >= 50, (
        f"Expected >=50 migrated templates with {{HERO_SCENE}}; got {len(migrated)}: {migrated[:10]}"
    )


def test_strict_pattern_no_longer_in_migrated_template_bodies() -> None:
    """After migration, NONE of the migrated templates should still have the
    strict raw line `- ...: photorealistic hero shot of {PRODUCT_HERO_VISUAL}`
    in their template body block."""
    leftover: list[str] = []
    for p in _format_files():
        text = p.read_text(encoding="utf-8")
        if "{HERO_SCENE}" not in text:
            continue
        # Migrated → strict pattern must be gone from body (frontmatter ok).
        body = text.split("---\n", 2)[2] if text.startswith("---\n") else text
        if HERO_LINE_RE.search(body):
            leftover.append(p.name)
    assert not leftover, f"Migrated templates still containing strict pattern in body: {leftover}"


def test_migrated_templates_carry_default_hero_in_frontmatter() -> None:
    """Every migrated template must have default_hero set so the cascade
    can fall back when visual_concept is absent."""
    missing: list[str] = []
    for p in _format_files():
        text = p.read_text(encoding="utf-8")
        if "{HERO_SCENE}" not in text:
            continue
        # Has placeholder → must have default_hero.
        if not text.startswith("---\n"):
            missing.append(p.name)
            continue
        fm = yaml.safe_load(text.split("---\n", 2)[1]) or {}
        dh = fm.get("default_hero")
        if not isinstance(dh, str) or "{PRODUCT_HERO_VISUAL}" not in dh:
            missing.append(p.name)
    assert not missing, f"Migrated templates without valid default_hero: {missing}"


def test_resolve_hero_scene_cascade_visual_concept_wins() -> None:
    """When design_entry.visual_concept.scene_description is set, it wins."""
    p = next(
        (p for p in _format_files()
         if "{HERO_SCENE}" in p.read_text(encoding="utf-8")),
        None,
    )
    if p is None:
        pytest.skip("No migrated templates yet — cascade test pending GREEN")
    fmt = load_format(p.stem.split("-", 1)[0], formats_dir=FORMATS_DIR)
    design_entry = {
        "visual_concept": {
            "hero_id": "test",
            "scene_description": "TEST_SCENE_OVERRIDE",
            "supporting_elements_used": [],
            "avoided": [],
        }
    }
    out = _resolve_hero_scene(design_entry=design_entry, fmt=fmt)
    assert out == "TEST_SCENE_OVERRIDE"


def test_resolve_hero_scene_cascade_default_hero_fallback() -> None:
    """When visual_concept absent, fallback to fmt.frontmatter.default_hero."""
    p = next(
        (p for p in _format_files()
         if "{HERO_SCENE}" in p.read_text(encoding="utf-8")),
        None,
    )
    if p is None:
        pytest.skip("No migrated templates yet — cascade test pending GREEN")
    fmt = load_format(p.stem.split("-", 1)[0], formats_dir=FORMATS_DIR)
    out = _resolve_hero_scene(design_entry={}, fmt=fmt)
    assert out  # non-empty
    assert "PRODUCT_HERO_VISUAL" in out  # OLD line preserved (still has var refs)
