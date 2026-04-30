---
phase: 08-end-to-end-orchestration
plan: 02
subsystem: orchestration-cli
tags: [cli, skill-wiring, budget, status, resume]
requirements-completed:
  - REQ-skill-subcommands
  - REQ-cost-tracking
completed: 2026-04-30
---

# Phase 08: End-to-end orchestration - Plan 02 Summary

## Accomplishments

- Added `scripts/orchestrate.py` with `preflight`, `status`, `retomar`, and `fallback-report` commands.
- Added `scripts/external_budget_guard.py` for operator-facing budget preflight, allow-overrun parsing, campaign hard cap enforcement, and Anthropic/subagent ignore semantics.
- Updated `SKILL.md` so subcommand execution references deterministic preflight/status/resume/budget scripts instead of prose-only routing.
- Added CLI tests for JSON output, exit codes, readable status table, resume target, fallback alert, budget block/override, and subagent cost ignore.

## Files Created/Modified

- `plugins/nanobanana/skills/generate-ad/scripts/orchestrate.py`
- `plugins/nanobanana/skills/generate-ad/scripts/external_budget_guard.py`
- `plugins/nanobanana/skills/generate-ad/SKILL.md`
- `plugins/nanobanana/tests/orchestration/test_orchestrate_cli.py`
- `plugins/nanobanana/tests/orchestration/test_external_budget_guard_cli.py`
- `.planning/phases/08-end-to-end-orchestration/08-02-SUMMARY.md`

## Decisions Made

- CLI exit `3` means blocked by prerequisites, gates, fallback threshold, or budget policy; exit `2` means missing/invalid workspace.
- Budget CLI is preflight-only and does not mutate `pipeline_state.json`; mutation stays with `SyncExternalGuard.charge()`.
- `SKILL.md` now instructs the operator/agent to run preflight before subcommands with existing workspaces.

## Verification

- `.venv-nanobanana/bin/python -m pytest plugins/nanobanana/tests/orchestration/test_orchestrate_cli.py plugins/nanobanana/tests/orchestration/test_external_budget_guard_cli.py -q --tb=short` -> 8 passed.
- `.venv-nanobanana/bin/python -m pytest plugins/nanobanana/tests/orchestration -q --tb=short` -> 18 passed.
- `.venv-nanobanana/bin/python plugins/nanobanana/skills/generate-ad/scripts/orchestrate.py --help` -> usage printed.
- `.venv-nanobanana/bin/python plugins/nanobanana/skills/generate-ad/scripts/external_budget_guard.py --help` -> usage printed.

## Next Phase Readiness

Plan 08-03 can now add E2E orchestration regression over the CLI surface and all roadmap criteria.
