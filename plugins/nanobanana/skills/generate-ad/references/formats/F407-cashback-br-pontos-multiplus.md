---
id: F407
template_version: 2.0
name: Cashback BR / Pontos Multiplus
category: Brasil & LATAM
subcategory: Recompensa & Loyalty
industry: multi
ad_type: static
angles:
- recompensa
- valor-agregado
- fidelizacao
- economia-retornavel
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- recompra
- loyalty
- ticket-médio-alto
avoid_for:
- ticket-baixo
- cold-audience
- premium-luxo-sem-programa
event_tags:
- black-friday
- cyber-monday
- dia-do-consumidor
- aniversario-loja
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
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — cashback badge viola editorial
  - id: taboola_feed_square
    reason: Native — ressalta retail
  - id: taboola_midarticle
    reason: Incompatível com native feel
  - id: yt_masthead
    reason: 16:9 — cashback stamp perde impacto em wide
  - id: gdn_leaderboard
    reason: 728x90 — stamp + produto + CTA não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — insuficiente
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — números de cashback ilegíveis
template_color_defaults:
  BG_PRIMARY: '#5A1A8A'
  BG_SECONDARY: '#9D4EDD'
  BG_SECONDARY_2: '#006B3C'
  BG_SECONDARY_3: '#00C46A'
  ACCENT: '#FFD60A'
  CTA_BG: '#FFFFFF'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL} resting on an elevated
  minimalist platform, soft key light from top-left at 45 degrees, polished specular
  highlight, drop shadow at 45 degrees angle 18px soft blur 30% opacity
---

# Cashback BR / Pontos Multiplus

Estático que destaca recompensa financeira do programa de cashback ou pontos (Livelo, Esfera, Multiplus, Smiles, Méliuz, PicPay Cashback). Valor retornado em reais vira protagonista visual — percebido como "desconto que volta". Usar para reduzir CPA em audiências quentes e incentivar recompra.

## Psicologia

- **Ganho percebido > desconto:** "R$ 15 de volta" ativa circuito cerebral de recompensa mais forte que "15% de desconto" — é dinheiro visto como ganho, não como redução.
- **Fidelização via acúmulo:** pontos/cashback criam conta corrente emocional com a marca — próxima compra tem atrito menor ("já tenho R$ X de saldo").

## Visual DNA

**Paleta (uso exato):**
- Fundo: roxo-Esfera (#7B2CBF) ou verde-Livelo (#00A859) ou azul-PicPay (#21C25E/#11C76F)
- Texto principal: branco (#FFFFFF)
- Destaque de valor: amarelo impacto (#FFD60A)
- CTA: branco com texto preto, ou preto com texto branco

**Tipografia:**
- Valor de cashback: sans-serif ultra-bold condensada (Impact, Anton, Montserrat Black) — maior elemento
- Headline: Montserrat Bold caixa alta
- Body/CTA: Inter SemiBold

**Iluminação do produto:** key light 45° top-left, luz soft, specular polido. Drop shadow 45°, blur 18px, preto 30%. Produto sobre plano elevado (sensação premium).

**Fundo:** gradiente radial da cor do programa (ex: roxo-escuro → roxo-claro no centro) com 6% noise. Opcional: partículas/circunferências concêntricas (moedas/pontos visuais) em baixa opacidade.

**Saturação:** alta, tom de app de fintech moderna.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Produto hero à esquerda-centro (35% largura) em plataforma elevada
2. Bloco gigante de cashback centro-direita: "R$ 15" em amarelo com "DE VOLTA" abaixo
3. Headline top-right "GANHE DE VOLTA" ou "CASHBACK NA HORA"
4. Logo do programa (Livelo/Esfera/PicPay/Méliuz) em faixa top
5. Selo circular top-left com "até X% CASHBACK"
6. CTA retangular na base
7. Microcopy de regras ("*válido na primeira compra")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-20%: Logo do programa + headline "CASHBACK"
- 20-50%: Produto hero centralizado
- 50-78%: Valor gigante "R$ 15 DE VOLTA" em amarelo + selo percentual
- 78-90%: CTA full-width
- 90-100%: regras

**16:9:** NÃO SUPORTADO. Número gigante do cashback precisa hierarquia vertical. Redirecionar para F121 ou formato banner horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cashback-rewards ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} featuring the {PROGRAM_NAME} loyalty program.

COMPOSITION (horizontal layout):
- Background: radial gradient from deep {PROGRAM_COLOR_DARK} at edges to brighter {PROGRAM_COLOR_LIGHT} at center (e.g. {BG_PRIMARY} to {BG_SECONDARY} for Esfera, {BG_SECONDARY_2} to {BG_SECONDARY_3} for Livelo), subtle 6% noise texture, faint concentric circles in low opacity white suggesting points/coins floating
- Left-center (35% width): {HERO_SCENE}
- Center-right: massive cashback value "{CURRENCY_SYMBOL}{CASHBACK_VALUE}" in {ACCENT} ultra-bold condensed sans-serif (Impact / Anton), occupying 35% of image height, solid flat yellow
- Just below cashback value: white bold text "DE VOLTA" or "CASHBACK" in Montserrat Bold uppercase
- Top strip: horizontal band with {PROGRAM_NAME} logo and accompanying text "{HEADLINE_PROGRAM}" (e.g. "GANHE DE VOLTA COM ESFERA")
- Top-left corner: circular yellow badge with purple bold text "ATÉ {PERCENT_BACK}% CASHBACK" rotated -8 degrees
- Bottom center: solid {CTA_BG} rectangular CTA button with dark purple/green bold text "{CTA_TEXT}" (color matches program)
- Bottom-right tiny text: "*{RULES_TEXT}" in white Inter Regular

STYLE:
- Modern fintech-app energy, premium loyalty-program aesthetic
- Cashback value in yellow is the dominant visual anchor
- All text solid flat colors with correct spelling mandatory
- Only hero product has photographic lighting — everything else flat gradient/solid
- Clean editorial polish, no stock-photo feel
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Cashback value in yellow
2. Product hero
3. "DE VOLTA" label
4. Program badge/logo strip
5. Percent badge
6. CTA
7. Rules micro-text

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-20%): program logo + headline
- Middle-upper (20-50%): product hero centered on elevated platform
- Middle-lower (50-78%): giant cashback value "{CURRENCY_SYMBOL}{CASHBACK_VALUE}" in yellow, "DE VOLTA" below, percent badge to the side
- Lower (78-90%): full-width white CTA button
- Bottom (90-100%): rules micro-text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, 300g supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium-rewards"` (premium-rewards/fintech-modern) |
| `PROGRAM_NAME` | sim | — | `"ESFERA"` / `"LIVELO"` / `"PICPAY"` / `"MÉLIUZ"` |
| `PROGRAM_COLOR_DARK` | sim | — | `"#5A1A8A"` (Esfera dark) |
| `PROGRAM_COLOR_LIGHT` | sim | — | `"#9D4EDD"` (Esfera light) |
| `CASHBACK_VALUE` | sim | — | `"15"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` |
| `PERCENT_BACK` | sim | — | `"15"` |
| `HEADLINE_PROGRAM` | sim | — | `"GANHE DE VOLTA COM ESFERA"` |
| `RULES_TEXT` | sim | — | `"válido na primeira compra"` |
| `TONE` | sim | `"premium-recompensa"` | `"premium-recompensa"` / `"direto"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"APROVEITAR"` | `"GANHAR DE VOLTA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (ganho direto):**
```
Compre creatina, ganhe dinheiro de volta.

Creatina Douravita 300g por R$ 89 — você recebe R$ 15 de cashback Esfera na primeira compra.
Equivale a R$ 74 líquido. Passa.
```

**Primary Text — Variação B (fidelização):**
```
A cada compra, cashback. A cada cashback, mais compra.

Creatina Douravita 300g + 15% cashback Livelo. Pote de 90 dias, pureza testada.
```

**Primary Text — Variação C (playful):**
```
É como se você tivesse desconto, só que ganha depois.

R$ 15 de cashback no PicPay em cada pote de Creatina Douravita 300g. Só essa semana.
```

**Título do anúncio (headline):**
- A: `R$ 15 de cashback`
- B: `Ganhe de volta`
- C: `15% cashback Esfera`

## Variações A/B do Formato

1. **V1 — Pontos em vez de R$:** substitui valor em reais por pontos ("150 pts Livelo") com ícone de moeda do programa. Alvo: audiência fã de milhas/pontos.
2. **V2 — Calculadora "Quanto você ganha de volta":** split horizontal — esquerda mostra preço, direita mostra cálculo visual (R$ 89 − R$ 15 = R$ 74 líquido). Mais didático.
3. **V3 — Programa-sem-marca:** remove logo de parceiro, usa apenas palavra "CASHBACK" genérica em amarelo. Para marca própria que tem cashback interno.

## Compliance (BR)

- **CDC + BCB:** valor e condições de cashback devem ser reais e verificáveis; prazo de resgate e limite devem aparecer em caption ou overlay ("*válido até [data]", "saldo expira em 90 dias").
- **Meta Ads:** uso de logos de programas (Esfera, Livelo, PicPay, Méliuz) requer parceria formal; copy deve refletir acordo real.
- **Produto saúde (Douravita):** ANVISA neutro — formato financeiro. Evitar combinar cashback com claim de eficácia do suplemento.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F407-{produto-slug}-{programa}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo oficial do programa (SVG de marca — modelo distorce)
- Logo da marca Douravita
- Selos regulatórios
- QR code
- URL/short link
- Seta/ícone de CTA
- Termos legais completos (prazo, limite, regras de resgate)

## Erros Comuns

1. **Cashback percentual em ticket baixo:** "15% de R$ 40" = R$ 6 — número pequeno não ancora. Em tickets < R$ 80, usar valor absoluto em reais em vez de percentual.
2. **Logo de programa mal renderizado:** Nano Banana erra cor/forma de logos de fintech. Sempre substituir por SVG oficial.
3. **Esconder regras:** "saldo expira em 7 dias" ou "válido na 1ª compra" tem que aparecer na imagem ou caption; esconder gera Procon e reprovação Meta.
