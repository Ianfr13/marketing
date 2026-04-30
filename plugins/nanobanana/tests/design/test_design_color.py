"""Tests for lib.design_color — color science primitives (Phase 7 / D7-13/14/17/22).

D7-13: WCAG 2.1 contrast ratio computed via manual sRGB→linear→relative-luminance
       (manual impl is the source-of-truth; `wcag-contrast-ratio` lib is optional
       convenience and is discarded if it diverges).
D7-14: CIELAB ΔE 2000 via colormath==3.0.0.
D7-17: dupla-defesa for forbidden palettes — literal hex match OR ΔE 2000 < 15.
D7-22: colormath==3.0.0 dep.

Canonical pairs:
  - contrast_ratio('#FFFFFF', '#000000') == 21.0    (max contrast)
  - contrast_ratio('#777777', '#777777') == 1.0     (zero contrast / identity)
  - delta_e_cie2000(same, same) == 0.0
  - delta_e_cie2000('#FFFFFF', '#000000') > 90      (CIELAB max ≈ 100)
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

SKILL_DIR = (
    Path(__file__).resolve().parent.parent.parent / "skills" / "generate-ad"
)
sys.path.insert(0, str(SKILL_DIR))

from lib.design_color import (  # noqa: E402
    DERIVATIVE_LUMINANCE_DELTA_MAX,
    FORBIDDEN_DELTA_E_THRESHOLD,
    contrast_ratio,
    delta_e_cie2000,
    hex_to_rgb,
    is_too_close_to_forbidden,
    is_within_palette,
    relative_luminance,
)


# ---------------- WCAG 2.1 contrast_ratio (D7-13) ----------------


def test_contrast_white_black():
    """Canonical max contrast 21:1."""
    assert contrast_ratio("#FFFFFF", "#000000") == pytest.approx(21.0, abs=0.01)


def test_contrast_black_white_symmetric():
    """Order-independence: argument swap must not change ratio."""
    assert contrast_ratio("#000000", "#FFFFFF") == pytest.approx(21.0, abs=0.01)


def test_contrast_identical_color_is_one():
    """Identical colors → ratio 1.0."""
    assert contrast_ratio("#777777", "#777777") == pytest.approx(1.0, abs=0.001)


def test_contrast_known_pair_aa():
    """Black on mid-gray must clear AA body floor (4.5)."""
    assert contrast_ratio("#000000", "#777777") >= 4.5


def test_contrast_invalid_hex_raises():
    with pytest.raises(ValueError):
        contrast_ratio("not-hex", "#000000")


def test_contrast_lowercase_accepted():
    """Hex regex accepts both cases."""
    assert contrast_ratio("#ffffff", "#000000") == pytest.approx(21.0, abs=0.01)


def test_contrast_short_hex_rejected():
    """3-char hex (#FFF) rejected — only 6-char #RRGGBB allowed."""
    with pytest.raises(ValueError):
        contrast_ratio("#FFF", "#000000")


# ---------------- relative_luminance (WCAG manual formula) ----------------


def test_relative_luminance_white_is_one():
    assert relative_luminance("#FFFFFF") == pytest.approx(1.0, abs=0.001)


def test_relative_luminance_black_is_zero():
    assert relative_luminance("#000000") == pytest.approx(0.0, abs=0.001)


# ---------------- hex_to_rgb (helper) ----------------


def test_hex_to_rgb_white():
    r, g, b = hex_to_rgb("#FFFFFF")
    assert (r, g, b) == pytest.approx((1.0, 1.0, 1.0), abs=0.001)


def test_hex_to_rgb_black():
    assert hex_to_rgb("#000000") == pytest.approx((0.0, 0.0, 0.0), abs=0.001)


def test_hex_to_rgb_invalid_type_raises():
    with pytest.raises(ValueError):
        hex_to_rgb("zzzzzz")


# ---------------- delta_e_cie2000 (D7-14, colormath==3.0.0) ----------------


def test_delta_e_zero_for_same_color():
    assert delta_e_cie2000("#7F7F7F", "#7F7F7F") == pytest.approx(0.0, abs=0.01)


def test_delta_e_white_black_max():
    """White vs black is roughly the CIELAB max distance (~100)."""
    assert delta_e_cie2000("#FFFFFF", "#000000") > 90.0


def test_delta_e_close_pair_under_15():
    """Near-identical navy pair → ΔE well under D7-17 threshold."""
    assert delta_e_cie2000("#1A2B5C", "#1B2C5D") < 15.0


def test_delta_e_distinct_pair_over_15():
    """Saturated red vs saturated blue must clear D7-17 threshold."""
    assert delta_e_cie2000("#FF0000", "#0000FF") > 15.0


# ---------------- is_within_palette (D7 §3 paleta + derivativas) ----------------


PALETA = {"primaria": "#1A2B5C", "secundaria": "#FFFFFF"}


def test_within_palette_literal_primaria():
    assert is_within_palette("#1A2B5C", PALETA) is True


def test_within_palette_literal_secundaria():
    assert is_within_palette("#FFFFFF", PALETA) is True


def test_within_palette_literal_primaria_case_insensitive():
    """Case must not affect literal match — D7-17 mirror."""
    assert is_within_palette("#1a2b5c", PALETA) is True


def test_within_palette_luminance_derivative():
    """Slight L* shift of #1A2B5C (≈ΔL* 7) is an accepted derivative."""
    assert is_within_palette("#2A3B6C", PALETA) is True


def test_within_palette_far_color_rejected():
    """Saturated orange is not in navy/white paleta."""
    assert is_within_palette("#FF6B35", PALETA) is False


def test_within_palette_missing_keys_safe():
    """Empty paleta → defensive False, no exception."""
    assert is_within_palette("#1A2B5C", {}) is False


def test_within_palette_invalid_hex_raises():
    with pytest.raises(ValueError):
        is_within_palette("nope", PALETA)


# ---------------- is_too_close_to_forbidden (D7-17 dupla-defesa) ----------------


def test_forbidden_literal_match_case_insensitive():
    """Literal hex match (case-insensitive) — D7-17 leg (a)."""
    assert is_too_close_to_forbidden("#FF6B35", ["#ff6b35"]) is True


def test_forbidden_delta_e_below_threshold():
    """Tiny shift of forbidden color → ΔE < 15 → caught (D7-17 leg b)."""
    assert is_too_close_to_forbidden("#FF6B36", ["#FF6B35"]) is True


def test_forbidden_distant_color_passes():
    """Navy is far from orange — passes."""
    assert is_too_close_to_forbidden("#1A2B5C", ["#FF6B35"]) is False


def test_forbidden_empty_list():
    assert is_too_close_to_forbidden("#1A2B5C", []) is False


def test_forbidden_invalid_hex_in_list_raises():
    with pytest.raises(ValueError):
        is_too_close_to_forbidden("#1A2B5C", ["not-hex"])


def test_forbidden_invalid_candidate_hex_raises():
    with pytest.raises(ValueError):
        is_too_close_to_forbidden("nope", ["#FF6B35"])


# ---------------- module constants ----------------


def test_forbidden_threshold_is_fifteen():
    """D7-17 / design-agent.spec.md §3.1 — ΔE 2000 threshold is 15."""
    assert FORBIDDEN_DELTA_E_THRESHOLD == 15.0


def test_derivative_luminance_max_is_thirty():
    """D7 §3 — derivativa permitida ≤30% L* shift."""
    assert DERIVATIVE_LUMINANCE_DELTA_MAX == 30.0
