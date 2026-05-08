---
id: F126
template_version: 2.0
name: Payment Trust Badge Card
category: E-Commerce & DTC
subcategory: Trust & Conversion
industry: multi
ad_type: static
angles:
- confianca
- reducao-friccao
- payment-proof
- security
- bofu-conversion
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
- retargeting
- reducao-friccao
- first-purchase
avoid_for:
- tofu
- brand-awareness
- cold-audience
event_tags:
- launch
- retargeting-push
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
    reason: Native — logos de bandeiras de cartão viola editorial
  - id: taboola_feed_square
    reason: Native — hierarquia de confiança parece retail
  - id: taboola_midarticle
    reason: Native — badges de pagamento fora do contexto editorial
  - id: yt_masthead
    reason: 16:9 — logos de pagamento ficam pequenos demais em banner horizontal
  - id: gdn_leaderboard
    reason: 728x90 — sem altura para stack de badges + produto
  - id: gdn_mobile_banner
    reason: 320x50 — badges ilegíveis
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop — ícones de bandeira perdem definição
template_color_defaults:
  BG_PRIMARY: '#FAFAFA'
  BG_SECONDARY: '#0F3460'
  BG_SECONDARY_2: '#16213E'
  BG_PRIMARY_2: '#0A0A0A'
  BORDER: '#E5E7EB'
  BORDER_2: '#32BCAD'
  BADGE_BG: '#10B981'
  BADGE_TEXT: '#FFFFFF'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, clean e-commerce
  lighting with soft key light from top-left at 45 degrees, subtle drop shadow beneath
  at 45 degrees 22% opacity 18px blur
---

# Payment Trust Badge Card

Anúncio estático que posiciona o produto ao lado de um painel de selos de pagamento (Pix, Visa, Mastercard, Elo, AmEx, Mercado Pago, Google Pay, Apple Pay) + selos de segurança (SSL, "Site 100% Seguro", "Compra Protegida"). Reduz fricção no BOFU mostrando que a loja aceita tudo e é confiável.

## Psicologia

- **Redução de fricção percebida:** exibir múltiplas formas de pagamento aceitas elimina a dúvida "será que aceita meu cartão?" antes do clique.
- **Prova institucional por logo:** logos de bancos e bandeiras conhecidas transferem credibilidade — o cérebro faz "halo effect" do Visa/Mastercard para a loja.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: branco off-white (#FAFAFA) ou azul institucional (#0F3460 → #16213E gradient)
- Bloco de badges: branco puro (#FFFFFF) com borda sutil cinza (#E5E7EB)
- Selo "100% Seguro": verde (#10B981) com cadeado
- Selo PIX: teal Bacen (#32BCAD) + logo oficial
- Texto headline: preto (#0A0A0A) sobre claro / branco sobre escuro
- CTA: azul confiança (#2563EB) ou verde (#10B981) com texto branco
- Destaques: amarelo sutil (#FEF3C7) como fita adesiva

**Tipografia:**
- Headline: Montserrat Bold caixa alta, 36-44pt
- Sub-headline ("Pague como quiser"): Inter SemiBold, 22-26pt
- Micro-copy dos badges: Inter Medium, 14-16pt
- CTA: Montserrat Bold caixa alta, 22-26pt

**Iluminação do produto:** key light suave a 45° do topo-esquerda, luz **soft** para acabamento limpo e-commerce. Specular sutil. Drop shadow sob o produto: ângulo 45°, blur 18px, preto 22% opacidade.

**Fundo:** cor chapada ou gradiente sutil com **3% noise**. Badges de pagamento em caixas retangulares com leve sombra para parecerem "cartões colados".

**Saturação:** logos de pagamento mantêm cores oficiais (Visa azul, Mastercard vermelho/amarelo, Pix teal) — respeitar brand guidelines de cada bandeira.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline top-center em 1-2 linhas (max 6 palavras): "PAGUE COMO VOCÊ QUISER"
2. Produto hero à esquerda (35% da largura), com leve inclinação
3. À direita: grid 3x2 ou 4x2 de badges de pagamento (Pix, Visa, Mastercard, Elo, AmEx, Mercado Pago)
4. Abaixo do grid: faixa verde com cadeado "100% COMPRA SEGURA — SSL CRIPTOGRAFADO"
5. Sub-headline entre headline e produto: "Parcele em até 12x sem juros"
6. CTA retangular na base: "COMPRAR COM SEGURANÇA"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px (profile bar) e bottom 250px (nav/swipe)
- Top 10-20%: Headline bold uppercase centralizada
- 20-45%: Produto hero centralizado, maior que em 4:5
- 45-70%: Grid de badges 3x2 centralizado (ou 2x3 se preferir mais vertical)
- 70-82%: Faixa verde selo de segurança "100% COMPRA SEGURA"
- 82-92%: CTA full-width azul/verde
- 92-100%: Micro-selo opcional (Reclame Aqui, SSL cert — ok perder fora da safe zone)

**16:9:** NÃO SUPORTADO. Layout wide espreme os badges em linha única, perdendo o efeito "muro de confiança". Usar formatos institucionais horizontais específicos para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean Payment Trust Badge Card ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with 3% subtle noise texture, or institutional blue gradient from {BG_SECONDARY} to {BG_SECONDARY_2} (choose based on {STYLE_VARIANT})
- Top center: bold uppercase headline "{HEADLINE}" in {BG_PRIMARY_2} (or white if dark background), Montserrat Bold style, 2 lines maximum
- Just below headline: sub-headline "{SUBHEADLINE}" in Inter SemiBold, medium gray, centered
- Left side (35% width): {HERO_SCENE}
- Right side: 3x2 or 4x2 grid of rectangular payment badges, each a white card with subtle 1px gray border {BORDER} and soft shadow, containing the official brand logo of: Pix ({BORDER_2}), Visa, Mastercard, Elo, American Express, Mercado Pago
- Below the badge grid: horizontal green banner {BADGE_BG} with {BADGE_TEXT} bold text "100% COMPRA SEGURA — SSL CRIPTOGRAFADO" and a small white padlock icon on the left
- Bottom center: rounded rectangle CTA button in {CTA_COLOR} with white uppercase bold text "{CTA_TEXT}", clean typography only
- Optional small trust badge bottom corner: "{TRUST_MICRO}" in tiny gray text (e.g., "Site protegido pela Cloudflare" or "Reclame Aqui selo Ótimo")

STYLE:
- Clean institutional e-commerce design, high legibility, trustworthy
- All typography uses solid flat colors with correct spelling mandatory
- Only the hero product has photographic lighting — payment badges and UI elements stay flat and crisp
- Each payment badge must match its official brand colors
- Commercial photography polish, editorial quality
- Scroll-stopping: readable at Instagram thumbnail size (~200px tall)
- Clear visual hierarchy: headline → product → payment options → security banner → CTA
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Product hero
3. Payment badge grid (minimum 4 badges visible)
4. Security banner
5. CTA button
6. Sub-headline
7. Trust micro-badge (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): Headline "{HEADLINE}" centered, bold uppercase
- Middle-upper (20-45%): Product hero centered and enlarged
- Middle (45-70%): 3x2 grid of payment badges centered, white cards with official logos
- Middle-lower (70-82%): Green full-width horizontal banner "100% COMPRA SEGURA" with padlock icon
- Lower (82-92%): CTA full-width {CTA_COLOR} with white bold text
- Bottom (92-100%): Small trust micro-badge

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label reading DOURAVITA CREATINA 300g, premium supplement aesthetic"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"clean-commerce"` | `"clean-commerce"` / `"premium"` / `"institutional"` |
| `STYLE_VARIANT` | sim | `"light"` | `"light"` (fundo branco) / `"dark"` (azul institucional) |
| `HEADLINE` | sim | — | `"PAGUE COMO\nVOCÊ QUISER"` |
| `SUBHEADLINE` | sim | — | `"Parcele em até 12x sem juros"` |
| `CTA_TEXT` | não | `"COMPRAR COM SEGURANÇA"` | `"FINALIZAR COMPRA"` / `"GARANTIR"` |
| `CTA_COLOR` | não | `"#2563EB"` | `"#2563EB"` (azul) / `"#10B981"` (verde) |
| `TRUST_MICRO` | não | `"Reclame Aqui — Selo Ótimo"` | `"Site certificado SSL"` |
| `TONE` | sim | `"trustworthy"` | `"trustworthy"` / `"institutional"` / `"friendly"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (redução de fricção):**
```
Pix, cartão, boleto, Mercado Pago — a gente aceita tudo. 💳

Creatina Douravita com:
✅ Até 12x sem juros
✅ Frete grátis acima de R$ 99
✅ Garantia de 7 dias
✅ Site 100% seguro (SSL)

Sem desculpa pra deixar pra depois.
```

**Primary Text — Variação B (institucional / confiança):**
```
Mais de 50.000 pedidos entregues. Zero reclamação de pagamento.

A Douravita aceita todas as formas de pagamento, parcela em até 12x sem juros e tem selo Ótimo no Reclame Aqui.

Quando for comprar, você vai sentir a diferença.
```

**Primary Text — Variação C (direto):**
```
Você escolhe como pagar.

Pix com 5% OFF, cartão em 12x, boleto, Mercado Pago. Tudo com site certificado e garantia.

Bora?
```

**Título do anúncio (headline):**
- A: `Pague como você quiser`
- B: `12x sem juros no cartão`
- C: `Compra 100% segura`

## Variações A/B do Formato

1. **V1 — Dark Institucional:** fundo azul institucional #0F3460 com badges brancos e selo verde destacado. Percebido como "banco/e-commerce enterprise" — use para ticket alto (>R$ 300).
2. **V2 — Pix em Destaque Solo:** remova grid de cartões e faça um badge Pix gigante central com "5% OFF NO PIX" em destaque. Converte melhor em audiência mobile-first.
3. **V3 — Timeline de Garantias:** substitua grid de pagamento por stack vertical de garantias ("7 dias p/ devolver", "Compra segura", "Parcelamento", "Frete grátis") com ícones. Mais completo mas menos focado em pagamento.

## Compliance (BR)

- **CDC + Art. 37:** só exibir bandeiras efetivamente aceitas no checkout. Incluir Visa sem aceitar Visa = propaganda enganosa.
- **Meta Ads:** logos de bandeiras (Visa, Mastercard, etc.) devem ser usados respeitando brand guidelines das marcas — evitar distorção de cor/formato.
- **LGPD:** selos como "Reclame Aqui" só podem ser usados com certificação válida e ativa. "SSL" só se o site realmente tiver certificado HTTPS.
- **Produto saúde (Douravita):** este formato é neutro em relação à saúde — sem risco ANVISA direto, mas evitar overlay de claims terapêuticos.

## Export Specs

- Formato: PNG (preferido, logos nítidos) ou JPG 90% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F126-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logos oficiais em SVG (Pix, Visa, Mastercard, Elo, AmEx, Mercado Pago) — sempre use assets oficiais, nunca geração por IA
- Seta/ícone dentro do botão CTA
- QR code do site/checkout
- Logo da marca em miniatura (rodapé)
- Termos legais em fonte pequena ("*condições em nosso site")
- URL / short link
- Selos regulatórios (ANVISA, ABNT, Reclame Aqui)

## Erros Comuns

1. **Logos de bandeira mal renderizados:** IA gera Visa/Mastercard com cores ou layout errado em 70% das tentativas. Sempre substituir por SVG oficial em pós-processamento.
2. **Grid muito poluído:** mais de 8 badges confunde mais do que tranquiliza. Máximo 6-8 formas de pagamento visíveis, priorizando Pix + 3 cartões principais + 1-2 wallets.
3. **Falta de hierarquia visual:** se os badges competem em tamanho com o produto, o olho não sabe onde pousar. Produto deve ser o elemento dominante; badges são suporte.
