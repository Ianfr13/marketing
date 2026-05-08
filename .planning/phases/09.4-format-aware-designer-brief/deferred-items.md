# Deferred Items — Phase 9.4

Plan 09.4-01 ships the deterministic foundation (schema, loader,
{HERO_SCENE} cascade, F121 sample brief). The following items are
deferred to follow-up plans because they require either (a) live LLM
calls and budget approval, (b) coordinated cross-cutting schema changes,
or (c) bulk file rewrites that benefit from operator review.

## Deferred to Plan 09.4-02 — auto-gen 432 designer briefs

- `scripts/generate_designer_briefs.py` — Claude SDK meta-prompt loop.
- Estimated cost: ~$0.50 batch (432 × ~$0.001 each).
- Idempotency strategy: hash format `.md` source + brief schema version.
- Default skip when `human_reviewed: true`; re-gen with `--force`.
- Human review of 10 priority formats: F121, F122, F124, F125, F128,
  F132, F142, F147, F148, F151 (per DESIGNER-ARCHITECTURE.md §3).

## Deferred to Plan 09.4-03 — 432-template `{HERO_SCENE}` migration

- `scripts/migrate_hero_scene_placeholder.py` — regex replace the
  hardcoded "photorealistic hero shot of premium…" block with
  `{HERO_SCENE}` in 432 format `.md` templates.
- Idempotency: detect existing `{HERO_SCENE}` and skip.
- Includes audit test `tests/test_hero_scene_migration.py`.

## Deferred to Plan 09.4-04 — design-writer agent + design_candidate schema

- Schema parity coordination: adding `visual_concept` to
  `references/schemas/design_candidate.schema.json` requires synchronized
  additive change to `references/agent-tools.json#/design_writer/input_schema`,
  plus operator review of the agent tool contract — that's an
  architectural change with parity-test impact.
- design-writer system prompt (`agents/design-writer.md` or similar)
  must inject the brief's `hero_options`, `forbidden`, `examples_to_avoid`
  before generation.
- Tests: `tests/test_designer_agent.py` mocks Claude SDK and verifies
  visual_concept emission.

## Deferred to Phase 9.5 — live smoke verifying the cascade

- 5 formats × 1 hook = 5 PNGs visually distinct (estimated $0.20).
- Will surface any wiring gap between design_bank visual_concept emission
  and the {HERO_SCENE} substitution during real prompt rendering.
