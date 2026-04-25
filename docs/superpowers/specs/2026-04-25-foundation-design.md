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
- `<cell_id>` (chave em `pipeline_state.celulas[*]`) usa **underscores entre dimensões**, **hífens dentro de tokens**: `<persona>_<hook>_<framework>_<formato_familia>_<funnel>_<placement>`. Exemplo: `p1_curiosity-gap_pas_f1xx-price_bofu_ig-feed`. **Não** é kebab-case puro — é "snake-of-kebab". Cada token interno (ex: `curiosity-gap`, `f1xx-price`, `ig-feed`) já é kebab. Tokens são forçados a lowercase.
- `cell_<id>.yaml` no filesystem usa o mesmo `<cell_id>` da chave do JSON
- Todos os paths gravados em `pipeline_state.json` são **relativos ao root do workspace** (ex: `copy_bank/cell_x.yaml`, `prompts/abc12345-F121-v1.txt`). Não há paths absolutos. Não há `~`, `..`. Pode haver `/` (separador de subdirs do workspace) — reformulando regra antiga em §11.

---

## 4. `pipeline_state.json`

Fonte de verdade do **lifecycle por célula** durante toda a execução do pipeline. Sem este arquivo, qualquer falha = re-run da campanha inteira (custo pleno).

### 4.1 Estrutura

> Fonte: `ORCHESTRATION.md §14.1`

Arquivo: `workspace/<dia>/<campanha>/pipeline_state.json`

```json
{
  "_warning": "Mutate ONLY via lib/pipeline_state.py. Direct edits invalidate _checksum_sha256 and abort next read.",
  "_checksum_sha256": "ab12cd34...",
  "campanha_slug": "creatina-douravita",
  "pipeline_version": "2.0",
  "context_hash": "7a3f9e8b...",
  "trace_id_root": "creatina-douravita-2026-04-25T14:00:00",
  "created_at": "2026-04-25T14:00:00Z",
  "updated_at": "2026-04-25T14:32:15.123Z",
  "phases": {
    "phase_1_research":  {"status": "completed", "started": "...", "ended": "...", "cost_usd": "14.2700"},
    "phase_2_briefing":  {"status": "completed", "human_gate_at": "..."},
    "phase_3_matriz":    {"status": "completed", "n_celulas": 132},
    "phase_3a_copy":     {"status": "in_progress", "n_total": 132, "n_done": 87, "n_failed": 0, "n_pending": 45, "cost_usd": "18.4000"},
    "phase_3b_design":   {"status": "pending"},
    "phase_4_validate":  {"status": "pending"},
    "phase_5_generate":  {"status": "pending"}
  },
  "celulas": {
    "p1_curiosity-gap_pas_f1xx-price_bofu_ig-feed": {
      "status": "copy_approved",
      "copy_id": "COPY_017",
      "design_id": null,
      "criativo_id": "F121-v1",
      "trace_id": "creatina-douravita-p1-curiosity-gap-pas-f1xx-price-bofu-ig-feed-1714058400",
      "cost_so_far_usd": "0.4500",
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

**Campos por célula** (schema completo enforced por `pipeline_state.schema.json`):

| Campo | Tipo | Quando preenchido |
|---|---|---|
| `status` | enum (§4.2) | sempre |
| `copy_id` | `^COPY_\d{3,}$` ou `null` | após `copy_emitted` |
| `design_id` | `^DESIGN_\d{3,}$` ou `null` | após `design_emitted` |
| `criativo_id` | `^[FCM]\d{1,3}-v\d+$` ou `null` | após `built` (build_prompts.py atribui). **Necessário pra reconciliação multi-arquivo §4.4.9** — `EXPECTED_ARTIFACTS` usa `{trace_hash8}-{criativo_id}` no path |
| `trace_id` | regex §11 | imutável após `drafted` |
| `cost_so_far_usd` | string Decimal 4 casas (§4.4.8) | atualizado por `add_decimal` |
| `retries` | int ≥ 0 | atualizado por `increment` |
| `last_error` | string ou `null` | em retry/fallback |
| `lock` | objeto ou `null` | apenas auditoria |

Campo `lock` quando preenchido (apenas auditoria — fonte de verdade é `flock`, ver §4.4.4):

```json
{
  "hostname": "douravita-server",
  "ts_iso": "2026-04-25T14:32:00.000Z",
  "nonce": "a3f9e8b2",
  "holder_label": "build_copy.py"
}
```

Schema do `lock` é fixo: `{hostname, ts_iso, nonce, holder_label}` — 4 campos, todos obrigatórios quando o objeto existe. Sem PID (PIDs são reutilizados após crash). `nonce` é random hex de 8 chars gerado por commit. `holder_label` é nome curto descritivo do processo (ex: `build_copy.py`, `voice-researcher-agent`, `cli-update`).

`cost_so_far_usd` armazenado como string com 4 decimais (sem float — ver §4.4.8 canonicalização e §4.4.5 op `add_decimal`).

### 4.2 Estados válidos por célula

> Fonte: `ORCHESTRATION.md §14.2` (revisado em multi-LLM review pós-Foundation)

**14 estados possíveis** (12 transitórios + 2 terminais):

```
drafted                                                  ← inicial (matriz_teste definiu célula)
   ↓
copy_in_progress  → copy_emitted  → copy_validated  → copy_approved
                       ↑ (validador externo falha + retry < 3)
                       └────────── copy_in_progress
                                       ↓ (3 retries esgotados)
                                   manual_fallback ────────────────┐ (terminal alt.)
   ↓                                                                │
design_in_progress → design_emitted → design_validated → design_approved
                       ↑ (mesmo padrão)                             │
                       └────────── design_in_progress               │
                                       ↓                            │
                                   manual_fallback ─────────────────┤
   ↓                                                                │
built (build_prompts.py escreveu .txt)                              │
   ↓                                                                │
generated (run_tasks.py gerou .png)                                 │
   ↓                                                                │
image_validated (validate.py OCR+color+AR ok)                       │
   ↓                                                                │
DONE ──────────────────────────────────────────────────── (terminal)┘
```

**Lista exaustiva** (pra schema validation):

```yaml
states:
  transitorios: [drafted,
                 copy_in_progress, copy_emitted, copy_validated, copy_approved,
                 design_in_progress, design_emitted, design_validated, design_approved,
                 built, generated, image_validated]   # 12
  terminais:    [DONE, manual_fallback]                 # 2
```

Transições só pra frente (exceto retry → `copy_in_progress` / `design_in_progress` dentro do mesmo gate). `manual_fallback` é terminal alternativo: humano resolve manualmente (edita YAML direto ou skipa célula). Estado em `pipeline_state.celulas[*].status` MUST estar nesta lista — `pipeline_state.schema.json` enforces.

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

### 4.4 Escrita atômica + lock + reconciliação multi-arquivo

Múltiplos atores escrevem em `pipeline_state.json` durante uma campanha (skill orquestradora, scripts de fase, subagentes invocados via Bash). Sem proteção, race condition corrompe estado. Esta seção define a única forma legítima de mutação.

#### 4.4.1 Regra fundamental: **um único caminho de escrita**

> Toda mutação de `pipeline_state.json` passa pela CLI transacional `lib/pipeline_state.py`. Escrita direta (`cat >`, `jq -i`, `python -c open(...).write(...)`) é proibida.

Defesa em camadas (do mais forte ao mais fraco):

1. **Checksum guard (sempre ativo, mecânico):** §4.4.6 — escrita direta deixa `_checksum_sha256` inválido. Próxima leitura aborta com `PipelineStateCorrupted`. Esta é a garantia **forte** — não depende de nenhuma cooperação.
2. **`_warning` no topo do JSON:** campo visível em qualquer `cat`/editor. Documenta a regra pra humano que abre o arquivo.
3. **Convenção em prompts dos subagentes:** §3.X de cada `*-agent.spec.md` instrui o agente a usar `python lib/pipeline_state.py update ...` e nunca tocar o JSON direto.
4. **Hook PreToolUse do plugin (best-effort, se disponível):** se o framework Claude Code expõe hook PreToolUse capaz de inspecionar paths de tools `Write`/`Edit` (a documentar em #8 Orchestrator), o plugin registra hook que bloqueia operação direta no `pipeline_state.json`. Se a API de hooks não suportar match por path, esta camada vira no-op — checksum guard cobre.

A garantia operacional é a soma das 4. A camada **mecânica** (checksum) é suficiente pra prevenir corrupção; as outras 3 reduzem fricção e dão diagnóstico antes do erro.

#### 4.4.2 API Python (uso interno, scripts e skill)

```python
from lib.pipeline_state import PipelineState
from decimal import Decimal

# Leitura simples (não exige lock — só copia consistente)
state = PipelineState.read(workspace)
print(state.celulas[cell_id]["status"])

# Mutação transacional (lock + re-leitura + escrita atômica + backup)
with PipelineState.transaction(workspace, holder_label="build_copy.py") as txn:
    txn.set(f"celulas.{cell_id}.status", "copy_validated")
    txn.set(f"celulas.{cell_id}.copy_id", "COPY_017")
    txn.increment(f"phases.phase_3a_copy.n_done", 1)            # int em campo int
    txn.add_decimal(f"phases.phase_3a_copy.cost_usd", Decimal("0.072"))  # Decimal em campo string Decimal
    txn.append("alerts", {"ts": "...", "level": "info", "msg": "..."})
    # commit no __exit__ se sem exceção; rollback (descarta) se exceção
```

**Patch operations disponíveis:**

| Op | Tipo do campo | Comportamento |
|---|---|---|
| `set(path, value)` | qualquer | substitui valor |
| `increment(path, by_int)` | `int` (≥ 0) | soma int. Erro se campo não é int. |
| `add_decimal(path, amount: Decimal)` | string com 4 decimais (`"14.2700"`) | parse → soma → format de volta com `ROUND_HALF_UP`, 4 decimais. Não usa float em momento algum (§4.4.8). |
| `append(path, item)` | array | append em array. Erro se campo não é array. |

**Sem mutação direta de `txn.celulas[cell_id]`** — toda mudança é registrada como op explícita, viabilizando merge correto no commit (§4.4.5) e auditoria por evento.

`cost_usd` e `cost_so_far_usd` usam SEMPRE `add_decimal`, nunca `increment`. Schema enforces.

#### 4.4.3 CLI transacional (uso por subagentes via Bash)

```bash
# Update de um campo
python lib/pipeline_state.py update \
  --workspace workspace/2026-04-25/creatina-douravita \
  --path celulas.p1_curiosity-gap_pas_f1xx-price_bofu_ig-feed.status \
  --value copy_validated \
  --holder-label copy-writer-agent

# Increment numérico
python lib/pipeline_state.py increment \
  --workspace ... \
  --path phases.phase_3a_copy.n_done \
  --by 1

# Batch (atomicamente)
python lib/pipeline_state.py batch <<EOF
set celulas.X.status copy_validated
set celulas.X.copy_id COPY_017
increment phases.phase_3a_copy.n_done 1
EOF
```

CLI internamente usa `PipelineState.transaction()` — mesmo lock, mesmo checksum, mesmo backup. Subagentes nunca tocam JSON direto.

#### 4.4.4 Locking — `flock` é fonte de verdade

- **`flock(2)` advisory** em `pipeline_state.json.lock` é a **única** fonte de verdade pra exclusão mútua. Timeout default 30s (configurável via `--lock-timeout` ou env `PIPELINE_LOCK_TIMEOUT`).
- Campo `lock` dentro do JSON é **somente informativo/auditoria**. Pode estar desatualizado (processo morreu, kernel liberou flock, JSON segue com holder antigo). `transaction()` ignora o campo JSON ao decidir adquirir; só o usa pra mensagem de erro.
- Lock holder no JSON é `{hostname, ts_iso, nonce}` — **sem PID** (PIDs são reutilizados após crash; não distinguíveis).
- Lock liberado automaticamente quando file descriptor fecha (kernel garante mesmo em crash). Não há cleanup manual de lock fantasma.

#### 4.4.5 Merge sob lock — semântica de patch operations

Sequência de commit de `transaction()`:

```
1. Adquire flock (timeout aplicável)
2. Re-lê pipeline_state.json do disco (estado base atual)
3. Valida checksum do estado base
4. Aplica TODAS as patch operations registradas (set/increment) sobre o estado base
5. Se conflito (ex: increment de campo que outro processo mudou de tipo): erro tipado
6. Calcula novo checksum
7. Backup do estado base atual (§4.4.7)
8. Escreve atomicamente (§4.4.6)
9. Libera flock
```

**Não há merge three-way de dicts inteiros.** Patch ops são commutativas dentro do mesmo lock (são aplicadas em ordem). Isso elimina o "modifiquei localmente um dict, outra escrita aconteceu, qual ganha?" — não existe "modifiquei localmente".

Quem precisa modificar uma estrutura aninhada (ex: adicionar item a `alerts`): usa `txn.append("alerts", {...})` — também é patch op atômica.

#### 4.4.6 Escrita atômica + checksum

Escrita:

1. Serializa estado em JSON com **canonicalização rigorosa** (§4.4.8)
2. Calcula `sha256` do payload **sem** o campo `_checksum_sha256`
3. Insere `_checksum_sha256` no JSON
4. Escreve em `pipeline_state.json.tmp.<hostname>.<nonce>` (mesmo diretório que destino — garante mesmo filesystem)
5. `fsync(2)` no arquivo .tmp
6. `rename(2)` pra `pipeline_state.json` (POSIX atômico **no mesmo filesystem**)
7. `fsync(2)` no diretório do workspace (durabilidade do rename em filesystems com metadata journaling)

**Cross-filesystem warning:** se workspace está em mount com FS diferente que o `/tmp` ou que o destino final, rename não é atômico. `bootstrap` valida em §10 que `workspace/` e `pipeline_state.json.tmp.*` cohabitam o mesmo FS via `os.stat().st_dev` — falha com erro claro se não.

Leitura sempre valida `_checksum_sha256` antes de retornar. Mismatch → `PipelineStateCorrupted` (erro tipado), instrução pra restaurar de backup (§4.4.7).

#### 4.4.7 Backup rotativo

A cada commit bem-sucedido:

1. **Antes** do rename, dentro do mesmo lock: copia `pipeline_state.json` (estado base já validado em §4.4.5 step 3) pra `pipeline_state.backup.<N>.json` onde `N` rotaciona em 1..5
2. Atualiza ponteiro `pipeline_state.backup.latest -> backup.<N>.json` (symlink)
3. `fsync(dir)` antes de prosseguir pro rename do estado novo

**Garantias:**
- Backup só é criado a partir de estado **com checksum válido** (regra do step 3 do commit)
- Backup vive no mesmo dir do estado → mesmo FS
- 5 últimas versões mantidas, sem TTL. Limite opcional configurável: `--backup-max-mb 50`
- Restauração manual: `python lib/pipeline_state.py restore --workspace <ws> --backup <N>`

#### 4.4.8 Canonicalização do JSON

Pra checksum reproduzível:

```python
canonical = json.dumps(
    state_dict_without_checksum,
    sort_keys=True,           # ordem estável de chaves
    ensure_ascii=False,       # UTF-8 puro
    indent=None,              # sem espaços supérfluos
    separators=(",", ":"),    # sem espaço em separadores
)
canonical_bytes = canonical.encode("utf-8")
checksum = hashlib.sha256(canonical_bytes).hexdigest()
```

**Floats são proibidos** em todo `pipeline_state.json`. Schema enforces: nenhum campo é `number` com decimais — todos os valores monetários são `string` (formato `"%.4f"`) e contadores são `integer`. Booleans/null/strings são triviais.

**Aritmética monetária** (apenas via `add_decimal`):

```python
from decimal import Decimal, ROUND_HALF_UP

current = Decimal("14.2700")
delta   = Decimal("0.0723")
new     = (current + delta).quantize(Decimal("0.0001"), rounding=ROUND_HALF_UP)
# new == Decimal("14.3423")
formatted = f"{new:.4f}"  # "14.3423"
```

Sem `float()` em ponto algum. Sem `repr()` em ponto algum. Conversão é via `Decimal(str_value)` na entrada e `f"{decimal:.4f}"` na saída.

Newline final: arquivo termina com **um** `\n`. Sem BOM.

#### 4.4.9 Reconciliação multi-arquivo

`pipeline_state.json` é fonte de verdade do **lifecycle**, mas células também escrevem artefatos em `cell_<id>.yaml`, `prompts/*.txt`, `output/*.png`. Crash entre artefato e state update pode deixar inconsistência.

**Regra de retomada (§4.3) reforçada:**

```
Pra cada célula em pipeline_state.celulas:
  artefato_esperado = path_do_artefato_pelo_status(célula)
  
  Caso A — state diz status=X mas artefato não existe:
    → status volta pro último válido (rollback do estado lógico)
    → re-roda célula a partir desse ponto
    → log: foundation.jsonl: pipeline_state.reconciliation_rollback
    
  Caso B — artefato existe mas state diz que ainda não:
    → 1) tentar VALIDAR o artefato órfão:
         - YAML: parse + schema check do bank correspondente
         - PNG: header válido + chunk iTXt com trace_id matching
         - .txt prompt: hash matching com trace_hash8 do filename
       → se artefato é íntegro E corresponde à célula esperada:
            → ADOTAR: avançar state pro status apropriado (sem re-gerar)
            → log: pipeline_state.orphan_artifact_adopted
       → se artefato falha validação:
            → mover pra workspace/<dia>/<slug>/.orphans/<ts>/
            → re-gerar
            → log: pipeline_state.orphan_artifact_quarantined
    
  Caso C — state e artefato concordam:
    → continuar normalmente
```

**Salvaguarda contra falsos negativos:** se a reconciliação foi precedida de restore de backup (state pode estar stale), `reconcile` é forçado em modo `--dry-run` (apenas reporta, não move/altera). Operador inspeciona e roda novamente sem `--dry-run` quando seguro. Comportamento padrão fora de pós-restore: aplica mudanças.

Implementação: `python lib/pipeline_state.py reconcile [--dry-run] --workspace <ws>` — chamado **automaticamente** no início de `/generate-ad retomar`. Idempotente.

Mapeamento `status → artefato_esperado` é tabela explícita em `lib/pipeline_state.py`. Usa campos da célula (`cell_id`, `trace_id`, `criativo_id`):

```python
EXPECTED_ARTIFACTS = {
    "copy_emitted":     "copy_bank/cell_{cell_id}.yaml",
    "copy_validated":   "copy_bank/cell_{cell_id}.yaml",
    "copy_approved":    "copy_bank/cell_{cell_id}.yaml",
    "design_emitted":   "design_bank/cell_{cell_id}.yaml",
    "design_validated": "design_bank/cell_{cell_id}.yaml",
    "design_approved":  "design_bank/cell_{cell_id}.yaml",
    "built":            "prompts/{trace_hash8}-{criativo_id}.txt",   # exige criativo_id != null
    "generated":        "output/{trace_hash8}-{criativo_id}.png",
    "image_validated":  "output/{trace_hash8}-{criativo_id}.png",
    "DONE":             "output/{trace_hash8}-{criativo_id}.png",
    # drafted, *_in_progress, manual_fallback: sem artefato esperado
}
```

`criativo_id` é populado por `build_prompts.py` (#7) na transição `design_approved → built`. Antes disso é `null`. Reconciliação que precise de `criativo_id` (status ≥ `built`) e encontra `null` é erro de invariante: `PipelineStateInvariantViolated`.

#### 4.4.10 Cleanup de temporários órfãos

`bootstrap` (§10) e `transaction()` no startup:
- Remove `pipeline_state.json.tmp.*` com mtime > 24h
- Loga `foundation.jsonl: tmp.orphan_removed`
- Não toca em `.tmp` recente (outro processo pode estar mid-write)

#### 4.4.11 Não-objetivos

- Não usar SQLite ou DB — overkill, sai do `cat pipeline_state.json` debugável
- Não usar lock distribuído — escopo é máquina única
- Não há rollback transacional cross-file (ex: state + cell_<id>.yaml atomicamente). Reconciliação (§4.4.9) cobre crashes entre artefato e state.
- Não há merge de mudanças concorrentes "soft" — locking serializa mutações; quem chega depois espera

### 4.5 Schema JSON

`references/schemas/pipeline_state.schema.json` define o JSON Schema **Draft 2020-12** do arquivo. Validação rodada em todo `transaction()` (após merge, antes do checksum). Schema permite extensão: `additionalProperties: false` no top-level, mas `phases.*` aceita campos novos pra futuras fases.

**Draft 2020-12 vs Draft 7 — escopo isolado:** este schema é consumido **apenas** por `lib/pipeline_state.py` (Python `jsonschema>=4.x` suporta 2020-12 nativo). NÃO é entregue à Anthropic Tool Use API. Schemas que vão pra Tool Use (`references/agent-tools.json`) usam Draft 7 conforme §6 do `ORCHESTRATION.md`. Não há cruzamento.

### 4.6 Versionamento e migração

Campo `pipeline_version: "2.0"` no JSON. Se `lib/pipeline_state.py` carrega arquivo com versão menor:

- Major diferente (`1.x` → `2.x`): erro `PipelineStateVersionMismatch`. Migração manual via `python lib/pipeline_state.py migrate --from-version 1 --to-version 2`. Migração lê backup, aplica transformação documentada, escreve novo. Não há migração automática.
- Minor diferente (`2.0` → `2.1`, futuro): leitura aceita, escrita atualiza versão. Mudanças minor são aditivas (campos novos opcionais).
- Patch (`2.0.x`): irrelevante, leitura/escrita transparente.

Pipeline `1.x` (qualquer estado da v1 do plugin) não é migrável automaticamente — é workspace de campanha antiga, não tem analogia direta com lifecycle granular da v2.

---

## 5. Trace ID end-to-end

> Fonte: `ORCHESTRATION.md §15` (revisado em multi-LLM review pós-Foundation: incluir `funnel`, declarar imutabilidade)

Trace ID que cruza todas as fases para debugging:

```
trace_id = <campanha-slug>-<persona>-<hook>-<framework>-<formato_familia>-<funnel>-<placement>-<unix_ts>
exemplo:  creatina-douravita-p1-curiosity-gap-pas-f1xx-price-bofu-ig-feed-1714058400
```

8 dimensões + timestamp. Inclui `funnel` (TOFU/MOFU/BOFU) — sem isso, células iguais nas demais dimensões mas em estágios diferentes do funil colidem.

**Normalização:** todo o trace_id em **lowercase com hífens** (kebab-case puro). Tokens originais com underscores (`ig_feed`) ou maiúsculas (`P1`, `PAS`, `F1XX-price`) são normalizados ao construir: `ig-feed`, `p1`, `pas`, `f1xx-price`.

**`unix_ts`** = segundo em que a célula entrou em `drafted` pela primeira vez. **Imutável** — nunca recalculado. Se célula é "retomada" mantém o `trace_id` original. Se célula é deletada e recriada (raro, manual), gera novo `trace_id` e este substitui o anterior em `pipeline_state.celulas[<id>].trace_id`.

`pipeline_state.celulas[<id>].trace_id` é a fonte de verdade. Outros lugares (logs, copy_bank, design_bank, PNG metadata) **copiam** o valor; nunca recalculam.

### Propagação obrigatória

- `.log/<phase>.jsonl` — todo evento tem `trace_id` no payload
- Nome do arquivo de prompt: `prompts/<trace_id_hash8>-<criativo_id>.txt` (hash8 = primeiros 8 hex chars do sha256)
- Metadata da imagem PNG: chunks `iTXt` reservados pelo Foundation (campos abaixo)
- `pipeline_state.json.celulas.<celula_id>.trace_id`
- `copy_bank.yaml[*].trace_id`
- `design_bank.yaml[*].trace_id`

### PNG metadata — campos reservados pelo Foundation

`#7 Generation pipeline` é responsável por escrever; Foundation define o vocabulário pra que metadata seja consistente:

```
Software=generate-ad@<pipeline_version>
trace_id=<trace_id>
campaign_slug=<campanha-slug>
prompt_hash=<sha8 do .txt do prompt>
created_at=<iso8601>
```

`campaign_slug` permite reconstruir workspace de origem só pelas imagens (útil em handoff manual ou auditoria).

### Implementação — `lib/trace_id.py`

```python
trace_id = TraceID.from_cell(campanha_slug, cell, ts)  # construtor canônico
trace_id.short()                                        # primeiros 8 hex de sha256(trace_id)
trace_id.write_png_metadata(path, extra={"campaign_slug": "...", "prompt_hash": "..."})
```

### Uso para debugging

```bash
grep <trace_id> workspace/<dia>/<slug>/.log/*.jsonl
   → todos os eventos da célula em ordem cronológica
```

---

## 6. `.log/<phase>.jsonl` — formato de auditoria

> Fonte: `ORCHESTRATION.md §12` (revisado em multi-LLM review pós-Foundation: regra de escrita concorrente)

Estrutura padrão por evento (JSONL, 1 evento por linha):

```json
{
  "ts": "2026-04-25T14:32:15.123Z",
  "phase": "copy_build",
  "event": "cell_completed",
  "trace_id": "creatina-douravita-p1-curiosity-gap-pas-f1xx-price-bofu-ig-feed-1714058400",
  "cell": {"persona": "p1", "hook": "curiosity-gap", "framework": "pas", "formato_familia": "f1xx-price", "funnel": "bofu", "placement": "ig-feed"},
  "candidates_emitted": 4,
  "duration_sec": 47,
  "tokens_input": 18234,
  "tokens_output": 3812,
  "cost_usd": "0.0720",
  "retries": 1,
  "self_validation_passed": true,
  "external_validation_passed": true,
  "validation_discrepancy": false,
  "flags": []
}
```

### 6.1 Campos obrigatórios em todo evento

`ts` (ISO 8601 UTC, com milissegundos), `phase`, `event`, `trace_id` (quando aplicável a uma célula).

### 6.2 Escrita concorrente — regra (resolve race condition)

POSIX `O_APPEND` é atômico **apenas** até `PIPE_BUF` (geralmente 4 KiB). Eventos com payloads de erro/metadata podem exceder isso facilmente, causando linhas intercaladas.

**Regra:** scripts e subagentes nunca escrevem direto no `<phase>.jsonl` consolidado. Em vez disso:

1. Cada processo escreve em **arquivo próprio** `<phase>.jsonl.<hostname>.<pid>.<nonce>` no mesmo diretório `.log/`
2. Final da fase OU finalização do processo: hook chama `python lib/logger.py merge --phase <phase>` que concatena os fragmentos no `<phase>.jsonl` consolidado, ordenado por `ts`, sob `flock` no consolidado
3. Fragmentos consumidos são removidos após merge bem-sucedido
4. Leitura por `pipeline_metrics.py` (§6.5) processa **fragmentos + consolidado** — readers veem tudo, mesmo antes do merge

API:

```python
from lib.logger import log_event

log_event(workspace, phase="copy_build", event="cell_completed", trace_id=trace_id, **payload)
# escreve em .log/copy-build.jsonl.<host>.<pid>.<nonce> via O_APPEND
# crash entre eventos: fragmento permanece, próximo merge inclui
```

Subagentes via Bash usam CLI: `python lib/logger.py emit --phase copy_build --event cell_completed --trace-id ... --payload '<json>'`.

**Não há lock em escrita** (cada processo seu fragmento). Lock só no merge.

### 6.3 Eventos transversais (`.log/foundation.jsonl`)

- `pipeline_state.lock_contention` (timeout esperando lock)
- `pipeline_state.lock_commit` (commit bem-sucedido — substitui acquired/released spam)
- `pipeline_state.checksum_mismatch` (corrupção detectada)
- `pipeline_state.backup_rotated`
- `pipeline_state.reconciliation_rollback` (caso A do §4.4.9)
- `pipeline_state.orphan_artifact_moved` (caso B do §4.4.9)
- `pipeline_state.tmp_orphan_removed` (§4.4.10)
- `pipeline_state.version_mismatch` (§4.6)
- `workspace.bootstrap`
- `workspace.resumed`
- `external_budget.warn_80pct`
- `external_budget.hard_cap_hit`
- `external_rate_limiter.semaphore_blocked`
- `external_rate_limiter.circuit_breaker_open`
- `logger.merge_completed`

`lock_acquired` / `lock_released` por commit não são logados — seria volume alto sem valor diagnóstico. Apenas `commit` (sucesso) e `contention` (timeout) são úteis.

### 6.4 Compatibilidade com leitura humana

Apesar dos fragmentos, `cat .log/copy-build.jsonl` no estado consolidado mostra view ordenada e completa. Antes do primeiro merge, humano pode rodar `python lib/logger.py tail --phase copy_build` que faz merge in-memory e printa.

### 6.5 Métricas derivadas

Calculadas por `lib/metrics.py` (lógica) + `scripts/pipeline_metrics.py` (CLI read-only):

- `discrepancy_rate` = % células onde `self_validation_passed` ≠ `external_validation_passed`
- `retry_rate` = retries médio por célula
- `fallback_rate` = % células em `manual_fallback`
- `cost_per_campaign` por phase (soma de `cost_usd` em strings com 4 decimais — ver §4.4.8)
- `latency_p50/p95/p99` por phase

Se `discrepancy_rate > 15%`, alerta humano: spec do agente precisa de revisão.

`pipeline_metrics.py` é **read-only**: nunca muta logs nem state. Tolerante a eventos com schema desconhecido (ignora, não falha) — viabiliza adicionar novos eventos sem quebrar metrics retroativos.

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

### Quando `context_hash` pode ser `null`

Bootstrap (§10) cria pipeline com `context_hash: null` (campanha ainda não tem `context.md` válido). Fases que **toleram** null:

- `phase_1_research` (Fase 0 pode rodar antes do `context.md` estar completo — ver L5)
- `phase_2_briefing` (está construindo o `context.md`)

Fases que **exigem** `context_hash` não-null (e enforcement de igualdade):

- `phase_3_matriz`
- `phase_3a_copy`
- `phase_3b_design`
- `phase_4_validate`
- `phase_5_generate`

Transição pra qualquer fase exigente sem `context_hash` populado é erro tipado `ContextHashRequired`. Populado por `validate_spec.py` (#4) na primeira validação bem-sucedida.

Implementação em `lib/workspace.py:context_hash()`. Reutilizada por `validate_spec.py` (#4), `build_prompts.py` (#7), e qualquer script que toque o workspace.

---

## 8. External budget guard

> Fonte: `ORCHESTRATION.md §16.1` (revisado em multi-LLM review pós-Foundation: API recebe `phase` explícito, define modelo sync/async)

**Pivot já decidido:** plugin Claude Code não rastreia $/token de subagentes (cobrança via Anthropic Pro/Max). Foundation rastreia apenas APIs externas com cobrança própria: **Apify, Gemini, Wavespeed**.

### 8.1 Configuração default (em `context.md` defaults)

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

### 8.2 Modelo sync/async — decisão (resolve L4)

**Decisão (consenso 3/3 reviewers):** núcleo da `lib/external_guard.py` é **async nativo** (`asyncio` + `httpx` + `aiofiles`); fornece **wrapper sync** explícito pra scripts simples (bootstrap, CLI, scripts de subagente via Bash).

```python
# Async (uso interno em scripts paralelos como build_copy.py, run_tasks.py)
from lib.external_guard import AsyncExternalGuard

guard = await AsyncExternalGuard.from_context(workspace)
await guard.charge(provider="wavespeed", amount_usd=0.05,
                   phase="phase_5_generate", trace_id=trace_id)

# Sync (uso por scripts simples e CLI invocada via Bash)
from lib.external_guard import SyncExternalGuard

guard = SyncExternalGuard.from_context(workspace)
guard.charge(provider="wavespeed", amount_usd=0.05,
             phase="phase_5_generate", trace_id=trace_id)
```

Ambos compartilham mesmo backend (`pipeline_state.json` + `.log/foundation.jsonl`). Sync wrapper usa `asyncio.run()` internamente em event loop dedicado por chamada — segura quando chamada do top de um script.

**Subagentes via Bash** usam CLI:

```bash
python lib/external_guard.py charge \
  --workspace ... \
  --provider wavespeed \
  --amount-usd 0.05 \
  --phase phase_5_generate \
  --trace-id ...
```

### 8.3 API `charge()` — campos obrigatórios

```python
guard.charge(
    provider: str,           # "apify" | "gemini" | "wavespeed"
    amount_usd: Decimal,     # exato, em USD; usa Decimal não float (canonicalização §4.4.8)
    phase: str,              # OBRIGATÓRIO: phase em que ocorreu — "phase_1_research", "phase_5_generate", etc.
    trace_id: str | None,    # célula relacionada quando aplicável
)
```

`phase` é obrigatório (resolve M2). API não infere — caller informa explicitamente. Phases válidas em `pipeline_state.schema.json`.

**Efeito:**
- Atualiza `pipeline_state.phases.<phase>.cost_usd` via `txn.add_decimal()` (§4.4.2 — `cost_usd` é string Decimal, não int)
- Emite `.log/foundation.jsonl: external_budget.charged` com payload completo
- Se uso ≥ 80% target: `external_budget.warn_80pct`
- Se uso ≥ hard_cap: `raise BudgetExceeded(provider=, used=, cap=)` — erro tipado, não decisão

Override manual via subcomando: `/generate-ad gerar --allow-overrun=wavespeed:50`. O override é gravado em `pipeline_state.alerts` com `level: "human_override"` e timestamp; `BudgetExceeded` não é levantado pra esse provider durante a vida do override.

---

## 9. External rate limiter + circuit breaker

> Fonte: `ORCHESTRATION.md §13.2 e §13.3` (revisado em multi-LLM review pós-Foundation: erro tipado em vez de delegar política, mesmo modelo sync/async de §8.2)

**Escopo limitado:** apenas Apify, Gemini, Wavespeed. Não há rate limiter para Anthropic — Claude Code resolve internamente.

### 9.1 Configuração default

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

### 9.2 API — async + sync (mesma lib do §8)

```python
# Async (preferido em scripts paralelos)
async with guard.rate_limit("wavespeed"):
    response = await wavespeed_call(prompt)

# Sync (scripts simples)
with guard.rate_limit_sync("wavespeed"):
    response = wavespeed_call_sync(prompt)
```

Semáforo por provider. Backoff exponencial em 429 com jitter (full jitter, AWS-style).

### 9.3 Circuit breaker — Foundation devolve erro tipado, não decisão

Se um provider tem **5 falhas consecutivas em 60s**, circuit abre por **5 minutos**. Durante abertura, qualquer chamada a `guard.rate_limit(provider)` levanta:

```python
raise CircuitBreakerOpen(provider=, opened_at=, retries_until=)
```

Foundation **não decide** o que fazer (Round 2 review apontou: era política orquestracional). Quem captura o erro decide:

- Skill orquestradora (#8): decide globalmente — abortar phase, marcar células como `manual_fallback`, esperar
- Script de fase (#3, #5, #6, #7): decide localmente — geralmente propaga erro pra cima
- Subagente: nunca decide circuit breaker; recebe erro tipado da CLI e reporta no output

Eventos: `.log/foundation.jsonl: external_rate_limiter.circuit_breaker_open` (na abertura) e `.circuit_breaker_closed` (após 5min).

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
4. Cria `pipeline_state.json` inicial **via `PipelineState.transaction()` em modo `bootstrap=True`** — garante que o arquivo já nasça com `_checksum_sha256` válido, `_warning` populado, e schema validado. Não há "estado virgem sem checksum"; toda leitura sempre exige checksum.

   Conteúdo inicial:
   ```json
   {
     "_warning": "Mutate ONLY via lib/pipeline_state.py. Direct edits invalidate _checksum_sha256 and abort next read.",
     "_checksum_sha256": "<computed>",
     "campanha_slug": "<slug>",
     "pipeline_version": "2.0",
     "context_hash": null,
     "trace_id_root": "<slug>-<iso_ts>",
     "created_at": "<iso_ts>",
     "updated_at": "<iso_ts>",
     "phases": {
       "phase_1_research": {"status": "pending"},
       "phase_2_briefing": {"status": "pending"},
       "phase_3_matriz":   {"status": "pending"},
       "phase_3a_copy":    {"status": "pending"},
       "phase_3b_design":  {"status": "pending"},
       "phase_4_validate": {"status": "pending"},
       "phase_5_generate": {"status": "pending"}
     },
     "celulas": {},
     "alerts": []
   }
   ```
5. Cria `.log/foundation.jsonl` com primeiro evento `workspace.bootstrap`
6. **Validação cross-filesystem:** chama `os.stat(workspace).st_dev` e compara com `os.stat(tempfile_dir).st_dev` — devem ser iguais. Falha se workspace e o `.tmp` da escrita atômica (§4.4.6) ficam em filesystems diferentes (rename não-atômico).
7. **Validação de tipo de filesystem:** lê `/proc/self/mountinfo` e verifica que o mount do workspace é um FS local com semântica POSIX completa. Tipos **bloqueados** (rename/flock têm comportamento inconsistente):
   - `nfs`, `nfs4`, `cifs`, `smbfs`, `smb3` (rede)
   - `fuse.*` em geral (depende da implementação; aceitos apenas com flag `--allow-fuse` explícita)
   - `vboxsf`, `9p` (virtualização)
   
   Tipos **aceitos sem questionamento:** `ext4`, `ext3`, `xfs`, `btrfs`, `zfs`, `tmpfs` (com warning sobre durabilidade), `overlay` (Docker — funciona).
8. **Cleanup de órfãos antigos:** remove `pipeline_state.json.tmp.*` com mtime > 24h em todos os workspaces existentes. Loga `tmp.orphan_removed`.
9. Idempotente: re-rodar bootstrap em workspace existente não sobrescreve nada, só valida estrutura e reporta.

### Erros

- Slug inválido → erro claro citando regex
- Workspace já existe com `<dia>` diferente → erro "campanha existe em workspace/<outro-dia>/<slug>; use `/generate-ad retomar`"
- Workspace e tempdir em filesystems diferentes → erro "atomicidade do rename comprometida; mova workspace pra mesmo FS de `<tempdir>`"
- Workspace em FS de rede ou FUSE → erro "filesystem `<tipo>` não tem semântica POSIX confiável (rename/flock); mova workspace pra disco local. Use `--allow-fuse` se entende os riscos."

---

## 11. Convenções de paths e slugs

Consolidação:

| Item | Convenção | Regex / formato |
|---|---|---|
| `<campanha-slug>` | kebab-case, 4-50 chars | `^[a-z0-9][a-z0-9-]{2,48}[a-z0-9]$` |
| `<dia>` | UTC, ISO 8601 date | `YYYY-MM-DD` |
| `<cell_id>` | snake-of-kebab (lowercase), separadores `_` entre dimensões, `-` dentro de tokens | `^[a-z0-9-]+(_[a-z0-9-]+){5}$` (6 dimensões: persona, hook, framework, formato_familia, funnel, placement) |
| `<copy_id>` | `COPY_<NNN>` zero-padded | `^COPY_\d{3,}$` |
| `<design_id>` | `DESIGN_<NNN>` | `^DESIGN_\d{3,}$` |
| `<criativo_id>` | `<formato>-v<N>` | `^[FCM]\d{1,3}-v\d+$` |
| Paths em state | relativos ao workspace root, podem conter `/` (subdirs) | proibido: caminhos absolutos (`^/`), `~`, `..`, NUL byte |
| Trace ID | ver §5 — kebab puro | `^[a-z0-9-]+$` (todos os tokens lowercase, separados por `-`) |
| Filename de prompt | `<trace_hash8>-<criativo_id>.txt` | hash8 = primeiros 8 hex de sha256(trace_id) |
| `pipeline_version` | semver | `^\d+\.\d+(\.\d+)?$` — Foundation atual fixa em `2.0` |

**Validação centralizada** em `lib/conventions.py:assert_valid_path(path, kind)`. Reusada por `pipeline_state.py`, `workspace.py`, `logger.py`. Path inválido → `ConventionViolation` (erro tipado).

---

## 12. Lacunas — status pós multi-LLM review

Após revisão por Gemini + Kimi + Codex (multi-LLM, 2026-04-25), todas as lacunas estão **resolvidas no corpo do spec**. Tabela mantida pra rastreabilidade:

| # | Lacuna original | Resolução | Onde no spec |
|---|---|---|---|
| L1 | `pipeline_state.schema.json` não escrito | Será 1ª task do plan; schema Draft 2020-12; isolado de Tool Use (Draft 7) | §4.5 |
| L2 | Backup rotativo | 5 últimas, sem TTL; limite opcional `--backup-max-mb 50`; sob mesmo lock; só estado com checksum válido | §4.4.7 |
| L3 | Lock timeout | 30s default; configurável via `--lock-timeout` ou env `PIPELINE_LOCK_TIMEOUT` | §4.4.4 |
| L4 | sync vs async | Núcleo async nativo + `SyncExternalGuard` wrapper + CLI pra Bash; mesmo backend | §8.2, §9.2 |
| L5 | Workspace de research pré-campanha | Foundation reserva path `_research/<nicho-slug>/`. Decisão final de mover/copiar fica em #3 Voice Research | §11 (path), spec #3 |
| L6 | PNG metadata | Foundation reserva 5 campos (`Software`, `trace_id`, `campaign_slug`, `prompt_hash`, `created_at`); #7 implementa escrita | §5 (PNG metadata) |
| L7 | `pipeline_metrics.py` localização | Foundation; lógica em `lib/metrics.py`, CLI em `scripts/pipeline_metrics.py`; **read-only** | §6.5 |
| L8 | `context_hash` null no bootstrap | Aceitável em fases 1 e 2; obrigatório a partir de phase_3_matriz; `validate_spec.py` (#4) popula | §7 |
| L9 | `cost_usd` representação numérica | **NOVA — resolvida**: string com 4 decimais (`"14.2700"`) pra canonicalização determinística | §4.4.8 |

### Round 2 multi-LLM review (Gemini + Kimi)

Aplicado em commit posterior. Resoluções:

- **K1 (criativo_id):** adicionado ao schema da célula com tabela completa de campos (§4.1). Reconciliação `EXPECTED_ARTIFACTS` agora referencia campo explícito.
- **K2 (cost_usd tipo):** `add_decimal()` adicionada como op patch específica pra string Decimal 4 casas (§4.4.2). Floats proibidos. `ROUND_HALF_UP`.
- **K3 (PreToolUse hook):** claim reduzida (§4.4.1) — defesa em camadas com checksum como garantia mecânica forte; hook é best-effort.
- **K4 (bootstrap checksum):** §10 step 4 — `pipeline_state.json` inicial criado via `transaction(bootstrap=True)` com checksum válido desde nascimento.
- **K5 (cell_id exemplo):** §4.4.3 corrigido pra exemplo válido em lowercase com 6 dimensões.
- **K6 (lock schema):** §4.1 — schema fixo de 4 campos `{hostname, ts_iso, nonce, holder_label}`.
- **K7 (reconciliação Caso B):** §4.4.9 — validar artefato órfão antes de mover; adotar se íntegro; quarentenar se inválido. `--dry-run` forçado pós-restore de backup.
- **G1 (FS de rede):** §10 step 7 — bloqueio explícito de `nfs/cifs/smbfs/fuse/9p` no bootstrap.

### Lacuna ainda aberta

Nenhuma. O spec está fechado pra `/writing-plans`.

### Decisões revisitáveis (não bloqueiam plan)

- L2 backup quantitativo (5 vs 10) — pode ajustar com base em uso real
- L3 timeout 30s — pode reduzir se uso real mostrar contention raro
- L6 campos PNG adicionais — adicionar se #7 descobrir necessidade
- Round 2 médios/baixos não aplicados (K8-K14, G2-G6) — endereçáveis durante implementação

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
| §4.1 `pipeline_state.json` estrutura | `ORCHESTRATION.md §14.1` (revisado: PID removido, `_warning`/`_checksum_sha256`, `cost_usd` como string) |
| §4.2 Estados válidos | `ORCHESTRATION.md §14.2` (revisado: contagem corrigida 14, lista exaustiva pra schema) |
| §4.3 Retomada parcial | `ORCHESTRATION.md §14.3` |
| §4.4.1 Regra fundamental — único caminho de escrita | **NOVO Foundation** (multi-LLM review) |
| §4.4.2 API Python | **NOVO Foundation** |
| §4.4.3 CLI transacional | **NOVO Foundation** (multi-LLM review) |
| §4.4.4 Locking — `flock` é fonte de verdade | **NOVO Foundation** (multi-LLM review) |
| §4.4.5 Merge sob lock — patch operations | **NOVO Foundation** (multi-LLM review) |
| §4.4.6 Escrita atômica + checksum | **NOVO Foundation** (Round 2 + multi-LLM) |
| §4.4.7 Backup rotativo | **NOVO Foundation** (multi-LLM review: sob mesmo lock + checksum válido) |
| §4.4.8 Canonicalização do JSON | **NOVO Foundation** (multi-LLM review) |
| §4.4.9 Reconciliação multi-arquivo | **NOVO Foundation** (multi-LLM review) |
| §4.4.10 Cleanup `.tmp` órfãos | **NOVO Foundation** (multi-LLM review) |
| §4.5 Schema JSON | **NOVO Foundation** (multi-LLM: isola Draft 2020-12 do Tool Use Draft 7) |
| §4.6 Versionamento e migração | **NOVO Foundation** (multi-LLM review) |
| §5 Trace ID | `ORCHESTRATION.md §15` (revisado: `funnel` adicionado, normalização lowercase, imutabilidade, PNG metadata reservado) |
| §6 `.log/*.jsonl` | `ORCHESTRATION.md §12` (revisado: regra de escrita por fragmento + merge, evita race PIPE_BUF) |
| §7 Hash de integridade | `DESIGN.md §4, "Hash de integridade"` (revisado: declarado fases que aceitam null) |
| §8 External budget guard | `ORCHESTRATION.md §16.1` (revisado: `phase` obrigatório, sync+async, erro tipado) |
| §9 Rate limiter + circuit breaker | `ORCHESTRATION.md §13.2 e §13.3` (revisado: erro tipado, sem delegar política) |
| §10 Bootstrap | **NOVO Foundation** (multi-LLM: validação cross-FS + cleanup órfãos) |
| §11 Convenções | **NOVO Foundation** (consolidação + multi-LLM: cell_id snake-of-kebab, paths podem ter `/`) |
