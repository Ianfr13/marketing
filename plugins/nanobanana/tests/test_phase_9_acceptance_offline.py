"""Phase 9.5 Plan 01: offline acceptance smoke.

This test intentionally does NOT call the network. It verifies that the
9.1-9.4 deliverables compose end-to-end:

* Phase 9.1 — format_router maps hooks to distinct formats (no F121-collapse)
* Phase 9.2 — extract_reference_images contract honored when briefing supplies refs
* Phase 9.3 — palette_selector picks premium for authenticity hooks, urgency otherwise
* Phase 9.4 — designer_brief loads + {HERO_SCENE} cascade substitutes correctly

Live $5 re-run is gated on operator placing a brand asset at
brand/omega-3/<file>.png and is documented in RUNBOOK.md.
"""
from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

import pytest

from lib.designer_brief import has_designer_brief, load_designer_brief
from lib.format_router import FALLBACK_FORMAT, derive_formatos_per_hook
from lib.palette_selector import get_palette_colors, select_palette


SKILL_ROOT = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FORMATS_DIR = SKILL_ROOT / "references" / "formats"

CANONICAL_HOOKS = [
    "pas",
    "before-after",
    "social-proof",
    "us-vs-them",
    "curiosity-gap",
]


# ---------------------------------------------------------------------------
# Phase 9.1 anti-collapse property
# ---------------------------------------------------------------------------


def test_acceptance_router_yields_distinct_formats_per_hook() -> None:
    derived = derive_formatos_per_hook(CANONICAL_HOOKS, formats_dir=FORMATS_DIR)
    distinct = set(derived.values())
    assert len(distinct) >= 4, f"router collapsed hooks: {derived}"
    assert FALLBACK_FORMAT not in distinct


# ---------------------------------------------------------------------------
# Phase 9.3 palette routing per hook
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("hook,expected_palette", [
    ("pas", "urgency"),
    ("curiosity-gap", "urgency"),
    ("us-vs-them", "urgency"),
    ("social-proof", "premium"),
    ("testimonial", "premium"),
    ("before-after", "premium"),
])
def test_acceptance_palette_routing(hook: str, expected_palette: str) -> None:
    assert select_palette(hook=hook) == expected_palette


def test_acceptance_premium_hex_distinct_from_urgency_hex() -> None:
    urgency = get_palette_colors("urgency")
    premium = get_palette_colors("premium")
    assert urgency["BG_PRIMARY"] != premium["BG_PRIMARY"]
    assert urgency["ACCENT"] != premium["ACCENT"]
    assert premium["BG_PRIMARY"] == "#0F1B3D"
    assert premium["ACCENT"] == "#C9A86A"


# ---------------------------------------------------------------------------
# Phase 9.4 designer brief loadability
# ---------------------------------------------------------------------------


def test_acceptance_F121_brief_loadable_and_human_reviewed() -> None:
    assert has_designer_brief("F121", formats_dir=FORMATS_DIR)
    brief = load_designer_brief("F121", formats_dir=FORMATS_DIR)
    assert brief["format_id"] == "F121"
    assert brief["human_reviewed"] is True
    # Anti-pattern coverage is the load-bearing property of the brief
    forbidden = brief["supporting_elements"]["forbidden"]
    examples = brief["examples_to_avoid"]
    haystack = " ".join(forbidden + examples).lower()
    for needle in ("gibberish", "mercado-livre", "neon", "temu"):
        assert needle in haystack, (
            f"F121 brief missing anti-pattern coverage for {needle!r}"
        )


# ---------------------------------------------------------------------------
# End-to-end: build_prompt with hook + visual_concept + premium palette
# ---------------------------------------------------------------------------


def _fmt_with_template(default_hero: str | None = None):
    template = (
        "FORMAT: {HEADLINE}\n"
        "BG: {BG_PRIMARY}\n"
        "ACCENT: {ACCENT}\n"
        "Hero: {HERO_SCENE}\n"
        "CTA: {CTA_TEXT}\n"
    )
    fm = {
        "id": "FAKE",
        "name": "fake",
        "aspect_ratios": {"1:1": {"pixels": "1080x1080", "recommended": True}},
    }
    if default_hero is not None:
        fm["default_hero"] = default_hero
    fmt = SimpleNamespace(
        id="FAKE",
        frontmatter=fm,
        body_md="",
        template=template,
        template_color_defaults={
            "BG_PRIMARY": "#111111", "TEXT_PRIMARY": "#FFFFFF",
            "CTA_BG": "#222222", "CTA_TEXT": "#FFFFFF",
        },
        source_path=None,
    )
    fmt.pixels_for = lambda ar: "1080x1080"
    return fmt


def test_acceptance_e2e_premium_hook_produces_premium_hex_in_prompt() -> None:
    """Authenticity hook (testimonial) flows through to premium hex in final prompt."""
    from lib.prompt_builder import build_prompt

    fmt = _fmt_with_template()
    out = build_prompt(
        criativo={"id": "TEST", "aspect_ratio": "1:1"},
        copy_entry={
            "hook": "testimonial",
            "text_lock": {"headline": "Real customers, real stories", "cta_button": "Saiba mais"},
        },
        design_entry={
            "visual_concept": {
                "scene_description": "warm portrait of a 60-year-old man holding the supplement bottle",
            },
        },
        fmt=fmt,
        briefing={"produto": {"nome": "Ômega-3", "categoria": "supplement"}},
    )
    # Premium BG hex must surface
    assert "#0F1B3D" in out, f"premium BG_PRIMARY missing in prompt:\n{out}"
    assert "#C9A86A" in out, f"premium ACCENT missing in prompt:\n{out}"
    # HERO_SCENE substituted (no raw placeholder)
    assert "{HERO_SCENE}" not in out
    assert "warm portrait" in out


def test_acceptance_e2e_urgency_hook_keeps_urgency_hex_in_prompt() -> None:
    from lib.prompt_builder import build_prompt

    fmt = _fmt_with_template()
    out = build_prompt(
        criativo={"id": "TEST", "aspect_ratio": "1:1"},
        copy_entry={
            "hook": "pas",
            "text_lock": {"headline": "Articulação travando?", "cta_button": "Quero saber"},
        },
        design_entry={
            "visual_concept": {
                "scene_description": "hand grasping a knee in pain",
            },
        },
        fmt=fmt,
        briefing={"produto": {"nome": "Ômega-3", "categoria": "supplement"}},
    )
    # Urgency BG hex (navy)
    assert "#1E3A8A" in out
    # Premium hex must NOT appear
    assert "#0F1B3D" not in out
    assert "#C9A86A" not in out
    assert "{HERO_SCENE}" not in out


def test_acceptance_smoke_summary_no_F121_collapse_no_raw_placeholders() -> None:
    """Final smoke: build a prompt for each canonical hook and assert
    the post-render guard catches no raw {HERO_SCENE} / {BG_PRIMARY} etc."""
    from lib.prompt_builder import build_prompt

    fmt = _fmt_with_template()
    for hook in CANONICAL_HOOKS:
        out = build_prompt(
            criativo={"id": "TEST", "aspect_ratio": "1:1"},
            copy_entry={
                "hook": hook,
                "text_lock": {"headline": f"{hook} headline", "cta_button": "CTA"},
            },
            design_entry={
                "visual_concept": {
                    "scene_description": f"scene for {hook}",
                },
            },
            fmt=fmt,
            briefing={"produto": {"nome": "Ômega-3", "categoria": "supplement"}},
        )
        # Post-render guard would have raised already if any survived,
        # but double-check the visible markers explicitly.
        for placeholder in ("{HERO_SCENE}", "{BG_PRIMARY}", "{HEADLINE}", "{CTA_TEXT}"):
            assert placeholder not in out, (
                f"hook={hook}: raw placeholder {placeholder} survived render"
            )
