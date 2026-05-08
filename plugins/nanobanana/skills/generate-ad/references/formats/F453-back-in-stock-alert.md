---
id: F453
template_version: 2.0
name: Back in Stock Alert
category: E-Commerce & DTC
subcategory: Retargeting & Recovery
industry: multi
ad_type: static
angles:
- retargeting
- escassez
- volta-do-estoque
- urgencia
funnel_stages:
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
- retargeting
- waitlist-recovery
- viral-product
avoid_for:
- cold-audience
- brand-awareness
- premium-luxo
- evergreen-product
event_tags:
- restock
- waitlist
- viral-sku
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
    reason: Native — alerta de estoque reprovado como retail
  - id: taboola_feed_square
    reason: Native — UI de restock fere tom editorial
  - id: taboola_midarticle
    reason: Native — urgência comercial não combina
  - id: yt_masthead
    reason: 16:9 — hero vertical do produto não encaixa em wide
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para tag + produto + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — idem
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — emoji/alerta ficam borrados
template_color_defaults:
  BG_PRIMARY: '#D1FAE5'
  BADGE_BG: '#10B981'
  BADGE_BG_2: '#F97316'
  BADGE_TEXT: '#FFFFFF'
  BG_PRIMARY_2: '#F97316'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, soft studio lighting
  with key light at 45 degrees top-left, subtle specular highlight, gentle drop shadow
  beneath (25px blur, 15% opacity), product appears celebrated / returning
---

# Back in Stock Alert

Anúncio estático que comunica "voltou ao estoque" para audiência que se cadastrou em waitlist ou demonstrou interesse. Produto hero com selo "DE VOLTA" em destaque + alerta de urgência (quantidade limitada). Usar para converter waitlist, ativar retargeting de stockout, criar tração de viralidade de SKU popular.

## Psicologia

- **Volta do desejado:** item que sumiu e voltou ganha percepção de valor (prova social implícita — "sumiu porque todo mundo quis").
- **Urgência racional:** restock limitado força decisão imediata — "se não compro agora, acaba de novo".

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde-fresh (#D1FAE5) ou branco com accent verde — comunica "bom, disponível"
- Cor de destaque tag "DE VOLTA": verde-sucesso (#10B981) sólido
- Texto principal: preto (#111827)
- Alerta de estoque: laranja-urgência (#F97316) ou amarelo (#FACC15)
- CTA: preto ou cor-marca com texto branco

**Tipografia:**
- Headline "DE VOLTA AO ESTOQUE": Montserrat Black caixa alta, kerning +10
- Produto: Inter SemiBold
- Preço: Inter Bold
- Alerta de escassez: Inter Bold caixa alta
- CTA: Inter Bold

**Iluminação do produto:** key light soft 45° top-left, fill 50%, **drop shadow otimista** (blur 25px, 15% opacidade) — iluminação "produto em destaque no PDP".

**Fundo:** solid color com **3% noise**; pode ter badge circular decorativo sutil atrás do produto simulando "spotlight" de disponibilidade.

**Saturação:** produto natural; tags e alertas em cor chapada vibrante para pop.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top-center ou top-left: tag retangular "DE VOLTA AO ESTOQUE" em verde com texto branco caixa alta
2. Produto hero centro-esquerda (42% largura), levemente iluminado como "hero"
3. À direita: nome do produto + preço destacado
4. Badge circular top-right: "{STOCK_COUNT}" (ex: "30 UNIDADES" ou "EDIÇÃO LIMITADA")
5. Alerta laranja retangular abaixo do preço: "antes esgote de novo"
6. CTA retangular base: "COMPRAR AGORA"
7. Micro-copy opcional: lista de espera mencionada ("+2.400 pessoas estavam esperando")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: Tag "DE VOLTA AO ESTOQUE" + headline curta
- 25-55%: Produto hero centralizado, maior
- 55-70%: Nome + preço + badge de estoque
- 70-82%: Alerta "antes esgote de novo"
- 82-92%: CTA full-width
- 92-98%: Micro-copy waitlist

**16:9:** NÃO SUPORTADO. Hierarquia vertical tag → produto → preço → alerta exige altura. Usar F455 (Dynamic Product Carousel) em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a "Back in Stock" retargeting ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with very subtle 3% grain and a large faint green circular spotlight glow behind the product area, no banding
- Top-center: rectangular {BADGE_BG} solid tag with white Montserrat Black uppercase text "DE VOLTA AO ESTOQUE", kerning wide, minor rotation -3 degrees
- Center-left (42% width): {HERO_SCENE}
- Right center vertical stack:
  * Product name "{PRODUCT_NAME}" in Inter SemiBold black, 2 lines max
  * Price "{CURRENCY_SYMBOL}{PRICE}" in Inter Bold black large 54pt
- Top-right corner: circular {BADGE_BG_2} badge with {BADGE_TEXT} bold text "{STOCK_COUNT}" (e.g. "APENAS 30 UNIDADES"), rotated -8 degrees
- Below price: rectangular {BG_PRIMARY_2} bar with white Inter Bold uppercase text "{URGENCY_LINE}" (e.g. "ANTES QUE ESGOTE DE NOVO")
- Bottom center: solid {CTA_BG} rectangular CTA button with white Inter Bold text "{CTA_TEXT}"
- Below CTA: small gray Inter Regular micro-copy "{WAITLIST_NOTE}" (e.g. "+2.400 pessoas estavam esperando")

STYLE:
- Optimistic retail-restock aesthetic, positive but urgent
- Mobile-first legibility, scroll-stopping
- All text and UI elements use solid flat colors with correct spelling mandatory
- Only the product has photographic lighting — all UI elements are flat vector
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. "DE VOLTA AO ESTOQUE" tag
2. Product hero
3. Price
4. Stock count badge
5. Urgency bar
6. CTA
7. Waitlist micro-copy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-25%): Green "DE VOLTA AO ESTOQUE" tag centered rotated slightly
- Middle-upper (25-55%): Product hero centered, enlarged
- Middle (55-70%): Product name + price + orange stock count badge
- Lower-middle (70-82%): Orange urgency bar full-width
- Lower (82-92%): Black CTA full-width
- Bottom (92-98%): Waitlist micro-copy

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/fashion/tech/beauty) |
| `PRODUCT_STYLE` | sim | — | `"premium-celebratory"` (premium-celebratory/playful/minimalist) |
| `PRICE` | sim | — | `"89"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` / `"€"` |
| `STOCK_COUNT` | sim | — | `"APENAS 30 UNIDADES"` / `"EDIÇÃO LIMITADA"` |
| `URGENCY_LINE` | sim | `"ANTES QUE ESGOTE DE NOVO"` | `"ÚLTIMA LEVA DO MÊS"` |
| `WAITLIST_NOTE` | não | — | `"+2.400 pessoas estavam esperando"` |
| `CTA_TEXT` | não | `"COMPRAR AGORA"` | `"GARANTIR O MEU"` |
| `TONE` | sim | `"optimistic-urgent"` | `"optimistic-urgent"` / `"celebratory"` / `"exclusive"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (anúncio direto + escassez):**
```
VOLTOU. ✅

A Creatina Douravita 300g voltou ao estoque — depois de esgotar em 4 dias na última leva.

Apenas 120 potes desta vez.
1.800 pessoas estavam na lista de espera.

R$ 89. Antes que esgote de novo.
```

**Primary Text — Variação B (sutil / status):**
```
Boas notícias: o pote preto voltou.

Creatina Douravita 300g — 99,9% de pureza Creapure®.
R$ 89 | 120 unidades disponíveis.

Pega enquanto tem.
```

**Primary Text — Variação C (curto):**
```
Creatina Douravita voltou.
R$ 89.
120 potes.

Toca pra pegar. 👆
```

**Título do anúncio (headline):**
- A: `Creatina Douravita voltou`
- B: `Restock: apenas 120 potes`
- C: `De volta ao estoque`

## Variações A/B do Formato

1. **V1 — Confetti / Celebratório:** adicione elementos de confete/brilho ao redor do produto para reforçar "momento de volta". Aumenta engajamento emocional, pode reduzir sensação de urgência.
2. **V2 — Bar Progress Bar:** substitua o badge circular por uma progress bar mostrando "85% vendido — 120 restantes". Mais data-driven, urgência visível e mensurável.
3. **V3 — Texto Foco Waitlist:** destaque "VOCÊ ESTAVA NA LISTA" em vez de "DE VOLTA". Mais pessoal para o segmento real de waitlist — combinar com audiência custom do Meta.

## Compliance (BR)

- **CDC:** se mencionar "X unidades" ou "X pessoas na lista", número tem que ser real ou defensável.
- **Meta Ads:** escassez extrema ("último do mundo") pode reprovar — manter declarações factuais e checáveis.
- **Retargeting/LGPD:** público de waitlist requer opt-in anterior + política de privacidade linkada.
- **Produto saúde (Douravita):** sem claim terapêutico — foco em disponibilidade, preço, pureza.

## Export Specs

- Formato: PNG (tags e badges com bordas nítidas) ou JPG 92%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F453-{produto-slug}-restock-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code
- Logo da marca em miniatura
- Termos legais ("*estoque sujeito a disponibilidade")
- URL curto
- Selos regulatórios (ANVISA, Creapure®)

## Erros Comuns

1. **"DE VOLTA" sem escassez numérica:** sem "X unidades" ou "X esperando", o formato perde a urgência e vira anúncio normal.
2. **Produto com iluminação agressiva:** vira price-drop. Aqui o tom é celebratório-limpo, não de liquidação.
3. **Audiência errada:** rodar em cold audience desperdiça — formato é retargeting puro ou waitlist.
