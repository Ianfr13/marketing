---
id: F231
template_version: 2.0
name: Milestone / Anniversary Card
category: E-Commerce & DTC
subcategory: Brand Moments & Celebration
industry: multi
ad_type: static
angles:
- celebration
- social-proof
- authority
- milestone
- gratitude
funnel_stages:
- tofu
- mofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- brand-awareness
- social-proof
- community-building
- retention
avoid_for:
- pure-conversion-bofu
- performance-discount
- new-brands-no-history
event_tags:
- anniversary
- milestone
- brand-birthday
- customer-count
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
    supported: true
placements:
  supported:
  - id: ig_feed
    name: Instagram Feed
    aspect: '4:5'
    pixels: 1080x1350
    recommended: true
  - id: ig_stories
    name: Instagram Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_reels_cover
    name: Instagram Reels Cover
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_feed_thumbnail
    name: Taboola Feed Thumbnail
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 — número grande não respira em leaderboard
  - id: gdn_mobile_banner
    reason: 320x50 — impossível hierarquia do milestone
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res perde impacto tipográfico do número
template_color_defaults:
  BG_PRIMARY: '#FFD60A'
  BG_SECONDARY: '#FF6B9D'
  BG_SECONDARY_2: '#4ECDC4'
  ACCENT: '#FFFFFF'
  TEXT_PRIMARY: '#FFFFFF'
  ACCENT_2: '#FAF3E0'
  BADGE_BG: '#D4A574'
---

# Milestone / Anniversary Card

Anúncio estático que celebra marco da marca ou comunidade — "5 anos", "100 mil clientes", "1 milhão de potes vendidos". Usa o número como herói visual e oferta/agradecimento como suporte. Formato de prova social indireta: quem atingiu o marco tem legitimidade. Usar em brand moments, data de fundação, ou quando a base de clientes cruza threshold redondo.

## Psicologia

- **Prova social por escala:** número grande = validação implícita ("tanta gente não pode estar errada"), ativa conformidade social mesmo em audiência fria.
- **Afiliação + pertencimento:** convida o espectador a celebrar junto — reduz percepção comercial e aumenta engajamento orgânico.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cor de marca saturada (#1E3A8A azul / #6B2132 vinho / #0F4C3A verde) ou gradiente metálico sutil
- Número herói: dourado metálico (#D4A574 → #F4D78A) com micro-sombra interna, OU branco puro (#FFFFFF) sobre fundo colorido
- Confete/estrelas: amarelo (#FFD60A), rosa (#FF6B9D), ciano (#4ECDC4) — acentos festivos
- Texto secundário: branco (#FFFFFF) ou creme (#FAF3E0)
- Selo "desde YYYY": dourado em contorno (#D4A574)

**Tipografia:**
- Número gigante: serif display (Didot Bold, Playfair Black) ou sans ultra (Anton, Bebas Neue) — 400pt+
- Headline contextual: serif editorial elegante (Cormorant, Lora) em caixa alta small-caps
- Sub-copy: Inter Regular
- "Anos" / "Clientes": script leve (Dancing Script) OU sans italic

**Iluminação:** se houver produto em fundo, key light a 45° com rim light dourado atrás. Número tem glow interno sutil (radial 20% opacidade dourado). Sombras projetadas com **angle 45°, blur 25px, opacity 35%**.

**Fundo:** textura sutil de papel texturizado (paper grain 8%) ou brushed metal + micro-confete espalhado em diagonal (densidade baixa — 8-12 partículas).

**Saturação:** fundo alta saturação com vibe celebratória; metálicos com highlights polidos; evitar look "plástico barato" de CGI genérico.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Número herói CENTRAL ocupando 45-55% da altura (ex: "5", "100K", "1M")
2. Rótulo logo abaixo do número ("ANOS" / "CLIENTES" / "POTES VENDIDOS") em tipografia ~20% do tamanho
3. Headline curta no topo ("OBRIGADO POR" / "CELEBRANDO JUNTOS") — max 4 palavras
4. Micro-confete espalhado nas bordas, sem invadir número
5. Tagline/agradecimento inferior (1 linha) + selo "desde YYYY" no canto
6. Logo da marca superior ou inferior discreto

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-20%: Logo da marca + headline ("OBRIGADO POR…")
- 20-65%: Número herói CENTRAL, maior ainda que em 4:5 (60% da altura)
- 65-75%: Rótulo ("ANOS DE DOURAVITA")
- 75-85%: Tagline em 2 linhas
- 85-90%: Selo "desde YYYY"
- Confete cai de cima + sobe das laterais inferiores

**16:9 (Masthead, Taboola):**
- Número herói à esquerda (40% largura), texto/agradecimento à direita (60%)
- Funciona por ser um formato celebratório naturalmente wide

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a celebratory milestone/anniversary static ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME} celebrating {MILESTONE_NUMBER} {MILESTONE_UNIT}.

COMPOSITION (centered celebration layout):
- Background: saturated brand color {BRAND_COLOR_HEX} with subtle 8% paper-grain texture overlay, micro-confetti particles scattered diagonally across corners at low density (8-12 particles) in {BG_PRIMARY}, {BG_SECONDARY}, and {BG_SECONDARY_2}
- Dead center (occupying 45-55% of image height): HERO NUMBER "{MILESTONE_NUMBER}" in ultra-bold display typography (Didot Bold or Anton style), {NUMBER_COLOR} with subtle inner glow, flat solid fill, correct spelling mandatory
- Just below hero number: label "{MILESTONE_UNIT}" ({MILESTONE_UNIT_EN}) in caps small-caps serif, ~20% the size of the number, {ACCENT}
- Top area: headline "{HEADLINE}" in editorial serif caps, {TEXT_PRIMARY}, max 4 words, letter-spaced elegantly
- Bottom area: tagline "{TAGLINE}" in 1-2 lines, Inter Regular, {ACCENT_2}
- Top-right or bottom-corner: small "since {FOUNDING_YEAR}" seal, gold outline {BADGE_BG} circular badge
- Top-center or bottom-center: {BRAND_NAME} wordmark in refined typography, same gold accent

STYLE:
- Premium editorial celebration aesthetic, magazine-cover grade
- Hero number dominates but never fills edge-to-edge — 20% breathing margin
- Metallic elements (gold, brass) have polished specular highlights, not plastic
- Confetti is subtle decoration, never obscures text
- All text solid flat color, crisp anti-aliased edges
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Hero number
2. Milestone unit label
3. Headline
4. Brand wordmark
5. Tagline
6. Confetti decoration (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical celebration stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): Brand wordmark + headline "{HEADLINE}"
- Center (20-65%): Hero number "{MILESTONE_NUMBER}" dominant, ~60% of image height, {NUMBER_COLOR}
- Below-center (65-75%): Label "{MILESTONE_UNIT}" centered
- Lower (75-85%): Tagline "{TAGLINE}" in 2 lines, cream
- Bottom (85-90%): "since {FOUNDING_YEAR}" seal centered
- Confetti: falls diagonally from top corners and rises from lower edges

Everything else (palette, lighting, typography, style) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `MILESTONE_NUMBER` | sim | — | `"5"` / `"100K"` / `"1M"` |
| `MILESTONE_UNIT` | sim | — | `"ANOS"` / `"CLIENTES"` / `"POTES VENDIDOS"` |
| `MILESTONE_UNIT_EN` | sim | — | `"YEARS"` / `"CUSTOMERS"` |
| `HEADLINE` | sim | — | `"OBRIGADO POR"` / `"CELEBRANDO JUNTOS"` |
| `TAGLINE` | sim | — | `"Por trás do número, cada história."` |
| `BRAND_COLOR_HEX` | sim | `"#1E3A8A"` | `"#6B2132"` / `"#0F4C3A"` |
| `NUMBER_COLOR` | sim | `"gold #D4A574"` | `"white #FFFFFF"` / `"gold gradient"` |
| `FOUNDING_YEAR` | sim | — | `"2019"` / `"2015"` |
| `PRODUCT_STYLE` | sim | `"premium-celebration"` | `"editorial"` / `"minimal"` / `"festive"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` / `"dtc-brand"` |
| `TONE` | sim | `"grateful-elegant"` | `"grateful-elegant"` / `"bold-festive"` / `"minimal-refined"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (gratidão pura):**
```
5 anos.

Parece pouco, mas foram 5 anos ouvindo, testando, corrigindo — e entregando suplementos que fazem diferença na rotina de quem passou dos 55.

Obrigado a cada pessoa que confiou. Vamos pros próximos 5.
```

**Primary Text — Variação B (prova social):**
```
Em 5 anos, 120 mil pessoas já compraram Douravita.

Não é sobre o número. É sobre cada rotina que a gente ajudou a endireitar — mais disposição, menos inflamação, mais anos ativos.

Continua vindo. A gente tá só começando.
```

**Primary Text — Variação C (convite):**
```
5 anos de Douravita. E uma oferta só esta semana pra quem ainda não conhece.

Creatina, multivitamínico, colágeno — nossos 3 best-sellers com 20% OFF de aniversário.

Link na bio.
```

**Título do anúncio (headline):**
- A: `5 anos de Douravita`
- B: `Obrigado, 120 mil vezes`
- C: `Desde 2020 cuidando de você`

## Variações A/B do Formato

1. **V1 — Monocromático Dourado:** fundo preto (#0A0A0A) + número em gradiente dourado intenso + zero confete. Premium-luxo, serve marcas de alto ticket ou milestones grandes (10 anos+, 1M+).
2. **V2 — Fotografia + Overlay:** foto aérea de equipe/fábrica/cliente real como fundo escurecido (brightness -40%) + número em branco sobrepor. Mais humano, menos gráfico. Usar quando há foto autêntica disponível.
3. **V3 — Linha do Tempo Mini:** número herói + timeline sutil abaixo ("2020 → 2025") com 3 marcos pequenos. Reforça progresso, ideal para aniversário de marca (não de volume).

## Compliance (BR)

- **CDC Art. 37 (propaganda enganosa):** se o número é inflado ou inclui categorias não contabilizadas ("5 anos" mas CNPJ é de 2022), é enganoso. Validar data de fundação oficial.
- **Meta Ads:** claims de "X clientes" ou "Y unidades vendidas" devem ser verificáveis se contestados. Ter screenshot de dashboard pronto.
- **Produto saúde (Douravita):** celebrar anos/clientes é seguro; NÃO usar a imagem para claims funcionais ("5 anos mudando vidas" beira antes-e-depois implícito — use "5 anos cuidando de").

## Export Specs

- Formato: PNG (preserva tipografia crocante) ou JPG 95% para fundos fotográficos
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F231-{marca-slug}-{milestone}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos:
- Logo vetorial fiel da marca (modelo aproxima wordmark — refazer em vetor)
- URL / CTA clicável
- Selos regulatórios (ANVISA, etc.)
- QR code para página de aniversário
- Fine print legal ("*com base em…")
- CTA button com seta/ícone

## Erros Comuns

1. **Número pequeno:** se ocupa <40% da altura, perde o efeito de "escala". O número É o anúncio.
2. **Excesso de confete/ornamento:** mais de 15 partículas ou glitter virtualiza o cartão e tira elegância. Milestone quer parecer troféu, não festa infantil.
3. **Falta de contexto:** "5" sozinho sem "ANOS" ou "OBRIGADO POR" vira puzzle. O rótulo de unidade é obrigatório.
