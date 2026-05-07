---
gsd_state_version: 1.0
milestone: v1.0
milestone_name: milestone
status: planning
stopped_at: Phase 8.1 plan 02 LANDED — scripts/validate_spec.py (Draft 2020-12 schema + C1–C22 rule layer + severity overlay + --verify-evidence opt-in for C20 per D-014). 15 new TDD tests; full nanobanana suite 1427 passed (1412 baseline + 15). Next: 08.1-03 (scripts/iniciar.py CLI), 08.1-04 (orchestration.SUBCOMMANDS expansion).
last_updated: "2026-05-07T14:26:18.000Z"
last_activity: 2026-05-07
progress:
  total_phases: 13
  completed_phases: 5
  total_plans: 44
  completed_plans: 41
  percent: 93
---

# Project State

## Project Reference

See: .planning/PROJECT.md (updated 2026-04-29)

**Core value:** Tirar a criatividade do caminho crítico — humano revisa só a spec; prompts mecânicos; tasks granulares; validação de imagem por regra (OCR/histograma/AR).
**Current focus:** Phase 9 (end-to-end validation) is ready to plan after Phase 8 landed.

## Current Position

Phase: 8.1 of 9 (iniciar subcommand + context.md schema)
Plan: 08.1-02 LANDED → 08.1-03 next (scripts/iniciar.py CLI)
Status: In progress (2 of 4 plans landed in 08.1)
Last activity: 2026-05-07

Progress: [█████████░] 93% (8.5 of 9 phases landed)

## Performance Metrics

**Velocity:**

- Total plans completed: 33 (under this roadmap)
- Average duration: —
- Total execution time: —

**By Phase:**

| Phase | Plans | Total | Avg/Plan |
|-------|-------|-------|----------|
| 1–4 | landed pre-roadmap | — | — |
| 5 | 9 | ~6h cumulative | ~40min/plan |
| 07 | 11 | - | - |
| 08 | 3 | - | - |
| 08 | 3 | - | - |

**Recent Trend:**

- Last 5 plans: —
- Trend: New roadmap, no data yet

*Updated after each plan completion*

## Accumulated Context

### Decisions

Full decision log in PROJECT.md (50 decisions D-001..D-050).
Recent operator-locked decisions affecting current work:

- D-009 (Phase 5): Phase 0 NLP é 100% Gemini (embedding-004 + sentiment) — operator-confirmed 2026-04-29
- D-014 (Phase 4/5): C20 evidence-link verification é OPT-IN via `--verify-evidence` (default off em dev, on em prod) — operator-overruled vs strict-always
- D-023 (all phases): Plugin Claude Code, NÃO Anthropic API standalone — Anthropic absorvido pelo Pro/Max
- D-026 (Phase 7): design-writer 500 → 130 invocações (uma por formato × hook × copy_id, não por placement)
- D-050 (cost): Cost baseline para planning = ORCHESTRATION.md §3 ($66 copy / $150 design / $241 total); reduções via cache medidas pós-implementação
- [Phase ?]: BL-02 fechado: cost Apify derivado server-side de RATE_USD_PER_UNIT × len(items) — Bypass do hard cap por actor mock/comprometido foi eliminado; actor reply é advisory-only
- [Phase 5.1-03]: WIRING_GAP-1 fechado — `_on_validator_pass` marca `phase_1_research.status = "completed"` no topo (cobre todos os early-returns de cache_skip_*) via `PipelineState.transaction(holder_label="research-orchestrator")`; `_on_validator_fail` marca `"failed"` apenas no branch retry-exhausted. EXIT_RETRY mantém status intocado.
- [Phase 5.1-03]: WIRING_GAP-7 (slice research) fechado — `--trace-id` default deriva de `pipeline_state.trace_id_root` com sufixo `-research`; fallback para literal legado `"research-orchestrator"` quando pipeline_state.json é missing/corrupted/version-mismatch (com event `trace_id_default_fallback`). Padrão se estende em Phase 8.3 para copy/design/build/run/validate.
- [Phase 8.1-02]: Schema-violation issues no validate_spec.py usam `rule_id="schema"` (não `"C00"`) — preserva o namespace C-rule e torna violações Draft 2020-12 facilmente greppáveis no `--json`. C20 short-circuita em apply_rules ANTES de chamar o helper (não confia no default do helper). `--severity-override` é flag de teste; iniciar.py em produção lê severidade exclusivamente do body `## Defaults`.

### Pending Todos

[From .planning/todos/pending/ — não criados ainda nesta milestone]

None yet.

### Blockers/Concerns

- D-047 (regulatório): ANVISA RDC 27/2010 detalhado foi explicitamente operator-overruled contra recomendação de 3 reviewers. Risco regulatório assumido. Revisitar se houver ação de regulador ou se Phase 9 (campanha ômega-3) atrair scrutiny.
- D-050 (custo): Projeção $65/campanha depende de `playbook.md` ainda não escrito. Planning baseline atual usa $241 (un-cached). Reduções de custo via cache_control devem ser medidas empiricamente pós-Phase 8/9, não pré-comprometidas como milestone.

## Deferred Items

| Category | Item | Status | Deferred At |
|----------|------|--------|-------------|
| Schema bootstrap | scan_formats.py + 12 family bases + 432 schemas | Future extension EXT-scan-formats-432 | 2026-04-29 (initial roadmap) |
| Performance | playbook.md authoring para atingir 85% cache hit rate | Future extension EXT-playbook-md-cache | 2026-04-29 (operator resolution) |
| Compliance | ANVISA RDC 27/2010 detalhado | Out of Scope (D-047 — operator override) | 2026-04-29 |
| Migration | creatina-douravita 2128 imgs migration | Out of Scope (D-048) — legacy stays informal | 2026-04-29 |

## Session Continuity

Last session: 2026-05-07T14:26:18Z
Stopped at: Phase 8.1 plan 02 LANDED — scripts/validate_spec.py CLI: Draft 2020-12 schema validation against context.schema.json, C1–C22 rule layer via lib.iniciar.RULES, severity overlay (HARD_FAIL_RULES = C01..C12 + C20; SEVERITY_TUNABLE = C13..C19, C21..C22 honor defaults.severidade_validacao), --verify-evidence opt-in for C20 (D-014), --json machine-readable output, exit codes 0/1/2/3. 15 new TDD tests; full nanobanana suite 1427 passed (1412 baseline + 15). Next: 08.1-03 wires scripts/iniciar.py CLI to invoke validate_spec.py and gate phase_0 → phase_1 transitions in pipeline_state.
Resume file: .planning/phases/08.1-iniciar-and-context-schema/08.1-03-PLAN.md
