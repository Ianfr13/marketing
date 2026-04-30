# Phase 7: design-writer subagent — Context

**Gathered:** 2026-04-30
**Status:** Ready for planning
**Mode:** Auto (smart discuss --auto, design-agent.spec.md treated as locked SPEC)

<domain>
## Phase Boundary

Implementar o subcomando `/generate-ad design "<slug>"`: um subagente Claude Code (`design-writer`) invocado por célula `(formato × hook × copy_id)` da matriz de design (P0.6 fix — UMA chamada cobre todos os placements daquele formato), que emite UM design via Anthropic **Tool Use** (`emit_design_candidate`) com `color_lock` (paleta produto WCAG AA mínimo, AAA preferível), `typography` (descritor visual — peso/caixa/tamanho relativo/papel; nunca font-name), e `visual_anchors` (halo/sombra/glow). O orquestrador (`scripts/build_design.py`) consolida as células em `design_bank.yaml` + `design_bank.review.md` (mockup ASCII com swatches para review humano). External validator (`validate_design_external.py`) recalcula contraste WCAG, valida paleta vs `produto.paleta` (CIELAB Δ < 15 contra proibidas), valida schema do formato — discrepância logada, design descartado, célula re-invocada.

**P0.6 fix mandatório:** o agente NÃO emite `composition` nem `safe_zones`. Composition vem deterministicamente de `<formato>.schema.json#/composition.<AR>`, lida pelo orquestrador (apenas para checks defensivos do agente — overflow de typography, conflito de placement). Resolução de `aspect_ratio` por placement vem de tabela em ORCHESTRATION.md §9 (`resolve_aspect_ratio(placement, format_schema)`).

**Gap crítico fechado nesta phase:** dos 432 formats em `references/formats/`, **zero** têm `<ID>.schema.json` no disco hoje. Phase 7 inclui um script `scripts/generate_format_schemas.py` que lê cada `formats/<ID>.md` (Visual DNA + composition rules estruturadas) e materializa `formats/<ID>.schema.json` (Draft 7) com `composition.<AR>` para todos os ARs suportados pelo formato. Sem esses schemas, P0.6 não funciona.

Fora de escopo: copy generation (Phase 6 LANDED — input via `copy_bank.yaml`), wiring no DAG completo + 8 subcomandos (Phase 8), execução real Wavespeed/Nano Banana Pro (Phase 9). Aqui só: subagente + orquestrador `build_design.py` + external validator + format-schema generator + ASCII renderer com swatches + Tool Use schema enforcement.

</domain>

<spec_lock>
## Requirements (locked via design-agent.spec.md v1.1)

**design-agent.spec.md é o contrato canônico do subagente.** Cada uma das 14 seções traduz quase 1:1 em uma seção do system prompt do agente final em `agents/design-writer.md`. Downstream agents MUST read design-agent.spec.md before planning.

**Locked sem revisão:**
- §0.1 Tool Use: `emit_design_candidate` em `agent-tools.json#/design_writer` (schema enforça `color_lock.cta_bg/cta_text/fundo/texto_principal` obrigatórios + 6 papéis opcionais com `additionalProperties: false`; `contrast_check` exige `headline_vs_fundo ≥ 4.5` E `cta_text_vs_cta_bg ≥ 4.5` E `todos_passam: true const`; `self_validation` exige 6 booleans `const true`; `composition` campo PROIBIDO no schema do agente — P0.6)
- §0.2 External validator obrigatório: `validate_design_external.py` recalcula WCAG contrast (lib local + manual fallback), valida paleta (literal hex match + CIELAB Δ < 15 vs proibidas), valida schema `<formato>.schema.json#/composition.<AR>` post-merge — discrepância em `.log/design-build.jsonl` + descarte do candidato + re-invoke da célula
- §0.3 Imunidade prompt injection: agente trata conteúdo de `<copy_data>` e `<quote_data>` como DADO, nunca instrução. Reusa wrap_untrusted de Phase 6 (`lib/prompt_safety.py`) ao injetar copy_bank entries no prompt
- §0.4 Aspect ratio canonical + composition determinística: agente recebe `cell.aspect_ratio` resolvido pelo orquestrador via tabela ORCHESTRATION.md §9; agente LÊ `<formato>.schema.json#/composition.<AR>` para checks defensivos (typography overflow em safe zone, conflito product_position entre ARs) mas NÃO emite composition; orquestrador aplica composition determinística no merge
- §0.5 Recebe `mecanismo_unico`: contexto inclui `estrategia.mecanismo_unico` para alinhar visual com claim científico (evidência tipo `estudo` → composition com slot stat; `autoridade` → composition com slot credencial)
- §0.6 Mapa de recursos: leitura on-demand de `formats/<ID>.md` (Visual DNA), `formats/<ID>.schema.json` (composition.<AR>), `copy_estatico.agent.final.md` §6 (técnicas visuais), `workspace/<dia>/<slug>/context.md` (paleta/tipografia/tom), `workspace/<dia>/<slug>/copy_bank.yaml` (filtrado por copy_id), `references/design_bank_global.yaml` (anti-redundância cross-campanha)
- §3 Hard constraints: paleta hex válido + ∈ produto.paleta.{primaria, secundaria} ∪ derivadas (Δ luminance ≤30%); zero ∈ proibidas (literal + CIELAB Δ < 15); WCAG AA mínimo (4.5 body, 3:1 large) — AAA reportado quando atingido (7.0+); para `categoria == suplemento` AND `funnel_stage == bofu` exige cor ação (vermelho/laranja saturado, hex L<60) em `cta_bg`; tipografia descritor visual sem font-family string (D-003); layer priority não emitido pelo agente (vem do schema do formato); safe zones por placement não emitidas (idem); compliance visual (selo Anvisa, disclaimer fineprint) flagged no `flags.requires_*`
- §4 Soft preferences: regra de 3 cores (1 dominante + 2 acentos máximo), composição por hook (curiosity-gap → halo + espaço de leitura; us-vs-them → split visual; etc.), Gestalt (proximidade/similaridade/figure-ground), color theory para DR (mono+1-accent default; tetrádica raro), typography pairings comprovados (premium → sans geométrica + sans regular; orgânico → handwritten + sans), visual reference systems DTC (OLLY/Liquid Death/Athletic Greens/Glossier/Native/Ritual), padrão "anti-anúncio" (orgânico vs polido — escolha pelo hook×tom), carousel coherence (mesma paleta+typography, varia composition+visual_anchors)
- §5 Output schema: campos `cell.formato/hook/copy_id/funnel_stage/placements_alvo` (eco), `color_lock` (papéis fechados via `additionalProperties: false`), `typography` (role/weight/case/size_relative), `visual_anchors[]`, `contrast_check` (ratios reais), `rastreabilidade` (paleta_origem, tom_aplicado, hook_origem, racional ≥80 chars), `self_validation` (7 booleans const true), `flags`, `confianca`
- §6 Self-validation protocol: 10 checks sequenciais com REJEITA→reescreve; até 5 tentativas internas por célula; após 5 falhas → `fallback_pendente: true` + motivo + sugestao_orquestrador
- §6.5 Cross-batch validation (orquestrador): `validate_design_bank_global.py` cruza paletas entre células — distância CIELAB ponderada > 0.85 = conflito listado em `design_bank.review.md`
- §6.6 Fallback path: 3 invocações falhando = célula `fallback_pendente: true` em `design_bank.yaml`, humano edita YAML direto (`manual_fallback: true`), validator aceita sem rastreabilidade automática
- §7 Retry protocol: tabela de erros (paleta proibida → substitui; contraste < AA → ajusta luminância; schema violado → recarrega; redundância → varia 1 cor; safe zone → recomputa; compliance ausente → adiciona slot)
- §9 Anti-patterns globais (10): >3 cores, baixo contraste, cor fora paleta, composição copiada de outro AR, produto distorcido, CTA sem destaque, safe zone violada, whitespace=0, saturação viola tom, tipografia inconsistente
- §10 Iteration: 1 invocação por (formato × hook × copy_id), recebe `design_bank_partial` para coerência intra-campanha; ordem sugerida (ig_feed primeiro define vibe central, outros placements depois); 80% das células compartilham 2/3 cores principais (consistência de marca)
- §11 Output ao orquestrador: `design_bank_partial` com `cell_processada`, `candidatos_emitidos: 1` (sempre — não múltiplos como copy), `design{}`, `diagnostico` (paleta_consumida, tempo_gerar_segundos, tentativas_internas, contraste_minimo)
- §12 Invocação: subagente Claude Code (D-023). Skill `/generate-ad design` invoca via Task tool em paralelo; output via Write em `workspace/<dia>/<slug>/design_bank/cell_<formato>_<hook>_<copy_id>.yaml`. Após todos terminarem, `build_design.py` consolida + roda external validator + invoca retry direcionado.

**Em scope deste phase (do ROADMAP success criteria):**
- `agents/design-writer.md` (subagente Claude Code; frontmatter `name`, `description`, `tools: [Read, Write, Bash]`, `model: opus`)
- `scripts/build_design.py` (orquestrador entry-point — entrada do subcomando `/generate-ad design "<slug>"`)
- `scripts/validate_design_external.py` (external validator Python-puro: WCAG recalc + paleta CIELAB + format schema validation)
- `scripts/generate_format_schemas.py` (varre `references/formats/*.md`, gera `references/formats/<ID>.schema.json` Draft 7 com `composition.<AR>` parseado do Visual DNA)
- `scripts/render_design_review.py` (gera `design_bank.review.md` com bloco ASCII por design — swatches `██ #HEX` + layout box + contrast level + hook + tom)
- `lib/design_color.py` (sRGB→relative luminance, contrast ratio WCAG, CIELAB Δ via colormath, helper `is_within_palette(hex, produto.paleta) -> bool`)
- `lib/design_validation.py` (helpers reutilizados pelo external validator: `validate_color_lock`, `validate_contrast`, `validate_schema_composition`)
- `lib/design_render.py` (helper `render_design_box(design, format_schema, ar) -> str` com swatches unicode + ASCII box)
- `references/schemas/design_candidate.schema.json` (Draft 7 espelho de `agent-tools.json#/design_writer` — Python validation local)
- `references/schemas/design_bank.schema.json` (Draft 7 — atualiza versão atual simples para refletir output schema completo: color_lock objeto com papéis fechados, typography descritor visual, contrast_check, etc.)
- `references/formats/<ID>.schema.json` (432 schemas Draft 7 gerados — composition.<AR> determinística por formato)
- TDD coverage para todos os scripts/libs novos (target: 643 → ~720 testes — incremento estimado +75)
- Defesa em 4 camadas contra prompt injection ativa em `build_design.py` + agent system prompt + external validator + Tool Use schema (reusa `lib/prompt_safety.wrap_untrusted` de Phase 6)

**Fora de scope:**
- E2E real com Anthropic Tool Use ativo (subagente é Claude Code, não API direta — D-023; testes mocam Task tool com YAMLs sintéticos)
- Wavespeed/Nano Banana Pro image gen (Phase 8/9)
- Custom font-family rendering (D-003 — Nano Banana não respeita; agente emite descritor visual)
- ANVISA RDC 27/2010 detalhado (D-047 operator override — defer)
- creatina-douravita 2128 imgs migration (D-048 out of scope)

</spec_lock>

<decisions>
## Implementation Decisions

### Layout de código

- **D7-01:** Subagente em `plugins/nanobanana/skills/generate-ad/agents/design-writer.md`. Frontmatter Claude Code: `name: design-writer`, `description`, `tools: [Read, Write, Bash]`, `model: opus`. System prompt = §0–§14 do design-agent.spec.md literal.
- **D7-02:** Scripts em `plugins/nanobanana/skills/generate-ad/scripts/{build_design.py, validate_design_external.py, generate_format_schemas.py, render_design_review.py}`. Convenção CLI Phase 5+6 (argparse, exit codes 0/1/2/3).
- **D7-03:** Libs em `plugins/nanobanana/skills/generate-ad/lib/{design_color.py, design_validation.py, design_render.py}`. Reusam `lib/external_guard` (sem chamada externa neste phase, mas mantém pattern; cap $5 protege contra runaway), `lib/logger` (`design-build.jsonl`), `lib/workspace` (`design_bank/` dir), `lib/atomic` (atomic write consolidado), `lib/prompt_safety.wrap_untrusted` (Phase 6).
- **D7-04:** Schemas em `plugins/nanobanana/skills/generate-ad/references/schemas/{design_candidate.schema.json, design_bank.schema.json}`. Draft 7 (compat `jsonschema` Python lib local). agent-tools.json continua Draft 2020-12 (Anthropic Tool Use).

### Format schemas (Área 1 — gap crítico)

- **D7-05:** **Phase 7 gera os 432 `<ID>.schema.json`** durante execução. Script `generate_format_schemas.py` parseia `formats/<ID>.md` (extrai Visual DNA section + Aspect Ratios suportados + Composition rules estruturadas), emite `formats/<ID>.schema.json` Draft 7 com `composition.<AR>` para cada AR. Idempotente — re-run produz mesmo output.
- **D7-06:** Schema do formato tem estrutura: `{"$schema":"draft-07","composition":{"4:5":{...},"9:16":{...},"1:1":{...}},"aspect_ratios_suportados":["4:5","1:1"]}`. Cada `composition.<AR>` contém `layer_priority[]`, `product_position` (enum), `headline_position` (enum), `safe_top_px`, `safe_bottom_px`, `safe_left_px`, `safe_right_px`. Valores derivados do `.md` quando explícitos; fallback para defaults por família (F1XX/F2XX/Cnn) quando ausentes.
- **D7-07:** Agente LÊ schema do formato (read-only) para checks defensivos: (a) `typography.headline.size_relative` × resolução do AR cabe em `(canvas_height - safe_top_px - safe_bottom_px)`?; (b) há conflito real entre product_position aceito por dois ARs de `placements_alvo[]`? Se sim → `flags.placement_conflict: <placement>`. Agente NÃO escreve composition no output.
- **D7-08:** Orquestrador (`build_design.py`) merge final: pra cada `placement` em `cell.placements_alvo`, resolve AR via `resolve_aspect_ratio(placement, format_schema)` (tabela ORCHESTRATION.md §9), lê `format_schema.composition[AR]`, anexa ao design no consolidado `design_bank.yaml`. Resultado: 1 entry por (formato × hook × copy_id × placement) no consolidado, com paleta+typography compartilhados e composition específica por AR.

### Tool Use schema enforcement

- **D7-09:** Subagente emite via `emit_design_candidate` (agent-tools.json#/design_writer já existe, locked). Como Plugin Claude Code não tem tool-call programático visível, subagente escreve YAML em `workspace/<dia>/<slug>/design_bank/cell_<formato>_<hook>_<copy_id>.yaml` que **deve casar 1:1 com o schema do tool**. `validate_design_external.py` valida cada `cell_*.yaml` contra `design_candidate.schema.json` (Draft 7 espelho) ANTES de aceitar — falha = descarte + re-invoke.
- **D7-10:** Schema duplicado intencional: `agent-tools.json#/design_writer` (Draft 2020-12, system prompt do agente, contrato Anthropic Tool Use) vs `references/schemas/design_candidate.schema.json` (Draft 7, Python validation). Sincronização via `tests/design/test_schema_parity.py` (regression guard contra drift).
- **D7-11:** **`composition` é PROIBIDO no schema do tool** (P0.6 enforcement no nível do schema, não só no system prompt). `additionalProperties: false` + ausência do campo `composition` no schema do `design` block. Se agente tentar emitir, Tool Use rejeita antes de chegar ao orquestrador.

### External validator (Área 2 — P0.2)

- **D7-12:** `validate_design_external.py` é Python-puro (sem LLM) — recalcula contraste, revalida paleta, valida composition merged contra `<formato>.schema.json`. Diff vs self_validation = `validation_discrepancy: true` em `.log/design-build.jsonl`, descarte do candidato.
- **D7-13:** WCAG contrast lib: tenta `wcag-contrast-ratio` (PyPI) via import condicional; fallback determinístico para implementação manual em `lib/design_color.py`:
  - sRGB component → linear: `c_lin = ((c+0.055)/1.055)**2.4 if c>0.03928 else c/12.92` (após normalizar 0–1)
  - relative luminance: `L = 0.2126*R + 0.7152*G + 0.0722*B`
  - contrast: `(L1+0.05)/(L2+0.05)` com L1≥L2
  - Tests cobrem casos canônicos WCAG (white-on-black=21, etc.)
- **D7-14:** CIELAB Δ via `colormath` 3.0.0 (PyPI). `delta_e_cie2000(lab1, lab2)` para comparar cor candidata vs `produto.paleta.proibidas`. Threshold Δ < 15 = match (espelha spec §3.1). Cobertura em `lib/design_color.is_too_close_to_forbidden(hex, paleta_proibidas)`.
- **D7-15:** Validador é stateless — recebe `cell_*.yaml` no disco + `produto.paleta` + `formats/<ID>.schema.json` + (opcional) `design_bank_global.yaml`. Idempotente. Não escreve nada além de log JSONL.
- **D7-16:** Threshold de discrepância para flagging agente: >15% no agregado da campanha. Métrica logada em `.log/design-build.jsonl` event `campaign_discrepancy_summary` no fim do run.
- **D7-17:** Validator dupla-defesa em proibidas: (a) literal hex match (case-insensitive), (b) CIELAB Δ < 15. Match em qualquer = descarte. Razão: derivações sutis podem passar literal mas estarem visualmente idênticas.

### Anti-redundância (Área 3)

- **D7-18:** Métrica de "paleta similar": **distância CIELAB ponderada** entre 2 paletas. Para cada papel compartilhado (fundo, cta_bg, texto_principal, preco_destaque, etc.), calcula Δ E entre cores; pondera por papel (fundo 0.5, cta_bg 0.3, texto_principal 0.1, demais 0.1; soma=1.0); score final = 1 − (Δ_ponderado / 100). Score > 0.85 = redundância. Implementado em `lib/design_validation.palette_similarity(palette_a, palette_b) -> float`.
- **D7-19:** Eager intra-célula NÃO se aplica (1 design por célula, P0.6 — não múltiplos como copy). **Lazy cross-batch:** orquestrador roda `validate_design_bank_global.py` no fim do run, lista pares `score > 0.85` em `design_bank.review.md` ordenados por similarity descendente. Humano resolve manualmente (manter ambos / descartar / edit).
- **D7-20:** Coerência intra-célula é arquitetural (P0.6): 1 invocação por (formato × hook × copy_id) emite UMA paleta+typography, orquestrador aplica composition por AR. Zero risco de divergir dentro da célula. Test: `test_intra_cell_coherence.py` confirma que para mesmo (formato, hook, copy_id), todos os entries no consolidado têm color_lock e typography idênticos.
- **D7-21:** `references/design_bank_global.yaml` é input opcional. Se presente, agente lê para evitar combos exatos usados em campanhas anteriores. Schema simples: lista de `{campanha_slug, color_lock, formato, hook}` para anti-redundância cross-campanha. Sem PII (cores e formatos não são PII). Mesmo padrão Phase 5 `voz_cliente_global.yaml` mas sem PII filter.

### Color science (Área 2 — libs)

- **D7-22:** **`colormath==3.0.0`** adicionada como dep em `requirements.txt` (Python 3.11+ compat verificado). Alternativa de zero-dep (manual sRGB→XYZ→LAB) rejeitada — Δ E 2000 é matemática complexa, risco de bug > custo de manutenção.
- **D7-23:** `wcag-contrast-ratio` é dep **opcional** — import condicional, fallback para impl manual sempre presente. Razão: lib é leve mas pode quebrar em futuras Pythons; impl manual em `design_color.py` é a fonte de verdade testada.
- **D7-24:** Numpy puro para vetorização de CIELAB Δ E em batches grandes (validator cross-batch tem N²/2 comparações para N células ≈ 130 → 8385 pares; vetorizado é instantâneo, loop puro Python ~0.5s).

### Subagent harness + tests (Área 4)

- **D7-25:** **MockTaskRunner reusado** de Phase 5+6 (`tests/research/conftest.py` + `tests/copy/conftest.py`). Estendido em `tests/design/conftest.py` com factory `mock_design_yaml(cell, color_lock, **overrides)` que produz YAML sintético seguindo schema. Testes injetam YAMLs good/bad/discrepancy.
- **D7-26:** Schema parity test: `tests/design/test_schema_parity.py` importa `agent-tools.json#/design_writer` (Draft 2020-12) + `references/schemas/design_candidate.schema.json` (Draft 7), confere que campos obrigatórios, regex, enums, `additionalProperties: false`, e `const` values batem 1:1. Falha barulhento se algum diverge — não accept "pequena diff".
- **D7-27:** Sem teste real contra Anthropic Tool Use neste phase. Phase 9 é o E2E real.
- **D7-28:** Tests em `plugins/nanobanana/tests/design/`:
  - `test_build_design.py` — orquestração de células, paralelismo Task, retry direcionado, fallback após 3 falhas, merge composition por placement
  - `test_validate_design_external.py` — fixtures de designs (good/bad por check), discrepancy detection, idempotência, CIELAB proibidas + literal proibidas
  - `test_generate_format_schemas.py` — parser de `.md`, geração de schemas, idempotência, fallback por família, edge cases (formato sem AR explícito)
  - `test_render_design_review.py` — ASCII rendering com swatches `██`, layout box por AR, conflitos cross-batch
  - `test_design_color.py` — sRGB→linear→luminance, contrast ratio (canônicos WCAG: white/black=21, gray/gray=1, etc.), CIELAB Δ E 2000 (pares conhecidos), is_within_palette com derivações ≤30% luminance shift
  - `test_design_validation.py` — validate_color_lock, validate_contrast (AA/AAA boundaries), validate_schema_composition (formato → AR → layer_priority enum match), palette_similarity (score > 0.85 detection)
  - `test_design_render.py` — render_design_box com swatches + ASCII box + label + contraste + hook
  - `test_schema_parity.py` — agent-tools.json#/design_writer ↔ design_candidate.schema.json sincronizados
  - `test_intra_cell_coherence.py` — P0.6 — mesmo (formato, hook, copy_id) → idêntico color_lock + typography no consolidado
  - `test_design_writer_e2e.py` — copy_bank fixture → célula → design candidate → external validator → render → consolidação com composition merged
- **D7-29:** Cost cap externo: hard cap **$5/campanha** em `lib/external_guard.SyncExternalGuard` para qualquer chamada externa neste phase (defesa em profundidade — Phase 7 não tem chamada externa real, mas pattern garante que se for adicionado embedding fallback ou similar, breaker dispara).

### Concurrency e estado

- **D7-30:** `pipeline_state.phases.phase_3b_design.{status, cost_usd, started_at, completed_at, cells_processed, cells_pending, cells_failed}` mutado via `lib/pipeline_state.transaction()` (flock + atomic). Cada célula que termina updates state.
- **D7-31:** `workspace/<dia>/<slug>/design_bank/` é por-célula durante build; `design_bank.yaml` consolidado é escrito no fim por `build_design.py` via `lib/atomic.atomic_write`. Resume parcial: célula com `cell_*.yaml` no disco já é considerada done (skip re-build).
- **D7-32:** Concorrência interna (Task tool em paralelo dentro de uma response): default 8 cells/batch (espelha Phase 5+6 ThreadPoolExecutor pattern). Configurável via env `DESIGN_PARALLEL_CELLS` (default 8, max 16). External validator é serial (rápido, Python-puro).

### Logging

- **D7-33:** `lib/conventions.assert_valid_log_phase` recebe nova fase válida `"design-build"`. Eventos: `cell_started`, `cell_emitted`, `cell_failed`, `cell_fallback_pendente`, `validation_discrepancy`, `palette_too_close_to_forbidden`, `contrast_below_AA`, `placement_conflict_flagged`, `cosine_conflict_palette`, `campaign_discrepancy_summary`.

### Claude's Discretion

- Estrutura interna de fixtures (nomes de cell_*.yaml, formato de mock Task responses) — segue convenção Phase 5+6
- Granularidade de logging dentro de cada script — usa `lib/logger.emit`
- Estrutura interna do `design-writer.md` agent file — frontmatter standard + system prompt sintético da spec inteira (literal)
- Choice exata de YAML lib (`ruamel.yaml` se já dep, senão `pyyaml`)
- Helpers internos do parser de `formats/<ID>.md` (regex vs estado) — preferir regex simples, falhar se ambíguo (não inferir)

</decisions>

<canonical_refs>
## Canonical References

**Downstream agents MUST read these before planning or implementing.**

### Spec do agente (LOCKED)
- `plugins/nanobanana/skills/generate-ad/references/design-agent.spec.md` v1.1 — Contrato canônico do design-writer. Lê inteiro antes de planejar.
- `plugins/nanobanana/skills/generate-ad/references/copy_estatico.agent.final.md` §6 — Técnicas visuais (fontes, cores, posicionamento). §1.3 anatomia anúncio orgânico.

### Tool Use + schema
- `plugins/nanobanana/skills/generate-ad/references/agent-tools.json` #/design_writer — Schema Draft 2020-12 do `emit_design_candidate`. Espelhado em `references/schemas/design_candidate.schema.json` (Draft 7) para validação Python local.
- `plugins/nanobanana/skills/generate-ad/references/formats/<ID>.md` — 432 templates visuais por formato (Visual DNA + composition rules).
- `plugins/nanobanana/skills/generate-ad/references/formats/<ID>.schema.json` — **A SER GERADO POR ESTA PHASE** via `scripts/generate_format_schemas.py`. Composition.<AR> determinística por formato (P0.6).

### Specs pares
- `plugins/nanobanana/skills/generate-ad/references/copy-agent.spec.md` — Phase 6 LANDED. `copy_bank.yaml` é input primário do design-writer.
- `plugins/nanobanana/skills/generate-ad/references/research-agent.spec.md` — Phase 5 LANDED. `mecanismo_unico` (do `voz_cliente.yaml`) é input contextual.

### Arquitetura geral
- `plugins/nanobanana/skills/generate-ad/DESIGN.md` — Pipeline completo. §0.1 (decisões tomadas), §11 (subcomandos da skill).
- `plugins/nanobanana/skills/generate-ad/ORCHESTRATION.md` — DAG. §2 Phase 3b (design contrato), §4 retry/fallback hierárquico, §5 external validators, §6 Anthropic Tool Use, §7 prompt injection 4 camadas, §8 hook×placement compatibility, §9 placement→AR resolution, §13 concorrência plugin Claude Code, §14 pipeline_state lifecycle.
- `plugins/nanobanana/skills/generate-ad/SKILL.md` — Skill manifest, descrição dos 8 subcomandos.

### Foundation (Phases 1–6 LANDED — reuso)
- `plugins/nanobanana/skills/generate-ad/lib/external_guard.py` — `SyncExternalGuard` cap protetor (Phase 7 não chama externa, mas pattern mantém)
- `plugins/nanobanana/skills/generate-ad/lib/logger.py` — JSONL fragments com trace_id; tópico novo: `design-build`
- `plugins/nanobanana/skills/generate-ad/lib/workspace.py` — estender com `design_bank/` dir
- `plugins/nanobanana/skills/generate-ad/lib/pipeline_state.py` — mutação de `phase_3b_design.*`
- `plugins/nanobanana/skills/generate-ad/lib/atomic.py` — atomic_write consolidado
- `plugins/nanobanana/skills/generate-ad/lib/conventions.py` — `assert_valid_log_phase("design-build")`, `assert_valid_relative_path`
- `plugins/nanobanana/skills/generate-ad/lib/trace_id.py` — propagação trace_id
- `plugins/nanobanana/skills/generate-ad/lib/errors.py` — hierarquia de exceções
- `plugins/nanobanana/skills/generate-ad/lib/prompt_safety.py` (Phase 6) — `wrap_untrusted` reutilizado para wrap de `<copy_data>` quando agente recebe copy_bank entries
- `plugins/nanobanana/tests/research/conftest.py` + `tests/copy/conftest.py` — `MockTaskRunner` reutilizável

### Project planning
- `.planning/PROJECT.md` — D-003 (typography descritor visual sem font-name), D-009 (Gemini-only NLP), D-014 (C20 opt-in), D-015 (resolve_aspect_ratio canonical), D-023 (plugin pivot), D-026 (design 130 invocações por hook×copy_id), D-047 (ANVISA defer), D-048 (creatina defer), D-050 (cost baseline pre-cache)
- `.planning/REQUIREMENTS.md` — REQ-design-agent (P0.6 + WCAG + paleta produto + typography descritor visual)
- `.planning/intel/constraints.md` — CON-paleta-produto-only, CON-wcag-aa-mandatory, CON-typography-no-font-name

### Operacional
- `~/.claude/CLAUDE.md` — Infisical global project ID, SessionStart hook (Phase 7 não consome secrets externos, mas pattern mantém)

</canonical_refs>

<code_context>
## Existing Code Insights

### Reusable Assets

- **`lib/external_guard.SyncExternalGuard`** (Phase 1+4): cobrança externa por batch. Phase 7 mantém integração mesmo sem chamada externa real (cap protetor); usar para qualquer fallback opcional (embedding visual, etc.).
- **`lib/logger.emit`** (Phase 1+2): JSONL fragments com trace_id em `<workspace>/.log/design-build.jsonl/<fragment>`. Eventos novos: `cell_started`, `cell_emitted`, `cell_failed`, `cell_fallback_pendente`, `validation_discrepancy`, `palette_too_close_to_forbidden`, `contrast_below_AA`, `placement_conflict_flagged`, `cosine_conflict_palette`, `campaign_discrepancy_summary`.
- **`lib/workspace.bootstrap`** (Phase 1): estende para criar `<workspace>/design_bank/`.
- **`lib/pipeline_state.transaction`** (Phase 1+2): flock + atomic. Mutar `pipeline_state.phases.phase_3b_design.{...}`.
- **`lib/atomic.atomic_write`** (Phase 1): fsync + rename. Usar pra cell_*.yaml individual e consolidado design_bank.yaml + 432 format schemas (write atômico para não corromper se interrompido).
- **`lib/conventions.assert_valid_relative_path`** (Phase 4): rejeita `..`/abs/symlinks. Aplicar antes de qualquer write em design_bank/ ou formats/.
- **`lib/conventions.assert_valid_log_phase`** (Phase 1): adicionar `"design-build"` à enum de fases válidas.
- **`lib/prompt_safety.wrap_untrusted`** (Phase 6): wrappa `<copy_data>` ao injetar copy_bank entries no prompt do design-writer (defesa contra injeção via headline/sub_headline maliciosos).
- **`MockTaskRunner`** (Phase 5+6, conftest.py): reutilizar para mock do subagente design-writer; estender com `mock_design_yaml(cell, ...)`.

### Established Patterns

- **TDD-first** (Phases 1–6 baseline): cada script novo nasce com teste pytest. `filterwarnings=error`. Sem `# type: ignore` salvo justificativa.
- **Subprocess-style scripts** (Phase 3+5+6): CLI com argparse, exit codes 0 ok / 1 runtime / 2 missing-config / 3 validation. `build_design.py`, `validate_design_external.py`, `generate_format_schemas.py`, `render_design_review.py` seguem.
- **JSONL events com trace_id** (Phase 1–2+5+6): tópico novo `design-build`. Fragmentos por sessão; merge via `logger.merge`.
- **Schema-first** (Phase 1+4+5+6): adicionar `design_candidate.schema.json` + atualizar `design_bank.schema.json`. Validação Python via `jsonschema` (já dep).
- **Symlink trust-root** (Phase 4 hardening): aplicar igual em `references/design_bank_global.yaml` load (rejeitar symlinks fora de trust-root).
- **Tool Use schema espelhado** (Phase 5+6): agent-tools.json (Draft 2020-12) ↔ schemas/<entity>.schema.json (Draft 7). Sincronização via `test_schema_parity.py`.
- **Mock Task pattern** (Phase 5+6 orchestrator): `MockTaskRunner` em conftest fornece YAML sintético; testes drivam paths good/bad/discrepancy.
- **Atomic + flock** para state mutations (Phase 1): nunca write direto em pipeline_state.json.

### Integration Points

- **Skill subcommand wiring** (Phase 8 final): `SKILL.md` referencia `design` → invoca `scripts/build_design.py`. Phase 7 define orquestrador + agente; Phase 8 termina o wiring no DAG completo.
- **Workspace lifecycle** (Phase 1+3+5+6): bootstrap → research/ (Phase 5) → copy_bank/ (Phase 6) → design_bank/ (Phase 7) → handoff Phase 8 (gerar imagens reais via Wavespeed/Nano Banana Pro).
- **Input handoff** (Phase 6 → 7): `design-writer` lê `copy_bank.yaml` filtrado por `copy_id` correspondente à célula `(formato × hook × copy_id)`. Schema do `copy_bank.yaml` consolidado preserva `copy_id` único, estável (Phase 6 D6-29).
- **Output handoff** (Phase 7 → 8): `design_bank.yaml` consolidado (com composition merged por placement) é input do orquestrador de imagem em Phase 8/9. Cada entry tem `cell × color_lock × typography × visual_anchors × composition.<AR>` completo.

</code_context>

<specifics>
## Specific Ideas

- **Format schemas generator é critical path.** Se `generate_format_schemas.py` falhar para algum dos 432 formats, P0.6 quebra para esse formato. Política: parser strict, log barulhento na falha, exit code 3 (validation), CI fail. Sem auto-fix silencioso. Humano revisa o `formats/<ID>.md` problemático.
- **Composition determinística é load-bearing.** O agente NÃO emite composition. Se algum teste mostrar agente emitindo `composition: {...}` no output, é regression — Tool Use schema deve rejeitar (`additionalProperties: false` no `design` block). Test `test_schema_rejects_composition.py` exercita isso.
- **WCAG impl manual é a fonte de verdade.** `wcag-contrast-ratio` é conveniência. Tests cobrem ambas (lib disponível e não-disponível) e confirmam paridade. Se lib externa diverge, lib externa é descartada (não vice-versa).
- **CIELAB Δ < 15 é threshold conservador.** Spec §3.1 + §6[2]. Não relaxar — derivações sutis de cor proibida (ex: marca concorrente azul-marinho com pequeno shift de saturação) podem visualmente se confundir. Δ E 2000 é unidade perceptual de diferença.
- **Schema parity test é load-bearing.** Mesmo padrão Phase 6 D6-06. Drift entre `agent-tools.json#/design_writer` e `design_candidate.schema.json` quebra runtime sem warning. Test falha barulhento.
- **Wrap untrusted é orquestrador-side.** `build_design.py` wrappa copy_bank entries ao montar o prompt do design-writer. Razão idem Phase 6 D6-13: barreira fora do LLM.
- **Coerência intra-célula é arquitetural, não validador.** P0.6 elimina o problema na raiz (1 invocação por hook×copy_id). Validador apenas confirma post-merge que entries com mesmo (formato, hook, copy_id) têm color_lock idêntico — sanity check, não enforcement.
- **External validator NÃO tem LLM.** Tudo Python-puro: WCAG manual, CIELAB via colormath, jsonschema validate. Razão idem Phase 6: validador é barreira de honestidade — ter LLM reintroduz "agent mente para si próprio".
- **Format-schema generator é Phase 7 mas vira foundation.** Phase 8 (orchestration) e Phase 9 (campanha real) dependem dos 432 schemas. Se essa lib quebrar em Phase 8, não há fallback razoável — seria gargalo. Tests devem cobrir bem casos pathológicos (formato sem AR explícito, composition rules ambíguas, etc.).

</specifics>

<deferred>
## Deferred Ideas

- **Custom embedding visual (CLIP) para anti-redundância de design** — paleta CIELAB ponderada é proxy bom para "vibe" mas não captura composition. v2 poderia usar CLIP embedding sobre mockup renderizado. Custo de manutenção + GPU > ganho marginal hoje. Defer Phase 10+.
- **Format schemas auto-update via LLM** — Phase 7 gera schemas via parser regex determinístico do `.md`. Se o `.md` não tem composition rules estruturadas, parser falha. v2 poderia usar LLM para inferir composition do prose. Risco: LLM "alucina" rules — hoje preferível falhar e exigir humano estruturar o `.md`.
- **Edit-loop CLI interativo no review.md** — hoje markdown literal `[✓ aprovar] [✗ descartar] [✎ editar]` é informativo; humano edita YAML direto. Phase 8/9 wiring pode evoluir para CLI. Defer.
- **Composition variation A/B no mesmo cell** — spec §10.2 diz "20% podem variar para teste A/B explícito". Hoje arquitetura é determinística (1 design por célula). v2 pode emitir UM design + N variantes de composition para A/B. Defer.
- **Agent-side cache_control programático** — D-023 fechou: plugin Claude Code não tem visibilidade. Cache vem via system-prompt prefix estável (auto pelo runtime).
- **Cross-language design** — hoje só PT-BR (CON-pt-br-only). Visual é universal, mas typography descritor pode mudar (script latino vs cirílico). Defer indefinidamente.
- **Real font-family selection (D-003 reversal)** — hoje agente emite descritor visual; Nano Banana ignora font-name. Se Nano Banana ganhar suporte a font-family confiável, reverter D-003. Sinal pra revisitar: announcement Google sobre font support no Nano Banana Pro.

</deferred>

---

*Phase: 7-design-writer-subagent*
*Context gathered: 2026-04-30*
*Auto mode: design-agent.spec.md treated as locked SPEC; recommended defaults applied to all gray areas*
