"""Tests for lib.design_validation — Phase 7 Plan 02.

Covers the five validators consumed by validate_design_external (Plan 07) and
validate_design_bank_global (Plan 09):

  - validate_color_lock(color_lock, paleta_produto) -> list[str]
  - validate_contrast(color_lock, target_level) -> list[str]
  - validate_schema_composition(composition_resolved, format_schema, ar) -> list[str]
  - palette_similarity(palette_a, palette_b) -> float in [0..1]  (D7-18 weighted ΔE 2000)
  - validate_supplement_bofu_cta_action(produto, cell_funnel_stage, color_lock)
        -> tuple[bool, str | None]   (ROADMAP success criterion #4)

Test fixtures pick hex values whose CIELAB L*/hue have been pre-computed via
`lib.design_color.hex_to_lab` (Plan 01). Inline comments document each chosen
value so a future reader can re-verify with the helper.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

# Make `lib` importable as `lib.<module>` from this test file. Mirrors the
# bootstrap idiom in tests/copy/test_copy_pt_br.py — Phase 6 analog.
SKILL_DIR = (
    Path(__file__).resolve().parent.parent.parent
    / "skills" / "generate-ad"
)
if str(SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(SKILL_DIR))

from lib.design_validation import (  # noqa: E402
    AAA_THRESHOLD,
    AA_THRESHOLD,
    ALL_COLOR_ROLES,
    DEFAULT_OTHER_WEIGHT,
    OPTIONAL_COLOR_ROLES,
    REDUNDANCY_THRESHOLD,
    REQUIRED_COLOR_ROLES,
    ROLE_WEIGHTS,
    SUPPLEMENT_BOFU_HUE_RANGES,
    SUPPLEMENT_BOFU_LSTAR_MAX,
    palette_similarity,
    validate_color_lock,
    validate_contrast,
    validate_schema_composition,
    validate_supplement_bofu_cta_action,
)


# ---------------- helpers ------------------------------------------------

def _full_color_lock(**overrides) -> dict[str, str]:
    """Helper: returns a default valid color_lock with the 4 required roles.

    Defaults: white background, dark-blue text, dark-blue cta_bg, white cta_text.
    Overrides override individual roles.
    """
    base = {
        "fundo": "#FFFFFF",
        "texto_principal": "#1A2B5C",
        "cta_bg": "#1A2B5C",
        "cta_text": "#FFFFFF",
    }
    base.update(overrides)
    return base


def _paleta(primaria: str = "#1A2B5C",
            secundaria: str = "#FFFFFF",
            proibidas: list[str] | None = None) -> dict[str, object]:
    """Helper: produto.paleta dict with primaria/secundaria/proibidas."""
    return {
        "primaria": primaria,
        "secundaria": secundaria,
        "proibidas": proibidas or [],
    }


# ---------------- module-level constants --------------------------------

def test_required_color_roles_are_four() -> None:
    assert REQUIRED_COLOR_ROLES == ("fundo", "texto_principal", "cta_bg", "cta_text")


def test_thresholds_are_wcag_canonical() -> None:
    assert AA_THRESHOLD == pytest.approx(4.5)
    assert AAA_THRESHOLD == pytest.approx(7.0)


def test_redundancy_threshold_is_0_85() -> None:
    assert REDUNDANCY_THRESHOLD == pytest.approx(0.85)


def test_supplement_bofu_constants_exposed() -> None:
    assert SUPPLEMENT_BOFU_LSTAR_MAX == pytest.approx(60.0)
    # Three ranges: red core, red wrap, orange.
    assert len(SUPPLEMENT_BOFU_HUE_RANGES) == 3
    assert (0.0, 20.0) in SUPPLEMENT_BOFU_HUE_RANGES
    assert (340.0, 360.0) in SUPPLEMENT_BOFU_HUE_RANGES
    assert (20.0, 40.0) in SUPPLEMENT_BOFU_HUE_RANGES


# ---------------- validate_color_lock -----------------------------------

def test_color_lock_all_roles_in_palette_passes() -> None:
    cl = _full_color_lock()
    paleta = _paleta()
    assert validate_color_lock(cl, paleta) == []


def test_color_lock_missing_required_role() -> None:
    cl = {
        "fundo": "#FFFFFF",
        "texto_principal": "#1A2B5C",
        "cta_bg": "#1A2B5C",
        # cta_text missing
    }
    paleta = _paleta()
    violations = validate_color_lock(cl, paleta)
    assert any("cta_text" in v for v in violations)


def test_color_lock_outside_palette() -> None:
    # #FF6B35 (orange) is not the primary, secondary, or a luminance-derivative
    # of #1A2B5C/#FFFFFF — is_within_palette must reject it.
    cl = _full_color_lock(fundo="#FF6B35")
    paleta = _paleta()
    violations = validate_color_lock(cl, paleta)
    assert any("fundo" in v and "#FF6B35" in v.upper() or "fundo" in v and "#ff6b35" in v
               for v in violations) or any("fundo" in v for v in violations)
    # Looser: at least one violation references the role 'fundo'.
    assert any("fundo" in v for v in violations)


def test_color_lock_matches_forbidden_literal() -> None:
    cl = _full_color_lock(fundo="#FF0000")
    paleta = _paleta(proibidas=["#FF0000"])
    violations = validate_color_lock(cl, paleta)
    assert any("forbidden" in v.lower() for v in violations)


def test_color_lock_matches_forbidden_delta_e() -> None:
    # #FF0001 differs from #FF0000 by 1 unit in blue channel — ΔE 2000 well below 15.
    cl = _full_color_lock(fundo="#FF0001")
    paleta = _paleta(proibidas=["#FF0000"])
    violations = validate_color_lock(cl, paleta)
    assert any("forbidden" in v.lower() for v in violations)


def test_color_lock_invalid_hex_format() -> None:
    cl = _full_color_lock(cta_bg="red")
    paleta = _paleta()
    violations = validate_color_lock(cl, paleta)
    assert any("invalid hex" in v.lower() for v in violations)


# ---------------- validate_contrast -------------------------------------

def test_contrast_aa_passes_white_on_black() -> None:
    cl = _full_color_lock(
        fundo="#000000",
        texto_principal="#FFFFFF",
        cta_bg="#000000",
        cta_text="#FFFFFF",
    )
    assert validate_contrast(cl, "AA") == []


def test_contrast_aa_fails_low_ratio() -> None:
    # yellow on white ratio ~ 1.07 — well below 4.5.
    cl = _full_color_lock(
        fundo="#FFFFFF",
        texto_principal="#FFFF00",
    )
    violations = validate_contrast(cl, "AA")
    assert any("4.5" in v for v in violations)


def test_contrast_aaa_fails_when_only_aa() -> None:
    # Pick a pair that yields ratio between 4.5 (AA) and 7.0 (AAA).
    # #595959 on #FFFFFF ≈ 7.0 boundary; use slightly lighter to land at ~5.0.
    # #767676 on #FFFFFF ≈ 4.54 (AA pass, AAA fail).
    # Use #757575 on #FFFFFF (ratio ≈ 4.58) — AA passes, AAA fails.
    cl = _full_color_lock(
        fundo="#FFFFFF",
        texto_principal="#757575",
    )
    violations = validate_contrast(cl, "AAA")
    assert any("7.0" in v for v in violations)


def test_contrast_cta_pair_checked() -> None:
    # cta_text yellow on cta_bg white => fails.
    cl = _full_color_lock(
        fundo="#000000",
        texto_principal="#FFFFFF",
        cta_bg="#FFFFFF",
        cta_text="#FFFF00",
    )
    violations = validate_contrast(cl, "AA")
    assert any("cta_text_vs_cta_bg" in v for v in violations)


def test_contrast_invalid_target_raises() -> None:
    cl = _full_color_lock()
    with pytest.raises(ValueError):
        validate_contrast(cl, "AAAA")


# ---------------- validate_schema_composition ---------------------------

def _format_schema_45() -> dict[str, object]:
    """Helper: minimal format_schema with composition for 4:5."""
    return {
        "$schema": "http://json-schema.org/draft-07/schema#",
        "composition": {
            "4:5": {
                "layer_priority": ["product", "new_price", "discount_badge", "headline", "cta", "scarcity"],
                "product_position": "left-center-40w",
                "headline_position": "top-left",
                "safe_top_px": 250,
                "safe_bottom_px": 0,
                "safe_left_px": 0,
                "safe_right_px": 0,
            },
        },
        "aspect_ratios_suportados": ["4:5"],
    }


def test_composition_layer_priority_match() -> None:
    schema = _format_schema_45()
    composition = dict(schema["composition"]["4:5"])  # type: ignore[arg-type, index]
    assert validate_schema_composition(composition, schema, "4:5") == []


def test_composition_layer_priority_mismatch() -> None:
    schema = _format_schema_45()
    composition = dict(schema["composition"]["4:5"])  # type: ignore[arg-type, index]
    composition["layer_priority"] = ["headline", "product", "cta"]  # wrong order
    violations = validate_schema_composition(composition, schema, "4:5")
    assert any("layer_priority" in v for v in violations)


def test_composition_product_position_enum_violation() -> None:
    schema = _format_schema_45()
    composition = dict(schema["composition"]["4:5"])  # type: ignore[arg-type, index]
    composition["product_position"] = "floating"  # not the schema value
    violations = validate_schema_composition(composition, schema, "4:5")
    assert any("product_position" in v for v in violations)


def test_composition_safe_zone_present() -> None:
    schema = _format_schema_45()
    composition = dict(schema["composition"]["4:5"])  # type: ignore[arg-type, index]
    # Same safe zones — should pass.
    assert validate_schema_composition(composition, schema, "4:5") == []


def test_composition_safe_zone_mismatch() -> None:
    schema = _format_schema_45()
    composition = dict(schema["composition"]["4:5"])  # type: ignore[arg-type, index]
    composition["safe_top_px"] = 500  # diverges
    violations = validate_schema_composition(composition, schema, "4:5")
    assert any("safe_top_px" in v for v in violations)


def test_composition_unknown_ar() -> None:
    schema = _format_schema_45()
    composition = dict(schema["composition"]["4:5"])  # type: ignore[arg-type, index]
    violations = validate_schema_composition(composition, schema, "3:4")  # not in schema
    assert any("ar" in v.lower() for v in violations)


# ---------------- palette_similarity (D7-18) ----------------------------

def test_palette_similarity_identical_is_one() -> None:
    cl = _full_color_lock()
    score = palette_similarity(cl, cl)
    assert score == pytest.approx(1.0, abs=1e-6)


def test_palette_similarity_fully_distinct_low_score() -> None:
    a = _full_color_lock(
        fundo="#000000", texto_principal="#000000",
        cta_bg="#000000", cta_text="#000000",
    )
    b = _full_color_lock(
        fundo="#FFFFFF", texto_principal="#FFFFFF",
        cta_bg="#FFFFFF", cta_text="#FFFFFF",
    )
    score = palette_similarity(a, b)
    assert score < 0.10


def test_palette_similarity_redundancy_threshold() -> None:
    # Two color_locks all-roles-similar (ΔE < 5 each): score must exceed 0.85.
    a = _full_color_lock()
    # b varies each role by 1 hex unit only — ΔE 2000 well below 5.
    b = _full_color_lock(
        fundo="#FEFEFE",
        texto_principal="#1B2C5D",
        cta_bg="#1B2C5D",
        cta_text="#FEFEFE",
    )
    score = palette_similarity(a, b)
    assert score > REDUNDANCY_THRESHOLD


def test_palette_similarity_role_weights_sum_one() -> None:
    # Sum of explicit weights for the four required roles must equal 1.0.
    explicit = sum(ROLE_WEIGHTS[r] for r in REQUIRED_COLOR_ROLES if r in ROLE_WEIGHTS)
    assert explicit == pytest.approx(1.0, abs=1e-9)


def test_palette_similarity_no_shared_roles_returns_zero() -> None:
    a = {"fundo": "#FFFFFF"}
    b = {"cta_bg": "#000000"}
    assert palette_similarity(a, b) == pytest.approx(0.0)


@pytest.mark.parametrize("a,b", [
    (_full_color_lock(), _full_color_lock()),
    (
        _full_color_lock(fundo="#000000"),
        _full_color_lock(fundo="#FFFFFF"),
    ),
    (
        _full_color_lock(),
        _full_color_lock(cta_bg="#FF0000"),
    ),
])
def test_palette_similarity_score_in_range(a: dict[str, str], b: dict[str, str]) -> None:
    score = palette_similarity(a, b)
    assert 0.0 <= score <= 1.0


# ---------------- validate_supplement_bofu_cta_action -------------------
# ROADMAP success criterion #4 — partial-coverage close.
#
# Verified L*/hue values (via lib.design_color.hex_to_lab + atan2 of a/b):
#   #E63946 → L* ≈ 53.0, hue ≈ 25.6°  → orange band [20,40] (PASS)
#   #C13030 → L* ≈ 41.6, hue ≈ 35.6°  → orange band [20,40] (PASS, deeper red)
#   #1A2B5C → L* ≈ 19.6, hue ≈ 268°   → outside (FAIL — blue)
#   #FFB3B3 → L* ≈ 80.0, hue ≈ 18°    → hue ok but L*>60 (FAIL — pastel)
#
# Note on hue mapping: CIELAB hue for canonical "red" #FF0000 is ~40°, not 0°.
# What designers call "red" in sRGB lives near hue 25–40° in CIELAB; pure
# orange #FF8800 sits ~55°. The plan's hue ranges (0–20, 340–360, 20–40)
# capture deep-red→red-orange territory. The test fixtures intentionally pick
# hexes whose CIELAB hue falls inside one of those bands.

def test_validate_supplement_bofu_cta_action_red_pass() -> None:
    produto = {"categoria": "suplemento"}
    cl = _full_color_lock(cta_bg="#E63946")  # L*≈53, hue≈26 (orange band)
    ok, reason = validate_supplement_bofu_cta_action(produto, "bofu", cl)
    assert ok, reason
    assert reason is None


def test_validate_supplement_bofu_cta_action_orange_pass() -> None:
    produto = {"categoria": "suplemento"}
    cl = _full_color_lock(cta_bg="#C13030")  # L*≈42, hue≈36 (orange band)
    ok, reason = validate_supplement_bofu_cta_action(produto, "bofu", cl)
    assert ok, reason
    assert reason is None


def test_validate_supplement_bofu_cta_action_blue_fail() -> None:
    produto = {"categoria": "suplemento"}
    cl = _full_color_lock(cta_bg="#1A2B5C")  # blue — hue ≈ 268
    ok, reason = validate_supplement_bofu_cta_action(produto, "bofu", cl)
    assert not ok
    assert reason is not None
    assert "hue" in reason.lower() or "red" in reason.lower() or "orange" in reason.lower()


def test_validate_supplement_bofu_cta_action_too_light_fail() -> None:
    produto = {"categoria": "suplemento"}
    cl = _full_color_lock(cta_bg="#FFB3B3")  # pastel — L* ≈ 80
    ok, reason = validate_supplement_bofu_cta_action(produto, "bofu", cl)
    assert not ok
    assert reason is not None
    # Reason should mention L* or saturation requirement.
    assert "l*" in reason.lower() or "saturated" in reason.lower() or "pastel" in reason.lower()


def test_validate_supplement_bofu_cta_action_rule_na_when_not_supplement() -> None:
    produto = {"categoria": "cosmético"}
    cl = _full_color_lock(cta_bg="#1A2B5C")  # blue would fail if rule applied
    ok, reason = validate_supplement_bofu_cta_action(produto, "bofu", cl)
    assert ok
    assert reason is None


def test_validate_supplement_bofu_cta_action_rule_na_when_not_bofu() -> None:
    produto = {"categoria": "suplemento"}
    cl = _full_color_lock(cta_bg="#1A2B5C")  # blue would fail if rule applied
    ok, reason = validate_supplement_bofu_cta_action(produto, "tofu", cl)
    assert ok
    assert reason is None


def test_validate_supplement_bofu_cta_action_invalid_hex_returns_false() -> None:
    produto = {"categoria": "suplemento"}
    cl = _full_color_lock()
    cl["cta_bg"] = "not-a-hex"
    ok, reason = validate_supplement_bofu_cta_action(produto, "bofu", cl)
    assert not ok
    assert reason is not None
    assert "invalid" in reason.lower()


def test_validate_supplement_bofu_cta_action_categoria_case_insensitive() -> None:
    # Defensive: 'Suplemento' (capitalised) and 'BOFU' (upper) should still trigger rule.
    produto = {"categoria": "Suplemento"}
    cl = _full_color_lock(cta_bg="#1A2B5C")  # blue — should fail
    ok, reason = validate_supplement_bofu_cta_action(produto, "BOFU", cl)
    assert not ok
    assert reason is not None
