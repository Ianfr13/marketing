# Synthesis Summary

Generated: 2026-04-29
Mode: new (net-new bootstrap)
Source: 11 classified planning documents from `.planning/intel/classifications/`

---

## Document inventory

| Type | Count | Sources |
|------|-------|---------|
| ADR  | 0     | (none) |
| SPEC | 9     | DESIGN.md, ORCHESTRATION.md, copy-agent.spec.md, design-agent.spec.md, research-agent.spec.md, foundation plan, foundation-remediation plan, pipeline-deterministic plan, pipeline-hardening plan |
| PRD  | 0     | (none) |
| DOC  | 2     | SKILL.md, lib/README.md |

All 11 had `confidence: high` and `manifest_override: true`. No `UNKNOWN`-low classifications.

## Architectural target (precedence 0–1)

The seven design contracts in `plugins/nanobanana/skills/generate-ad/`:
- DESIGN.md — overall architecture, decisions log, fix tracking
- ORCHESTRATION.md — DAG, per-phase contracts, SLAs, retry/fallback, trace_id, pipeline_state lifecycle
- 3 agent specs — system prompts for voice-researcher, copy-writer, design-writer
- SKILL.md — operator-facing subcommand surface
- lib/README.md — Foundation developer guide

The four implementation plans in `docs/superpowers/plans/`:
- 2026-04-25 Foundation — `lib/` primitives + pipeline_state schema (90 tests baseline)
- 2026-04-26 Foundation Remediation — 19 critical+important fixes from multi-LLM review (~117 tests)
- 2026-04-26 Pipeline Deterministic — build_prompts → build_tasks → run_tasks → validate (~160 tests)
- 2026-04-26 Pipeline Hardening — atomic writes, schema strictness, path traversal (~166+ tests)

## Synthesized intel files

| File | Entries | Notes |
|------|---------|-------|
| `intel/decisions.md` | **50 decisions** (D-001 to D-050) | All sourced from SPEC §0/§N decisions tables; no formal ADRs in corpus |
| `intel/requirements.md` | **22 requirements** | REQ-skill-subcommands, REQ-research-agent, REQ-copy-agent, REQ-design-agent, REQ-context-schema, REQ-deterministic-{build_prompts,build_tasks,run_tasks}, REQ-image-validation, REQ-foundation-{pipeline_state,conventions,logger,external_guard,metrics}, REQ-orchestration-{DAG,fallback,prompt-injection,trace_id}, REQ-cost-tracking, REQ-secrets-management, REQ-fixtures-and-providers, REQ-tdd-coverage |
| `intel/constraints.md` | **22 constraints** | Tech stack, budgets, SLAs, schemas, hook×placement matrix, AR canonical, compliance blacklist, atomic-write protocol, flock protocol, TDD baselines, conventional commits |
| `intel/context.md` | DOC-sourced narrative | Origin, workflow, workspace layout, plugin layout, implementation order, status, lib API, debt list, cost model history, frameworks, audit history, pivot impact, recovery patterns |

## Conflicts

| Bucket | Count | Disposition |
|--------|-------|-------------|
| BLOCKERS | 0 | No LOCKED-vs-LOCKED, no UNKNOWN-low, no decision-cycle |
| WARNINGS | 3 | C20 strict-vs-opt-in (D-014); NLP Gemini-vs-local (D-009); cost projection contingency (D-050) |
| INFO (auto-resolved) | 4 | B5→P1.2 supersession; per-placement→P0.6; B8↔D-023 partial pivot; doc-level cross-ref cycle (cosmetic) |

Full report at `/root/projects/marketing/.planning/INGEST-CONFLICTS.md`.

## Status

**STATUS: AWAITING USER** — three policy questions in INGEST-CONFLICTS.md must be confirmed
before routing to gsd-roadmapper:
1. C20 evidence-link verification: strict-always or opt-in flag?
2. Phase 0 NLP: Gemini-only or local sentence-transformers default?
3. Cost baseline: ORCHESTRATION.md §3 figures (un-cached) or commit to playbook.md authorship?

After confirmation, the synthesized intel is sufficient for roadmapping a single milestone with
phases roughly:
- Foundation (done) → Foundation Remediation (done) → Deterministic Pipeline (done) →
  Pipeline Hardening (done) → Schemas/validate_spec (item 1–2 §12) →
  copy-writer subagent (items 7–8) → design-writer subagent (items 9–10) →
  voice-researcher subagent + research scripts (items 11–13) →
  Infisical APIFY_TOKEN promotion (item 14) → C13–C22 with severity (item 15) →
  E2E validation campaign (ômega-3 — D-048).

## How to consume

- gsd-roadmapper reads this SYNTHESIS.md as entry point
- Then reads decisions.md / requirements.md / constraints.md / context.md as needed
- Cross-references back to source docs via the `source:` field on every entry
- INGEST-CONFLICTS.md is the gate — do not produce a roadmap that contradicts a BLOCKER, and
  flag a `(pending operator)` note next to any plan element that depends on a WARNING
