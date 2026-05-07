---
gsd_state_version: 1.0
milestone: v1.0
milestone_name: milestone
status: executing
stopped_at: "Phase 8.1 plan 06 LANDED — Phase 8.1 fully complete. SKILL.md `iniciar` step prescribes scripts/iniciar.py CLI (with exit codes + atomic dual-phase transition note); `copy` step 1 explicit about FLOW_GAP-4 contract (context.md + matriz_teste.yaml read with legacy fallback). New tests/orchestration/test_iniciar_e2e.py (4 tests, ~1.3s) covers preflight-blocked → iniciar → preflight-passes + operator_decisions rethread + validator-failure-keeps-blocked. Suite 1448 → 1452. All 4 gap-closure greps positive (WIRING_GAP-2 part 1, WIRING_GAP-3, WIRING_GAP-5, FLOW_GAP-4). Phase 8.1 ROADMAP criteria 1–6 satisfied. Phase 9 (end-to-end validation) ready to plan."
last_updated: "2026-05-07T15:02:50.160Z"
last_activity: 2026-05-07
progress:
  total_phases: 13
  completed_phases: 6
  total_plans: 44
  completed_plans: 44
  percent: 100
---

# Project State

## Project Reference

See: .planning/PROJECT.md (updated 2026-04-29)

**Core value:** Tirar a criatividade do caminho crítico — humano revisa só a spec; prompts mecânicos; tasks granulares; validação de imagem por regra (OCR/histograma/AR).
**Current focus:** Phase 9 (end-to-end validation) is ready to plan after Phase 8 landed.

## Current Position

Phase: 8.1 of 9 (iniciar subcommand + context.md schema) — COMPLETE
Plan: 08.1-06 LANDED (last plan in 08.1) → ready for Phase 9 planning
Status: Complete (6 of 6 plans landed in 08.1)
Last activity: 2026-05-07

Progress: [██████████] 100% (Phase 8.1 fully landed; Phase 9 next)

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
| Phase 08.1 P06 | 4 min | 3 tasks | 2 files |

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
- [Phase 8.1-03]: WIRING_GAP-3 fechado — `scripts/iniciar.py` wires CLI flags / `--from-template` YAML → `lib.iniciar.render_context_md` + `expand_matriz` → atomic write of `<ws>/context.md` + `<ws>/matriz_teste.yaml` → subprocess invocation of `scripts/validate_spec.py --json`. Second half de WIRING_GAP-1 fechado — UMA `PipelineState.transaction(holder_label="iniciar-orchestrator")` muta AMBOS `phase_2_briefing` E `phase_3_matriz` para `completed` (atomic, both or neither, sticky `started`, rolling `ended`). Validator EXIT_FAIL marca `phase_2_briefing="failed"` em transação separada; `phase_3_matriz` intacto. Normalização kebab-lower das dimensões matriz é responsabilidade da camada CLI (mantém `lib.iniciar` puro e contract-strict). `log_event` usa `phase="foundation"` (LOG_PHASES é set fechado, sem `iniciar`).
- [Phase 8.1-04]: WIRING_GAP-5 fechado — `SUBCOMMANDS['iniciar']` agora declara `phases_advanced=['phase_2_briefing','phase_3_matriz']` ao lado do campo singular `phase` (back-compat preservada). Edit data-model puro em `lib/orchestration.py`; nenhuma outra entrada SUBCOMMANDS muda. Documenta no modelo de dados o contrato de avanço duplo já implementado em `scripts/iniciar.py` (08.1-03) para que ferramentas futuras de audit/status/docs possam introspectar sem reverse-engineering do CLI. `PHASE_TO_SUBCOMMAND['phase_3_matriz']` já retornava `'iniciar'` via `PHASE_ORDER`. Test 5 do plano expresso via design preflight (Rule 3 deviation) — `phase_3_matriz` está em `design.requires`, não em `copy.requires`, então `design` é o único subcommand cujo preflight detecta bug de avanço parcial.
- [Phase 8.1-05]: FLOW_GAP-4 fechado — `scripts/build_copy.py:_load_briefing` agora lê `<ws>/context.md` (decompondo via `scripts.validate_spec.parse_frontmatter`+`parse_body_sections` — single source of truth do 08.1-02) E `<ws>/matriz_teste.yaml` quando ambos existem, expondo `operator_decisions {funil,persona,oferta,big_idea,mecanismo_unico}` ao lado de `cells`. `vocabulario`/`objecoes` continuam vindo de `research/briefing-suggestions.yaml` (research-derived, fora do contrato iniciar). Fallback legacy (sem context.md ou matriz_teste.yaml) emite event `briefing_legacy_fallback` com payload `missing` para audit. `render_cell_briefing` ganhou kwarg opcional `operator_decisions` que prepende seção `## Decisões do Operador (iniciar)` após `## Célula` — copy-writer subagente vê escolhas humanas explicitamente. Back-compat 100% preservada (callers Phase 6/7 sem kwarg → seção ausente). 6 novos TDD tests; suite nanobanana 1448 (1442 + 6). `context.md` deixou de ser artefato write-only.
- [Phase 08.1]: Phase 8.1 fully landed: SKILL.md iniciar+copy now reference real scripts/iniciar.py + validate_spec.py; tests/orchestration/test_iniciar_e2e.py (4 E2E tests) exercises preflight-blocked → iniciar → preflight-passes + operator_decisions rethread; suite 1448 → 1452 — Closes documentation drift (WIRING_GAP-2/3) and provides ROADMAP success criterion #6 (E2E regression)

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

Last session: 2026-05-07T15:02:26.403Z
Stopped at: Phase 8.1 plan 06 LANDED — Phase 8.1 fully complete. SKILL.md `iniciar` step now prescribes the canonical CLI invocation (scripts/iniciar.py with --workspace/--slug/--funnel/--persona/--oferta/--placements/--hooks/--frameworks/--formatos/--big-idea + optional --severidade/--verify-evidence/--from-template) including exit codes (0 ok / 1 runtime / 2 missing / 3 validator-failed) and the atomic dual-phase transition note (phase_2_briefing+phase_3_matriz). SKILL.md `copy` step 1 made explicit about FLOW_GAP-4 contract (reads context.md + matriz_teste.yaml; legacy fallback emits briefing_legacy_fallback). New tests/orchestration/test_iniciar_e2e.py (4 tests, ~1.3s) exercises preflight-blocked → iniciar → preflight-passes flow + operator_decisions rethread to build_copy._load_briefing + validator-failure-keeps-blocked invariant. Full nanobanana suite 1448 → 1452 (zero failures). All 4 documented gaps verifiable via grep (WIRING_GAP-2 part 1, WIRING_GAP-3, WIRING_GAP-5, FLOW_GAP-4). ROADMAP success criteria 1–6 satisfied. Phase 9 (end-to-end validation) is now ready to plan.
Resume file: None
