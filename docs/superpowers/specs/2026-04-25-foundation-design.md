# Foundation — generate-ad pipeline

**Sub-projeto #1 de 8.** Define os contratos e infraestrutura que todos os outros sub-projetos consomem: layout do plugin, layout do workspace por campanha, `pipeline_state.json` (lifecycle + retomada), trace ID end-to-end, formato de logs, hash de integridade do `context.md`, guards de budget/rate-limit pra APIs externas, bootstrap e convenções de paths.

Este spec consolida material que já foi decidido em `plugins/nanobanana/skills/generate-ad/DESIGN.md` e `ORCHESTRATION.md`. Onde há lacuna, está marcado **[GAP]** e proposta solução.

> Status do conteúdo: extraído + consolidado. Decisões já tomadas em DESIGN.md / ORCHESTRATION.md (4 reviewers multi-LLM, 2026-04-25). Não reabrir o que já foi resolvido — só preencher GAPs sinalizados.

---

## 1. Problema e escopo

### O que Foundation cobre

Tudo que é **transversal** ao pipeline e existe antes da primeira fase rodar:

- Layout do plugin (onde cada arquivo do código mora)
- Layout do workspace por campanha (onde cada artefato de execução mora)
- `pipeline_state.json` — fonte de verdade do lifecycle por célula, viabiliza retomada parcial
- Trace ID propagado fim-a-fim (cruza fases, pra debugging)
- `.log/<phase>.jsonl` — formato de auditoria estruturada
- Hash de integridade do `context.md` — detecta drift entre spec e tasks
- External budget guard (Apify/Gemini/Wavespeed)
- External rate limiter + circuit breaker (mesmas 3 APIs)
- Bootstrap de workspace (criação de diretórios)
- Convenções de paths, slugs, IDs

### O que NÃO está em Foundation

| Tema | Sub-projeto |
|---|---|
| Schema do `context.md` (frontmatter, blocos) | #4 Briefing/Context |
| Schemas polimórficos por AR (`<formato>.schema.json`) | #2 Schemas polimórficos |
| `voice-researcher` agent + Apify wrapper + classify | #3 Voice Research |
| `validate_spec.py` (regras C1-C22) | #4 Briefing/Context |
| `copy-writer` agent + `validate_copy_external.py` | #5 Copy generation |
| `design-writer` agent + `validate_design_external.py` | #6 Design generation |
| `build_prompts.py`, `build_tasks.py`, `run_tasks.py`, `validate.py` | #7 Generation pipeline |
| Subcomandos do `SKILL.md` (orquestração) | #8 Orchestrator skill |

Foundation entrega **a base sobre a qual #2-#8 são implementados**. Sem Foundation, qualquer outro sub-projeto inventa premissas que depois colidem.

---

## 2. Layout do plugin (final)

> Fonte: `DESIGN.md §3, "Layout do plugin (final)"`

```
plugins/nanobanana/skills/generate-ad/
├── SKILL.md                          # encolhido — só conduz subcomandos
├── DESIGN.md                         # design overview do refactor v2
├── ORCHESTRATION.md                  # contratos formais entre subagentes
├── references/
│   ├── research-agent.spec.md        # contrato do voice-researcher (Fase 0)
│   ├── copy-agent.spec.md            # contrato do copy-writer (Fase 3.5a)
│   ├── design-agent.spec.md          # contrato do design-writer (Fase 3.5b)
│   ├── agent-tools.json              # JSON Schema dos outputs dos 3 subagentes
│   ├── research_global/              # cache global de research (TTL 90 dias)
│   │   ├── <nicho-slug>.yaml         # cache por nicho
│   │   └── competidores/
│   │       └── <empresa-slug>.yaml   # cache por concorrente (Reclame Aqui)
│   ├── copy_bank_global.yaml         # histórico de copy que funcionou (cross-campanha)
│   ├── design_bank_global.yaml       # histórico de paletas/composições que funcionaram
│   ├── schemas/
│   │   ├── context.schema.json       # schema global do context.md
│   │   ├── pipeline_state.schema.json # schema do pipeline_state.json (NOVO — Foundation)
│   │   ├── bases/                    # schemas-base por família (12 manuais)
│   │   │   ├── price-base.schema.json
│   │   │   ├── feature-base.schema.json
│   │   │   ├── carousel-base.schema.json
│   │   │   ├── meme-cartoon-base.schema.json
│   │   │   ├── meme-photo-base.schema.json
│   │   │   ├── testimonial-base.schema.json
│   │   │   ├── generic-base.schema.json
│   │   │   ├── text-heavy-base.schema.json
│   │   │   └── ...
│   │   └── pt-br-exceptions.txt
│   ├── formats/                      # 432 formatos (#2 Schemas polimórficos preenche os .schema.json)
│   │   ├── F121-price-drop-flash-card.md
│   │   ├── F121.schema.json          # gerado por scanner
│   │   └── ... (×432)
│   ├── copy-playbook.md              # camada de cache de prompt (estática, longa) — #5 preenche
│   ├── design-playbook.md            # idem — #6 preenche
│   └── copy_estatico.agent.final.md  # frameworks de copy (legado, fonte de inspiração)
├── agents/                           # subagentes Claude Code
│   ├── voice-researcher.md           # executa research-agent.spec.md
│   ├── copy-writer.md                # executa copy-agent.spec.md
│   └── design-writer.md              # executa design-agent.spec.md
├── lib/                              # NOVO — bibliotecas Foundation
│   ├── pipeline_state.py             # leitura/escrita atômica do pipeline_state.json
│   ├── trace_id.py                   # geração e propagação de trace_id
│   ├── workspace.py                  # bootstrap, paths, slugs
│   └── external_guard.py             # budget + rate limit + circuit breaker
└── scripts/
    ├── search.py                     # já existe
    ├── get.py                        # já existe
    ├── generate.py                   # já existe (single image)
    ├── scan_formats.py               # #2 — gera 432 .schema.json
    ├── run_research_agent.py         # #3 — Fase 0
    ├── research_voice.py             # #3 — Apify orchestrator
    ├── classify_quotes.py            # #3 — Gemini embed + sentiment
    ├── build_copy.py                 # #5 — Fase 3.5a
    ├── build_design.py               # #6 — Fase 3.5b
    ├── validate_research_external.py # #3
    ├── validate_copy_external.py     # #5
    ├── validate_design_external.py   # #6
    ├── validate_spec.py              # #4 — regras C1-C22
    ├── build_prompts.py              # #7
    ├── build_tasks.py                # #7
    ├── run_tasks.py                  # #7
    ├── validate.py                   # #7 — OCR + color + AR
    └── pipeline_metrics.py           # Foundation — derivadas de .log/*.jsonl
```

**Decisão de Foundation:** introduzir `lib/` como diretório novo. Antes os scripts compartilhavam código por import relativo, o que escala mal. `lib/` separa primitivas reutilizáveis dos scripts de fase.

---

## 3. Layout do workspace por campanha

> Fonte: `DESIGN.md §3, "Workspace (por campanha)"`

```
workspace/YYYY-MM-DD/<campanha-slug>/
├── context.md                        # spec único — fonte de verdade
├── pipeline_state.json               # lifecycle por célula (Foundation)
├── tasks.md                          # gerado por build_tasks.py, executado por run_tasks.py
├── .log/                             # auditoria estruturada por fase
│   ├── research.jsonl
│   ├── copy-build.jsonl
│   ├── design-build.jsonl
│   ├── prompt-build.jsonl
│   ├── generation.jsonl
│   └── foundation.jsonl              # eventos transversais (lock contention, retomada, budget)
├── research/
│   ├── raw/                          # JSONs Apify (auditoria)
│   ├── classified/                   # quotes-{dor,desejo,objecao,prova,mito}.yaml
│   ├── voz_cliente.yaml              # consolidado, formato schema
│   ├── objecoes-mapeadas.yaml        # do Reclame Aqui + 1-2★
│   ├── concorrencia.yaml             # pontos fracos do competidor
│   ├── vocabulario.yaml              # palavras IN/OUT
│   ├── metaforas.txt
│   └── research-report.md
├── copy_bank/
│   └── cell_<id>.yaml                # 1 por célula (escrito por subagente)
├── copy_bank.yaml                    # consolidado (merge dos cell_*.yaml)
├── copy_bank.review.md               # mockup ASCII pra humano aprovar
├── design_bank/
│   └── cell_<id>.yaml
├── design_bank.yaml                  # consolidado
├── design_bank.review.md             # swatches ASCII das paletas
├── prompts/                          # 1 .txt por imagem, deterministicamente gerado
│   ├── <trace_id_hash8>-<criativo_id>.txt
│   └── ...
└── output/                           # imagens geradas
    ├── <trace_id_hash8>-<criativo_id>.png
    └── ...
```

### Convenções

- `YYYY-MM-DD` é o dia em que `/generate-ad iniciar` rodou pela primeira vez (não muda em retomada)
- `<campanha-slug>` segue regex `^[a-z0-9][a-z0-9-]{2,48}[a-z0-9]$` (kebab-case)
- `cell_<id>.yaml` usa `<id>` = `<persona>_<hook>_<framework>_<formato_familia>_<funnel>_<placement>`, normalizado pra kebab-case
- Todos os paths gravados em `pipeline_state.json` são **relativos ao root do workspace** (não absolutos). Isso permite mover/arquivar workspace sem rewriting de state.

---

## 4. `pipeline_state.json`

Fonte de verdade do **lifecycle por célula** durante toda a execução do pipeline. Sem este arquivo, qualquer falha = re-run da campanha inteira (custo pleno).

### 4.1 Estrutura

> Fonte: `ORCHESTRATION.md §14.1`

Arquivo: `workspace/<dia>/<campanha>/pipeline_state.json`

```json
{
  "campanha_slug": "creatina-douravita",
  "pipeline_version": "2.0",
  "context_hash": "7a3f9e8b...",
  "trace_id_root": "creatina-douravita-2026-04-25T14:00:00",
  "created_at": "2026-04-25T14:00:00Z",
  "updated_at": "2026-04-25T14:32:15.123Z",
  "phases": {
    "phase_1_research":  {"status": "completed", "started": "...", "ended": "...", "cost_usd": 14.27},
    "phase_2_briefing":  {"status": "completed", "human_gate_at": "..."},
    "phase_3_matriz":    {"status": "completed", "n_celulas": 132},
    "phase_3a_copy":     {"status": "in_progress", "n_total": 132, "n_done": 87, "n_failed": 0, "n_pending": 45, "cost_usd": 18.40},
    "phase_3b_design":   {"status": "pending"},
    "phase_4_validate":  {"status": "pending"},
    "phase_5_generate":  {"status": "pending"}
  },
  "celulas": {
    "P1_curiosity-gap_PAS_F1XX-price_bofu_ig_feed": {
      "status": "copy_approved",
      "copy_id": "COPY_017",
      "design_id": null,
      "trace_id": "creatina-douravita-P1-curiosity-gap-PAS-F1XX-price-ig_feed-1714058400",
      "cost_so_far_usd": 0.45,
      "retries": 1,
      "last_error": null,
      "lock": null
    }
  },
  "alerts": [
    {"ts": "...", "level": "warn", "msg": "12% das células de copy P3 em fallback_pendente"}
  ]
}
```

Campo `lock` quando preenchido: `{"holder": "build_copy.py-pid-12345", "expires": "2026-04-25T14:35:00Z"}`. Usado por `lib/pipeline_state.py` pra evitar race condition em retomada concorrente — ver §4.4.

### 4.2 Estados válidos por célula

> Fonte: `ORCHESTRATION.md §14.2`

```
drafted (matriz definiu)
   ↓
copy_in_progress  → copy_emitted  → copy_validated  → copy_approved (humano aprovou no review)
                       ↓ (validador externo falha)
                   copy_in_progress (retry)
                       ↓ (3 retries)
                   manual_fallback
   ↓
design_in_progress  → design_emitted  → design_validated  → design_approved
                       ↓ (igual copy)
                   manual_fallback
   ↓
built (build_prompts.py escreveu .txt)
   ↓
generated (run_tasks.py gerou .png)
   ↓
image_validated (validate.py OCR+color+AR ok)
   ↓
DONE
```

11 estados possíveis. Transições só pra frente (exceto retry → `copy_in_progress`/`design_in_progress`). `manual_fallback` é estado terminal alternativo: humano resolve manualmente (edita YAML direto ou skipa célula).

### 4.3 Retomada parcial

> Fonte: `ORCHESTRATION.md §14.3`

```bash
/generate-ad retomar creatina-douravita
   → lê pipeline_state.json
   → identifica phases incompletas
   → para phase 3a: identifica células com status != copy_approved E status != manual_fallback
   → re-roda só essas células
   → preserva cost_so_far_usd para enforcement de budget
```

Sem `pipeline_state.json`, retomada teria que re-rodar tudo. Esta é a razão de ser de Foundation.

### 4.4 Escrita atômica + lock [GAP — solução proposta]

`pipeline_state.json` é escrito por múltiplos atores (skill orquestradora, scripts de fase, subagentes via Bash). Sem proteção, race condition corrompe estado. Memória do Round 2 review: "zero proteção de escrita atômica, sem backup/rollback, sem checksum".

**Proposta — biblioteca `lib/pipeline_state.py`:**

```python
# Padrão único de leitura/escrita
with PipelineState.acquire(workspace, holder="build_copy.py") as state:
    state.celulas[cell_id]["status"] = "copy_validated"
    state.celulas[cell_id]["copy_id"] = "COPY_017"
    # commit ocorre no __exit__
```

Mecanismo:

1. **Lock por arquivo**: `flock(2)` em `pipeline_state.json.lock` (advisory lock, único por máquina). Timeout 30s. Failure → erro claro com `holder` atual + `expires`.
2. **Escrita atômica**: write em `pipeline_state.json.tmp.<pid>`, fsync, então `rename(2)` pra `pipeline_state.json`. POSIX garante atomicidade do rename no mesmo filesystem.
3. **Checksum**: campo `_checksum_sha256` (sha256 do JSON sem o próprio campo) escrito junto. Leitura valida; mismatch → erro "estado corrompido, restaurar de backup".
4. **Backup rotativo**: a cada commit bem-sucedido, copia versão anterior pra `pipeline_state.backup.<N>.json` (manter 5 últimas). Restauração manual via `lib/pipeline_state.py --restore N`.
5. **Re-leitura por commit**: o context manager re-lê o arquivo dentro do lock antes de aplicar mudanças (evita leitura stale → write velho).

**Não-objetivos:**
- Não usar SQLite ou DB — overkill, sai do `cat pipeline_state.json` debugável.
- Não usar lock distribuído — escopo é máquina única (servidor compartilhado já é fileserver-like).
- Não há rollback transacional multi-arquivo. Se `cell_<id>.yaml` é escrito mas `pipeline_state.json` não atualiza, retomada detecta inconsistência e re-roda a célula.

### 4.5 Schema JSON

`references/schemas/pipeline_state.schema.json` define o JSON Schema (Draft 2020-12) do arquivo. Validação rodada em todo `acquire()`. Schema permite extensão: `additionalProperties: false` no top-level, mas `phases.*` aceita campos novos pra futuras fases.

---

## 5. Trace ID end-to-end

> Fonte: `ORCHESTRATION.md §15`

Trace ID que cruza todas as fases para debugging:

```
trace_id = <campanha-slug>-<persona>-<hook>-<framework>-<formato_familia>-<placement>-<unix_ts>
exemplo:  creatina-douravita-P1-curiosity-gap-PAS-F1XX-price-ig_feed-1714058400
```

Campos normalizados em kebab-case. `unix_ts` é o segundo em que a célula entrou em `drafted`.

### Propagação obrigatória

- `.log/<phase>.jsonl` — todo evento tem `trace_id` no payload
- Nome do arquivo de prompt: `prompts/<trace_id_hash8>-<criativo_id>.txt` (hash8 = primeiros 8 hex chars do sha256)
- Metadata da imagem PNG: chunk `iTXt` com `trace_id`
- `pipeline_state.json.celulas.<celula_id>.trace_id`
- `copy_bank.yaml[*].trace_id`
- `design_bank.yaml[*].trace_id`

### Implementação — `lib/trace_id.py`

```python
trace_id = TraceID.from_cell(campanha_slug, cell, ts)  # construtor canônico
trace_id.short()                                        # primeiros 8 hex de sha256(trace_id)
trace_id.write_png_metadata(path)                       # injeta no chunk iTXt
```

### Uso para debugging

```bash
grep <trace_id> workspace/<dia>/<slug>/.log/*.jsonl
   → todos os eventos da célula em ordem cronológica
```

---

## 6. `.log/<phase>.jsonl` — formato de auditoria

> Fonte: `ORCHESTRATION.md §12`

Estrutura padrão por evento (JSONL, 1 evento por linha):

```json
{
  "ts": "2026-04-25T14:32:15.123Z",
  "phase": "copy_build",
  "event": "cell_completed",
  "trace_id": "creatina-douravita-P1-curiosity-gap-...",
  "cell": {"persona": "P1", "hook": "curiosity-gap", "framework": "PAS", "formato_familia": "F1XX-price"},
  "candidates_emitted": 4,
  "duration_sec": 47,
  "tokens_input": 18234,
  "tokens_output": 3812,
  "cost_usd": 0.072,
  "retries": 1,
  "self_validation_passed": true,
  "external_validation_passed": true,
  "validation_discrepancy": false,
  "flags": []
}
```

### Campos obrigatórios em todo evento

`ts` (ISO 8601 UTC), `phase`, `event`, `trace_id` (quando aplicável a uma célula).

### Eventos transversais (`.log/foundation.jsonl`)

- `pipeline_state.lock_acquired` / `pipeline_state.lock_released`
- `pipeline_state.lock_contention` (timeout esperando lock)
- `pipeline_state.checksum_mismatch` (corrupção detectada)
- `pipeline_state.backup_rotated`
- `workspace.bootstrap`
- `workspace.resumed`
- `external_budget.warn_80pct`
- `external_budget.hard_cap_hit`
- `external_rate_limiter.semaphore_blocked`
- `external_rate_limiter.circuit_breaker_open`

### Métricas derivadas

Calculadas por `scripts/pipeline_metrics.py`:

- `discrepancy_rate` = % células onde `self_validation_passed` ≠ `external_validation_passed`
- `retry_rate` = retries médio por célula
- `fallback_rate` = % células em `manual_fallback`
- `cost_per_campaign` por phase
- `latency_p50/p95/p99` por phase

Se `discrepancy_rate > 15%`, alerta humano: spec do agente precisa de revisão.

---

## 7. Hash de integridade do `context.md`

> Fonte: `DESIGN.md §4, "Hash de integridade"`

`campanha.hash` (sha256 dos blocos do frontmatter) detecta drift entre spec e tasks. Se humano editar `context.md` depois de `build_tasks.py` rodar, executor recusa rodar até `build_tasks.py` ser refeito.

### Algoritmo

1. Carrega frontmatter YAML do `context.md`
2. Remove o próprio campo `campanha.hash` da estrutura
3. Serializa em JSON canônico (chaves ordenadas, sem espaços supérfluos)
4. `sha256()` da serialização
5. Compara com `campanha.hash` armazenado

`pipeline_state.json.context_hash` armazena o hash vigente quando o pipeline começou. Discrepância detectada em qualquer ponto pausa execução com erro claro:

```
context.md hash mismatch:
  pipeline_state.json: 7a3f9e8b...
  context.md atual:    2c8d1f4a...
  Sugestão: rode `/generate-ad validar <slug>` e depois `/generate-ad retomar <slug>`.
```

Implementação em `lib/workspace.py:context_hash()`. Reutilizada por `validate_spec.py` (#4), `build_prompts.py` (#7), e qualquer script que toque o workspace.

---

## 8. External budget guard

> Fonte: `ORCHESTRATION.md §16.1`

**Pivot já decidido:** plugin Claude Code não rastreia $/token de subagentes (cobrança via Anthropic Pro/Max). Foundation rastreia apenas APIs externas com cobrança própria: **Apify, Gemini, Wavespeed**.

### Configuração default (em `context.md` defaults)

```yaml
defaults:
  budget_apis_externas:
    target_total_usd:        25         # Apify + Gemini + Wavespeed por campanha
    hard_cap_total_usd:      50

    per_provider:
      apify:      {target: 14, hard_cap: 25}    # research scraping
      gemini:     {target: 0.30, hard_cap: 1}   # research classify
      wavespeed:  {target: 11, hard_cap: 25}    # geração 2128 imgs

    alerta_humano_em_pct: 80
    log_a_cada_dolar: true
```

### Implementação — `lib/external_guard.py`

```python
guard = ExternalBudgetGuard.from_context(workspace)
guard.charge("wavespeed", 0.05, trace_id=trace_id)
   # → atualiza pipeline_state.phases.<phase>.cost_usd
   # → emite evento .log/foundation.jsonl
   # → se >= 80% target, emite alert pra humano
   # → se >= hard_cap, raise BudgetExceeded (a menos que --allow-overrun=<provider>:<amt>)
```

Override manual via subcomando: `/generate-ad gerar --allow-overrun=wavespeed:50`. O override é gravado em `pipeline_state.alerts` com `level: "human_override"` e timestamp.

---

## 9. External rate limiter + circuit breaker

> Fonte: `ORCHESTRATION.md §13.2 e §13.3`

**Escopo limitado:** apenas Apify, Gemini, Wavespeed. Não há rate limiter para Anthropic — Claude Code resolve internamente.

### Configuração default

```yaml
defaults:
  concorrencia_externa:
    research_apify:        10        # Apify rate limit ~25 RPM free tier
    research_gemini:       20        # Gemini 2.0 Flash 2000 RPM
    wavespeed_generation:  8         # já provado no generate_batch.py atual

  rate_limit_strategy: "semaphore"
  retry_on_429:
    initial_backoff_ms: 1000
    max_backoff_ms:     30000
    max_retries:        5
    jitter:             true
```

### Implementação — `lib/external_guard.py` (mesma lib)

```python
async with rate_limiter("wavespeed"):
    response = await wavespeed_call(prompt)
```

Semáforo por provider. Backoff exponencial em 429 com jitter (full jitter, AWS-style).

### Circuit breaker

Se um provider tem **5 falhas consecutivas em 60s**, circuit abre por **5 minutos**. Durante abertura:

- Scripts pausam e emitem `.log/foundation.jsonl: external_rate_limiter.circuit_breaker_open`
- Subagente recebe sinal de "provider indisponível" e decide: aguarda, marca célula como `manual_fallback`, ou aborta phase
- Pipeline continua para outras células que não dependam do provider quebrado

Não há circuit breaker para Anthropic — fora do escopo do plugin.

---

## 10. Bootstrap de workspace [GAP — solução proposta]

Não estava specado. Proposta:

### Comando

```bash
python plugins/nanobanana/skills/generate-ad/lib/workspace.py bootstrap <campanha-slug>
```

Ou invocado pela skill: `/generate-ad iniciar <slug>` chama bootstrap se workspace não existe.

### O que faz

1. Valida `<campanha-slug>` contra regex (§3 convenções)
2. Calcula `<dia>` = data UTC atual em `YYYY-MM-DD`
3. Cria diretório `workspace/<dia>/<campanha-slug>/` e subdirs:
   ```
   .log/
   research/{raw,classified}/
   copy_bank/
   design_bank/
   prompts/
   output/
   ```
4. Cria `pipeline_state.json` inicial:
   ```json
   {
     "campanha_slug": "<slug>",
     "pipeline_version": "2.0",
     "context_hash": null,
     "trace_id_root": "<slug>-<iso_ts>",
     "created_at": "<iso_ts>",
     "updated_at": "<iso_ts>",
     "phases": {
       "phase_1_research": {"status": "pending"},
       "phase_2_briefing": {"status": "pending"},
       ...
     },
     "celulas": {},
     "alerts": []
   }
   ```
5. Cria `.log/foundation.jsonl` com primeiro evento `workspace.bootstrap`
6. Idempotente: re-rodar bootstrap em workspace existente não sobrescreve nada, só valida estrutura e reporta.

### Erros

- Slug inválido → erro claro citando regex
- Workspace já existe com `<dia>` diferente → erro "campanha existe em workspace/<outro-dia>/<slug>; use `/generate-ad retomar`"

---

## 11. Convenções de paths e slugs [GAP pequeno]

Consolidação:

| Item | Convenção | Regex / formato |
|---|---|---|
| `<campanha-slug>` | kebab-case, 4-50 chars | `^[a-z0-9][a-z0-9-]{2,48}[a-z0-9]$` |
| `<dia>` | UTC, ISO 8601 date | `YYYY-MM-DD` |
| `<celula-id>` | underscores entre dimensões | `<persona>_<hook>_<framework>_<formato_familia>_<funnel>_<placement>` |
| `<copy_id>` | `COPY_<NNN>` zero-padded | `^COPY_\d{3,}$` |
| `<design_id>` | `DESIGN_<NNN>` | `^DESIGN_\d{3,}$` |
| `<criativo_id>` | `<formato>-v<N>` | `^[FCM]\d{1,3}-v\d+$` |
| Paths em state | relativos ao workspace root | sem `/`, `~`, `..` |
| Trace ID | ver §5 | kebab-case |
| Filename de prompt | `<trace_id_hash8>-<criativo_id>.txt` | hash8 = primeiros 8 hex |

---

## 12. Lacunas pendentes

Sinalizadas pra resolução antes ou durante implementação:

| # | Lacuna | Impacto | Sugestão |
|---|---|---|---|
| L1 | `pipeline_state.schema.json` não escrito | Bloqueia validação de state | Escrever junto com `lib/pipeline_state.py` (1ª task do plan) |
| L2 | Backup rotativo: quantas versões? Quanto tempo retém? | Disco | Default: 5 últimas, sem TTL. Configurável em `context.md` defaults. |
| L3 | Lock timeout default? | UX em concorrência | 30s, configurável |
| L4 | `lib/external_guard.py` é sync ou async? | Integração com subagentes | **Decisão necessária**: subagentes invocam via Bash → sync. Mas paralelismo dentro de scripts é mais fácil async. Proposta: API sync no top, helpers async pra quem precisa. |
| L5 | Onde mora `<campanha-slug>` quando humano roda `/generate-ad pesquisar` ANTES de `iniciar`? | Pesquisa pode ser exploratória, sem campanha ainda | Proposta: research roda em `workspace/<dia>/_research/<nicho-slug>/` e ao rodar `iniciar` é movido pra `<campanha-slug>/research/`. Decisão ainda não tomada — pode ficar pra spec #3. |
| L6 | `iTXt` chunk em PNG: padrão de campos? | Metadata em imagens | Proposta: `Software=generate-ad@v2`, `trace_id=<trace_id>`, `prompt_hash=<sha8 do .txt>`. Detalhar em #7. |
| L7 | `pipeline_metrics.py` é Foundation ou seu próprio módulo? | Localização do código | Foundation: ele só lê `.log/*.jsonl` que Foundation define. Sem dependências de phase específica. |
| L8 | `context.md` não existe quando bootstrap roda. `pipeline_state.context_hash` começa `null`. Quando é populado? | Sequência de bootstrap | Proposta: populado por `validate_spec.py` (#4) ao validar `context.md` pela 1ª vez. |

---

## 13. Não-escopo

Fica explícito o que **não** está em Foundation, pra evitar drift:

- Schema do `context.md` (frontmatter YAML, blocos, regras C1-C22) → **#4 Briefing/Context**
- Schemas polimórficos por AR (`<formato>.schema.json`, `scan_formats.py`) → **#2 Schemas polimórficos**
- Validators externos (`validate_research_external.py`, `validate_copy_external.py`, `validate_design_external.py`) → seus respectivos sub-projetos
- Wrappers de API externa (Apify wrapper, Gemini classify, Wavespeed batch) → seus respectivos sub-projetos
- Conteúdo dos system prompts dos 3 agents → seus respectivos sub-projetos
- `copy-playbook.md` / `design-playbook.md` (camada de cache de prompt) → #5 / #6
- Subcomandos do `SKILL.md` (orquestração, retry inter-fase) → **#8 Orchestrator skill**
- Conteúdo de `tasks.md` e formato dos prompts gerados → **#7 Generation pipeline**

Foundation entrega **infraestrutura compartilhada**, não lógica de fase.

---

## Apêndice A — Mapeamento spec ↔ docs originais

| Seção deste spec | Origem |
|---|---|
| §2 Layout do plugin | `DESIGN.md §3, "Layout do plugin (final)"` |
| §3 Layout do workspace | `DESIGN.md §3, "Workspace (por campanha)"` |
| §4.1 `pipeline_state.json` estrutura | `ORCHESTRATION.md §14.1` |
| §4.2 Estados válidos | `ORCHESTRATION.md §14.2` |
| §4.3 Retomada parcial | `ORCHESTRATION.md §14.3` |
| §4.4 Escrita atômica | **NOVO Foundation** (resolve gap apontado em Round 2 review) |
| §4.5 Schema JSON | **NOVO Foundation** |
| §5 Trace ID | `ORCHESTRATION.md §15` |
| §6 `.log/*.jsonl` | `ORCHESTRATION.md §12` |
| §7 Hash de integridade | `DESIGN.md §4, "Hash de integridade"` |
| §8 External budget guard | `ORCHESTRATION.md §16.1` |
| §9 Rate limiter + circuit breaker | `ORCHESTRATION.md §13.2 e §13.3` |
| §10 Bootstrap | **NOVO Foundation** |
| §11 Convenções | **NOVO Foundation** (consolidação) |
