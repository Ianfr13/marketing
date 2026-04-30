---
phase: 07-design-writer-subagent
plan: 02
subsystem: design-writer
tags: [validation, color-lock, contrast, schema, palette-similarity, supplement-bofu, foundation, tdd]
requires:
  - lib.design_color (Plan 07-01) — contrast_ratio, delta_e_cie2000, hex_to_rgb, is_within_palette, is_too_close_to_forbidden
provides:
  - lib.design_validation.validate_color_lock
  - lib.design_validation.validate_contrast
  - lib.design_validation.validate_schema_composition
  - lib.design_validation.palette_similarity
  - lib.design_validation.validate_supplement_bofu_cta_action
  - constants — REQUIRED_COLOR_ROLES, AA_THRESHOLD, AAA_THRESHOLD, ROLE_WEIGHTS, REDUNDANCY_THRESHOLD, SUPPLEMENT_BOFU_LSTAR_MAX, SUPPLEMENT_BOFU_HUE_RANGES
affects:
  - validate_design_external.py (Plan 07-07 consumer)
  - validate_design_bank_global.py (Plan 07-09 consumer)
tech-stack:
  added: []
  patterns:
    - "TDD RED→GREEN gate (test commit precedes feat commit)"
    - "Pure-Python validator module returning list[str] of violations"
    - "CIELAB-based perceptual metrics (ΔE 2000 + L*/hue) via colormath"
    - "Module-level constants exported alongside functions for cross-plan reuse"
key-files:
  created:
    - plugins/nanobanana/skills/generate-ad/lib/design_validation.py
    - plugins/nanobanana/tests/design/test_design_validation.py
  modified: []
decisions:
  - "D7-18 ROLE_WEIGHTS materialized as {fundo:0.5, cta_bg:0.3, texto_principal:0.1, cta_text:0.1} — sums to 1.0 for the four required roles; optional shared roles split DEFAULT_OTHER_WEIGHT (0.1)"
  - "Local _hex_to_lab helper rather than importing hex_to_lab from lib.design_color — Plan 07-01 exposed _to_lab as private only; duplicating the 2-line colormath conversion is cheaper than negotiating a public API across plans"
  - "Forbidden-palette check ordered before paleta-membership check inside validate_color_lock — most specific signal wins (literal-match > outside-paleta)"
  - "Numpy.asscalar shim duplicated defensively at top of design_validation.py — protects against import-order edge cases where this module is loaded before lib.design_color in another harness"
metrics:
  duration: 7m 5s
  tasks: 2
  files: 2
  tests-added: 37
  completed: 2026-04-30
---

# Phase 7 Plan 02: design_validation primitives Summary

Pure-Python validation primitives layer (5 validators + constants) backing `validate_design_external` (Plan 07-07) and `validate_design_bank_global` (Plan 07-09). 37 tests, ≥27 required.

## What Landed

| Validator | Returns | Closes |
| --- | --- | --- |
| `validate_color_lock(color_lock, paleta_produto)` | `list[str]` violations | required-role presence + hex format + paleta membership + dupla-defesa forbidden (literal + ΔE<15) |
| `validate_contrast(color_lock, target_level)` | `list[str]` violations | WCAG headline_vs_fundo + cta_text_vs_cta_bg vs AA (4.5) / AAA (7.0) |
| `validate_schema_composition(composition, format_schema, ar)` | `list[str]` violations | P0.6 — diff merged composition vs format_schema.composition[ar] (layer_priority + position enums + safe zones) |
| `palette_similarity(palette_a, palette_b)` | `float` ∈ [0..1] | D7-18 weighted ΔE 2000 across shared roles |
| `validate_supplement_bofu_cta_action(produto, funnel, color_lock)` | `tuple[bool, str\|None]` | ROADMAP success criterion #4 — categoria=suplemento + funnel=bofu requires cta_bg L*<60 AND hue ∈ red/orange |

Module-level constants exported alongside the validators — cross-plan reuse without re-declaring magic numbers:
`REQUIRED_COLOR_ROLES`, `OPTIONAL_COLOR_ROLES`, `ALL_COLOR_ROLES`, `AA_THRESHOLD`, `AAA_THRESHOLD`, `ROLE_WEIGHTS`, `DEFAULT_OTHER_WEIGHT`, `REDUNDANCY_THRESHOLD`, `SUPPLEMENT_BOFU_LSTAR_MAX`, `SUPPLEMENT_BOFU_HUE_RANGES`.

## Test Coverage (37 tests)

- 4 module-level constant assertions
- 6 `validate_color_lock` (happy / missing role / outside paleta / forbidden literal / forbidden ΔE / invalid hex)
- 5 `validate_contrast` (AA white-on-black / AA fail / AAA fail / cta pair fail / invalid target raises)
- 6 `validate_schema_composition` (layer_priority match/mismatch / product_position enum / safe_zone match/mismatch / unknown ar)
- 6 `palette_similarity` (identical=1.0 / fully distinct <0.10 / redundancy >0.85 / role weights sum=1.0 / no shared roles=0.0 / 3 parametrized in-range checks)
- 8 `validate_supplement_bofu_cta_action` (red pass / orange pass / blue fail / pastel fail / not-suplemento N/A / not-bofu N/A / invalid hex / case-insensitive)

## CIELAB Hue Verification (supplement-bofu fixtures)

Pre-computed via `_hex_to_lab` + `atan2(b*, a*)` — values inline-commented in the test file:

| Hex | L* | a* | b* | hue | In red/orange band |
| --- | --- | --- | --- | --- | --- |
| #E63946 (red_pass) | 52.1 | 65.7 | 34.1 | 27.5° | yes |
| #C13030 (orange_pass) | 43.8 | 56.6 | 35.5 | 32.1° | yes |
| #1A2B5C (blue_fail) | 18.9 | 11.4 | -31.5 | 290.0° | no |
| #FFB3B3 (pastel_fail) | 80.0 | 27.7 | 11.1 | 21.9° | hue ok but L*>60 |

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] Plan 07-01 ships `_to_lab` as private; spec called for `hex_to_lab`**
- **Found during:** Task 2 GREEN run (ImportError on `hex_to_lab`)
- **Issue:** plan text imported `hex_to_lab` from `lib.design_color`, but Plan 07-01's actual API exposes only the private `_to_lab(hex_str) -> LabColor`
- **Fix:** added a local `_hex_to_lab(hex_str) -> tuple[float, float, float]` helper in `design_validation.py` that runs the same colormath sRGB→XYZ→Lab pipeline. Two extra lines, zero coordination cost across plans.
- **Files modified:** `plugins/nanobanana/skills/generate-ad/lib/design_validation.py` (one helper, one defensive numpy.asscalar shim)
- **Commit:** 727a7e2

**2. [Rule 3 - Blocking] Plan-suggested orange fixture #FF6B35 had hue ≈55° (outside band)**
- **Found during:** Task 1 fixture choice (verified post-impl with `_hex_to_lab`)
- **Issue:** plan suggested #FF6B35 for the orange_pass case but its CIELAB hue is ≈55° — falls in band [40, 70°] (yellow-orange) which is NOT in `SUPPLEMENT_BOFU_HUE_RANGES`. Test would fail (False, hue out of range).
- **Fix:** chose #C13030 (deeper red, hue 32.1°, L*≈44) for orange_pass — still inside the (20, 40°) band per spec, and L*<60 satisfies saturation
- **Documented:** inline comment in test file with verified L*/hue values for every fixture
- **Files modified:** `plugins/nanobanana/tests/design/test_design_validation.py`
- **Commit:** 456b9f9

### Auth Gates

None.

### Architectural Changes (Rule 4)

None.

## Self-Check: PASSED

Created files exist:
- `plugins/nanobanana/skills/generate-ad/lib/design_validation.py` — FOUND (487 lines)
- `plugins/nanobanana/tests/design/test_design_validation.py` — FOUND (422 lines, 37 tests)

Commits exist on main:
- `456b9f9` test(07-02): add failing tests for lib/design_validation — FOUND
- `727a7e2` feat(07-02): implement lib/design_validation pure-Python validators — FOUND

Done criteria from plan:
- def count: 9 (≥5 required) — PASS
- REDUNDANCY_THRESHOLD hits: 4 (≥2 required) — PASS
- `from lib.design_color` hits: 2 (≥1 required) — PASS
- validate_supplement_bofu_cta_action hits: 4 in module + 8 in tests (≥2 required) — PASS
- Combined helper hits: 17 (≥10 required) — PASS
- Pytest exits 0 on test_design_validation.py — PASS (37/37 in 0.27s)
- min_lines: 487 / 422 (both ≥220) — PASS

## TDD Gate Compliance

- RED gate: commit `456b9f9 test(07-02): ...` — PRESENT, all tests fail with `ModuleNotFoundError: No module named 'lib.design_validation'` (verified pre-impl)
- GREEN gate: commit `727a7e2 feat(07-02): ...` — PRESENT, all 37 tests pass
- REFACTOR gate: not required (impl correct on first run, no cleanup commit needed)

## Threat Flags

None — module is pure-Python validators with no new network/auth/file/schema surface beyond what the plan's threat model already covers (T-07-02-01 through T-07-02-04 all mitigated as planned).
