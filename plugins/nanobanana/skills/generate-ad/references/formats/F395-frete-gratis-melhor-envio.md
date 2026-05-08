---
id: F395
template_version: 2.0
name: Frete Grátis / Melhor Envio
category: Brasil & LATAM
subcategory: Shipping / Conversion Incentive
industry: multi
ad_type: static
angles:
- remocao-de-fricacao
- economia
- conversao
- brasilidade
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
- carrinho-abandonado
- ticket-minimo
- ecommerce-nacional
avoid_for:
- produto-digital
- premium-luxo
- audiencia-internacional
event_tags:
- dia-do-frete-gratis
- cyber-monday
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
    reason: Native — claim FRETE GRÁTIS agressivo viola editorial
  - id: taboola_midarticle
    reason: Native — parece retail puro
  - id: yt_masthead
    reason: 16:9 — selo circular + produto + caixa não equilibram
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço pro selo grande
  - id: gdn_mobile_banner
    reason: 320x50 — caixa/pacote não cabem
  - id: fb_right_column
    reason: Low-res — texto do frete ilegível
template_color_defaults:
  BG_PRIMARY: '#1E40AF'
  BG_SECONDARY: '#3B82F6'
  ACCENT: '#A16207'
  BADGE_BG: '#EF4444'
  BADGE_TEXT: '#10B981'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL} placed next to or
  inside an open kraft-brown cardboard shipping box {ACCENT}, the box has visible
  tape and a small stylized shipping label on it, studio lighting with hard key light
  from top-left at 45 degrees, defined edges, soft drop shadow beneath at 45 degrees
  with 30% opacity blur
---

# Frete Grátis / Melhor Envio

Anúncio estático com selo gigante de FRETE GRÁTIS combinado com ícone de caixa/pacote e mapa do Brasil estilizado. Usar para remover a principal fricção de conversão em e-commerce nacional (frete caro), recuperar carrinho abandonado e destacar cobertura via Melhor Envio / Correios.

## Psicologia

- **Remoção de fricção percebida:** estudos Baymard mostram que "frete caro" é a #1 causa de abandono de carrinho — o selo "GRÁTIS" resolve a objeção antes do clique.
- **Percepção de valor gratuito:** o cérebro dá peso desproporcional a "de graça" (Dan Ariely) — desconto de R$ 15 no frete > R$ 15 no produto.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente azul confiança (#1E40AF → #3B82F6) ou amarelo energia (#FACC15)
- Selo FRETE GRÁTIS: círculo vermelho (#EF4444) ou verde sucesso (#10B981) com texto branco
- Ícone caixa/pacote: marrom kraft (#A16207) com detalhes pretos
- Texto principal: branco (#FFFFFF) ou preto antracite (#111111)
- Acento mapa Brasil: contorno branco ou verde-amarelo
- CTA: preto sólido com texto branco, ou amarelo com texto preto

**Tipografia:**
- "FRETE GRÁTIS": sans-serif ultra-bold condensada (Anton, Impact)
- Headline: Montserrat Black caixa alta
- Body/CTA: Inter SemiBold

**Iluminação do produto e caixa:** key light a 45° vinda do topo-esquerda, hard light para definir bordas da caixa de papelão. Specular sutil no produto. Drop shadow: ângulo 45°, blur 25px, preto 30% opacidade.

**Fundo:** gradiente suave com 5% noise granulado. Opcionalmente ícone do mapa do Brasil em baixa opacidade como backdrop.

**Saturação:** alta no selo e CTA, média no fundo, natural no produto.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top-right (canto superior): selo circular gigante "FRETE GRÁTIS" com rotação -10°
2. Produto hero centro-esquerda (35% da largura) dentro ou ao lado de caixa de papelão kraft entreaberta
3. Centro-direita: texto "PARA TODO O\nBRASIL" ou "ACIMA DE R$ {MIN_VALUE}" em tipografia ultra-bold
4. Ilustração flat do mapa do Brasil em baixa opacidade atrás (opcional)
5. Headline top-left bold
6. CTA base: "COMPRAR COM FRETE GRÁTIS"
7. Micro-texto: "Chega em {DELIVERY_DAYS} úteis via {CARRIER}"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px / bottom 250px
- Top (10-20%): Headline + selo circular flutuando top-right
- 20-55%: Produto hero + caixa kraft empilhados centralizados
- 55-78%: "FRETE GRÁTIS PARA TODO O BRASIL" dominante
- 78-90%: CTA full-width
- 90-100%: Micro-texto delivery

**16:9:** NÃO SUPORTADO. Selo circular + produto + caixa precisam de verticalidade/quadrado. Usar F123 (Free Shipping Threshold Banner) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Free Shipping / Frete Grátis ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: saturated gradient from {BG_PRIMARY} to {BG_SECONDARY} with 5% film grain texture, subtle outline illustration of the map of Brazil in very low opacity (10%) centered in the background
- Center-left (35% width): {HERO_SCENE}
- Top-right corner: massive circular badge in {BADGE_BG} (or {BADGE_TEXT}) with bold white uppercase text "FRETE GRÁTIS" stacked in two lines, rotated -10 degrees, thick white outline ring around the circle, circle occupies 28% of image width
- Center-right: massive text "PARA TODO O\nBRASIL" or "{FREE_SHIPPING_CONDITION}" in white ultra-bold condensed sans-serif (Anton / Impact style), stacked 2-3 lines, occupying 30% of image height, solid flat white
- Top-left: headline "{HEADLINE}" in bold white uppercase, Montserrat Black, max 2 lines
- Bottom center: {CTA_BG} rectangular CTA button with bold white text "{CTA_TEXT}" (e.g. COMPRAR COM FRETE GRÁTIS)
- Thin bottom strip: small yellow text "Chega em {DELIVERY_DAYS} úteis via {CARRIER}"

STYLE:
- Bold, energetic e-commerce aesthetic, high contrast, mobile-first
- All text elements use solid flat colors with correct spelling mandatory
- Only the product and cardboard box have photographic lighting — all UI elements are flat
- Cardboard box should look real and tactile, sparking tangible delivery feel
- Brazil map outline is decorative, not detailed
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. FRETE GRÁTIS circular badge
2. Product hero + cardboard box
3. Main "PARA TODO O BRASIL" text
4. Headline
5. CTA
6. Delivery microtext (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): headline + circular FRETE GRÁTIS badge floating top-right
- Middle-upper (20-55%): product hero + kraft cardboard box stacked/grouped, centered
- Middle-lower (55-78%): "FRETE GRÁTIS PARA TODO O BRASIL" dominant, centered
- Lower (78-90%): CTA button full-width black
- Bottom strip: delivery microtext in yellow

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"everyday"` |
| `FREE_SHIPPING_CONDITION` | sim | — | `"PARA TODO O BRASIL"` ou `"ACIMA DE R$ 99"` |
| `MIN_VALUE` | não | `"99"` | `"99"` / `"149"` |
| `HEADLINE` | sim | — | `"COMPRAR HOJE\nCHEGA AMANHÃ"` |
| `TONE` | sim | `"energetic"` | `"energetic"` / `"urgent"` / `"friendly"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `DELIVERY_DAYS` | sim | `"3-5 dias"` | `"3-5 dias"` / `"24h"` |
| `CARRIER` | sim | `"Melhor Envio"` | `"Melhor Envio"` / `"Correios PAC"` / `"Sedex"` |
| `BADGE_COLOR` | não | `"red"` | `"red"` / `"green"` |
| `CTA_TEXT` | não | `"COMPRAR COM FRETE GRÁTIS"` | `"QUERO COM FRETE GRÁTIS"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (frete grátis direto):**
```
FRETE GRÁTIS PARA TODO O BRASIL 📦

Você paga a creatina, a gente paga o envio.

✅ Creatina Douravita 300g
✅ Chega em 3-5 dias úteis via Melhor Envio
✅ R$ 89 à vista no PIX

Sem letra miúda, sem pegadinha de pedido mínimo.
```

**Primary Text — Variação B (remoção de fricção):**
```
A gente sabe que frete caro trava a compra.

Por isso, todo pedido da Douravita agora vai com FRETE GRÁTIS pra todo canto do Brasil. Sul, Norte, Nordeste, interior — todo mundo paga zero.

Aproveita e pega o seu agora.
```

**Primary Text — Variação C (urgência + frete):**
```
Frete grátis. Só até domingo.

Depois volta a cobrar R$ 18 de PAC.

Creatina Douravita 300g por R$ 89 + envio zerado.
```

**Título do anúncio (headline):**
- A: `Frete grátis pra todo o Brasil`
- B: `Creatina Douravita com envio grátis`
- C: `R$ 89 + frete zero até domingo`

## Variações A/B do Formato

1. **V1 — Mapa do Brasil Dominante:** troque o layout para o mapa do Brasil ocupando 60% central com pino flutuante "FRETE GRÁTIS". Reforça cobertura nacional — útil pra audiência de cidades pequenas.
2. **V2 — Selo Verde "ECONOMIZE R$ 18":** substitua "FRETE GRÁTIS" por "ECONOMIZE R$ 18" em verde. Torna o benefício mais concreto em dinheiro.
3. **V3 — Split Carrinho-Antes-Depois:** esquerda carrinho com frete R$ 18 riscado, direita carrinho com "FRETE: GRÁTIS" verde. Mostra a transformação no checkout.

## Compliance (BR)

- **CDC Art. 31:** se "frete grátis" tem restrição (pedido mínimo, regiões específicas, peso), isso precisa estar legível no material — não pode estar em letra ilegível.
- **Meta Ads:** claim "FRETE GRÁTIS" é aprovado estavelmente. Se usar "acima de R$ X", o valor precisa ser consistente no checkout.
- **PROCON:** "frete grátis nacional" que na prática não atende AM/PA/RR = caso clássico de propaganda enganosa. Se há exceção regional, declarar.
- **Produto saúde (Douravita):** claim no frete/entrega, nunca combinar com efeito terapêutico.

## Export Specs

- Formato: PNG (preferido) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F395-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Logo Melhor Envio / Correios (SVGs oficiais se contrato de parceria)
- Ícone de seta / ícone do botão CTA
- Logo da marca em miniatura
- Termos legais ("*válido para pedidos acima de R$ X, salvo regiões específicas")
- URL / short link
- Selos ANVISA / ABNT

## Erros Comuns

1. **Frete grátis com pedido mínimo oculto:** se "grátis acima de R$ 99" e o produto anunciado custa R$ 89, é bait. Sempre mostrar o preço total que bate a condição.
2. **Ignorar regiões sem cobertura:** prometer "todo o Brasil" quando na verdade só atende Sudeste-Sul gera reclamação de N/NE. Seja honesto.
3. **Selo gigante canibaliza produto:** se "FRETE GRÁTIS" vira o único elemento visto, o ad vira commodity de frete. Manter produto em 35% da largura no mínimo.
