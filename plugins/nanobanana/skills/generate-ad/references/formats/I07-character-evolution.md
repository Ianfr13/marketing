---
id: I07
template_version: 2.0
name: Character Evolution
category: E-Commerce & DTC
subcategory: Illustrated Scene
industry: multi
ad_type: illustrated-scene
angles: [transformation, aspirational, progression, timeframe]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, course-community, supplement-regimen, habit-product]
avoid_for: [flash-sale, single-use-product, impulse-buy]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — evolução é claramente ad" }
    - { id: taboola_feed_square,    reason: "Native — viola editorial" }
    - { id: taboola_midarticle,     reason: "Native — formato ad" }
    - { id: gdn_leaderboard,        reason: "728x90 — 3+ estágios ficam minúsculos" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — perde progressão" }
---

# Character Evolution

Cena ilustrada horizontal mostrando 3 ou 4 estágios do mesmo personagem da esquerda para a direita: sobrecarregado → começando a melhorar → confiante e poderoso. Cada estágio visualmente mais capaz. A progressão dramatiza a jornada e mostra onde o cliente estará.

## Psicologia

- **Projeção temporal:** o cliente se vê no estágio 1 e projeta-se no estágio 3. A jornada parece inevitável se seguir o produto.
- **Evolução como prova:** 3+ estágios visíveis implicam processo estruturado — não é "mágica instantânea", é jornada crível.

## Visual DNA

**Paleta:**
- Fundo: near-black (#0A0A0A) com gradient horizontal da esquerda (mais frio #1E293B) para direita (mais quente #C9A84C fading)
- Estágio 1 (esquerda): dessaturado, roupa larga, postura curvada
- Estágio 2 (meio): cores médias, postura endireitando
- Estágio 3 (direita): saturado warm, roupa ajustada, postura heróica
- Texto: branco (#FFFFFF), labels em gold

**Tipografia:**
- Headline topo: Montserrat Black caixa alta
- Labels de estágio ("DIA 1", "DIA 30", "DIA 90"): Inter Black
- Supporting: Inter SemiBold

**Iluminação:** progressão de cool 5500K no estágio 1 para warm 3000K no estágio 3. Estágio 1 com luz flat diffuse; estágio 3 com directional golden-hour.

**Postura:** evolução clara — ombros caídos → levemente erguidos → completamente eretos. Cabeça baixa → meio → erguida confiante.

**Estilo:** bold graphic novel com pinceladas visíveis, comic-book vibe.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**
1. Top 12%: Headline com gradient fade
2. Centro 70%: 3 personagens lado a lado em linha horizontal, mesmo enquadramento, progressão clara. Chão comum com sombras crescentes (mais curta à esquerda, mais dramática à direita).
3. Bottom 18%: labels "DIA 1 / DIA 30 / DIA 90" abaixo de cada figura + supporting central

**9:16 (ig_stories):**
- Substituir linha horizontal por coluna vertical de 3-4 estágios empilhados verticalmente
- Top → Bottom (ou Bottom → Top se usar "ascensão")
- Safe zones respeitadas

**16:9 (yt_masthead, gdn_billboard):** SUPORTADO. 4 estágios lado a lado com mais espaço, perfeito para wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cinematic illustrated ad creative in {ASPECT_RATIO} aspect ratio showing character evolution across {STAGE_COUNT} stages from left to right. Bold graphic novel painterly style.

SCENE: The SAME character ({CHARACTER_DESCRIPTION}) repeated {STAGE_COUNT} times across the image in a horizontal line-up, each iteration representing a progression milestone.

STAGE 1 (leftmost) — "{STAGE_1_LABEL}":
- Cool desaturated palette, gray-blue #4A5568
- Posture: slumped shoulders, head slightly down, tired expression
- Loose dim clothing {STAGE_1_WARDROBE}
- Flat cool 5500K diffuse lighting
- Short dull shadow behind

STAGE 2 (middle) — "{STAGE_2_LABEL}":
- Transitional palette, mixed cool/warm muted tones
- Posture: straightening up, shoulders rising, slight smile forming
- Mid-tone clothing {STAGE_2_WARDROBE}
- Directional 4200K lighting from left
- Medium shadow

STAGE 3 (rightmost) — "{STAGE_3_LABEL}":
- Warm saturated palette, gold #C9A84C and deep orange
- Posture: fully upright, shoulders back, confident genuine smile, chin lifted
- Well-fitted premium clothing {STAGE_3_WARDROBE}
- Warm 3000K directional golden-hour lighting, strong rim light
- Long dramatic shadow cast sideways

ENVIRONMENT:
- Near-black background #0A0A0A with subtle horizontal gradient from cool navy #1E293B on the left to warm amber #C9A84C glow on the right
- Thin ground-line connecting all three figures, with their cast shadows showing the progression
- Product {PRODUCT_HERO_VISUAL} visible either held by stage 3 or floating as icon near each stage
- Optional small progression arrows or footstep trail between stages

TEXT OVERLAY:
- Top (12 percent, safe zone): headline "{HEADLINE}" in white bold uppercase condensed sans-serif with black gradient fade behind
- Below each figure (5 percent strip): stage label in white bold ("{STAGE_1_LABEL}", "{STAGE_2_LABEL}", "{STAGE_3_LABEL}")
- Very bottom (8 percent): "{SUPPORTING_TEXT}" in smaller Inter SemiBold centered

STYLE:
- Bold graphic novel / cinematic illustration, painterly brush textures, high contrast
- The SAME character must be clearly recognizable across all stages (same face, same body type, same gender)
- The evolution must feel DRAMATIC not subtle — stage 3 must look meaningfully different from stage 1
- Near-black background, NEVER light or white
- 3 percent film grain overlay
- Output text in {LANGUAGE}, correct spelling mandatory
- Do not add extra unspecified characters beyond the three evolutions
- Do not make it photorealistic

LAYER PRIORITY (if model must crop, keep in this order):
1. All {STAGE_COUNT} character stages
2. Headline
3. Stage labels
4. Product hero
5. Supporting text
6. Shadows and gradient

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Stack stages vertically from bottom to top (ascension):
- Safe zones: avoid top 250 px and bottom 250 px
- Bottom (55-85 percent): Stage 1 at base
- Middle (30-60 percent): Stage 2
- Upper (10-40 percent): Stage 3 at top
- Headline at very top, supporting at very bottom
- Vertical gradient from cool navy at bottom to warm gold at top

All style identical to base.
```

### Override 16:9 (YouTube Masthead / Billboard)

```
Extend to 4 stages lateral across the wide frame:
- Stage 1 (Day 1) - Stage 2 (Day 30) - Stage 3 (Day 60) - Stage 4 (Day 90)
- More spacing between stages, larger figures for legibility at distance
- Headline right-top, supporting bottom-center
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with gold label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"bold"` | `"bold"` / `"premium"` |
| `STAGE_COUNT` | sim | `"3"` | `"3"` / `"4"` |
| `CHARACTER_DESCRIPTION` | sim | — | `"man late 50s, graying hair"` |
| `STAGE_1_LABEL` | sim | `"DIA 1"` | `"ANTES"` |
| `STAGE_2_LABEL` | sim | `"DIA 30"` | `"1 MÊS"` |
| `STAGE_3_LABEL` | sim | `"DIA 90"` | `"3 MESES"` |
| `STAGE_1_WARDROBE` | sim | — | `"oversized gray sweatshirt, sweatpants"` |
| `STAGE_2_WARDROBE` | sim | — | `"fitted polo and jeans"` |
| `STAGE_3_WARDROBE` | sim | — | `"athletic premium outfit, fitted"` |
| `HEADLINE` | sim | — | `"90 DIAS COM DOURAVITA"` |
| `SUPPORTING_TEXT` | sim | — | `"A EVOLUÇÃO É VISÍVEL"` |
| `TONE` | sim | `"aspirational-transformation"` | `"aspirational-transformation"` / `"bold"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (jornada):**
```
Dia 1 → Dia 30 → Dia 90.

Não é fotoshop. Não é mágica. É o que 5g de creatina por dia fazem num corpo de 55+ que parou de produzir.

Força que você tinha aos 35. Clareza mental que parecia ter ido embora. Em 90 dias.
```

**Primary Text — Variação B (direta):**
```
3 meses de Creatina Douravita mudam a sua semana.

30 dias: você percebe.
60 dias: quem convive percebe.
90 dias: o espelho mostra.

R$ 89 o pote. R$ 267 para 90 dias. Tirou a calculadora?
```

**Primary Text — Variação C (emocional):**
```
A mesma pessoa em 3 momentos.
A diferença: 1 scoop por dia no café.

Creatina não é para atleta. É para quem quer continuar vivendo com a força que tinha.
```

**Título do anúncio (headline):**
- A: `90 dias, 3 versões de você`
- B: `A evolução em 90 dias`
- C: `Dia 1 → Dia 90`

## Variações A/B do Formato

1. **V1 — 4 estágios:** adicionar "DIA 60" no meio. Progressão mais granular, melhor para programas longos.
2. **V2 — Ascensão vertical:** empilhar verticalmente com personagem subindo escadas. Muito bom para 9:16.
3. **V3 — Mesmo cenário, diferentes estados:** em vez de background neutro, mostrar mesma cena (academia, cozinha, trabalho) com personagem melhorando. Mais contextual.

## Compliance (BR)

- **CDC Art. 37:** "90 dias" é timeframe específico — deve ser baseado em estudos ou na política da marca. Disclaimer "*resultados variam" obrigatório no post text.
- **Meta Ads:** transformações físicas dramáticas (especialmente antes/depois de peso) são altamente escrutinadas. OK para postura/confiança/energia.
- **ANVISA (creatina Douravita):** benefícios permitidos para creatina = "auxílio no desempenho físico em exercícios". Não prometer "rejuvenescimento" ou "cura".

## Export Specs

- Formato: PNG (personagens crispos) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `I07-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo da marca em miniatura
- URL / short link
- Termos legais ("*resultados variam", "*consulte médico")
- Selos regulatórios (ANVISA)
- QR code
- Disclaimer "resultado ilustrativo"
- Ícone/seta do CTA

## Erros Comuns

1. **Personagens diferentes:** o modelo muda o rosto a cada estágio. Forçar "same exact person, same face, same haircut, same body type" duas vezes no prompt.
2. **Evolução sutil demais:** se os 3 estágios parecem idênticos, a mensagem quebra. Delta de postura + wardrobe + iluminação tem que ser DRAMÁTICO.
3. **Stages labels ausentes:** sem "DIA X" embaixo de cada figura, a progressão temporal fica ambígua. Labels são essenciais.
