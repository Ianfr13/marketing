---
phase: 08-end-to-end-orchestration
status: ready_for_planning
created: 2026-04-30
autonomous: true
requirements:
  - REQ-skill-subcommands
  - REQ-orchestration-DAG
  - REQ-orchestration-fallback
  - REQ-cost-tracking
---

# Phase 08 Context - End-to-end orchestration

## Goal

Wire the existing Phase 5, 6, and 7 building blocks into a deterministic orchestration layer that the `/generate-ad` skill can use for preconditions, human gates, resume/status, fallback reporting, and external budget checks.

## Current Codebase Facts

- `SKILL.md` already documents the 8 subcommands, but the routing logic is prose-only.
- Existing phase scripts are independent: `run_research_agent.py`, `build_copy.py`, `build_design.py`, `validate_*`, `render_*`, `build_prompts.py`, `build_tasks.py`, `run_tasks.py`, `validate_image.py`.
- `lib.workspace.bootstrap()` creates a valid workspace and canonical `pipeline_state.json`.
- `lib.pipeline_state.PipelineState` is the only safe mutation path for state and already enforces checksum/schema/flock.
- `lib.external_guard.SyncExternalGuard` already charges API cost, logs 80% warnings, and blocks hard caps, but there is no operator-facing budget preflight/override parser.
- Phase 6 and 7 retry paths write per-cell retry counters and fallback artifacts, but there is no cross-phase fallback summary or design invalidation when a copy is revoked.

## Locked Decisions

- Add a small orchestration core instead of embedding precondition logic in `SKILL.md` prose. The skill should call the core/CLI for deterministic answers.
- Keep subagent invocation out of the orchestration core. Phase 8 validates routing and state gates; actual Task calls remain in the skill workflow and existing phase scripts.
- Treat `--skip-review` as an explicit bypass only for copy/design human gates. It must surface in CLI output/logging.
- Treat `--allow-overrun=<provider>:<usd>` as an explicit budget preflight override that may raise the provider block threshold up to the absolute campaign hard cap, never above it.
- Use current pipeline schema phase keys: `phase_1_research`, `phase_2_briefing`, `phase_3_matriz`, `phase_3a_copy`, `phase_3b_design`, `phase_4_validate`, `phase_5_generate`.

## Implementation Shape

- `lib/orchestration.py`: pure helpers for subcommand preconditions, status table data, resume target, fallback summary, revoked copy/design invalidation, and budget evaluation.
- `scripts/orchestrate.py`: CLI wrapper for `preflight`, `status`, `retomar`, `fallback-report`, and `budget-check`.
- `scripts/external_budget_guard.py`: thin CLI focused on budget preflight semantics and compatibility with the existing guard.
- Tests live under `plugins/nanobanana/tests/orchestration/` to avoid coupling with design/copy unit tests.

## Verification Strategy

- Unit tests cover each pure helper with fixture workspaces.
- CLI tests run through `main(argv)` directly; no network or real subagents.
- E2E orchestration test builds a workspace state across research/copy/design/validate/generate phases and checks precondition blocking, review bypass, resume target, status table, fallback threshold, and budget override behavior.
