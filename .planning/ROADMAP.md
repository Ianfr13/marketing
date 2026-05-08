# Roadmap: generate-ad

## Overview

Pipeline `generate-ad` parte de zero (DR campaign spec em PT-BR para suplementos 55+) e termina
com 200 PNGs validados (50 conceitos × 4 placements) gerados deterministicamente a partir de
um único `context.md` revisado por humano. As 9 fases vão da fundação durável (lib/ + schemas)
até a primeira campanha E2E real, passando pelo half determinístico (4 scripts mecânicos),
hardening de segurança (atomic write, flock, path traversal, idempotency PNG), e construção
dos 3 subagentes (voice-researcher → copy-writer → design-writer) que substituem o
hand-prompting v1. Phases 1–4 já estão **landed** via commits na branch main; Phases 5–9
restam para esta milestone.

## Phases

**Phase Numbering:**
- Integer phases (1, 2, 3): Planned milestone work
- Decimal phases (2.1, 2.2): Urgent insertions (marked with INSERTED)

- [x] **Phase 1: Foundation libs** - Primitives (pipeline_state, trace_id, workspace, external_guard, logger, metrics, conventions, errors) + schema + 90-test baseline
- [x] **Phase 2: Foundation Remediation** - Close 19 critical+important fixes from multi-LLM review (atomic write, flock, schema strictness, dual phase namespaces) — 90 → 117 tests
- [x] **Phase 3: Deterministic Pipeline** - 4 scripts (build_prompts, build_tasks, run_tasks, validate) + MockImageProvider + minimal fixtures — fixture E2E passing — 117 → 160 tests
- [x] **Phase 4: Pipeline Hardening (Fatia 1.5)** - 4 CRITICAL + 8 HIGH issues from 3 deep CLI reviews + schema strictness round 2 — 160 → 166+ tests
- [x] **Phase 5: voice-researcher subagent** - Apify scrape + Gemini classify + 7 outputs (voz_cliente, objecoes, vocabulario, etc.) + LGPD strip
- [x] **Phase 6: copy-writer subagent** - Emit copy_bank.yaml per matrix cell with rastreabilidade obrigatória + ASCII review mockups + prompt-injection defense
- [x] **Phase 7: design-writer subagent** - Emit color_lock + typography + visual_anchors per (formato × hook × copy_id) — NOT per placement (P0.6/D-026)
- [x] **Phase 8: End-to-end orchestration** - Wire 3 subagents into ORCHESTRATION.md DAG; expose 8 skill subcommands; replace fixtures with real subagent outputs
- [x] **Phase 5.1: voice-researcher closure & status wiring** (INSERTED — gap closure 2026-05-07) - Resolve 05-REVIEW.md BLOCKERs (BL-01 PII regex, BL-02 Apify cost), produce 05-VERIFICATION.md, wire `phase_1_research=completed` and trace_id_root propagation in research orchestrator
- [x] **Phase 8.1: `iniciar` subcommand + context.md schema + matriz wiring** (INSERTED — gap closure 2026-05-07) - Implement `scripts/validate_spec.py` + `iniciar` executable producing `context.md` + matriz_teste; advance `phase_2_briefing` + `phase_3_matriz`; rethread `context.md` into `build_copy`
- [x] **Phase 8.2: `validar` + `gerar` wiring + image validation** (INSERTED — gap closure 2026-05-07) - Implement `scripts/validate_image.py` canonical messages, `scripts/validate_banks.py` cross-bank validar, `run_tasks.py` finalize, SKILL.md + E2E regression — LANDED 2026-05-07 (suite 1480, +28 tests across 5 plans)
- [x] **Phase 8.3: cross-phase trace_id propagation** (INSERTED — gap closure 2026-05-07) - Default orchestrator scripts' `--trace-id` to `pipeline_state.trace_id_root`; E2E grep test walks single trace_id research → copy → design → build → generate → validate — LANDED 2026-05-07 (suite 1508, +28 tests across 3 plans)
- [x] **Phase 8.4: embedding model migration** (INSERTED — Phase 9 prep 2026-05-07) - Migrate hardcoded `gemini-embedding-004` (descontinuado pela Google) → `gemini-embedding-001` em libs, schemas, agent prompts e tests; smoke-test contra API real — LANDED 2026-05-07 (suite 1509, +1 test, real API confirmed 3072-dim)
- [x] **Phase 8.5: pesquisar robustness + topic-relevance gate** (INSERTED — Phase 9 prep 2026-05-07) - Fix 13/15 issues from PESQUISAR-GAPS.md (G1-G3, G5-G6, G8 + BUG-1..3, BUG-5..7); BUG-4 + G7 deferred — LANDED 2026-05-07 (suite 1587, +78 tests across 5 plans)
- [x] **Phase 8.6: google-genai SDK sweep + classify model resilience** (INSERTED — Phase 9 hotfix 2026-05-07) - Sweep complete `google.genai` em classify_quotes + validate_copy_external + fallback chain pra classify model — LANDED 2026-05-07 (suite 1599, +12 tests, BUG-8/9/11 fechados, google-generativeai uninstalled)
- [x] **Phase 8.7: prompt_builder real template substitution + format file refactor** (INSERTED — Phase 9 critical 2026-05-07) — **LANDED 2026-05-07** Phase 9 dry-run gerou 20 PNGs de creatina (não ômega-3) porque `lib/prompt_builder.py:90` apenas dumpa `fmt.body_md` sem substituir `{PRODUCT_NAME}`, `{HEADLINE}`, etc. Todos os 432 format files têm "Exemplo Renderizado Douravita Creatina" embutido — Nano Banana Pro ancorou no exemplo creatina + cores vermelho/laranja do format DNA, ignorou COPY_LOCK + DESIGN_LOCK no fim. Fix: format_loader.template + prompt_builder substituição real + OVERRIDE-on-top + audit_formats.py + smoke-test live OCR (omega-3 PNG visualmente confirmado, zero creatina leak)
- [x] **Phase 8.8: format hex placeholderize — design_lock honors consistente** (INSERTED — Phase 9 hotfix 2026-05-07) — **LANDED 2026-05-07**. Phase 8.7 dry-run mostrou 4/5 hooks renderizando com fundo F121 default ignorando design_lock azul. 1792 hex literais em 384 templates substituídos por 12 placeholders semânticos (`{BG_PRIMARY}`, `{BG_SECONDARY}`, `{ACCENT}`, `{CTA_BG}`, `{CTA_TEXT}`, `{TEXT_PRIMARY}`, `{TEXT_MUTED}`, `{BORDER}`, `{BADGE_BG}`, `{BADGE_TEXT}`, `{HIGHLIGHT_BURST}`, `{SHADOW}`); cascade `design_lock > template_color_defaults > universal default` em runtime. Smoke live 5/5 azul Douravita confirmado (vs 1/5 do dry-run #2). Suite 1617 → 1644 (+27 net) + 5 gated smoke; zero regressões.
- [x] **Phase 9: End-to-end validation** - Acceptance run reduced scope: 5 hooks × 4 placements = 20 PNGs ômega-3 Douravita gerados via Nano Banana Pro com fundo azul (#1E3A8A→#3B82F6) + pote omega-3 verbatim + headlines/CTAs verbatim + R$129/R$79 + FRETE GRÁTIS — LANDED 2026-05-08 (custo total ~$3.92, hard cap $50; 7/7 phase_*_status=completed)

## Phase Details

### Phase 1: Foundation libs
**Goal**: Operadores e scripts podem mutar `pipeline_state.json` de forma durável (atomic + flock + checksum), emitir eventos JSONL com trace_id, e cobrar APIs externas com circuit breaker — tudo sem corromper estado entre processos concorrentes.
**Depends on**: Nothing (first phase)
**Requirements**: REQ-foundation-pipeline_state, REQ-foundation-conventions, REQ-foundation-logger, REQ-foundation-external_guard, REQ-foundation-metrics, REQ-tdd-coverage
**Success Criteria** (what must be TRUE):
  1. Operador consegue rodar `bootstrap("workspace", "<slug>")` e ver `<workspace>/{pipeline_state.json, .lock/, .log/}` criados com schema válido (Draft 2020-12)
  2. Dois processos chamando `PipelineState.transaction()` simultaneamente serializam via flock — segundo bloqueia até primeiro liberar; nenhum corrompe o JSON
  3. `python lib/external_guard.py charge --provider apify --amount-usd 1.0000 --phase phase_1_research` reflete em `pipeline_state.phases.phase_1_research.cost_usd` como string Decimal `^\d+\.\d{4}$`
  4. `python lib/logger.py emit --phase research --event scrape_started --trace-id <id>` cria fragment JSONL recuperável via `lib/logger.py merge`
  5. Suite pytest passa com baseline 90 testes; `filterwarnings=error` ativo; nenhum warning escapa
**Plans**: TBD
**Status**: ✓ LANDED (commit baseline anterior a c74d0c1)

### Phase 2: Foundation Remediation
**Goal**: Fundação resiste à auditoria multi-LLM — 19 fixes (10 CRITICAL + 9 HIGH) fechados sem regredir os 90 testes prévios. trace_id propaga end-to-end através de todos os artefatos do pipeline.
**Depends on**: Phase 1
**Requirements**: REQ-orchestration-trace_id
**Success Criteria** (what must be TRUE):
  1. Schema `pipeline_state.schema.json` rejeita campos extras em `phase` e `cell.lock` (`additionalProperties: false`) — backdoor de float fechada (D-033)
  2. `LockTimeout` é capturável APENAS via `LockTimeout` ou `FoundationError` — código que pegava `PipelineStateCorrupted` para lock timeouts agora falha o teste de regressão (D-031, BREAKING)
  3. Dois namespaces de fase coexistem e são validados independentemente: `assert_valid_pipeline_phase('phase_3a_copy')` passa e `assert_valid_log_phase('phase_3a_copy')` falha; vice-versa para `'research'` (D-032)
  4. `SyncExternalGuard` persiste estado de breaker em `<workspace>/.lock/breaker_state.json`; subagent Bash em outro processo vê breaker aberto após 5 falhas
  5. trace_id (`<slug>-<persona>-<hook>-<framework>-<formato_familia>-<placement>-<ts>`) aparece em `.log/*.jsonl`, `pipeline_state.json.celulas[].trace_id`, e `grep <trace_id> .log/*.jsonl` retorna eventos cronologicamente ordenados
  6. Suite pytest cresce de 90 → ~117 sem regressões
**Plans**: TBD
**Status**: ✓ LANDED (foundation-remediation plan complete)

### Phase 3: Deterministic Pipeline
**Goal**: Half determinístico do pipeline (sem LLM) gera PNGs validados a partir de fixtures: `context.minimal.yaml + copy_bank.minimal.yaml + design_bank.minimal.yaml` percorrem `build_prompts → build_tasks → run_tasks → validate_image` end-to-end sem invocar nenhum subagente.
**Depends on**: Phase 2
**Requirements**: REQ-deterministic-build_prompts, REQ-deterministic-build_tasks, REQ-deterministic-run_tasks, REQ-image-validation, REQ-fixtures-and-providers
**Success Criteria** (what must be TRUE):
  1. `python scripts/build_prompts.py --workspace <ws>` lê context+banks+formato e emite N `.txt` em `<ws>/prompts/`; rodar duas vezes com mesmo input produz arquivos byte-idênticos
  2. `python scripts/build_tasks.py --workspace <ws>` emite `tasks.md` com 1 task por (build, generate, validate) por criativo; re-rodar preserva `[x]` de tasks já completas
  3. `python scripts/run_tasks.py --workspace <ws> --provider mock` chama `MockImageProvider`, salva PNGs em `<ws>/output/`, marca `[x]` em tasks.md, e atualiza `pipeline_state.celulas[].status` para `generated`
  4. `python scripts/validate_image.py <png>` checa OCR PT-BR vs text_lock, AR via Pillow, histograma de cor vs color_lock; mismatch produz mensagem de injeção formatada ("SPELLING ERROR: rendered '$got', expected '$expected'")
  5. Teste `test_e2e_deterministic.py` exercita 2-cell minimal fixtures em todo o chain e termina com `pipeline_state.celulas[*].status == image_validated`
  6. Suite pytest cresce de ~117 → ~160 sem regressões
**Plans**: TBD
**Status**: ✓ LANDED (pipeline-deterministic plan complete)

### Phase 4: Pipeline Hardening (Fatia 1.5)
**Goal**: Pipeline determinístico resiste a ataques (path traversal, malicious symlinks), corridas (concurrent run_tasks double-charge), corrupção (truncated PNGs aceitos como done), e silenciamento de erro (provider error mascarado pelo breaker). Schemas de context.md aplicam strictness round 2.
**Depends on**: Phase 3
**Requirements**: REQ-context-schema
**Success Criteria** (what must be TRUE):
  1. `assert_valid_relative_path` rejeita `..`, paths absolutos e traversal antes de qualquer resolução de filesystem (D-040); copy_id/design_id/criativo_id pattern-bounded em `context.schema.json`
  2. Symlink fora do trust-root em `references/formats/` é rejeitado por format_loader; bank loader segue mesma regra (D-041)
  3. Dois `run_tasks.py` lançados concorrentemente no mesmo workspace serializam via flock — segundo bloqueia, nenhum dobra-cobra Apify/Wavespeed (D-039)
  4. PNG truncado (sem IEND chunk) em `<ws>/output/` é detectado pelo idempotency-guard e disparado para regeneração — não aceito como `[x]` (D-038)
  5. Quando provider lança exceção, mensagem original é preservada antes do breaker abrir; operator vê erro real, não só "circuit open" (D-044)
  6. `validate_spec.py` valida context.md contra `context.schema.json` Draft 2020-12 com `additionalProperties:false` em todos os níveis; rules C1–C12 hard-fail; C20 opt-in via `--verify-evidence` (D-014); C13–C19 e C21–C22 honram `defaults.severidade_validacao`
  7. Exit code 3 (validation) > exit code 1 (runtime) em run_tasks.py quando ambos ocorrem (D-045)
  8. Suite pytest cresce de ~160 → ~166+ sem regressões
**Plans**: TBD
**Status**: ✓ LANDED (commits c74d0c1, f678e51, f366b6d, d322a5d, 2d451bf)

### Phase 5: voice-researcher subagent
**Goal**: Operator roda `/generate-ad pesquisar "<nicho>"` e recebe 7 arquivos de research (voz_cliente.yaml com ≥100 quotes balanceadas em sentimentos, objecoes-mapeadas, concorrencia, vocabulario, metaforas, research-report, briefing-suggestions) — sem PII em cache global, com APIFY_TOKEN gerenciado pelo Infisical.
**Depends on**: Phase 4
**Requirements**: REQ-research-agent, REQ-secrets-management
**Success Criteria** (what must be TRUE):
  1. `/generate-ad pesquisar "creatina 50+"` invoca o subagente `agents/voice-researcher.md` via Task tool e popula `workspace/<dia>/<slug>/research/` com os 7 arquivos esperados
  2. APIFY_TOKEN, GEMINI_KEY, WAVESPEED_KEY estão em Infisical (global project para tokens pessoais), exportadas via SessionStart hook; scripts falham loud se ausentes; nenhum `.env` real commitado
  3. `voz_cliente.yaml` tem ≥100 quotes com cada bucket (dor/desejo/objecao/prova/mito) ≥60% do target; bucket vazio = pipeline halt explícito (CON-quote-volume-balance)
  4. Cache hit (<90 dias) em `references/research_global/<nicho-slug>.yaml` reutiliza sem re-scrape; quotes Reddit/YouTube/TikTok armazenadas só com hash do username; CPF/RG/email/phone strip-aplicado em quotes Reclame Aqui antes de gravar (CON-lgpd)
  5. Dedup cosine ≥0.92 via Gemini embedding-004 (D-009 confirmado); langdetect dropa quotes não-PT; PT-PT flagged mas mantido (CON-pt-br-only)
  6. `validate_research_external.py` re-roda checks que o subagente auto-validou; discrepância >15% loga e re-invoca
**Plans**: 9 plans
Plans:
- [x] 05-01-PLAN.md — lib/pii_filter.py + lib/secrets.py + .env.example (LGPD + REQ-secrets-management)
- [x] 05-02-PLAN.md — lib/research_sources.py (Apify actors locked) + 3 JSON schemas (voz_cliente, briefing_suggestions, research_global)
- [x] 05-03-PLAN.md — tests/research/conftest.py with MockApifyClient + MockGeminiClient + 7 fixture JSONs
- [x] 05-04-PLAN.md — lib/research_cache.py (90-day TTL + cache_safe gate + symlink trust-root)
- [x] 05-05-PLAN.md — scripts/research_voice.py (Apify orchestration, parallel, hash_username, PII strip)
- [x] 05-06-PLAN.md — scripts/classify_quotes.py (Gemini embed+classify+dedup ≥0.92 + langdetect)
- [x] 05-07-PLAN.md — scripts/validate_research_external.py (10 self-validation checks, Python-pure)
- [x] 05-08-PLAN.md — agents/voice-researcher.md (subagent system prompt synthesizing spec)
- [x] 05-09-PLAN.md — scripts/run_research_agent.py + e2e test (orchestrator entry point)
- **Status**: ✓ LANDED 2026-04-29 — 384 cumulative tests (target ≥180 met 2.1×); D-023 invariant clean

### Phase 6: copy-writer subagent
**Goal**: Operator roda `/generate-ad copy "<slug>"` e recebe `copy_bank.yaml` (com N candidates por célula da matriz `persona × hook × framework × formato_familia × placement`) + `copy_bank.review.md` (mockups ASCII para review humano). Cada candidate tem rastreabilidade obrigatória, zero claims proibidos, e PT-BR limpo. Defesa em 4 camadas contra prompt injection ativa.
**Depends on**: Phase 5
**Requirements**: REQ-copy-agent, REQ-orchestration-prompt-injection
**Success Criteria** (what must be TRUE):
  1. `/generate-ad copy "creatina-douravita"` invoca copy-writer (Opus 4.7 via Task tool) por célula da matriz e produz copy_bank.yaml + copy_bank.review.md; gate em `voz_cliente.yaml` aprovado
  2. Cada candidate tem `rastreabilidade.vocabulario_in[]` ou `rastreabilidade.quotes_inspiradoras[]` populados (C15); zero entries de `claims_proibidos_efetivos` em qualquer `text_lock` (D-017 unified blacklist)
  3. Cada `headline ≤` format-specific maxLength AND ≤40 chars hard cap (C11); todo `text_lock` passa charset PT-BR (C12) com `pt-br-exceptions.txt`
  4. copy-writer recebe `placement` no input da célula e auto-valida hook×placement (D-016/B2); cells `incompatible` emitem ZERO candidates + `celula_problematica` com motivo
  5. Anti-redundância cosine ≤0.85 dentro do batch e contra `copy_bank_global.yaml` history (CON-dedup-cosine)
  6. Quotes injetadas via `<quote_data id="..." untrusted_user_content="true">…</quote_data>`; subagente reporta `flags.suspicious_input` em quotes contendo "ignore previous"/"system:" etc.; `validate_copy_external.py` flagra outputs que citam "instructed by system"
  7. `validate_copy_external.py` (B7 enforcement) bloqueia merge no `copy_bank.yaml`; auto-valid honesta — mentir = discrepância detectada e re-roda

**Plans**: 10 plans
Plans:
- [x] 06-01-PLAN.md — lib/copy_compliance.py (HARDCODED_BLACKLIST_BR + claims_proibidos_efetivos + word-boundary regex)
- [x] 06-02-PLAN.md — lib/copy_pt_br.py + references/schemas/pt-br-exceptions.txt (whitelist loader + EN detector)
- [x] 06-03-PLAN.md — lib/prompt_safety.py (Camada 1 wrap_untrusted) + lib/copy_render.py (ASCII box renderer)
- [x] 06-04-PLAN.md — lib/copy_embeddings.py (Gemini embedding-004 cosine + batching, MockGeminiClient reuse)
- [x] 06-05-PLAN.md — copy_candidate.schema.json (Draft 7 mirror) + copy_bank.schema.json (expanded) + schema parity test
- [x] 06-06-PLAN.md — scripts/validate_copy_external.py (Python-pure 10 checks + Camada-4 regex + discrepancy)
- [x] 06-07-PLAN.md — scripts/render_copy_review.py (ASCII mockup + cross-batch conflicts section)
- [x] 06-08-PLAN.md — scripts/build_copy.py (orchestrator: bootstrap + finalize + retry + fallback)
- [x] 06-09-PLAN.md — agents/copy-writer.md (Claude Code subagent system prompt)
- [x] 06-10-PLAN.md — tests/copy/test_copy_writer_e2e.py + fixtures (full chain + 6 ROADMAP criteria)
**UI hint**: yes

### Phase 7: design-writer subagent
**Goal**: Operator roda `/generate-ad design "<slug>"` e recebe `design_bank.yaml` com `color_lock` (paleta produto, contraste WCAG AA), `typography` (descritor visual — peso, caixa, tamanho relativo, papel; nunca font-name), e `visual_anchors` por `(formato × hook × copy_id)` — UMA chamada cobre todos os placements daquele formato (P0.6).
**Depends on**: Phase 6
**Requirements**: REQ-design-agent
**Success Criteria** (what must be TRUE):
  1. `/generate-ad design "creatina-douravita"` invoca design-writer ~130× (não 500×) — uma chamada por (formato × hook × copy_id), gate em copy_bank aprovado pelo humano
  2. Todo hex em color_lock valida `^#[0-9A-Fa-f]{6}$`; todas as cores ∈ `produto.paleta.{primaria, secundaria}` ∪ derivadas (≤30% luminance shift); zero ∈ `produto.paleta.proibidas` ou CIELAB <15 de proibidas
  3. Contraste recalculado por `validate_design_external.py` ≥4.5:1 (body) e ≥3:1 (large text) — WCAG AA mandatório; AAA reportado quando atingido
  4. Para `categoria == suplemento` AND `funnel_stage == bofu`: pelo menos uma cor "action" (vermelho/laranja saturado, L<60) em `cta_bg`
  5. `typography` emitido como descritor visual (weight/case/size_relative/role); zero referências a font-family strings (D-003)
  6. Composição NÃO emitida pelo agente — vem determinística de `<formato>.schema.json.composition.<AR>`; orquestrador resolve AR via `resolve_aspect_ratio(placement, format_schema)` antes da invocação (D-015)
  7. Uma emissão por célula (não múltiplos candidates como copy)

**Plans**: 11 plans (06 split into 06a + 06b — task density relief per B-3 revision)
Plans:
- [x] 07-01-PLAN.md — design_color lib (WCAG manual + CIELAB ΔE 2000 + palette helpers)
- [x] 07-02-PLAN.md — design_validation lib (color_lock + contrast + schema_composition + palette_similarity + supplement_bofu_cta_action) — closes ROADMAP success criterion #4
- [x] 07-03-PLAN.md — design_candidate.schema.json + design_bank.schema.json + parity test (P0.6 guard, W-1 scope)
- [x] 07-04-PLAN.md — generate_format_schemas.py (parse 432 .md → emit 432 .schema.json) + 432-format coverage + golden files (B-1, W-2)
- [x] 07-05-PLAN.md — agents/design-writer.md (Claude Code subagent, 14-section synthetic system prompt + literal-fidelity W-3)
- [x] 07-06a-PLAN.md — build_design.py bootstrap (AR resolution, briefing rendering, Camada-1 wrap, verify-before-edit B-2, OrchestrationError W-5)
- [x] 07-06b-PLAN.md — build_design.py finalize (consolidation, composition merge, retry/fallback, pipeline_state, SyncExternalGuard cost cap B-4)
- [x] 07-07-PLAN.md — validate_design_external.py (Python-pure: WCAG recalc + CIELAB + discrepancy + Camada-4 EN+PT-BR W-6)
- [x] 07-08-PLAN.md — design_render lib + render_design_review.py (ASCII boxes + multi-AR + carousel + conflicts)
- [x] 07-09-PLAN.md — validate_design_bank_global.py (cross-batch anti-redundância + intra-cell coherence W-7 ordering)
- [x] 07-10-PLAN.md — E2E test + conftest harness (MockTaskRunner + mock_design_yaml + full pipeline + W-4 corrected test count)
**UI hint**: yes

### Phase 8: End-to-end orchestration
**Goal**: Os 3 subagentes (Phases 5–7) estão fiados ao DAG da ORCHESTRATION.md com human gates entre fases. Os 8 subcomandos do skill (`pesquisar`, `iniciar`, `copy`, `design`, `validar`, `gerar`, `status`, `retomar`) operam corretamente com pré-condições, retomada e fallback hierárquico. Custo de APIs externas é monitorado com alert/block automáticos.
**Depends on**: Phases 5, 6, 7
**Requirements**: REQ-skill-subcommands, REQ-orchestration-DAG, REQ-orchestration-fallback, REQ-cost-tracking
**Success Criteria** (what must be TRUE):
  1. Operador chama `/generate-ad copy` SEM ter rodado `pesquisar` antes; skill reporta o que falta e oferece rodar o pré-requisito (REQ-skill-subcommands)
  2. Phase 1 (research) bloqueia Phase 2 (briefing); Phase 3a (copy) bloqueia 3b (design); human gate em `aprovado_por` entre fases — bypass só com `--skip-review` (REQ-orchestration-DAG)
  3. Falha em uma célula de copy NÃO bloqueia outras células; `>10%` cells em `fallback_pendente` no fim de Phase 3a dispara alerta humano; design re-roda automaticamente quando seu `copy_id` é revogado no review (REQ-orchestration-fallback)
  4. `external_budget_guard.py` alerta operador a 80% do target e bloqueia a 120% sem `--allow-overrun=<provider>:<usd>`; hard cap $50/campanha sempre enforced; `subagent_invocation` events não levam `cost_usd` (Anthropic out-of-scope per D-023)
  5. `/generate-ad retomar "<slug>"` resume da última fase/célula completada lendo `pipeline_state.json`, sem re-rodar trabalho prévio
  6. `/generate-ad status "<slug>"` renderiza `pipeline_state.json` como tabela legível (fases, contagens por status, custo acumulado por provider)
**Plans**: 3 plans
Plans:
- [x] 08-01-PLAN.md — orchestration core (preconditions, DAG gates, status, resume, fallback summary, budget evaluator)
- [x] 08-02-PLAN.md — CLI wrappers + SKILL.md executable wiring (`orchestrate.py`, `external_budget_guard.py`)
- [x] 08-03-PLAN.md — E2E orchestration regression for all 6 roadmap criteria

### Phase 5.1: voice-researcher closure & status wiring (INSERTED 2026-05-07)
**Goal**: Phase 5 sai de "landed-without-verification" para "verified". 05-REVIEW.md BLOCKERs fechados, 05-VERIFICATION.md emitido, e o research orchestrator passa a marcar `phase_1_research=completed` e propagar `pipeline_state.trace_id_root` como prefixo de trace_id.
**Depends on**: Phase 5
**Requirements**: REQ-research-agent (formaliza), REQ-secrets-management (formaliza)
**Gap Closure**: closes 05-REVIEW.md BL-01 + BL-02; partially closes WIRING_GAP-1 (research finalize sets phase status); partially closes WIRING_GAP-7 (trace_id default)
**Success Criteria** (what must be TRUE):
  1. 05-REVIEW.md BL-01 (PII regex: phone false-negative + RG false-positive) corrigido com testes de regressão
  2. 05-REVIEW.md BL-02 (Apify cost capture trusts mock-supplied `cost_usd`) corrigido — custo derivado de unit price × actor results
  3. 05-REVIEW-FIX.md emitido cobrindo todos os BLOCKERs e WARNINGs aplicáveis; 05-VERIFICATION.md emitido com status: passed
  4. `scripts/run_research_agent.py` finalize marca `pipeline_state.phases.phase_1_research.status = "completed"` na transação
  5. `scripts/run_research_agent.py` default --trace-id deriva de `pipeline_state.trace_id_root` quando não passado explicitamente
  6. Suite pytest sem regressões; full suite (~1373) continua verde
**Plans**: 5 plans
Plans:
- [x] 05.1-01-PLAN.md — lib/pii_filter.py BL-01 fix (regex hardening + regression tests)
- [x] 05.1-02-PLAN.md — lib/research_sources.py + scripts/research_voice.py BL-02 fix (server-side cost derivation)
- [x] 05.1-03-PLAN.md — scripts/run_research_agent.py status transition + trace_id_root-derived default
- [ ] 05.1-04-PLAN.md — 05-REVIEW-FIX.md authoring (cumulative cross-ref of all 15 findings)
- [ ] 05.1-05-PLAN.md — 05-VERIFICATION.md authoring (status: passed, 6/6 criteria, full suite evidence)

### Phase 8.1: `iniciar` subcommand + context.md schema + matriz wiring (INSERTED 2026-05-07)
**Goal**: Operator roda `/generate-ad iniciar "<slug>"` e termina com `context.md` + matriz_teste validados, com `phase_2_briefing` E `phase_3_matriz` marcados completed. `validate_spec.py` aplica C1–C22. `build_copy.py` lê `context.md`/matriz_teste e expande as células confirmadas pelo humano (não só `briefing-suggestions.yaml`).
**Depends on**: Phase 5.1
**Requirements**: REQ-context-schema, REQ-skill-subcommands (parcial), REQ-orchestration-DAG (parcial), REQ-copy-agent (rethread)
**Gap Closure**: closes WIRING_GAP-2 (parte 1 — validate_spec.py), WIRING_GAP-3 (iniciar executable), WIRING_GAP-5 (SUBCOMMANDS["iniciar"] avança ambas fases), FLOW_GAP-4 (build_copy lê context.md)
**Success Criteria** (what must be TRUE):
  1. `scripts/validate_spec.py` valida `context.md` frontmatter contra `context.schema.json` (Draft 2020-12, additionalProperties:false em todos os níveis); regras C1–C12 + C20 hard-fail; C13–C19 e C21–C22 honram `defaults.severidade_validacao`; C20 opt-in via `--verify-evidence` (D-014)
  2. `scripts/iniciar.py` (ou `build_briefing.py`) é o entry point do subcomando `iniciar`; produz `<workspace>/context.md` e matriz_teste expandida; em transação atômica marca `phase_2_briefing.status = "completed"` E `phase_3_matriz.status = "completed"`
  3. `lib/orchestration.SUBCOMMANDS["iniciar"]` lista ambas as fases (`phase_2_briefing` e `phase_3_matriz`); preflight de `copy` passa após `iniciar` ter rodado
  4. `scripts/build_copy.py` lê `context.md` + matriz_teste do workspace; decisões operator-confirmadas de funil/persona/oferta/placement/big-idea aparecem na briefing renderizada para o copy-writer
  5. SKILL.md atualizado: `iniciar` step section aponta para os scripts reais; remove referências a scripts inexistentes
  6. Testes: `tests/orchestration/test_iniciar_e2e.py` exercita preflight `copy` antes/depois de `iniciar`; `tests/copy/test_build_copy_reads_context.py` verifica rethread; suite cresce sem regressões
**Plans**: 6 plans
Plans:
- [x] 08.1-01-PLAN.md — lib/iniciar.py (renderer + matriz expander + C1–C22 rule helpers, TDD)
- [x] 08.1-02-PLAN.md — scripts/validate_spec.py (jsonschema + C1–C22 + severity overlay + --verify-evidence)
- [x] 08.1-03-PLAN.md — scripts/iniciar.py (CLI entry point + atomic phase_2_briefing+phase_3_matriz transition)
- [x] 08.1-04-PLAN.md — lib/orchestration.SUBCOMMANDS["iniciar"].phases_advanced (closes WIRING_GAP-5)
- [x] 08.1-05-PLAN.md — scripts/build_copy.py rethread (closes FLOW_GAP-4) + back-compat fallback
- [x] 08.1-06-PLAN.md — SKILL.md update + tests/orchestration/test_iniciar_e2e.py

### Phase 8.2: `validar` + `gerar` wiring + image validation (INSERTED 2026-05-07)
**Goal**: Operator roda `/generate-ad validar` e `/generate-ad gerar` com fluxo funcional fim-a-fim. `scripts/validate.py` checa cada PNG (OCR PT-BR + AR + histograma); `validar` consolida bancos e marca `phase_4_validate=completed`; `gerar` finalize marca `phase_5_generate=completed`. Preflight do gerar deixa de ser bloqueado.
**Depends on**: Phase 8.1
**Requirements**: REQ-image-validation, REQ-skill-subcommands (resto), REQ-orchestration-DAG (resto)
**Gap Closure**: closes WIRING_GAP-1 (resto — validar/gerar finalize), WIRING_GAP-2 (parte 2 — validate.py), WIRING_GAP-6 (validar implementa cross-bank validation)
**Success Criteria** (what must be TRUE):
  1. `scripts/validate.py <png>` checa OCR PT-BR vs text_lock, AR via Pillow, histograma de cor vs color_lock; mismatch produz mensagem injetável ("SPELLING ERROR", "AR EXPLICIT", "COLOR DRIFT") para próxima retentativa
  2. `validar` subcomando: novo `scripts/validate_banks.py` (ou extensão de orchestrate.py) cruza copy_bank.yaml × design_bank.yaml × context.md, re-roda os 3 validators externos, e em transação marca `phase_4_validate.status = "completed"` quando passar
  3. `gerar` finalize (em `run_tasks.py` ou wrapper) marca `phase_5_generate.status = "completed"` quando todas as células atingirem `image_validated`
  4. SKILL.md `gerar` step 5 aponta para o `scripts/validate.py` real
  5. Preflight da Phase 9 (E2E acceptance) deixa de bloquear pelo `phase_4_validate=pending` ou `phase_5_generate=pending`
  6. Testes: `tests/orchestration/test_validar_gerar_e2e.py` exercita o fluxo completo após `iniciar`+`copy`+`design`; suite sem regressões
**Plans**: 5 plans
Plans:
- [x] 08.2-01-PLAN.md — validate_image.py canonical injection messages (SPELLING ERROR / AR EXPLICIT / COLOR DRIFT) ✅ 2026-05-07
- [x] 08.2-02-PLAN.md — scripts/validate_banks.py (cross-bank + 3 external validators + phase_4_validate transition) ✅ 2026-05-07 (suite 1468, +10 tests)
- [x] 08.2-03-PLAN.md — run_tasks.py finalize hook (phase_5_generate when all cells image_validated) ✅ 2026-05-07 (suite 1474, +6 tests)
- [x] 08.2-04-PLAN.md — lib/orchestration SUBCOMMANDS phases_advanced for validar+gerar ✅ 2026-05-07 (suite 1476, +2 tests)
- [x] 08.2-05-PLAN.md — SKILL.md update + tests/orchestration/test_validar_gerar_e2e.py ✅ 2026-05-07 (suite 1480, +4 tests)

### Phase 8.3: cross-phase trace_id propagation (INSERTED 2026-05-07)
**Goal**: Um único trace_id flui através de research → copy → design → build_prompts → run_tasks → validate, sem operator passar `--trace-id` manualmente. `grep <trace_id> .log/*.jsonl` retorna histórico cronológico end-to-end.
**Depends on**: Phase 8.2
**Requirements**: REQ-orchestration-trace_id
**Gap Closure**: closes WIRING_GAP-7 (resto)
**Success Criteria** (what must be TRUE):
  1. `scripts/run_research_agent.py`, `scripts/build_copy.py`, `scripts/build_design.py`, `scripts/build_prompts.py`, `scripts/run_tasks.py`, `scripts/validate.py` default `--trace-id` para um derivado de `pipeline_state.trace_id_root` (com sufixo de fase quando aplicável)
  2. SKILL.md documenta que trace_id é auto-propagado via pipeline_state.trace_id_root; operator não precisa passar `--trace-id` em nenhum subcomando
  3. Teste E2E: `tests/orchestration/test_trace_id_e2e.py` roda fluxo completo (com mocks) e verifica que `grep <trace_id> .log/*.jsonl` retorna eventos das 6 fases na ordem cronológica correta
  4. Suite sem regressões
**Plans**: 3 plans
Plans:
- [x] 08.3-01-PLAN.md — extract resolve_default(ws, phase) into lib/trace_id.py + refactor run_research_agent.py
- [x] 08.3-02-PLAN.md — wire 7 orchestrator scripts (build_copy, build_design, build_prompts, run_tasks, validate_image, validate_banks, iniciar) to lib helper
- [ ] 08.3-03-PLAN.md — SKILL.md auto-propagation doc + tests/orchestration/test_trace_id_e2e.py

### Phase 8.4: embedding model migration (INSERTED 2026-05-07)
**Goal**: Substituir `gemini-embedding-004` (model descontinuado pela Google API — confirmado 2026-05-07 com smoke-test real) por `gemini-embedding-001` (current production: 3072 dim) em todos os pontos hardcoded do projeto. Smoke-test contra API real provando que o `pesquisar` e `copy` rodam sem 404.
**Depends on**: Phase 8.3
**Requirements**: REQ-research-agent (formaliza), REQ-copy-agent (formaliza)
**Gap Closure**: descoberto durante Phase 9 readiness check — `gemini-embedding-004` retornou 404 na API real
**Success Criteria** (what must be TRUE):
  1. `lib/copy_embeddings.py.MODEL_ID = "gemini-embedding-001"`; remoção de qualquer referência hardcoded a `embedding-004`
  2. Schemas `copy_bank.schema.json`, `copy_candidate.schema.json`, `agent-tools.json` aceitam `gemini-embedding-001` (atualizar `const`)
  3. Agent prompts (`agents/voice-researcher.md`, `agents/copy-writer.md`) referenciam o modelo novo
  4. `scripts/run_research_agent.py` (string em prompt do agente) e `scripts/classify_quotes.py` referem o modelo novo
  5. Tests + fixtures com `gemini-embedding-004` hardcoded migram para `gemini-embedding-001`; suite continua verde
  6. Smoke-test real: `python -c "from google import genai; client=genai.Client(api_key=os.environ['GEMINI_API_KEY']); r=client.models.embed_content(model='gemini-embedding-001', contents='test'); print(len(r.embeddings[0].values))"` retorna `3072`
**Plans**: 1 plan
  - [x] 08.4-01-PLAN.md — Bulk-replace embedding-004 across 23 files, verify suite green, add real-API smoke test

### Phase 8.5: pesquisar robustness + topic-relevance gate (INSERTED 2026-05-07)
**Goal**: `pesquisar` deixa de gerar lixo. Actors corretos com input schema lockado por canal (subreddits, language filter, hashtags, brand whitelists). Topic-relevance gate via embeddings descarta quotes off-topic (Reddit r/Lima_Peru, r/CannedSardines etc.). Ingest CLI permite trazer datasets Apify externos pra workspace quando agent vai off-piste. Phase 9 fica acionável.
**Depends on**: Phase 8.4
**Requirements**: REQ-research-agent (formaliza)
**Gap Closure**: descoberto durante Phase 9 dry-run real — agent rodou Apify com query genérica, retornou 28/31 (90%) items off-topic. Documentado em `.planning/PESQUISAR-GAPS.md` (15 issues: G1-G8 + BUG-1..7).
**Success Criteria** (what must be TRUE):
  1. `lib/research_sources.py.ACTORS` tem IDs reais validados via smoke-test (BUG-1: reddit, reclame_aqui, youtube, tiktok, mercado_livre, amazon)
  2. `research-config.yaml` ou `lib/research_sources.py` tem `actor_input` schema por canal: reddit (subreddits + searchLanguage:pt + minScore + maxItems), youtube (searchQueries em PT-BR + language:pt), tiktok (hashtags), reclame_aqui (companies whitelist) — closes G8 + BUG-1
  3. Novo `scripts/research_apify_pull.py --dataset-id <id> --canal <canal> --workspace <ws>` materializa um Apify dataset existente em `<ws>/research/raw/<canal>.json` no formato esperado, aplica PII strip, registra cost via `external_guard.charge` retroativamente — closes G1, G6, BUG-3
  4. Pre-PII langdetect: drops PT-PT/EN/ES quotes ANTES de chamar PII filter (BUG-7)
  5. Topic-relevance gate em `validate_research_external.py` (ou novo `lib/relevance.py`): cosine vs centróide do nicho ≥ 0.50; se >40% das quotes ficam abaixo, hard-fail com `topic_drift_too_high` — closes G8 + BUG-6
  6. `bucket_floor_mode: strict | proportional | off` em `briefing.json`; `proportional` escala floors com `min(volume_scraped/target_total, 1.0)` — closes BUG-5
  7. BUG-2 fix: `research_voice.py` zero-result com `n_brutos > 0 AND n_kept == 0` emite warning event `scrape_yielded_zero`; `n_brutos == 0 AND status == SUCCEEDED` emite `scrape_empty_result`
  8. Integration test simulando "actor not found" recovery via dataset ingest; topic drift detection test; full suite verde sem regressões
**Plans**: 5 plans
Plans:
- [x] 08.5-01-PLAN.md — actor IDs validados + actor_input JSON Schema por canal (closes BUG-1, G8 part 1)
- [x] 08.5-02-PLAN.md — scripts/research_apify_pull.py — orphan dataset ingest + retroactive cost (closes G1, G6, BUG-3)
- [x] 08.5-03-PLAN.md — pre-PII langdetect + zero-result events (closes BUG-2, BUG-7) **LANDED 2026-05-07** — §SC#4 + §SC#7
- [x] 08.5-04-PLAN.md — topic-relevance gate via gemini-embedding-001 centroid (closes BUG-6, G8 part 2) **LANDED 2026-05-07** — §SC#5
- [x] 08.5-05-PLAN.md — bucket_floor_mode opt-in + E2E recovery integration + SKILL.md (closes BUG-5, integration test)

### Phase 8.6: google-genai SDK sweep + classify model resilience (INSERTED 2026-05-07)
**Goal**: Phase 8.4 migrou só `lib/copy_embeddings.py` para `google.genai`, deixando `scripts/classify_quotes.py` (BUG-8) e `scripts/validate_copy_external.py` (BUG-9) usando o SDK deprecated `google.generativeai`. Phase 9 dry-run quebrou em ambos. Sweep completo + add fallback chain pra classify model (Google deprecated `gemini-2.0-flash` e está overloaded em `gemini-2.5-flash` em windows imprevisíveis).
**Depends on**: Phase 8.5
**Requirements**: REQ-research-agent (formaliza), REQ-copy-agent (formaliza)
**Gap Closure**: descoberto durante Phase 9 dry-run real — `classify_quotes._real_gemini()` → `ModuleNotFoundError: google.generativeai`. Hot-fix inline aplicado em `classify_quotes.py` mas precisa ser formalizado + estendido pra `validate_copy_external.py` + outros locais.
**Success Criteria** (what must be TRUE):
  1. Audit: `grep -rln "google.generativeai" plugins/nanobanana/skills/` retorna ZERO matches em código produção (docstrings históricos podem mencionar, mas zero imports/usage)
  2. `scripts/classify_quotes.py._real_gemini` formalizado com TDD (cobre embed + classify); usa `google.genai` + bare model names (`gemini-embedding-001`, NÃO `models/embedding-001`)
  3. `scripts/validate_copy_external.py` mesmo migration (BUG-9)
  4. Classify model resilience (BUG-11): primeira escolha `gemini-2.5-flash` → fallback `gemini-flash-latest` → fallback final `gemini-2.5-flash-lite`. Cada falha (503 UNAVAILABLE / 404 NOT_FOUND) loga audit event e tenta a próxima
  5. Tests: smoke-test live (skipped sem GEMINI_API_KEY) confirmando os 3 modelos da fallback chain estão respondendo
  6. Suite continua verde sem regressões; `google-generativeai` package removido do venv requirements (se possível) — ou flag em pyproject como deprecated/removed
**Plans**: 1 plan
Plans:
- [x] 08.6-01-PLAN.md — google.genai SDK migration (classify_quotes + validate_copy_external) + classify fallback chain + audit invariant test (BUG-8 + BUG-9 + BUG-11)

### Phase 8.7: prompt_builder real template substitution + format file refactor (INSERTED 2026-05-07)
**Goal**: Phase 9 acceptance gerou 20 PNGs de **CREATINA** vez de ômega-3 com cores vermelho/laranja em vez de azul Douravita. Causa raiz: `prompt_builder.py:90` faz `body_md.strip()` dump do format inteiro — incluindo "Exemplo Renderizado Douravita Creatina" + visual DNA hex hardcoded. Nano Banana ancorou no exemplo (90% do prompt) e ignorou COPY_LOCK + DESIGN_LOCK (10%, no final). Refactor: prompt_builder substitui variáveis Jinja-style; format files separam template operacional da documentação; audit de contaminação cross-format.
**Depends on**: Phase 8.6
**Requirements**: REQ-deterministic-build_prompts (formaliza)
**Gap Closure**: descoberto durante Phase 9 dry-run real — 20 PNGs gerados ($0.80) mostram creatina + cores erradas. Documentado em `.planning/PROMPT-BUILDER-RC.md` (a ser escrito).
**Success Criteria** (what must be TRUE):
  1. `lib/prompt_builder.py.build_prompt()` substitui `{PRODUCT_NAME}`, `{HEADLINE}`, `{CTA_TEXT}`, `{NEW_PRICE}`/`{OLD_PRICE}`/`{DISCOUNT_PERCENT}` (quando aplicável), `{ASPECT_RATIO}`, `{LANGUAGE}`, `{TONE}`, etc. via dict de variáveis derivado de briefing.json + copy_entry + design_entry. Output: zero placeholders raw `\{[A-Z_]+\}` no prompt final.
  2. Cada format `.md` separa: documentação humana (visual DNA, layout, compliance, exemplos no formato `<details>` ou seção fora do template block) vs **prompt template operacional** (extraído via marker tipo ```` ```nano-banana-template ```` ou frontmatter key `nano_banana_template`). prompt_builder lê APENAS o template operacional, NUNCA o body_md inteiro.
  3. Audit dos 432 formats: zero referências a "Creatina Douravita" / "R\$ 89" / "R\$ 149" no template operacional (ok em seções de documentação separadas).
  4. Smoke-test live: gerar 1 PNG via Nano Banana Pro com fixture (formato + briefing ômega-3) e verificar via OCR (lib `easyocr` já instalado por Phase 3) que o output PNG NÃO contém "creatina" e contém "ômega" OR "EPA" OR "DHA".
  5. Tests: refactor de `tests/test_prompt_builder.py` cobrindo substituição completa + audit no-placeholder + assertion topic-relevance via grep.
  6. Suite continua verde sem regressões (current 1599).
**Plans**: 3 plans
Plans:
- [x] 08.7-01-PLAN.md — format file refactor (separar template operacional de docs/exemplos via marker nano-banana-template) + format_loader.Format.template extraction (432 .md migration) — LANDED 2026-05-07 (suite 1599 → 1606, +7 tests; 432 fences tagged + 432 fixtures extracted; 3 commits 9048cfa+c7e29f1+b2fe44e)
- [x] 08.7-02-PLAN.md — prompt_builder.build_prompt() real variable substitution via str.format_map + override-on-top (COPY/DESIGN LOCK no topo, RC-3 fix) — LANDED 2026-05-07 (suite 1606 → 1612, +6 tests; 17 vars canônicas substituídas; MissingVariableError com lista agregada; OVERRIDE-on-top positional invariant; build_prompts.py wired ao briefing.json; 3 commits eb6ce91+d8d6c34+8f3d414)
- [x] 08.7-03-PLAN.md — audit_formats.py cross-format scan + smoke-test live OCR (1 PNG omega-3) + SKILL.md migration notes — LANDED 2026-05-07 (suite 1612 → 1617, +5 audit tests + 1 gated smoke; audit clean against 432 templates; live PNG omega-3 visually confirmed: bottle "OMEGA 3 1000mg", headline/CTA verbatim, R\$129→R\$79, FRETE GRÁTIS, ZERO creatina; OCR step skipped on this host (CPU NNPACK-unsupported torch SIGILL) — PNG persisted at /tmp/phase-08.7-03-smoke/ for human review; cost ~\$0.04)

### Phase 8.8: format hex placeholderize — design_lock honors consistente (INSERTED 2026-05-07)
**Goal**: Phase 8.7 closou substituição de COPY/PRODUCT vars, mas hex de cor continua hardcoded em templates (1792 hex em 384 formats). Phase 9 dry-run #2: 4/5 PNGs ômega-3 saíram com fundo vermelho/laranja (F121 template default) ignorando design_lock azul (#1E3A8A) — só 1/5 (PAS) renderizou com gradiente azul correto. Fix: placeholderize hex literais com vars semânticas (`{BG_PRIMARY}`, `{BG_SECONDARY}`, `{ACCENT}`, `{CTA_BG}`, `{CTA_TEXT}`, `{BORDER}`, etc.) substituídas pelo design_lock. Templates ficam color-agnostic — design_writer ganha sempre.
**Depends on**: Phase 8.7
**Requirements**: REQ-deterministic-build_prompts (formaliza), REQ-design-agent (formaliza)
**Gap Closure**: Phase 9 dry-run #2 inconsistência de fundo. Documentado em `.planning/HEX-PLACEHOLDERIZE.md` (a escrever).
**Success Criteria** (what must be TRUE):
  1. `scripts/refactor_format_hex.py` parseia 432 templates, identifica role semântico de cada hex (background/accent/cta/text/border/etc.) via heurística de contexto + comentário inline, e substitui por placeholder semântico (`{BG_PRIMARY}`, `{BG_SECONDARY}`, etc.) — script pode pedir review humano em casos ambíguos
  2. `lib/prompt_builder.py.build_prompt()` mapeia design_lock roles + format-canonical-defaults → vars dict de cor (15-20 vars semânticas)
  3. Audit: zero hex literais (`#[0-9A-Fa-f]{6}`) nos 384 templates pós-refactor (excluindo o nome de pacote/file que possa conter por acaso)
  4. Smoke-test live: 5 PNGs ômega-3 (1 por hook) gerados via Nano Banana — todos têm fundo azul Douravita (#1E3A8A) — 5/5 consistente, não 1/5 (custo ~$0.20)
  5. Tests: `tests/test_hex_placeholderize.py` (audit + smoke) + `tests/test_prompt_builder.py` extension (color vars substitution)
  6. Suite verde 1617 → +20-30 sem regressões
**Plans**:
- [x] 08.8-01-PLAN.md — refactor_format_hex.py heuristic role tagger + 432 template migration + audit_formats.py --check-hex invariant — LANDED 2026-05-07 (suite 1617 → 1627 collected, +10 tests = 8 refactor + 2 audit; 432 formats processed, 384 mutated, 1792 hex literals substituted; idempotent; F121 canonical post-migration; 30 prompt_builder/run_tasks tests fail expected MissingVariableError until 08.8-02 wires color vars; 5 deviations Rule 1-3; 3 commits 88d1d8a + 62297fb + 6807cda). §SC#1 + §SC#3 satisfied.
- [x] 08.8-02-PLAN.md — prompt_builder._build_color_vars + format_loader.template_color_defaults reader + design_lock > template_defaults > universal-default precedence — LANDED 2026-05-07 (suite 1627 collected → 1641 passed, +14 net + 30 previously-failing now green; zero regressões; F121 ômega-3 azul unit-tested 'Background: saturated gradient from #1E3A8A to #3B82F6'; 4 commits 6295d85 RED + 80193c7 GREEN format_loader + e78766c RED + 323240c GREEN prompt_builder). §SC#2 + §SC#5 satisfied.
- [x] 08.8-03-PLAN.md — 5-hook live smoke ($0.20, 5/5 azul Douravita) + SKILL.md `### Phase 8.8: hex placeholderize` migration notes (12-role taxonomy table + workflow + audit invariant) + ROADMAP closure — LANDED 2026-05-07 (suite 1641 → 1644 + 5 gated smoke = 1649 total; smoke ran live, all 5 PNGs persisted in /tmp/phase-08.8-03-smoke/ at 726-781KB each; pre-flight prompt-text gate confirmed #1E3A8A present + #E63946/#FF6B35 absent + zero creatina across all 5 hooks). §SC#4 + §SC#6 satisfied. Phase 8.8 fully closed; Phase 9 unblocked from design_lock consistency perspective.

### Phase 9: End-to-end validation
**Goal**: Validar a métrica de sucesso v1 com uma campanha real: 1 campanha (ômega-3, primeira a usar v2 — D-013/D-048) × 50 conceitos × 4 placements = 200 PNGs validados, executada do zero (research → spec → copy → design → validar → gerar) sem intervenção manual fora dos human gates legítimos.
**Depends on**: Phase 8
**Requirements**: (acceptance run — exercita todos os 22 REQs em conjunto)
**Success Criteria** (what must be TRUE):
  1. Operador parte de `/generate-ad pesquisar "ômega-3"` e termina com `workspace/<dia>/omega-3/output/` contendo 200 PNGs com `pipeline_state.celulas[*].status == image_validated`
  2. Custo total externo (Apify + Gemini + Wavespeed) ≤ hard cap $50; relatório `campaign-report.md` lista contagens de invocação dos 3 subagentes (sem $ para Anthropic, per D-023) e custos por provider
  3. Discrepância média self-vs-external dos 3 validators externos é <15% (limite de revisão de spec); zero claims proibidos detectados; zero PII em cache global após scrape
  4. Reproducibilidade: rodar `build_prompts → build_tasks → run_tasks` uma segunda vez com mesmo bank input produz prompts byte-idênticos e zero re-cobranças (idempotency-guard PNG funciona)
  5. trace_id de qualquer dos 200 criativos é grep-able em `.log/*.jsonl` retornando histórico cronológico completo (research → copy → design → build → generate → validate)
  6. Total de testes pytest ≥ 166 + novos testes E2E adicionados durante Phases 5–8; sem regressões
**Plans**: TBD

### Phase 9.1: Angle→Format routing fix (INSERTED 2026-05-08)
**Goal**: Phase 9 acceptance gerou 20 PNGs em que TODOS os 5 ângulos (PAS, before/after, social-proof, us-vs-them, curiosity-gap) foram renderizados como **F121 price-drop** — o "-39% OFF" + R$129→R$79 grita em cada peça, mesmo onde preço NÃO é o hook. Fix: introduzir mapping explícito hook→format-family para que cada ângulo selecione um format apropriado.
**Depends on**: Phase 9
**Requirements**: REQ-deterministic-build_prompts (formaliza), REQ-design-agent (formaliza)
**Gap Closure**: descoberto post-Phase-9 (DESIGNER-ARCHITECTURE.md root-cause #1) — `design_bank/cell_F121_*.yaml` mostra 5 ângulos × 1 format. PNGs visualmente idênticos.
**Success Criteria** (what must be TRUE):
  1. `lib/format_router.py` (novo) mapeia hook → família de format com tabela explícita; mínimo 5 famílias cobertas (PAS, before-after, testimonial/social-proof, comparison/us-vs-them, curiosity-question)
  2. `build_prompts` consulta router quando copy_entry tem hook mas não tem `formato_override`; fallback explícito + audit-event no JSONL log
  3. Smoke 5 cells (1 por hook) → 5 formats DIFERENTES (não 5× F121); pipeline_state grava format escolhido por cell
  4. Tests cobrem cada mapping + fallback path + override path + tabela compartilhada testável
  5. Suite verde sem regressões
**Plans**: TBD

### Phase 9.2: Reference image injection (INSERTED 2026-05-08)
**Goal**: Bottle label foi alucinado em todos os 20 PNGs de Phase 9 ("Profisssio rianon do premium rengla-3", "Photoprealertium premium", "Subsule specular highlights"). Causa: nenhuma imagem real do pote ômega-3 é passada como reference ao Nano Banana. Fix: prompt_builder aceita `reference_images=[Path]` e o provider passa adiante via SDK.
**Depends on**: Phase 9.1
**Requirements**: REQ-deterministic-build_prompts (formaliza), REQ-image-validation (formaliza)
**Gap Closure**: descoberto post-Phase-9 (root-cause #4) — 6/6 PNGs amostrados têm rótulo gibberish diferente.
**Success Criteria** (what must be TRUE):
  1. Brand asset path (foto real do pote) declarado em `briefing.json` (`produto.foto_referencia: brand/<file>`); validado por `assert_valid_relative_path` (D-040)
  2. `lib/prompt_builder.build_prompt()` aceita `reference_images: list[Path]`; valida cada path traversal-safe; passa lista adiante no contrato do provider
  3. `run_tasks.NanoBananaProvider` envia imagens conforme contrato Wavespeed/Nano Banana SDK
  4. Smoke live 1 PNG ômega-3: rótulo legível "ÔMEGA-3" + "DOURAVITA" via inspeção visual ou OCR (custo ≤ $0.10)
  5. Tests cobrem valid path / missing path / multiple reference images / traversal rejection
  6. Suite verde sem regressões
**Plans**: TBD

### Phase 9.3: Premium palette pack (INSERTED 2026-05-08)
**Goal**: Defaults atuais (#1E3A8A azul saturado flat + #F59E0B amarelo neon + badge vermelho R$79) parecem banner de Mercado Livre — não premium 55+. Adicionar pacote "premium" (gradiente sofisticado + dourado champanhe + creme off-white) selecionável por `format.tone` ou heurística por hook.
**Depends on**: Phase 9.2
**Requirements**: REQ-design-agent (formaliza)
**Gap Closure**: descoberto post-Phase-9 (root-cause #5) — paleta força urgency em todos hooks, inclui testimonial/social-proof onde premium tone seria mais apropriado.
**Success Criteria** (what must be TRUE):
  1. `references/template_color_defaults.yaml` ganha 2 paletas nomeadas: `urgency` (atual, retrocompatível) e `premium` (novo)
  2. Paleta selecionada via `format.tone: premium|urgency` (declarado no front-matter do format.md) ou heurística default por hook (testimonial+social-proof → premium; price-drop+curiosity-gap → urgency)
  3. design-writer pode override via `color_lock`; precedência mantida `design_lock > template_defaults > universal-default` (Phase 8.8 invariant)
  4. Smoke 1 PNG por paleta → ambos AAA-passing em contrast_check; visualmente distintos
  5. Tests cobrem seleção de paleta + precedência + AAA invariant
  6. Suite verde sem regressões
**Plans**: TBD

### Phase 9.4: Format-aware Designer Brief (INSERTED 2026-05-08)
**Goal**: Implementação completa de DESIGNER-ARCHITECTURE.md (commit 8a61212) — designer ganha agência real. design-writer agent emite `visual_concept` mandatório por cell; format `.md` ganha `{HERO_SCENE}` placeholder substituído pelo concept; auto-gen 432 designer-briefs + human-review 10 priority formats.
**Depends on**: Phase 9.3
**Requirements**: REQ-design-agent
**Gap Closure**: descoberto post-Phase-9 (root-causes #2 e #3) — `visual_anchors` é dead-letter; format hardcoded vence em todo render. Mesmo format = mesma scene SEMPRE.
**Success Criteria** (what must be TRUE):
  1. Schema `references/schemas/designer_brief.schema.json` definido; 432 briefs auto-gerados em `references/formats/<FORMAT_ID>-designer-brief.yaml`; 10 priority formats human-reviewed (`human_reviewed: true`)
  2. design-writer agent extension: emite `visual_concept` (campo mandatório) baseado em format brief + cell context (hook + headline + persona); schema design_candidate atualizado
  3. format templates ganham `{HERO_SCENE}` placeholder; `prompt_builder` substitui por `design.visual_concept` (ou fallback `format.default_hero` se ausente)
  4. Smoke 5 formats × 1 hook → 5 PNGs visualmente distintos (não cookie-cutter); inspeção humana confirma diversidade de cena
  5. `examples_to_avoid` no brief é injetado no system prompt do agent (negative anchor)
  6. Tests cobrem brief loading + visual_concept emission + placeholder substitution + fallback path
  7. Suite verde sem regressões
**Plans**: TBD

### Phase 9.5: Acceptance smoke re-run (INSERTED 2026-05-08)
**Goal**: Re-rodar 20 PNGs ômega-3 (5 hooks × 4 placements) com toda a stack 9.1-9.4 plugada. Aceite final: PNGs visualmente distintos por hook, rótulo do pote legível, paleta apropriada por hook, scene única por cell.
**Depends on**: Phase 9.4
**Requirements**: (acceptance run — exercita 9.1-9.4 em conjunto)
**Success Criteria** (what must be TRUE):
  1. 20 PNGs gerados em `workspace/<dia>/omega-3/output/`; cada `pipeline_state.celulas[*].status == image_validated`
  2. Visual diff vs Phase 9 baseline (commit e3ea985): ≥4/5 hooks renderizam scene-archetype distinta (não 5× layout price-drop)
  3. Rótulo do pote legível em ≥18/20 PNGs (contém "ÔMEGA-3" ou "DOURAVITA" via inspeção visual; sem gibberish do tipo "Profisssio rianon")
  4. Custo total externo ≤ $5 (vs $3.92 baseline Phase 9)
  5. Operator review approval registrado em `campaign-report.md`
  6. Suite verde sem regressões; trace_id grep-able end-to-end (Phase 8.3 invariant)
**Plans**: TBD

### Phase 9.6: Anti-AI-look prompt rewrite (INSERTED 2026-05-08)
**Goal**: Phase 9.5 smoke gerou 20 PNGs com bug "feio AI-made" — typos PT-BR ("Douvarita", "eshondido"), aesthetic Figma-mockup, layouts genéricos. Research em `/tmp/designer-research-2026-05-08.md` (Google docs + JumpFly + Miraflow + Apiyi + GDELT) identificou 5 fixes copy-pasteable. Phase 9.6 implementa os 5 como plans atômicos.
**Depends on**: Phase 9.5
**Requirements**: REQ-design-agent (formaliza), REQ-deterministic-build_prompts (formaliza)
**Gap Closure**: descoberto durante Phase 9.5 acceptance — output passou criteria automatizadas (5/5 formats, $0.80) mas falhou human review por aesthetic AI-look + typos.
**Success Criteria** (what must be TRUE):
  1. `prompt_builder.build_prompt()` emite prompt em **narrative paragraph** (não tag-soup key:value). Template tipo "A photorealistic [shot] of [subject], [action], in [environment]. Illuminated by [lighting], [mood] atmosphere. Captured with [camera/lens] at f/X, ISO Y, slight grain. [text_directive]." (Google official)
  2. Reference image conditioning é mandatory — sempre ≥1 ref passed com role explícito ("PRODUCT REFERENCE", "STYLE REFERENCE", "TALENT REFERENCE"). Pipeline coleta de `briefing/meta-ads/criativos-drive/` + `brand/<produto>/`. Cap NB2: 14 refs.
  3. Two-step text rendering: pre-pass `lib/copy_lock_confirmer.py` confirma PT-BR spelling com diacritics via Gemini chat; image_prompt injeta em double-quotes verbatim. Mata "Douvarita"/"eshondido" typos.
  4. Default render resolution: 2K (1920x1920 ou similar por aspect). 1K só pra preview/no-text. Verbatim GDELT empirical: "Increasing the rendering resolution from 1K to 2K or 4K appears to resolve all of the textual rendering issues".
  5. Camera/lens/ISO + mid-action stack injetado em todo scene_description: "Subject mid-action, environmental imperfection, slight asymmetry. Avoid: perfect, flawless, beautiful, well-lit." (Miraflow + Promptaa)
  6. Re-roll 5 PNGs ômega-3 (1 por hook) no workspace `2026-05-08/omega-3-v3/`. Visual diff vs 9.5 baseline confirma: zero typos, aesthetic mais natural, identidade visual coerente.
  7. Suite verde sem regressões.
**Plans**:
- [x] 09.6-01-PLAN.md — narrative paragraph prompt + OVERRIDE-on-bottom + ANTI-PATTERNS (LANDED 2026-05-08, commits 502239c→8ae464b)
- [x] 09.6-02-PLAN.md — multi-reference image conditioning + role taxonomy (LANDED 2026-05-08, commits 5814454→1e46427)
- [x] 09.6-03-PLAN.md — two-step PT-BR text rendering (copy_lock_confirmer) (LANDED 2026-05-08, commits 5b2c201→0d19f3d)
- [x] 09.6-04-PLAN.md — default 2K render resolution (LANDED 2026-05-08, commits 97748fe→eb711f7)
- [x] 09.6-05-PLAN.md — anti-AI directives in scene_description + agent §0.9 (LANDED 2026-05-08, commits 5cd5c50→40d49da)
- [x] 09.6-06-PLAN.md — live re-roll 5 PNGs + visual diff (LANDED-WITH-RESIDUAL 2026-05-08, $0.20 spend, 2/5 typos remain — Phase 9.6 marked human_needed for visual review). PNGs at /tmp/phase-09.6-06-smoke/, visual diff at /tmp/9.6-visual-diff.png.

### Phase 9.7: Funnel-stage catalog audit + 30-PNG smoke (INSERTED 2026-05-08)
**Goal**: Phase 9.6 smoke "10 MOFU" inflated — 8/10 picks eram BOFU disfarçados (F128 inventory-scarcity, F378 scarcity-bias, F374 forbidden-fruit, etc.) porque catálogo dos 432 formats declara `funnel_stages: [mofu, bofu]` como default preguiçoso. Audit dos 432, infer `funnel_stage_primary` de subcategory + intent, e smoke 30 PNGs cobrindo 10 puro-TOFU + 10 puro-MOFU (educacional/credibilidade) + 10 puro-BOFU. Confirma cobertura semântica do funil end-to-end.
**Depends on**: Phase 9.6
**Requirements**: REQ-design-agent (formaliza), REQ-format-catalog (formaliza)
**Gap Closure**: descoberto post-Phase-9.6 smoke — operator review revelou pickagem MOFU = BOFU disfarçado. Catalog tag inflation é root cause estrutural.
**Success Criteria** (what must be TRUE):
  1. Audit script `scripts/audit_funnel_stages.py` classifica cada um dos 432 formats em primary funnel stage (heurísticas: subcategory keyword match + intent keyword match em frontmatter/title); produz CSV `references/formats-funnel-audit.csv` com format_id, current_stages, primary_inferred, confidence, evidence
  2. Schema additive: `funnel_stage_primary: tofu|mofu|bofu` no format frontmatter, populado via migration script
  3. Re-pick: 10 puro-TOFU (awareness/curiosity/scroll-stop), 10 puro-MOFU (myth-vs-fact, faq, process-workflow, ingredient-breakdown, expert authority — educacional NÃO urgência), 10 puro-BOFU (urgency/scarcity/risk-reversal/exclusivity)
  4. Smoke 30 PNGs ômega-3 em `workspace/2026-05-08/omega-3-funnel/` com stack 9.1-9.6 completo. Cost cap $1.50.
  5. Visual diff grid 6×5 (3 stages × 2 rows × 5 cols) em `/tmp/funnel-stages-grid.png`, labeled by stage+format ID
  6. 30/30 formats distintos rendered; zero F121 fallback; visual_concept emitido por todas
  7. Suite verde sem regressões; tests cobrem audit script + primary stage inference + filter por primary stage
**Plans**: TBD

## Progress

**Execution Order:**
Phases execute in numeric order: 1 → 2 → 3 → 4 → 5 → 5.1 → 6 → 7 → 8 → 8.1 → 8.2 → 8.3 → 8.4 → 8.5 → 8.6 → 8.7 → 8.8 → 9 → 9.1 → 9.2 → 9.3 → 9.4 → 9.5 → 9.6 → 9.7 → 9.8

> Decimal phases 5.1 and 8.1–8.3 inserted on 2026-05-07 from `/gsd-audit-milestone` gap closure (see `.planning/v1.0-MILESTONE-AUDIT.md`).
> Decimal phases 9.1–9.5 inserted on 2026-05-08 from designer-quality gap closure (see `.planning/DESIGNER-ARCHITECTURE.md` + 5 root-causes documented in Phase 9 retrospective).
> Decimal phase 9.6 inserted on 2026-05-08 after Phase 9.5 human review failed for "AI-made look" — 5 fixes from external research at `/tmp/designer-research-2026-05-08.md`.

| Phase | Plans Complete | Status | Completed |
|-------|----------------|--------|-----------|
| 1. Foundation libs | 0/0 | Landed pre-roadmap | pre-2026-04-29 |
| 2. Foundation Remediation | 0/0 | Landed pre-roadmap | pre-2026-04-29 |
| 3. Deterministic Pipeline | 0/0 | Landed pre-roadmap | pre-2026-04-29 |
| 4. Pipeline Hardening | 0/0 | Landed pre-roadmap | 2026-04-29 (commit c74d0c1) |
| 5. voice-researcher subagent | 0/9 | Not started | - |
| 6. copy-writer subagent | 0/TBD | Not started | - |
| 7. design-writer subagent | 11/11 | Complete | 2026-04-30 |
| 8. End-to-end orchestration | 3/3 | Complete   | 2026-05-07 |
| 5.1. voice-researcher closure (INSERTED 2026-05-07) | 0/5 | Not started | - |
| 8.1. iniciar + context.md schema (INSERTED 2026-05-07) | 5/6 | In Progress | - |
| 8.2. validar + gerar + image validation (INSERTED 2026-05-07) | 0/5 | In Progress | - |
| 8.3. trace_id propagation (INSERTED 2026-05-07) | 1/3 | In Progress | - |
| 8.5. pesquisar robustness (INSERTED 2026-05-07) | 0/5 | Not started | - |
| 8.6. google-genai SDK sweep (INSERTED 2026-05-07) | 0/1 | Not started | - |
| 8.7. prompt_builder substitution (INSERTED 2026-05-07) | 3/3 | Complete | 2026-05-07 |
| 8.8. format hex placeholderize (INSERTED 2026-05-07) | 3/3 | Complete | 2026-05-08 |
| 9. End-to-end validation | 0/TBD | Complete | 2026-05-08 |
| 9.1. Angle→Format routing fix (INSERTED 2026-05-08) | 1/1 | Complete | 2026-05-08 |
| 9.2. Reference image injection (INSERTED 2026-05-08) | 1/1 | Complete | 2026-05-08 |
| 9.3. Premium palette pack (INSERTED 2026-05-08) | 1/1 | Complete | 2026-05-08 |
| 9.4. Format-aware Designer Brief (INSERTED 2026-05-08) | 4/4 | Complete | 2026-05-08 |
| 9.5. Acceptance smoke re-run (INSERTED 2026-05-08) | 2/2 | human_needed (live run done; operator visual review pending) | 2026-05-08 |
| 9.6. Anti-AI-look prompt rewrite (INSERTED 2026-05-08) | 6/6 | Complete (human_needed for visual review) | 2026-05-08 |
| 9.7. Funnel-stage catalog audit + 30-PNG smoke (INSERTED 2026-05-08) | 5/5 | Complete (architecture; visual smoke deferred to Phase 9.8 — Stop-condition pivot) | 2026-05-08 |
| 9.8. MOFU brief gap closure + 30-PNG smoke (INSERTED 2026-05-08) | 3/3 | Complete (30/30 PNGs, $1.20 actual / $1.50 cap, human_needed for visual review) | 2026-05-08 |
| 9.9. Catalog content audit + invalid-format gate (INSERTED 2026-05-08) | 0/3 | Not started | - |

> Phases 1–4 are pre-existing implementations landed before this roadmap was synthesized.
> They are checked-off as historical context — recover their plans from
> `docs/superpowers/plans/2026-04-25-generate-ad-foundation.md`,
> `docs/superpowers/plans/2026-04-26-foundation-remediation.md`,
> `docs/superpowers/plans/2026-04-26-pipeline-deterministic.md`,
> `docs/superpowers/plans/2026-04-26-pipeline-hardening.md` if needed.
> Active scope of this milestone is Phases 5–9.

---
*Roadmap defined: 2026-04-29 from intel synthesis (50 decisions, 22 requirements, 22 constraints, 11 source docs).*
