"""design_validation.py — pure-Python validators for design candidates.

Used by validate_design_external.py (Plan 07) and validate_design_bank_global.py
(Plan 09). All functions return list[str] of violation messages (empty list = ok)
or, in palette_similarity, a float in [0..1], or in
validate_supplement_bofu_cta_action, a tuple[bool, str | None].

Responsibilities (the 5 public validators):

  - validate_color_lock — required roles present, all hex valid, every hex
    inside paleta_produto, none matching produto.paleta.proibidas (literal +
    CIELAB ΔE 2000 < 15 dupla-defesa).
  - validate_contrast — WCAG headline_vs_fundo and cta_text_vs_cta_bg ratios
    against AA (4.5) or AAA (7.0) thresholds.
  - validate_schema_composition — verify the merged composition matches the
    deterministic format_schema.composition[ar] (P0.6 enforcement).
  - palette_similarity — D7-18 weighted ΔE 2000 across shared color_lock
    roles. ROLE_WEIGHTS = {fundo:0.5, cta_bg:0.3, texto_principal:0.1,
    cta_text:0.1} sum=1.0; defaults split DEFAULT_OTHER_WEIGHT (0.1) across
    optional shared roles. score = 1 − (weighted_ΔE / 100). Score > 0.85
    means redundant.
  - validate_supplement_bofu_cta_action — ROADMAP success criterion #4
    falsifiable check: when categoria==suplemento AND funnel_stage==bofu,
    cta_bg MUST be saturated red/orange (CIELAB L*<60 AND hue in
    [0–20]∪[340–360]∪[20–40]).

Module-level constants exported for cross-module reuse:

  REQUIRED_COLOR_ROLES, OPTIONAL_COLOR_ROLES, ALL_COLOR_ROLES,
  AA_THRESHOLD, AAA_THRESHOLD,
  ROLE_WEIGHTS, DEFAULT_OTHER_WEIGHT, REDUNDANCY_THRESHOLD,
  SUPPLEMENT_BOFU_LSTAR_MAX, SUPPLEMENT_BOFU_HUE_RANGES.

Pure: no I/O, no LLM, no network.
"""
from __future__ import annotations

import math
import re
from typing import Mapping, Sequence

from lib.design_color import (
    contrast_ratio,
    delta_e_cie2000,
    hex_to_rgb,
    is_too_close_to_forbidden,
    is_within_palette,
)

# colormath==3.0.0 calls numpy.asscalar which was removed in numpy 1.16+.
# Patch it back BEFORE the colormath import (mirrors lib.design_color which
# also patches; this is defensive for the rare case design_validation is
# imported before design_color in another harness).
import numpy as _np  # noqa: E402

if not hasattr(_np, "asscalar"):  # pragma: no cover - defensive parity guard
    _np.asscalar = lambda a: a.item()  # type: ignore[attr-defined]

from colormath.color_conversions import convert_color  # noqa: E402
from colormath.color_objects import LabColor, sRGBColor  # noqa: E402

# Local copy of the 6-digit hex pattern. design_color may or may not export
# HEX_RE depending on Plan 01's final API; keeping a private regex here means
# this module is self-contained for hex shape checks (the heavy color science
# still delegates to design_color).
_HEX_RE: re.Pattern[str] = re.compile(r"^#[0-9A-Fa-f]{6}$")


REQUIRED_COLOR_ROLES: tuple[str, ...] = (
    "fundo",
    "texto_principal",
    "cta_bg",
    "cta_text",
)
OPTIONAL_COLOR_ROLES: tuple[str, ...] = (
    "preco_destaque",
    "acento_secundario",
    "headline_destaque",
    "split_left_bg",
    "split_right_bg",
    "stat_destaque",
)
ALL_COLOR_ROLES: tuple[str, ...] = REQUIRED_COLOR_ROLES + OPTIONAL_COLOR_ROLES

# WCAG canonical body-text thresholds. Larger body text only — large display
# text uses 3.0/4.5; design-agent.spec.md §3 mandates body-grade compliance
# even for headlines (worst-case operator-friendly).
AA_THRESHOLD: float = 4.5
AAA_THRESHOLD: float = 7.0

# D7-18: explicit weights per perceptual importance (ROLE_WEIGHTS sums to 1.0
# for the four required roles). Optional shared roles fall back to
# DEFAULT_OTHER_WEIGHT split across however many are present.
ROLE_WEIGHTS: dict[str, float] = {
    "fundo": 0.5,
    "cta_bg": 0.3,
    "texto_principal": 0.1,
    "cta_text": 0.1,
}
DEFAULT_OTHER_WEIGHT: float = 0.1

# Cross-batch redundancy threshold (D7-18). score > REDUNDANCY_THRESHOLD means
# the two paletas are visually redundant for design_bank.review.md flagging.
REDUNDANCY_THRESHOLD: float = 0.85

# ROADMAP success criterion #4 — supplement-bofu cta_action falsifiable bounds.
# CIELAB L* upper bound: cta_bg must be saturated, not pastel. Hue ranges in
# degrees on the CIELAB hue circle (atan2(b*, a*) wrapped to [0, 360)).
SUPPLEMENT_BOFU_LSTAR_MAX: float = 60.0
SUPPLEMENT_BOFU_HUE_RANGES: tuple[tuple[float, float], ...] = (
    (0.0, 20.0),       # red core
    (340.0, 360.0),    # red wraparound (handles negative hue from atan2)
    (20.0, 40.0),      # orange / red-orange
)

_VALID_TARGETS: frozenset[str] = frozenset({"AA", "AAA"})


def _is_valid_hex(value: object) -> bool:
    return isinstance(value, str) and _HEX_RE.fullmatch(value) is not None


def _hex_to_lab(hex_str: str) -> tuple[float, float, float]:
    """Convert #RRGGBB → CIELAB (L*, a*, b*) via colormath sRGB→XYZ→Lab.

    Local helper rather than importing from lib.design_color to keep the
    public surface of this module independent (design_color exposes
    delta_e_cie2000 and hex_to_rgb; LAB conversion lives in a private
    `_to_lab` there). Duplicating the trivial 2-line conversion here is
    cheaper than negotiating a public hex_to_lab API across plans.
    """
    if not _is_valid_hex(hex_str):
        raise ValueError(f"invalid hex: {hex_str!r}")
    r, g, b = hex_to_rgb(hex_str)
    lab = convert_color(sRGBColor(r, g, b, is_upscaled=False), LabColor)
    return float(lab.lab_l), float(lab.lab_a), float(lab.lab_b)


def validate_color_lock(
    color_lock: Mapping[str, str],
    paleta_produto: Mapping[str, object],
) -> list[str]:
    """Check required roles present, hex valid, hex ∈ paleta, none forbidden.

    Returns a list of violation strings; empty list == ok. The forbidden
    check applies BEFORE the palette-membership check so the most specific
    error wins (forbidden literal is a stronger signal than "outside paleta").
    """
    violations: list[str] = []

    if not isinstance(color_lock, Mapping):
        return ["color_lock must be a mapping"]

    # Required-role presence check.
    for role in REQUIRED_COLOR_ROLES:
        if role not in color_lock:
            violations.append(f"color_lock missing required role: {role}")

    proibidas_raw: object = (
        paleta_produto.get("proibidas") if isinstance(paleta_produto, Mapping) else None
    )
    proibidas: list[str] = [
        p for p in (proibidas_raw or []) if isinstance(p, str)
    ]

    for role, hex_str in color_lock.items():
        if not _is_valid_hex(hex_str):
            violations.append(
                f"color_lock.{role}: invalid hex {hex_str!r}"
            )
            continue
        # Forbidden check first (literal + ΔE < 15 dupla-defesa via
        # design_color.is_too_close_to_forbidden).
        if proibidas:
            try:
                if is_too_close_to_forbidden(hex_str, proibidas):
                    violations.append(
                        f"color_lock.{role}={hex_str} matches forbidden palette "
                        f"(literal or CIELAB ΔE 2000 < 15)"
                    )
                    continue
            except ValueError as exc:
                violations.append(
                    f"color_lock.{role}: forbidden palette validation error: {exc}"
                )
                continue
        # Palette membership check.
        try:
            within = is_within_palette(hex_str, paleta_produto)
        except ValueError as exc:
            violations.append(
                f"color_lock.{role}={hex_str}: palette membership error: {exc}"
            )
            continue
        if not within:
            violations.append(
                f"color_lock.{role}={hex_str} is outside paleta_produto"
            )

    return violations


def validate_contrast(
    color_lock: Mapping[str, str],
    target_level: str,
) -> list[str]:
    """Check WCAG ratios for headline_vs_fundo and cta_text_vs_cta_bg.

    target_level must be 'AA' (4.5 threshold) or 'AAA' (7.0). Any other
    value raises ValueError — call sites should guard.
    """
    if target_level not in _VALID_TARGETS:
        raise ValueError(
            f"target_level must be one of {sorted(_VALID_TARGETS)}, "
            f"got {target_level!r}"
        )
    threshold: float = AA_THRESHOLD if target_level == "AA" else AAA_THRESHOLD
    violations: list[str] = []

    fundo = color_lock.get("fundo") if isinstance(color_lock, Mapping) else None
    texto_principal = (
        color_lock.get("texto_principal") if isinstance(color_lock, Mapping) else None
    )
    cta_bg = color_lock.get("cta_bg") if isinstance(color_lock, Mapping) else None
    cta_text = color_lock.get("cta_text") if isinstance(color_lock, Mapping) else None

    # headline_vs_fundo
    if _is_valid_hex(fundo) and _is_valid_hex(texto_principal):
        try:
            ratio = contrast_ratio(texto_principal, fundo)
        except ValueError as exc:
            violations.append(f"headline_vs_fundo: {exc}")
        else:
            if ratio < threshold:
                violations.append(
                    f"headline_vs_fundo ratio {ratio:.2f} < {threshold} "
                    f"({target_level})"
                )

    # cta_text_vs_cta_bg
    if _is_valid_hex(cta_text) and _is_valid_hex(cta_bg):
        try:
            ratio = contrast_ratio(cta_text, cta_bg)
        except ValueError as exc:
            violations.append(f"cta_text_vs_cta_bg: {exc}")
        else:
            if ratio < threshold:
                violations.append(
                    f"cta_text_vs_cta_bg ratio {ratio:.2f} < {threshold} "
                    f"({target_level})"
                )

    return violations


def validate_schema_composition(
    composition_resolved: Mapping[str, object],
    format_schema: Mapping[str, object],
    ar: str,
) -> list[str]:
    """Verify the merged composition matches format_schema.composition[ar].

    P0.6 enforcement: agent does NOT emit composition; the orchestrator merges
    `format_schema.composition[ar]` into the consolidated design. This
    validator catches drift (operator-edited consolidate, schema regenerated
    after merge, etc.) post-merge.

    Checks (when present in schema): layer_priority (order-sensitive),
    product_position, headline_position, safe_top_px, safe_bottom_px,
    safe_left_px, safe_right_px.
    """
    violations: list[str] = []

    if not isinstance(format_schema, Mapping):
        return [f"format_schema is not a mapping (got {type(format_schema).__name__})"]
    schema_comp_raw = format_schema.get("composition")
    if not isinstance(schema_comp_raw, Mapping):
        return ["format_schema.composition is missing or not an object"]
    if ar not in schema_comp_raw:
        return [f"format_schema.composition has no entry for ar={ar!r}"]

    expected = schema_comp_raw[ar]
    if not isinstance(expected, Mapping):
        return [f"format_schema.composition[{ar!r}] is not an object"]

    if not isinstance(composition_resolved, Mapping):
        return [
            f"composition_resolved is not a mapping "
            f"(got {type(composition_resolved).__name__})"
        ]

    # layer_priority — order-sensitive equality.
    exp_lp = expected.get("layer_priority")
    if exp_lp is not None:
        got_lp = composition_resolved.get("layer_priority")
        if got_lp != exp_lp:
            violations.append(
                f"composition.layer_priority mismatch: "
                f"expected {exp_lp!r}, got {got_lp!r}"
            )

    # Position enums.
    for key in ("product_position", "headline_position"):
        exp_v = expected.get(key)
        if exp_v is None:
            continue
        got_v = composition_resolved.get(key)
        if got_v != exp_v:
            violations.append(
                f"composition.{key}: expected {exp_v!r}, got {got_v!r}"
            )

    # Safe-zone equality.
    for key in (
        "safe_top_px",
        "safe_bottom_px",
        "safe_left_px",
        "safe_right_px",
    ):
        exp_v = expected.get(key)
        if exp_v is None:
            continue
        got_v = composition_resolved.get(key)
        if got_v != exp_v:
            violations.append(
                f"composition.{key}: expected {exp_v!r}, got {got_v!r}"
            )

    return violations


def palette_similarity(
    palette_a: Mapping[str, str],
    palette_b: Mapping[str, str],
) -> float:
    """D7-18: weighted ΔE 2000 across shared roles. Returns score in [0..1].

    Algorithm:
      1. Find shared roles (present in both, both string values).
      2. Build per-role weight map: explicit ROLE_WEIGHTS for known roles,
         DEFAULT_OTHER_WEIGHT split across other shared roles.
      3. Normalize so weights sum to 1.0 over the actually-shared roles.
      4. Compute weighted ΔE 2000 across shared roles.
      5. Convert to similarity score: 1 − clamp(weighted_ΔE / 100, 0, 1).

    No shared roles → returns 0.0 (cannot meaningfully compare).

    Notes:
      - The /100 normalization caps the perceptual distance: a uniform ΔE of
        100 across all roles yields score=0; identical paletas yield 1.0.
        Real-world ΔE rarely exceeds ~100 even for opposite colours.
      - Ignores ΔE conversion errors silently (skips the role) — defensive
        against malformed hex slipping through, since this validator is the
        last in the chain.
    """
    if not isinstance(palette_a, Mapping) or not isinstance(palette_b, Mapping):
        return 0.0

    shared: list[str] = [
        r for r in ALL_COLOR_ROLES
        if r in palette_a and r in palette_b
        and isinstance(palette_a[r], str) and isinstance(palette_b[r], str)
    ]
    if not shared:
        return 0.0

    explicit_in_shared = [r for r in shared if r in ROLE_WEIGHTS]
    others = [r for r in shared if r not in ROLE_WEIGHTS]
    other_each = (DEFAULT_OTHER_WEIGHT / len(others)) if others else 0.0
    weights: dict[str, float] = {
        **{r: ROLE_WEIGHTS[r] for r in explicit_in_shared},
        **{r: other_each for r in others},
    }
    total = sum(weights.values())
    if total <= 0:
        return 0.0
    weights = {r: w / total for r, w in weights.items()}

    weighted_delta = 0.0
    for role in shared:
        try:
            d = delta_e_cie2000(palette_a[role], palette_b[role])
        except ValueError:
            # Skip malformed hex — defensive; upstream validator catches.
            continue
        weighted_delta += weights[role] * d

    score = 1.0 - min(1.0, max(0.0, weighted_delta / 100.0))
    return score


def _lab_hue_degrees(a: float, b: float) -> float:
    """Return CIELAB hue angle h_ab in degrees [0, 360).

    h_ab = atan2(b*, a*); negative values wrapped to positive by adding 360.
    """
    h = math.degrees(math.atan2(b, a))
    if h < 0:
        h += 360.0
    return h


def _hue_in_ranges(
    hue: float,
    ranges: Sequence[tuple[float, float]],
) -> bool:
    """True if hue ∈ any (lo, hi) inclusive band in `ranges`."""
    return any(lo <= hue <= hi for lo, hi in ranges)


def validate_supplement_bofu_cta_action(
    produto: Mapping[str, object],
    cell_funnel_stage: str,
    color_lock: Mapping[str, str],
) -> tuple[bool, str | None]:
    """ROADMAP criterion #4: when suplemento+bofu, cta_bg MUST be saturated
    red/orange (CIELAB L* < 60 AND hue ∈ red/orange bands).

    Returns:
        (True, None)  — rule passes OR rule N/A (categoria != suplemento or
                        funnel_stage != bofu, case-insensitive).
        (False, reason) — rule applies and cta_bg fails.

    Wired by Plan 07 validate_design_external.py:
      categoria==suplemento and funnel_stage==bofu → call this helper;
      failure → emit `validation_discrepancy` JSONL event with
      reason='cta_action_color_invalid'.
    """
    categoria = ""
    if isinstance(produto, Mapping):
        cat_raw = produto.get("categoria", "")
        if isinstance(cat_raw, str):
            categoria = cat_raw.strip().lower()
    funnel = (cell_funnel_stage or "").strip().lower() if isinstance(cell_funnel_stage, str) else ""

    if categoria != "suplemento" or funnel != "bofu":
        return (True, None)  # rule N/A

    if not isinstance(color_lock, Mapping):
        return (False, "color_lock is not a mapping")

    cta_bg = color_lock.get("cta_bg")
    if not _is_valid_hex(cta_bg):
        return (False, f"cta_bg invalid hex: {cta_bg!r}")

    try:
        L, a, b = _hex_to_lab(cta_bg)  # type: ignore[arg-type]
    except ValueError as exc:
        return (False, f"cta_bg lab conversion failed: {exc}")

    if L >= SUPPLEMENT_BOFU_LSTAR_MAX:
        return (
            False,
            f"cta_bg L*={L:.1f} >= {SUPPLEMENT_BOFU_LSTAR_MAX} "
            f"(must be saturated, not pastel) — suplemento+bofu requires "
            f"action color (red/orange)",
        )

    hue = _lab_hue_degrees(a, b)
    if not _hue_in_ranges(hue, SUPPLEMENT_BOFU_HUE_RANGES):
        return (
            False,
            f"cta_bg hue={hue:.1f}° outside required red/orange ranges "
            f"{SUPPLEMENT_BOFU_HUE_RANGES} — suplemento+bofu requires "
            f"action color (red/orange)",
        )

    return (True, None)


__all__ = [
    "AAA_THRESHOLD",
    "AA_THRESHOLD",
    "ALL_COLOR_ROLES",
    "DEFAULT_OTHER_WEIGHT",
    "OPTIONAL_COLOR_ROLES",
    "REDUNDANCY_THRESHOLD",
    "REQUIRED_COLOR_ROLES",
    "ROLE_WEIGHTS",
    "SUPPLEMENT_BOFU_HUE_RANGES",
    "SUPPLEMENT_BOFU_LSTAR_MAX",
    "palette_similarity",
    "validate_color_lock",
    "validate_contrast",
    "validate_schema_composition",
    "validate_supplement_bofu_cta_action",
]
