---
id: F454
template_version: 2.0
name: Browse Abandonment / Category Reminder
category: E-Commerce & DTC
subcategory: Retargeting & Recovery
industry: multi
ad_type: static
angles:
- retargeting
- descoberta
- lembrete-categoria
- curadoria
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- retargeting
- category-recovery
- cross-product-discovery
- mofu-conversion
avoid_for:
- cold-audience
- single-sku
- premium-luxo
event_tags:
- browse-retargeting
- category-push
- dynamic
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
    reason: Native — grid multi-produto parece catálogo
  - id: taboola_feed_square
    reason: Native — UI de e-commerce reprovada
  - id: taboola_midarticle
    reason: Native — retargeting explícito fere diretriz
  - id: yt_masthead
    reason: 16:9 — grid de 4-6 produtos ilegível em masthead
  - id: yt_shorts_cover
    reason: Grid multi-produto perde legibilidade em 9:16 curto
  - id: gdn_leaderboard
    reason: 728x90 — grid não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — idem
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — produtos do grid ficam borrados
template_color_defaults:
  BG_PRIMARY: '#FFFFFF'
  BG_SECONDARY: '#F9FAFB'
  TEXT_PRIMARY: '#0A2540'
  BORDER: '#E5E7EB'
  BADGE_BG: '#FACC15'
  BADGE_TEXT: '#000000'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
---

# Browse Abandonment / Category Reminder

Anúncio estático para quem navegou uma categoria mas não clicou em produto específico — grid de 4-6 produtos da categoria + headline estilo "que tal um desses?" + CTA de exploração. Usar para reativar viewers de LP/categoria, mostrar sortimento, converter mofu via variedade.

## Psicologia

- **Curadoria reduz paralisia:** viewer que desistiu provavelmente travou em excesso de opções; grid curado de 4-6 dá escolha limitada e gerenciável.
- **Discovery reforçado:** cérebro associa "categoria X" a "eu estava pesquisando" — o ad atua como continuação natural da sessão.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco limpo (#FFFFFF) ou cinza-suave (#F9FAFB)
- Texto principal: preto (#111827)
- Headline categoria: cor-marca (para Douravita: #0A2540)
- Cards de produto: fundo branco com borda cinza-fina (#E5E7EB)
- Preço: preto bold; badge "MAIS VENDIDO" em amarelo #FACC15
- CTA: preto sólido com texto branco

**Tipografia:**
- Headline: Montserrat Bold 36-44pt
- Nome da categoria: Inter Bold caixa alta
- Nome do produto no card: Inter Medium 14-16pt
- Preço: Inter Bold 18-22pt
- CTA: Inter Bold

**Iluminação dos produtos (grid):** iluminação consistente entre cards — todos com mesmo key light 45° top-left, soft shadow leve. Uniformidade comunica "catálogo premium".

**Fundo:** solid color com **2% noise** para evitar banding; cards com **soft elevation shadow** (blur 18px, 12% opacidade) para separação visual.

**Saturação:** produtos em tom natural; elementos de UI em cor chapada.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top-center: headline "EXPLORE {CATEGORY_NAME}" + subheadline com curadoria
2. Grid 2 colunas x 3 linhas (4:5) ou 2x2 (1:1) com 4-6 produtos
3. Cada card: foto do produto, nome truncado em 2 linhas, preço
4. Badge "MAIS VENDIDO" em 1-2 cards (amarelo top-left)
5. Micro-copy subtle "e +{REMAINING_COUNT} outros" abaixo do grid
6. CTA retangular base-centro: "VER TODA A COLEÇÃO"

**9:16 (vertical — ig_stories, fb_stories, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-22%: Headline categoria
- 22-85%: Grid 2 colunas x 3 linhas (6 produtos) ocupando maioria do frame
- 85-95%: CTA full-width
- Micro-copy "+N outros" acima do CTA

**16:9:** NÃO SUPORTADO. Grid 2×3 ou mais quebra em wide. Usar F455 (Dynamic Product Carousel).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a browse-abandonment category reminder ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}'s {CATEGORY_NAME} category.

COMPOSITION (horizontal layout, product-grid curation):
- Background: clean {BG_PRIMARY} (or {BG_SECONDARY}) with very subtle 2% grain, no banding
- Top-center: headline "EXPLORE {CATEGORY_HEADLINE}" in Montserrat Bold {TEXT_PRIMARY}, uppercase, 2 lines max
- Just below headline: subheadline "{CURATION_LINE}" in Inter Regular dark gray, centered, e.g. "{PRODUCT_COUNT} escolhidos pra você"
- Main area: product grid with {GRID_ROWS} rows × {GRID_COLS} columns = {TOTAL_PRODUCTS} cards, each card contains:
  * Photorealistic product shot of one {CATEGORY_PRODUCT_TYPE} against clean white, consistent 45-degree top-left key lighting across all cards, subtle card elevation shadow (18px blur, 12% opacity)
  * Product name "{PRODUCT_LABEL_N}" in Inter Medium black 14pt, 2 lines max, truncated with ellipsis
  * Price "{CURRENCY_SYMBOL}{PRICE_N}" in Inter Bold black 18pt
  * Thin border {BORDER} around the card, rounded corners 8px
- On 1-2 cards (first row): small {BADGE_BG} rectangular top-left badge with {BADGE_TEXT} bold text "MAIS VENDIDO"
- Below grid: micro-copy "e +{REMAINING_COUNT} outros no site" in Inter Regular gray
- Bottom center: solid {CTA_BG} rectangular CTA button with white Inter Bold text "{CTA_TEXT}"

STYLE:
- Clean e-commerce catalog aesthetic, marketplace / PDP-grid feel
- Uniform product lighting across the grid — all cards look like they belong to the same shoot
- Mobile-first legibility, scroll-stopping
- All typography and UI elements use solid flat colors with correct spelling mandatory
- Only the products have photographic lighting — all UI is flat vector
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product grid (first row especially)
2. Category headline
3. CTA
4. "MAIS VENDIDO" badges
5. Subheadline + remaining count micro-copy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-22%): Headline "EXPLORE {CATEGORY_HEADLINE}" + subheadline
- Middle (22-85%): Product grid 2 columns × 3 rows = 6 cards, uniform lighting
- Lower (85-95%): Black CTA button full-width
- Below CTA: "+N outros" micro-copy

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/fashion/tech/beauty) |
| `PRODUCT_STYLE` | sim | — | `"catalog-clean"` (catalog-clean/premium/minimalist) |
| `CATEGORY_NAME` | sim | — | `"suplementos de longevidade"` |
| `CATEGORY_HEADLINE` | sim | — | `"LONGEVIDADE"` / `"PROTEÍNA"` |
| `CATEGORY_PRODUCT_TYPE` | sim | — | `"supplement jar or bottle, dark brand packaging with gold label"` |
| `CURATION_LINE` | sim | — | `"6 escolhidos pra quem passou dos 55"` |
| `PRODUCT_COUNT` | sim | `"6"` | `"4"` / `"5"` / `"6"` |
| `GRID_ROWS` | sim | `"3"` | `"2"` / `"3"` |
| `GRID_COLS` | sim | `"2"` | `"2"` / `"3"` |
| `TOTAL_PRODUCTS` | sim | `"6"` | `"4"` / `"6"` |
| `PRODUCT_LABEL_N` | sim | — | `"Creatina 300g"` / `"Magnésio Dimalato"` |
| `PRICE_N` | sim | — | `"89"` / `"65"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `REMAINING_COUNT` | não | `"12"` | `"24"` / `"50"` |
| `CTA_TEXT` | não | `"VER COLEÇÃO"` | `"VER TODOS"` / `"EXPLORAR CATEGORIA"` |
| `TONE` | sim | `"curated-friendly"` | `"curated-friendly"` / `"premium-catalog"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (curadoria amigável):**
```
Você deu uma olhada na nossa categoria de longevidade. 👀

Separei aqui os 6 mais pedidos pra quem passou dos 55:

✅ Creatina 300g (R$ 89) — o campeão
✅ Magnésio Dimalato (R$ 65)
✅ Colágeno + Vit C (R$ 59)
✅ Coenzima Q10 (R$ 72)
✅ Multivitamínico 55+ (R$ 85)
✅ Ômega 3 TG (R$ 99)

Ver a coleção completa no link.
```

**Primary Text — Variação B (desafio do cliente):**
```
Não precisa tomar tudo. Só 2 ou 3 fazem diferença.

Nossa curadoria de longevidade 55+ tem 6 suplementos que cobrem 90% das carências dessa fase:

energia, cognição, articulação, sono, imunidade, coração.

Escolhe o teu e começa.
```

**Primary Text — Variação C (direto):**
```
6 suplementos. Pra quem passou dos 55.
A partir de R$ 59.

Vê a coleção. 👇
```

**Título do anúncio (headline):**
- A: `Longevidade 55+ | 6 escolhidos`
- B: `A curadoria Douravita`
- C: `Explore a coleção completa`

## Variações A/B do Formato

1. **V1 — Best-Sellers Ranking:** numere os cards 1-6 estilo "top 6" e adicione número grande em cada card. Mais competitivo, quebra paralisia por ranking social. Reduz percepção de "curadoria pessoal".
2. **V2 — Category with Faces:** inclua 2-3 mini retratos de "quem usa" na parte superior (avatares circulares) para humanizar a curadoria. Aumenta social proof mas também a complexidade do grid.
3. **V3 — Sorted by Use-Case:** divida o grid em 2 seções ("PARA ENERGIA" / "PARA SONO") com 3 produtos em cada. Mais navegacional, melhor para cross-sell dentro da categoria.

## Compliance (BR)

- **CDC:** preços de cada card devem ser os praticados; "MAIS VENDIDO" precisa ter base real (top de vendas do mês).
- **Meta Ads:** retargeting de categoria é amplamente aprovado, desde que não mencione "você olhou X" de forma invasiva.
- **LGPD:** retargeting por navegação exige cookie consent; preferir linguagem genérica no criativo.
- **Produto saúde (Douravita):** nomes de produtos ok; sem claim terapêutico por card.

## Export Specs

- Formato: PNG obrigatório (grid 6-cell precisa nitidez) ou JPG 92% se peso estourar
- Color space: sRGB
- Peso máx: 1.3 MB (grid é pesado)
- DPI: 72 (web)
- Nome do arquivo: `F454-{brand-slug}-{category-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code da categoria
- Logo da marca em miniatura
- Termos legais do sortimento
- URL curto da categoria
- Ícones específicos por card (podem ser gerados, mas revisar)

## Erros Comuns

1. **Grid com iluminação inconsistente:** cards de origem diferente viram colagem amadora. Iluminação deve ser uniforme entre todos.
2. **Mais de 6 produtos:** grid fica ilegível em thumb. Máximo 6 no 4:5, 4 no 1:1.
3. **Headline genérica ("VEJA NOSSOS PRODUTOS"):** perde o gatilho de continuidade. Deve citar a categoria específica que foi navegada.
