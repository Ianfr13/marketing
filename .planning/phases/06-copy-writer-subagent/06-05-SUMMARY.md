---
phase: 06-copy-writer-subagent
plan: 05
subsystem: copy-writer / schemas
tags: [schema, json-schema, draft-7, parity, regression-guard, tdd]
requires:
  - agent-tools.json#/copy_writer (existing — Draft 2020-12 LLM contract)
  - tests/research/test_research_schemas.py (recursive-walk idiom)
  - tests/research/conftest.py (jsonschema patterns)
provides:
  - references/schemas/copy_candidate.schema.json (Draft 7 mirror — load-bearing for Wave 2)
  - references/schemas/copy_bank.schema.json (Draft 7 consolidated bank)
  - tests/copy/test_schema_parity.py (drift regression guard, 14 tests)
  - tests/copy/test_copy_bank_schema.py (bank accept/reject tests, 13 tests)
affects:
  - lib/prompt_builder.py (text_lock.cta -> cta_button transition)
  - scripts/run_tasks.py (text_lock.cta -> cta_button transition)
  - tests/fixtures/copy_bank.minimal.yaml (regenerated to new shape)
  - tests/test_bank_schemas.py (rewritten to Draft 7 + new shape)
  - tests/test_fixtures.py (Draft7Validator)
  - references/agent-tools.json (M-2: added const to score_aderencia.modelo)
tech-stack:
  added: []
  patterns:
    - recursive-walk schema parity (test_research_schemas style)
    - Draft 7 self-validation via jsonschema.Draft7Validator.check_schema
    - if/then conditional schema (D6-25 spec §6.6 manual_fallback bypass)
key-files:
  created:
    - plugins/nanobanana/skills/generate-ad/references/schemas/copy_candidate.schema.json
    - plugins/nanobanana/tests/copy/test_schema_parity.py
    - plugins/nanobanana/tests/copy/test_copy_bank_schema.py
  modified:
    - plugins/nanobanana/skills/generate-ad/references/agent-tools.json
    - plugins/nanobanana/skills/generate-ad/references/schemas/copy_bank.schema.json
    - plugins/nanobanana/skills/generate-ad/lib/prompt_builder.py
    - plugins/nanobanana/skills/generate-ad/scripts/run_tasks.py
    - plugins/nanobanana/tests/fixtures/copy_bank.minimal.yaml
    - plugins/nanobanana/tests/test_bank_schemas.py
    - plugins/nanobanana/tests/test_fixtures.py
decisions:
  - D6-04 confirmed: copy_candidate.schema.json is Draft 7; agent-tools.json stays Draft 2020-12
  - D6-06 enforced: parity test is recursive and load-bearing — every required/enum/pattern/maxLength/minLength matches at every nested object path
  - D6-11 corrected: score_aderencia.modelo enforced as const "gemini-embedding-004" on BOTH sides (M-2 prereq edit to agent-tools.json was load-bearing for parity)
  - D6-25 §6.6: copy_bank uses if/then schema so manual_fallback=true bypasses the rastreabilidade vocabulario_in/quotes_inspiradoras anyOf
metrics:
  duration_minutes: ~15
  tasks_completed: 2/2
  tests_added: 27
  full_suite_passing: 491
  completed: 2026-04-30
---

# Phase 6 Plan 5: copy_candidate + copy_bank schemas (Draft 7) Summary

Schema layer that gates Wave 2/3 of Phase 6: Draft 7 mirror of the LLM
contract for per-candidate validation, plus a migrated + expanded
consolidated-bank schema, plus a load-bearing recursive parity test that
catches drift between the two schemas.

## What Was Built

**`copy_candidate.schema.json` (Draft 7).** 1:1 mirror of
`agent-tools.json#/copy_writer/input_schema/properties/candidates/items`,
downgraded to Draft 7 so the Python `jsonschema` lib can validate cell
output without dragging in the full Draft 2020-12 keyword surface
(Anthropic Tool Use uses 2020-12 by contract; we keep the duplication
intentional per D6-06).

**`copy_bank.schema.json` (Draft 7, expanded).** Replaces the 35-line
2020-12 stub. Top-level required keys: `copy_run_id`, `research_data`,
`pipeline_version`, `entries`, `celulas_problematicas`,
`fallbacks_pendentes`. Each entry mirrors the candidate shape (cell as
nested object with persona/hook/framework/formato_familia/
funnel_stage/placement, text_lock, rastreabilidade, score_aderencia,
confianca) and adds the bank-only fields `aprovado:bool` and
`manual_fallback:bool`. An `if/then` block makes the rastreabilidade
`anyOf` (≥1 vocabulario_in OR ≥1 quotes_inspiradoras) conditional on
`manual_fallback=false` — humanos editando direto via fallback path
(spec §6.6) bypassam o anyOf.

**`test_schema_parity.py` (14 tests).** Recursive walk over both schema
trees indexed by JSON path. At every nested object path it asserts
identical:
- `required` lists
- `enum` sets
- `pattern` strings
- `maxLength` ints
- `minLength` ints
- `additionalProperties: false` everywhere agent-tools has it.

Plus a smoke test that a minimal candidate validates and 3 reject paths
(wrong modelo, missing required, extra property, false self_validation).

**`test_copy_bank_schema.py` (13 tests).** Self-validity, all 6
required top-level keys, entry-level required fields, id pattern,
manual_fallback bypass behaviour (positive + negative), nested arrays
shape (celulas_problematicas + fallbacks_pendentes).

## How It Works

The parity test is the only protection against drift between the LLM
contract (`agent-tools.json` Draft 2020-12) and the Python validator
(`copy_candidate.schema.json` Draft 7). When the contract changes (new
field, new enum value, tighter maxLength), the parity test fails loud
with a per-path diff. The plan instructs: never loosen the parity
test — always fix the stale side. M-2 demonstrated this pattern:
`agent-tools.json` was the stale side (no `const` on
`score_aderencia.modelo`); we added the const there before mirroring,
not after.

`build_copy.py` (Wave 2/3) will load `copy_candidate.schema.json` once
at boot and validate every emitted `cell_*.yaml` from the subagent
before consolidation. `validate_copy_external.py` will load
`copy_bank.schema.json` and re-check the consolidated bank as the
honesty barrier.

## Tests Added

| Suite | Tests | Notes |
|-------|-------|-------|
| `tests/copy/test_schema_parity.py` | 14 | Self-valid + recursive walk × 6 keyword classes + Caveat #6 const + 4 smoke fixtures |
| `tests/copy/test_copy_bank_schema.py` | 13 | Self-valid + top-level required + 9 entry shape paths + 2 nested-array shape paths |
| **Total** | **27** | All pass; full suite 491 (464 baseline + 27) |

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 — Blocking] Stale-side fixes for copy_bank schema migration**

- **Found during:** Task 2 (after rewriting copy_bank.schema.json to Draft 7 + new shape)
- **Issue:** Pre-existing tests/fixtures/scripts referenced the old 35-line stub shape (`cell` as string, `placement` field, `text_lock.cta`/`subheadline`, no `copy_run_id`/etc). After my schema rewrite, 23 tests in the wider suite started failing.
- **Why this is in scope:** The plan explicitly says "Don't keep the current minimal entries[].text_lock shape — the consolidated bank needs copy_run_id, research_data, pipeline_version, celulas_problematicas, fallbacks_pendentes, full cell echo per entry. Migration touches an existing file" (PATTERNS Caveat #3). The plan also says "fix the stale side, do NOT loosen the parity test." Stale consumers of the migrated schema are the stale side.
- **Fix:**
  - `tests/fixtures/copy_bank.minimal.yaml` regenerated with new shape (cell as object, cta_button, rastreabilidade, score_aderencia, manual_fallback)
  - `tests/test_bank_schemas.py` rewritten: Draft 7 validator, new minimal shape, replaced `text_lock_headline` reject test with `top_level_required` reject test
  - `tests/test_fixtures.py` switched to `Draft7Validator`
  - `lib/prompt_builder.py` + `scripts/run_tasks.py` accept both `text_lock.cta` (legacy) and `text_lock.cta_button` (D6-04 spec) during the transition. `subheadline` similarly mapped to `sub_headline`. This avoids a wider rename of every test fixture in one shot.
- **Files modified:** `lib/prompt_builder.py`, `scripts/run_tasks.py`, `tests/fixtures/copy_bank.minimal.yaml`, `tests/test_bank_schemas.py`, `tests/test_fixtures.py`
- **Commit:** `299c378`

### Authentication Gates

None. Plan was fully autonomous.

## Commits

| Commit | Type | Subject |
|--------|------|---------|
| `243f661` | fix | M-2 add const gemini-embedding-004 to copy_writer score_aderencia.modelo (Step 1a prerequisite) |
| `a6cede9` | test | RED — failing schema parity test |
| `cfe3a66` | feat | GREEN — copy_candidate.schema.json Draft 7 mirror |
| `17eb719` | test | RED — failing copy_bank consolidated schema tests |
| `299c378` | feat | GREEN — migrate copy_bank.schema.json to Draft 7 + expand + stale-side fixes |

5 commits, RED→GREEN cycle preserved for both tasks.

## TDD Gate Compliance

Plan-level type was `tdd`. Both tasks followed RED→GREEN:

- Task 1: `a6cede9` (RED) → `cfe3a66` (GREEN) ✓
- Task 2: `17eb719` (RED) → `299c378` (GREEN) ✓

No REFACTOR commit — schemas are declarative; no cleanup needed beyond
the GREEN content.

## Verification

- `pytest plugins/nanobanana/tests/copy/test_schema_parity.py plugins/nanobanana/tests/copy/test_copy_bank_schema.py -x` → 27 passed
- `grep -l "draft-07" plugins/nanobanana/skills/generate-ad/references/schemas/copy_*.schema.json` → both files
- `grep -c '"const": "gemini-embedding-004"' plugins/nanobanana/skills/generate-ad/references/schemas/copy_candidate.schema.json` → 1
- `grep -c "celulas_problematicas\|fallbacks_pendentes\|manual_fallback" plugins/nanobanana/skills/generate-ad/references/schemas/copy_bank.schema.json` → 10
- Full suite: 491 passed (no regression).

## Self-Check: PASSED

All listed artifacts exist:
- `/root/projects/marketing/plugins/nanobanana/skills/generate-ad/references/schemas/copy_candidate.schema.json` ✓
- `/root/projects/marketing/plugins/nanobanana/skills/generate-ad/references/schemas/copy_bank.schema.json` (Draft 7) ✓
- `/root/projects/marketing/plugins/nanobanana/tests/copy/test_schema_parity.py` ✓
- `/root/projects/marketing/plugins/nanobanana/tests/copy/test_copy_bank_schema.py` ✓

All 5 commits present in `git log`:
- 243f661, a6cede9, cfe3a66, 17eb719, 299c378 — verified with `git log --oneline | grep 06-05`.
