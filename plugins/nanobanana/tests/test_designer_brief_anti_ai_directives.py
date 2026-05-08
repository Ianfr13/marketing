"""Phase 9.6-05: scene_description soft-validator + agent §0.9 directive.

Validator scans a scene_description string for the 4 anti-AI-look
directive categories (camera+lens, aperture+ISO, mid-action+imperfection,
negative-aesthetic suffix) and returns a list of warning messages — one
per missing category. Empty list means the scene contains all 4. Soft
gate: warnings only, no exceptions, design pipeline never breaks.

Source: /tmp/designer-research-2026-05-08.md (miraflow.ai +
promptaa.com practitioner anti-AI directives).
"""
from __future__ import annotations

from pathlib import Path


GOOD_SCENE = (
    "Wide environmental shot of a 60-year-old runner mid-action at "
    "sunrise, shot on Sony A7IV with 50mm f/1.4 prime, ISO 400, slight "
    "grain and slight asymmetry in the framing. Subject mid-stride, "
    "environmental imperfection in the background. Avoid: perfect, "
    "flawless, well-lit, generic gradient overlays, rounded UI cards, "
    "motivational poster aesthetic."
)


def _validate(scene: str) -> list[str]:
    from lib.designer_brief import validate_scene_description
    return validate_scene_description(scene)


def test_validator_returns_empty_list_when_all_4_present():
    assert _validate(GOOD_SCENE) == []


def test_validator_flags_missing_camera_lens():
    # Strip camera markers, keep the other 3 categories.
    scene = (
        "A subject mid-action at sunrise, slight asymmetry in framing. "
        "f/1.4, ISO 400, slight grain. Avoid: perfect, flawless, "
        "motivational poster look."
    )
    warnings = _validate(scene)
    assert any("camera" in w.lower() or "lens" in w.lower() for w in warnings)


def test_validator_flags_missing_aperture_iso():
    scene = (
        "Wide shot of runner mid-action at sunrise, shot on Sony A7IV "
        "with 50mm prime, slight asymmetry. Avoid: perfect, flawless, "
        "well-lit."
    )
    warnings = _validate(scene)
    assert any("aperture" in w.lower() or "iso" in w.lower() for w in warnings)


def test_validator_flags_missing_mid_action():
    scene = (
        "Wide shot of runner standing at sunrise, shot on Sony A7IV with "
        "50mm prime f/1.4, ISO 400. Avoid: perfect, flawless, well-lit, "
        "gradient overlay."
    )
    warnings = _validate(scene)
    assert any("mid" in w.lower() or "imperfect" in w.lower()
               or "asymmetr" in w.lower()
               for w in warnings)


def test_validator_flags_missing_negative_aesthetic_avoid_clause():
    scene = (
        "Wide shot of a runner mid-action at sunrise, shot on Sony A7IV "
        "with 50mm prime f/1.4, ISO 400, slight grain, slight asymmetry."
    )
    warnings = _validate(scene)
    assert any("avoid" in w.lower() or "negative" in w.lower()
               for w in warnings)


def test_validator_flags_all_4_when_minimal_scene():
    scene = "A jar of supplements on a table."
    warnings = _validate(scene)
    assert len(warnings) == 4, (
        f"bare hero scene must trigger 4 warnings, got {len(warnings)}: {warnings}"
    )


def test_validator_idempotent():
    a = _validate(GOOD_SCENE)
    b = _validate(GOOD_SCENE)
    assert a == b


def test_design_writer_agent_md_has_section_0_9_anti_ai_directives():
    p = Path(__file__).resolve().parent.parent / "agents" / "design-writer.md"
    assert p.exists()
    txt = p.read_text(encoding="utf-8")
    # Section header marker — flexible to either "§0.9" or "## 0.9" or
    # "0.9 Anti-AI Directives" forms.
    haystack = txt.lower()
    assert "0.9" in haystack and "anti-ai" in haystack, (
        "design-writer.md must declare §0.9 Anti-AI Directives section"
    )
