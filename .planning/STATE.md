---
gsd_state_version: 1.0
milestone: v1.0
milestone_name: milestone
status: Phase 8.4 LANDED (1/1) — gemini-embedding-001 migration green; live API smoke confirmed 3072-dim vector; suite 1509 green
stopped_at: "Phase 8.4 LANDED (1/1). gemini-embedding-004 → gemini-embedding-001 migrated em 23 arquivos (9 source + 14 test) via sed bulk + 7 Edits cirúrgicos em docstrings/comments sem prefixo. 3 schemas (`agent-tools.json`, `copy_bank.schema.json`, `copy_candidate.schema.json`) com `const: gemini-embedding-001` lock para milestone v1.0. `MockGeminiClient.EMBEDDING_DIM = 768` intocado (mock-detail decoupled de real-model 3072 dim). Novo `tests/lib/test_embedding_model_smoke.py` com 1 static guard always-runs + 1 live test gated em `GEMINI_API_KEY` — live call confirmou `len(values) == 3072`. `smoke` marker registrado em `pyproject.toml` (filterwarnings=error promove PytestUnknownMarkWarning a fatal). Rule 1 deviation: plan-verbatim static guard self-tripped via `__file__` self-reference — fixed reconstruindo literal deprecado por concatenação (`'gemini-embedding-' + '004'`). Suite 1508 → 1509 (+1 static guard) com 1 skipped (live test). 2 commits (bee499c feat migration + bbf09fc test smoke). Phase 9 (end-to-end acceptance) blocker resolvido — real Gemini calls agora hit modelo existente. Próximo: /gsd-verify-phase 8.4 e Phase 9 planning."
last_updated: "2026-05-07T17:50:16.608Z"
last_activity: 2026-05-07
progress:
  total_phases: 14
  completed_phases: 9
  total_plans: 53
  completed_plans: 53
  percent: 100
---

# Project State

## Project Reference

See: .planning/PROJECT.md (updated 2026-04-29)

**Core value:** Tirar a criatividade do caminho crítico — humano revisa só a spec; prompts mecânicos; tasks granulares; validação de imagem por regra (OCR/histograma/AR).
**Current focus:** Phase 9 (end-to-end validation) is ready to plan after Phase 8 landed.

## Current Position

Phase: 8.4 of 9 (embedding model migration) — LANDED (1/1 plan complete)
Plan: 08.4-01 LANDED → ROADMAP Phase 8.4 §SC#1-#6 mechanically closed
Status: gemini-embedding-001 migration green; live API smoke confirmed 3072-dim vector; suite 1509 green
Last activity: 2026-05-07

Progress: [██████████] 100%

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
| Phase 08.2 P02 | 12 min | 2 tasks (RED+GREEN) | 2 files |
| Phase 08.2 P03 | 18 min | 2 tasks (RED+GREEN) | 2 files |
| Phase 08.2 P04 | 4 min  | 1 task              | 2 files |
| Phase 08.2 P05 | 12 min | 3 tasks (2 auto + 1 cp) | 2 files |
| Phase 08.3 P01 | 9 min  | 2 tasks (TDD RED+GREEN+refactor) | 3 files (1 created, 2 modified) |
| Phase 08.3 P02 | 18 min | 5 tasks (RED + 3 wire batches + verify) | 8 files (1 created, 7 modified) |
| Phase 08.3 P03 | 12 min | 3 tasks (SKILL.md + E2E + verify) | 2 files (1 created, 1 modified) |
| Phase 08.4 P01 | 9 min | 3 tasks | 24 files |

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
- [Phase 8.2-02]: WIRING_GAP-6 fechado + validar half de WIRING_GAP-1 fechado — `scripts/validate_banks.py` cascateia 3 validators externos (validate_spec, validate_copy_external, validate_design_external) via subprocess + cross-ref check (design_bank.copy_id ∈ copy_bank.id; rejeita revogados). Atomic transition `phase_4_validate.status` para `"completed"` (rc=0) ou `"failed"` (rc≠0) em UMA `PipelineState.transaction(holder_label="validar-orchestrator")`. Sticky `started`, rolling `ended`. EXIT_MISSING (2) para workspace ausente/não-dir; EXIT_RUNTIME (1) reservado para exceções não-tratadas. `--json` stdout shape: `{valid:bool, failures:[{category, reason, ...}]}` com 4 categorias (schema|copy_external|design_external|cross_ref). Suite 1458 → 1468 (10 novos TDD tests). Aviso: 08.2-04 ainda precisa wirar `SUBCOMMANDS["validar"].phases_advanced=["phase_4_validate"]`; 08.2-05 atualiza SKILL.md.
- [Phase 8.2-03]: WIRING_GAP-1 gerar half fechado + ROADMAP §SC#3 satisfeito — `scripts/run_tasks.py` ganhou `_maybe_finalize_generate(workspace)` que entra em UMA `PipelineState.transaction(holder_label="gerar-orchestrator")` e promove `phase_5_generate.status="completed"` quando TODAS as celulas têm `status in {"image_validated","DONE"}`. Sticky `started`, rolling `ended`. No-op em celulas vazia (evita `all([])` vacuous-truth). No-op se qualquer celula está abaixo de `image_validated` (partial-success-safe — re-runs eventualmente promovem). Hook chamado de `run_tasks(...)` (NÃO só `main()`) APÓS workspace_lock release — direct in-process callers (testes + future skill invokers) também disparam. Falha de mutação swallowed + log_event(phase="foundation", event="pipeline_state_mutation_failed") — Phase 8.1 invariant: state-corruption nunca mascara executor outcome. Schema-correto: `celulas` é DICT keyed by cell_id (não list — plan snippet estava errado, Rule 1 deviation). DONE tratado como ≥image_validated per canonical promotion order. Suite 1468 → 1474 (6 novos TDD tests, zero regressões em 21 existing run_tasks tests). Próximos: 08.2-04 (SUBCOMMANDS wire), 08.2-05 (SKILL.md + E2E).
- [Phase 8.2-04]: data-model parity para validar+gerar — `lib/orchestration.SUBCOMMANDS["validar"].phases_advanced = ["phase_4_validate"]` e `SUBCOMMANDS["gerar"].phases_advanced = ["phase_5_generate"]` declarados, mirroring 08.1-04 iniciar pattern. Pure data-model edit (+2 lines em SUBCOMMANDS literal); zero mutação em PHASE_ORDER/PHASE_TO_SUBCOMMAND/requires/gate/funções. Documenta no source-of-truth orchestration table o contrato que 08.2-02 (validate_banks.py validar-orchestrator) e 08.2-03 (run_tasks._maybe_finalize_generate gerar-orchestrator) já implementam — audit/status/docs tooling agora introspecta sem reverse-engineering CLI. Singular `phase` field preservado (back-compat preflight/status_table/resume_target). 2 unit tests (presence + exact list value + back-compat singular field) ao lado de `test_iniciar_subcommand_advances_both_phases`. Single commit 27920ed (additive contract — não exigiu RED/GREEN split). Suite 1474 → 1476, zero regressões. ROADMAP Phase 8.2 §SC#5 advanced. Próximo: 08.2-05 (SKILL.md update + tests/orchestration/test_validar_gerar_e2e.py).
- [Phase 8.2-05]: Phase 8.2 fully landed — SKILL.md `/generate-ad validar` section reescrita em iniciar-style (numbered O-que-faz + canonical CLI `python plugins/nanobanana/skills/generate-ad/scripts/validate_banks.py <ws> [--json] [--trace-id <id>]` + Output JSON shape + Exit codes table); `/generate-ad gerar` step 5 corrigido `scripts/validate.py` → `scripts/validate_image.py` (fecha WIRING_GAP-2 part 2 — naming bug do audit) + step 6 novo documenta `_maybe_finalize_generate` finalize-hook contract para `phase_5_generate`. `tests/orchestration/test_validar_gerar_e2e.py` (4 E2E tests, 616 lines) — Test 1 valida advance phase_4 + flip preflight gerar; Test 2 finalize promove phase_5; Test 3 validar failure mantém gerar bloqueado; Test 4 full chain (iniciar→bootstrap-banks→validar→seed-cells→finalize) termina com 7 phases (research/briefing/matriz/3a/3b/4/5) all completed. Subagentes copy/design stubbed via direct PipelineState transactions (mirrors test_iniciar_e2e.py phase_1_research bootstrap pattern). Suite 1476 → 1480 (zero regressões). Commits 02cb881 (Task 1 SKILL.md) + 5b8fa4d (Task 2 E2E). ROADMAP Phase 8.2 §SC#4 + §SC#6 closed. Phase 9 (E2E acceptance) preflight unblocked.
- [Phase 8.3-02]: WIRING_GAP-7 fechado em todo o orchestrator surface — 7 scripts (`build_copy`/`build_design`/`build_prompts`/`run_tasks`/`validate_image`/`validate_banks`/`iniciar`) agora derivam `--trace-id` default de `pipeline_state.trace_id_root` via `lib.trace_id.resolve_default(ws, "<phase>")`. Audit event `trace_id_default_fallback` emitido quando fallback hit AND workspace existe (existence guard previne side-effect `log_event` mkdir(parents=True) de mascarar EXIT_MISSING contracts em `test_main_exit_code_missing_workspace`). `build_prompts` exempto de event emission (logger-free pure deterministic merge). `validate_image` gateia resolução em `--workspace` (single-image CLI vs orchestrator-tool dual-mode). `run_tasks` log phase = `"foundation"` (não `"phase_5_generate"` — esse é pipeline_state phase key, não logger phase per LOG_PHASES frozenset). `validate_banks` `DEFAULT_TRACE_ID` literal removido; sources legacy fallback de `_LEGACY_FALLBACK["validar"]` (drift-proof). `run_tasks.run_tasks(...)` ganhou kwarg `trace_id` para forward direct in-process callers para `_maybe_finalize_generate`. Suite 1487 → 1506 (+19 tests cross-script, zero regressões). 4 commits (c3a2e52 RED + d7222d3 + 4d0adbf + 8d2e99f). Rule 1 deviations documentadas em SUMMARY: workspace-existence guard, run_tasks log phase tag fix, run_tasks test refactor para spy-on-resolve_default. Closure-marker comment em todos os 7 scripts grep-able. Próximo: 08.3-03 (SKILL.md doc update + E2E grep regression test).
- [Phase 8.3-01]: Phase 8.3 §SC#1 prerequisite — `lib.trace_id.resolve_default(workspace, phase) -> str` é o single source of truth para `--trace-id` defaults dos orchestrator scripts. Retorna `f"{trace_id_root}-{phase}"` quando `pipeline_state.json` é legível e carrega `trace_id_root` non-empty string; senão, retorna o legacy literal de `_LEGACY_FALLBACK[phase]`. `_ALLOWED_PHASES` frozenset (8 canonical short tags: research/copy/design/build/generate/validate/validar/iniciar) — ValueError em tag desconhecido fires BEFORE qualquer I/O (catches typos at script boot). `_LEGACY_FALLBACK` preserva cada literal histórico byte-for-byte (`gerar-orchestrator` para generate — Portuguese mismatch documentado, `validar-orchestrator`, `iniciar-orchestrator`). Local import de `PipelineState` dentro de `resolve_default` quebra risco de import cycle via `conventions.py`. Função NUNCA raise em I/O — corrupt JSON, missing file, version mismatch, schema-violating `trace_id_root` (empty/non-string) ALL fall back silently. `run_research_agent.py` refatorado: removeu helper privado `_resolve_trace_id_default(ws)` (22 LOC), importa `resolve_default as _resolve_trace_id_default_lib` + `_LEGACY_FALLBACK as _LIB_TRACE_ID_LEGACY`. Comparação de fallback agora usa `_LIB_TRACE_ID_LEGACY["research"]` em vez de hardcoded `"research-orchestrator"` (drift-proof). 7 novos unit tests em `tests/lib/test_trace_id_resolve_default.py` (happy + 5 fallback + invalid-tag); 6 Phase 5.1 regression tests passam sem mudança. Suite 1480 → 1487. Rule 3 deviation: removido `tests/lib/__init__.py` durante a sessão — criar pacote `tests/lib` shadowed o `lib` canonical (skills/generate-ad/lib), causando 32 collection errors em todo o suite ao resolver `import lib.atomic` para `tests/lib/atomic` (inexistente). Pytest rootdir test collection trabalha sem `__init__.py`. Commits: 966152f (RED) + 35131ae (GREEN) + 7c4f2ad (refactor). Próximo: 08.3-02 wirar build_copy/build_design/build_prompts/run_tasks/validate_image/validate_banks/iniciar ao mesmo helper.
- [Phase 8.4-01]: Phase 8.4 LANDED — ROADMAP §SC#1-#6 fechados. `gemini-embedding-004` → `gemini-embedding-001` em 23 arquivos (9 source + 14 test) via `sed -i` bulk em duas formas (`gemini-embedding-004` e `models/embedding-004`) + 7 Edits cirúrgicos em docstrings/comments sem prefixo. 3 schemas (`agent-tools.json`, `copy_bank.schema.json`, `copy_candidate.schema.json`) com `const: gemini-embedding-001` lock para milestone v1.0 (D não relaxa para enum). `MockGeminiClient.EMBEDDING_DIM = 768` e `assert len(vec) == 768` intocados — mock-detail decoupled de real-model 3072 dim. Novo `tests/lib/test_embedding_model_smoke.py` com 1 static guard always-runs (assert source uses -001, not -004) + 1 live test gated em `@pytest.mark.skipif(not os.getenv('GEMINI_API_KEY'))` que chama `client.models.embed_content(model='gemini-embedding-001', contents='ping')` e asserta `len(values) == 3072`. Live call confirmado localmente: 3072 dim retornados. `smoke` marker registrado em `pyproject.toml [tool.pytest.ini_options].markers` — necessário porque `filterwarnings = ["error"]` promove `PytestUnknownMarkWarning` a fatal. `tests/lib/` directory já existia (de Phase 8.3-01) sem `__init__.py` — mirroring evita shadow do `skills/generate-ad/lib` canonical. Rule 1 deviation: plan-verbatim static guard self-tripped via `__file__` self-reference (assertion `'gemini-embedding-004' not in src` sempre falhava porque a própria string estava no source); fix reconstruindo literal deprecado por concatenação `'gemini-embedding-' + '004'` documentado em test docstring. Suite 1508 → 1509 (+1 static guard) + 1 skipped (live test sem env). 2 commits (bee499c feat migration + bbf09fc test smoke). Phase 9 (end-to-end acceptance) blocker resolvido — real Gemini calls agora hit modelo existente. Próximo: `/gsd-verify-phase 8.4` e iniciar Phase 9 (E2E acceptance) planning.
- [Phase 8.3-03]: Phase 8.3 LANDED — ROADMAP §SC#2 + §SC#3 fechados. SKILL.md ganhou subseção `## trace_id é auto-propagado` documentando os 8 sufixos de fase + regra operator-never-passes-it + recipe `grep <root> .log/*.jsonl` + comportamento de fallback (`trace_id_default_fallback` em `phase=foundation`). CLI canônico de validate_banks teve `[--trace-id <id>]` removido do exemplo primário (flag continua aceita; deixa de ser concern operator-facing). `tests/orchestration/test_trace_id_e2e.py` adicionado com 2 testes: (1) `test_trace_id_root_propagates_across_six_phases` dirige o pipeline completo (research via direct log_event + iniciar.main + build_copy.main bootstrap + build_design.main bootstrap + generation via direct log_event mirroring downstream image-generation emission), grep em .log/*.jsonl filtrado por trace_id_root prefix retorna 5 distinct phase tags em ordem cronológica (`research → copy_build → design_build`; `foundation`/`generation` interleave); (2) `test_trace_id_fallback_chain_when_state_corrupted` verifica audit event `trace_id_default_fallback` com legacy literal `validar-orchestrator` quando `pipeline_state.json` é unreadable. Rule 1 deviation: plan referenciava `phase_4_validate`/`phase_5_generate` como expected log phase tags — corrigido para LOG_PHASES reais (`research/copy_build/design_build/foundation/generation`); pipeline_state.phases keys e logger phase channels são namespaces distintos. `prompt_build` exempto da assertion (`build_prompts` é logger-free pure deterministic merge — Plan 08.3-02 Task 3 design invariant). Rule 3 deviation: `generation` event sintetizado via direct `log_event(phase="generation", trace_id=resolve_default(ws, "generate"))` mirroring 08.2-05 Test 4 precedent (real generation pipeline emits to phase=generation via budget guard / image-validation hooks que não disparam em smoke-test com mock provider + zero criativos). Suite 1506 → 1508 (+2), zero regressões. 2 commits (ed0cfd1 docs + b90ef81 test). WIRING_GAP-7 mechanically e documentarily fechado em todas as 3 plans (01/02/03). Próximo: `/gsd-verify-phase 8.3` e iniciar planning de Phase 9 (E2E acceptance).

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

Last session: 2026-05-07T17:50:16.608Z
Stopped at: Phase 8.4 LANDED (1/1). gemini-embedding-004 → gemini-embedding-001 migrado em 23 arquivos (9 source + 14 test) via sed bulk em duas formas + 7 Edits cirúrgicos em docstrings/comments. 3 schemas (`agent-tools.json`, `copy_bank.schema.json`, `copy_candidate.schema.json`) com `const: gemini-embedding-001` lock. Novo `tests/lib/test_embedding_model_smoke.py` com static guard + live test gated em `GEMINI_API_KEY` — live call confirmou `len(values) == 3072`. `smoke` marker registrado em `pyproject.toml`. Rule 1 deviation: plan-verbatim static guard self-tripped via `__file__` self-reference — fix por string concatenation. Suite 1508 → 1509 (+1) + 1 skipped (live). 2 commits (bee499c feat + bbf09fc test). Phase 9 blocker resolvido — real Gemini calls agora hit modelo existente. Próximo: /gsd-verify-phase 8.4 e Phase 9 planning.
Resume file: None
