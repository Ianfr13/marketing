---
phase: 06-copy-writer-subagent
plan: 08
subsystem: copy-orchestrator
tags: [orchestrator, build, fan-out, retry, fallback, pipeline-state, prompt-injection]
type: tdd
wave: 3
status: complete

requires:
  - 06-01  # copy-agent.spec.md (canonical contract)
  - 06-02  # agent-tools.json #/copy_writer
  - 06-03  # lib/prompt_safety.wrap_untrusted (Camada 1)
  - 06-04  # references/schemas/copy_candidate.schema.json
  - 06-05  # references/schemas/copy_bank.schema.json
  - 06-06  # validate_copy_external.py + cells_failed.json contract

provides:
  - scripts/build_copy.py — /generate-ad copy '<slug>' orchestrator entry
  - render_cell_briefing — public helper used by Phase 8 wiring + tests
  - consolidate_bank — stable COPY_id assignment sorted by cell_id

affects:
  - pipeline_state.phases.phase_3a_copy (mutated in single transaction)

tech-stack:
  added: []
  patterns:
    - Bootstrap/finalize lifecycle (peer of run_research_agent.py)
    - Per-cell retry counter (D6-30) — file-based atomic write at
      <ws>/copy_bank/.partial/retry_count_<cell_id>.txt
    - Camada 1 wrap (D6-13) — wrap_untrusted applied in Python BEFORE
      Task dispatch, deterministic barrier outside the LLM
    - Stable COPY_id assignment via sorted(cell_paths) iteration order

key-files:
  created:
    - plugins/nanobanana/skills/generate-ad/scripts/build_copy.py
    - plugins/nanobanana/tests/copy/test_build_copy.py
  modified: []

decisions:
  - D6-13: Camada 1 wrap is orquestrador-side, not agente-side
  - D6-25 §6.6: 3-retry fallback path → humano edita YAML direto
  - D6-28: pipeline_state mutation in single transaction
  - D6-30: per-cell retry counters (not global)
  - M-3: validator emits cells_failed.json; finalize bumps only listed cells
  - Caveat #1: phase="copy_build" (underscore) in log_event
  - Pipeline_state schema field adaptation: plan skeleton used cells_processed
    / cells_failed / cells_pending / started_at / completed_at / status="complete"
    but pipeline_state.schema.json $defs.phase enforces additionalProperties:false
    with allowed fields {status enum pending|in_progress|completed|failed,
    started, ended (date-time), cost_usd, n_total, n_done, n_failed,
    n_pending, n_celulas, human_gate_at}. Implementation uses the schema-valid
    field names. Tests assert on n_done / status="completed" / "ended".
  - Re-consolidate after retry bumps: a cell that hits MAX during this
    finalize call needs to land in fallbacks_pendentes immediately so the
    operator review captures the new fallback list (rather than waiting for
    a no-op next finalize).
  - Bootstrap returns EXIT_OK when voz_cliente.yaml absent (logs
    bootstrap_skipped_no_voz) so chain orchestration in /generate-ad doesn't
    hard-fail before the Skill checks for briefings on disk.

metrics:
  duration_min: ~25
  completed_date: 2026-04-30
  tests_added: 20
  tests_total_pre: 564
  tests_total_post: 584
  lines_script: 614
  lines_tests: 684
---

# Phase 6 Plan 08: copy-writer orchestrator (build_copy.py) Summary

**One-liner:** Orchestrator entry for `/generate-ad copy '<slug>'` — bootstrap renders Camada-1-wrapped per-cell briefings; finalize consolidates cell_*.yaml with stable COPY_ids, invokes the external validator, bumps retry counters per the M-3 cells_failed.json contract, and parks 3-retry-stuck cells in fallbacks_pendentes — all behind a single PipelineState.transaction.

## What Was Built

### scripts/build_copy.py (614 lines)

Two-mode CLI orchestrator mirroring the Phase 5 `run_research_agent.py` peer.

**Bootstrap mode** (`--mode bootstrap`):

- Reads `<ws>/research/voz_cliente.yaml`.
- For each matrix cell (passed as `briefing` dict in tests; production source: `briefing-suggestions.yaml` plus Phase 8 wiring), renders a markdown briefing at `<ws>/copy_bank/.partial/cell_briefings/cell_<cell_id>.md`.
- **Camada 1 (D6-13):** every quote text wrapped via `lib.prompt_safety.wrap_untrusted(text, attr_id=...)` BEFORE embedding into the briefing. Quote IDs malformed for the `Q\d+` shape are coerced to `Q0` rather than crashing the bootstrap.
- Cell briefing references `copy-agent.spec.md` §6 self-validation protocol so the agent honors the 10 checks before emitting candidates.
- Logs `cell_briefing_written` per cell + `bootstrap_complete` summary; returns `EXIT_OK` (or `EXIT_OK` with `bootstrap_skipped_no_voz` event when voz isn't ready yet — chain-friendly).

**Finalize mode** (`--mode finalize`):

1. Globs `<ws>/copy_bank/cell_*.yaml`, consolidates into `<ws>/copy_bank.yaml` via `atomic_write_text(yaml.safe_dump(..., sort_keys=False))`.
2. Stable COPY_id assignment: cell paths sorted lexicographically; candidates within each cell processed in document order. Re-running on the same input produces identical IDs. Agent's `id_provisorio` is discarded (T-06-08-02 mitigation).
3. Invokes `validator_runner(ws)` (default: subprocess to `validate_copy_external.py`; tests inject `lambda ws: 0|3`). The validator writes `<ws>/copy_bank/.partial/cells_failed.json` listing cell_ids with fail-severity issues.
4. **M-3 (LOAD-BEARING):** `_resolve_cells_failed` reads `cells_failed.json` and bumps per-cell retry counters ONLY for the listed cells. Defensive fallbacks:
   - File missing → log `cells_failed_json_missing` + bump all cells on disk.
   - Corrupt JSON → log `cells_failed_json_corrupt` + bump all cells on disk.
   - Top-level not list → log `cells_failed_json_corrupt` with reason + bump all cells.
5. Cells with `retry_count >= MAX_RETRIES_PER_CELL (3)` AND zero candidates land in `copy_bank.fallbacks_pendentes[]` (D6-25 §6.6). The bank is re-consolidated after retry bumps so the freshly-parked cells appear in this finalize call's output (not deferred to next).
6. Mutates `pipeline_state.phases.phase_3a_copy` in a single `PipelineState.transaction(ws, holder_label="copy-orchestrator")` — flock + atomic write + schema validation. Fields adapted to the on-disk schema:
   - `status`: `"completed"` on validator pass, `"failed"` otherwise (enum-conformant)
   - `n_done`: number of consolidated entries
   - `n_pending`: `len(fallbacks_pendentes)`
   - `n_failed`: `len(cells_failed) + len(cells_fallback)`
   - `started`/`ended`: ISO timestamps via `lib.conventions.now_iso`
7. Returns:
   - `EXIT_OK (0)` — validator passed
   - `EXIT_RETRY (4)` — validator failed, no cells stuck at MAX → Skill re-dispatches Task only for cells in `cells_failed[]`
   - `EXIT_FAIL (3)` — at least one cell hit MAX → humano edita YAML direto via `fallbacks_pendentes`
   - `EXIT_RUNTIME (1)` / `EXIT_MISSING (2)` per Phase-5 convention

**Caveat #1 honored:** every `log_event` call uses `phase="copy_build"` (underscore). The on-disk filename `copy-build.jsonl` is generated automatically by `lib.logger._phase_filename` (`_` → `-`). Grep confirms 0 occurrences of `phase="copy-build"` in the script.

### tests/copy/test_build_copy.py (684 lines, 20 tests)

Mirrors `tests/research/test_run_research_agent.py` structure.

**Coverage map:**

| Test | What it locks |
|------|---------------|
| 1. `test_bootstrap_creates_partial_dir` | `<ws>/copy_bank/.partial/cell_briefings/` dir created |
| 2. `test_bootstrap_writes_one_briefing_per_cell` | 3 cells → 3 cell_<id>.md files |
| 3. `test_bootstrap_briefing_wraps_quotes` | Every quote inside `<quote_data id="Q\d+" untrusted_user_content="true">…</quote_data>` (Camada 1) |
| 4. `test_bootstrap_briefing_does_NOT_inline_unwrapped_quotes` | Quote text NEVER appears standalone — always inside the wrapper |
| 5. `test_bootstrap_atomic_write` | `atomic_write_text` is the only write path |
| 6. `test_finalize_consolidates_cells` | 2 cells × 2 candidates → 4 entries in copy_bank.yaml |
| 7. `test_finalize_assigns_stable_copy_ids` | Re-running produces identical COPY_ids; first ID is COPY_001 |
| 8. `test_finalize_invokes_validator` | `validator_runner` called exactly once with workspace |
| **9. `test_finalize_validator_fail_bumps_only_failed_cells`** | **M-3 LOAD-BEARING — only listed cells bumped, healthy cells untouched** |
| **9a. `test_finalize_validator_fail_no_cells_json_falls_back_to_all`** | **M-3 fallback — missing JSON logs `cells_failed_json_missing`, bumps all** |
| **9b. `test_finalize_validator_fail_corrupt_cells_json_falls_back`** | **M-3 fallback — corrupt JSON logs `cells_failed_json_corrupt`, bumps all** |
| 10. `test_finalize_after_3_retries_marks_fallback` | MAX_RETRIES → cell A in fallbacks_pendentes; cell B (clean) NOT |
| 11. `test_finalize_pipeline_state_mutation` | `phase_3a_copy.{status="completed", n_done=2, ended}` populated |
| 12a-d. `test_main_exit_code_*` | All 5 exit codes (missing/clean/retry/fail) |
| 13. `test_celulas_problematicas_propagated` | `celula_problematica` field threads through to consolidated bank |
| 14. `test_finalize_log_event_phase_underscore` | Caveat #1 — phase="copy_build" never "copy-build" |
| 15. `test_bootstrap_briefing_includes_self_validation_protocol` | Briefing instructs agent on §6 protocol |

## Verification

- `pytest tests/copy/test_build_copy.py -x -v` → 20/20 pass
- Full suite `pytest` → 584/584 pass (no regressions; pre-plan baseline 564)
- `grep -c "wrap_untrusted" build_copy.py` → 5 (≥1)
- `grep -c 'phase="copy_build"' build_copy.py` → 10 (≥2)
- `grep -c 'phase="copy-build"' build_copy.py` → 0 (Caveat #1)
- `grep -c "PipelineState.transaction" build_copy.py` → 2 (≥1)
- `grep -c "EXIT_" build_copy.py` → 23 (≥5 constants × multiple uses)
- Smoke: `python build_copy.py --mode bootstrap --workspace /tmp/nonexistent` → exit 2 ✓

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 - Blocker] Pipeline_state schema field name mismatch**

- **Found during:** Task 2 (implementation)
- **Issue:** Plan skeleton used `phase["status"] = "complete"` and field names `cells_processed`, `cells_pending`, `cells_failed`, `started_at`, `completed_at`. Real `pipeline_state.schema.json` `$defs.phase` enforces `additionalProperties: false` with allowed fields `{status (enum pending|in_progress|completed|failed), started, ended (date-time), cost_usd, n_total, n_done, n_failed, n_pending, n_celulas, human_gate_at}`. Plan's names would fail schema validation in `_validate_or_raise` → `transaction()` would crash, masking validator outcome.
- **Fix:** Adapted to schema-valid names: `status="completed"`, `n_done`, `n_failed`, `n_pending`, `started`, `ended`. Tests updated to assert on the schema-valid names.
- **Files:** `plugins/nanobanana/skills/generate-ad/scripts/build_copy.py`, `plugins/nanobanana/tests/copy/test_build_copy.py`
- **Commit:** 75bc5a2

**2. [Rule 2 - Critical correctness] PipelineState.transaction() is a classmethod, not instance method**

- **Found during:** Task 2 (reading lib/pipeline_state.py)
- **Issue:** Plan skeleton called `PipelineState(ws).transaction()`. The real API is `PipelineState.transaction(workspace, holder_label="...")` — classmethod attached at module load. Instance constructor takes `(workspace, data)`.
- **Fix:** Use `PipelineState.transaction(ws, holder_label="copy-orchestrator")` directly.
- **Commit:** 75bc5a2

**3. [Rule 2 - Correctness] Re-consolidate after retry bumps**

- **Found during:** Task 2 (designing the fallback path)
- **Issue:** Without re-consolidation, cells that hit MAX_RETRIES during the current finalize call would not appear in `fallbacks_pendentes` until the next finalize ran (because `consolidate_bank` reads `_read_retry` BEFORE the bump happens this call). Test 10 relies on the cell appearing in `fallbacks_pendentes` immediately.
- **Fix:** Run `consolidate_bank` a second time after the retry-bump loop, then atomic_write the bank again. Cost: one extra YAML parse + write per failed-cell finalize call. Acceptable given the scale (≤130 cells per campaign).
- **Commit:** 75bc5a2

**4. [Rule 2 - Robustness] Coerce malformed quote attr_id to Q0**

- **Found during:** Task 2 (implementing render_cell_briefing)
- **Issue:** `wrap_untrusted` raises `ValueError` if `attr_id` doesn't match `Q\d+`. A single malformed quote ID in voz_cliente.yaml would crash bootstrap.
- **Fix:** `_coerce_attr_id` helper returns `Q0` for malformed IDs. The quote text is still wrapped (preserving D6-17 "confine, don't censure") and the agent still sees it; the QID just defaults to `Q0` for the wrapper attribute.
- **Commit:** 75bc5a2

**5. [Rule 2 - Chain-friendliness] Bootstrap returns EXIT_OK when voz_cliente.yaml absent**

- **Found during:** Task 2 (designing bootstrap entry)
- **Issue:** Plan skeleton returned `EXIT_MISSING` if voz_cliente.yaml absent. But the Skill's chain orchestration runs `pesquisar` → `copy bootstrap` → Task dispatch; if voz isn't ready the chain should soft-skip rather than abort.
- **Fix:** Log `bootstrap_skipped_no_voz` and return `EXIT_OK`. Skill checks for actual cell briefings on disk after the call to know whether dispatch should proceed. (Test 12a `test_main_exit_code_missing_workspace` still asserts EXIT_MISSING for genuinely missing workspace.)
- **Commit:** 75bc5a2

### Auth Gates / User Action

None.

## Threat Flags

None — file/network surface is unchanged from the plan's threat model. The Camada 1 wrap (T-06-08-01 mitigation) is implemented exactly as specified; per-cell retry counters use atomic_write_text (T-06-08-04 mitigation); pipeline_state mutation goes through `transaction()` (T-06-08-03 mitigation); MAX_RETRIES_PER_CELL=3 is the DoS cap (T-06-08-05 mitigation); stable COPY_id discards agent's `id_provisorio` (T-06-08-02 mitigation).

## Known Stubs

None. Bootstrap mode reads briefing-suggestions.yaml when present (returns `{"cells": []}` empty fallback when absent). Production wiring of the matrix expansion (briefing-suggestions.yaml → `cells[]`) is Phase 8 scope per ROADMAP. Empty fallback is intentional and documented.

## TDD Gate Compliance

- ✓ RED commit: `9b0dbcb test(06-08): RED — failing tests for build_copy orchestrator` (20 tests, all fail with ImportError on build_copy module)
- ✓ GREEN commit: `75bc5a2 feat(06-08): GREEN — implement build_copy orchestrator` (all 20 tests pass)
- No REFACTOR commit needed — implementation passed first run.

## Self-Check: PASSED

- `plugins/nanobanana/skills/generate-ad/scripts/build_copy.py` — FOUND
- `plugins/nanobanana/tests/copy/test_build_copy.py` — FOUND
- Commit `9b0dbcb` (RED) — FOUND
- Commit `75bc5a2` (GREEN) — FOUND
