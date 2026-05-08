"""Phase 9.3: AAA contrast invariants for both palette packs.

WCAG 2.1 AAA threshold = 7.0. Critical pairs:
- TEXT_PRIMARY vs BG_PRIMARY (headline readability)
- CTA_TEXT vs CTA_BG (CTA legibility)
- BADGE_TEXT vs BADGE_BG (badge legibility)

A palette that fails AAA on any of these pairs is unfit for production —
old eyes (55+ audience) will lose information.
"""
from __future__ import annotations

import pytest

from lib.design_color import contrast_ratio
from lib.palette_selector import load_palettes


CRITICAL_PAIRS = [
    ("TEXT_PRIMARY", "BG_PRIMARY"),
    ("CTA_TEXT", "CTA_BG"),
    ("BADGE_TEXT", "BADGE_BG"),
]
AAA = 7.0


@pytest.mark.parametrize("palette_name", ["urgency", "premium"])
@pytest.mark.parametrize("fg_role,bg_role", CRITICAL_PAIRS)
def test_aaa_contrast_on_critical_pairs(
    palette_name: str, fg_role: str, bg_role: str
) -> None:
    palettes = load_palettes()
    pal = palettes[palette_name]
    ratio = contrast_ratio(pal[fg_role], pal[bg_role])
    assert ratio >= AAA, (
        f"{palette_name}: {fg_role}({pal[fg_role]}) vs {bg_role}({pal[bg_role]}) "
        f"contrast={ratio:.2f} < AAA threshold {AAA}"
    )
