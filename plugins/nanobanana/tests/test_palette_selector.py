"""Phase 9.3: palette_selector tests (Plan 09.3-01).

Selector consumes (hook, tone) and yields a palette name. Backed by
``references/palettes.yaml`` which carries the 12-role color packs.
Hook heuristic chosen by DR copywriting convention: testimonial /
before-after / social-proof get the premium palette (champanhe + creme),
everything else stays urgency (current behavior).
"""
from __future__ import annotations

from pathlib import Path

import pytest

from lib.palette_selector import (
    DEFAULT_PALETTE,
    HOOK_TO_PALETTE,
    get_palette_colors,
    load_palettes,
    select_palette,
)


SKILL_ROOT = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
PALETTES_PATH = SKILL_ROOT / "references" / "palettes.yaml"


def test_palettes_yaml_exists() -> None:
    assert PALETTES_PATH.exists(), f"missing {PALETTES_PATH}"


def test_load_palettes_returns_urgency_and_premium() -> None:
    data = load_palettes()
    assert "urgency" in data
    assert "premium" in data


def test_each_palette_carries_minimum_12_roles() -> None:
    required_roles = {
        "BG_PRIMARY", "BG_SECONDARY", "ACCENT", "HIGHLIGHT_BURST",
        "CTA_BG", "CTA_TEXT", "TEXT_PRIMARY", "TEXT_SECONDARY",
        "TEXT_MUTED", "BADGE_BG", "BADGE_TEXT", "BORDER",
    }
    palettes = load_palettes()
    for name in ("urgency", "premium"):
        roles = set(palettes[name].keys())
        missing = required_roles - roles
        assert not missing, f"palette {name!r} missing roles: {sorted(missing)}"


def test_select_palette_default_when_no_args() -> None:
    assert select_palette() == DEFAULT_PALETTE


def test_select_palette_explicit_tone_wins_over_hook() -> None:
    assert select_palette(hook="testimonial", tone="urgency") == "urgency"
    assert select_palette(hook="pas", tone="premium") == "premium"


def test_select_palette_hook_heuristic_premium() -> None:
    for hook in ("testimonial", "social-proof", "before-after"):
        assert select_palette(hook=hook) == "premium", (
            f"hook {hook!r} should resolve to premium"
        )


def test_select_palette_hook_heuristic_urgency() -> None:
    for hook in ("pas", "curiosity-gap", "us-vs-them", "comparison"):
        assert select_palette(hook=hook) == "urgency", (
            f"hook {hook!r} should resolve to urgency"
        )


def test_select_palette_unknown_hook_falls_back_to_default() -> None:
    assert select_palette(hook="nonexistent-zzz") == DEFAULT_PALETTE


def test_get_palette_colors_returns_full_role_map() -> None:
    cols = get_palette_colors("premium")
    assert cols["BG_PRIMARY"].startswith("#")
    assert cols["ACCENT"].startswith("#")
    assert len(cols) >= 12


def test_get_palette_colors_unknown_raises() -> None:
    with pytest.raises(KeyError):
        get_palette_colors("nonexistent-palette")


def test_hook_to_palette_table_covers_canonical_router_hooks() -> None:
    """Coverage parity with Phase 9.1 router — every routed hook has a palette."""
    from lib.format_router import HOOK_TO_FORMAT_FAMILY

    routed_hooks = set(HOOK_TO_FORMAT_FAMILY.keys())
    palette_hooks = set(HOOK_TO_PALETTE.keys())
    missing = routed_hooks - palette_hooks
    assert not missing, (
        f"hooks routed but no palette mapping: {sorted(missing)}"
    )
