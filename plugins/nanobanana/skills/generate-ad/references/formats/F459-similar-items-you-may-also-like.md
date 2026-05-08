---
id: F459
template_version: 2.0
name: Similar Items / You May Also Like
category: E-Commerce & DTC
subcategory: Retargeting & Remarketing
industry: multi
ad_type: static
angles:
- recomendacao
- descoberta
- cross-sell
- retargeting
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: false
generation_steps: 1
best_for:
- retargeting
- cross-sell
- aumento-ticket-medio
- reengajamento
avoid_for:
- premium-luxo
- cold-audience
- brand-awareness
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — grade com múltiplos produtos viola padrão editorial
  - id: taboola_midarticle
    reason: Native — parece template retail, não conteúdo
  - id: yt_masthead
    reason: 16:9 — grid de produtos não traduz em wide
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para 3+ thumbnails
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: gdn_leaderboard
    reason: 728x90 — grid precisa de altura
  - id: fb_right_column
    reason: Low-res — thumbnails ficam ilegíveis
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  TEXT_PRIMARY: '#1A1A2E'
  BORDER: '#E5E7EB'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
  BADGE_TEXT: '#000000'
---

# Similar Items / You May Also Like

Anúncio estático de recomendação que exibe o produto recém-visualizado ao lado de 2-4 similares em grid curado. Usar em retargeting quente de carrinho abandonado ou visita sem compra, quando o objetivo é expandir o leque de consideração sem forçar desconto.

## Psicologia

- **Descoberta assistida:** o cérebro relaxa quando a escolha já foi pré-filtrada; reduz fricção de decisão em audiência que hesitou.
- **Prova de categoria:** ver múltiplas opções semelhantes valida que a categoria é legítima e reforça que o usuário está no lugar certo.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco quebrado (#F8F9FA) com leve textura papel
- Headings: azul escuro (#1A1A2E)
- Texto de apoio: cinza grafite (#16213E)
- CTA: rosa/vermelho accent (#E94560) com texto branco
- Separadores de grid: cinza claro (#E5E7EB)

**Tipografia:**
- Headline: Montserrat Bold 40pt caixa alta leve
- Nome de produto no grid: Open Sans SemiBold 22pt
- Preço por item: Inter Bold 26pt
- CTA: Montserrat Bold 24pt

**Iluminação do produto:** key light soft-box a 45° topo-esquerda, luz difusa para uniformidade entre os 3-4 produtos (todos devem parecer iluminados igual). Drop shadow individual sob cada item: ângulo 45°, blur 12px, preto 20%.

**Fundo:** flat com 2% noise, separadores verticais sutis entre thumbnails (linha 1px #E5E7EB).

**Saturação:** produtos em tom natural; headline e CTA com saturação alta para hierarquia.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 15%: headline "VOCÊ TAMBÉM VAI GOSTAR" + subtítulo pequeno
2. Meio 15-75%: grid 2x2 (ou linha de 3) com produtos similares, cada um com foto + nome + preço
3. Selo "NOVO" ou "MAIS VENDIDO" em badge pequeno sobre 1-2 itens
4. Base 75-90%: CTA retangular full-width rosa
5. Rodapé 90-100%: frase de apoio ("Frete grátis acima de R$ 99")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: headline
- 25-75%: stack vertical de 3 produtos em cards individuais (um embaixo do outro)
- 75-88%: CTA full-width
- 88-100%: frase de apoio

**16:9:** NÃO SUPORTADO. Grid perde altura e os produtos ficam ilegíveis. Usar F125 (banner horizontal de oferta única) para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean e-commerce "You may also like" recommendation ad in {ASPECT_RATIO} aspect ratio.

COMPOSITION (horizontal grid layout):
- Background: {BG_PRIMARY} with subtle 2% paper grain texture
- Top 15%: headline "{HEADLINE}" centered in {TEXT_PRIMARY}, Montserrat Bold uppercase, plus small gray subtitle "{SUBHEADLINE}" underneath
- Middle 15-75%: curated grid of {GRID_COUNT} similar {PRODUCT_CATEGORY} products arranged as {GRID_LAYOUT}, each product on its own flat white tile with 1px {BORDER} divider between tiles
- Each product tile contains: photorealistic top-down or 3/4 shot of {PRODUCT_VARIANT_VISUAL}, centered in tile, soft 45 degree key light with diffused fill, individual drop shadow 45 degrees 20% opacity 12px blur, product name below in Open Sans SemiBold dark navy, price "{CURRENCY_SYMBOL}{PRICE}" below name in Inter Bold
- Small corner badge on 1-2 of the tiles: circular or rectangular tag reading "{BADGE_TEXT}" in bright accent color
- Bottom 75-90%: full-width rectangular CTA button in accent {CTA_BG} with white bold text "{CTA_TEXT}", clean flat typography
- Bottom 90-100%: supportive microcopy "{SUPPORT_LINE}" in gray italic

STYLE:
- Clean e-commerce catalog aesthetic, Amazon/Shopify-style curation
- All products lit identically so the grid reads as a uniform set
- Flat UI elements, photographic products, high contrast text
- Mobile-first legibility, scannable at thumbnail size
- Correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product grid (hero recommendations)
2. Headline
3. CTA
4. Badges
5. Support microcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): headline "{HEADLINE}" centered, navy bold uppercase
- Middle (25-75%): three stacked product cards one below another, each taking full width, same lighting specs, product name + price to the right of each product shot
- Lower (75-88%): CTA button full-width accent pink with white text
- Bottom (88-100%): support microcopy line

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `HEADLINE` | sim | `"VOCÊ TAMBÉM VAI GOSTAR"` | `"ITENS QUE COMBINAM COM VOCÊ"` |
| `SUBHEADLINE` | sim | `"Selecionados com base no seu interesse"` | `"Baseado no seu último acesso"` |
| `GRID_COUNT` | sim | `"4"` | `"3"` / `"4"` |
| `GRID_LAYOUT` | sim | `"2x2 grid"` | `"2x2 grid"` / `"1x3 row"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/beauty/tech/fashion/food/home) |
| `PRODUCT_VARIANT_VISUAL` | sim | — | `"variety of supplement jars in matte black and gold foil labels"` |
| `PRODUCT_STYLE` | sim | — | `"premium"` (minimalist/retro/premium/luxury/playful) |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `PRICE` | sim | — | `"89"` / `"129"` |
| `BADGE_TEXT` | não | `"MAIS VENDIDO"` | `"NOVO"` / `"TOP 10"` |
| `SUPPORT_LINE` | não | `"Frete grátis acima de R$ 99"` | `"Garantia de 30 dias"` |
| `CTA_TEXT` | sim | `"VER TODOS OS ITENS"` | `"EXPLORAR COLEÇÃO"` |
| `TONE` | sim | `"helpful"` | `"helpful"` / `"curatorial"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (descoberta helpful):**
```
Já que você olhou a Creatina, talvez goste desses aqui também. 👇

Selecionamos 4 suplementos que a galera que compra creatina normalmente leva junto:

✅ Multivitamínico (cobre o que a dieta esquece)
✅ Magnésio + Zinco (recuperação + imunidade)
✅ Colágeno + Vitamina C (articulação)
✅ Vitamina D3 (reposição diária)

Tudo com frete grátis acima de R$ 99.
```

**Primary Text — Variação B (curadoria de categoria):**
```
Curadoria da semana: 4 suplementos que andam juntos.

A gente cruzou os pedidos dos últimos 90 dias e viu que quem leva creatina leva também pelo menos 1 desses 4. Dá uma olhada antes de fechar o carrinho.
```

**Primary Text — Variação C (reengajamento direto):**
```
Você olhou a Creatina ontem — separamos 3 que combinam.

Mesma qualidade, mesma pureza laboratorial, mesmo frete. Escolhe o seu e fechamos tudo numa só entrega.
```

**Título do anúncio (headline):**
- A: `Itens que combinam com você`
- B: `Selecionados pra você`
- C: `Você também vai gostar`

## Variações A/B do Formato

1. **V1 — Polaroid Stack:** thumbnails em estilo polaroid levemente giradas e sobrepostas, mais orgânico e menos "catálogo". Ideal para marca jovem.
2. **V2 — Row Horizontal:** 3 produtos em linha única (em vez de grid 2x2), headline dominante à esquerda. Usa menos altura, ideal quando o produto hero é alto.
3. **V3 — Highlighted Pick:** um produto maior em destaque (60% do espaço) + 2 menores ao lado com tag "você também pode gostar". Hierarquia mais clara, converte melhor em audiência hot.

## Compliance (BR)

- **CDC Art. 31:** preços mostrados no grid devem corresponder ao valor efetivamente praticado no site. Nunca mostre preço abaixo do real para atrair clique.
- **Meta Ads:** grid com 4+ produtos pode ser lido como "texto excessivo" pelo algoritmo se cada tile tiver nome+preço+badge. Manter tipografia generosa, preferir 3 tiles em dúvida.
- **Produto saúde (Douravita):** suplementos no grid não podem exibir alegações terapêuticas no próprio tile ("trata cansaço", "cura insônia"). Manter apenas nome do produto e preço.

## Export Specs

- Formato: PNG (preferido para manter nitidez das thumbnails) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F459-{produto-hero-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- QR code
- Logo da marca em miniatura no rodapé
- Termos legais em fonte pequena
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Iluminação inconsistente entre tiles:** se cada produto aparece com luz diferente, o grid quebra e parece fotomontagem amadora. Forçar mesma key direction em todos.
2. **Grid apertado demais:** sem espaço de respiro entre tiles, vira "sopa de thumbnails". Manter no mínimo 24px de gutter.
3. **Headline competindo com o grid:** se o título é muito grande, o usuário não olha os produtos. Priorizar grid como hero, headline discreta.
