---
id: C73
template_version: 2.0
name: Stats / Numbers Carousel
category: E-Commerce & DTC
subcategory: Data Carousel
industry: multi
ad_type: carousel
angles:
- autoridade
- prova-estatistica
- urgencia
- curiosidade
- dado-chocante
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- brand-awareness
- save-share
- lead-gen
- autoridade
- engajamento
avoid_for:
- flash-sale
- bofu-duro
- premium-luxo-silencioso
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
    reason: Carousel nativo não existe em Stories
  - id: ig_reels_cover
    reason: Reels é vídeo
  - id: fb_stories
    reason: Idem IG Stories
  - id: ig_explore
    reason: Explore prioriza imagem única
  - id: fb_marketplace
    reason: Marketplace aceita apenas imagem única
  - id: yt_shorts_cover
    reason: Shorts é vídeo vertical
  - id: yt_masthead
    reason: Formato 16:9 não comporta sequência
  - id: taboola_feed_thumbnail
    reason: Native single-image
  - id: gdn_leaderboard
    reason: Banners estáticos
  - id: gdn_mobile_banner
    reason: Idem GDN
template_color_defaults:
  BG_PRIMARY: '#1A1A2E'
  ACCENT: '#E94560'
  TEXT_MUTED: '#E94560'
---

# Stats / Numbers Carousel

Carrossel infográfico — cada slide apresenta UM dado/estatística marcante sobre um tema com micro-gráfico visual. "83% dos brasileiros 55+ têm deficiência de vitamina D", "apenas 12% fazem força 2x/semana". Cada número é tratado como pôster editorial. Alto save rate, forte autoridade por dado citado, bom para aquecer audiência cética.

## Psicologia

- **Número específico ancora:** "83%" gera 3x mais memorização que "a maioria". Dado específico parece auditado, dado vago parece marketing.
- **Data chocante quebra autoengano:** leitor que "acha que tá ok" encara estatística e reconfigura auto-imagem — abre porta pra oferta que corrige.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: off-white editorial (#FAFAF5) ou paleta de relatório (#F1F5F9)
- Headings: navy #1A1A2E
- Número gigante: navy ou accent por tipo ("ruim" coral #E94560, "neutro" navy, "bom" verde #10B981)
- Texto body: grafite #374151
- Elementos de gráfico (barra, pizza, linha): accent color da estatística
- Fonte citada: cinza #9CA3AF italic
- Slide capa e CTA: fundo navy com accent coral ou verde

**Tipografia:**
- Número gigante: Montserrat Black 260-320pt (domina frame)
- Unidade (%, kg, x): Montserrat Bold 80pt na mesma cor
- Heading contextualizando: Montserrat Bold 32pt navy
- Body explicativo: Inter Regular 22pt grafite, line-height 1.5
- Fonte do dado: Inter Italic 16pt cinza com link ícone opcional
- CTA: Montserrat Bold uppercase 26pt

**Iluminação/estilo gráfico:** tudo flat, sem sombra em tipografia de número. Micro-gráficos simples (barra horizontal, pizza 2-3 fatias, linha ascendente) em vetor plano com accent solid color. Algum slide pode ter mockup simples de pessoa/objeto em silhueta flat para humanizar o dado.

**Fundo:** flat color + 3% noise + opcional grid milimetrado 1% opacidade que reforça "relatório sério". Linha horizontal 1px navy separando número do contexto.

**Consistência:** header "DADOS | {TOPIC}" top-left, counter top-right, rodapé cita fonte do dado no slide específico.

## Sequência de Slides

**Total: 8 slides (flexível 6-9).** Estrutura padrão Stats:

- **Slide 1 — Capa/Provocação:** headline chocante + "{TOTAL_STATS} dados que você precisa ver" + ícone gráfico.
- **Slides 2-7 — Um dado por slide:** número gigante + unidade + contexto + fonte + micro-gráfico.
- **Slide 8 — Resumo + CTA:** os N dados somados em visual + "o que fazer a respeito" + produto/guia.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de dado (2-7):
1. Header (8%): "DADOS | {TOPIC}" navy esquerda, counter direita
2. Número GIGANTE centralizado horizontal ocupa 45% altura (com unidade ao lado)
3. Acima do número: label pequeno do dado ("VITAMINA D", "FORÇA", "SONO")
4. Abaixo do número: heading contextualizando (2 linhas)
5. Abaixo do heading: parágrafo de 2-3 linhas explicando implicação
6. Micro-gráfico (barra, pizza) à direita ou rodapé inferior
7. Citação da fonte em italic pequeno (ex: "IBGE 2024")
8. Footer (8%): progress + brand + counter

Slide capa (1): fundo navy + headline grande branco + mega-número em accent.
Slide CTA (8): resumo visual dos dados + recomendação + CTA.

**9:16 (vertical):** NÃO SUPORTADO — carousel nativo Meta apenas em Feed.

**16:9:** NÃO SUPORTADO. Número gigante descaracteriza em wide.

## Prompt Template Nano Banana Pro

**Contexto geral:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Header "DADOS | {TOPIC}" top-left, counter top-right
- Style: editorial data report, flat infographic, correct spelling mandatory, no shadows behind text

### Slide 1 (Capa)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a Stats/Numbers carousel about {TOPIC} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: {BG_PRIMARY} with 4% grain and subtle 1% grid overlay suggesting data report
- Top label "RELATÓRIO" in {ACCENT} Inter Bold uppercase 24pt letter-spacing +3
- Below label: headline "{COVER_HEADLINE}" in white Montserrat Bold 52pt max 3 lines, with one keyword highlighted in coral for emphasis
- Below headline: subtitle "{COVER_SUBTITLE}" in white Inter Regular 24pt 80% opacity max 2 lines
- Center: massive preview number "{TOTAL_STATS}" in Montserrat Black 280pt {TEXT_MUTED}, flat solid color, with small subtitle "dados que você precisa ver" in white Inter SemiBold 22pt below
- Bottom-center: coral arrow ">" with caption "número por número" Inter Medium 18pt white 80%
- Top-right: counter "1/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 14pt white 60%

STYLE: editorial data report cover, authoritative and curious, Output text in {LANGUAGE}, correct spelling mandatory

LAYER PRIORITY:
1. Preview number
2. Cover headline
3. RELATÓRIO label
4. Subtitle
5. Swipe indicator
6. Brand/counter
```

### Slide 2-7 (Um Dado)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Stats/Numbers carousel, DATA POINT slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: editorial off-white #FAFAF5 with 3% grain and 1% subtle grid overlay
- Top header (8%): "DADOS | {TOPIC}" in Inter Bold uppercase 18pt navy letter-spacing +2, counter "{SLIDE_NUMBER}/{TOTAL_SLIDES}" right-side navy 60%
- Center-top: small label "{STAT_LABEL}" in accent color "{STAT_COLOR}" Inter Bold uppercase 22pt letter-spacing +3
- Center: massive hero number "{STAT_NUMBER}" in Montserrat Black 280pt "{STAT_COLOR}" flat solid color, followed by smaller unit "{STAT_UNIT}" in Montserrat Bold 100pt same color, aligned to baseline
- Below number: thin 1px navy horizontal line
- Below line: contextual heading "{STAT_HEADING}" in Montserrat Bold 32pt navy max 2 lines
- Below heading: explanation "{STAT_EXPLANATION}" in Inter Regular 22pt graphite #374151 max 3 lines line-height 1.5
- Right-bottom quadrant: small micro-chart "{MICRO_CHART_DESCRIPTION}" — flat vector bar, pie or line chart using "{STAT_COLOR}", occupying 20% frame area
- Bottom-right: source citation "Fonte: {DATA_SOURCE}" in Inter Italic 16pt gray #9CA3AF
- Footer (8%): progress bar accent + "{BRAND_NAME}" + counter

STYLE: editorial infographic data page, clean flat design, number dominates, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Hero stat number with unit
2. Stat heading
3. Explanation paragraph
4. Micro-chart
5. Stat label
6. Source citation
7. Header + footer
```

### Slide 8 (Resumo + CTA)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for Stats/Numbers carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: deep navy #1A1A2E with 4% grain, bookend with cover
- Top label "AGORA VOCÊ SABE" in coral #E94560 Inter Bold uppercase 24pt letter-spacing +3
- Below label: headline "{CTA_HEADLINE}" in white Montserrat Bold 48pt max 3 lines
- Center: compact summary of all {TOTAL_STATS} data points as small cards in a grid 2x3 or 3x2, each card showing mini number + 1-line label in white, borders thin in accent color
- Below grid: bridge copy "{BRIDGE_COPY}" in white Inter Regular 22pt 80% max 3 lines
- Center-right: small product hero "{PRODUCT_HERO_VISUAL}" with warm soft lighting, 25% width
- Rectangular coral #E94560 CTA button with white bold text "{CTA_TEXT}", 45% width, 8px rounded corners
- Below CTA: micro line "{CTA_MICRO}" in white 70% Inter Regular 18pt
- Top-right: counter "{TOTAL_SLIDES}/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 16pt white 70%

STYLE: editorial data finale, summary with action, high contrast CTA, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. CTA button
2. CTA headline
3. Data summary grid
4. Bridge copy
5. Product hero
6. Brand mark
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `TOPIC` | sim | — | `"saúde do brasileiro 55+"` |
| `COVER_HEADLINE` | sim | — | `"6 DADOS QUE O BRASILEIRO 55+ PRECISA VER"` |
| `COVER_SUBTITLE` | sim | — | `"Salva e repensa sua semana."` |
| `TOTAL_STATS` | sim | `"6"` | `"5"` / `"6"` / `"8"` |
| `TOTAL_SLIDES` | sim | `"8"` | stats + 1 capa + 1 CTA |
| `SLIDE_NUMBER` | sim | — | `"4"` |
| `STAT_NUMBER` | sim | — | `"83"` |
| `STAT_UNIT` | sim | — | `"%"` / `"kg"` / `"x"` |
| `STAT_COLOR` | sim | — | `"#E94560"` (alerta) / `"#10B981"` (positivo) / `"#1A1A2E"` (neutro) |
| `STAT_LABEL` | sim | — | `"VITAMINA D"` |
| `STAT_HEADING` | sim | — | `"Brasileiros 55+ com deficiência de vitamina D"` |
| `STAT_EXPLANATION` | sim | — | `"Falta de sol + redução da síntese da pele explica. Impacta energia, humor e ossos."` |
| `DATA_SOURCE` | sim | — | `"IBGE + SBE 2024"` |
| `MICRO_CHART_DESCRIPTION` | sim | — | `"horizontal bar chart with 83% filled in coral, 17% empty"` |
| `CTA_HEADLINE` | sim | — | `"E AGORA, O QUE VOCÊ FAZ?"` |
| `BRIDGE_COPY` | sim | — | `"Protocolo simples: vitamina D + creatina + sol matinal."` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar of Douravita creatine 300g with gold foil label"` |
| `CTA_TEXT` | sim | `"VER PROTOCOLO"` | `"QUERO CORRIGIR"` |
| `CTA_MICRO` | não | — | `"PDF inclui todas as fontes"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"relatorio-serio"` | `"relatorio-serio"` / `"jornalistico"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"premium"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (choque):**
```
83% dos brasileiros 55+ têm falta de vitamina D.
Apenas 12% treinam força.
40% aos 70 já têm sarcopenia.

6 dados. 1 protocolo óbvio.

Desliza. Salva. Passa pro cônjuge.
```

**Primary Text — Variação B (provocação relatório):**
```
Se dados não te mexem, nada vai.

Aqui estão 6 estatísticas sobre o brasileiro 55+ que você precisa ver antes de achar que "tá tudo bem".

Fonte em cada slide. Desliza.
```

**Primary Text — Variação C (autoridade):**
```
Compilei os 6 dados mais importantes sobre saúde 55+ do Brasil.

IBGE, Ministério da Saúde, JAMA. Sem firula.

Salva pra consultar. Manda pra quem você ama.
```

**Título do anúncio (headline):**
- A: `6 dados que o brasileiro 55+ ignora`
- B: `83% + 12% + 40% = atenção`
- C: `Relatório: saúde brasileira 55+`

## Variações A/B do Formato

1. **V1 — Dados Positivos Primeiro (Inverso):** começar pelos dados motivacionais ("creatina 3g → +28% força") antes dos alarmantes. Reduz ansiedade inicial, aumenta retenção.
2. **V2 — Dados com Fotos de Pessoas Reais:** substituir micro-gráfico por silhueta ou foto de pessoa real representando o dado ("4 em 10 brasileiros 70+ são assim"). Humaniza, perde rigor gráfico.
3. **V3 — Comparação Brasil x Mundo:** cada slide mostra dado BR + dado EUA/Japão como comparação. Amplia choque, funciona em tema geopolítico de saúde.

## Compliance (BR)

- **CDC + Art. 37:** TODO dado precisa de fonte citada (IBGE, estudo acadêmico). Dado sem fonte = propaganda enganosa. Fonte precisa ser verificável.
- **Meta Ads:** estatísticas extremas ("90% morre") podem disparar filtro — manter tom "relatório científico", evitar clickbait.
- **ANVISA (suplementos Douravita):** citar estudo sobre creatina é OK se for estudo real; não transformar em claim direto ("nossa creatina faz 3g = +28%"). Manter na forma "o nutriente X está associado a Y".

## Export Specs

- Formato: PNG (preferido, preserva texto nítido) ou JPG 90%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo aspect ratio em todos os slides do set
- Nome do arquivo: `C73-stats-{tema}-slide-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Seta "deslize" precisa
- Logo Douravita real
- QR code / short link no slide CTA
- Micro-gráficos em vetor limpo (Nano Banana desenha proporções erradas)
- Links diretos pras fontes em PDF/landing
- Disclaimer "resultados populacionais, não individuais"

## Erros Comuns

1. **Dado sem fonte visível:** estatística precisa citar fonte na mesma tela — sem fonte, leitor assume invenção e confiança cai.
2. **Número muito pequeno na diagramação:** número é o protagonista. Se heading ou explicação competem em tamanho, o slide perde impacto. Número = 45% área mínimo.
3. **Dados desconectados:** 6 stats aleatórios sem fio condutor viram lista — se aglutinam no CTA, precisam apontar pra mesma solução narrativa.
