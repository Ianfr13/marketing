---
name: generate-ad
description: Pipeline completo para geração de criativos estáticos/carousels (anúncios DR Meta) — orquestra 3 subagentes especializados (voice-researcher, copy-writer, design-writer) + scripts mecânicos para geração de imagem via Wavespeed/Nano Banana Pro. Use quando o usuário pedir para gerar/criar/produzir anúncio, criativo, peça, ad, banner, campanha em escala (10+ peças), lote de criativos, ou mencionar placement (feed, stories, reels, carousel), funil (TOFU/MOFU/BOFU), formato (price-drop, testimonial, meme, before/after). Triggers: "criar ad", "gerar anúncio", "campanha de criativos", "monta lote de ads", "preciso de X criativos pra Y", "iniciar campanha generate-ad", "/generate-ad pesquisar/iniciar/copy/design/validar/gerar". Sempre use esta skill — ela é a orquestradora master.
argument-hint: "[subcomando] [slug-da-campanha]"
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Task
---

# Generate Ad — Pipeline Master

Orquestra todo o pipeline de geração de criativos para campanhas DR Meta. **Você é a skill orquestradora** — invoca os 3 subagentes especializados (`voice-researcher`, `copy-writer`, `design-writer`) e os scripts mecânicos.

## Fontes da verdade

Antes de começar qualquer subcomando, você deve estar familiarizado com:

- **Arquitetura geral:** `DESIGN.md` — visão completa do pipeline, decisões, fixes aplicados
- **Contratos formais:** `ORCHESTRATION.md` — DAG, contratos input/output por phase, retry/fallback, concorrência, budget
- **Schemas de output:** `references/agent-tools.json` — JSON Schema dos outputs dos 3 subagentes (usado por validate_*_external.py)
- **Spec de cada subagente:** `references/{research,copy,design}-agent.spec.md` — system prompt completo

Subagentes leem suas próprias specs ao serem invocados. Você não precisa repassar.

## trace_id é auto-propagado

O `trace_id` que aparece em `<workspace>/.log/*.jsonl`, em `pipeline_state.json`,
e em todos os artefatos do pipeline é derivado automaticamente de
`pipeline_state.trace_id_root` (semeado em `bootstrap`). Cada subcomando
deriva o seu próprio sufixo via `lib.trace_id.resolve_default`:

- `pesquisar` → `<root>-research`
- `iniciar`   → `<root>-iniciar`
- `copy`      → `<root>-copy`
- `design`    → `<root>-design`
- `validar`   → `<root>-validar`
- `gerar`     → `<root>-generate`
- `build_prompts` (interno)  → `<root>-build`
- `validate_image` (com `--workspace`) → `<root>-validate`

**O operador NUNCA precisa passar `--trace-id`.** A flag continua aceita em
todos os scripts orquestradores como ponto de extensão (debug,
reprocessamento direto, custom correlation IDs em pipelines externos), mas
o caso de uso normal é deixar a propagação automática.

Para correlacionar logs end-to-end de uma campanha:

```bash
grep <trace_id_root> <workspace>/.log/*.jsonl
```

Quando `pipeline_state.json` está corrompido, ausente, ou tem
`trace_id_root` vazio/não-string, cada script cai para o literal histórico
(`research-orchestrator`, `copy-orchestrator`, `gerar-orchestrator`,
`validar-orchestrator`, `iniciar-orchestrator`, etc.) e emite um evento
`trace_id_default_fallback` em `phase=foundation` para sinalizar a
degradação ao SRE/audit.

A regressão E2E em `tests/orchestration/test_trace_id_e2e.py` semeia um
`trace_id_root` conhecido, roda o pipeline com mocks de subagent + image
provider, e verifica que `grep <root> .log/*.jsonl` retorna eventos de pelo
menos 5 fases distintas (`research`, `copy_build`, `design_build`,
`foundation`, `generation`) em ordem cronológica. `build_prompts` está
exempto da emissão de eventos por design (pure deterministic merge — Plan
08.3-02 Task 3).

## Subcomandos

Antes de executar qualquer subcomando com workspace existente, rode o preflight mecanico:

```bash
python plugins/nanobanana/skills/generate-ad/scripts/orchestrate.py preflight --workspace <workspace> --subcommand <subcomando> [--skip-review]
```

Exit `0` permite seguir; exit `3` indica pre-requisito/gate faltante e imprime JSON com `missing` + `offers`; exit `2` indica workspace ausente. Para chamadas externas, rode budget preflight com `scripts/external_budget_guard.py` antes de Apify/Gemini/Wavespeed. Eventos `subagent_invocation`/Anthropic ficam fora de custo do plugin.


### `/generate-ad pesquisar "<nicho>"` (ou `--slug <slug>`)

Fase 0 — pesquisa de voz do cliente. Invoca subagente `voice-researcher`.

**Inputs:**
- Nicho (string, ex: "creatina suplementação 50+")
- Produto (nome, categoria, marca)
- Público alvo (string)
- Concorrentes conhecidos (opcional)
- Profundidade: `quick` | `standard` (default) | `deep`

**O que faz:**
1. Conversa com operador para coletar briefing inicial
2. Cria workspace `workspace/<dia>/<slug>/` com `research-config.yaml`
3. Invoca via Task:
   ```
   Task(
     description="Research voz cliente: <nicho>",
     subagent_type="voice-researcher",
     prompt=initial_briefing
   )
   ```
4. Aguarda subagente terminar (multi-turn — ele faz scraping Apify, classify Gemini, sintetiza)
5. Roda `python plugins/nanobanana/skills/generate-ad/scripts/validate_research_external.py <workspace>` (validador externo)
6. Se válido, copia para cache global `references/research_global/<nicho-slug>.yaml`
7. Reporta resumo: 145 quotes, 12 objeções, 3 concorrentes, custo Apify $X

**Output:**
- `workspace/<dia>/<slug>/research/voz_cliente.yaml` (+ 5 outros arquivos)
- `workspace/<dia>/<slug>/research/research-report.md` (legível)
- `workspace/<dia>/<slug>/research/briefing-suggestions.yaml` (alimenta Fase 1)

#### Recovery & robustness (Phase 8.5)

Phase 8.5 adicionou cinco linhas de defesa específicas contra os modos de falha
expostos pelo Phase 9 dry-run em 2026-05-07 (Reddit dataset `gC8VH2zW37gWcClGw`,
40 items totais, 28 off-topic). Contexto histórico em `.planning/PESQUISAR-GAPS.md`.

1. **Per-canal `actor_input` schema (`build_actor_input`).** `lib/research_sources.build_actor_input(canal, briefing)`
   constrói o `run_input` Apify e valida contra `references/schemas/research_actor_input.schema.json`
   ANTES de cada call. Para `reddit`, exige `briefing.subreddits` non-empty
   e força `searchLanguage="pt"`. Queries genéricas tipo `"omega 3"` sem
   subreddit lock são estruturalmente impossíveis. Mesmo contrato para
   `youtube` (search_queries + language=pt), `tiktok` (hashtags),
   `reclame_aqui` (companies).

2. **Pre-PII `langdetect` em `research_voice.run_apify_scrape`.** Pipeline
   order: `_normalize_quote → filter_pt_quotes (NEW) → scrub_quotes → embed`.
   Quotes em espanhol (r/Lima_Peru) ou inglês (r/CannedSardines) caem ANTES
   de PII strip e ANTES de Gemini embedding (~25% economia em datasets
   mistos). Eventos `scrape_yielded_zero` e `scrape_empty_result` em
   `<ws>/.log/research.jsonl` sinalizam config drift instantâneo. Field
   `n_quotes_removidas_idioma` no payload `<ws>/research/raw/<canal>.json`.

3. **Dataset ingest CLI (`research_apify_pull.py`).** Quando um actor 404
   (BUG-1) OU quando o subagent foi off-piste e fez chamadas Apify SDK
   manuais que nunca chegaram a `<ws>/research/raw/`, rode:
   ```
   python plugins/nanobanana/skills/generate-ad/scripts/research_apify_pull.py \
       --workspace <ws> --canal reddit --dataset-id <ds-id>
   ```
   Materializa o dataset em shape canônica (mesma de `run_apify_scrape`),
   aplica PII strip, registra cost retroativo via `SyncExternalGuard`
   (`RATE_USD_PER_UNIT[canal] × len(items)` — server-derived, BL-02 closure).
   Idempotente: re-execução emite `cache_hit_local` sem re-cobrar.

4. **Topic-drift gate em `validate_research_external.py` (check `topic_drift`).**
   11ª check §6 do spec. Centroid embedding via `gemini-embedding-001`
   (Phase 8.4 lock) sobre `f"{briefing.nicho} | {briefing.produto.nome} | {briefing.publico_alvo}"`.
   Cada `quote.texto` embebida; cosine vs centroide. Quotes < `relevance_floor`
   (default 0.50) flagged off-topic. Se `pct_off > topic_drift_max_pct`
   (default 40%) → fail `topic_drift_too_high` com mensagem actionable
   ("query too generic — re-scope nicho or relock subreddits/hashtags").
   Defaults precedence per-key: `voz_cliente.defaults` → `briefing.defaults`
   → constants. Fail-soft sem `GEMINI_API_KEY` → info-skip via stderr.
   Flags ops debug: `--skip-topic-drift`, `--relevance-floor`,
   `--topic-drift-max-pct`.

5. **`bucket_floor_mode` opt-in (Phase 8.5-05 / BUG-5).** `defaults.bucket_floor_mode`
   no briefing.json (e em `IniciarInput.defaults`) controla a §6.3
   volume_bucket check:
   - `strict` (default, back-compat): cada bucket precisa ≥ 60% × target
     (`{dor:30, desejo:18, objecao:18, prova-social:12, mito:9}`).
   - `proportional`: floor escala com `min(volume_scraped/target_total, 1.0)`.
     Para campanhas pequenas (< 87 quotes totais) os floors são proporcionais
     ao que foi scrapeado; campanhas grandes clampam para strict. Usar
     quando o volume real for menor que `target_total` (145).
   - `off`: skip o bucket check inteiro, emite uma issue info. Apenas
     dev/test — nunca em produção.

   Override via flag CLI:
   ```
   python plugins/nanobanana/skills/generate-ad/scripts/validate_research_external.py \
       --workspace <ws> --bucket-floor-mode proportional
   ```
   Precedence: `--bucket-floor-mode` > `voz.defaults.bucket_floor_mode` >
   `briefing.defaults.bucket_floor_mode` > `strict`.

**Receita de recovery do Phase 9 dry-run** (sequência canônica quando o agent
quebra parcialmente — exercitada em `tests/research/test_pesquisar_e2e_recovery.py`):

```bash
# 1. research_voice falha com actor-not-found → exit != 0, raw/ vazio.
# 2. Recupera datasets órfãos (operador olha Apify console pelos run IDs).
python .../research_apify_pull.py --workspace <ws> --canal reddit \
    --dataset-id gC8VH2zW37gWcClGw
python .../research_apify_pull.py --workspace <ws> --canal reclame_aqui \
    --dataset-id jfLbrtaI7yz89yV1Z

# 3. classify_quotes + sintese de voz_cliente.yaml (subagent ou manual).
# 4. Validar — espera-se topic_drift_too_high se query foi genérica:
python .../validate_research_external.py --workspace <ws>

# 5. Re-escopar query (subagent re-spawn com subreddits locked) E/OU
#    flipar bucket_floor_mode em briefing.json para campanhas pequenas:
python .../validate_research_external.py --workspace <ws> \
    --bucket-floor-mode proportional
```

### `/generate-ad iniciar "<slug>"`

Fases 1+2+3 — produz `context.md` + matriz de teste (operator-confirmed).

**Pré-requisito:** `phases.phase_1_research.status = "completed"` em `pipeline_state.json` (rode `pesquisar` primeiro).

**O que faz:**
1. Operator runs:
   ```
   python plugins/nanobanana/skills/generate-ad/scripts/iniciar.py \
       --workspace <ws> --slug <slug> --funnel bofu --persona <name> \
       --oferta <name> --hooks "h1,h2,h3" --frameworks "AIDA,PAS" \
       --formatos "F121,F122" --placements "ig-feed-square,ig-stories" \
       --big-idea "..." [--severidade hard|warn|off] [--verify-evidence]
   ```
   OR `--from-template payload.yaml` para shape não-interativo (mutuamente exclusivo com flags por campo).
2. Script renderiza `<ws>/context.md` (frontmatter validates against `references/schemas/context.schema.json`) + `<ws>/matriz_teste.yaml` (cells expandidas como produto cartesiano persona × hook × framework × formato × placement).
3. Script invoca `python plugins/nanobanana/skills/generate-ad/scripts/validate_spec.py <ws>/context.md --matriz <ws>/matriz_teste.yaml --json` internamente — schema rules + C1–C12 hard-fail; C20 opt-in via `--verify-evidence` (D-014); C13–C19+C21–C22 honram `defaults.severidade_validacao` do body `## Defaults`.
4. On validator pass: `phase_2_briefing.status` AND `phase_3_matriz.status` são marcados `completed` atomicamente em UMA `PipelineState.transaction(holder_label="iniciar-orchestrator")` (ambos ou nenhum).
5. On validator fail: `phase_2_briefing.status="failed"` em transação separada; `phase_3_matriz` permanece intocado.

**Output:** `<ws>/context.md` + `<ws>/matriz_teste.yaml`; preflight de `copy` passa.

**Exit codes:** 0 ok / 1 runtime / 2 missing workspace, missing required flag ou research not yet completed / 3 validator failed.

### `/generate-ad copy "<slug>"`

Fase 3.5a — preenche `copy_bank.yaml` invocando `copy-writer` em paralelo por célula.

**Pré-requisito:** `context.md` validado.

**O que faz:**
1. Lê `<workspace>/context.md` (operator decisions: funil/persona/oferta/big_idea/mecanismo_unico) + `<workspace>/matriz_teste.yaml` (cells); fall back para `research/briefing-suggestions.yaml` apenas quando `context.md`/`matriz_teste.yaml` ausentes (warning event `briefing_legacy_fallback` é emitido com payload `missing`).
2. Para cada batch de até 8 células, invoca:
   ```
   for cell in batch:
     Task(
       description=f"Copy {cell.id}",
       subagent_type="copy-writer",
       prompt=render_cell_input(cell, context, history)
     )
   ```
3. Aguarda batch terminar, processa próximo
4. Subagentes escrevem em `workspace/<dia>/<slug>/copy_bank/cell_<id>.yaml`
5. Após todos: roda `python scripts/validate_copy_external.py <workspace>` (B7 enforcement)
6. Para discrepâncias (self vs external), invoca novo Task com erro injetado (até 3 retries)
7. Após 3 retries falhos, marca célula `fallback_pendente`
8. Merge em `copy_bank.yaml` consolidado
9. Gera `copy_bank.review.md` com mockup ASCII para humano

**Output:**
- `workspace/<dia>/<slug>/copy_bank.yaml` (consolidado)
- `workspace/<dia>/<slug>/copy_bank.review.md` (revisão humana)

**Gate humano obrigatório:** humano revisa `copy_bank.review.md` e marca aprovação manual no YAML antes de Fase 3.5b.

### `/generate-ad design "<slug>"`

Fase 3.5b — preenche `design_bank.yaml` invocando `design-writer` por (formato × hook × copy_id).

**Pré-requisito:** `copy_bank.yaml` aprovado.

**O que faz:**
1. Lê `copy_bank.yaml` e expande células de design (1 por formato × hook × copy_id, **não** por placement)
2. Para cada batch de até 8 células:
   ```
   Task(
     description=f"Design {cell.formato} × {cell.hook}",
     subagent_type="design-writer",
     prompt=render_design_input(cell, context, copy_entry)
   )
   ```
3. Subagentes escrevem em `workspace/<dia>/<slug>/design_bank/cell_<id>.yaml` (**apenas** color_lock + typography + visual_anchors — composition vem do schema)
4. Para CADA placement em `cell.placements_alvo`, resolve composition determinística do `<formato>.schema.json`
5. Roda `python scripts/validate_design_external.py <workspace>` POR AR (recalcula contrast WCAG, valida paleta)
6. Discrepância → retry com erro injetado (até 3)
7. Merge em `design_bank.yaml`

**Output:**
- `workspace/<dia>/<slug>/design_bank.yaml`
- `workspace/<dia>/<slug>/design_bank.review.md` (com swatches ASCII de paleta)

### `/generate-ad validar "<slug>"`

Cross-bank validation + 3 external validators + atomic `phase_4_validate` transition.

**Pré-requisito:** `phase_3b_design.status = "completed"` em `pipeline_state.json` E `design_bank.yaml.aprovado_por` setado (gate humano — bypass com `--skip-review`).

**O que faz:**
1. Operator runs:
   ```
   python plugins/nanobanana/skills/generate-ad/scripts/validate_banks.py <workspace> [--json]
   ```
2. Re-roda `scripts/validate_spec.py` (context.md + matriz_teste), `scripts/validate_copy_external.py` (cell_*.yaml em copy_bank/) e `scripts/validate_design_external.py` (cell_*.yaml em design_bank/) via subprocess.
3. Cruza referências: cada `entries[*].cell.copy_id` em `design_bank.yaml` deve existir em `copy_bank.yaml#/entries[*].id` e não estar `revogado`.
4. Em UMA `PipelineState.transaction(holder_label="validar-orchestrator")`, marca `phase_4_validate.status = "completed"` (todos os checks passaram) ou `"failed"` (qualquer falha). `started` é sticky; `ended` rola a cada run.

**Output:** com `--json`, JSON estruturado `{"valid": bool, "failures": [{"category": "schema|copy_external|design_external|cross_ref", "reason": ...}]}` em stdout. Sem flag, resumo human-readable.

**Exit codes:** 0 ok / 1 runtime / 2 missing workspace (path ausente ou não-dir) / 3 validation failed.

### `/generate-ad gerar "<slug>"`

Fases 6-9 — pipeline mecânico de geração. **Sem LLM.**

**Pré-requisito:** `campanha.status = validated`.

**O que faz:**
1. `python scripts/build_prompts.py <workspace>` — substitui copy_bank + design_bank + composition no template do formato. Gera 1 .txt por imagem em `workspace/<dia>/<slug>/prompts/`
2. `python scripts/build_tasks.py <workspace>` — gera `tasks.md` granular (1 task por imagem)
3. Antes de Wavespeed, rode `python scripts/external_budget_guard.py --workspace <workspace> --provider wavespeed --phase phase_5_generate --amount-usd <estimado>`; respeite alert/block e use `--allow-overrun=wavespeed:<usd>` apenas com aprovacao explicita.
4. `python scripts/run_tasks.py <workspace>` — executor batch, chama Wavespeed para cada prompt, salva PNG, marca `[x]` no tasks.md
5. `python plugins/nanobanana/skills/generate-ad/scripts/validate_image.py --image <png> --expected-pixels <WxH> --expected-text <substr> --expected-palette <hex>` — validador mecânico de imagem: dimensões/AR + OCR PT-BR vs `text_lock` + histograma vs `color_lock`. Falhas emitem `SPELLING ERROR` / `AR EXPLICIT` / `COLOR DRIFT` que `run_tasks.py` injeta na próxima retentativa do prompt.
6. Quando todas as células atingem `status="image_validated"` (ou `DONE`), o finalize hook em `run_tasks.py` (`_maybe_finalize_generate`) marca atomicamente `phase_5_generate.status = "completed"` em UMA `PipelineState.transaction(holder_label="gerar-orchestrator")`; preflight da Phase 9 (E2E acceptance) deixa de bloquear.
7. Falhas viram retry com instrução adicional injetada no prompt

### `/generate-ad status "<slug>"`

Rode `python plugins/nanobanana/skills/generate-ad/scripts/orchestrate.py status --workspace <workspace>` para renderizar `pipeline_state.json` em formato de tabela. Inclui:
- Phase atual + estado por célula
- N imagens geradas / total
- N células em fallback_pendente
- Custo APIs externas até agora

### `/generate-ad retomar "<slug>"`

Rode `python plugins/nanobanana/skills/generate-ad/scripts/orchestrate.py retomar --workspace <workspace>`; o JSON retornado indica o proximo subcomando/fase sem re-rodar trabalho ja completo.

## Workflow típico (E2E)

```
1. /generate-ad pesquisar "creatina 50+"           [voice-researcher subagent]
   → workspace/2026-04-25/creatina-douravita/research/

2. /generate-ad iniciar "creatina-douravita"       [conversa humano]
   → workspace/<dia>/<slug>/context.md validado

3. /generate-ad copy "creatina-douravita"          [132× copy-writer subagent]
   → copy_bank.yaml + copy_bank.review.md
   → [humano aprova]

4. /generate-ad design "creatina-douravita"        [130× design-writer subagent]
   → design_bank.yaml + design_bank.review.md
   → [humano aprova]

5. /generate-ad validar "creatina-douravita"       [validate_spec.py extended]

6. /generate-ad gerar "creatina-douravita"         [scripts mecânicos + Wavespeed]
   → workspace/<dia>/<slug>/output/*.png (2128 imagens)
```

## Ordem de pré-condições

```
voz_cliente.yaml → context.md → copy_bank.yaml → design_bank.yaml → tasks.md → output/*.png
```

Se subcomando é chamado fora de ordem, você reporta o que falta e oferece pra rodar o subcomando anterior.

## Configuração de workspace

```
workspace/
└── YYYY-MM-DD/
    └── <campanha-slug>/
        ├── context.md                    # spec único
        ├── pipeline_state.json           # lifecycle por célula
        ├── tasks.md                      # gerado, executado
        ├── .log/<phase>.jsonl            # auditoria estruturada
        ├── research/
        │   ├── voz_cliente.yaml
        │   ├── objecoes-mapeadas.yaml
        │   ├── concorrencia.yaml
        │   ├── vocabulario.yaml
        │   ├── metaforas.txt
        │   ├── research-report.md
        │   └── briefing-suggestions.yaml
        ├── copy_bank/
        │   └── cell_<id>.yaml            # 1 por célula
        ├── copy_bank.yaml                # consolidado
        ├── copy_bank.review.md           # mockup ASCII para humano
        ├── design_bank/
        │   └── cell_<id>.yaml
        ├── design_bank.yaml
        ├── design_bank.review.md
        ├── prompts/                      # gerados por build_prompts.py
        │   └── <criativo_id>.txt
        └── output/                       # gerados por run_tasks.py
            └── <criativo_id>.png
```

## Format template migration (Phase 8.7)

Phase 9 dry-run revelou que `prompt_builder` dumpava `body_md` inteiro de cada
format file — incluindo "Exemplo Renderizado Douravita Creatina" + cores hex
hardcoded. Resultado: 20 PNGs de creatina foram gerados quando o briefing era
ômega-3 (cross-product LEAK — RC-2 do `.planning/PROMPT-BUILDER-RC.md`).

**Convenção pós-Phase-8.7:**

Cada `.md` em `references/formats/` separa três zonas:

1. **Documentação humana** — Visual DNA, layout, exemplos, compliance — NÃO
   entra no prompt do Nano Banana.
2. **Prompt template operacional** — delimitado por marker explícito:

   ```nano-banana-template
   Create a high-impact ... ad for {PRODUCT_NAME} ...
   COMPOSITION:
   - {HEADLINE} positioning, {ASPECT_RATIO} aspect, {CTA_TEXT} button, ...
   ```

3. **Exemplos brand-specific** — movidos para
   `tests/fixtures/format-examples/<id>-<reference>.yaml` (test-only, fora do
   template operacional).

`prompt_builder.build_prompt()` lê APENAS o conteúdo do bloco
`nano-banana-template` (via `format_loader.Format.template`), substitui as 17
variáveis canônicas (`{PRODUCT_NAME}`, `{HEADLINE}`, `{CTA_TEXT}`,
`{ASPECT_RATIO}`, `{OLD_PRICE}`, `{NEW_PRICE}`, `{DISCOUNT_PERCENT}`,
`{CURRENCY_SYMBOL}`, `{SCARCITY_TAG}`, `{BRAND_PRIMARY}`, `{BRAND_BG}`,
`{BRAND_CTA}`, `{LANGUAGE}`, `{TONE}`, `{PRODUCT_CATEGORY}`,
`{PRODUCT_STYLE}`, `{PRODUCT_HERO_VISUAL}`) usando dict derivado de
`briefing.json` + `copy_entry.text_lock` + `design_entry.color_lock` +
`criativo.aspect_ratio`, e prepende o bloco OVERRIDE (COPY LOCK + DESIGN LOCK)
no TOPO do prompt — não mais no fim, onde o modelo descontava (RC-3).

**Validação automática:**

```bash
# Cross-format contamination scan — exit 0 quando todos os 432 templates
# estão limpos de "Creatina" / "Douravita" inline literals.
python plugins/nanobanana/scripts/audit_formats.py
python plugins/nanobanana/scripts/audit_formats.py --json   # CI integration
```

```bash
# Smoke-test live (gated em GEMINI_API_KEY) — gera 1 PNG real ômega-3 e
# valida via OCR que cross-product LEAK foi de fato eliminado.
cd plugins/nanobanana && pytest tests/test_prompt_builder_smoke_live.py -v -m smoke
```

**Quando adicionar novo format:**

1. Estruture o `.md` com fenced block `​```nano-banana-template ... ​```` (o
   primeiro fence dentro de "## Prompt Template Nano Banana Pro" é o canônico
   — non-greedy regex; variant blocks podem seguir bare).
2. NÃO embuta exemplos com nomes de produtos/marcas/preços específicos
   dentro do block — use placeholders `{PRODUCT_NAME}`, `{NEW_PRICE}` etc.
3. Mova qualquer "Exemplo Renderizado" para
   `tests/fixtures/format-examples/<id>-<reference>.yaml`.
4. Rode `python plugins/nanobanana/scripts/audit_formats.py` antes de commit
   — exit 1 indica contamination que vazaria para o modelo.

### Phase 8.8: hex placeholderize (color taxonomy)

Phase 8.7 fechou cross-product LEAK (Creatina vs Ômega 3); Phase 8.8 fecha
**inconsistência de fundo**: dry-run #2 mostrou que 4/5 hooks ômega-3 saíram
com fundo F121 default (vermelho/laranja) ignorando o `design_lock` azul
Douravita (#1E3A8A) — só 1/5 (PAS) honrou a paleta. Fix: substituir todo hex
literal **dentro** de blocos `nano-banana-template` por um dos 12 placeholders
semânticos abaixo, que o `prompt_builder` resolve em runtime via cascade
`design_lock > template_color_defaults > universal default`.

**12 papéis canônicos:**

| Placeholder         | Source priority                                                   | Default fallback |
|---------------------|-------------------------------------------------------------------|------------------|
| `{BG_PRIMARY}`      | `design_lock.fundo` → `template_color_defaults.BG_PRIMARY`        | (required)       |
| `{BG_SECONDARY}`    | `design_lock.fundo_secundario` → `template_color_defaults.BG_SECONDARY` → `{BG_PRIMARY}` | (collapses gradient) |
| `{TEXT_PRIMARY}`    | `design_lock.texto_principal` → `template_color_defaults.TEXT_PRIMARY` | (required)       |
| `{TEXT_MUTED}`      | `design_lock.texto_secundario` → `template_color_defaults.TEXT_MUTED` | (required if used) |
| `{ACCENT}`          | `design_lock.headline_destaque` → `design_lock.cta_bg` → `template_color_defaults.ACCENT` | (required if used) |
| `{CTA_BG}`          | `design_lock.cta_bg` → `template_color_defaults.CTA_BG`           | (required)       |
| `{CTA_TEXT}`        | `design_lock.cta_text` → `template_color_defaults.CTA_TEXT`       | (required; canonical copy CTA wins on legacy F121-style name collision) |
| `{BORDER}`          | `design_lock.divisor` → `template_color_defaults.BORDER`          | (required if used) |
| `{BADGE_BG}`        | `design_lock.alert_color` → `{ACCENT}` → `template_color_defaults.BADGE_BG` | (required if used) |
| `{BADGE_TEXT}`      | `design_lock.badge_text` → `template_color_defaults.BADGE_TEXT`   | `#FFFFFF`        |
| `{HIGHLIGHT_BURST}` | `template_color_defaults.HIGHLIGHT_BURST` → `{ACCENT}`             | (required if used) |
| `{SHADOW}`          | `template_color_defaults.SHADOW`                                   | `#000000`        |

`design_lock` (operator/agent) sempre vence sobre `template_color_defaults`
(format author). Universal defaults (`BADGE_TEXT=#FFFFFF`, `SHADOW=#000000`)
existem só para os papéis com fallback sensato independente da paleta.

**Workflow para autor de novo format:**

1. Escrever o template usando placeholders semânticos, NÃO hex literal
   (ex: `Background: saturated gradient from {BG_PRIMARY} to {BG_SECONDARY}`).
2. Adicionar `template_color_defaults: { BG_PRIMARY: "#XXXXXX", ... }` no
   frontmatter listando o hex sensato para CADA placeholder usado no template.
3. Rodar `python plugins/nanobanana/scripts/audit_formats.py --check-hex`
   — exit 0 quando o template está limpo de literais; exit 1 lista violações.

**Migração de format existente com hex hardcoded:**

```bash
python plugins/nanobanana/scripts/refactor_format_hex.py --formats-dir <path>
```

Idempotente (segundo-run reporta 0 mudanças). Heurística cobre 5 layers:
positional CTA bg-vs-text disambiguation, lexicon (CTA/badge/border/etc.),
gradient pair detection, segment-level color-name fallback, ACCENT catch-all.
Casos ambíguos viram `{ACCENT}` em vez de continuar como hex literal.

**Audit invariant:**

`audit_formats.py --check-hex` (default ON Phase 8.8+) falha CI se algum hex
sobrar **dentro** de bloco template. Hex **fora** do template (Visual DNA,
Variações A/B, Compliance docs) é documentação intencional e é preservado
byte-identical pelo migrator — só o que vai para o modelo é placeholderizado.

**Smoke-test live (Phase 8.8 §SC#4):**

```bash
cd plugins/nanobanana && pytest tests/test_hex_placeholderize_smoke_live.py -v -m smoke
```

5 PNGs (~$0.20) com SAME `design_lock` azul Douravita × 5 hooks distintos.
Pre-flight prompt-text gate aborta spend se `#1E3A8A` ausente OU `#E63946`/
`#FF6B35` (defaults F121 pre-08.8) leakam. Phase 8.8-03 confirmou 5/5 azul:
PNGs em `/tmp/phase-08.8-03-smoke/smoke_<hook>.png`.

## Recovery de erros comuns

| Erro | Ação |
|------|------|
| Subagente reporta `celula_problematica` | Mostra ao humano, pergunta se aceita ou refaz com hook diferente |
| Validador externo discorda do self_validation | Retry direcionado com erro injetado (até 3 tentativas) |
| Wavespeed 429 | Backoff exponencial, retry |
| OCR detecta texto em inglês | Regenera com instrução PT-BR explícita |
| Cobertura matriz < 80% | Alerta humano, oferece rodar células faltantes |

## Referências (para você ler quando precisar)

- `DESIGN.md` — arquitetura completa, fixes aplicados, custos
- `ORCHESTRATION.md` — contratos formais, retry/fallback, paths
- `references/agent-tools.json` — schemas dos outputs dos 3 subagentes
- `references/research-agent.spec.md` — spec do voice-researcher
- `references/copy-agent.spec.md` — spec do copy-writer
- `references/design-agent.spec.md` — spec do design-writer
- `references/copy_estatico.agent.final.md` — frameworks de copy DR (referenciado por copy-writer)
- `references/formats/<ID>.md` — templates dos 432 formatos
- `references/formats/<ID>.schema.json` — schemas polimórficos por AR

Não carregue tudo de uma vez. Read sob demanda.
