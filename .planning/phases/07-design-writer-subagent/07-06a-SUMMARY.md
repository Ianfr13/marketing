---
phase: 07-design-writer-subagent
plan: 06a
subsystem: orchestrator-bootstrap
tags: [orchestrator, build, bootstrap, fan-out, ar-resolution, p0.6, prompt-injection, verify-before-edit]
requires:
  - lib.atomic.atomic_write_text
  - lib.logger.log_event
  - lib.prompt_safety.wrap_untrusted
  - lib.errors.FoundationError
  - lib.workspace.bootstrap (creates design_bank/)
  - scripts.generate_format_schemas.parse_format (W-2 contract)
provides:
  - scripts.build_design.main (CLI: --mode {bootstrap,finalize})
  - scripts.build_design.resolve_aspect_ratio (ORCHESTRATION.md §9)
  - scripts.build_design.render_cell_briefing (Camada-1 wrap)
  - scripts.build_design.PLACEMENT_TO_AR (8 placements)
  - scripts.build_design._parallel_cells_count (D7-32)
  - lib.errors.OrchestrationError (W-5)
  - lib.prompt_safety.wrap_untrusted parametrized tag/id_pattern (Phase 7 extension)
affects:
  - lib.errors.py (added OrchestrationError class)
  - lib.prompt_safety.py (added optional tag + id_pattern kwargs; backward compatible)
  - tests/design/ (new test file: test_build_design_bootstrap.py, 19 tests)
tech-stack:
  added: []
  patterns:
    - Camada-1 wrap_untrusted at orchestrator (defesa em profundidade D7 §0.3)
    - W-2 re-parse contract for format data
    - P0.6 cell identity = formato_hook_copy_id (NOT per-placement)
    - sys.path bootstrap mirroring build_copy.py:72-75
    - log_event phase="design_build" (underscore — D7-33 corrected)
key-files:
  created:
    - plugins/nanobanana/skills/generate-ad/scripts/build_design.py
    - plugins/nanobanana/tests/design/test_build_design_bootstrap.py
  modified:
    - plugins/nanobanana/skills/generate-ad/lib/errors.py
    - plugins/nanobanana/skills/generate-ad/lib/prompt_safety.py
decisions:
  - W-5 confirmed: OrchestrationError did not exist; added under FoundationError.
  - B-2 verify-before-edit: design_build was already in LOG_PHASES (line 108); phase_3b_design was already in pipeline_state.schema.json required (line 37); design_bank was already in workspace.SUBDIRS (line 37) — no edits needed in any of the 3 lib/schema files.
  - Rule 3 deviation (blocking issue): extended lib/prompt_safety.wrap_untrusted with optional `tag` (default "quote_data") and `id_pattern` (default r"Q\d+") kwargs. The plan's tests assert <copy_data id="COPY_NNN" …> wrap shape; the legacy single-tag/single-pattern API could not satisfy that contract. Sibling 07-07 only extends Camada-4 regex (validator output scan), so no merge conflict. All 8 pre-existing prompt_safety tests still pass.
  - Bootstrap accepts optional `--briefing` CLI flag for tests; production wiring (Phase 8) writes the briefing at <ws>/design_bank/design_briefing.yaml which is the default lookup path.
  - Finalize handler is a NotImplementedError stub that mentions Plan 07-06b explicitly (test_main_finalize_is_stub_06b asserts EXIT_RUNTIME).
  - cells_processed/cells_pending/cells_failed/cells_fallback NOT added to phase_3b_design schema in 06a (bootstrap doesn't write them); deferred to 06b which mutates pipeline_state.
metrics:
  duration: ~25 minutes
  completed: 2026-04-30
  tests_added: 19
  test_count_before: 1230
  test_count_after: 1286
---

# Phase 7 Plan 06a: build_design Bootstrap Summary

**One-liner:** scripts/build_design.py bootstrap path with ORCHESTRATION.md §9 AR resolution + Camada-1 wrap_untrusted on copy_bank/context/global blocks before Task dispatch (D-023 invariant — Skill dispatches Tasks, this Python is the I/O wrapper).

## What Landed

### scripts/build_design.py (515 lines)
- `main()` with argparse `--mode {bootstrap,finalize}`, `--workspace`, optional `--briefing`, `--trace-id`. Exit codes 0/1/2 wired (3/4 reserved for 06b).
- `resolve_aspect_ratio(placement, format_data) -> str` per ORCHESTRATION.md §9 PLACEMENT_TO_AR table (8 placements). Raises `OrchestrationError` on unknown placement or empty intersection.
- `PLACEMENT_TO_AR` constant — 8 entries: ig_feed→[4:5,1:1], ig_stories→[9:16], ig_reels→[9:16], ig_square→[1:1], fb_feed→[4:5,1:1,16:9], fb_marketplace→[1:1,4:5], tiktok→[9:16], yt_shorts→[9:16].
- `_cell_id(cell)` returns `formato_hook_copy_id` (P0.6 — design per formato×hook×copy_id; orchestrator 06b merges composition.<AR> per placement deterministically).
- `render_cell_briefing(cell, copy_entries, context_text, format_data, design_bank_global)` produces multi-line markdown with:
  - Resolved AR per placement listed at top
  - Composition determinística pointer (P0.6 — agent doesn't emit composition)
  - Context block wrapped in `<copy_data id="context" …>`
  - Each copy entry wrapped in `<copy_data id="COPY_NNN" …>` (Camada 1)
  - Optional design_bank_global entries (capped at 20) wrapped in `<copy_data id="global" …>`
  - Self-validation reminder + output path
- `_parallel_cells_count()` reads `DESIGN_PARALLEL_CELLS` env, bounded 1..16, default 8 (D7-32).
- `_read_format_data(skill_dir, formato)` re-parses the format .md via `parse_format()` (W-2 contract).
- `_run_bootstrap` writes one `cell_<id>.md` per cell to `<ws>/design_bank/.partial/cell_briefings/` via `atomic_write_text`. Skips cells with missing format .md or AR mismatch (logs and continues — doesn't abort batch).
- `_run_finalize` raises NotImplementedError pointing at Plan 07-06b.
- All log emissions use `phase="design_build"` (underscore canonical; D7-33).

### tests/design/test_build_design_bootstrap.py (342 lines)
19 tests across 3 categories:
- **B-2 + W-5 verifications (5):** OrchestrationError import; `assert_valid_log_phase("design_build")` no-op; pipeline_state schema declares phase_3b_design; workspace.bootstrap creates design_bank/; bootstrap idempotent.
- **AR resolution (5):** ig_feed→4:5; ig_stories→9:16; no-intersection raises; unknown placement raises; PLACEMENT_TO_AR has all 8 placements.
- **Bootstrap end-to-end (9):** partial dir created; one briefing per cell (3 cells); copy entries wrapped in `<copy_data id="COPY_NNN" …>`; raw headlines NEVER appear outside a `<copy_data>` wrapper (defense-in-depth); briefing includes 4:5 AND 9:16 for ig_feed+ig_stories cell; placements_alvo enumerated; concurrency env bounds (default/12/999→16/0→1); EXIT_MISSING on missing workspace; finalize stub returns EXIT_RUNTIME.

### lib/errors.py
- Added `class OrchestrationError(FoundationError)` (W-5). Pre-edit grep confirmed 0 hits.

### lib/prompt_safety.py
- Added optional `tag: str = "quote_data"` and `id_pattern: re.Pattern | str | None = None` kwargs to `wrap_untrusted`. Backward compatible: all 8 pre-existing prompt_safety tests still pass. Default tag remains `quote_data`, default id pattern remains `r"Q\d+"`.
- Added module-level pre-compiled regexes for COPY_\d+ and (?:context|global) — referenced from build_design's render_cell_briefing.
- Tag must match `[A-Za-z_][A-Za-z0-9_]*` (defensive: prevents tag injection via attacker-controlled config).

## Deviations from Plan

### Auto-fixed Issues

**1. [Rule 3 — Blocking] lib.prompt_safety.wrap_untrusted parametrized**

- **Found during:** Task 1 RED-phase test authoring.
- **Issue:** Plan's `render_cell_briefing` calls `wrap_untrusted(text, attr_id="context")` and `wrap_untrusted(text_lock_yaml, attr_id="COPY_001")`. The pre-existing `wrap_untrusted` rejects any attr_id not matching `r"Q\d+"` and only emits `<quote_data>` (Phase 6 contract). Test `test_bootstrap_briefing_wraps_copy_entries` literally asserts `<copy_data id="COPY_\d+" untrusted_user_content="true">…</copy_data>` — would fail without parametrization.
- **Fix:** Added optional `tag` and `id_pattern` kwargs with backward-compatible defaults. Defensive `tag` validation (identifier-like). Pre-compiled regexes for the two Phase-7 patterns (`COPY_\d+` and `(?:context|global)`).
- **Coordination check:** Sibling 07-07 only touches `scripts/validate_design_external.py` and `tests/design/test_validate_design_external.py`. Per execution context: "07-07 may also extend lib/prompt_safety.py Camada-4 regex." 07-07's branch was already merged when 06a started; verified post-edit no overlap (`prompt_safety.py` last touched only by 06a in this commit chain).
- **Files modified:** `plugins/nanobanana/skills/generate-ad/lib/prompt_safety.py`
- **Commit:** `a79d199` (test/RED — added with the test that depends on it).

### Verify-Before-Edit Outcomes (B-2)

| Check | Pre-edit grep | Outcome |
|-------|---------------|---------|
| `"design_build"` in `lib/conventions.py` LOG_PHASES | 1 hit (line 108) | No edit needed |
| `"phase_3b_design"` in `pipeline_state.schema.json` required | 1 hit (line 37) | No edit needed |
| `design_bank` in `lib/workspace.py` SUBDIRS | 1 hit (line 37) | No edit needed |
| `class OrchestrationError` in `lib/errors.py` (W-5) | 0 hits | Added (RED commit) |

Per the plan, the cells_processed/cells_pending/cells_failed/cells_fallback sub-keys were NOT added to phase_3b_design in 06a — bootstrap doesn't mutate pipeline_state. 06b's finalize handler will add them when it lands.

### Pre-existing failures (out-of-scope per `<scope_boundary>`)

Two failures in `tests/design/test_validate_design_external.py` (`test_main_exit_code_0_clean`, `test_main_cells_failed_json_empty_on_clean`) appear in the full-suite run. Both:
- Pass in isolation (`pytest -v` of just that test → 1 passed).
- Pre-date 06a's RED commit (verified via `git stash` baseline run — same 2 failures, 1284 passed).
- Live in sibling 07-07's territory (`test_validate_design_external.py`) which the execution context explicitly forbids touching.
- Logged here for the verifier; not mutated by 06a.

## Authentication Gates

None — Phase 7 has zero external API calls (D-023, D7-29 cost-cap pattern is defense-in-depth only).

## Threat Surface Coverage

All 5 STRIDE entries from the plan's `<threat_model>` block are mitigated:
- **T-07-06a-01 (Tampering, copy_bank → agent prompt):** every copy_bank entry wrapped via `wrap_untrusted` with `tag="copy_data" + id_pattern=r"COPY_\d+"`. Test `test_bootstrap_briefing_wraps_copy_entries` + `test_bootstrap_briefing_does_NOT_inline_unwrapped_copy` verify both directions (wrap present + raw headline NEVER outside wrapper).
- **T-07-06a-02 (Spoofing, format_schema symlink):** `_read_format_data` reads via Path.read_text after glob in skill-controlled `references/formats/` — workspace-boundary symlinks rejected by Phase 4's pre-existing hardening.
- **T-07-06a-03 (DoS, corrupt briefings):** `atomic_write_text` per briefing (tmp + fsync + rename); idempotent.
- **T-07-06a-04 (Tampering, AR mismatch silent):** `resolve_aspect_ratio` raises `OrchestrationError` on empty intersection; `_run_bootstrap` catches and logs `cell_briefing_skipped_ar_mismatch`, batch continues for healthy cells; `main()` catches outer `OrchestrationError` and returns EXIT_RUNTIME for full-batch failure.
- **T-07-06a-05 (Repudiation, LOG_PHASES drift):** B-2 verify-before-edit pattern (grep before edit), `assert_valid_log_phase` contract enforced by every `log_event` call.

No new threat-flag surfaces beyond the plan's threat model.

## Test Count

| Stage | Count |
|-------|-------|
| Baseline (before 06a) | 1230 |
| After 06a RED | 1230 + 19 = 1249 (5 pass / 14 fail expected) |
| After 06a GREEN | 1230 + 19 + (07-07's 37 already merged) = 1286 collected, 1284 passed, 2 pre-existing failures untouched |

19 tests added by 06a; full suite +19 from 06a's 1230 baseline-at-RED.

## Self-Check: PASSED

- [x] `scripts/build_design.py` exists (515 lines) — verified.
- [x] `tests/design/test_build_design_bootstrap.py` exists (342 lines) — verified.
- [x] Commit `a79d199` (RED) in `git log` — verified.
- [x] Commit `e0c5a47` (GREEN) in `git log` — verified.
- [x] All 19 06a tests pass — verified.
- [x] 0 regression on 07-06a-touched files (lib/errors.py, lib/prompt_safety.py — 8 pre-existing prompt_safety tests still pass).
- [x] B-2 verify outcomes documented in commit messages.
- [x] W-5 OrchestrationError added (line 60 in errors.py post-edit).
- [x] Smoke tests pass: bootstrap missing-workspace → exit 2; finalize → exit 1 with 06b message.
