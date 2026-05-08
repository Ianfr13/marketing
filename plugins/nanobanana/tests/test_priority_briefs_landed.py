"""Phase 9.4 Plan 02 — audit: priority designer-briefs are landed.

Per `DESIGNER-ARCHITECTURE.md` §3 + `deferred-items.md`, the 10 priority
formats (F121 + 9 others) get hand-curated briefs that ground the cascade
landed in Plan 09.4-01 with real, format-specific data BEFORE Phase 9.5's
smoke run. This audit fails until each priority brief lands and validates.
"""
from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from lib.designer_brief import load_designer_brief

SKILL_ROOT = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FORMATS_DIR = SKILL_ROOT / "references" / "formats"

#: Priority formats — Rule 4 deviation from DESIGNER-ARCHITECTURE.md §3.
#: The architecture spec listed F142/F147/F148 but those format files do not
#: exist in references/formats/ (F140 → jumps to F151). Substituted with
#: F127 (compare-at-price-msrp-anchor — price family),
#: F131 (best-seller-social-proof-rank — social-proof family),
#: F135 (competitor-comparison-card — us-vs-them family).
#: Documented in 09.4-02-PLAN.md deviations log + SUMMARY.
PRIORITY_FORMATS: tuple[str, ...] = (
    "F121",  # price-drop-flash-card (already in 9.4-01)
    "F122",  # review-first-product-card
    "F124",  # bundle-kits-value-stack
    "F125",  # ugc-screenshot-collage
    "F127",  # compare-at-price-msrp-anchor (substitute for spec's F142)
    "F128",  # inventory-scarcity-alert
    "F131",  # best-seller-social-proof-rank (substitute for spec's F147)
    "F132",  # gift-ready-occasion-card
    "F135",  # competitor-comparison-card (substitute for spec's F148)
    "F151",  # problem-agitation-solution-card
)


# Phase 9 anti-patterns the brief must reference (in forbidden OR examples_to_avoid).
PHASE_9_ANTIPATTERNS = (
    "gibberish",
    "mercado-livre",
    "neon",
    "temu",
    "cartoon",
    "hallucinated",
    "stock-photo",
    "clipart",
    "saturated red and yellow",
)


def _has_antipattern(brief: dict) -> bool:
    haystack = " ".join(brief["supporting_elements"]["forbidden"]) + " "
    haystack += " ".join(brief["examples_to_avoid"])
    haystack = haystack.lower()
    return any(ap in haystack for ap in PHASE_9_ANTIPATTERNS)


@pytest.mark.parametrize("format_id", PRIORITY_FORMATS)
def test_priority_brief_exists_and_validates(format_id: str) -> None:
    """Each priority format must have a YAML that round-trips through the loader."""
    brief = load_designer_brief(format_id, formats_dir=FORMATS_DIR)
    assert brief["format_id"] == format_id


@pytest.mark.parametrize("format_id", PRIORITY_FORMATS)
def test_priority_brief_human_reviewed(format_id: str) -> None:
    """Priority briefs are operator-curated (or executor-as-LLM curated under
    architecture spec) — they MUST carry human_reviewed=true."""
    brief = load_designer_brief(format_id, formats_dir=FORMATS_DIR)
    assert brief["human_reviewed"] is True, (
        f"{format_id}: priority brief must be human_reviewed=true"
    )


@pytest.mark.parametrize("format_id", PRIORITY_FORMATS)
def test_priority_brief_cites_phase_9_antipattern(format_id: str) -> None:
    """The whole point of the brief is to break the cookie-cutter pattern.
    Each priority brief must explicitly call out at least one Phase 9 anti-pattern."""
    brief = load_designer_brief(format_id, formats_dir=FORMATS_DIR)
    assert _has_antipattern(brief), (
        f"{format_id} brief lacks any Phase 9 anti-pattern reference. "
        f"forbidden={brief['supporting_elements']['forbidden']}, "
        f"examples_to_avoid={brief['examples_to_avoid']}"
    )


@pytest.mark.parametrize("format_id", PRIORITY_FORMATS)
def test_priority_brief_has_at_least_3_hero_options(format_id: str) -> None:
    """Phase 9 root cause was every cell collapsing to one hero. ≥3 distinct
    hero_options is the minimum to deliver visual diversity."""
    brief = load_designer_brief(format_id, formats_dir=FORMATS_DIR)
    assert len(brief["hero_options"]) >= 3, (
        f"{format_id}: priority brief must have >=3 hero_options "
        f"(got {len(brief['hero_options'])})"
    )
    # Hero IDs must be distinct.
    ids = [h["id"] for h in brief["hero_options"]]
    assert len(set(ids)) == len(ids), f"{format_id}: duplicate hero option ids"


@pytest.mark.parametrize("format_id", PRIORITY_FORMATS)
def test_priority_brief_format_md_exists(format_id: str) -> None:
    """Sanity: each priority format actually has a .md companion under formats/."""
    matches = list(FORMATS_DIR.glob(f"{format_id}-*.md"))
    assert matches, f"{format_id}: no source .md format file in {FORMATS_DIR}"
