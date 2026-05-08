---
id: C57
template_version: 2.0
name: Infographic / Data Visualization
category: Educação & Info Product
subcategory: Dados & Visualização
industry: multi
ad_type: carousel
angles:
- data-driven
- authority
- educacional
- save-worthy
funnel_stages:
- tofu
- mofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
complexity: 4
text_heavy: true
generation_steps: 1
best_for:
- autoridade
- brand-awareness
- save-rate
- credibilidade
avoid_for:
- bofu-urgencia
- premium-luxo-emocional
- ultra-short-attention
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
  BG_PRIMARY: '#FFFFFF'
  BG_SECONDARY: '#FAFAFA'
  TEXT_PRIMARY: '#0F172A'
  TEXT_PRIMARY_2: '#E94560'
  TEXT_PRIMARY_3: '#94A3B8'
  TEXT_PRIMARY_4: '#D4AF37'
  TEXT_PRIMARY_5: '#E5E7EB'
---

# Infographic / Data Visualization

Carrossel onde cada slide apresenta um dado visualizado — gráfico de barras, donut, linha do tempo, mapa de calor. Constrói autoridade técnica via dados e gera saves por ser "screenshot de referência".

## Psicologia

- **Efeito Halo da Estatística:** números específicos (ex: "84,3%") são percebidos como ~2x mais confiáveis que aproximações ("quase todos"), mesmo quando não verificados.
- **Memorabilidade visual:** cérebro guarda dados visualizados 6x mais que dados listados — carrossel vira recurso que o usuário volta para consultar.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco puro #FFFFFF ou off-white #FAFAFA (estética "report corporativo")
- Headline: navy deep #0F172A
- Data cor primária (barras, donuts): coral #E94560 ou azul vibrante #2563EB
- Data cor secundária (comparativo): cinza #94A3B8
- Accent (highlights, setas, labels): dourado #D4AF37 ou verde #10B981
- Linhas/grids: cinza claro #E5E7EB

**Tipografia:**
- Número gigante (hero stat): Inter Black ou SF Mono Black, 180-240pt
- Headline: Inter Bold, 36pt
- Labels/axis: Inter Medium, 18pt
- Caption/source: Inter Regular, 14pt

**Iluminação/estética:** design flat 2D puro — zero fotografia, zero profundidade falsa. Shadows sutis só em cards (drop-shadow 8px blur 24px preto 8%).

**Fundo:** branco sólido puro. Cards internos podem usar off-white com stroke 1px cinza #E5E7EB.

## Sequência de Slides

- **Slide 1 — Hook:** título + dado headline ("84% dos brasileiros 55+ tem sarcopenia silenciosa"), fonte pequena, seta.
- **Slide 2 — Dado 1:** big stat + gráfico simples (bar / donut) + 1 linha de contexto.
- **Slide 3 — Dado 2:** idem.
- **Slide 4 — Dado 3:** idem.
- **Slide 5 — Dado 4:** idem.
- **Slide 6 — Síntese visual:** gráfico comparativo final ou timeline que une os dados anteriores.
- **Slide 7 — CTA + fontes:** CTA + lista de fontes científicas pequenas em rodapé.

Total ideal: 6-8 slides (1 hook + 4-5 dados + 1 síntese + 1 CTA/fontes).

## Layout por Aspect Ratio

**1:1 (1080x1080):**
- Hook: headline top (3 linhas), big number center, seta bottom.
- Data slides: big number top-left, gráfico abaixo (60% área), caption bottom.
- Síntese: gráfico horizontal ocupando 80% área.
- CTA: CTA rect + lista de 4 fontes em 2 colunas.

**4:5 (1080x1350 — recomendado):**
- Hook: tag "RELATORIO 2025" top-center, headline 3 linhas uppercase (25-50%), big data "84%" gigante (50-75%), caption single-line bottom, seta bottom-right.
- Data slides: pequeno badge "DADO 1 DE 4" top-left, headline 1-2 linhas (15-30%), big number dominante (30-50%), visualization (bar chart / donut / line) centralizado (50-80%), caption 2 linhas bottom, fonte micro "FONTE: OMS 2024" bottom-right.
- Síntese: timeline horizontal ou comparativo 2-coluna ocupando 70% altura.
- CTA: navy CTA rect full-width, lista "FONTES" 4-linhas abaixo com asterisk.

**9:16 / 16:9 NÃO SUPORTADO** (carrossel não roda nesses placements).

## Prompt Template Nano Banana Pro

### Base (todos os slides)

```nano-banana-template
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} in an Infographic Data Carousel about "{TOPIC}", aspect ratio {ASPECT_RATIO}.

GLOBAL STYLE:
- Pure 2D flat infographic design — corporate report aesthetic (McKinsey / Deloitte / WHO visual language)
- Zero photography, zero faux 3D, zero gradients except subtle card shadows
- Background: {BG_PRIMARY} or {BG_SECONDARY}
- Data visualizations: bar charts, donut charts, line charts, horizontal bars — flat solid fills, sharp edges, no glow effects
- Typography: Inter Black for hero stats (180-240pt), Inter Bold for headlines, Inter Regular for body and captions
- Palette: {TEXT_PRIMARY} for primary text, {TEXT_PRIMARY_2} as primary data color, {TEXT_PRIMARY_3} for secondary data, {TEXT_PRIMARY_4} for accents, {TEXT_PRIMARY_5} for grid lines
- Card shadows allowed: drop-shadow 8px blur 24px black at 8% opacity for floating cards only
- Flat-color typography, correct spelling mandatory
- Output text in {LANGUAGE}

SLIDE-SPECIFIC COMPOSITION: {SLIDE_COMPOSITION}

LAYER PRIORITY (if model must crop, keep in this order):
1. Hero statistic (big number)
2. Data visualization (chart)
3. Headline
4. Caption
5. Source line
6. Page indicator

Aspect ratio: {ASPECT_RATIO}
```

### Per-Slide Overrides

**Slide 1 (Hook):**
```
SLIDE_COMPOSITION:
- Background: pure white #FFFFFF
- Top 10%: small navy tag "RELATORIO {YEAR} • {BRAND_NAME}" in Inter Bold uppercase, letterspacing 8%
- Center-upper 20-45%: headline "{HOOK_HEADLINE}" in navy Inter Bold uppercase, max 3 lines
- Center-lower 50-80%: massive hero statistic "{HERO_STAT}" in coral Inter Black, example "84%", 240pt
- Below stat: single caption line "{HERO_CAPTION}" in navy Inter Medium
- Bottom-right: navy arrow "→" with "deslize"
```

**Data slides (middle):**
```
SLIDE_COMPOSITION:
- Background: white #FFFFFF
- Top-left: pill tag "DADO {DATA_NUMBER} DE {TOTAL_DATA}" in coral bold uppercase
- Top 12-25%: headline "{DATA_HEADLINE}" in navy Inter Bold, max 2 lines
- Center 25-55%: massive stat "{DATA_STAT}" in coral Inter Black, 200pt
- Center-lower 55-80%: {CHART_TYPE} visualization showing {CHART_DATA} — flat 2D, coral primary bars/segments, gray secondary, clear axis labels in gray Inter Medium
- Bottom: 2-line caption "{DATA_CAPTION}" in navy Inter Regular
- Bottom-right corner: source line "FONTE: {DATA_SOURCE}" in light gray Inter Regular 14pt
```

**Synthesis slide:**
```
SLIDE_COMPOSITION:
- Background: white
- Top 15%: headline "{SYNTHESIS_HEADLINE}" in navy Inter Bold uppercase
- Center 20-80%: comparative chart — either horizontal bar comparison, timeline, or 2x2 matrix — flat 2D with coral vs gray visual hierarchy
- Bottom 10%: caption synthesizing the data
```

**CTA slide:**
```
SLIDE_COMPOSITION:
- Background: white
- Top 20%: headline "{CTA_HEADLINE}" in navy Inter Bold uppercase, max 3 lines
- Center 25-55%: visual representation of the solution — either small product hero or simple icon-based diagram
- 55-75%: bold navy rectangular CTA button full-width with white uppercase text "{CTA_TEXT}"
- Bottom 25%: label "FONTES" in gray uppercase, list of 3-4 sources in small gray text with asterisks "* OMS 2024 * IBGE 2023 * ..."
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"DOURAVITA"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"corporate"` | `"corporate"` / `"editorial"` |
| `TONE` | sim | `"tecnico"` | `"tecnico"` / `"autoritario"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `YEAR` | sim | `"2025"` | `"2025"` |
| `TOPIC` | sim | — | `"sarcopenia no brasil 55+"` |
| `HOOK_HEADLINE` | sim | — | `"o que os numeros dizem sobre envelhecer no brasil"` |
| `HERO_STAT` | sim | — | `"84%"` |
| `HERO_CAPTION` | sim | — | `"dos brasileiros acima de 55 tem perda silenciosa de massa muscular"` |
| `TOTAL_DATA` | sim | `4` | `4`, `5` |
| `DATA_HEADLINE` | sim (por slide) | — | `"sarcopenia e sub-diagnosticada"` |
| `DATA_STAT` | sim (por slide) | — | `"9 EM 10"` |
| `DATA_CAPTION` | sim (por slide) | — | `"9 em cada 10 casos nao sao detectados em consulta de rotina"` |
| `DATA_SOURCE` | sim (por slide) | — | `"SBGG 2023"` |
| `CHART_TYPE` | sim (por slide) | — | `"donut"` / `"horizontal-bar"` / `"line-chart"` / `"stacked-bar"` |
| `CHART_DATA` | sim (por slide) | — | `"90% nao diagnosticados vs 10% diagnosticados"` |
| `SYNTHESIS_HEADLINE` | sim | — | `"o desafio em um grafico"` |
| `CTA_HEADLINE` | sim | — | `"o que fazer com esses dados"` |
| `CTA_TEXT` | sim | `"QUERO COMECAR"` | `"CONHECER A DOURAVITA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (dado autoridade):**
```
84% dos brasileiros 55+ tem sarcopenia silenciosa. E 9 em cada 10 nao sao diagnosticados.

Compilamos os 4 dados que todo medico deveria mostrar na consulta. Salve.
```

**Primary Text — Variação B (research-backed):**
```
4 estudos cientificos. 1 conclusao: depois dos 55, massa muscular e a moeda da longevidade.

Fontes no ultimo slide. Leia antes de confiar na media do Instagram.
```

**Primary Text — Variação C (curioso):**
```
Quanto de musculo voce ja perdeu desde os 30 sem saber?

Resposta no slide 3. Ta pesada.
```

**Título do anúncio (headline):**
- A: `84% tem sarcopenia silenciosa`
- B: `Os 4 numeros que voce precisa saber`
- C: `O relatorio que seu medico nao mostra`

## Variações A/B do Formato

1. **V1 — Dark corporate:** fundo navy #0F172A, texto branco, coral accent. Visual "Bloomberg terminal" — bom para finance/tech.
2. **V2 — Soft pastel health:** paleta mais quente (sage #A8C09A, dusty rose #C08A8A, cream), estética health-editorial.
3. **V3 — Single-stat focus:** cada slide tem APENAS o big number + 1 caption, sem gráfico. Simplifica e acelera consumo.

## Compliance (BR)

- **CDC + CONAR:** todo dado citado precisa ter fonte verificável no slide final. Dados inventados = propaganda enganosa.
- **Meta Ads:** dados de saúde têm aprovação estável se fontes são citadas. Evitar dados sobre "% de pessoas curadas".
- **ANVISA (suplementos):** ao usar dados de eficácia (ex: +4,2% de massa com creatina), citar o estudo nominalmente e manter linguagem de evidência científica, não de promessa.

## Export Specs

- Formato: PNG por slide (cores flat sem compressão)
- Color space: sRGB
- Peso máx por slide: 1 MB
- Nome do arquivo: `C57-{topico-slug}-slide-{NN}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Gráficos precisos feitos em Figma/Canva (modelo gera gráfico plausível mas não correto — sobrescrever)
- Lista de fontes científicas finais
- Logo no rodapé
- Disclaimer "consulte profissional" em 12pt
- QR code para relatório completo

## Erros Comuns

1. **Dado sem fonte:** a estatística vira marketing se não tem referência verificável. Sempre citar estudo + ano.
2. **Gráfico confuso:** tentar caber 4 variáveis num donut não funciona. 1 dado = 1 visualização simples por slide.
3. **Hero stat genérica:** "milhões de pessoas" não ancora. Precisa ser específico: "84%", "9 em 10", "2,5x" — e sempre o mais chocante primeiro.
