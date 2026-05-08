---
id: F138
template_version: 2.0
name: Cross-Sell / Complementary Product
category: E-Commerce & DTC
subcategory: Aumento de Ticket
industry: multi
ad_type: static
angles:
- cross-sell
- upsell
- bundle
- complementar
- ticket-medio
funnel_stages:
- bofu
funnel_stage_primary: bofu
audience_temp:
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- aumento-ticket-medio
- retargeting-compradores
- post-purchase
- bundle-sales
avoid_for:
- cold-audience
- tofu
- brand-awareness
event_tags:
- post-purchase-windows
- black-friday
- kit-seasons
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — bundle com preco violates editorial policy
  - id: taboola_feed_square
    reason: Native — CTA de upsell e reprovado como native
  - id: taboola_midarticle
    reason: Native — combo de produtos parece promo retail
  - id: yt_masthead
    reason: 16:9 — dois produtos em wide perdem hierarquia
  - id: gdn_leaderboard
    reason: 728x90 — sem espaco para dois produtos + preco
  - id: gdn_mobile_banner
    reason: 320x50 — impossivel
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — detalhes dos produtos somem
template_color_defaults:
  BG_PRIMARY: '#EEF2FF'
  BG_SECONDARY: '#FFFFFF'
  TEXT_PRIMARY: '#1E3A8A'
  TEXT_MUTED: '#6B7280'
  ACCENT: '#F97316'
  TEXT_MUTED_2: '#FDE68A'
  BADGE_BG: '#84CC16'
  BADGE_TEXT: '#FFFFFF'
  CTA_BG: '#1E3A8A'
  CTA_TEXT: '#FFFFFF'
---

# Cross-Sell / Complementary Product

Anuncio estatico que apresenta o produto principal com um complementar ao lado e uma economia ao comprar os dois juntos. Usar para retargeting de compradores recentes, bundle sazonal ou empurrar ticket medio em audiencias quentes.

## Psicologia

- **Efeito kit (bundle bias):** dois produtos com desconto agregado parecem mais valiosos que a soma das partes — o cerebro percebe "economia" mesmo sem calcular.
- **Complementaridade funcional:** quando os produtos se reforcam no uso (creatina + whey, ou lapis + caderno), a associacao visual dispara o "por que nao levar os dois?".

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente suave azul-claro (#EEF2FF → #FFFFFF) ou creme quente (#FDFCF8)
- Headings: azul escuro (#1E3A8A) ou preto suave (#1F2937)
- Linha do sinal "+": laranja vibrante (#F97316) ou roxo energetico (#7C3AED)
- Preco cheio: cinza riscado (#9CA3AF)
- Preco kit: preto bold (#000000) com destaque amarelo (#FDE68A) atras
- Badge economia: verde limao (#84CC16) ou vermelho (#EF4444)
- CTA: azul escuro (#1E3A8A) com texto branco

**Tipografia:**
- Headline: Montserrat Bold 36pt caixa alta
- "+" e "=": Montserrat Black 80pt
- Precos: Montserrat Black 42pt
- Badge economia: Montserrat Bold 24pt
- CTA: Montserrat Bold 22pt

**Iluminacao dos produtos:** key light soft a 45° topo-esquerda, luz difusa catalogo, shadows uniformes em ambos produtos. Drop shadow: angulo 45°, blur 18px, opacidade 22%.

**Fundo:** gradiente solid-color com 3% noise. Linha/simbolo "+" centralizado pode ter glow sutil laranja 8% de blur.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline topo (max 7 palavras): "{HEADLINE_BUNDLE}"
2. Produto A esquerda (35% largura) com preco individual abaixo
3. Simbolo "+" grande no centro, laranja, rotacao -5°
4. Produto B direita (35% largura) com preco individual abaixo
5. Simbolo "=" abaixo do centro, menor
6. Caixa de preco kit no rodape-centro: preco individual somado riscado + preco kit em destaque + badge "VOCE ECONOMIZA R$X"
7. CTA retangular base: "{CTA_TEXT}"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: Headline
- 10-35%: Produto A centralizado + preco individual
- 35-40%: simbolo "+" grande
- 40-65%: Produto B centralizado + preco individual
- 65-90%: bloco preco kit + badge economia
- 90-100%: CTA full-width

**16:9:** NAO SUPORTADO. Formato vertical de dois produtos empilhados nao funciona em wide sem perder densidade informativa. Para wide, usar F141 (Bundle Banner Horizontal).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-conversion Cross-Sell Bundle Card ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_A_NAME} plus {PRODUCT_B_NAME}.

COMPOSITION (horizontal layout):
- Background: soft gradient from {BG_PRIMARY} to {BG_SECONDARY}, with subtle 3% grain, no banding
- Top 12%: Headline "{HEADLINE_BUNDLE}" centered in Montserrat Bold uppercase, {TEXT_PRIMARY}, maximum 7 words
- Left 35% area: hero shot of {PRODUCT_A_HERO_VISUAL}, studio key light from top-left at 45 degrees, drop shadow at 45 degrees 22% opacity 18px blur
- Below left product: individual price "{CURRENCY_SYMBOL}{PRICE_A}" in {TEXT_MUTED}, Montserrat SemiBold 26pt
- Central area: large orange "+" symbol in Montserrat Black 80pt {ACCENT}, rotated -5 degrees, subtle warm glow
- Right 35% area: hero shot of {PRODUCT_B_HERO_VISUAL}, identical lighting treatment to product A
- Below right product: individual price "{CURRENCY_SYMBOL}{PRICE_B}" same style
- Middle-low: smaller "=" symbol in dark gray
- Bottom area: combined price block on soft white card with rounded corners, showing struck-through "{CURRENCY_SYMBOL}{SUM_INDIVIDUAL}" and below it the kit price "{CURRENCY_SYMBOL}{BUNDLE_PRICE}" in Montserrat Black 42pt black with {TEXT_MUTED_2} highlight rectangle behind
- Savings badge next to bundle price: {BADGE_BG} pill with {BADGE_TEXT} text "VOCE ECONOMIZA {CURRENCY_SYMBOL}{SAVINGS}"
- Bottom 10%: {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}"

STYLE:
- Clean commercial design, high contrast for mobile thumbnail
- Both product photos have identical lighting treatment for visual balance
- Flat UI elements with solid colors, only products are photographic
- All text with correct spelling mandatory
- No stock photo feel, editorial polish
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Two products with plus sign
2. Bundle price with savings badge
3. Individual prices
4. Headline
5. CTA

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 10%: Headline centered
- 10-35%: Product A centered with individual price below
- 35-42%: large orange "+" symbol centered, rotated -5 degrees
- 42-65%: Product B centered with individual price below
- 65-90%: bundle price card with struck-through sum, bundle price in yellow highlight, green savings badge
- 90-100%: full-width CTA

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_A_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_A_HERO_VISUAL` | sim | — | `"matte-black jar, 300g creatine"` |
| `PRICE_A` | sim | — | `"89"` |
| `PRODUCT_B_NAME` | sim | — | `"Multivitaminico Douravita"` |
| `PRODUCT_B_HERO_VISUAL` | sim | — | `"white glass bottle, 60 capsules"` |
| `PRICE_B` | sim | — | `"69"` |
| `SUM_INDIVIDUAL` | sim | — | `"158"` |
| `BUNDLE_PRICE` | sim | — | `"129"` |
| `SAVINGS` | sim | — | `"29"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `HEADLINE_BUNDLE` | sim | — | `"LEVE OS DOIS E ECONOMIZE"` |
| `CTA_TEXT` | sim | `"GARANTIR O KIT"` | `"COMPRAR KIT"` / `"LEVAR OS DOIS"` |
| `TONE` | sim | `"commercial-warm"` | `"commercial-warm"` / `"premium"` / `"friendly"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (complementaridade):**
```
Creatina da energia pro treino. Multivitaminico sustenta a rotina inteira.

Juntos fazem mais do que sozinhos — e saem R$29 mais baratos no kit.

R$129 os dois, com frete gratis.
```

**Primary Text — Variação B (racional):**
```
R$89 + R$69 = R$158.

No kit: R$129. Economia de R$29.

Porque creatina e multivitaminico trabalham melhor juntos — e a gente passa o desconto pra voce.
```

**Primary Text — Variação C (direta):**
```
Comprar separado: R$158.
Comprar junto: R$129.

A matematica e simples. O beneficio tambem.

Kit Douravita — dois suplementos, um preco.
```

**Título do anuncio (headline):**
- A: `Kit com R$29 off`
- B: `Leva os dois por R$129`
- C: `Economize comprando junto`

## Variações A/B do Formato

1. **V1 — Vertical Stack Premium:** produtos empilhados verticalmente em vez de lado-a-lado, fundo preto, dourado nos precos. Percepcao luxury kit, melhor para audiencias premium.
2. **V2 — Fotomontagem Casal:** produtos em uso real (bancada de cozinha, kit de treino) em vez de studio shot. Mais emocional, funciona melhor cold audience.
3. **V3 — Triple Bundle:** adicionar produto C (terceiro complemento) com "+" a mais. Aumenta ticket medio ~40% mas CTR cai 15%, usar com lista quente.

## Compliance (BR)

- **CDC Art. 37:** preco "de/por" no bundle deve refletir valores realmente praticados. Inflacionar preco individual para maquiar "economia" e pratica ilegal.
- **Meta Ads:** aprovacao estavel se economia < 50%. Descontos agressivos (>60%) podem disparar revisao manual.
- **Produto saude (Douravita):** bundle nao pode prometer efeitos combinados ("creatina + multi = mais energia"). Manter copy focada em preco/conveniencia, nao em resultado funcional terapeutico.

## Export Specs

- Formato: PNG (preferido para nitidez dos precos) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso max: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F138-{produto-a-slug}-plus-{produto-b-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo nao deve tentar gerar estes elementos — adicionar em overlay via Figma:
- Seta/icone do botao CTA
- Logo da marca em miniatura no rodape
- Disclaimer legal ("*valores referenciais")
- URL / short link
- QR code
- Selos regulatorios

## Erros Comuns

1. **Produtos nao complementares:** juntar creatina + shampoo quebra a logica de bundle. Complementaridade precisa ser obvia (mesmo uso, mesma rotina, mesmo momento).
2. **Economia < R$20:** desconto muito baixo nao justifica a friccao adicional da decisao dupla. Minimo 15% ou R$25 absoluto.
3. **Dois produtos com iluminacoes diferentes:** se produto A parece studio e B parece iphone foto, quebra a percepcao de kit coeso. Sempre mesmo tratamento fotografico.
