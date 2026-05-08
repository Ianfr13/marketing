---
id: C52
template_version: 2.0
name: List / Countdown Carousel
category: Educação & Info Product
subcategory: Listicle & Countdown
industry: multi
ad_type: carousel
angles:
- listicle
- curiosity
- save-worthy
- authority
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- brand-awareness
- save-rate
- engajamento
- autoridade
avoid_for:
- premium-luxo
- bofu-aggressive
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
    reason: Carrossel nativo não roda em Stories
  - id: fb_stories
    reason: Carrossel nativo não roda em Stories
  - id: ig_reels_cover
    reason: Reels cover é single-frame
  - id: yt_shorts_cover
    reason: Shorts não suporta multi-card
  - id: ig_explore
    reason: Explore renderiza apenas slide 1 — countdown perde punchline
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
  BG_PRIMARY: '#0A0A0A'
  TEXT_PRIMARY: '#FFFFFF'
  TEXT_PRIMARY_2: '#FFD60A'
  TEXT_PRIMARY_3: '#D1D5DB'
---

# List / Countdown Carousel

Carrossel em formato "Top N" com contagem regressiva — do #5 ao #1, ou do #10 ao #1 — gerando curiosidade até o último slide. Formato clássico de listicle: alto save-rate, alto reach orgânico e baixo CPM porque o algoritmo favorece saves.

## Psicologia

- **Curiosidade em escalada:** contagem regressiva força o usuário a deslizar até #1, pois o melhor item está no final — anchor bias inverso.
- **Closure cognitivo:** listas numeradas fechadas (1-5, 1-10) dão sensação de completude que listas abertas não entregam, aumentando tempo em post.

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto quase-preto #0A0A0A ou deep navy #0F172A
- Numeral gigante de ranking: amarelo destaque #FFD60A ou coral #FF4D6D
- Headline: branco puro #FFFFFF
- Texto de apoio: cinza claro #D1D5DB
- Slide #1 (melhor): usa reverse — fundo amarelo #FFD60A, texto preto, para dar impacto de "winner"

**Tipografia:**
- Ranking numeral: Anton ou Bebas Neue, 400-500pt (domina a slide)
- Headline do item: Montserrat ExtraBold, 52pt caixa alta
- Corpo descritivo: Inter Regular, 24pt
- Tag "TOP 5" ou "#5": Montserrat Black, 28pt com borda contrastante

**Iluminação do produto (quando aparecer):** low-key editorial, key light a 45° lateral, rim light sutil. Drop shadow pronunciada: ângulo 45°, blur 28px, preto 45% — efeito "stage spotlight".

**Fundo:** preto sólido com 4% noise, ou gradiente radial sutil do centro (mais claro) para bordas (mais escuro) criando vinheta discreta.

## Sequência de Slides

- **Slide 1 — Hook:** título "TOP 5 [categoria]" + teaser ("o #1 vai te surpreender"), seta "deslize →" rodapé.
- **Slide 2 — #5:** numeral "5" gigante, nome do item, 1-2 linhas de descrição.
- **Slide 3 — #4:** numeral "4" gigante, mesma estrutura.
- **Slide 4 — #3:** numeral "3" gigante.
- **Slide 5 — #2:** numeral "2" gigante, com tag "FINALISTA" opcional.
- **Slide 6 — #1:** reverse palette (fundo amarelo), numeral "1" dominante, tag "CAMPEÃO", descrição reforçada.
- **Slide 7 — CTA:** resumo da lista completa + CTA (ex: "qual é o seu #1?", "garante o #1 aqui").

Total recomendado: 5-7 slides (top 3, top 5 ou top 7). Não exceder top 10 — dropoff acima de 8 slides.

## Layout por Aspect Ratio

**1:1 (1080x1080):**
- Slide 1: Headline centro, tag "TOP 5" top-left, seta rodapé, sem item ainda.
- Slides 2-5: numeral à esquerda (45% largura), headline+body à direita.
- Slide 6 (#1): numeral centralizado gigante, fundo amarelo, headline abaixo, tag "CAMPEÃO" no topo.
- Slide 7: lista 5-linhas + CTA button rodapé.

**4:5 (1080x1350 — recomendado):**
- Slide 1: Tag "TOP 5 [CATEGORIA]" top-center, headline 40-70% (3 linhas max), produto/ícone sombra ao fundo, seta bottom-right.
- Slides 2-5: Numeral top-left (35% largura x 40% altura), headline direita (2 linhas uppercase), body abaixo do numeral (3 linhas), imagem/ícone do item bottom 30%.
- Slide 6 (#1): Mesmo layout mas reverse palette (fundo amarelo, texto preto), tag "🏆 CAMPEÃO" top-center (ok o único emoji neste slide), imagem do item maior.
- Slide 7: Recap numerado 5→1, CTA retangular bottom (coral ou amarelo).

**9:16 / 16:9 NÃO SUPORTADO** (carrossel não roda nesses placements).

## Prompt Template Nano Banana Pro

### Base (todos os slides)

```nano-banana-template
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} in a Top-{LIST_SIZE} Countdown Carousel about "{LIST_TOPIC}", aspect ratio {ASPECT_RATIO}.

GLOBAL STYLE:
- Background: near-{BG_PRIMARY} with subtle 4% film grain and soft radial vignette, no banding
- Typography family: Anton or Bebas Neue for rank numerals, Montserrat ExtraBold for headlines, Inter for body
- Palette: {TEXT_PRIMARY} for primary text, {TEXT_PRIMARY_2} for rank numerals and accents, {TEXT_PRIMARY_3} for body
- Photographic style when item appears: low-key editorial lighting, key light from 45 degrees lateral, subtle rim light, pronounced drop shadow at 45 degrees with 45% opacity
- All flat-color typography, correct spelling mandatory
- Output text in {LANGUAGE}

SLIDE-SPECIFIC COMPOSITION: {SLIDE_COMPOSITION}

LAYER PRIORITY (if model must crop, keep in this order):
1. Rank numeral
2. Item headline
3. Item visual
4. Body description
5. Swipe arrow
6. Category tag

Aspect ratio: {ASPECT_RATIO}
```

### Per-Slide Overrides

**Slide 1 (Hook):**
```
SLIDE_COMPOSITION:
- Top: yellow pill badge "TOP {LIST_SIZE} {LIST_CATEGORY}" in black text, uppercase
- Center 35-70%: headline "{HOOK_HEADLINE}" in white Montserrat ExtraBold, uppercase, max 3 lines
- Below: teaser line "{HOOK_TEASER}" in light gray, italic, example "O número 1 vai te surpreender"
- Bottom-right: arrow "→" in yellow with label "deslize"
- Soft product silhouette fading from bottom edge
```

**Slides 2 through N-2 (Ranked items, reverse order):**
```
SLIDE_COMPOSITION:
- Top-left: massive rank numeral "{RANK_NUMBER}" in yellow Anton, occupying 40% of image width, flat solid color
- Top-right: small tag "#{RANK_NUMBER} de {LIST_SIZE}" in white uppercase
- Right of numeral: item headline "{ITEM_NAME}" in white Montserrat ExtraBold uppercase, max 2 lines
- Below headline: body description "{ITEM_BODY}" in light gray Inter Regular, max 3 lines
- Bottom 35%: editorial photograph of {ITEM_VISUAL}, low-key lighting, rim light, clean drop shadow
```

**Slide N-1 (Slide #1 — champion):**
```
SLIDE_COMPOSITION:
- REVERSE PALETTE: background bright yellow #FFD60A, all typography in black #000000
- Top-center: black badge "CAMPEAO" in white uppercase, small trophy-shape mark ok
- Center-left: giant numeral "1" in black Anton, occupying 45% of image width
- Right of numeral: item name "{CHAMPION_NAME}" in black ExtraBold uppercase, max 2 lines
- Below: description "{CHAMPION_BODY}" in black Inter Regular
- Bottom 40%: hero editorial photograph of {CHAMPION_VISUAL} with strong directional light, dramatic shadow
```

**Slide N (Recap + CTA):**
```
SLIDE_COMPOSITION:
- Background back to near-black #0A0A0A
- Top 20%: headline "{RECAP_HEADLINE}" in white bold
- Center: numbered list from {LIST_SIZE} down to 1, each line in white with yellow rank number
- Bottom: yellow rectangular CTA button with black uppercase text "{CTA_TEXT}"
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"premium"` |
| `TONE` | sim | `"autoritario"` | `"autoritario"` / `"curioso"` / `"energetico"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `LIST_TOPIC` | sim | — | `"5 suplementos essenciais após os 55"` |
| `LIST_CATEGORY` | sim | — | `"SUPLEMENTOS 55+"` |
| `LIST_SIZE` | sim | `5` | `3`, `5`, `7` |
| `HOOK_HEADLINE` | sim | — | `"OS 5 SUPLEMENTOS QUE MUDAM O SEU CORPO APOS OS 55"` |
| `HOOK_TEASER` | sim | — | `"o numero 1 quase ninguem toma"` |
| `ITEM_NAME` | sim (por slide) | — | `"OMEGA 3"` |
| `ITEM_BODY` | sim (por slide) | — | `"reduz inflamação sistêmica e protege o coração"` |
| `ITEM_VISUAL` | sim (por slide) | — | `"cápsulas douradas de ômega 3 sobre prato preto"` |
| `CHAMPION_NAME` | sim | — | `"CREATINA"` |
| `CHAMPION_BODY` | sim | — | `"o unico que reverte perda de massa muscular comprovadamente"` |
| `CHAMPION_VISUAL` | sim | — | `"pote preto fosco Creatina Douravita 300g"` |
| `RECAP_HEADLINE` | sim | `"A LISTA COMPLETA"` | `"OS 5 QUE VOCE PRECISA"` |
| `CTA_TEXT` | sim | `"COMPRAR O #1"` | `"QUERO A CREATINA"` / `"SALVE PRA NAO ESQUECER"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoridade 55+):**
```
Depois dos 55, seu corpo precisa de reforço. Mas quase ninguem toma o #1 da lista.

Deslize ate o final — o ultimo vai te surpreender.
```

**Primary Text — Variação B (curiosidade):**
```
Fizemos a pergunta pros 3 nutricionistas mais respeitados do Brasil: "se voce so pudesse recomendar 5 suplementos pra pessoas 55+, quais seriam?"

A lista deles esta ai. O #1 foi unanime.
```

**Primary Text — Variação C (direto):**
```
5 suplementos. Ordem de importancia. Sem enrolacao.

O #1 da Douravita esta com 40% OFF ate domingo.
```

**Título do anúncio (headline):**
- A: `Top 5 suplementos 55+`
- B: `O #1 vai te surpreender`
- C: `A lista que nutricionista recomenda`

## Variações A/B do Formato

1. **V1 — Paleta coral:** troque amarelo #FFD60A por coral #FF4D6D em todos os numerais. Fica mais feminino, boa pra beleza/colágeno.
2. **V2 — Ordem crescente:** inverta (1 → 5) em vez de countdown. Perde punchline no final mas ganha clareza — use quando #1 não é a surpresa mas o óbvio.
3. **V3 — Magazine editorial:** fundo creme #F5F1E8, numerais em serifa Playfair, paleta vinho. Visual "Vogue listicle" — saúde premium, beleza 40+.

## Compliance (BR)

- **CDC + Art. 37:** ao ranquear produtos próprios vs. concorrentes, se um deles for citado, precisa de base factual (estudo, certificação). Evitar "o melhor do Brasil" sem lastro.
- **Meta Ads:** listicles têm aprovação estável. Se #1 é produto próprio, deixar claro no rodapé do slide que é ranking proprietário.
- **ANVISA (saúde):** rankings de suplementos não podem sugerir cura/prevenção de doença. Usar linguagem de suporte nutricional.

## Export Specs

- Formato: PNG por slide (preferido) ou JPG 90% (<1MB cada)
- Color space: sRGB
- Peso máx por slide: 1 MB
- Nome do arquivo: `C52-{topico-slug}-slide-{NN}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Troféu/ícone no slide #1 (modelo gera esquisito)
- Seta "→" de swipe
- Logo pequeno no rodapé
- Selos regulatórios (ANVISA)
- QR code / link in bio

## Erros Comuns

1. **Hook sem teaser:** "TOP 5 SUPLEMENTOS" sem dizer por que vale a pena deslizar. Sempre adicionar linha "o #1 vai te surpreender" ou promessa similar.
2. **Ordem crescente em vez de countdown:** perde tensão narrativa. Countdown reverse (5→1) tem 20-30% mais swipe-through.
3. **#1 fraco ou óbvio:** se o usuário já sabia que seria "creatina" no #1, o carrossel falhou. O #1 precisa ter um ângulo novo ("creatina — mas na dose que quase ninguém toma").
