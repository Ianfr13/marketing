---
id: C58
template_version: 2.0
name: Product Feature Breakdown
category: E-Commerce & DTC
subcategory: Product Details
industry: multi
ad_type: carousel
angles:
- product-focus
- authority
- conversao
- feature-benefit
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- consideration
- retargeting
- upsell
avoid_for:
- cold-audience
- brand-awareness-pura
- b2b-enterprise
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: horizontal
  '4:5':
    pixels: 1080x1350
    layout: horizontal
    recommended: true
  '9:16':
    pixels: 1080x1920
    layout: vertical
    supported: false
  '16:9':
    pixels: 1200x628
    layout: wide
    supported: false
placements:
  supported:
  - id: ig_feed
    name: Instagram Feed
    aspect: '4:5'
    pixels: 1080x1350
    recommended: true
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  unsupported:
  - id: ig_stories
    reason: Carrossel não roda em Stories
  - id: fb_stories
    reason: Carrossel não roda em Stories
  - id: ig_reels_cover
    reason: Reels cover é single-frame
  - id: yt_shorts_cover
    reason: Shorts não suporta multi-card
  - id: ig_explore
    reason: Explore renderiza slide 1 apenas
  - id: fb_marketplace
    reason: Marketplace é single-image
  - id: meta_audience_network
    reason: Audience Network não suporta multi-card
  - id: taboola_feed_thumbnail
    reason: Native é single-frame
  - id: taboola_feed_square
    reason: Native é single-frame
  - id: taboola_midarticle
    reason: Native é single-frame
  - id: yt_masthead
    reason: 16:9 não suporta carrossel
  - id: gdn_medium_rectangle
    reason: Display é single-frame
  - id: fb_right_column
    reason: Low-res desktop, single-image
template_color_defaults:
  BG_PRIMARY: '#FAFAFA'
  BG_SECONDARY: '#F5F1E8'
  ACCENT: '#1A1A2E'
  CTA_TEXT: '#E94560'
  CTA_TEXT_2: '#D4AF37'
---

# Product Feature Breakdown

Carrossel que destrincha o produto feature por feature — cada slide foca em um atributo técnico com zoom/close-up e benefício traduzido. Essencial para BOFU quando o prospect já está considerando e precisa de munição técnica.

## Psicologia

- **Tradução feature→benefício:** cada slide converte spec técnica ("monohidratada 99,9% pura") em benefício sentido ("sem gases, absorção máxima"), reduzindo objeção racional.
- **Posse antecipada:** zoom macro no produto ativa "peak-end rule" — cérebro sente que já conhece o objeto, aumenta propensão a comprar.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white #FAFAFA ou creme #F5F1E8 (estética editorial de produto)
- Texto principal: navy #1A1A2E
- Accent highlight: coral #E94560 ou dourado #D4AF37
- Linhas/callouts: navy thin 2px
- Tag "FEATURE X": navy bold em pill branca com borda

**Tipografia:**
- Numerador feature: Inter Bold, 28pt caixa alta letterspacing 10%
- Headline feature: Montserrat ExtraBold, 46pt caixa alta
- Benefício: Inter Medium italic, 24pt
- Spec técnica: SF Mono ou JetBrains Mono, 18pt (estética "ficha técnica")

**Iluminação do produto:** studio-macro — key light soft a 45°, rim light sutil, shallow DOF, close-up detail shot. Cada slide tem UM close-up único (rótulo, textura, lacre, tampa).

**Fundo:** sólido claro com 3% noise. Pode ter textura sutil de papel ou linen.

## Sequência de Slides

- **Slide 1 — Hero produto:** foto ampla do produto inteiro, nome, 1-linha promessa, seta.
- **Slide 2 — Feature 1:** close-up macro do detalhe (ex: rótulo/selo), headline benefício, spec técnica.
- **Slide 3 — Feature 2:** idem (ex: textura do pó).
- **Slide 4 — Feature 3:** idem (ex: lacre/embalagem).
- **Slide 5 — Feature 4:** idem (ex: ficha de pureza/certificado).
- **Slide 6 — Comparativo:** produto vs. genéricos do mercado em 2 colunas.
- **Slide 7 — CTA:** preço + garantia + CTA.

Total ideal: 5-7 slides (1 hero + 3-4 features + 1 comparativo + 1 CTA).

## Layout por Aspect Ratio

**1:1 (1080x1080):**
- Slide 1: produto hero centro, nome top, subtítulo bottom.
- Slides feature: macro close-up left 55%, texto right 45% — tag + headline + spec.
- Comparativo: 2 colunas, "DOURAVITA | GENERICO" headers.
- CTA: produto ao lado de CTA rect + garantia.

**4:5 (1080x1350 — recomendado):**
- Slide 1: produto full-body centralizado (70% altura), tag brand top, nome produto bottom em Montserrat Bold, promessa single-line abaixo, seta bottom-right.
- Slides feature: badge "FEATURE 1 DE 4" top-left, close-up macro 60% altura (centralizado), overlay callout thin line pointing to detail with label, headline benefício 2 linhas abaixo, spec técnica em mono "300G | MONOHIDRATADA 99,9% | SEM ADITIVOS" bottom.
- Comparativo: duas colunas verticais com produto Douravita esquerda (fotorealista) + genérico direita (genérico stock-photo), headers e check/X gigantes abaixo.
- CTA: selo garantia top, preço grande meio, CTA rect full-width bottom.

**9:16 / 16:9 NÃO SUPORTADO** (carrossel não roda nesses placements).

## Prompt Template Nano Banana Pro

### Base (todos os slides)

```nano-banana-template
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} in a Product Feature Breakdown Carousel for {PRODUCT_NAME}, aspect ratio {ASPECT_RATIO}.

GLOBAL STYLE:
- Editorial product photography — Monocle / Gentlewoman aesthetic, premium DTC feel
- Background: {BG_PRIMARY} or {BG_SECONDARY} with subtle 3% paper grain
- Photography: studio macro lighting, soft diffused key from top-left at 45 degrees, subtle rim light, shallow depth of field, every close-up sharp on one detail only
- Typography: Montserrat ExtraBold for feature headlines, Inter Bold for tags, Inter Medium italic for benefit lines, SF Mono or JetBrains Mono for technical specs
- Palette: {ACCENT} for primary text, {CTA_TEXT} for accent highlights and CTA, {CTA_TEXT_2} for premium markers, gray for technical mono text
- Callout leader lines: thin 2px navy with small dot at detail point
- Flat-color typography, correct spelling mandatory
- Output text in {LANGUAGE}

SLIDE-SPECIFIC COMPOSITION: {SLIDE_COMPOSITION}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product photograph (hero or macro)
2. Feature headline
3. Benefit line
4. Feature tag
5. Technical spec mono
6. Brand mark

Aspect ratio: {ASPECT_RATIO}
```

### Per-Slide Overrides

**Slide 1 (Hero):**
```
SLIDE_COMPOSITION:
- Background: off-white #FAFAFA with paper grain
- Top 10%: brand wordmark "{BRAND_NAME}" in navy Inter Bold uppercase, letterspacing 15%
- Center 15-75%: full-body hero photograph of {PRODUCT_HERO_VISUAL}, centered, soft studio lighting, clean drop shadow at 45 degrees 20% opacity
- Bottom 15-25%: product name "{PRODUCT_NAME}" in navy Montserrat ExtraBold, below it single-line promise "{HERO_PROMISE}" in graphite Inter Italic
- Bottom-right corner: coral arrow "→" with "deslize"
```

**Feature slides:**
```
SLIDE_COMPOSITION:
- Background: off-white #FAFAFA
- Top-left: coral pill tag "FEATURE {FEATURE_NUMBER} DE {TOTAL_FEATURES}" in white Inter Bold uppercase
- Center 15-65%: macro close-up photograph of {FEATURE_VISUAL_DETAIL}, extreme shallow DOF, sharp on the detail only (label texture / powder grain / seal / cap)
- Thin 2px navy callout line from detail point with small dot, leading to label box containing feature name "{FEATURE_NAME}" in navy Montserrat Bold
- Center-lower 65-80%: benefit line "{FEATURE_BENEFIT}" in navy Inter Medium Italic, max 2 lines
- Bottom 80-95%: technical spec in SF Mono "{TECHNICAL_SPEC}", example "300G • MONOHIDRATADA 99,9% • SEM ADITIVOS", gray text on thin divider line
```

**Comparativo slide:**
```
SLIDE_COMPOSITION:
- Background: off-white
- Top 15%: headline "{COMPARISON_HEADLINE}" in navy Inter Bold uppercase, max 2 lines, example "POR QUE A DOURAVITA E DIFERENTE"
- Center 15-80%: two-column vertical layout divided by thin navy line
  - Left column: "{BRAND_NAME}" header in navy Bold, product photograph below, 4 bullet checkmarks in coral with benefits
  - Right column: "GENERICO DO MERCADO" header in graphite, generic photograph below, 4 bullet X-marks in gray with deficits
- Bottom 15%: single line synthesis in navy italic
```

**CTA slide:**
```
SLIDE_COMPOSITION:
- Background: cream #F5F1E8
- Top 15%: gold seal "GARANTIA 30 DIAS" as rounded badge
- Center-upper 15-35%: headline "{CTA_HEADLINE}" in navy Montserrat ExtraBold uppercase, max 2 lines
- Center 35-60%: price block — "{PRICE}" in navy Montserrat Black 120pt, optional struck-through reference price above in graphite
- 60-80%: full-width coral rectangular CTA button with white uppercase text "{CTA_TEXT}"
- Bottom 10%: brand wordmark and URL placeholder
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"DOURAVITA"` |
| `PRODUCT_NAME` | sim | — | `"CREATINA 300G"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"pote preto fosco cilindrico 300g com rotulo dourado foil, lacre branco, tampa preta"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` |
| `TONE` | sim | `"tecnico"` | `"tecnico"` / `"confiante"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `HERO_PROMISE` | sim | — | `"o pote que sustenta seu proximo semestre de forca"` |
| `TOTAL_FEATURES` | sim | `4` | `3`, `4`, `5` |
| `FEATURE_NAME` | sim (por slide) | — | `"PUREZA LABORATORIAL"` |
| `FEATURE_VISUAL_DETAIL` | sim (por slide) | — | `"close-up macro do po branco finissimo no dosador, textura de cristais, luz lateral"` |
| `FEATURE_BENEFIT` | sim (por slide) | — | `"absorve sem causar gases nem inchaço — o que creatina ruim sempre faz"` |
| `TECHNICAL_SPEC` | sim (por slide) | — | `"300G • MONOHIDRATADA 99,9% • SEM ADITIVOS"` |
| `COMPARISON_HEADLINE` | sim | — | `"POR QUE A DOURAVITA E DIFERENTE"` |
| `CTA_HEADLINE` | sim | — | `"PRONTO PARA SENTIR A DIFERENCA?"` |
| `PRICE` | sim | — | `"R$89"` |
| `CTA_TEXT` | sim | `"QUERO A MINHA"` | `"COMPRAR AGORA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (tecnica):**
```
4 detalhes que separam a creatina Douravita da media do mercado.

Zoom macro em cada um. Porque na creatina, detalhe e sentido — gas, incha, dose imprecisa.

Deslize e ve a diferenca.
```

**Primary Text — Variação B (beneficio direto):**
```
Por que nossa creatina nao da gas? Por que o dosador e exato? Por que o lacre importa?

4 respostas, 1 carrossel. Deslize.
```

**Primary Text — Variação C (autoridade):**
```
Se voce ja tomou creatina e achou que era tudo igual, esse post e pra voce. Os 4 detalhes que fazem diferenca. 💪
```

**Título do anúncio (headline):**
- A: `4 detalhes que importam na creatina`
- B: `Por que a Douravita e diferente`
- C: `A creatina sob lente de aumento`

## Variações A/B do Formato

1. **V1 — Dark premium:** fundo preto #0A0A0A, texto branco, accent dourado. Estética Apple Store — premium/luxury.
2. **V2 — Blueprint technical:** fundo papel-quadriculado azul claro, callouts como engenharia, fontes mono. Estética "documento técnico" — funciona para B2B e suplementos técnicos.
3. **V3 — Unboxing-style:** cada slide mostra o produto em uma etapa de unboxing (caixa fechada → aberta → pote → lacre → dosador). Mais narrativo.

## Compliance (BR)

- **CDC + CONAR:** specs técnicos (ex: "99,9% pureza") precisam de laudo. Comparativos vs "genéricos" devem usar marca genérica ou termo "outros produtos do mercado" sem difamar.
- **Meta Ads:** comparativos têm aprovação estável se não nomeiam concorrente direto. Se nomear marca X, precisa de base factual.
- **ANVISA (suplementos):** features funcionais ("absorve melhor", "não dá gás") devem ser cautelosas — usar linguagem objetiva, não terapêutica.

## Export Specs

- Formato: JPG 90% para slides com fotografia (<1MB), PNG para slides com callouts pesados
- Color space: sRGB
- Peso máx por slide: 1 MB
- Nome do arquivo: `C58-{produto-slug}-slide-{NN}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

- Callout leader lines precisas (Figma — modelo gera imprecisas)
- Selos regulatórios (ANVISA)
- QR code real no slide 2 (se mencionado)
- Logo no rodapé
- Micro-fonte legal
- URL/link

## Erros Comuns

1. **Feature sem benefício:** "300g" é feature. "rende 60 dias de consistência" é benefício. Todo slide precisa dos dois.
2. **Close-up sem contexto:** macro sem callout confunde — o usuário não sabe o que está vendo. Sempre linha+label apontando.
3. **Comparativo mentiroso:** competidor pintado como "genérico ruim" sem base. Preferir atributos técnicos verificáveis ("laudo sim/não") a opiniões.
