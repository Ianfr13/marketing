---
id: F129
template_version: 2.0
name: Category Entry / Shop the Look
category: E-Commerce & DTC
subcategory: Discovery & Browsing
industry: multi
ad_type: static
angles: [discovery, cross-sell, lifestyle, aspiracional, shop-complete]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, discovery, cross-sell, lifestyle-marketing, aov-booster]
avoid_for: [b2b-enterprise, single-sku-only, hot-retargeting]
event_tags: [launch, seasonal, lookbook, category-expansion]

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
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — formato editorial de lookbook pode funcionar, mas CTR historicamente baixo em thumbs pequenos" }
    - { id: taboola_midarticle,     reason: "Native — múltiplos produtos com tags não traduzem bem no contexto editorial" }
    - { id: yt_masthead,            reason: "16:9 — layout aspiracional de lifestyle não funciona bem em banner wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — múltiplos produtos ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para cenário + produtos" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res desktop — tags de produto perdem legibilidade" }
---

# Category Entry / Shop the Look

Anúncio estático lifestyle que mostra uma cena aspiracional (pessoa em contexto real, bancada organizada, espaço doméstico) com múltiplos produtos da mesma categoria espalhados, cada um com tag numerada ou mini-preço clicável. Convida o usuário a "comprar a cena inteira" — funciona como porta de entrada para explorar uma categoria ou linha completa.

## Psicologia

- **Visualização de uso/pertencimento:** ver a cena completa ativa o "possível eu" — o cérebro se projeta usando o conjunto no próprio cotidiano.
- **Discovery por curiosidade:** tags numeradas disparam o impulso de descobrir "o que é o item 3?" — aumentando o tempo de atenção sobre o anúncio e o CTR para a página da categoria.

## Visual DNA

**Paleta (uso exato):**
- Fundo/cenário: tons quentes naturais (bege #F5F1E8, marfim #FFF8F0, verde-oliva #8B9D83, terracota #C47A5C) — depende da categoria
- Tags numeradas: círculos brancos (#FFFFFF) com borda fina preta + número preto
- Mini-preço (opcional): label discreto em amarelo pastel (#FEF3C7) ou cinza claro
- CTA: preto sólido (#0A0A0A) com texto branco
- Headline: preto sobre claro ou branco sobre dark, tipografia serifada para tom aspiracional

**Tipografia:**
- Headline: serifada (Playfair Display / Lora Bold) em itálico ou regular, 32-40pt — tom editorial
- Subheadline: Inter Regular, 20pt
- Tags numeradas: Inter Bold, 18pt dentro do círculo
- Preços micro: Inter Medium, 14pt
- CTA: Montserrat Bold caixa alta, 20-22pt

**Iluminação:** luz natural diegética (janela à esquerda, hora dourada, 5500K), luz **soft** difusa para atmosfera aspiracional. Sombra sob os produtos orgânica, sem drop shadow artificial — tudo coerente com a cena.

**Fundo:** cenário fotográfico realista (bancada, mesa, canto de casa) com profundidade de campo leve (f/4-5.6) para destacar produtos sem borrá-los completamente. Grão de filme 3-5% para textura editorial.

**Saturação:** paleta levemente dessaturada (-10% saturação) para estética "lookbook"; produtos mantêm tom natural. Evitar cores berrantes — contraste é pela composição, não cromático.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Cena em plano médio-aberto ocupando 80-90% do frame (bancada, mesa de café da manhã, estante)
2. 4-6 produtos da categoria espalhados na cena, com ordem visual natural (não robótico em grid)
3. Cada produto tem uma tag numerada (círculo branco com número 1-6) sobreposta
4. Headline top-center ou top-left em serifada: "SEU DIA COMEÇA AQUI"
5. Subheadline abaixo: "6 essenciais de longevidade para +55"
6. CTA retangular na base: "VER A COLEÇÃO"
7. Opcional: legenda pequena "1. Creatina  2. Multivitamínico  3. ..."

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-20%: Headline em serifada centralizada
- 20-75%: Cena em plano vertical — bancada/mesa de cima, produtos empilhados com tags numeradas
- 75-85%: Mini-legenda com nomes/preços
- 85-95%: CTA full-width preto
- 95-100%: Logo/URL (ok perder fora da safe zone)

**16:9:** NÃO SUPORTADO. Layout wide força cortes que quebram a narrativa da cena. Usar formato F131 (Best Seller Rank) ou F134 (Cashback) para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium lifestyle Shop the Look ad in {ASPECT_RATIO} aspect ratio for the {CATEGORY_NAME} line of {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Scene: {SCENE_DESCRIPTION} — a realistic lifestyle setting with natural depth of field (shallow f/4 blur in background, products sharp in foreground), styled like an editorial lookbook
- Lighting: natural diegetic light from a window at the left side, warm 5500K color temperature, soft diffused quality, golden hour mood, gentle shadows beneath each object consistent with scene light direction
- Products placed naturally within the scene (not in a rigid grid): {PRODUCT_LIST} — {PRODUCT_COUNT} items total arranged in visually balanced asymmetry, with natural overlap and contextual props (mug, towel, plant, book, etc.) around them
- Over each product: a small clean numbered tag — white circle with thin black 1.5px border containing a bold black number from 1 to {PRODUCT_COUNT}, 36px diameter, subtle drop shadow for legibility, positioned at upper-right corner of each product
- Top of frame: editorial headline "{HEADLINE}" in elegant serif typography (Playfair Display style) dark, 2 lines maximum
- Just below headline: supporting subheadline "{SUBHEADLINE}" in Inter Regular medium gray
- Bottom of frame: rectangular CTA button solid black #0A0A0A with white uppercase bold text "{CTA_TEXT}"
- Optional legend band near bottom: small text listing "1. {PRODUCT_1_NAME}  2. {PRODUCT_2_NAME}  3. {PRODUCT_3_NAME}..." in Inter Medium tiny

STYLE:
- Editorial lifestyle photography, premium lookbook aesthetic
- Warm natural color palette, slightly desaturated for sophistication
- Film grain 3-5% for texture
- All typography uses solid flat colors with correct spelling mandatory
- Products are real photographic elements, numbered tags are flat graphic overlays
- Scene must feel authentic and lived-in, not styled/artificial
- Scroll-stopping through atmosphere, not aggression
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Scene with at least 4 products visible
2. Numbered tags on the visible products
3. Headline
4. CTA
5. Subheadline
6. Legend band (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): Headline "{HEADLINE}" in serif, centered dark text on light background or light on dark
- Middle (20-75%): Vertical scene — camera shooting from above (overhead bird's eye) onto a surface (wooden table, marble counter) with products arranged, or standing scene with products stacked/gathered centrally. All {PRODUCT_COUNT} products visible with numbered tags
- Middle-lower (75-85%): Legend band with names and optional micro-prices
- Lower (85-95%): CTA full-width solid black with white bold text
- Bottom (95-100%): Logo/URL micro

Everything else (style, lighting, product photography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `CATEGORY_NAME` | sim | — | `"Essenciais de Longevidade"` |
| `SCENE_DESCRIPTION` | sim | — | `"warm kitchen counter in morning light with marble surface, ceramic mug, small plant in clay pot, folded linen napkin"` |
| `PRODUCT_COUNT` | sim | `"5"` | `"4"` / `"5"` / `"6"` |
| `PRODUCT_LIST` | sim | — | `"matte-black creatine jar, white multivitamin bottle, amber collagen jar, magnesium capsule bottle, omega-3 softgel bottle"` |
| `PRODUCT_1_NAME` | sim | — | `"Creatina"` |
| `PRODUCT_2_NAME` | sim | — | `"Multivitamínico"` |
| `PRODUCT_3_NAME` | sim | — | `"Colágeno"` |
| `PRODUCT_4_NAME` | não | — | `"Magnésio"` |
| `PRODUCT_5_NAME` | não | — | `"Ômega 3"` |
| `HEADLINE` | sim | — | `"SEU DIA\nCOMEÇA AQUI"` |
| `SUBHEADLINE` | sim | — | `"5 essenciais de longevidade para +55"` |
| `CTA_TEXT` | não | `"VER A COLEÇÃO"` | `"EXPLORAR LINHA"` / `"DESCOBRIR"` |
| `TONE` | sim | `"editorial-aspirational"` | `"editorial-aspirational"` / `"minimalist"` / `"warm-lifestyle"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (aspiracional):**
```
O que você toma de manhã diz muito sobre como você quer envelhecer. ☀️

Criamos a Linha Essenciais de Longevidade Douravita para brasileiros acima de 55 que querem chegar aos 80 com energia — não com remédio.

Creatina, multivitamínico, colágeno, magnésio, ômega 3. Cinco essenciais. Uma rotina simples.
```

**Primary Text — Variação B (discovery):**
```
Se você só toma 1 suplemento hoje, tá no começo da jornada.

A gente mapeou os 5 mais estudados pra longevidade depois dos 55 — e transformamos em uma linha completa.

Clica pra conhecer cada um.
```

**Primary Text — Variação C (editorial):**
```
Rotina de manhã bem feita ≠ complicação.

5 potes. 3 minutos. Uma vida inteira de diferença.
```

**Título do anúncio (headline):**
- A: `Essenciais de longevidade +55`
- B: `Seu dia começa aqui`
- C: `Conheça a linha completa`

## Variações A/B do Formato

1. **V1 — Flat Lay Overhead:** câmera direto de cima, produtos em arranjo geométrico sobre mesa de madeira clara. Mais "Pinterest" — CTR alto em audiência feminina lifestyle.
2. **V2 — Cena com Modelo:** substituir bancada por cena com pessoa (+55 anos, sorrindo naturalmente) interagindo com os produtos. Mais humano, mais aspiracional, mas reduz foco no produto.
3. **V3 — Minimalista em Fundo Claro:** remover cenário e colocar produtos em fileira sobre fundo off-white com sombras suaves. Lookbook minimalista tipo Everlane/Allbirds.

## Compliance (BR)

- **CDC + Art. 37:** todos os produtos mostrados na cena devem estar disponíveis na categoria anunciada. Se o usuário clicar e não encontrar, é bait-and-switch.
- **Meta Ads:** tags numeradas não podem funcionar como CTAs individuais interativos na imagem — apenas na caption e página de destino. Evitar prometer "clique no número X".
- **Produto saúde (Douravita):** mesmo em tom lifestyle, não prometer resultado terapêutico na headline ("Longevidade garantida" reprovaria).

## Export Specs

- Formato: PNG (preferido para qualidade fotográfica) ou JPG 90% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F129-{categoria-slug}-{cena}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Tags numeradas perfeitamente circulares (IA deforma)
- Legenda com nomes e preços dos produtos (formato de bloco de texto)
- Logo da marca em miniatura (rodapé)
- URL curta para categoria
- Seta/ícone dentro do botão CTA
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Cena estéril tipo packshot:** se o cenário é um estúdio branco com produtos alinhados, perde a atmosfera lifestyle e vira catálogo. Sempre incluir props contextuais (caneca, planta, livro) que sinalizem "vida real".
2. **Tags numeradas escondendo o produto:** se o círculo numerado cobre mais de 15% do produto, prejudica o reconhecimento. Posicionar em canto superior-direito, pequeno e semitransparente se necessário.
3. **Headline aggressive em serifada:** tom editorial-aspiracional quebra se a headline for "COMPRE AGORA 50% OFF". Manter copy aspiracional ou curatorial ("Conheça", "Explore", "Seu dia começa aqui").
