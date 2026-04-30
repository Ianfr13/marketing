# Requirements: generate-ad

**Defined:** 2026-04-29
**Core Value:** Tirar a criatividade do caminho crítico — humano revisa apenas a spec; prompts são substituição mecânica; tasks são granulares por arquivo; validação de imagem é por regra (OCR/histograma/AR), nunca visual.

> Source: synthesized from `.planning/intel/requirements.md` (22 requirements derived from 9 SPEC + 2 DOC). Each REQ retains source traceability via `Source:` line. IDs preserved verbatim (REQ-* form, not normalized to CAT-NN — kept stable so plans/specs cross-reference cleanly).

## v1 Requirements

### Skill UX

- [x] **REQ-skill-subcommands** — `/generate-ad` expõe 8 subcomandos explícitos (`pesquisar`, `iniciar`, `copy`, `design`, `validar`, `gerar`, `status`, `retomar`); cada um valida pré-condições de `pipeline_state.json` / `context.md.campanha.status` antes de rodar
  - Source: SKILL.md; DESIGN.md §11; D-008
  - Acceptance: out-of-order calls reportam o que falta e oferecem rodar o pré-requisito faltante

### Subagentes (Phase 0–3 do pipeline)

- [x] **REQ-research-agent** — voice-researcher orquestra Apify+Gemini e sintetiza 7 saídas (voz_cliente, objecoes, concorrencia, vocabulario, metaforas, research-report, briefing-suggestions); cache global ≤90 dias; LGPD strip de PII
  - Source: research-agent.spec.md §1–§3; ORCHESTRATION.md §2 Phase 1
- [ ] **REQ-copy-agent** — copy-writer preenche copy_bank por célula `(persona × hook × framework × formato_familia × placement)` com `rastreabilidade` obrigatória (vocabulario_in tokens + quotes_inspiradoras IDs); auto-validação honesta (mentir = discrepância e re-roda)
  - Source: copy-agent.spec.md §1, §3, §5; ORCHESTRATION.md §2 Phase 3a
- [x] **REQ-design-agent** — design-writer emite `color_lock` + `typography` (descritiva) + `visual_anchors` por `(formato × hook × copy_id)` — NÃO por placement (P0.6/D-026); composição vem determinística do format schema
  - Source: design-agent.spec.md §1, §3, §5; DESIGN.md §0.4 P0.6

### Schema & Validação

- [ ] **REQ-context-schema** — `validate_spec.py` valida `context.md` frontmatter contra `context.schema.json` (Draft 2020-12, additionalProperties:false em todos os níveis); 22 regras C1–C22 com severidade configurável para C13–C19; C1–C12 + C20 hard-fail
  - Source: DESIGN.md §4; ORCHESTRATION.md §2; D-014 (C20 opt-in via `--verify-evidence`)
- [ ] **REQ-image-validation** — `validate_image.py` roda OCR (easyocr) + AR (Pillow) + histograma de cores + PT-BR check em cada PNG; falhas injetam mensagem ("SPELLING ERROR", "AR EXPLICIT", "COLOR DRIFT") na próxima retentativa
  - Source: DESIGN.md §7

### Pipeline Determinístico

- [ ] **REQ-deterministic-build_prompts** — `build_prompts.py` lê context+copy_bank+design_bank+`<formato>.md/.schema.json` e emite 1 .txt por criativo via substituição mecânica; mesmo input = output byte-idêntico; zero LLM
  - Source: DESIGN.md §7; pipeline-deterministic plan; pipeline-hardening plan
- [ ] **REQ-deterministic-build_tasks** — `build_tasks.py` emite `tasks.md` com 1 task por (build-prompt, generate, validate) por criativo; idempotente (preserva `[x]`/`[!]` em re-run); rejeita IDs duplicados explicitamente
  - Source: DESIGN.md §7; pipeline-deterministic plan Task 5+
- [ ] **REQ-deterministic-run_tasks** — `run_tasks.py` é executor resumível: workspace-flock, idempotency-guard via PNG magic+IEND, SyncExternalGuard com breaker persistido, atomic per-task tasks.md update; exit 3 > exit 1
  - Source: DESIGN.md §7; pipeline-hardening plan
- [ ] **REQ-fixtures-and-providers** — `tests/fixtures/{copy_bank,design_bank,context}.minimal.yaml` + `MockImageProvider` permitem rodar build_prompts→build_tasks→run_tasks→validate_image E2E sem invocar subagentes
  - Source: pipeline-deterministic plan

### Foundation libs

- [ ] **REQ-foundation-pipeline_state** — `pipeline_state.json` per workspace, escrito exclusivamente via `PipelineState.transaction()`; atomic write + flock + checksum; cell statuses cobrem `drafted → image_validated`; lock TTL 5min
  - Source: DESIGN.md §0.4 P0.5; foundation plan; foundation-remediation
- [ ] **REQ-foundation-conventions** — `lib/conventions.py` expõe regex constants + `assert_valid_*` para slugs/IDs/trace_id/relative_path + dois phase namespaces (`assert_valid_pipeline_phase` vs `assert_valid_log_phase`)
  - Source: foundation plan §3, §11; D-032; D-040
- [ ] **REQ-foundation-logger** — `lib/logger.py` escreve JSONL fragments por `<workspace>/.log/<topic>.jsonl/<fragment>`, merge sob demanda via flock; todo evento carrega `trace_id`
  - Source: foundation plan §6; foundation-remediation T4–T6
- [ ] **REQ-foundation-external_guard** — `AsyncExternalGuard` (in-mem) + `SyncExternalGuard` (persiste breaker em `<workspace>/.lock/breaker_state.json`); charges via pipeline_state.transaction; 80% warn / 120% block / `--allow-overrun`
  - Source: foundation plan §8–§9; D-027, D-034
- [ ] **REQ-foundation-metrics** — `metrics.py` + CLI `pipeline_metrics.py` calculam `discrepancy_rate`, `retry_rate`, `fallback_rate`, `cost_per_campaign`, `latency_p50/p95/p99` per phase a partir de `.log/*.jsonl`; read-only, sem flock
  - Source: foundation plan §6.5; ORCHESTRATION.md §12

### Orquestração

- [x] **REQ-orchestration-DAG** — Phase 1 bloqueia 2; Phase 3a bloqueia 3b; cada subagent phase seguida de external validator + human gate; `--skip-review` só para regression, nunca prod
  - Source: ORCHESTRATION.md §1
- [x] **REQ-orchestration-fallback** — 3 níveis: internal retry → fallback nível 1 (cache stale / hook diff / template padrão) → fallback nível 2 (`fallback_pendente: true`) → fallback nível 3 (manual humano); >10% em fallback_pendente dispara alerta
  - Source: ORCHESTRATION.md §4; D-004
- [ ] **REQ-orchestration-prompt-injection** — defesa em 4 camadas: (1) spec instrui imunidade, (2) wrap untrusted content em `<quote_data>` etc., (3) sanitize quotes em research-agent, (4) external validator flagra outputs suspeitos
  - Source: ORCHESTRATION.md §7; agent specs §0.3; D-020
- [ ] **REQ-orchestration-trace_id** — único trace_id (`<slug>-<persona>-<hook>-<framework>-<formato_familia>-<placement>-<ts>`) flui através de `.log/*.jsonl`, prompt filenames, PNG iTXt chunk, pipeline_state, copy_bank, design_bank
  - Source: ORCHESTRATION.md §15; D-028

### Operacional

- [x] **REQ-cost-tracking** — plugin contabiliza `$` SOMENTE para Apify/Gemini/Wavespeed; Anthropic absorvido pelo Claude Pro/Max (out-of-scope per D-023); 80% alert / 120% block / hard cap $50
  - Source: DESIGN.md §0.3.5; ORCHESTRATION.md §16; D-023, D-027
- [x] **REQ-secrets-management** — APIFY_TOKEN, Gemini key, Wavespeed key todos no Infisical (global project para tokens pessoais); auto-export via SessionStart hook; nunca hardcoded, nunca .env real
  - Source: D-010; CLAUDE.md project policy
- [ ] **REQ-tdd-coverage** — toda mudança de comportamento red-green-commit; baselines: Foundation 90 → Remediation 117 → Deterministic 160 → Hardening 166+; sem regressões; `pytest filterwarnings = ["error"]`; Conventional Commits
  - Source: foundation plan + remediation + deterministic + hardening — Conventions sections

## v2 Requirements

Não há v2 explícito ainda. Itens "Future Extensions" (DESIGN.md §10) que ficam fora do v1 mas são reconhecidos:

### Future Extensions

- **EXT-fb-ads-library** — Facebook Ads Library competitive scrape via Scrape Creators API
- **EXT-quote-embeddings-search** — busca semântica em quotes ("me dá quotes que falam de força sem mencionar academia")
- **EXT-big-idea-ranking** — gen 5 candidatos + validador ranqueia automaticamente
- **EXT-historical-reuse** — `references/campanhas-passadas/` para reuso entre campanhas
- **EXT-playbook-md-cache** — autoria de `playbook.md` para atingir 85% cache_control hit rate (D-050)
- **EXT-scan-formats-432** — scan_formats.py + 12 family bases + revisão de 432 schemas (D-012)
- **EXT-anvisa-detailed** — RDC 27/2010 detalhado + per-category allowlist (D-047 — operator-overruled, mas pode voltar)

## Out of Scope

Exclusões explícitas para esta milestone v1.

| Feature | Reason |
|---------|--------|
| Migration de creatina-douravita (2128 imgs) | D-048: campanha em voo permanece informal; ômega-3 é a primeira campanha v2 |
| Tracking de custo Anthropic | D-023: plugin é Claude Code; custo absorvido pelo Pro/Max e visível no Console — fora do plugin |
| ANVISA detalhado / per-category allowlist | D-047: operator overruled os 3 reviewers; risco regulatório explicitamente assumido |
| 432 format schemas hand-authored | D-012: scan_formats.py + revisão de 12 bases + 30 atípicos é a estratégia, mas execução fica para EXT-scan-formats-432 |
| playbook.md authoring para reduzir custo | D-050 / Operator resolution 2026-04-29: cache savings medidos pós-implementação, não pré-comprometidos |
| FB Ads Library scrape, embeddings semantic search, big idea ranking | DESIGN.md §10: futuras extensões reconhecidas mas fora desta milestone |

## Traceability

Mapeamento gerado durante criação do roadmap (2026-04-29). Cada REQ mapeia para exatamente 1 phase.

| Requirement | Phase | Status |
|-------------|-------|--------|
| REQ-foundation-pipeline_state | Phase 1 | Pending |
| REQ-foundation-conventions | Phase 1 | Pending |
| REQ-foundation-logger | Phase 1 | Pending |
| REQ-foundation-external_guard | Phase 1 | Pending |
| REQ-foundation-metrics | Phase 1 | Pending |
| REQ-tdd-coverage | Phase 1 | Pending |
| REQ-orchestration-trace_id | Phase 2 | Pending |
| REQ-deterministic-build_prompts | Phase 3 | Pending |
| REQ-deterministic-build_tasks | Phase 3 | Pending |
| REQ-deterministic-run_tasks | Phase 3 | Pending |
| REQ-image-validation | Phase 3 | Pending |
| REQ-fixtures-and-providers | Phase 3 | Pending |
| REQ-context-schema | Phase 4 | Pending |
| REQ-research-agent | Phase 5 | Complete (2026-04-29, Plan 05-09) |
| REQ-secrets-management | Phase 5 | Complete (2026-04-29, Plan 05-01) |
| REQ-copy-agent | Phase 6 | Pending |
| REQ-orchestration-prompt-injection | Phase 6 | Pending |
| REQ-design-agent | Phase 7 | Complete |
| REQ-skill-subcommands | Phase 8 | Complete |
| REQ-orchestration-DAG | Phase 8 | Complete |
| REQ-orchestration-fallback | Phase 8 | Complete |
| REQ-cost-tracking | Phase 8 | Complete |

**Coverage:**
- v1 requirements: 22 total
- Mapped to phases: 22
- Unmapped: 0 ✓

> Note: Phase 9 (E2E validation) é a fase de aceitação — exercita TODOS os requisitos via campanha real (50 conceitos × 4 placements = 200 PNGs). Não recebe REQs próprios; valida o conjunto.

---
*Requirements defined: 2026-04-29*
*Last updated: 2026-04-29 after initial ingest synthesis + operator resolutions.*
