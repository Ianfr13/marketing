# Pesquisar — Gaps detectados durante Phase 9 dry-run real

**Data:** 2026-05-07
**Contexto:** Phase 9 E2E real (ômega-3) tentou rodar `pesquisar`. Agent voice-researcher (general-purpose) foi spawnado, executou parcialmente, ficou off-piste. Documentando o que NÃO foi feito para corrigirmos antes do próximo E2E.

---

## ✅ O que o agent FEZ

1. Leu spec + briefing.json
2. Escreveu `workspace/2026-05-07/omega-3/research-config.yaml` listando 5 canais
3. Tentou rodar `scripts/research_voice.py`:
   - **YouTube** (`streamers/youtube-scraper`): retornou 1 item bruto, 0 quotes válidas (silent fail)
   - **Reclame Aqui / Reddit / Mercado Livre / Amazon**: actor IDs internos do `lib/research_sources.py` retornaram `ApifyApiError: Actor with this name was not found`
4. **Foi off-piste**: contornou a falha invocando Apify direto via `apify_client` (não via pipeline) com IDs corretos:
   - `trudax/reddit-scraper-lite` → 1 run, **31 items** no dataset `gC8VH2zW37gWcClGw`
   - `viralanalyzer/reclameaqui-scraper` → 3 runs (max_items=3 cada), **9 items total** em `jfLbrtaI7yz89yV1Z`, `HRzA7mJBzI4nJeVh4`, `cNZZD1kiu6E6tHLmP`

**Custo gasto:** ~$0.45 USD (charged ao Apify account, **NÃO** registrado em `pipeline_state.cost_usd`)

---

## ❌ O que o agent NÃO fez

### G1 — Não materializou Apify datasets em `workspace/research/raw/`
Os 40 items ficaram só no cloud do Apify. `research_voice.py` espera arquivos em `<ws>/research/raw/<canal>.json` no formato `{canal, actor, n_brutos, n_aceitos, cost_usd, trace_id, quotes:[...]}` — esses arquivos não existem.

**Fix:** novo script `scripts/research_apify_pull.py --dataset-id <id> --canal <canal> --workspace <ws>` que materializa um dataset existente no formato esperado, aplica PII strip via `lib.pii_filter.scrub_quotes`, registra cost via `SyncExternalGuard`.

### G2 — Não rodou `classify_quotes.py`
Sem classify: zero embeddings, zero dedup cosine ≥ 0.92, zero buckets de sentimento (dor/desejo/objecao/prova-social/mito), zero langdetect filter.

**Fix:** após G1 materializar, classify roda normal. Mas o spec exige bucket floors (≥60% × target) que **não vão bater** com 40 items totais — precisa de orientação clara para pipeline aceitar campanhas pequenas (ex. flag `--allow-partial-buckets` ou auto-fallback de bucket floor proporcional ao volume scrapeado).

### G3 — Os 7 arquivos de output não foram escritos
Nada em `<ws>/research/`:
- `voz_cliente.yaml` ✗
- `objecoes-mapeadas.yaml` ✗
- `concorrencia.yaml` ✗
- `vocabulario.yaml` ✗
- `metaforas.txt` ✗
- `research-report.md` ✗
- `briefing-suggestions.yaml` ✗

**Fix:** depende de G1+G2. Sem inputs classified, agent não tem o que sintetizar.

### G4 — Não rodou `validate_research_external.py`
Validador externo (10 checks) nunca executou. Pipeline não tem evidência de qualidade.

**Fix:** depende de G3. Validator espera os 7 arquivos.

### G5 — `phase_1_research.status` continua `"pending"`
A wiring da Phase 5.1 (run_research_agent.py finalize → marca completed) só aciona via `--mode finalize`, e finalize exige os 7 outputs. Como agent abandonou no meio, status nunca avança e Phase 8.1 (`iniciar` preflight) bloqueia.

**Fix:** depende de G3+G4.

### G6 — Custo de $0.45 não registrado
Apify cobrou $0.45 nas 4 runs manuais do agent, mas:
- `pipeline_state.cost_usd` mostra só $0.0010 (do scrape pipeline que falhou)
- `SyncExternalGuard.charge` não foi chamado para essas runs
- Budget guard não vê esse spend → próxima rodada acha que ainda tem $24.55 de margem (errado)

**Fix:** novo `scripts/research_apify_pull.py` (G1) deve registrar cost retroativamente via `external_guard.charge`.

### G7 — Agent não reportou
Spec §11.1 exige report final ao operador (quotes, buckets, personas, custo, alerts, próximo passo). Nada disso aconteceu — agent terminou sem output estruturado.

**Fix:** dispatch protocol precisa ter timeout claro + agent precisa reportar mesmo com falha parcial.

### G8 — Query do agent foi GENÉRICA → 90% dos dados scrapeados são LIXO
**Evidência (sample do Reddit dataset gC8VH2zW37gWcClGw):** dos 31 items, apenas **3 (9.7%)** mencionam omega/ômega/EPA/DHA/peixe. O resto é off-topic completo:

- `r/desabafos` (8 items, posts existenciais sem relação)
- `r/cachorros`, `r/ApoioVet` (ração de pet)
- `r/conselhodecarreira` (5 items sobre vagas PJ R$2.5k)
- `r/Lima_Peru`, `r/Ticos_TI` — **ESPANHOL** (sem language filter)
- `r/LooksmaxingAdvice`, `r/COC`, `r/ItalyTourism`, `r/CannedSardines` — **INGLÊS** (idem)
- `r/saopaulo` (escolas), `r/farialima` (relógio), `r/CentralDosAchados` (bota feminina)
- `r/ComentariosMelhores` (meta-Reddit)

**Causa raiz:** agent passou query simples tipo `"omega 3"` sem:
1. **Lock de subreddit**: deveria forçar `subreddits: [r/Suplementacao, r/SaudeBrasil, r/longevidade_br, r/cardio, r/cinquentaplus]`
2. **Filter de language**: Reddit Scraper Lite tem `searchLanguage` ou similar — não foi setado
3. **Query mais rica**: `omega 3 OR EPA OR DHA OR óleo de peixe` em PT-BR
4. **Score floor**: descartar comentários com 0 upvotes (ruído)
5. **Max items**: provavelmente passou sem limite, scraper jogou os 31 mais recentes globais

**Fix:** `lib/research_sources.py` (ou `research-config.yaml`) deve ter `actor_input` por canal com schema validado:

```yaml
reddit:
  actor_id: trudax/reddit-scraper-lite
  input:
    searches: ["omega 3", "EPA DHA", "óleo de peixe"]
    subreddits: ["Suplementacao", "SaudeBrasil", "longevidade_br", "cinquentaplus", "brasil"]
    searchLanguage: "pt"
    minScore: 1
    maxItems: 200

youtube:
  actor_id: streamers/youtube-scraper
  input:
    searchQueries: ["omega 3 idoso brasil", "suplemento 60 anos", "EPA DHA brasileiro"]
    language: "pt"
    maxResults: 50

tiktok:
  actor_id: clockworks/tiktok-scraper
  input:
    hashtags: ["omega3", "saude60mais", "suplementonatural"]
    maxItems: 100

reclame_aqui:
  actor_id: viralanalyzer/reclameaqui-scraper
  input:
    companies: ["vitafor", "centrum", "sundown-naturals", "puravida-suplementos"]
    maxItems: 50
```

**Quality gate (dual-layer):**
- `validate_research_external.py` adiciona check `topic_drift_rate` — % de quotes que NÃO mencionam termos do nicho. Se >40%, hard-fail com `topic_drift_too_high`.
- Hard-fail rápido em `research_voice.py`: depois do 1º canal scrapeado, sample 10 items, calcula relevance via embedding similarity contra centróide do nicho. Se <30% relevantes, abortar e relatar query inadequada (poupa $$ nos canais subsequentes).

---

## 🐛 Bugs no código que o E2E expôs

### BUG-1 — `lib/research_sources.py.ACTORS` tem actor IDs errados/stale
A pipeline tentou actors que retornam 404 no Apify Marketplace. Os IDs hardcoded estão desatualizados ou são IDs privados que não existem na conta STARTER.

**Verificar:** abrir `lib/research_sources.py` e cruzar cada ACTOR contra https://apify.com/store. Os corretos identificados pelo agent:
- `reclame_aqui` → `viralanalyzer/reclameaqui-scraper` (id: `MJaYDiD9h97MhPQO1`)
- `reddit` → `trudax/reddit-scraper-lite` (id: `oAuCIx3ItNrs2okjQ`)
- `youtube` → `streamers/youtube-scraper` (id: `h7sDV53CddomktSi5`) — **roda mas resultado vazio** com input atual; investigar input shape

### BUG-2 — `research_voice.py` swallow silencioso em 0 quotes
YouTube run completou com `n_kept=0` mas não emitiu erro/warning. Pipeline aceitou e seguiu como se nada. Deveria flagar `scrape_yielded_zero` e abortar canal (ou retry com input diferente).

**Fix:** adicionar guard em `_postprocess_apify_run`: se `n_kept == 0 AND n_brutos > 0`, log warning. Se `n_brutos == 0 AND status == SUCCEEDED`, log `scrape_empty_result` e sugerir checar input.

### BUG-3 — Pipeline fail-on-actor-not-found não tem fallback
Quando 4/5 actors falham com 404, `research_voice.py` retorna exit != 0 mas agente decide fazer manual sem voltar pra pipeline. **Nenhum mecanismo** trazendo dados externos de volta para `<ws>/research/raw/`.

**Fix:** adicionar `--ingest-from-dataset <id>:<canal>` flag em `research_voice.py` (ou novo script) que pula o `actor.call()` e pega items de um dataset existente.

### BUG-4 — `subagent_invocation` event esperado mas não emitido
Per Phase 5.1 wiring, agent dispatch deve emitir `subagent_invocation` event. `.log/research.jsonl` não tem nenhum.

**Verificar:** dispatch protocol entre orchestrator → subagente está documentado mas não enforçado.

### BUG-5 — Bucket floor inflexível para campanhas pequenas
Spec exige ≥60% × {dor:50, desejo:30, objecao:30, prova-social:20, mito:15} = ≥87 quotes balanceadas. Para uma campanha pequena de teste (40 items totais), nunca vai bater. Pipeline halt explícito.

**Fix:** adicionar `defaults.bucket_floor_mode: strict | proportional | off` em `briefing.json` ou `research-config.yaml`. Default fica `strict` (atual); modo `proportional` escala floors com `min(volume_scraped/target_total, 1.0)`.

### BUG-6 — Sem topic-relevance gate (scrapeia LIXO sem perceber)
Reddit Scraper Lite retornou 31 items, **28 são off-topic** (r/desabafos, r/cachorros, r/Lima_Peru em espanhol, r/CannedSardines em inglês). Pipeline aceitaria todos como input pro classify se chegasse lá.

**Fix:** novo check em `validate_research_external.py` (ou novo `lib/relevance.py`):
- Calcular embedding do nicho (concatenar `briefing.nicho + briefing.produto.nome + briefing.publico_alvo`)
- Para cada quote scrapeada, calcular cosine similarity contra esse embedding
- Floor: cosine ≥ 0.50 mantém, < 0.50 descarta como `off_topic_drift`
- Se `>40%` das quotes ficam abaixo do floor, hard-fail com mensagem `topic_drift_too_high — query was too generic`

### BUG-7 — Sem language filter pré-PII strip
Items em espanhol (`r/Lima_Peru`, `r/Ticos_TI`) e inglês (`r/CannedSardines`, `r/LooksmaxingAdvice`) entraram no dataset. `langdetect` é aplicado no `classify_quotes.py` mas **só depois** do PII strip, gastando ciclo de processamento e potencialmente cobrando Gemini embedding por dados que serão descartados.

**Fix:** mover langdetect para o início do `_postprocess_apify_run` em `research_voice.py`, ANTES do PII strip. Drop quotes não-PT antes de qualquer processamento downstream.

---

## 📋 Plano de remediação (próxima sessão)

Phase 8.5 (sugerida): **Pesquisar — robustez + ingest de dataset Apify externo**

1. Plan 1: corrigir `lib/research_sources.py.ACTORS` com IDs reais (smoke-test cada um)
2. Plan 2: novo `scripts/research_apify_pull.py --dataset-id <id> --canal <canal>` (BUG-3 + G1)
3. Plan 3: BUG-2 silent zero-result fix
4. Plan 4: BUG-5 bucket_floor_mode opt-in (campanhas pequenas)
5. Plan 5: BUG-4 enforced subagent_invocation logging
6. Plan 6: integration test que simula a falha "actor not found" + recovery via ingest-from-dataset

---

## 🚀 Trabalho-around imediato (para destravar Phase 9)

Datasets disponíveis no Apify (não perdê-los):
- Reddit: `gC8VH2zW37gWcClGw` (31 items)
- Reclame Aqui: `jfLbrtaI7yz89yV1Z`, `HRzA7mJBzI4nJeVh4`, `cNZZD1kiu6E6tHLmP` (3+3+3 = 9 items)

Manual ingest steps (até G1 ser implementado):
1. `curl -s "https://api.apify.com/v2/datasets/<id>/items?token=$APIFY_TOKEN" > /tmp/<canal>.raw.json`
2. Aplicar PII strip via `lib.pii_filter.scrub_quotes` em script avulso
3. Escrever em `<ws>/research/raw/<canal>.json` no formato esperado
4. Registrar custo manualmente via `lib.external_guard.charge`
5. Rodar `classify_quotes.py` + `validate_research_external.py`
6. Sintetizar 7 outputs manualmente (ou pedir agent menor pra fazer)
7. Rodar `run_research_agent.py --mode finalize`
