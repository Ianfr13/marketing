---
id: F246
template_version: 2.0
name: Gift Set / Kit Card
category: E-Commerce & DTC
subcategory: Beauty, Fashion & Luxury — Gifting
industry: multi
ad_type: static
angles: [gifting, bundle-value, seasonal, aov-lift]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [conversao-direta, holiday-sales, aov-lift, bundle-offer, gifting]
avoid_for: [cold-audience, b2b-enterprise, single-sku-launch]
event_tags: [black-friday, natal, dia-das-maes, dia-dos-namorados, gifting-season]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Thumbnail 16:9 — kit com múltiplos SKUs perde leitura" }
    - { id: yt_masthead,            reason: "Wide 16:9 — composição vertical do kit quebra" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para múltiplos produtos" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: gdn_leaderboard,        reason: "728x90 — estreito demais para kit" }
    - { id: fb_right_column,        reason: "Low-res desktop — perde detalhe da embalagem premium" }
---

# Gift Set / Kit Card

Anúncio estático que apresenta um kit presenteável com múltiplos SKUs em composição unificada, embalagem premium visível e ticker de valor do conjunto. Usar para datas comemorativas (Natal, Dia das Mães), para subir AOV via bundle, e para ativar audiência aquecida em janela sazonal.

## Psicologia

- **Percepção de economia agregada:** o cérebro calcula "valor total vs preço do kit" em ~1s — o gap justifica a compra maior.
- **Sinal de ocasião:** embalagem presenteável + laço/ribbon traduz "pronto para dar" e elimina a fricção de pensar "o que vou presentear?".

## Visual DNA

**Paleta (uso exato):**
- Fundo: creme quente (#F3E7D3) ou verde escuro sazonal (#0F3D2E) para Natal
- Caixa/embalagem: dourado fosco (#C9A25A) com tipografia foil
- Ribbon/laço: vermelho profundo (#B11E27) ou rosa empoeirado (#D9A7A1)
- Texto principal: preto grafite (#1A1A1A)
- Selo de valor: branco (#FFFFFF) sobre badge dourado

**Tipografia:**
- Título do kit: serif editorial (Playfair Display, Canela) bold
- Valor/preço: Inter Bold condensada
- Tag "GIFT SET": tracking amplo (250), caixa alta, Montserrat Bold

**Iluminação do produto:** key light a 45° topo-direita, soft (difusora) para preservar textura da embalagem. Specular suave no foil dourado. Drop shadow coletiva sob o kit inteiro: ângulo 45°, blur 30px, preto 25% opacidade.

**Fundo:** cor sólida com grão fino 3% + vinheta radial sutil -10% nas bordas para centralizar atenção.

**Saturação:** média-baixa, tom editorial; foil dourado com brilho natural sem saturação artificial.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Tag superior "GIFT SET" ou "KIT EXCLUSIVO" em tracking amplo, topo-centro
2. Título serif em 1-2 linhas logo abaixo da tag (máx 6 palavras)
3. Composição hero do kit ao centro: 3-5 produtos agrupados com caixa principal entreaberta mostrando o conjunto
4. Ribbon/laço visível envolvendo a caixa ou em uma ponta
5. Tick de valor à direita: "Valor total R$ XXX • Você paga R$ YYY"
6. CTA retangular na base
7. Rodapé opcional: "Envio em embalagem presente"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-20%: tag "GIFT SET" + título serif
- 20-65%: kit hero centralizado vertical, caixa principal frontal com produtos escalonados à sua frente, ribbon na diagonal
- 65-80%: ticker de valor em duas linhas (R$ total riscado + R$ kit em destaque)
- 80-90%: CTA full-width
- 90-100%: micro-copy "Embalagem presente inclusa"

**16:9:** NÃO SUPORTADO. Composição vertical do kit quebra em wide. Para banner horizontal, usar F125 ou deslocar kit para terço esquerdo com copy no direito (variação off-format).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial Gift Set / Kit Card ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: warm solid color {BACKGROUND_COLOR} with subtle 3% fine grain and gentle radial vignette (10% darker at edges)
- Top-center: small tag "{KIT_TAG}" in uppercase, wide letter-spacing, charcoal #1A1A1A on transparent
- Below tag: serif title "{HEADLINE}" in Playfair Display bold style, max 2 lines, charcoal #1A1A1A, centered
- Center stage (55% of canvas): photorealistic hero arrangement of {KIT_VISUAL} — a premium opened gift box with {NUMBER_OF_ITEMS} products arranged in front, clean staging, matte gold foil branding on the box, soft satin ribbon in {RIBBON_COLOR} draped across one corner
- Lighting: soft key light from top-right at 45 degrees, gentle specular highlights on foil and glass, unified soft drop shadow beneath the whole arrangement at 45 degrees with 25% opacity and 30px blur
- Right-center (or bottom-right): value stack — "Valor total {CURRENCY_SYMBOL}{TOTAL_VALUE}" struck through in muted gray, below it "{CURRENCY_SYMBOL}{KIT_PRICE}" in bold condensed typography
- Bottom-center: solid rectangular CTA button "{CTA_TEXT}" in charcoal fill with white bold text
- Bottom edge micro-copy: "{GIFT_NOTE}" small italic serif

STYLE:
- Editorial gifting aesthetic, warm and premium, not discount-oriented
- All text elements flat solid colors with correct spelling mandatory
- Product photography only on the kit itself — all UI text is flat
- Feels like a holiday lookbook page, not a retail flyer
- Scroll-stopping via composition density, not via aggressive color
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Kit hero arrangement with ribbon
2. Serif title
3. Kit tag
4. Value stack
5. CTA
6. Gift note

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): Kit tag "{KIT_TAG}" centered, below it serif title "{HEADLINE}" in 2 lines
- Middle (20-65%): Kit hero arrangement centered and enlarged, box frontal with products cascaded in front, ribbon diagonal
- Lower-middle (65-80%): Value stack — struck total on top line, kit price on bottom line in bold condensed
- Lower (80-90%): Full-width charcoal CTA button with white text
- Bottom (90-100%): micro-copy "{GIFT_NOTE}"

Everything else (style, palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Kit Longevidade Douravita"` |
| `KIT_VISUAL` | sim | — | `"premium matte black gift box opened, with creatine jar, multivitamin bottle, collagen pouch arranged in front, gold foil logo on box"` |
| `NUMBER_OF_ITEMS` | sim | `"3"` | `"3"` / `"4"` / `"5"` |
| `KIT_TAG` | sim | `"GIFT SET"` | `"KIT EXCLUSIVO"` / `"EDIÇÃO NATAL"` |
| `HEADLINE` | sim | — | `"O ritual de longevidade\npronto pra presentear"` |
| `TOTAL_VALUE` | sim | — | `"357"` |
| `KIT_PRICE` | sim | — | `"249"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` |
| `BACKGROUND_COLOR` | sim | `"#F3E7D3"` | `"#F3E7D3"` / `"#0F3D2E"` (Natal) |
| `RIBBON_COLOR` | sim | `"deep red"` | `"deep red"` / `"dusty rose"` / `"forest green"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` / `"luxury"` |
| `TONE` | sim | `"editorial-warm"` | `"editorial-warm"` / `"holiday-festive"` / `"minimal-luxury"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"PRESENTEAR AGORA"` | `"COMPRAR KIT"` |
| `GIFT_NOTE` | não | `"Envio em embalagem presente"` | `"Cartão personalizado incluso"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (ocasião / gifting):**
```
Presentear quem você ama com mais anos de vitalidade — e não só mais uma caixa de chocolate.

Kit Longevidade Douravita: creatina + multivitamínico + colágeno.
Por R$ 249 (valor separado: R$ 357).

Envio em embalagem presente com cartão personalizado.
```

**Primary Text — Variação B (ancoragem de valor):**
```
R$ 357 em 3 produtos premium — levando juntos, sai por R$ 249.

É o mesmo protocolo que os melhores gerontologistas recomendam para depois dos 55: creatina, multivitamínico e colágeno.

Pronto para presentear.
```

**Primary Text — Variação C (emoção / self-gift):**
```
Todo mundo merece um ritual que diga "estou cuidando de mim".

Kit Longevidade Douravita — 3 produtos, 1 caixa, uma decisão que seu corpo agradece por muitos anos.
```

**Título do anúncio (headline):**
- A: `Kit Longevidade por R$ 249`
- B: `3 produtos, 1 presente perfeito`
- C: `Economize R$ 108 no kit completo`

## Variações A/B do Formato

1. **V1 — Flat Lay Top-Down:** câmera 90° de cima, produtos dispostos ao redor da caixa aberta, ribbon em forma de laço grande no centro. Mais "instagrammable", funciona bem em Reels Cover.
2. **V2 — Holiday Escuro:** fundo verde-floresta #0F3D2E, ribbon vermelho, foil dourado mais saturado. Tipografia serif em branco. Para Natal/Black Friday.
3. **V3 — Unboxing Frame:** caixa saindo do frame pelo lado direito com produtos deslizando, micro-movimento implícito. Mais DTC, menos editorial. Funciona em audiência cold.

## Compliance (BR)

- **CDC + Art. 37:** se mostrar "Valor total R$ 357" riscado, o valor dos produtos somados individualmente precisa corresponder de fato ao preço praticado na página — senão é propaganda enganosa.
- **Meta Ads:** bundles de saúde precisam manter claims focados em conveniência/economia, não em eficácia somada. Evitar "3x mais efeito".
- **Produto saúde (Douravita):** não sugerir que o kit trata qualquer condição. Posicionar como conjunto de uso diário.

## Export Specs

- Formato: PNG (preferido para manter textura do foil) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F246-{kit-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em miniatura (rodapé)
- QR code para landing do kit
- Selo "Frete grátis" ou "Disponível até 24/12"
- Termos legais / *consulte condições
- URL / short link
- Ícone de caixa de presente no CTA (modelo erra 50% das vezes)

## Erros Comuns

1. **Produtos soltos sem caixa visível:** perde o sinal de "presente pronto" — o espectador lê como "coleção" e não como "gift set". Mantenha a caixa aberta dominante.
2. **Desconto percentual grande (-40%, -50%):** conflita com posicionamento editorial do formato — usuário percebe como promoção barata e cai o AOV. Mostre "Valor total riscado" em vez de "%".
3. **Ribbon digital brilhante:** acetato/cetim mate sempre. Ribbon com gloss artificial parece clip-art e destrói a percepção premium.
