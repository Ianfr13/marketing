---
phase: 07-design-writer-subagent
plan: 03
subsystem: schemas
tags: [schema, json-schema, draft-7, parity, regression-guard, p0.6, d7-04, d7-08, d7-10, d7-11, d7-26]
requires:
  - agent-tools.json#/design_writer (locked, Phase 7 SPEC)
  - design-agent.spec.md §0.1, §0.4, §3, §5 (locked SPEC)
provides:
  - design_candidate.schema.json (Draft 7 — Python local validation mirror of LLM contract)
  - design_bank.schema.json (Draft 7 consolidated — composition merged per placement)
  - test_schema_parity.py (D7-26 load-bearing regression guard agent <-> candidate)
  - test_design_bank_schema.py (accept/reject fixtures for upgraded bank schema)
affects:
  - lib/prompt_builder.py (back-compat for legacy + new color_lock/typography shapes)
  - scripts/run_tasks.py (back-compat for color_lock dict <-> list)
  - tests/fixtures/design_bank.minimal.yaml (migrated to Draft 7 shape)
  - tests/test_bank_schemas.py + test_fixtures.py (rewritten for Draft 7)
tech-stack:
  added: [jsonschema.Draft7Validator usage for design_bank, ast (stdlib) for module docstring inspection without importlib]
  patterns: [recursive _walk_objects yielding (path, dict) pairs for schema parity, schema-first TDD]
key-files:
  created:
    - plugins/nanobanana/skills/generate-ad/references/schemas/design_candidate.schema.json
    - plugins/nanobanana/tests/design/test_schema_parity.py
    - plugins/nanobanana/tests/design/test_design_bank_schema.py
  modified:
    - plugins/nanobanana/skills/generate-ad/references/schemas/design_bank.schema.json
    - plugins/nanobanana/skills/generate-ad/lib/prompt_builder.py
    - plugins/nanobanana/skills/generate-ad/scripts/run_tasks.py
    - plugins/nanobanana/tests/fixtures/design_bank.minimal.yaml
    - plugins/nanobanana/tests/test_bank_schemas.py
    - plugins/nanobanana/tests/test_fixtures.py
decisions:
  - D7-04: design_candidate.schema.json + design_bank.schema.json both Draft 7 (Python local validation)
  - D7-08: composition merged per placement in design_bank (post-merge artifact); composition PROHIBITED in design_candidate (pre-merge agent output)
  - D7-10: agent-tools.json (Draft 2020-12) ↔ design_candidate.schema.json (Draft 7) intentional duplication; sync enforced by parity test
  - D7-11: P0.6 enforcement at schema level — additionalProperties:false on design block + no composition property
  - D7-26: parity test recursively walks both schemas; load-bearing regression guard against drift
  - W-1: parity test module docstring contains literal "Does NOT walk references/schemas/design_bank.schema.json" so future editors don't extend the walker (which would produce false-positive failures since bank intentionally has composition)
metrics:
  duration_minutes: 35
  tasks_completed: 2
  tests_added: 33
  baseline_suite: 677 passed (zero regressions)
  completed: "2026-04-30"
---

# Phase 7 Plan 03: design_candidate + design_bank schemas + parity test — Summary

Built the Draft 7 schema layer that gates Wave 2/3 of Phase 7. design_candidate.schema.json is the
Python local validation mirror of agent-tools.json#/design_writer (LLM Tool Use contract); design_bank.schema.json
is the consolidated post-merge schema with composition merged per placement (D7-08).

## What Landed

### design_candidate.schema.json (NEW)

Draft 7 mirror of `agent-tools.json#/design_writer/input_schema` (lines 399–535).
- `additionalProperties: false` at every nested object — closed contract.
- `design` block has 7 required fields: color_lock, typography, visual_anchors, contrast_check,
  rastreabilidade, self_validation, confianca. **No `composition` property** (P0.6/D7-11
  enforcement at schema level — composition vem do `<formato>.schema.json#/composition.<AR>` post-build).
- `color_lock`: 4 required roles (fundo, texto_principal, cta_bg, cta_text) + 6 optional roles
  (preco_destaque, acento_secundario, headline_destaque, split_left_bg, split_right_bg, stat_destaque),
  every role with hex pattern `^#[0-9A-Fa-f]{6}$`, `additionalProperties: false`.
- `contrast_check`: headline_vs_fundo minimum 4.5; cta_text_vs_cta_bg minimum 4.5; nivel enum [AA, AAA];
  todos_passam const:true.
- `self_validation`: 6 keys with `const: true` (paleta_dentro_do_permitido, paleta_evita_proibidas,
  contraste_minimo_AA, schema_formato_respeitado, safe_zones_aplicadas, composition_AR_correto) +
  anti_redundancia_intra_campanha (plain boolean).
- `rastreabilidade.racional` minLength 80.
- `typography.headline`: role enum [primaria, secundaria, handwritten]; weight enum [regular, medium,
  bold, black]; case enum [uppercase, title, sentence, lowercase]; size_relative number 0.02..0.35.

### design_bank.schema.json (UPGRADED)

Replaced 35-line primitive Draft 2020-12 stub (`color_lock` as flat list, `typography` as font-name
strings) with full consolidated Draft 7 shape:
- Top-level required: `design_run_id` (pattern `^DW-\d{4}-\d{2}-\d{2}-[a-z0-9-]+$`), `research_data`
  (date), `pipeline_version`, `entries`, `celulas_problematicas`, `fallbacks_pendentes`.
- Per-entry required: id (pattern `^DESIGN_[A-Za-z0-9_-]+$`), cell (formato/hook/copy_id/funnel_stage/
  placement/aspect_ratio object), color_lock (closed dict mirroring candidate), typography (descritor
  visual D-003), visual_anchors, contrast_check, rastreabilidade, **composition** (PRESENT here —
  merged per placement, D7-08), aprovado, manual_fallback.
- composition required keys: layer_priority (array minItems:1), product_position, headline_position;
  optional safe_top_px/safe_bottom_px/safe_left_px/safe_right_px (integer ≥0).

### test_schema_parity.py (NEW — 19 tests)

Recursive parity test walks both schemas and asserts:
- required lists match at every nested object path
- enum sets match
- pattern strings match
- maxLength/minLength ints match
- minimum/maximum numbers match
- const values match
- `additionalProperties: false` preserved at every path
- color_lock has exactly 4 required + 6 optional roles
- self_validation 6 const:true keys correct
- contrast_check minima (4.5) + nivel enum [AA, AAA] + todos_passam const:true
- rastreabilidade.racional minLength == 80
- **No `composition` anywhere in candidate schema** (P0.6/D7-11 regression guard)
- Module docstring contains literal "Does NOT walk" (W-1 scope clarity)
- Smoke: minimal valid candidate validates; rejects extra `composition` field; rejects unknown
  color_lock role; rejects self_validation false.

W-1 docstring guard uses `ast.parse` on the file's source rather than `importlib.import_module` —
makes the test robust against `tests/design/__init__.py` not being importable yet (07-01 owns it).

### test_design_bank_schema.py (NEW — 14 tests)

- Schema self-valid via Draft7Validator.check_schema; uses draft-07.
- Minimal bank validates; missing top-level required (design_run_id) rejected;
  top-level additionalProperties rejected.
- Entry without `cell` rejected; entry with composition merged validates clean.
- Entry id pattern enforced (uppercase prefix); lowercase rejected.
- color_lock missing required role rejected; unknown role rejected.
- `aprovado` is required + has default:false (informational).
- Cross-schema sanity: composition PRESENT in bank entry properties, ABSENT in candidate
  design block (P0.6/D7-11 divergence stable).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocking] Migrated Phase 0–4 baseline tests + fixture + prompt builder for new design_bank schema**
- **Found during:** Task 2 — running `pytest plugins/nanobanana/tests/` after the bank-schema
  upgrade, 26 baseline tests started failing.
- **Issue:** The plan's mandated upgrade of `design_bank.schema.json` from primitive
  Draft 2020-12 stub (color_lock list + typography font-name strings) to full Draft 7
  consolidated shape made the existing fixture `tests/fixtures/design_bank.minimal.yaml`
  invalid against the new schema. Cascade-failed all tests that seed a workspace from
  fixtures (build_prompts → run_tasks → e2e). Also broke
  `test_bank_schemas.py::test_design_bank_schema_*` and
  `test_fixtures.py::test_design_bank_minimal_fixture_passes_schema` which were written
  against the primitive shape.
- **Fix:** Followed Phase 6 D6-04 precedent (commit 299c378 — "Stale-side updates Rule 3 —
  blocking issues caused by schema migration"):
    - Regenerated `tests/fixtures/design_bank.minimal.yaml` to the new Draft 7 consolidated
      shape (preserving DESIGN_001/DESIGN_002 IDs for `context.minimal.yaml` cross-references).
    - Rewrote `test_bank_schemas.py::test_design_bank_schema_*` to use `Draft7Validator` and
      the new shape; added `test_design_bank_schema_rejects_missing_top_level_required` (mirrors
      copy_bank pattern).
    - Switched `test_fixtures.py::test_design_bank_minimal_fixture_passes_schema` to
      `Draft7Validator`.
    - Added back-compat in `lib/prompt_builder.py`: accepts both legacy (color_lock list +
      typography font-name strings) and new (color_lock dict + typography descritor) shapes.
      Renders typography descritor as a deterministic descritor string when new shape detected.
    - Added back-compat in `scripts/run_tasks.py::_expected_for`: when color_lock is a dict,
      extracts the 4 required role values in canonical order; otherwise uses list as-is.
- **Files modified:** `tests/fixtures/design_bank.minimal.yaml`, `tests/test_bank_schemas.py`,
  `tests/test_fixtures.py`, `lib/prompt_builder.py`, `scripts/run_tasks.py`.
- **Commit:** `1ddc841` (single atomic commit per plan instruction).
- **Why this is in scope:** The plan's `must_haves.truths` explicitly mandates the schema
  migration ("design_bank.schema.json migrated from primitive ... to FULL output schema").
  The plan's `<verification>` requires "No regression in full suite". These two requirements
  are reconcilable only by performing the same stale-side migration that Phase 6 did for
  `copy_bank.schema.json`. The blast radius is mechanical and well-bounded; no architectural
  decisions are required. Total stale-side delta: 5 files, ~150 lines.

### Auth Gates

None.

## Self-Check: PASSED

- [x] design_candidate.schema.json exists at references/schemas/ (file present, Draft7Validator.check_schema passes)
- [x] design_bank.schema.json upgraded to Draft 7 (`grep "draft-07"` returns 1)
- [x] tests/design/test_schema_parity.py exists, 455 lines (>= 100), 19 tests pass
- [x] tests/design/test_design_bank_schema.py exists, 263 lines (>= 80), 14 tests pass
- [x] composition NOT in candidate (`grep -c '"composition"'` returns 0)
- [x] composition PRESENT in bank (`grep -c '"composition"'` returns 2)
- [x] layer_priority in bank (`grep -c '"layer_priority"'` returns 2)
- [x] const:true count >= 7 in candidate (returns 7: todos_passam + 6 self_validation hard checks)
- [x] "Does NOT walk" literal in parity test (returns 5)
- [x] Plan tests: 33 passed, 0 failed
- [x] Full baseline suite (excluding 07-01/07-02 in-flight files): 677 passed, 0 regressions
- [x] Single atomic commit `1ddc841`: 9 files changed, 1223 insertions, 55 deletions

## TDD Gate Compliance

This is a Wave 1 schema-first plan (`type: tdd`). Followed RED → GREEN cycle within a
single atomic commit per plan instruction:
- RED phase verified: ran `pytest test_schema_parity.py` before creating design_candidate.schema.json
  → FileNotFoundError (test fails because schema absent). Then ran
  `pytest test_design_bank_schema.py` after the parity test was green but before upgrading the
  bank schema → 7 of 14 failed (schema still primitive). Both RED phases observed and confirmed.
- GREEN phase: created the candidate schema → parity tests went 19/19 green; upgraded the bank
  schema → bank tests went 14/14 green; full plan 33/33 green.
- REFACTOR: not needed for schema work.
- Final commit is `feat(...)` — represents the GREEN phase. Commit message documents the
  RED-then-GREEN sequence in the body (atomic per plan instruction; this matches Phase 6 D6-04
  pattern where RED+GREEN landed together for schema migrations).

## Threat Model Recap

All 4 STRIDE threats from the plan threat register are mitigated:

| Threat ID | Mitigation status |
|-----------|-------------------|
| T-07-03-01 (Tampering — agent emits composition bypassing P0.6) | CLOSED: `additionalProperties:false` on design block + no composition property + parity test forbids 'composition' anywhere in candidate |
| T-07-03-02 (Tampering — schema drift) | CLOSED: test_schema_parity recursive walk asserts every required/enum/pattern/maxLength/minLength/minimum/maximum/const matches |
| T-07-03-03 (Spoofing — unknown color_lock role) | CLOSED: color_lock has additionalProperties:false + 4 required + 6 optional roles enumerated |
| T-07-03-04 (Tampering — future editor extends parity walker to design_bank) | CLOSED: W-1 module docstring contains literal "Does NOT walk" + test_module_docstring_states_scope_explicitly enforces it |

## Handoff to Next Wave

Wave 2/3 plans (`build_design.py`, `validate_design_external.py`, `design-writer.md` agent) can now:
- Validate per-cell `cell_*.yaml` outputs against `references/schemas/design_candidate.schema.json`
  (Draft 7) using `jsonschema.Draft7Validator`.
- Validate consolidated `design_bank.yaml` against `references/schemas/design_bank.schema.json`
  (Draft 7) after merging composition per placement.
- Trust that schema drift between agent-tools and candidate is guarded by the parity regression
  test — any drift fails CI loudly.

The transitional back-compat in `lib/prompt_builder.py` + `scripts/run_tasks.py` keeps Phase 0–4
baseline e2e tests green during the migration window. Phase 8 (orchestration) will retire the
legacy shape entirely once `build_design.py` writes the new shape natively.
