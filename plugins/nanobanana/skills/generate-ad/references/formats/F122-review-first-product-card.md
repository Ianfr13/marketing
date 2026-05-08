---
id: F122
template_version: 2.0
name: Review-First Product Card
category: E-Commerce & DTC
subcategory: Social Proof
industry: multi
ad_type: static
angles:
- social-proof
- authority
- conversao
- confianca
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- retargeting
- social-proof
- reducao-atrito
avoid_for:
- premium-luxo
- cold-audience
- b2b-enterprise
event_tags: []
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
  - id: taboola_feed_square
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: 16:9 native — formato é feed-first vertical
  - id: taboola_midarticle
    reason: Native editorial prefere foto livre de selos
  - id: yt_masthead
    reason: 16:9 não comporta hierarquia estrelas+produto
  - id: gdn_leaderboard
    reason: 728x90 — estrelas ficam ilegíveis
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para review+CTA
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res — estrelas e texto de review perdem nitidez
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  TEXT_PRIMARY: '#1A1A2E'
  ACCENT: '#FFB800'
  TEXT_PRIMARY_2: '#6B7280'
  TEXT_MUTED: '#374151'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, soft diffused key
  light from top-left at 45 degrees, subtle specular highlights, drop shadow at 60
  degrees with 15% opacity and 30px blur, product occupying 35% of frame width, calm
  commercial look, premium but approachable
template_text_defaults:
  ACCENT: '#F59E0B'
  RATING_SCORE: '4.9'
  REVIEW_COUNT: '12.847'
  REVIEW_QUOTE: Voltei a subir escada sem reclamar. — Maria, 62
  TEXT_MUTED: '#94A3B8'
  TEXT_PRIMARY: '#FFFFFF'
  TEXT_PRIMARY_2: '#E2E8F0'
---

# Review-First Product Card

Anúncio estático onde a avaliação (estrelas e número de reviews) é o elemento HERO, maior que o próprio produto. Funciona como "prova social antes de tudo" — ideal para converter audiências mornas/quentes em retargeting e reduzir desconfiança inicial em produtos de saúde, beleza e bens de consumo.

## Psicologia

- **Prova social quantificada:** 93% dos consumidores leem reviews antes de comprar; estrelas amarelas são processadas pré-atenção, antes do cérebro ler o headline.
- **Autoridade de multidão:** o número de reviews ("+12 mil avaliações") transforma produto desconhecido em "opção segura que todo mundo já validou".

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white com textura sutil (#F8F9FA) ou branco puro (#FFFFFF)
- Headings: azul-noite (#1A1A2E)
- Texto secundário: azul-aço (#16213E)
- CTA: vermelho-coral (#E94560) com texto branco
- Estrelas: amarelo-review (#FFB800 a #FFC940), 5 estrelas preenchidas
- Badge "+X reviews": cinza-claro (#E5E7EB) com texto escuro

**Tipografia:**
- Nota numérica ("4,9"): Montserrat Black 120-180pt — maior elemento da imagem
- Headline: Montserrat Bold 36-48pt caixa alta
- Snippet de review: Open Sans Italic 18-24pt
- CTA: Montserrat Bold 20-24pt caixa alta

**Iluminação do produto:** soft key light a 45° vinda do topo-esquerda, luz **suave/difusa** (produto parece confiável, não promocional). Specular highlight mínimo. Drop shadow sutil: ângulo 60°, blur 30px, preto 15% opacidade.

**Fundo:** solid off-white ou levíssimo gradiente radial que destaca o produto no centro. Sem ruído saturado — formato é "calmo", oposto do F121.

**Saturação:** baixa-média. O amarelo das estrelas é a única cor com alta saturação para guiar o olho.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 15%: Headline curto em azul-noite (máx 6 palavras)
2. 15-40%: 5 estrelas amarelas GIGANTES ocupando 25% da largura + nota numérica (ex: "4,9") em Black, lado a lado
3. Abaixo das estrelas: "+{REVIEW_COUNT} avaliações" em cinza, fonte menor
4. 40-75%: Produto hero centralizado, 35% da largura, iluminação suave
5. 75-90%: Snippet de review curto entre aspas, itálico, máx 12 palavras
6. 90-100%: CTA vermelho-coral retangular

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px (profile bar) e bottom 250px (nav)
- Top 15%: Headline
- 15-35%: 5 estrelas amarelas enormes + nota numérica em linha
- 35-40%: "+{REVIEW_COUNT} avaliações"
- 40-70%: Produto hero centralizado
- 70-85%: Snippet de review em card branco com sombra sutil
- 85-95%: CTA

**16:9:** NÃO SUPORTADO. A hierarquia "estrelas HERO + produto HERO" quebra em wide. Para placements horizontais use F125 ou F131 adaptados.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Review-First Product Card ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: clean {BG_PRIMARY} with subtle soft radial gradient behind the product, minimal 3% grain texture, calm and trustworthy atmosphere
- Top 15%: short headline "{HEADLINE}" in uppercase Montserrat Bold, {TEXT_PRIMARY}, max 6 words, centered
- 15-40% zone: massive 5-star rating row in vivid golden {ACCENT}, each star solid flat shape, occupying 30% of the frame width; adjacent to the stars, oversized numerical score "{RATING_SCORE}" in Montserrat Black, same navy color, 140pt equivalent
- Just below stars: text "+{REVIEW_COUNT} avaliações" in {TEXT_PRIMARY_2}, Open Sans Regular, 20pt
- Center 40-75%: {HERO_SCENE}
- 75-90%: short review quote "{REVIEW_QUOTE}" in italic Open Sans 20pt, {TEXT_MUTED}, centered, with subtle opening and closing quotation marks
- Bottom 90-100%: {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}", clean typography only, no icon inside button

STYLE:
- Clean editorial commercial design, trustworthy and calm, not promotional/aggressive
- All text elements use solid flat colors with correct spelling mandatory
- Only the hero product has photographic lighting — all UI elements are flat vector shapes
- Stars and rating score are the HERO, even bigger than the product
- Low saturation everywhere except the yellow stars and coral CTA
- Scroll-stopping at Instagram thumbnail size (~200px tall)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Five-star row + numerical rating
2. Product hero
3. Headline
4. Review quote
5. CTA
6. Review count badge (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): Headline "{HEADLINE}", navy bold uppercase, centered
- 20-40%: 5-star row in golden yellow side by side with numerical score "{RATING_SCORE}" in Montserrat Black
- 40-45%: "+{REVIEW_COUNT} avaliações" in small gray text
- 45-72%: Product hero centered and enlarged, same soft lighting specs
- 72-88%: Review quote "{REVIEW_QUOTE}" in italic inside a white card with soft shadow
- 88-95%: CTA coral red full-width

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label reading DOURAVITA CREATINA 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/beauty/tech/fashion/food/home) |
| `PRODUCT_STYLE` | sim | `"premium"` | `"minimalist"` / `"premium"` / `"playful"` |
| `RATING_SCORE` | sim | `"4,9"` | `"4,8"` / `"4,9"` / `"5,0"` (mínimo 4,5) |
| `REVIEW_COUNT` | sim | — | `"12.453"` |
| `HEADLINE` | sim | — | `"O SUPLEMENTO\nMAIS AVALIADO"` |
| `REVIEW_QUOTE` | sim | — | `"Senti a diferença em duas semanas."` |
| `CTA_TEXT` | não | `"VER AVALIAÇÕES"` | `"COMPRAR AGORA"` / `"CONFERIR REVIEWS"` |
| `TONE` | sim | `"trustworthy"` | `"trustworthy"` / `"premium"` / `"approachable"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#0F5132"` (substitui o coral do CTA) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (foco em números):**
```
12 mil pessoas já avaliaram. Nota média 4,9.

A Creatina Douravita 300g virou referência entre quem leva suplementação a sério.

✅ Pureza laboratorial testada
✅ Rende até 90 dias
✅ Garantia de 30 dias ou seu dinheiro de volta

Ler os reviews antes de decidir.
```

**Primary Text — Variação B (prova-social narrativa):**
```
"Senti a diferença na academia em 2 semanas. Comprei o 3º pote."

Esse é um review entre 12.453 — e 97% são 4 ou 5 estrelas.

Se ainda está em dúvida sobre qual creatina começar, começa pela mais avaliada.
```

**Primary Text — Variação C (direta):**
```
Nota 4,9 de 12.453 clientes. Só isso.

Creatina Douravita 300g — clique e veja os reviews você mesmo.
```

**Título do anúncio (headline):**
- A: `Nota 4,9 em 12 mil avaliações`
- B: `A Creatina mais avaliada do BR`
- C: `12.453 reviews não mentem`

## Variações A/B do Formato

1. **V1 — Print de Review Real:** substituir o card estilizado por screenshot real de review do Mercado Livre/Shopee com tarja identificatória. Percepção de autenticidade aumenta, mas compliance Meta exige autorização do autor.
2. **V2 — Grid de 3 Reviews:** em vez de 1 snippet grande, mostrar 3 reviews curtos em colunas verticais, cada um com nome + estrelas + frase. Ideal para quando a variedade de casos vence o peso único.
3. **V3 — Paleta Dark:** fundo preto (#0A0A0A), estrelas amarelas sobre fundo escuro ganham +40% de contraste. Use para `PRODUCT_STYLE: premium` (Apple-like).

## Compliance (BR)

- **CDC + Art. 37:** reviews e número de avaliações devem ser verificáveis. Se o produto foi relançado, não agregue reviews de versão anterior sem ressalva.
- **Meta Ads:** screenshot de review com nome/foto real exige autorização do autor. Usar apenas iniciais + primeira letra do sobrenome reduz risco.
- **ANVISA (saúde):** para suplementos Douravita, o snippet de review não pode conter claim de cura ou emagrecimento ("me curou", "emagreci 10kg"). Preferir reviews sobre experiência ("senti mais energia", "gostei do sabor").

## Export Specs

- Formato: PNG (preferido para texto nítido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F122-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve gerar estes elementos — adicione em overlay via Figma/Canva:
- Selos de origem de review (Google, Trustpilot, Mercado Livre)
- Logo da marca em miniatura (rodapé)
- QR code para página de reviews
- Termos legais em fonte pequena ("*média baseada em reviews verificados")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Estrelas pequenas:** se não ocupam ≥25% da largura, formato perde o "review-first" e vira apenas "product card comum". Aumente tipograficamente.
2. **Nota abaixo de 4,5:** abaixo disso o formato prejudica em vez de ajudar — prefira outro anúncio (F121 preço, F131 bundle) até acumular avaliações suficientes.
3. **Review quote genérico:** "produto ótimo, recomendo" não persuade. Escolha quote com especificidade ("em 2 semanas", "comprei o 3º pote", "melhor que a marca X").
