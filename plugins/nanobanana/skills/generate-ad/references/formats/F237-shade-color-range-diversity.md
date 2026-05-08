---
id: F237
template_version: 2.0
name: Shade/Color Range Diversity
category: Beauty & Personal Care
subcategory: Product Range & Inclusion
industry: fashion
ad_type: static
angles: [inclusivity, variety, authority, self-identification]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, inclusion-positioning, range-launch, makeup-foundation, haircare]
avoid_for: [single-sku-brand, b2b, performance-urgency]
event_tags: [launch, pride, representation-moment]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: grid }
  "4:5":  { pixels: "1080x1350", layout: grid, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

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
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumbnail", aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: gdn_leaderboard,        reason: "728x90 — shade grid precisa de altura" }
    - { id: gdn_mobile_banner,      reason: "320x50 — só 3-4 shades caberiam" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res achata diferenças cromáticas sutis" }
funnel_stage_primary: tofu
---

# Shade/Color Range Diversity

Anúncio estático que exibe o **leque completo de shades/cores** de um produto — base, batom, esmalte, coloração capilar, pano de fundo inclusivo. Comunica inclusão, amplitude de oferta e ajuda o espectador a se auto-identificar ("aqui tem meu tom"). Formato dominante em maquiagem, moda e coloração.

## Psicologia

- **Auto-identificação por encaixe:** ao ver seu tom representado, o espectador sente pertencimento e baixa a barreira de compra.
- **Autoridade por amplitude:** marca com 30 shades parece mais séria que marca com 6 — a variedade sinaliza investimento em diversidade.

## Visual DNA

**Paleta (uso exato):**
- Fundo: neutro profundo (#1A1A1A grafite) ou creme quente (#F4E8D4) para contraste com as shades
- Shades: gradiente natural ordenado do mais claro ao mais escuro (ou por subtom: frio → neutro → quente)
- Accent: dourado (#D4A574) ou branco (#FFFFFF) para labels
- Texto: branco puro sobre escuro OU grafite sobre claro
- Highlight de shade popular: pill discreto ("MAIS VENDIDO" em amarelo #FFD60A)

**Tipografia:**
- Headline: serif display (Playfair Display, Cormorant) em caixa alta OU sans ultra (Inter Display Bold)
- Nomes de shades: sans-serif mono ou small-caps (IBM Plex Mono, Futura Book) — 12-14pt
- Número total ("30 SHADES"): ultra-bold condensed em destaque

**Iluminação:** luz frontal soft uniforme (softbox grande) pra shades aparecerem com cor fiel. Zero hard shadow que distorça pigmento. Specular highlight sutil em swatches de batom/esmalte pra leitura de acabamento (matte vs glossy). Sombras abaixo: ângulo 80°, blur 15px, opacidade 20%.

**Fundo:** liso, textura papel fine-art 3% noise. Sem gradientes que "vazem" cor pra swatches.

**Saturação:** shades em **cor fiel absoluta** (para não enganar cliente que compra por tom visto no ad). Fundo dessaturado.

## Layout por Aspect Ratio

**1:1 / 4:5 (grid — ig_feed, fb_feed, ig_explore):**
1. Grid organizado de shades: 4-8 colunas × 3-6 linhas (ex: 6×5 = 30 shades)
2. Cada shade exibida como: swatch de produto real (bullet de batom, círculo de base, mecha de cabelo) + nome abaixo em mono
3. Headline topo ("30 TONS PARA TODA MULHER" / "A COR QUE VOCÊ NÃO ENCONTRAVA")
4. Número grande de shades canto superior direito ("30" + "SHADES" pequeno)
5. Opcional: 1-2 mãos/rostos reais com o produto aplicado no canto (demonstra fit real)
6. CTA inferior discreto + wordmark

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-18%: Headline + número total
- 18-85%: Grid vertical 3-4 colunas × muitas linhas (shades empilhadas)
- 85-95%: Faixa com 2-3 retratos diversos lado-a-lado aplicando o produto
- Bottom (last 5%): CTA + wordmark

**16:9 (Masthead, Taboola):**
- Faixa horizontal de shades (1 linha × 12-20 shades lado-a-lado)
- Headline à esquerda, shades à direita
- Funciona naturalmente em wide por causa do formato "régua cromática"

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a product shade-range static ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, showing {SHADE_COUNT} {PRODUCT_TYPE} shades arranged in an ordered grid.

COMPOSITION (structured swatch grid):
- Background: {BACKGROUND_COLOR_HEX} flat surface with subtle 3% fine-art paper noise, zero color cast
- Center main area: ordered grid of {SHADE_COUNT} shade swatches, arranged in {GRID_LAYOUT} (e.g., 6 columns × 5 rows), each swatch shown as {SWATCH_STYLE} (lipstick bullet / foundation circle / nail polish brush swipe / hair strand)
- Shades ordered from lightest top-left to deepest bottom-right, with natural tonal progression (cool → neutral → warm)
- Under each swatch: shade name "{SHADE_NAMES_SAMPLE}" in small mono uppercase (Futura Book / Plex Mono 12pt), {LABEL_COLOR}
- Top area: headline "{HEADLINE}" in editorial serif display, {HEADLINE_COLOR}, caps, max 6 words, left-aligned
- Top-right corner: giant number "{SHADE_COUNT}" in ultra-bold condensed sans, {ACCENT_COLOR_HEX}, with small word "SHADES" ("TONS") below
- Optional bottom band (15% height): 2-3 diverse human faces / hands partially visible applying the product, showing real-skin-on-product match, same soft uniform lighting
- Bottom-right: {BRAND_NAME} wordmark, refined, same accent color

STYLE:
- Beauty-editorial commercial aesthetic, catalog-grade color accuracy
- Soft uniform frontal softbox lighting, zero hard shadows, no cast colors
- Swatch colors must be TRUE to pigment — no instagram-filter saturation boost
- Grid is rigorously aligned, even spacing, consistent swatch size
- If human skin shown: diverse skin tones genuinely represented (light / medium / deep / rich), each with the matched shade applied
- All text solid flat color, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Shade grid (the hero)
2. Headline
3. Shade count number
4. Brand wordmark
5. Human demo band (can be cropped in small placements)
6. Individual shade labels (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical shade column grid:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-18%): Headline + shade count inline
- Middle (18-85%): 3-4 column × many-row grid of swatches, same ordering and labeling
- Lower band (85-95%): Horizontal strip of 2-3 diverse real faces applying matched shades
- Bottom (95-100%): Wordmark centered

Everything else (palette, lighting, shade accuracy) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Colágeno Douravita — Linha Pele+"` |
| `PRODUCT_TYPE` | sim | — | `"lipstick"` / `"foundation"` / `"nail polish"` / `"hair dye"` / `"wellness flavor"` |
| `PRODUCT_CATEGORY` | sim | — | `"beauty-makeup"` / `"beauty-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial-catalog"` | `"editorial-catalog"` / `"minimal"` / `"playful-modern"` |
| `SHADE_COUNT` | sim | — | `"30"` / `"24"` / `"12"` |
| `GRID_LAYOUT` | sim | — | `"6 columns × 5 rows"` |
| `SWATCH_STYLE` | sim | — | `"lipstick bullets"` / `"foundation circles"` / `"flavored sachets"` |
| `SHADE_NAMES_SAMPLE` | sim | — | `"PORCELAIN / IVORY / BEIGE / ALMOND / HONEY / COCOA / MOCHA / EBONY"` |
| `HEADLINE` | sim | — | `"UM TOM PARA CADA PELE"` |
| `HEADLINE_COLOR` | sim | `"#FFFFFF"` | `"#FFFFFF"` / `"#1A1A1A"` |
| `BACKGROUND_COLOR_HEX` | sim | `"#1A1A1A"` | `"#F4E8D4"` / `"#ECE0D1"` |
| `ACCENT_COLOR_HEX` | sim | `"#D4A574"` | `"#FFD60A"` / `"#D4796B"` |
| `LABEL_COLOR` | sim | `"#FFFFFF"` | `"#FFFFFF"` / `"#2A2A2A"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `TONE` | sim | `"editorial-inclusive"` | `"premium"` / `"playful"` / `"minimal"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (amplitude):**
```
12 sabores de colágeno, porque ninguém aguenta tomar o mesmo todo dia por 6 meses.

Morango, manga, acerola, cacau, baunilha — e mais 7. Mesma fórmula, mesma eficácia, seu paladar agradece.

Escolhe o seu: link na bio.
```

**Primary Text — Variação B (inclusivo):**
```
Já ouvi de cliente: "Desisti de colágeno porque só tinha sabor de remédio."

A gente ouviu. 12 sabores depois, ninguém mais desiste.

Pega 30 dias de teste — se não gostar, devolvemos.
```

**Primary Text — Variação C (direto):**
```
Qual é o seu sabor favorito?

Temos 12. Inclusive o NEUTRO pra quem gosta de bater no shake.

Douravita Colágeno — a forma gostosa de manter firmeza da pele.
```

**Título do anúncio (headline):**
- A: `12 sabores — encontra o seu`
- B: `Toda pele tem seu tom`
- C: `Coleção completa Douravita`

## Variações A/B do Formato

1. **V1 — Grid + Mãos Reais:** substituir swatches abstratos por 30 mãos/braços de pessoas reais com o produto aplicado. Mais humano e inclusivo. Exige mais complexidade visual (generation step alto).
2. **V2 — Espectro Linear:** abandonar grid e usar uma única fita horizontal de shades em gradiente contínuo. Minimalista, editorial, funciona bem em 16:9.
3. **V3 — Highlight Interativo:** grid com 1-2 shades em "zoom" maior (hero swatches) e o restante menor ao redor. Cria hierarquia e destaca shade mais vendido ou novo.

## Compliance (BR)

- **CDC Art. 37:** shade mostrado no ad DEVE ser a cor real recebida pelo cliente. Diferença > 10% perceptual = propaganda enganosa. Calibrar sRGB antes de enviar.
- **Meta Ads:** imagens com muitas pessoas/rostos reais exigem consent. Se usar modelos gerados por IA, disclaimer "ilustrativo" recomendado.
- **ANVISA (produto saúde Douravita):** sabores não podem sugerir propriedade terapêutica extra ("morango antioxidante acelera resultado" é claim funcional restrito).
- **Inclusão:** se promete diversidade, entregue — representação tokenista (1 única pessoa escura entre 29 claras) gera backlash.

## Export Specs

- Formato: PNG (shades precisam de precisão de cor)
- Color space: sRGB (calibrar monitor antes)
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F237-{produto-slug}-{shade-count}-shades-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos:
- Nomes exatos e corretos de todos os shades (modelo inventa — conferir e refazer labels em vetor)
- Códigos de shade ("#02", "N30") — adicionar em Figma
- Disclaimer de variação de cor ("*cores podem variar em tela")
- Logo da marca vetorial
- URL / QR code
- Botão CTA com ícone

## Erros Comuns

1. **Shades genéricos:** se todos parecem "tons de bege", o espectador não vê amplitude. Garantir contraste real entre os extremos (do mais claro ao mais escuro).
2. **Número infla, diversidade não:** "30 TONS" mas só 4 faces reais mostradas, todas iguais. A hero band obrigatoriamente diversa ou omitir.
3. **Grid desalinhado:** swatches de tamanhos diferentes, espaçamento irregular. Grid deve ser rigoroso — é a promessa visual de "temos tudo organizado".
