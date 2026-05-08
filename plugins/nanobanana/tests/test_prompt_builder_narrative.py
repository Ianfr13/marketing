"""Phase 9.6-01: Narrative-paragraph prompt + OVERRIDE-on-bottom + ANTI-PATTERNS.

Source: /tmp/designer-research-2026-05-08.md (Google Developers Blog
canonical narrative-paragraph form, Schmid/Kilpatrick/Fortin) and
practitioner anti-AI directives (miraflow.ai, promptaa.com).

These tests pin the Phase 9.6-01 contract:

1. When ``design_entry.visual_concept.scene_description`` (or
   ``fmt.frontmatter.default_hero``) is non-empty, the rendered prompt opens
   with that scene as a narrative paragraph BEFORE the FORMAT header.

2. The OVERRIDE block (COPY LOCK + DESIGN LOCK + new ANTI-PATTERNS block)
   moves to the BOTTOM of the prompt — inverting the Phase 8.7 RC-3 ordering
   for this phase. Justification: Google docs canonical narrative-first
   prompting; the model anchors to the most-recent OVERRIDE since LLMs
   weight context recency for instruction following.

3. The ANTI-PATTERNS block is mandatory inside OVERRIDE and lists the 6
   anti-AI-look keywords from CONTEXT spec.

4. Phase 8.7/8.8/9.4 invariants preserved: zero raw `{VARIABLE}` tokens,
   color_lock hexes surface, determinism preserved.
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from lib.format_loader import load_format
from lib.prompt_builder import build_prompt


SKILLS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
FORMATS_DIR = SKILLS / "references" / "formats"
FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"


def _load_briefing(name: str) -> dict:
    return json.loads((FIXTURES_DIR / name).read_text(encoding="utf-8"))


def _f121_inputs_with_scene(scene: str | None) -> dict:
    """F121 fixture parametrized by visual_concept.scene_description."""
    design_entry: dict = {
        "id": "DESIGN_001",
        "color_lock": {
            "fundo": "#1E3A8A",
            "texto_principal": "#FFFFFF",
            "cta_bg": "#F59E0B",
            "cta_text": "#FFFFFF",
        },
        "typography": {"headline_font": "Inter Bold", "body_font": "Inter Regular"},
    }
    if scene is not None:
        design_entry["visual_concept"] = {"scene_description": scene}
    return dict(
        criativo={"id": "F121-creatina-001", "aspect_ratio": "4:5"},
        copy_entry={
            "id": "COPY_001",
            "text_lock": {
                "headline": "CREATINA PREMIUM PELA METADE DO PREÇO",
                "cta_button": "Quero a minha",
            },
            "placement": "ig_feed",
            "tone": "energetic",
        },
        design_entry=design_entry,
        briefing=_load_briefing("briefing_creatina.json"),
    )


# ---------------------------------------------------------------------------
# Narrative paragraph presence/absence
# ---------------------------------------------------------------------------
def test_narrative_paragraph_present_when_hero_scene_set():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    scene = (
        "A close-up commercial product shot of a matte-black creatine jar "
        "with gold foil label, set on weathered concrete with morning light"
    )
    inputs = _f121_inputs_with_scene(scene)
    out = build_prompt(fmt=fmt, **inputs)

    # The scene description text appears BEFORE the FORMAT header.
    scene_idx = out.find(scene[:60])
    fmt_idx = out.find("FORMAT:")
    assert scene_idx != -1, "scene description must appear in narrative form"
    assert scene_idx < fmt_idx, (
        "narrative paragraph must precede the FORMAT header — Phase 9.6 "
        "Google-canonical ordering violated"
    )


def test_narrative_paragraph_includes_hero_scene_text():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    scene = (
        "Wide environmental shot of a runner mid-stride at sunrise, shot on "
        "Sony A7IV with 50mm f/1.4, slight grain, slight asymmetry"
    )
    inputs = _f121_inputs_with_scene(scene)
    out = build_prompt(fmt=fmt, **inputs)

    pre_format = out.split("FORMAT:", 1)[0]
    # Distinctive phrase must show up inside the narrative head, not only
    # inside the format-rendered template body.
    assert "Sony A7IV" in pre_format, (
        "narrative paragraph must include the scene_description verbatim"
    )


def test_narrative_paragraph_absent_when_no_hero():
    """When no scene_description AND format has no default_hero AND template
    does not require {HERO_SCENE}, no narrative paragraph emitted — output
    starts with FORMAT header."""
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    if "{HERO_SCENE}" in fmt.template or (fmt.frontmatter or {}).get("default_hero"):
        pytest.skip(
            "F121 template/format declares HERO_SCENE — narrative cannot be absent"
        )
    inputs = _f121_inputs_with_scene(None)
    out = build_prompt(fmt=fmt, **inputs)
    # The first non-empty line is the FORMAT header.
    first_line = next(line for line in out.splitlines() if line.strip())
    assert first_line.startswith("FORMAT:"), (
        f"expected FORMAT header as first non-empty line, got {first_line!r}"
    )


# ---------------------------------------------------------------------------
# OVERRIDE block position — inverted to bottom
# ---------------------------------------------------------------------------
def test_override_block_at_bottom_after_format_section():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    out = build_prompt(fmt=fmt, **_f121_inputs_with_scene("Studio shot of jar"))
    override_idx = out.index("OVERRIDE")
    fmt_idx = out.index("FORMAT:")
    assert override_idx > fmt_idx, (
        "Phase 9.6: OVERRIDE block must follow the FORMAT/template section "
        "(narrative-first, OVERRIDE-on-bottom). Inverts Phase 8.7 RC-3."
    )


# ---------------------------------------------------------------------------
# ANTI-PATTERNS block — mandatory inside OVERRIDE
# ---------------------------------------------------------------------------
_ANTI_PATTERN_KEYWORDS = (
    "rounded corners",
    "Figma mockup",
    "pastel",
    "motivational",  # "motivational-poster" or "motivational poster"
    "symmetry",      # "perfect symmetry"
    "watermark",
    "footer bar",
)


def test_anti_patterns_block_present_in_override():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    out = build_prompt(fmt=fmt, **_f121_inputs_with_scene("Studio shot of jar"))
    assert "ANTI-PATTERNS" in out, "OVERRIDE must declare an ANTI-PATTERNS block"
    for kw in _ANTI_PATTERN_KEYWORDS:
        assert kw.lower() in out.lower(), (
            f"ANTI-PATTERNS block missing keyword {kw!r}"
        )


def test_anti_patterns_block_only_in_override_section():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    out = build_prompt(fmt=fmt, **_f121_inputs_with_scene("Studio shot of jar"))
    # Exactly one occurrence — proves ANTI-PATTERNS lives inside OVERRIDE
    # and isn't accidentally duplicated into narrative or template.
    assert out.count("ANTI-PATTERNS") == 1, (
        f"ANTI-PATTERNS must appear exactly once, got {out.count('ANTI-PATTERNS')}"
    )
    # And it appears AFTER the FORMAT header (i.e. inside the OVERRIDE region
    # at the bottom, not inside narrative).
    assert out.index("ANTI-PATTERNS") > out.index("FORMAT:")


# ---------------------------------------------------------------------------
# Phase 8.7 invariant — zero raw {VAR} tokens, full var substitution
# ---------------------------------------------------------------------------
def test_format_map_invariant_preserved():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    out = build_prompt(fmt=fmt, **_f121_inputs_with_scene("Studio shot of jar"))
    import re as _re
    leftover = _re.findall(r"\{[A-Z_][A-Z0-9_]*\}", out)
    assert leftover == [], f"raw {{VARIABLE}} tokens leaked: {leftover}"


# ---------------------------------------------------------------------------
# color_lock hexes still surface in OVERRIDE (now at bottom)
# ---------------------------------------------------------------------------
def test_color_lock_hexes_still_appear():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    out = build_prompt(fmt=fmt, **_f121_inputs_with_scene("Studio shot of jar"))
    # Hexes appear, AND specifically appear in the bottom OVERRIDE region
    # (after FORMAT:) — not relying on header copy.
    tail = out.split("FORMAT:", 1)[1]
    assert "#1E3A8A" in tail
    assert "#F59E0B" in tail


# ---------------------------------------------------------------------------
# Determinism — same input, byte-identical output
# ---------------------------------------------------------------------------
def test_determinism_preserved():
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    inputs = _f121_inputs_with_scene("Studio shot of jar")
    a = build_prompt(fmt=fmt, **inputs)
    b = build_prompt(fmt=fmt, **inputs)
    assert a == b


# ---------------------------------------------------------------------------
# Back-compat: legacy color_lock list shape still renders without crash
# ---------------------------------------------------------------------------
def test_legacy_color_lock_list_back_compat():
    """Legacy color_lock list shape (Phase 6) still renders without crash.

    visual_concept stays attached so the narrative paragraph still renders;
    only the color_lock shape changes to the legacy list form. We assert the
    Phase 9.6 invariants survive the back-compat path: narrative present,
    OVERRIDE block present (now at bottom), ANTI-PATTERNS injected, legacy
    palette still surfaces.
    """
    fmt = load_format("F121", formats_dir=FORMATS_DIR)
    inputs = _f121_inputs_with_scene("Studio shot of jar")
    # Mutate only color_lock shape — keep visual_concept so we can assert the
    # narrative still renders under the back-compat path.
    inputs["design_entry"] = {
        "id": "DESIGN_LEGACY",
        "color_lock": ["#1A1A2E", "#E94560"],
        "typography": {"headline_font": "Inter Bold", "body_font": "Inter Regular"},
        "visual_concept": {"scene_description": "Studio shot of jar"},
    }
    out = build_prompt(fmt=fmt, **inputs)
    assert "OVERRIDE" in out
    assert "ANTI-PATTERNS" in out
    assert "Studio shot" in out
    # Legacy palette joined comma-separated still appears in OVERRIDE region.
    assert "#1A1A2E" in out
