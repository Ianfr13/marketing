---
id: F364
template_version: 2.0
name: Bandwagon / Social Proof Surge
category: Cognitive Triggers & Psychology
subcategory: Social Proof & Herd Effect
industry: multi
ad_type: static
angles:
- prova-social
- efeito-manada
- fomo
- tendencia
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- cold
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- retargeting
- cold-conversion
- trend-ride
avoid_for:
- premium-luxo-exclusivo
- b2b-enterprise
- niche-pequeno
event_tags:
- launch
- viral-spike
- black-friday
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
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — '+12 mil pessoas' soa agressivo para editorial
  - id: taboola_feed_square
    reason: Native — estatística dominante viola native content
  - id: taboola_midarticle
    reason: Native — formato de surge é promocional
  - id: gdn_leaderboard
    reason: 728x90 — número + contexto não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — número grande perde impacto
template_color_defaults:
  BG_PRIMARY: '#F97316'
  BG_SECONDARY: '#EC4899'
  BG_SECONDARY_2: '#8B5CF6'
  BG_SECONDARY_3: '#0EA5E9'
  BG_SECONDARY_4: '#10B981'
  BADGE_BG: '#000000'
  BADGE_TEXT: '#FFFFFF'
  TEXT_PRIMARY: '#FFFFFF'
  ACCENT: '#FACC15'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
---

# Bandwagon / Social Proof Surge

Anúncio estático construído em torno de um NÚMERO GIGANTE de prova social — "+12.847 clientes em 30 dias", "1 vendido a cada 2 min", "Top 1 nas vendas do mês". Comunica contágio social em escala para ativar efeito manada. Usar para produtos com tração real + trend-ride de categoria.

## Psicologia

- **Heurística de popularidade:** o cérebro humano usa "muita gente faz" como atalho para "deve ser bom" — reduz avaliação individual em favor de validação coletiva.
- **FOMO + validação social:** ver um produto explodindo em adoção dispara dois gatilhos simultâneos — medo de ficar de fora + confiança por coro.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente energético — laranja→rosa (#F97316 → #EC4899), azul→verde (#0EA5E9 → #10B981), ou roxo→magenta (#8B5CF6 → #EC4899)
- Número gigante: branco puro (#FFFFFF) — contraste máximo
- Label do número: amarelo destaque (#FACC15) ou branco
- Headline: branco puro
- Badges secundários: círculos brancos ou pretos com texto destaque
- CTA: preto (#000000) com texto branco OU branco com texto preto

**Tipografia:**
- Número (ex.: "+12.847"): sans-serif ultra-bold condensada (Anton, Bebas Neue, Impact) — ocupa 45-55% da altura
- Label abaixo do número: Inter Bold uppercase letter-spacing
- Headline: Montserrat Bold
- Badges (ex.: "TOP #1"): Inter Bold uppercase
- CTA: Montserrat Bold

**Iluminação:** mínima — o número é o herói visual. Se houver mockup do produto ao lado/abaixo do número, iluminação 45° soft com drop shadow leve. Opcional: 1-2 confetes/partículas no fundo reforçam sensação de celebração.

**Fundo:** gradiente saturado + 3% noise + opcional 10 partículas/confetti brancos em opacidade variada. Vinheta sutil nas bordas para focar o olhar no número central.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10%: badge pequeno "MAIS VENDIDO" ou "TENDÊNCIA DO MÊS"
2. Headline topo 15%: "JUNTE-SE A"
3. Número GIGANTE centro (45% da altura): "+12.847"
4. Label abaixo do número: "PESSOAS JÁ COMPRARAM EM 30 DIAS"
5. 2 badges laterais: "4.9 ⭐ (2.1k reviews)" / "TOP 1 NA CATEGORIA"
6. Mockup do produto pequeno à direita ou abaixo (opcional, 15% da largura)
7. CTA base 10%: "QUERO O MEU"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: avoid top 250px and bottom 250px
- Top 8%: badge
- 8-18%: Headline centralizado
- 18-55%: Número gigante centralizado
- 55-70%: Label + badges
- 70-85%: Mockup ou imagem de celebração
- 85-95%: CTA full-width

**16:9 (wide — yt_masthead):** SUPORTADO. Número gigante à esquerda (60% da largura), headline + label + CTA empilhados à direita. Mockup do produto bottom-right. Ideal para campanhas de brand awareness em escala.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Social Proof Surge ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal number-dominant layout):
- Background: energetic smooth gradient from {GRADIENT_COLOR_1} to {GRADIENT_COLOR_2} (ex: {BG_PRIMARY} to {BG_SECONDARY} orange-pink, OR {BG_SECONDARY_2} to {BG_SECONDARY} purple-magenta, OR {BG_SECONDARY_3} to {BG_SECONDARY_4} blue-green), with 3% film grain, optional 10 small white confetti/particle dots scattered at 25-50% opacity, subtle 15% vignette on edges
- Top 8% area: small pill badge "{TOP_BADGE}" (ex: "MAIS VENDIDO", "TENDÊNCIA DO MÊS") in {BADGE_BG} pill with {BADGE_TEXT} bold text, centered
- Top 12-18%: headline "{HEADLINE}" in {TEXT_PRIMARY} Montserrat Bold uppercase, 1-2 lines max, centered
- Center 45-55% of image height: giant number "{BIG_NUMBER}" (ex: "+12.847", "1 A CADA 2 MIN") in white ultra-bold condensed sans-serif (Anton / Bebas Neue / Impact), solid flat typography, dominant element
- Directly below the number: label "{NUMBER_LABEL}" (ex: "PESSOAS JÁ COMPRARAM EM 30 DIAS") in {ACCENT} Inter Bold uppercase letter-spacing wide, single line
- Side badges (2 small circular or pill badges): "{BADGE_1}" (ex: "4.9 ★ — 2.1k reviews") and "{BADGE_2}" (ex: "TOP 1 NA CATEGORIA") in white pill with black bold text, positioned left and right of the label
- Optional product mockup in bottom-right corner (15% width): {PRODUCT_HERO_VISUAL}, soft 45 degree lighting, minimal drop shadow
- Bottom 10%: CTA button "{CTA_TEXT}" in {CTA_BG} with white bold text OR {CTA_TEXT} with black text, rectangular rounded corners

STYLE:
- Celebratory momentum energy, viral-surge feel, festive without being tacky
- All text elements solid flat colors, correct spelling mandatory
- The number is the hero — everything else subservient
- Scroll-stopping: number readable at Instagram thumbnail
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Giant number
2. Number label
3. Headline
4. CTA
5. Badges
6. Product mockup (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 8%: Top badge centered
- 8-20%: Headline centered
- 20-58%: Giant number centered
- 58-72%: Label + 2 badges side by side
- 72-86%: Mockup or celebration imagery
- 86-95%: CTA full-width

Everything else identical to base.
```

### Override 16:9 (yt_masthead)

```
Replace COMPOSITION with horizontal wide layout:
- Left 55%: Giant number with label below
- Right 35%: Headline stacked above 2 badges stacked above CTA button
- Bottom-right corner 10%: Product mockup small
- Top 8% full-width: Top badge centered

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | não | — | `"matte-black supplement jar with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` / `"digital-course"` / `"subscription"` |
| `PRODUCT_STYLE` | sim | `"energetic-viral"` | `"energetic-viral"` / `"celebration"` / `"momentum"` |
| `TOP_BADGE` | sim | — | `"MAIS VENDIDO DO MÊS"` |
| `HEADLINE` | sim | — | `"JUNTE-SE A"` |
| `BIG_NUMBER` | sim | — | `"+12.847"` |
| `NUMBER_LABEL` | sim | — | `"PESSOAS 55+ JÁ COMPRARAM EM 30 DIAS"` |
| `BADGE_1` | sim | — | `"4.9 ★ · 2.1k reviews"` |
| `BADGE_2` | sim | — | `"TOP 1 NA CATEGORIA"` |
| `GRADIENT_COLOR_1` | sim | `"#F97316"` | `"#F97316"` / `"#8B5CF6"` / `"#0EA5E9"` |
| `GRADIENT_COLOR_2` | sim | `"#EC4899"` | `"#EC4899"` / `"#10B981"` |
| `CTA_TEXT` | não | `"QUERO O MEU"` | `"GARANTIR AGORA"` |
| `TONE` | sim | `"celebratory"` | `"celebratory"` / `"momentum"` / `"trend-ride"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (efeito manada):**
```
+12.847 pessoas acima dos 55 compraram Creatina Douravita no último mês.

Não foi propaganda. Foi boca a boca.
E agora é a sua vez de entender o porquê.

Link na bio.
```

**Primary Text — Variação B (tendência):**
```
O que 12 mil pessoas 55+ estão tomando neste mês?

Creatina Douravita.

Primeiro lugar em vendas. 4.9★ em 2.1k reviews.
Se você ainda não conhece, essa é sua hora.
```

**Primary Text — Variação C (direta):**
```
1 pote vendido a cada 2 minutos.
2.100 avaliações, média 4.9.

Creatina Douravita. A que virou fenômeno entre 55+.
```

**Título do anúncio (headline):**
- A: `+12.847 compraram em 30 dias`
- B: `Top 1 em vendas 55+`
- C: `A creatina que virou fenômeno`

## Variações A/B do Formato

1. **V1 — Gradiente Azul-Verde Saúde:** troque laranja-rosa por #0EA5E9 → #10B981. Percebido como "confiável e clínico" — melhor para suplementos/saúde; laranja-rosa melhor para moda/lifestyle.
2. **V2 — Contador de Velocidade:** substitua "+12.847 pessoas" por "1 vendido a cada 2 minutos" + barrinha de progresso pulsando. Cria sensação de urgência presente.
3. **V3 — Número + Rosto Real:** adicione foto real de cliente sorrindo em círculo ao lado do número, com quote "Mudou minha energia em 2 semanas". Fortalece a prova, humaniza a estatística.

## Compliance (BR)

- **CDC Art. 37:** número de clientes deve ser REAL e auditável. Inflar vira propaganda enganosa. Manter log/evidência.
- **Meta Ads:** claims numéricas extremas ("+100 mil em 1 dia") disparam review. Preferir números plausíveis e verificáveis.
- **ANVISA (saúde):** não dizer que "12 mil pessoas se curaram" — foco em "compraram"/"experimentaram", nunca em eficácia terapêutica.

## Export Specs

- Formato: PNG (preferido — nitidez do número) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F364-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Confete complexo animado (use flat partículas simples)
- QR code
- Logo da marca em miniatura
- Seta dentro do CTA
- Estrelas de review em geometria perfeita (adicionar via ícone em Figma)
- Logo de "top seller" de marketplace (Amazon Best Seller, etc.)

## Erros Comuns

1. **Número redondo demais:** "+10.000" parece inventado. Use números específicos ("+12.847" ou "+8.321") — cérebro humano percebe como mais real.
2. **Sem contexto temporal:** "+12.847 clientes" sem "em 30 dias" perde força do surge. O período temporal é crítico para efeito de momentum.
3. **Muitas badges competindo:** 3+ badges diluem a estatística principal. Máximo 2 badges secundários.
