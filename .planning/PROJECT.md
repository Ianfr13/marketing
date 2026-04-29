# generate-ad

## What This Is

`generate-ad` is a Claude Code plugin (skill at `plugins/nanobanana/skills/generate-ad/`) that
turns a single human-reviewed campaign spec into thousands of Meta-ads PNGs at deterministic
cost and quality. It is operated by Ian Francio (Douravita) to produce DR creative for
suplementos targeted at brasileiros 55+. The plugin replaces v1's hand-written-prompt approach
(creatina-douravita: 2128 imagens, 7× rejeição, claims proibidos, M34/M36/M38 divergente)
with a 3-subagent pipeline (voice-researcher → copy-writer → design-writer) plus 4 deterministic
scripts (build_prompts → build_tasks → run_tasks → validate).

## Core Value

**Tirar a criatividade do caminho crítico:** o humano revisa apenas a spec; prompts são
substituição mecânica; tasks são granulares por arquivo; validação de imagem é por regra
(OCR/histograma/AR), nunca visual.

## Requirements

### Validated

<!-- Shipped via prior commits c74d0c1, f678e51, f366b6d, d322a5d, 2d451bf — confirmed by
     test counts (foundation 90 → remediation 117 → deterministic 160 → hardening 166+). -->

(None promoted yet — all 22 active requirements are subject to ratification by Phase 9 E2E run.)

### Active

v1 escopo completo, dividido em 9 fases (ver ROADMAP.md):

- [ ] **REQ-skill-subcommands** — `/generate-ad` expõe 8 subcomandos explícitos
- [ ] **REQ-research-agent** — voice-researcher orquestra Apify+Gemini, gera 7 saídas
- [ ] **REQ-copy-agent** — copy-writer emite copy_bank por célula com rastreabilidade
- [ ] **REQ-design-agent** — design-writer emite color_lock + typography + visual_anchors por (formato × hook × copy_id)
- [ ] **REQ-context-schema** — `validate_spec.py` (C1–C22) sobre context.md
- [ ] **REQ-deterministic-build_prompts** — geração mecânica de prompts, zero LLM
- [ ] **REQ-deterministic-build_tasks** — tasks.md state-machine idempotente
- [ ] **REQ-deterministic-run_tasks** — executor resumível com circuit breaker
- [ ] **REQ-image-validation** — OCR + AR + cor + PT-BR pós-imagem
- [ ] **REQ-foundation-pipeline_state** — lifecycle durável por célula
- [ ] **REQ-foundation-conventions** — validators tipados + dois namespaces de fase
- [ ] **REQ-foundation-logger** — JSONL fragments + flock-protected merge
- [ ] **REQ-foundation-external_guard** — sync+async breaker e budget
- [ ] **REQ-foundation-metrics** — métricas read-only derivadas dos JSONL
- [ ] **REQ-orchestration-DAG** — ordenação estrita de fases com human gates
- [ ] **REQ-orchestration-fallback** — retry/fallback hierárquico
- [ ] **REQ-orchestration-prompt-injection** — defesa em 4 camadas
- [ ] **REQ-orchestration-trace_id** — trace_id end-to-end através de todos os artefatos
- [ ] **REQ-cost-tracking** — somente APIs externas (Anthropic absorvido pelo Pro/Max)
- [ ] **REQ-secrets-management** — Infisical para todas as chaves
- [ ] **REQ-fixtures-and-providers** — fixtures + MockImageProvider para E2E sem subagentes
- [ ] **REQ-tdd-coverage** — toda mudança de comportamento em red-green-commit

### Out of Scope

- **Migration de creatina-douravita (2128 imgs)** — D-048: campanha em voo permanece informal; ômega-3 é a primeira a usar v2
- **Tracking de custo Anthropic** — D-023: plugin é Claude Code; custo Anthropic absorvido por Pro/Max e visível no Console
- **ANVISA RDC 27/2010 detalhado / per-category allowlist** — D-047: operador overruled os 3 reviewers; risco regulatório explicitamente assumido
- **scan_formats.py para 432 schemas + 12 family bases** — fora desta milestone (D-012 prevê, mas não bloqueia E2E)
- **Big idea ranking automation, FB Ads Library scrape, embeddings semantic search** — Future extensions (DESIGN.md §10)
- **playbook.md authoring para reduzir custo via cache_control** — D-050: cache savings serão medidos pós-implementação, não comprometidos como milestone

## Context

- **Origem**: v1 produzia prompts manuais via LLM em escala 2000+; cada prompt = chance de inventar/esquecer/divergir. Refactor centra em "tirar a criatividade do caminho crítico".
- **Runtime**: Claude Code plugin. Subagentes definidos em `agents/<name>.md` (frontmatter Claude Code) invocados via Task tool dentro de skills. NÃO usa `anthropic.messages.create()` direto (D-023 pivot, 2026-04-25).
- **Workspace por campanha**: `workspace/YYYY-MM-DD/<slug>/{context.md, pipeline_state.json, tasks.md, .lock/, .log/, research/, copy_bank.yaml, design_bank.yaml, prompts/, output/}`.
- **Stack**: Python 3.11, jsonschema≥4.18 (Draft 2020-12), PyYAML, httpx≥0.27, aiofiles≥23, pytest+pytest-asyncio, Pillow, easyocr, google-genai. Venv pinned `/root/projects/marketing/.venv-nanobanana/bin/python`.
- **Frameworks de copy**: Schwartz Awareness/Sophistication, RMBC (Stefan Georgi), 10 Hook Frameworks (MHI/Kamal Razzak), 3-3-3 e PDA (Pilothouse), Hook Rate como KPI primário (Dara Denney). 11 valores canônicos para `criativos[].hook.tipo`.
- **Status atual (2026-04-29)**: Phases 1–4 do roadmap (Foundation, Foundation Remediation, Deterministic Pipeline, Pipeline Hardening) já foram **landed** via commits c74d0c1, f678e51, f366b6d, d322a5d, 2d451bf — 166+ testes passando. Phases 5–9 (subagentes + E2E) restam.
- **Auditorias**: PE audit (2026-04-25, 8 fixes B1–B8 aplicados) + multi-LLM review (4 reviewers: Opus 4.7, Gemini, Kimi, Codex — 28 issues, 13 P0+P1 aplicados, P0.6 reduziu design 500→130 chamadas).

## Constraints

- **Tech stack**: Python 3.11; venv `/root/projects/marketing/.venv-nanobanana/`; `pytest filterwarnings = ["error"]` — warnings são falhas. (CON-tech-stack)
- **Budget externo por campanha**: Apify target $14 / cap $25; Gemini target $0.30 / cap $1.00; Wavespeed target $11 / cap $25; **total target $25 / hard cap $50**. Anthropic NÃO contabilizado. (CON-budget, D-027)
- **Cost-planning baseline**: ORCHESTRATION.md §3 figures — copy ~$66, design ~$150, total ~$241 por campanha. Reduções via cache_control (D-050) serão medidas empiricamente, não pré-comprometidas. (Operator resolution 2026-04-29)
- **SLA Phase 1 (research)**: latência total target 45min / cap 60min; quotes finais target ≥145 / cap ≥100. (CON-sla-research)
- **SLA Phase 3a (copy)**: latência por célula target 30s / cap 180s; discrepância self-vs-external <5% target / <15% cap (acima dispara revisão de spec). (CON-sla-copy, D-021)
- **SLA Phase 3b (design)**: latência por célula target 20s / cap 120s; contraste WCAG AA mandatório, AAA preferível. (CON-sla-design, CON-wcag-contrast)
- **PT-BR only**: todo `text_lock` valida charset PT-BR (C12) com `pt-br-exceptions.txt`; OCR pós-imagem checa contra dicionário PT-BR. (CON-pt-br-only)
- **LGPD**: nada de PII em cache global; reviews ML/Amazon mantêm nickname público; Reddit/YouTube/TikTok salvam só hash; Reclame Aqui strip CPF/RG/email/phone via regex antes de armazenar. (CON-lgpd)
- **Compliance blacklist**: HARDCODED_BLACKLIST_BR + MINIMUM_SUPPLEMENT_BLACKLIST + produto.compliance.claims_proibidos via `get_claims_proibidos_efetivos()` único (D-017). ANVISA detalhado fora de escopo (D-047).
- **Aspect ratio canônico por placement** (D-015): orquestrador resolve AR antes de invocar design-writer; design-writer NUNCA escolhe AR. (CON-aspect-ratio-table)
- **Hook×Placement matriz** (CON-hook-placement-table): 11 hooks × 6 placements; copy-writer recebe placement (B2/D-016) e auto-valida compatibilidade.
- **Agent failure budget**: 3 retries internos + 3 níveis de fallback (cache stale → fallback_pendente → manual humano). Célula falha NÃO bloqueia outras. (D-004, REQ-orchestration-fallback)
- **Atomic write protocol**: tmp + fsync + rename + dir-fsync via `lib/atomic.py` (D-036). pipeline_state.json também usa flock + checksum (D-030).
- **Concurrency**: pipeline_state flock; run_tasks workspace-flock (D-039); Claude Code Task harness ~10 paralelo por response (CON-task-batch-size); APIs externas com semáforos (Apify 10, Gemini 20, Wavespeed 8) e circuit breaker 5-fail-em-60s → 5min pause (CON-circuit-breaker).
- **Decimal-string cost invariant**: `^\d+\.\d{4}$` em pipeline_state.json; `additionalProperties: false` em todos os níveis (D-033, D-043).
- **TDD baselines** (CON-tdd-baseline): Foundation 90, Remediation 117, Deterministic 160, Hardening 166+. Conventional Commits (feat/fix/test/docs/refactor/chore/BREAKING).
- **Secrets**: Infisical é fonte da verdade; APIFY_TOKEN promovido de `/root/.apify/auth.json` para Infisical global; auto-export via SessionStart hook. Nunca hardcoded, nunca .env real. (D-010, REQ-secrets-management)

## Key Decisions

<decisions source="intel/decisions.md" precedence="0-1">

| ID | Decision | Rationale | Outcome |
|----|----------|-----------|---------|
| D-001 | design-writer é subagente irmão (não folded em copy) | Composição + color_lock independem do texto | — Pending |
| D-002 | Composition polimórfica por aspect ratio | Mesmo formato adapta-se determinístico a 4:5/9:16/1:1 | — Pending |
| D-003 | Tipografia descritiva (peso, caixa, tamanho relativo, papel) | Nano Banana Pro não respeita font-name | — Pending |
| D-004 | 3 retries + manual fallback por subagente | Falha de célula não bloqueia pipeline | — Pending |
| D-005 | Concorrência adaptativa (default 8 paralelo Opus 4.7) | Sem cap fixo; ajusta a rate-limit real | — Pending |
| D-006 | copy-writer NÃO emite color_lock | Cor é território exclusivo de design-writer | — Pending |
| D-007 | copy_bank.review.md com mockups ASCII | Revisor humano vê layout sem renderizar | — Pending |
| D-008 | 8 subcomandos explícitos no skill | Sem auto-routing mágico | — Pending |
| D-009 | Phase 0 NLP é 100% Gemini (embedding-004 + sentiment) | Operator-confirmed 2026-04-29; §9 item 4 stale dropped | ✓ Locked |
| D-010 | APIFY_TOKEN no Infisical global | Auto-export via SessionStart | — Pending |
| D-011 | C13–C19 severity configurável por campanha | C1–C12 e C20 hard-fail; resto warn vs strict | — Pending |
| D-012 | 432 schemas via scanner + sample review | scan_formats.py infere; humano revisa 12 bases + 30 atípicos | — Pending |
| D-013 | creatina-douravita stays informal | Não retrofit; ômega-3 é primeira em v2 | — Pending |
| D-014 | C20 evidence-link verification é OPT-IN via `--verify-evidence` | Operator-overruled 2026-04-29; default off em dev, on em prod (link-rot real) | ✓ Locked (revised) |
| D-015 | AR canônico por placement resolvido antes de invocar design | design-writer nunca escolhe AR | — Pending |
| D-016 | copy-writer recebe placement (B2) | Quebra dependência cíclica copy↔design | — Pending |
| D-017 | Blacklist unificada: HARDCODED ∪ SUPPLEMENT ∪ produto.claims_proibidos via função única | self-validate e external-validate compartilham fonte | — Pending |
| D-018 | text_lock_overrides_schema declarado por formato | Validador rejeita overrides não declarados | — Pending |
| D-019 | P1.2 reverte B5: specs ficam integrais; system_core.md (≤8k) + playbook.md com cache_control:ephemeral | Qualidade > custo de tokens | — Pending |
| D-020 | Prompt-injection wrap em `<quote_data untrusted_user_content="true">` | Defesa em 4 camadas | — Pending |
| D-021 | External validator obrigatório e bloqueante | Discrepância >15% dispara revisão de spec | — Pending |
| D-022 | Anthropic Tool Use schema = `agent-tools.json` | Continua como contrato do external validator | — Pending |
| D-023 | **PIVOT: plugin Claude Code, não Anthropic API standalone** | Subagentes via Task tool; NÃO `anthropic.messages.create`; sem ANTHROPIC_API_KEY in plugin; Anthropic absorvido por Pro/Max | ✓ Locked |
| D-024 | Qualidade máxima, custo secundário | Sempre Tool Use, sempre external validator, sempre reasoning estruturado | ✓ Locked |
| D-025 | Opus 4.7 para os 3 subagentes | ~5× Sonnet, mas qualidade > custo | — Pending |
| D-026 | P0.6: design-writer 500 → 130 invocações (por formato × hook × copy_id) | Composição vem do schema; design-writer só emite color/type/anchors | — Pending |
| D-027 | Cost circuit breaker: alert 80% / block 120% | Hard cap sempre enforced; Anthropic out-of-scope | — Pending |
| D-028 | trace_id end-to-end | `<slug>-<persona>-<hook>-<framework>-<formato_familia>-<placement>-<ts>` | — Pending |
| D-029 | pipeline_state.json — lifecycle durável por célula | Habilita `/generate-ad retomar` | ✓ Landed (Phase 1) |
| D-030 | Atomic write + flock + checksum em pipeline_state.json | tmp + fsync + rename + dir-fsync | ✓ Landed (Phase 2) |
| D-031 | LockTimeout subclass direta de FoundationError (BREAKING) | Não pega mais via PipelineStateCorrupted | ✓ Landed (Phase 2) |
| D-032 | Dois namespaces de fase paralelos (pipeline_state vs logger) | Lifecycle keys vs event-channel topics | ✓ Landed (Phase 2) |
| D-033 | Decimal-string cost invariant | `^\d+\.\d{4}$`, additionalProperties:false em phase | ✓ Landed (Phase 2) |
| D-034 | Sync + Async dual external_guard | Sync persiste breaker para Bash-callable subagents | ✓ Landed (Phase 2) |
| D-035 | Breaker timestamp duality (us vs s) | Documentada; callers parseiam ambos | ✓ Landed (Phase 2) |
| D-036 | Atomic write helper extraído para `lib/atomic.py` | Compartilhado por build_tasks, run_tasks | ✓ Landed (Phase 4) |
| D-037 | ImageProvider Protocol (Mock para testes) | Testes não batem em Wavespeed real | ✓ Landed (Phase 3) |
| D-038 | Idempotency guard verifica PNG magic + IEND | Truncados disparam regeneração | ✓ Landed (Phase 4) |
| D-039 | Workspace flock em run_tasks | Previne double-charge concorrente | ✓ Landed (Phase 4) |
| D-040 | Path traversal guards em bank refs/ids | assert_valid_relative_path antes de resolver path | ✓ Landed (Phase 4) |
| D-041 | Symlink trust-root para fixture loading | Rejeita símbolos fora do trust-root | ✓ Landed (Phase 4) |
| D-042 | Lazy bank loading | scripts não pagam custo total para renderizar 1 célula | ✓ Landed (Phase 4) |
| D-043 | Schema strictness round 2 | additionalProperties:false em todos os níveis | ✓ Landed (Phase 4) |
| D-044 | Provider error preservado antes do breaker | Operator vê erro real, não só "circuit open" | ✓ Landed (Phase 4) |
| D-045 | Exit 3 prioridade sobre exit 1 | run_tasks.py codifica severidade | ✓ Landed (Phase 4) |
| D-046 | Task.tool ~10 paralelo por response | Limite interno Claude Code harness | — External constraint |
| D-047 | ANVISA detalhado NÃO aplicado (operator override) | Risco regulatório assumido explicitamente | ⚠️ Revisit if regulator action |
| D-048 | creatina-douravita migration descartada | Sem `migrate.py`; v2 começa com ômega-3 | — Pending |
| D-049 | Subagent creation gated em spec validation com 1-cell test | Spec valida antes de criar subagente, não depois | — Pending |
| D-050 | Cost projection $65 com 85% cache hit é condicional a playbook.md | Operator-confirmed 2026-04-29: NÃO é baseline; reduções medidas pós-implementação | ✓ Locked (caveat) |

</decisions>

## Success Metric (v1)

Pipeline E2E completo: **1 campanha de 50 conceitos × 4 placements = 200 PNGs validados**.
Esta é a métrica única de aceitação para o milestone v1 — Phase 9 a executa fim-a-fim
acionando voice-researcher → copy-writer → design-writer → build_prompts → build_tasks →
run_tasks → validate, com pipeline_state.json refletindo todos os 200 criativos em status
`image_validated`, custo externo dentro de hard cap $50, e relatório de campanha gerado.

---
*Last updated: 2026-04-29 after ingest synthesis (50 decisions, 22 requirements, 22 constraints) and operator resolutions on C20/NLP/cost baseline.*
