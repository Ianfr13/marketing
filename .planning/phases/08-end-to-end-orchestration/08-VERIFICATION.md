---
phase: 8
phase_name: end-to-end-orchestration
status: passed
verified_at: 2026-04-30
verifier: orchestrator (autonomous mode)
test_suite: plugins/nanobanana/tests/orchestration
tests_passed: 25
tests_total: 25
regression_suite: plugins/nanobanana/tests/copy plugins/nanobanana/tests/design plugins/nanobanana/tests/orchestration
regression_passed: 964
regression_total: 964
full_suite_passed: 1373
full_suite_total: 1373
roadmap_criteria_total: 6
roadmap_criteria_verified: 6
schema_drift_detected: false
human_verification_needed: false
---

# Phase 8: end-to-end orchestration - Verification

**Goal recap:** The generate-ad skill has deterministic orchestration support for the 8 public subcommands, with precondition checks, DAG/human gates, fallback reporting, resume/status, and external budget preflight for Apify/Gemini/Wavespeed while keeping Anthropic/subagent cost out of plugin accounting.

## Success Criteria Coverage

| # | Criterion | Status | Evidence |
|---|-----------|--------|----------|
| 1 | Calling `/generate-ad copy` before `pesquisar` reports missing prerequisites and offers to run `pesquisar` | PASS | `lib.orchestration.check_preconditions()` maps subcommands and prerequisites; `scripts/orchestrate.py preflight` returns exit 3 + JSON with `missing` and `offers`; covered by `test_copy_without_research_is_blocked_and_offers_pesquisar`. |
| 2 | Phase ordering and human gates are enforced; bypass only via `--skip-review` | PASS | DAG rules enforce research -> briefing -> copy -> design -> validate -> generate; copy/design approval gates check `aprovado_por`; `--skip-review` returns explicit warning; covered by `test_dag_order_and_human_gates_are_enforced`. |
| 3 | Copy cell failures do not block healthy cells; >10% fallback triggers human alert; revoked copy invalidates design | PASS | `fallback_summary()` counts entries vs `fallbacks_pendentes` and flags copy ratio >10%; `revoked_copy_design_invalidations()` maps revoked copy IDs to design entries; covered by E2E fallback and revoked-copy tests. |
| 4 | External budget guard warns at 80%, blocks at 120%, respects `--allow-overrun`, enforces hard cap, and ignores Anthropic/subagent cost | PASS | `evaluate_budget()` and `scripts/external_budget_guard.py` implement warn/block/override/hard-cap/ignored semantics; covered by CLI and E2E budget tests. |
| 5 | `/generate-ad retomar` resumes from last incomplete phase/cell without rerunning completed work | PASS | `resume_target()` scans canonical `pipeline_state.json` phase order and returns the first non-completed phase/subcommand; `scripts/orchestrate.py retomar` prints the target JSON; covered by resume tests. |
| 6 | `/generate-ad status` renders readable phase counts, fallback count, and cost | PASS | `status_table()` builds rows from `pipeline_state.json` plus copy/design fallback artifacts; `scripts/orchestrate.py status` prints a readable table; covered by status tests. |

**Result:** 6/6 ROADMAP success criteria verified.

## Test Evidence

**Phase 8 suite (`tests/orchestration/`):**
```
25 passed
```

**Regression suite (`tests/copy tests/design tests/orchestration`):**
```
964 collected test IDs; full run passed
```

**Full nanobanana suite (`tests/`):**
```
1373 collected test IDs; full run passed
```

**Schema drift gate:**
```
{
  "drift_detected": false,
  "blocking": false,
  "schema_files": [],
  "orms": [],
  "unpushed_orms": [],
  "skipped": false
}
```

## Automated Checks

- `.venv-nanobanana/bin/python -m pytest plugins/nanobanana/tests/orchestration -q --tb=short` -> pass.
- `.venv-nanobanana/bin/python -m pytest plugins/nanobanana/tests/copy plugins/nanobanana/tests/design plugins/nanobanana/tests/orchestration -q --tb=short` -> pass.
- `.venv-nanobanana/bin/python -m pytest plugins/nanobanana/tests -q --tb=short` -> pass.
- `.venv-nanobanana/bin/python -m pytest plugins/nanobanana/tests --collect-only -q` -> 1373 collected test IDs.
- `gsd-sdk query verify.schema-drift 08` -> no drift detected.

## Residual Risk

The orchestration layer now provides deterministic preflight/status/resume/fallback/budget behavior and the skill points to those scripts. The actual production run still depends on the user/agent following `SKILL.md` to invoke the existing phase scripts and subagents. Phase 9 remains responsible for real campaign acceptance with generated PNGs.

## Human Verification

None required for Phase 8 closure. Human approval gates are represented by `aprovado_por` checks and `--skip-review` warnings in automated tests.

## Determination

**Status: passed.** Phase 8 LANDED.

- 6/6 ROADMAP success criteria verified by code + tests.
- 25/25 orchestration tests pass.
- 964/964 copy+design+orchestration regression tests pass.
- 1373/1373 nanobanana tests pass.
- Schema drift gate clean.

**Next:** Mark Phase 8 complete in ROADMAP/STATE/REQUIREMENTS and proceed to Phase 9 (End-to-end validation).

---

_Verified: 2026-04-30 (autonomous mode)_
