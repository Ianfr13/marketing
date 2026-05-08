---
id: F406
template_version: 2.0
name: Boleto Fatura / Pagamento Facilitado
category: Brasil & LATAM
subcategory: Facilidade de Pagamento
industry: multi
ad_type: static
angles:
- pagamento-facilitado
- remocao-friccao
- inclusao-financeira
- confianca-transacional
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
- audiencia-sem-cartao
- boleto-pix-retargeting
avoid_for:
- premium-luxo-internacional
- b2b-enterprise
- audiencia-só-cartão
event_tags:
- black-friday
- dia-do-consumidor
- liquida-janeiro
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
    reason: Native — grid de meios de pagamento viola editorial
  - id: taboola_feed_square
    reason: Native — logos de pagamento reprovados
  - id: taboola_midarticle
    reason: Native feel incompatível
  - id: yt_masthead
    reason: 16:9 — ícones de pagamento ficam minúsculos
  - id: gdn_leaderboard
    reason: 728x90 — grid de 5-6 formas não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — insuficiente
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — ícones ilegíveis
template_color_defaults:
  BG_PRIMARY: '#FFFFFF'
  BG_SECONDARY: '#F4F6F8'
  TEXT_PRIMARY: '#0A2540'
  BADGE_BG: '#32BCAD'
  BADGE_TEXT: '#FFFFFF'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, isolated on white,
  soft neutral key light from top-left at 45 degrees (5500K neutral), subtle specular
  highlight, drop shadow at 45 degrees angle 20px soft blur 25% opacity, product centered
  horizontally
---

# Boleto Fatura / Pagamento Facilitado

Estático que destaca múltiplas formas de pagamento brasileiras — boleto, Pix, cartão parcelado, crediário — como grid visual de logos. Remove fricção pré-compra mostrando "você tem como pagar". Usar em MOFU/BOFU para públicos que abandonaram carrinho por falta de opção de pagamento.

## Psicologia

- **Remoção de fricção pré-compra:** em pesquisa de e-commerce BR, 41% dos abandonos de carrinho citam "forma de pagamento" — mostrar opções visíveis elimina essa objeção antes do clique.
- **Confiança transacional:** ver logos de Pix/Visa/Master/Boleto na imagem ativa sensação de "é loja séria, estruturada" — reduz percepção de risco em marca desconhecida.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco puro (#FFFFFF) ou cinza-confiança (#F4F6F8)
- Texto principal: azul-trust (#0A2540)
- Destaque/headline: vermelho (#E63946) ou verde-Pix (#32BCAD)
- CTA: preto sólido (#0A0A0A) com texto branco
- Ícones de pagamento: em cores originais de marca (manter fidelidade aos logos)

**Tipografia:**
- Headline: sans-serif moderna limpa (Inter Bold, SF Pro) — tom bancário confiável
- Body: Inter Regular
- Preço em destaque: Inter Black
- CTA: Inter SemiBold

**Iluminação do produto:** key light 45° top-left, luz soft neutra (5500K) tipo catálogo de banco/e-commerce. Specular sutil. Drop shadow 45°, blur 20px, preto 25%. Produto em isolado/flat-lay limpo.

**Fundo:** branco clean com leve sombra/grid sutil (cartão pattern 2%). Opcional: leve gradiente radial branco→#F4F6F8 para destacar centro.

**Saturação:** baixa, tom de página de checkout — sinaliza "aqui é seguro comprar".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Produto hero top-center (30% altura), isolado sobre branco
2. Headline centro: "PAGUE COMO QUISER" ou "SEU JEITO DE PAGAR"
3. Grid horizontal de ícones de pagamento (5-6 logos): Pix, Boleto, Visa, Master, Elo, AmEx — dispostos em linha com espaçamento igual
4. Abaixo do grid: destaque do Pix ("5% OFF no Pix") em faixa verde #32BCAD
5. Parcelamento texto secundário ("ou em até 12x")
6. CTA preto retangular na base
7. Microcopy de segurança ("Site 100% seguro")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-20%: Headline "PAGUE COMO QUISER"
- 20-48%: Produto hero centralizado
- 48-70%: Grid vertical/empilhado de ícones de pagamento (2 linhas de 3)
- 70-80%: destaque Pix + parcelamento
- 80-90%: CTA full-width preto
- 90-100%: microcopy segurança

**16:9:** NÃO SUPORTADO. Grid de ícones em wide fica microscópico. Redirecionar para F121 ou formato horizontal dedicado a banners.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a payment-options ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} highlighting multiple Brazilian payment methods.

COMPOSITION (horizontal layout):
- Background: clean {BG_PRIMARY} with very subtle 2% grid pattern or soft radial gradient toward {BG_SECONDARY} edges, no noise
- Top-center (30% height): {HERO_SCENE}
- Middle (35-45% height zone): large headline "{HEADLINE}" in trust-{TEXT_PRIMARY} sans-serif bold (Inter Bold), centered, banking-clean feel
- Below headline: horizontal grid of 5-6 payment method icons spaced evenly, each inside a subtle rounded-rectangle card: Pix logo green/teal, Boleto bar-code icon black, Visa blue, Mastercard red+yellow, Elo multi-color, American Express blue — each at actual brand color fidelity
- Below grid: {BADGE_BG} horizontal pill badge with {BADGE_TEXT} bold text "{PIX_DISCOUNT_TEXT}" (e.g. "5% OFF NO PIX")
- Just below: smaller text "ou em até {MAX_INSTALLMENTS}x no cartão" in dark gray Inter Regular
- Bottom: solid {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}"
- Bottom micro-text: "{SECURITY_NOTE}" (e.g. "Compra 100% segura · SSL") in dark gray Inter Regular

STYLE:
- Clean, trust-forward, e-commerce checkout aesthetic — banking-level trustworthiness
- Payment icons keep original brand colors (Pix teal, Visa blue, Master red+yellow)
- All headline/body text solid flat colors with correct spelling mandatory
- Only hero product has photographic lighting — everything else flat and clean
- Professional catalog feel, no stock-photo chaos
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Headline
3. Payment-method icon grid
4. Pix discount pill
5. Installment text
6. CTA
7. Security micro-text

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-20%): centered headline "{HEADLINE}"
- Middle-upper (20-48%): product hero centered isolated on white
- Middle-lower (48-70%): payment icons in 2 rows of 3 rounded cards, brand-color fidelity
- Lower (70-80%): green Pix discount pill + installment text
- CTA (80-90%): full-width black CTA button
- Bottom (90-100%): security note

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, 300g supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"clean-trust"` (clean-trust/premium/minimal) |
| `HEADLINE` | sim | — | `"PAGUE COMO QUISER"` |
| `PIX_DISCOUNT_TEXT` | sim | — | `"5% OFF NO PIX"` |
| `MAX_INSTALLMENTS` | sim | `"12"` | `"12"` / `"10"` / `"6"` |
| `SECURITY_NOTE` | sim | `"Compra 100% segura · SSL"` | `"Site seguro · SSL"` |
| `PAYMENT_METHODS` | sim | `["Pix","Boleto","Visa","Master","Elo","Amex"]` | `["Pix","Boleto","Visa","Master"]` |
| `TONE` | sim | `"confianca-direta"` | `"confianca-direta"` / `"neutro"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"COMPRAR AGORA"` | `"FINALIZAR COMPRA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BG_COLOR_OVERRIDE` | não | `"#FFFFFF"` | `"#F4F6F8"` (cinza-trust) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (remoção de fricção):**
```
Pix, boleto, cartão em 12x ou crediário — do seu jeito.

Creatina Douravita 300g pela forma de pagamento que cabe no seu mês.
Pix tem 5% OFF. Boleto vence em 3 dias.
```

**Primary Text — Variação B (confiança):**
```
Site seguro, SSL, dados criptografados.
Pix, boleto, cartão em 12x, crediário.

Creatina Douravita 300g — sua compra protegida. Pote de 90 dias.
```

**Primary Text — Variação C (Pix-first):**
```
5% OFF no Pix. Cai na sua conta em segundos.

Creatina Douravita 300g — aproveite o desconto enquanto está vigente.
```

**Título do anúncio (headline):**
- A: `Pix, boleto ou cartão em 12x`
- B: `Pague como quiser`
- C: `5% OFF no Pix`

## Variações A/B do Formato

1. **V1 — Pix Hero:** Pix ganha destaque único gigante no centro (elimina grid), com "+5% OFF" enorme. Remove opções múltiplas e foca no método de maior conversão.
2. **V2 — Comparativo à Vista vs Parcelado:** split vertical — lado esquerdo preço à vista com Pix, lado direito parcelado 12x. Ajuda cliente a escolher.
3. **V3 — Boleto Nostalgia:** fundo simulando papel de boleto bancário real (código de barras, vencimento) como elemento gráfico — apela para audiência 45+ que confia em boleto físico.

## Compliance (BR)

- **CDC Art. 52 + BCB:** informar CET em parcelamento; "sem juros" requer CET = 0 real. "12x no cartão" implica juros se CET > 0.
- **Meta Ads:** logos de terceiros (Visa, Master, Pix) podem ser usados para comunicar forma de pagamento, não para claim de endosso. Não alterar cor/forma dos logos.
- **Produto saúde (Douravita):** ANVISA neutro — formato foca em pagamento, não em efeito do produto.
- **LGPD:** mencionar "dados seguros / SSL" só se tiver certificado real ativo.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F406-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva (modelo frequentemente distorce logos):
- Logos de Pix/Visa/Master/Elo/Amex/Boleto em alta fidelidade (SVG oficial)
- Logo da marca
- Selos regulatórios (ANVISA, ABNT)
- QR code
- URL/short link
- Seta/ícone de CTA
- Termos legais sobre CET e parcelamento

## Erros Comuns

1. **Logos distorcidos:** Nano Banana tende a quase-acertar cores/formas de logos bancários — sempre substituir por SVG oficial em pós.
2. **Grid confuso:** mais de 7 formas de pagamento cria ruído; manter 5-6 e priorizar Pix + cartão + boleto.
3. **"Sem juros" escondendo juros:** se CET > 0, texto tem que mostrar "parcelado com juros" legível. Procon multa.
