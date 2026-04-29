# Phase 5: voice-researcher subagent — Context

**Gathered:** 2026-04-29
**Status:** Ready for planning
**Mode:** Auto (smart discuss --auto, recommended defaults applied)

<domain>
## Phase Boundary

Implementar o subcomando `/generate-ad pesquisar "<nicho>"`: um subagente Claude Code (`voice-researcher`) que orquestra **Apify** (scrape) + **Gemini** (classify/embed) e produz 7 arquivos de research em `workspace/<dia>/<slug>/research/` — `voz_cliente.yaml` (≥100 quotes balanceadas em sentimentos), `objecoes-mapeadas.yaml`, `concorrencia.yaml`, `vocabulario.yaml`, `metaforas.txt`, `research-report.md`, `briefing-suggestions.yaml`. PII strip (LGPD), cache global ≤90 dias, custo Apify+Gemini ≤$25/campanha. External validator (`validate_research_external.py`) re-checa o output do subagente — discrepância >15% re-invoca.

Fora de escopo: copy generation (Phase 6), design (Phase 7), wiring no DAG completo da orquestração (Phase 8). Aqui só o subagente + scripts auxiliares + external validator + secrets management via Infisical.

</domain>

<spec_lock>
## Requirements (locked via research-agent.spec.md)

**research-agent.spec.md é o contrato canônico do subagente.** Cada uma de suas 14 seções traduz quase 1:1 em uma seção do system prompt do agente final em `agents/voice-researcher.md`. Downstream agents MUST read research-agent.spec.md before planning.

**Locked sem revisão:**
- §0.1 Tool Use: emit_research_results em agent-tools.json#/voice_researcher (schema enforça ≥100 quotes, ≥10 vocab in tokens, ≥5 quotes_relacionadas/persona)
- §0.2 External validator obrigatório: validate_research_external.py confere cobertura por bucket, PII regex, cache_safe — discrepância em .log/research.jsonl
- §0.3 Imunidade prompt injection: sanitização de quotes brutas (ignore previous, system:, etc.) + wrap em `<quote_data id="..." untrusted_user_content="true">…</quote_data>` no orquestrador
- §0.5 Reasoning estruturado pré-Apify: cache check completo → estimativa custo → fontes prioritárias → sanity check
- §3 Hard constraints: LGPD (CPF/email/telefone strip), atribuição (uso_permitido por canal), idioma (PT-BR só, PT-PT flagged), length (40 chars min, 2000 truncate), dedup cosine ≥0.92 via Gemini embedding-004 (D-009 confirmado), volume balanceado (cada bucket ≥60% target), persona ≥10 quotes, concorrente ≥10 complaints, cache integridade (cache_safe == true antes de salvar), custo cap $20 Apify + $5 Gemini = $25
- §4 Soft preferences: profundidade > amplitude no Reclame Aqui; extremos (1-2★ + 5★) > 3★; específico > genérico em Reddit/YT; vocabulário 3-camadas (in nível 1/2/3 + out)
- §5 Output schema: 7 arquivos com estrutura fixa (voz_cliente.yaml, briefing-suggestions.yaml, etc.)
- §6 Self-validation protocol: 10 checks + opcional 6.5 cross-batch
- §7 Retry protocol: 6 cenários de erro com ações específicas
- §10 Iteration protocol: campanhas_anteriores em research_global, herança vocabulário comportamental
- §12 Invocation: subagente multi-turn via Task tool; sem ANTHROPIC_API_KEY direta (D-023 pivot)

**Em scope deste phase (do ROADMAP success criteria):**
- voice-researcher.md agent file + run_research_agent.py + research_voice.py + classify_quotes.py + validate_research_external.py
- 7 arquivos de research populados via fixture-driven test (Apify mockado)
- APIFY_TOKEN, GEMINI_KEY via Infisical (global project), exportadas em SessionStart hook
- LGPD strip em quotes Reclame Aqui antes de gravar; hash de username em Reddit/YT/TikTok
- Cache check + dedup cosine ≥0.92 + langdetect filter
- TDD coverage para todos os scripts novos; 166 → 180+ testes (incremento estimado)

**Fora de scope:**
- copy-writer integration (Phase 6 lê os 7 arquivos)
- E2E real com Apify cobrança real (fixture/stub com Apify response gravado)
- referência research_global multi-campanha cruzada (Phase 9 valida cross-campanha)
- UI hint (não há UI nesse phase)

</spec_lock>

<decisions>
## Implementation Decisions

### Layout de código

- **D5-01:** Subagente em `plugins/nanobanana/skills/generate-ad/agents/voice-researcher.md`. (Agente é prompt MD com frontmatter `name`, `description`, `tools` — convenção Claude Code plugins.)
- **D5-02:** Scripts em `plugins/nanobanana/skills/generate-ad/scripts/{run_research_agent.py, research_voice.py, classify_quotes.py, validate_research_external.py}`. Mesma convenção de Phase 3 (build_prompts.py, run_tasks.py).
- **D5-03:** Lib helpers reutilizam `lib/external_guard.py` (Apify+Gemini cost), `lib/logger.py` (research.jsonl events), `lib/workspace.py` (research/ dir creation), `lib/atomic.py` (atomic write dos 7 yamls).

### Apify SDK choice

- **D5-04:** Apify Python client oficial (`apify-client`) — não async. `research_voice.py` orquestra runs em paralelo via `concurrent.futures.ThreadPoolExecutor`. SyncExternalGuard cobra cost_usd retornado pelo run_id após cada actor finish.
- **D5-05:** Actor IDs hardcoded por canal (espelham research-agent.spec.md §5.1):
  - Reddit: `trudax/reddit-scraper`
  - Reclame Aqui: `viralanalyzer/reclameaqui-scraper`
  - YouTube comments: `streamers/youtube-scraper`
  - TikTok: `clockworks/tiktok-scraper`
  - Instagram: `apify/instagram-scraper`
  - Mercado Livre: `epctex/mercadolibre-scraper`
  - Amazon: `junglee/amazon-reviews-scraper`
  - Google Maps: `compass/google-maps-reviews-scraper`
  - Selection table fica em `lib/research_sources.py` para edição centralizada.

### Gemini SDK choice

- **D5-06:** `google-generativeai` Python SDK (oficial). `classify_quotes.py` usa:
  - `models/embedding-004` (768d) para dedup + cosine similarity (D-009 confirmado)
  - `models/gemini-2.0-flash` para sentiment classification + langdetect refinado
- **D5-07:** Batching: 100 quotes/batch para embedding (rate limit safe), 50/batch para classification. `external_guard.charge` por batch chamado.

### Subagente invocation pattern

- **D5-08:** `run_research_agent.py` é o entry-point do subcomando `/generate-ad pesquisar`. Ele:
  1. Carrega/valida briefing inicial (CLI args ou prompt operator)
  2. Cria workspace via `lib/workspace.bootstrap`
  3. Renderiza initial_briefing (cache_index, custo cap, profundidade) e invoca subagente via Task tool — Python só **escreve o briefing como prompt**, é o usuário (Claude Code skill) quem dispara Task.
  4. Aguarda subagente terminar (subagente escreve 7 arquivos via Write tool)
  5. Roda `validate_research_external.py` no output
  6. Discrepância >15% → loga + re-invoca uma vez (max 1 retry para evitar loop infinito)
  7. Cache_safe == true → copia para `references/research_global/<nicho-slug>.yaml`
- **D5-09:** Subagente é multi-turn livre — sem hard cap de turns. `--resume` lê parcial em `workspace/<dia>/<slug>/research/.partial/` (subagente persiste estado a cada Bash batch).

### LGPD + PII strip

- **D5-10:** Regex compilados uma vez em `lib/pii_filter.py`:
  - CPF: `\d{3}\.?\d{3}\.?\d{3}-?\d{2}`
  - Email: `[\w._-]+@[\w.-]+\.\w{2,}`
  - Telefone BR: `\(?\d{2}\)?\s?9?\d{4}-?\d{4}`
  - RG: `\d{1,2}\.\d{3}\.\d{3}-?[\dXx]`
- **D5-11:** Quote com qualquer match: REMOVE quote inteira (não strip parcial — risco de vazamento parcial). Counter em `voz_cliente.yaml.fontes_pesquisadas[].n_quotes_removidas_lgpd`.
- **D5-12:** Username hash: `hashlib.sha256(channel_username.encode()).hexdigest()[:8]` (8 chars suficiente — research_global por nicho é local, não cross-tenant). Reviews públicas Mercado Livre/Amazon/Reclame Aqui mantêm nickname público (já é informação pública).

### Cache management

- **D5-13:** `lib/research_cache.py` expõe:
  - `is_valid(slug) -> bool`: lê yaml, checa `cache_validade > today` E `pipeline_version == current`
  - `load(slug) -> dict`
  - `save(slug, data)`: requer `cache_safe == true` no input, atomic write
- **D5-14:** Cache invalidation transparente: vencido = ignora silenciosamente, faz pesquisa fresh. Sem aviso ao operador (cache é detalhe interno).

### External validator

- **D5-15:** `validate_research_external.py` é Python puro (sem LLM) — re-roda os mesmos 10 checks do §6 self-validation protocol, mas a partir do disco. Discrepância: subagente disse "147 quotes finais" mas script conta 142 → loga em `.log/research.jsonl` e dispara re-invocação se diff >15%.
- **D5-16:** Validator é idempotente — pode rodar quantas vezes quiser. Não escreve nada além de `.log/research.jsonl` events.

### Secrets management

- **D5-17:** APIFY_TOKEN, GEMINI_KEY via Infisical global project (`77c4f0fb-d5b5-427e-9e2c-bf1406c8fc8b`, env `dev`) — auto-exportadas via SessionStart hook (já configurado em CLAUDE.md global). Scripts fazem `os.environ["APIFY_TOKEN"]` direto; se faltar → `FoundationError("APIFY_TOKEN missing — check Infisical SessionStart hook")` com exit 2.
- **D5-18:** Nenhum `.env` real commitado. `.env.example` em `plugins/nanobanana/skills/generate-ad/` lista os 3 keys (APIFY_TOKEN, GEMINI_KEY, WAVESPEED_KEY) com placeholder values.

### Test strategy

- **D5-19:** TDD obrigatório (alinha com Phase 1-4). Cada script tem teste dedicado em `plugins/nanobanana/skills/generate-ad/tests/research/`:
  - `test_research_voice.py` — Apify mockado via `pytest-mock`, fixtures de response
  - `test_classify_quotes.py` — Gemini mockado, fixtures de embeddings/classifications
  - `test_validate_research_external.py` — fixtures de voz_cliente.yaml válidas/inválidas
  - `test_pii_filter.py` — casos edge (CPF formatado/não-formatado, email inline, etc.)
  - `test_research_cache.py` — vencimento, version mismatch, cache_safe enforcement
  - `test_voice_researcher_e2e.py` — Apify+Gemini mockados, exercita flow completo no fixture mode
- **D5-20:** Sem teste real contra Apify/Gemini neste phase (Phase 9 é o E2E real). Mock providers herdam padrão de `MockImageProvider` (Phase 3).

### Claude's Discretion

- Estrutura interna de fixtures (nomes de arquivos, formato exato de mock responses) — segue convenções de Phase 3.
- Granularidade de logging dentro de cada script — usa `lib/logger.emit` para eventos importantes (scrape_started, classify_done, pii_stripped, cache_hit, validation_passed/failed).
- Estrutura interna do `voice-researcher.md` agent file — frontmatter standard + system prompt sintético da spec inteira.

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Spec do agente (LOCKED)
- `plugins/nanobanana/skills/generate-ad/references/research-agent.spec.md` — Contrato canônico do voice-researcher. Lê inteiro antes de planejar.

### Specs pares
- `plugins/nanobanana/skills/generate-ad/references/copy-agent.spec.md` — Como copy-writer (Phase 6) consome os 7 arquivos. Sintetiza só o que voice-researcher entrega.
- `plugins/nanobanana/skills/generate-ad/references/design-agent.spec.md` — Phase 7 reuso (vocabulário, paleta inferida).
- `plugins/nanobanana/skills/generate-ad/references/agent-tools.json` — Tool Use schemas (`emit_research_results` em #/voice_researcher).

### Arquitetura geral
- `plugins/nanobanana/skills/generate-ad/DESIGN.md` — Pipeline completo. §0.1 (decisões tomadas), §0.4 (cost recalc com cache), §11 (subcomandos da skill).
- `plugins/nanobanana/skills/generate-ad/ORCHESTRATION.md` — DAG. §2 Phase 1 (research) define contrato com orquestrador. §3 (SLAs).
- `plugins/nanobanana/skills/generate-ad/SKILL.md` — Skill manifest, descrição dos 8 subcomandos.

### Foundation (Phases 1–4 LANDED — reuso)
- `plugins/nanobanana/skills/generate-ad/lib/external_guard.py` — `SyncExternalGuard` para cobrança Apify/Gemini com breaker persistido.
- `plugins/nanobanana/skills/generate-ad/lib/logger.py` — JSONL fragments com trace_id; merge sob demanda.
- `plugins/nanobanana/skills/generate-ad/lib/workspace.py` — `bootstrap`, `assert_workspace_ok`.
- `plugins/nanobanana/skills/generate-ad/lib/pipeline_state.py` — `PipelineState.transaction()` com flock.
- `plugins/nanobanana/skills/generate-ad/lib/atomic.py` — atomic_write com fsync.
- `plugins/nanobanana/skills/generate-ad/lib/conventions.py` — `assert_valid_relative_path`, slug regex, `assert_valid_log_phase("research")`.
- `plugins/nanobanana/skills/generate-ad/lib/trace_id.py` — geração + propagação trace_id.
- `plugins/nanobanana/skills/generate-ad/lib/errors.py` — hierarquia de exceções (`FoundationError`, `LockTimeout`, `BudgetExceeded`).

### Project planning
- `.planning/PROJECT.md` — 50 decisões locked (D-001..D-050); D-009 (Gemini-only NLP), D-014 (C20 opt-in), D-023 (plugin pivot, sem ANTHROPIC_API_KEY).
- `.planning/REQUIREMENTS.md` — REQ-research-agent + REQ-secrets-management.
- `.planning/intel/constraints.md` — CON-lgpd, CON-pt-br-only, CON-quote-volume-balance, CON-dedup-cosine.

### Operacional
- `~/.claude/CLAUDE.md` — Infisical global project ID, SessionStart hook que exporta secrets.
- `plugins/nanobanana/skills/generate-ad/.env.example` (a criar) — APIFY_TOKEN, GEMINI_KEY, WAVESPEED_KEY placeholders.

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets

- **`lib/external_guard.SyncExternalGuard`** (Phase 1+4): cobrança Apify/Gemini por amount + provider. Estado de breaker persistido em `<workspace>/.lock/breaker_state.json`. Usar em research_voice.py (charge per Apify run finish) e classify_quotes.py (charge per batch).
- **`lib/logger.emit`** (Phase 1+2): JSONL fragments com trace_id. Usar para eventos de research: `scrape_started`, `scrape_completed`, `classify_done`, `pii_stripped`, `cache_hit`, `cache_miss`, `validation_passed/failed`.
- **`lib/workspace.bootstrap`** (Phase 1): cria `<workspace>/{pipeline_state.json, .lock/, .log/}`. Estender com `<workspace>/research/` e `<workspace>/research/.partial/` (subagente persiste estado).
- **`lib/pipeline_state.transaction`** (Phase 1+2): flock + atomic. Usar pra mutar `pipeline_state.phases.phase_1_research.{status, cost_usd, started_at, completed_at}`.
- **`lib/atomic.atomic_write`** (Phase 1): fsync + rename. Usar para os 7 yamls + cache global.
- **`lib/conventions.assert_valid_relative_path`** (Phase 4): rejeita `..`/abs/symlinks fora de trust-root. Usar antes de qualquer write em workspace ou cache.
- **Mock provider pattern** (Phase 3, `MockImageProvider`): adapta para `MockApifyClient` e `MockGeminiClient` em `tests/research/conftest.py`.

### Established Patterns

- **TDD-first** (Phases 1–4 baseline): cada script novo nasce com teste pytest. `filterwarnings=error`. Sem `# type: ignore` salvo justificativa em comment.
- **Subprocess-style scripts** (Phase 3, run_tasks.py): CLI com argparse, exit codes consistentes (0 ok, 1 runtime, 2 missing-config, 3 validation). research_voice.py + classify_quotes.py + validate_research_external.py seguem.
- **JSONL events com trace_id** (Phase 1–2): `<workspace>/.log/<topic>.jsonl/<fragment>`. Topic novo: `research`. Fragmentos por sessão; merge via `logger.merge`.
- **Schema-first** (Phase 1+4): `pipeline_state.schema.json`, `context.schema.json`. Adicionar `voz_cliente.schema.json` em `references/schemas/` (a criar) para validar outputs do subagente.
- **Symlink trust-root** (Phase 4 hardening): `format_loader` rejeita symlinks fora do trust-root. Aplicar igual em `research_cache.load` (rejeitar symlinks em `references/research_global/`).

### Integration Points

- **Skill subcommand wiring** (Phase 8 final): `SKILL.md` referencia `pesquisar` → invoca `scripts/run_research_agent.py`. Phase 5 define o script + agente; Phase 8 termina o wiring no DAG.
- **Workspace lifecycle** (Phase 1+3): bootstrap → research/ populated → handoff Phase 6. Output de Phase 5 alimenta `briefing-suggestions.yaml` que vira input de `iniciar` (Phase 6 input).
- **Secrets injection** (Phase 1 + global): `os.environ` populado pelo SessionStart hook. Tests rodam com env limpo + monkeypatch.

</code_context>

<specifics>
## Specific Ideas

- **Apify actor IDs LOCKED em código**, não em config — mudar actor exige PR. Evita drift silencioso "qual actor a gente usou ontem?".
- **Cache hash key:** slug do nicho normalizado via `lib.conventions.slugify` (lowercase, hyphen-separated, ASCII fold). `creatina 50+` → `creatina-50plus`.
- **Reference fixture de Apify response:** salvar em `tests/research/fixtures/apify_responses/<actor_id>/<scenario>.json` — capturado uma vez de Apify real (com PII removida), reusa indefinidamente em testes.
- **Self-validation duplicada vs external:** subagente faz §6 (10 checks) durante a síntese; `validate_research_external.py` re-roda os mesmos 10 checks do disco. Mismatch = subagente mentiu (ou bug). Discrepância logada e re-invoca. Filosofia: nunca confie só na auto-validação do LLM.

</specifics>

<deferred>
## Deferred Ideas

- **research_global versioning** (multi-pipeline_version coexistência): hoje cache de pipeline_version diferente é considerado vencido. v2 poderia ter migration script pra "upgrade" cache entre versões compatíveis. — não-crítico, defer Phase 10+.
- **Apify webhook callback** (em vez de polling sync): atualmente `apify-client` faz `actor.call()` blocking. Webhook callback reduz latência mas exige endpoint exposto. — defer, custo de complexidade > ganho.
- **Cross-campanha vocabulário transfer learning**: spec §10.2 menciona reuso de vocabulário comportamental 50+ entre creatina e ômega-3. Implementação requer estrutura de tags/categorias compartilhadas — defer Phase 9+.
- **Custom Apify actor** (controle 100%): hoje dependemos de actors third-party que podem mudar/sumir. v2 poderia ter actor próprio em `apify-actors/`. — defer.

</deferred>

---

*Phase: 5-voice-researcher-subagent*
*Context gathered: 2026-04-29*
*Auto mode: research-agent.spec.md treated as locked SPEC; recommended defaults applied to all gray areas*
