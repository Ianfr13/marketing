---
id: F123
template_version: 2.0
name: Free Shipping Threshold Banner
category: E-Commerce & DTC
subcategory: Promo & Incentive
industry: multi
ad_type: static
angles:
- incentivo
- conversao
- threshold
- aov-booster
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
- aov-booster
- retargeting-carrinho
- cross-sell
avoid_for:
- premium-luxo
- b2b-enterprise
- cold-audience
event_tags:
- black-friday
- cyber-monday
- launch
- seasonal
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
    reason: Native — barra de progresso de carrinho parece retail, reprovado em editorial
  - id: taboola_feed_square
    reason: Native — CTA forte viola diretrizes editoriais
  - id: taboola_midarticle
    reason: Native — hierarquia de preço/frete fora do contexto editorial
  - id: yt_masthead
    reason: Formato 16:9 — barra horizontal achata o produto, sem espaço vertical
  - id: gdn_leaderboard
    reason: 728x90 — sem altura para barra de progresso + produto
  - id: gdn_mobile_banner
    reason: 320x50 — texto do threshold ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop — produto e valor de threshold perdem definição
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  TEXT_PRIMARY: '#1A1A2E'
  ACCENT: '#1A1A2E'
  BG_PRIMARY_2: '#E5E7EB'
  BG_SECONDARY: '#10B981'
  BG_PRIMARY_3: '#4B5563'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, clean e-commerce
  lighting with soft key light from top-left at 45 degrees, subtle drop shadow beneath
  at 45 degrees with 20% opacity 16px blur, product positioned on an invisible flat
  surface
---

# Free Shipping Threshold Banner

Anúncio estático que comunica frete grátis a partir de um valor mínimo de compra, usando barra de progresso visual e a ilusão de "carrinho quase lá" para aumentar o ticket médio. Ideal para retargeting de carrinho abandonado, campanhas de AOV e cross-sell de produtos complementares.

## Psicologia

- **Aversão à perda + efeito dotação:** o cliente vê o benefício como "já meu" e preenche o gap para não perdê-lo.
- **Goal gradient:** a barra de progresso acelera a decisão conforme se aproxima do objetivo — quanto mais cheia, maior a motivação.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: branco off-white (#F8F9FA) ou azul noite (#1A1A2E) em versão dark
- Barra de progresso preenchida: verde sucesso (#10B981) ou azul confiança (#2563EB)
- Barra de progresso vazia: cinza claro (#E5E7EB)
- Ícone caixa/caminhão: preto sólido (#0A0A0A) ou azul #1A1A2E
- CTA: vermelho/coral (#E94560) com texto branco
- Texto headline: #1A1A2E sobre fundo claro / branco #FFFFFF sobre dark

**Tipografia:**
- Headline principal: Montserrat Bold, caixa alta, 36-48pt
- Valor do threshold ("R$ 99"): sans-serif ultra-bold (Montserrat Black) — segundo maior elemento
- Micro-copy de progresso ("faltam R$ 23"): Inter SemiBold
- CTA: Montserrat Bold caixa alta

**Iluminação do produto:** key light suave a 45° do topo-esquerda, luz **soft** para acabamento limpo e-commerce (sem drama). Specular highlight discreto. Drop shadow sob o produto: ângulo 45°, blur 16px, preto 20% opacidade.

**Fundo:** cor chapada ou gradiente sutil com **3% noise** para evitar banding. Barra de progresso com cantos arredondados (border-radius 100px) e leve sombra interna para sensação de profundidade.

**Saturação:** cores de interface (verde/azul) em tom vibrante; produto mantém tom natural com leve aumento de saturação (+5%) para se destacar.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline top-center em 1-2 linhas (max 6 palavras): "FRETE GRÁTIS ACIMA DE R$ 99"
2. Produto hero à esquerda (35% da largura), com leve sombra
3. Ícone de caminhão/caixa à direita do produto, estilo line-art minimalista
4. Barra de progresso horizontal full-width logo abaixo do produto (preenchimento ~75%)
5. Micro-copy abaixo da barra: "Faltam R$ 23 para seu frete grátis"
6. Valor do threshold em destaque: "R$ 99" em typography bold
7. CTA retangular centralizado na base: "COMPLETAR PEDIDO"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px (profile bar) e bottom 250px (nav/swipe)
- Top 15-25%: Headline "FRETE GRÁTIS" em bold, centralizada
- 25-50%: Produto hero centralizado, maior que em 4:5, com ícone de caminhão flutuando ao lado
- 50-65%: Barra de progresso horizontal full-width com preenchimento animado-visual (aparência cheia ~80%)
- 65-75%: Valor threshold "R$ 99" + micro-copy "Faltam R$ 23"
- 75-90%: CTA full-width vermelho
- 90-100%: Selo de segurança/garantia (fora safe zone — ok perder)

**16:9:** NÃO SUPORTADO. Layout wide achata a barra de progresso e empurra o produto para fora da hierarquia. Usar F125 (Compare-at-Price / MSRP Anchor) para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean Free Shipping Threshold Banner ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with 3% subtle noise texture to prevent JPEG banding
- Top center: bold uppercase headline "{HEADLINE}" in {TEXT_PRIMARY}, Montserrat Bold style, 2 lines maximum
- Left side (35% width): {HERO_SCENE}
- Right of product: minimalist line-art icon of a delivery truck or shipping box in {ACCENT}, clean vector style, no fill
- Center-lower (below product): horizontal progress bar full-width, rounded corners (100px radius), {BG_PRIMARY_2} background, filled to {PROGRESS_PERCENT}% with {BG_SECONDARY}, soft inner shadow for depth
- Directly below bar: supporting text "{MICRO_COPY}" in Inter SemiBold {BG_PRIMARY_3}, centered
- Prominent threshold value "{CURRENCY_SYMBOL}{THRESHOLD_VALUE}" in ultra-bold Montserrat Black dark navy, positioned as the visual anchor between headline and product
- Bottom center: rectangular CTA button in {CTA_BG} with white uppercase bold text "{CTA_TEXT}", clean typography only
- Optional small trust badge bottom corner: "{TRUST_BADGE}" in tiny gray text

STYLE:
- Clean minimalist e-commerce design, high legibility
- All typography uses solid flat colors with correct spelling mandatory
- Only the hero product has photographic lighting — all UI elements stay flat and vector-clean
- Commercial photography polish, editorial quality, no stock-photo feel
- Scroll-stopping at Instagram thumbnail size (~200px tall)
- Clear visual hierarchy: headline → product → progress bar → CTA
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Product hero
3. Progress bar with threshold value
4. CTA button
5. Micro-copy
6. Trust badge (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-25%): Headline "{HEADLINE}" centered, dark navy bold uppercase
- Middle-upper (25-50%): Product hero centered and enlarged, delivery icon floating beside at 80% height
- Middle (50-65%): Full-width progress bar with {PROGRESS_PERCENT}% green fill, rounded corners
- Middle-lower (65-75%): Threshold value "{CURRENCY_SYMBOL}{THRESHOLD_VALUE}" in ultra-bold, micro-copy "{MICRO_COPY}" centered below
- Lower (75-90%): CTA button full-width coral red with white bold text
- Bottom strip (if present): trust badge tiny text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label reading DOURAVITA CREATINA 300g, premium supplement aesthetic"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/beauty/tech/fashion/food/home) |
| `PRODUCT_STYLE` | sim | — | `"clean-commerce"` (clean-commerce/premium/minimalist/playful) |
| `THRESHOLD_VALUE` | sim | — | `"99"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` / `"€"` |
| `PROGRESS_PERCENT` | sim | `"75"` | `"60"` / `"80"` / `"90"` |
| `HEADLINE` | sim | — | `"FRETE GRÁTIS\nACIMA DE R$ 99"` |
| `MICRO_COPY` | sim | — | `"Faltam R$ 23 para seu frete grátis"` |
| `TONE` | sim | `"friendly-urgent"` | `"friendly-urgent"` / `"clean"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | não | `"COMPLETAR PEDIDO"` | `"GANHAR FRETE GRÁTIS"` / `"APROVEITAR"` |
| `TRUST_BADGE` | não | `"Envio em até 48h"` | `"Garantia 7 dias"` / `"Compra segura"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#2563EB"` (substitui verde da barra) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (AOV-booster direto):**
```
Falta pouco pro seu frete sair de graça. 📦

Creatina Douravita 300g + R$ 99 no carrinho = entrega grátis em todo o Brasil.

✅ Envio em até 48h
✅ Rastreio completo
✅ Garantia de 7 dias

Aproveita agora.
```

**Primary Text — Variação B (foco em benefício):**
```
R$ 99 é o valor mágico.

A partir dele, você não paga frete em nenhuma cidade do Brasil. Creatina + multivitamínico Douravita já te colocam na faixa — e ainda sobra pra 3 meses de uso.
```

**Primary Text — Variação C (playful):**
```
Seu carrinho tá quase lá. 🛒

Só um pouquinho mais e o frete é por nossa conta. Que tal completar com uma creatina premium?
```

**Título do anúncio (headline):**
- A: `Frete grátis acima de R$ 99`
- B: `Falta pouco pro seu frete gratis`
- C: `Complete e ganhe frete`

## Variações A/B do Formato

1. **V1 — Dark Premium:** fundo azul noite #1A1A2E + barra de progresso dourada #FFD60A + texto branco. Percebido como "premium" — use quando `PRODUCT_STYLE: premium`.
2. **V2 — Sem Barra de Progresso:** substitua barra por ícone circular de caminhão com halo "R$ 99". Mais minimalista, performa melhor em audiência já aquecida.
3. **V3 — Split Duplo:** divida o frame em dois produtos (bundle visual) lado a lado com preço somado ultrapassando o threshold, selo "FRETE GRÁTIS GARANTIDO" no topo.

## Compliance (BR)

- **CDC:** o valor do threshold deve ser real e aplicável no checkout. Se o frete não for efetivamente grátis no valor anunciado → propaganda enganosa.
- **Meta Ads:** headline não pode prometer benefício condicional sem clareza no próprio anúncio — o "acima de R$ X" precisa estar visível na imagem, não só no caption.
- **Produto saúde (Douravita):** sem promessas terapêuticas na imagem — manter a comunicação 100% no frete/conveniência.

## Export Specs

- Formato: PNG (preferido, texto nítido) ou JPG 90% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB para carregamento rápido no feed
- DPI: 72 (web)
- Nome do arquivo: `F123-{produto-slug}-{threshold}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA (modelo gera torto)
- QR code
- Logo da marca em miniatura (rodapé)
- Termos legais em fonte pequena ("*consulte regiões atendidas")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Barra de progresso abaixo de 60%:** o goal gradient só aciona perto do objetivo — abaixo disso parece distante demais e desmotiva. Sempre mostrar ≥70% preenchida.
2. **Threshold muito alto em relação ao ticket médio:** se R$ 99 é o dobro do carrinho típico, percebe-se como barreira, não incentivo. Calibrar o valor para ~1.3-1.5x do AOV.
3. **CTA genérico ("Saiba mais"):** formato é BOFU/MOFU, CTA precisa ser transacional ("Completar Pedido", "Aproveitar Frete").
