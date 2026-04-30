---
phase: 07-design-writer-subagent
plan: 01
subsystem: design-writer / color science
tags: [color-science, wcag, cielab, contrast, palette, foundation, tdd]
type: tdd
wave: 1
status: LANDED
requires: []
provides:
  - lib.design_color (contrast_ratio, delta_e_cie2000, is_within_palette, is_too_close_to_forbidden, relative_luminance, hex_to_rgb)
  - module constants (FORBIDDEN_DELTA_E_THRESHOLD=15.0, DERIVATIVE_LUMINANCE_DELTA_MAX=30.0)
affects:
  - downstream Phase 7 plans (validation, validator, render) — depend on these primitives
tech-stack:
  added:
    - colormath==3.0.0 (CIELAB ΔE 2000)
  patterns:
    - regex-compile-on-load (HEX_RE)
    - module-level constants for thresholds
    - private helpers (_validate_hex, _to_linear, _to_lab, _luminance_l_star)
    - numpy.asscalar shim for colormath compat
key-files:
  created:
    - plugins/nanobanana/skills/generate-ad/lib/design_color.py (237 lines)
    - plugins/nanobanana/tests/design/__init__.py (empty package marker)
    - plugins/nanobanana/tests/design/test_design_color.py (210 lines, 31 tests)
  modified:
    - plugins/nanobanana/requirements.txt (+colormath==3.0.0)
    - plugins/nanobanana/pyproject.toml (+[project] dependencies)
decisions:
  - applied: D7-13 (manual sRGB→linear→luminance is source-of-truth)
  - applied: D7-14 (colormath==3.0.0 ΔE 2000)
  - applied: D7-17 (dupla-defesa — literal + ΔE<15)
  - applied: D7-22 (colormath==3.0.0 dep)
  - applied: D7-23 (wcag-contrast-ratio NOT imported by this module — manual is canon)
metrics:
  duration: ~10 min
  completed: 2026-04-30
  tests-added: 31
  lines-added: 449
---

# Phase 7 Plan 01: lib/design_color.py — Color Science Foundation Summary

WCAG 2.1 contrast ratio (manual sRGB→linear→luminance, source-of-truth) + CIELAB ΔE 2000 (colormath==3.0.0) + palette-membership helpers (literal + derivative + dupla-defesa for forbidden) — all primitives required by every downstream Phase 7 plan.

## What Landed

- `lib/design_color.py` (237 lines) exporting `contrast_ratio`, `relative_luminance`, `hex_to_rgb`, `delta_e_cie2000`, `is_within_palette`, `is_too_close_to_forbidden`, plus module constants `FORBIDDEN_DELTA_E_THRESHOLD=15.0` and `DERIVATIVE_LUMINANCE_DELTA_MAX=30.0`.
- `tests/design/__init__.py` + `tests/design/test_design_color.py` (31 tests covering WCAG canonical pairs, hex validation, ΔE known pairs, palette literal+derivative, forbidden literal+ΔE).
- `requirements.txt` and `pyproject.toml` declare `colormath==3.0.0` (D7-22).
- `numpy.asscalar` shim restores the pre-1.16 API so colormath imports under modern numpy (2.4.4 in this env) — patch installed BEFORE the colormath import per spec.

## Verification

| Check | Result |
|---|---|
| `pytest tests/design/test_design_color.py -v` | 31/31 passed in 0.25s |
| `pytest -W error` (filterwarnings=error) | clean — no warning surfaced |
| `def ` count in `lib/design_color.py` | 10 (≥ 6 required) |
| `FORBIDDEN_DELTA_E_THRESHOLD` references | 5 (definition + 4 uses) |
| `0.2126` (WCAG manual luminance coefficient) | 2 hits — manual formula present |
| `colormath` references | 8 hits — convert_color/LabColor/sRGBColor/delta_e_cie2000 wired |
| sanity: `contrast_ratio('#FFFFFF','#000000')` | 21.0 (within 0.01) |
| sanity: `contrast_ratio('#777777','#777777')` | 1.0 (within 0.001) |
| sanity: `delta_e_cie2000('#FFFFFF','#000000')` | ≈100 (>90 threshold) |
| sanity: `delta_e_cie2000('#1A2B5C','#1B2C5D')` | 0.31 (<15 ✓) |

## must_haves Verified

| Truth | Result |
|---|---|
| `contrast_ratio` uses sRGB→linear→relative-luminance per WCAG 2.1 (D7-13) | ✓ verified by `_to_linear` impl + `0.2126/0.7152/0.0722` constants in source |
| `contrast_ratio('#FFFFFF', '#000000') == 21.0` | ✓ (`test_contrast_white_black`) |
| `contrast_ratio('#777777', '#777777') == 1.0` | ✓ (`test_contrast_identical_color_is_one`) |
| `delta_e_cie2000` uses colormath==3.0.0 LabColor + delta_e_cie2000 (D7-14) | ✓ explicit imports `from colormath.color_diff import delta_e_cie2000 as _ce2000` |
| `is_within_palette` returns True iff literal-match OR ≤30% L* derivative | ✓ (`test_within_palette_literal_*`, `test_within_palette_luminance_derivative`) |
| `is_too_close_to_forbidden` enforces literal+ΔE<15 dupla-defesa (D7-17) | ✓ (`test_forbidden_literal_match_*`, `test_forbidden_delta_e_below_threshold`) |
| Hex inputs validated via regex `^#[0-9A-Fa-f]{6}$`; invalid raises ValueError | ✓ `_validate_hex` + 5 dedicated tests (`*_invalid_hex_raises`, `*_short_hex_rejected`) |

## Gate Sequence (TDD compliance)

1. **RED** (`56096c4`): `test(07-01): add failing tests for lib.design_color (RED)` — 31 tests collected, all fail with `ModuleNotFoundError: No module named 'lib.design_color'`.
2. **GREEN** (`e65280d`): `feat(07-01): implement lib/design_color.py — WCAG/CIELAB/palette (GREEN)` — 31/31 pass.
3. **REFACTOR**: not required — implementation landed clean.

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 — Blocking] Added `[project] dependencies` table to pyproject.toml**
- **Found during:** Task 1 (RED gate prep).
- **Issue:** Plan task 1 says "Add `colormath==3.0.0` to `plugins/nanobanana/pyproject.toml` `[project] dependencies` (D7-22)". The existing `[project]` table had no `dependencies` field at all.
- **Fix:** Added `dependencies = ["colormath==3.0.0"]` to the existing `[project]` table.
- **Files modified:** `plugins/nanobanana/pyproject.toml`.
- **Commit:** `56096c4` (folded into RED commit since required for tests to import).

### Pre-existing Conditions (Out of Scope, NOT Fixed)

The following were already broken on `main` BEFORE this plan started — they are NOT regressions introduced here, and per scope-boundary rule are deferred:

- `tests/design/test_design_validation.py` (committed by `456b9f9` from plan 07-02) imports `hex_to_lab` from `lib.design_color` — but that symbol is NOT in plan 07-01's required exports. Plan 07-02 (the GREEN counterpart for `lib/design_validation.py`) has not landed yet; when it lands it will add `hex_to_lab` (or equivalent) to `lib/design_color.py` per its own contract.
- `tests/design/test_design_bank_schema.py` and `tests/design/test_schema_parity.py` — untracked test files from sibling plans, not part of plan 07-01.
- 26 pre-existing failures in `tests/test_run_tasks.py` and others, caused by a modified `references/schemas/design_bank.schema.json` (committed/diffed before plan 07-01 began) that requires a `design_run_id` field absent from existing test fixtures. These failures predate plan 07-01 — they exist with `--ignore=tests/design/` (i.e., even without any of my changes loaded). Out of scope; tracked for the wave's sibling plan that owns the schema migration.

Plan 07-01's net contribution: +31 passing tests, 0 new regressions, 0 modifications to pre-existing failure surface.

## Threat Model Status

| Threat ID | Disposition | Mitigation Landed |
|---|---|---|
| T-07-01-01 (malformed hex from agent output) | mitigate | `_validate_hex` runs `HEX_RE.fullmatch` on every public entry — ValueError raised on bad input. Tests `test_contrast_invalid_hex_raises`, `test_contrast_short_hex_rejected`, `test_within_palette_invalid_hex_raises`, `test_forbidden_invalid_hex_in_list_raises`, `test_forbidden_invalid_candidate_hex_raises`, `test_hex_to_rgb_invalid_type_raises` exercise the path. |
| T-07-01-02 (colormath silent numpy regression breaks ΔE) | mitigate | `numpy.asscalar` shim documented + the four ΔE canonical pair tests (`test_delta_e_zero_for_same_color`, `*_white_black_max`, `*_close_pair_under_15`, `*_distinct_pair_over_15`) catch any drift on next pytest run. |
| T-07-01-03 (wcag-contrast-ratio external lib disagrees) | accept | D7-13: manual impl is source-of-truth. This module does NOT import `wcag-contrast-ratio` at all — drift is structurally impossible at this layer. |

## Self-Check: PASSED

- `[ -f plugins/nanobanana/skills/generate-ad/lib/design_color.py ]` → FOUND
- `[ -f plugins/nanobanana/tests/design/__init__.py ]` → FOUND
- `[ -f plugins/nanobanana/tests/design/test_design_color.py ]` → FOUND
- `git log --oneline | grep 56096c4` → FOUND (RED)
- `git log --oneline | grep e65280d` → FOUND (GREEN)

## Commits

| Hash | Type | Message |
|---|---|---|
| `56096c4` | test | test(07-01): add failing tests for lib.design_color (RED) |
| `e65280d` | feat | feat(07-01): implement lib/design_color.py — WCAG/CIELAB/palette (GREEN) |
