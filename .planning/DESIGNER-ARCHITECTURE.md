# Designer Architecture — Current State + Proposed Refactor

**Data:** 2026-05-08
**Trigger:** Phase 9 acceptance gerou 20 PNGs visualmente idênticos (mesmo template F121 × 20). User: "todas só aparece o pote, design tá podre, precisamos melhorar muito."

---

## 1. Causa raiz arquitetural

### O que o "design-writer" faz hoje

Apesar do nome, o agent **NÃO** dirige o visual. Ele só pinta:
- `color_lock` — 8 hex (fundo, texto_principal, cta_bg, cta_text, etc.)
- `typography` — descritor visual (weight, case, role)
- `visual_anchors` — texto descritivo **NÃO USADO** no prompt (só documentação)
- `composition` — geometria (% positions, safe zones)

### Quem realmente dirige o visual

**O format `.md` file.** Ele tem hardcoded:
- Hero shot pose ("Left-center 40% width: photorealistic hero shot of premium supplement, studio lighting hard key light from top-left at 45°, rotated 15° on Y-axis")
- Composition layout fixo
- Lighting style
- Mood (saturação, urgency, premium-discount)

**Resultado:** mesmo format = mesmo visual concept SEMPRE. Headline e cores variam, mas o visual é cookie-cutter.

### Cadeia de responsabilidade atual

```
┌──────────────────────────────────────────────────────────────┐
│ Format .md (humano escreveu pre-roadmap)                     │
│  ├── visual DNA (descrito em prosa)                          │
│  ├── nano-banana-template (Phase 8.7) com placeholders       │
│  │   ├── HERO POSE: hardcoded ("photorealistic hero shot...") │
│  │   ├── COMPOSITION: hardcoded percentages                  │
│  │   └── COLORS: {BG_PRIMARY}, {ACCENT}, etc. (Phase 8.8)    │
│  └── template_color_defaults (Phase 8.8)                     │
└──────────────────────────────────────────────────────────────┘
         ↓
┌──────────────────────────────────────────────────────────────┐
│ design-writer agent (LLM, Claude)                            │
│  ├── outputs color_lock (8 hex)         ← RESPONSÁVEL        │
│  ├── outputs typography                  ← RESPONSÁVEL        │
│  ├── outputs visual_anchors (descritivo) ← IGNORADO          │
│  └── outputs composition (geom)          ← USADO PELO MERGE  │
└──────────────────────────────────────────────────────────────┘
         ↓
┌──────────────────────────────────────────────────────────────┐
│ prompt_builder.build_prompt (Python, deterministic)          │
│  ├── format.format_map(vars)                                  │
│  ├── vars = copy + briefing + design_lock + colors           │
│  └── Substitui placeholders, hero pose vem do format         │
└──────────────────────────────────────────────────────────────┘
         ↓
       Nano Banana Pro
```

**Gap evidente:** o **HERO SCENE** (o que aparece, como aparece, supporting elements, mood-da-foto) não tem dono. Vem do format default ("photorealistic hero shot of premium suplemento packaging") e é IDENTICO pra todos os 20 PNGs.

---

## 2. Proposta de refactor — Phase 9.1 (a planejar)

### Princípio

**O designer vira ator real.** Cada format ganha um Designer Brief. design-writer agent lê o brief + copy específica e dita a scene. Cada cell vira um visual único.

### Cadeia proposta (4 camadas claras)

```
┌──────────────────────────────────────────────────────────────┐
│ 1. Format Visual DNA (já existe)                             │
│    Documentação humana descrevendo paleta, layout, mood       │
└──────────────────────────────────────────────────────────────┘
         ↓ traduz
┌──────────────────────────────────────────────────────────────┐
│ 2. Format Designer Brief (NEW — Phase 9.1-01)                │
│    Estruturado pra agent ler:                                 │
│      - mood: [urgent, authentic, premium]                     │
│      - hero_options: [N opções de cena]                       │
│      - supporting_elements: optional + forbidden              │
│      - scene_constraints: must_show_product, photo_realism    │
│      - examples_to_avoid: cena clichê do format default       │
└──────────────────────────────────────────────────────────────┘
         ↓ injeta no system prompt
┌──────────────────────────────────────────────────────────────┐
│ 3. design-writer agent (LLM, Phase 9.1-02 extension)         │
│    Recebe: copy + briefing + format_designer_brief            │
│    Output: visual_concept (NEW mandatory) +                   │
│            color_lock + typography + composition              │
│    Visual_concept = scene única DETERMINADA POR ESSA CELL     │
│      (combina brief options + hook + persona + headline)      │
└──────────────────────────────────────────────────────────────┘
         ↓ format_map substitui
┌──────────────────────────────────────────────────────────────┐
│ 4. Format template gains {HERO_SCENE} placeholder             │
│    (Phase 9.1-03 auto-migration of 432 templates)             │
│    prompt_builder substitui {HERO_SCENE} ←                    │
│       design.visual_concept || format.default_hero            │
└──────────────────────────────────────────────────────────────┘
```

### Quem escreve cada coisa

| Camada | Autor | Frequência |
|--------|-------|------------|
| 1. Format Visual DNA | Humano (já escrito) | One-time + raras revisões |
| 2. Format Designer Brief | **Claude auto-gera** + humano revisa priority 10 | One-time per format (432×) |
| 3. visual_concept por cell | LLM design-writer agent | Cada invocação (1 por cell) |
| 4. Substituição final | Python prompt_builder | Cada criativo |

---

## 3. Como gerar os Format Designer Briefs

### Auto-generation prompt (a usar pra cada format)

```
You are reviewing format spec <FORMAT_ID>: <NAME>.
Format category: <CATEGORY>
Funnel stages: <FUNNEL>
Audience temp: <TEMP>

Visual DNA from spec:
<paste visual DNA section>

Layout from spec:
<paste layout section>

Generate a Designer Brief for this format covering:

1. mood: 2-3 adjectives capturing the emotional/aesthetic tone
2. hero_options: 4-6 distinct scene archetypes that fit this format
   (NOT generic — specific enough that two different cells produce
    visually different outputs while staying on-format)
3. supporting_elements:
   - optional: 5-8 elements that COULD appear (props, hands, contexts)
   - forbidden: 3-5 elements that violate format intent (e.g., F121
     price-drop should NOT show medical/clinical aesthetic)
4. scene_constraints:
   - must_show_product (true/false based on format intent)
   - photo_realism (high/medium/stylized)
   - text_overlay_max_pct (% of image text-occupied)
5. examples_to_avoid:
   - 2-3 cliché scenes that previous gens defaulted to
   (THIS IS CRITICAL — break the cookie-cutter pattern)

Output strict YAML matching this schema:
<schema>
```

### Workflow de geração

1. **Bulk auto-gen pass** (Claude rodando script):
   - Para cada `.md` file, extrai visual DNA + frontmatter
   - Roda meta-prompt acima
   - Escreve `references/formats/<FORMAT_ID>-designer-brief.yaml`
   - 432 arquivos × ~5s cada = ~36min processing

2. **Human review pass** (operador, ~30-60min):
   - 10 priority formats (F121/F122/F124/F125/F128/F132/F142/F147/F148/F151)
   - Revisar `hero_options` (especialmente — esse é o que cria diversidade)
   - Revisar `forbidden` (regras de marca Douravita)
   - Ajustar `examples_to_avoid` baseado em PNGs ruins reais

3. **Defer remaining 422**:
   - Auto-gen vira default; operator revisa apenas quando vai usar aquele format

---

## 4. Schema do Designer Brief

```yaml
# references/formats/<FORMAT_ID>-designer-brief.yaml
format_id: F121
generated_at: 2026-05-08
generated_by: claude-auto-gen
human_reviewed: false  # toggle após operator revisar

mood:
  - urgent
  - aspirational
  - product-forward

hero_options:
  - id: dramatic_isolated
    label: "Pote isolado em studio dramático com light beam"
    when_to_use: "hook=us-vs-them, hook=curiosity-gap"
  - id: lifestyle_consumption
    label: "Hand humana consumindo cápsula contra luz natural"
    when_to_use: "hook=before-after, hook=social-proof"
  - id: comparison_split
    label: "2 potes lado-a-lado: Douravita vs concorrente importado"
    when_to_use: "hook=us-vs-them"
  - id: emotional_situation
    label: "Pessoa 55+ em situação alvo (acordando rígida, esquecendo, etc.)"
    when_to_use: "hook=pas, hook=problem-agitation"
  - id: product_in_context
    label: "Pote sobre mesa/balcão com elementos PT-BR brasileiros"
    when_to_use: "hook=identity, fallback"

supporting_elements:
  optional:
    - "mão idosa segurando cápsula"
    - "luz natural manhã (janela)"
    - "elementos café manhã brasileiro"
    - "cápsula corte mostrando óleo dourado"
    - "ícone coração + cérebro + articulação"
  forbidden:
    - "pessoas em academia (omega-3 não é fitness)"
    - "frutas/vegetais (suplemento não é vegano default)"
    - "white medical coats (clinical = farmácia, não DR ad)"
    - "fundo neutro studio frio (banal)"

scene_constraints:
  must_show_product: true
  photo_realism: high
  text_overlay_max_pct: 40
  safe_zones_locked: true

examples_to_avoid:
  - "Pote de creatina laranja saturado (Phase 9 dry-run #1 lesson)"
  - "Studio fundo vermelho/laranja default chato (Phase 9 dry-run #2 lesson)"
  - "Mão genérica de modelo americano com fundo mockup"
```

---

## 5. Plano de execução (Phase 9.1)

### Plans (4)

| Plan | Objetivo | Estimativa | Custo |
|------|----------|------------|-------|
| 9.1-01 | Designer Brief schema + auto-gen 432 briefs + human review 10 priority | ~1.5h | $0 (Claude) |
| 9.1-02 | design-writer agent extension: read format brief + emit visual_concept mandatory | ~1h | $0 |
| 9.1-03 | format templates ganham {HERO_SCENE} placeholder via auto-migration script | ~1h | $0 |
| 9.1-04 | smoke 5 formats × 1 hook = 5 PNGs visualmente distintos + E2E run final 20 PNGs (4 formats × 5 hooks) | ~30min + 8min runtime | $0.20 + $0.80 |

**Total:** ~4h dev + $1.00 budget

### Success criteria

1. Cada `.md` format tem `<format-id>-designer-brief.yaml` correspondente
2. design-writer agent emite `visual_concept` (campo mandatório no schema)
3. prompt_builder substitui `{HERO_SCENE}` ← `design.visual_concept`
4. Smoke 5 formats: cada PNG renderiza scene VISUALMENTE distinta (não 5× pote isolado)
5. E2E final 20 PNGs: 4 formats diferentes × 5 hooks = 20 ads cobrindo tipos visuais distintos (price-drop, testimonial, UGC, PAS) com scenes únicas

---

## 6. Out of scope desta phase

- **Per-format separated agents** (F1xx-designer, F2xx-designer, etc.) — overkill, mesma agent + brief specific basta
- **Custom brand persona em scenes** (rosto modelo Douravita específico) — futuro melhoramento se necessário
- **A/B test scoring (qual scene converte mais)** — out of scope, métrica pós-publicação
- **Bottle label legibility fix** — limitation Nano Banana, pós-process Figma overlay (futura phase)

---

## 7. Decisão pendente do operador

Qual workflow pra geração de briefs?

- **A**: Claude auto-gera todos 432 (1.5h batch) + operador revisa 10 priority depois
- **B**: Operador dita 10 priority em sessão Q&A (45min) + Claude auto-gera 422 restantes
- **C**: Híbrido — Claude propõe 10 priority, operador ajusta cada um (15min cada = 2.5h), Claude auto-gera 422

Recomendado: **A** (mais barato em tempo de operador, com escape valve via revisão depois).

---

## 8. Status

- Phase 9 (acceptance run): ✅ landed (20 PNGs entregues, mas designer subaproveitado per limitação acima)
- Phase 9.1 (designer agency): 📋 documentada, awaiting operator decision em A/B/C
