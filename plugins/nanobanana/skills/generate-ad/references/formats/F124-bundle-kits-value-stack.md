---
id: F124
template_version: 2.0
name: Bundle/Kits Value Stack
category: E-Commerce & DTC
subcategory: Bundle & Upsell
industry: multi
ad_type: static
angles:
- value-stack
- ancoragem
- bundle
- cross-sell
- aov-booster
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- aov-booster
- cross-sell
- retargeting
- kit-launch
avoid_for:
- premium-luxo
- cold-audience
- single-sku-only
event_tags:
- black-friday
- cyber-monday
- launch
- kit-day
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
    reason: Native — stack de produtos + preço agressivo não se adequa ao editorial
  - id: taboola_feed_square
    reason: Native — comparação de preço viola diretrizes
  - id: taboola_midarticle
    reason: Native — visual de bundle parece retail promocional
  - id: yt_masthead
    reason: 16:9 — muitos produtos em linha horizontal ficam pequenos demais
  - id: gdn_leaderboard
    reason: 728x90 — sem altura para 3+ produtos empilhados
  - id: gdn_mobile_banner
    reason: 320x50 — stack ilegível, perde toda hierarquia
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop — economy tag e preços ilegíveis
template_color_defaults:
  BG_PRIMARY: '#0F172A'
  BG_SECONDARY: '#1E1B4B'
  BADGE_BG: '#10B981'
  BADGE_TEXT: '#FFFFFF'
  TEXT_MUTED: '#94A3B8'
  TEXT_PRIMARY: '#FACC15'
  CTA_BG: '#EF4444'
  CTA_TEXT: '#FFFFFF'
---

# Bundle/Kits Value Stack

Anúncio estático que empilha visualmente 3-4 produtos em um kit, mostrando o valor individual de cada item somado e o preço com desconto do bundle. Gera percepção imediata de "vantagem embutida" e é um dos formatos de maior ROAS para aumento de ticket médio.

## Psicologia

- **Ancoragem por soma:** ao ver R$ 149 + R$ 89 + R$ 69 = R$ 307 e "pague só R$ 197", o cérebro ancora no valor total e percebe o kit como barganha.
- **Aversão à perda + viés de completude:** o formato vende "conjunto completo" — sair sem o kit parece abrir mão de economia e de uma solução inteira.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente vertical deep navy (#0F172A) → roxo escuro (#1E1B4B), ou versão clara em off-white (#F8F9FA) com halo colorido
- Destaque do valor total: amarelo impacto (#FACC15)
- Valor "riscado" da soma original: cinza médio (#94A3B8) com strike
- Economia (selo "VOCÊ ECONOMIZA"): verde vibrante (#10B981)
- CTA: coral/vermelho (#EF4444) com texto branco
- Texto geral: branco (#FFFFFF) sobre dark, #0F172A sobre claro

**Tipografia:**
- Preço do kit (destaque principal): Montserrat Black ultra-bold, 48-64pt
- Nome dos produtos: Inter SemiBold, 16-20pt
- Preços individuais: Montserrat Medium, 18-22pt
- Headline topo: Montserrat Bold caixa alta
- CTA: Montserrat Bold caixa alta

**Iluminação dos produtos:** key light a 45° do topo, luz **soft-hard mista** para definir embalagens sem perder o agrupamento. Specular sutil em cada produto. Drop shadow conjunta sob o grupo todo (não individual): ângulo 45°, blur 24px, preto 35% opacidade.

**Fundo:** gradiente com **5% noise** para evitar banding. Pode incluir halo radial atrás do grupo de produtos para reforçar o "kit" como unidade.

**Saturação:** embalagens mantêm cor natural. Tags de preço/economia em alta saturação para contraste com fundo escuro.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline top-center em 1-2 linhas (max 6 palavras): "KIT PERFORMANCE COMPLETO"
2. Produtos hero centralizados (3-4 unidades) em linha ou em V, sobrepondo levemente, com halo radial atrás
3. Tags de preço flutuando sobre cada produto, com valor individual + strike
4. Selo diagonal top-right "VOCÊ ECONOMIZA R$ 110" em verde
5. Bloco central-baixo: "De R$ 307 por R$ 197" com preço riscado e preço final em amarelo gigante
6. CTA retangular na base: "LEVAR O KIT"
7. Micro-badge opcional: "Frete grátis" ou "Garantia 7 dias"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px (profile bar) e bottom 250px (nav/swipe)
- Top 10-20%: Headline em duas linhas bold uppercase
- 20-55%: Produtos empilhados verticalmente (ou em pirâmide), com tags de preço individuais
- 55-70%: Bloco "De R$ 307 por R$ 197" — preço final em destaque central
- 70-80%: Selo "VOCÊ ECONOMIZA R$ 110" em faixa verde horizontal
- 80-92%: CTA full-width coral
- 92-100%: Micro-badge (fora da safe zone — ok perder)

**16:9:** NÃO SUPORTADO. Layout wide obriga a dispor produtos em linha achatada, perdendo hierarquia do valor total. Usar F127 (Compare-at-Price Anchor) para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-conversion Bundle Value Stack ad in {ASPECT_RATIO} aspect ratio for the {KIT_NAME}.

COMPOSITION (horizontal layout):
- Background: vertical gradient from {BG_PRIMARY} at top to {BG_SECONDARY} at bottom, with subtle 5% film grain, soft radial halo glow behind the product group
- Top center: uppercase headline "{HEADLINE}" in Montserrat Bold white, 2 lines maximum, letter-spacing slightly expanded
- Center (40-55% height): photorealistic hero shot of {PRODUCT_GROUP_VISUAL} — {PRODUCT_COUNT} products grouped together and slightly overlapping, studio lighting with soft-hard key from top-left at 45 degrees, subtle specular highlights on each package, unified drop shadow beneath the whole group at 45 degrees 35% opacity 24px blur
- Floating price tags: small rounded rectangles hovering near each product showing individual value "{CURRENCY_SYMBOL}{PRICE_1}", "{CURRENCY_SYMBOL}{PRICE_2}", "{CURRENCY_SYMBOL}{PRICE_3}" in white on dark translucent background with strikethrough line
- Top-right corner: diagonal ribbon badge "VOCÊ ECONOMIZA {CURRENCY_SYMBOL}{SAVINGS}" in vibrant {BADGE_BG} with {BADGE_TEXT} bold text, rotated -12 degrees
- Lower-center block: sum price "De {CURRENCY_SYMBOL}{TOTAL_ORIGINAL}" in {TEXT_MUTED} with strike line, directly below it the kit price "{CURRENCY_SYMBOL}{KIT_PRICE}" in massive Montserrat Black ultra-bold {TEXT_PRIMARY}, occupying 20% of image height
- Bottom center: coral red CTA button {CTA_BG} with white uppercase bold text "{CTA_TEXT}", rounded corners, clean typography
- Optional micro-badge bottom corner: "{TRUST_MICRO}" in tiny white text with subtle border

STYLE:
- Premium commercial design, high contrast, scroll-stopping
- All typography uses solid flat colors with correct spelling mandatory
- Only the hero products have photographic lighting — tags and UI elements stay flat and clean
- Custom product photography aesthetic, editorial polish, no stock-photo feel
- Kit must feel cohesive (products belong together) not a random stack
- Readable at Instagram thumbnail size (~200px tall)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product group
2. Kit price (yellow ultra-bold)
3. Savings badge (green ribbon)
4. Headline
5. CTA button
6. Individual price tags
7. Trust micro-badge (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): Headline "{HEADLINE}" centered, white bold uppercase
- Middle-upper (20-55%): Product group arranged vertically or in pyramid, centered, with floating price tags to the sides
- Middle (55-70%): Sum price strikethrough "{CURRENCY_SYMBOL}{TOTAL_ORIGINAL}" above, kit price "{CURRENCY_SYMBOL}{KIT_PRICE}" in massive yellow ultra-bold below
- Middle-lower (70-80%): Green horizontal banner "VOCÊ ECONOMIZA {CURRENCY_SYMBOL}{SAVINGS}" full-width
- Lower (80-92%): CTA full-width coral red with white bold text
- Bottom (92-100%): Trust micro-badge

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `KIT_NAME` | sim | — | `"Kit Performance Douravita"` |
| `PRODUCT_GROUP_VISUAL` | sim | — | `"matte-black creatina jar, white multivitamin bottle, gold-accent collagen jar grouped together on invisible stage"` |
| `PRODUCT_COUNT` | sim | `"3"` | `"3"` / `"4"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium"` (minimalist/retro/premium/playful) |
| `PRICE_1` | sim | — | `"149"` |
| `PRICE_2` | sim | — | `"89"` |
| `PRICE_3` | sim | — | `"69"` |
| `TOTAL_ORIGINAL` | sim | — | `"307"` |
| `KIT_PRICE` | sim | — | `"197"` |
| `SAVINGS` | sim | — | `"110"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `HEADLINE` | sim | — | `"KIT PERFORMANCE\nCOMPLETO"` |
| `TONE` | sim | `"premium-value"` | `"premium-value"` / `"aggressive"` / `"friendly"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"LEVAR O KIT"` | `"GARANTIR KIT"` / `"COMPRAR COMBO"` |
| `TRUST_MICRO` | não | `"Frete grátis"` | `"Garantia 7 dias"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (valor empilhado):**
```
3 produtos. 1 preço. R$ 110 a menos. 💰

O Kit Performance Douravita junta:
✅ Creatina 300g (R$ 149)
✅ Multivitamínico 60 cápsulas (R$ 89)
✅ Colágeno + Vit C (R$ 69)

Separados: R$ 307. Juntos: R$ 197.

Estoque do kit é limitado — aproveita.
```

**Primary Text — Variação B (solução completa):**
```
Quer energia, recuperação e imunidade no mesmo pedido?

O Kit Performance tem os 3 suplementos que mais pedem nossos clientes acima de 55 anos — já precificado com desconto de combo.

R$ 307 → R$ 197. Frete grátis.
```

**Primary Text — Variação C (playful):**
```
Matemática simples: R$ 307 ou R$ 197 pelo mesmo kit?

Escolhemos por você. O Kit Performance Douravita já sai com desconto aplicado. Você só precisa clicar.
```

**Título do anúncio (headline):**
- A: `Kit Performance por R$ 197`
- B: `Economize R$ 110 no kit`
- C: `3 produtos no mesmo pedido`

## Variações A/B do Formato

1. **V1 — Fundo Claro Clean:** substitua gradiente escuro por off-white #F8F9FA com halo pastel atrás do grupo. Percebido como "wellness/lifestyle" premium — use para audiência feminina e produtos de beleza.
2. **V2 — Tabela de Preços:** substitua tags flutuantes por uma mini-tabela à direita listando "Produto A — R$ X, Produto B — R$ Y, Total — R$ Z, Kit — R$ W". Melhor para público analítico/B2C tech.
3. **V3 — Stack Vertical Grande:** produtos empilhados verticalmente um sobre o outro (arquitetura totem) com preço escalando. Melhor CTR em Stories/Reels.

## Compliance (BR)

- **CDC + Art. 37:** os preços individuais riscados precisam corresponder a preços efetivamente praticados nos últimos 30 dias — não inventar "valor de referência".
- **Meta Ads:** "ECONOMIA DE R$ X" deve ser calculada com base em preços reais, não inflados. Se `SAVINGS` ultrapassar 60% do total original, revisar para evitar reprovação por "parece scam".
- **Produto saúde (Douravita):** proibido prometer cura/resultado clínico na imagem — manter o foco em "conjunto completo" e preço, nunca em efeito terapêutico.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F124-{kit-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Ícone/seta dentro do botão CTA
- QR code
- Logo da marca em miniatura (rodapé)
- Termos legais em fonte pequena ("*consulte condições do kit")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Produtos soltos (não parecem um kit):** se os itens estão distantes ou sem halo/grupo, o cérebro lê como "3 produtos separados", não um kit. Sempre agrupar com overlap leve ou halo radial.
2. **Preço do kit pequeno:** o valor final precisa ser o maior número da imagem — se compete com os preços individuais, perde o ponto de ancoragem.
3. **Economia invisível:** sem o selo "VOCÊ ECONOMIZA R$ X" claramente destacado em cor de alta saturação, o benefício fica subentendido. Tornar literal.
