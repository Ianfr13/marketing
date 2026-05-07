---
id: F455
template_version: 2.0
name: Dynamic Product Carousel
category: E-Commerce & DTC
subcategory: Retargeting & Recovery
industry: multi
ad_type: static
angles: [retargeting, personalizacao, dinamico, sortimento]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [retargeting, dynamic-product-ads, cart-recovery, cross-sell]
avoid_for: [cold-audience, single-sku, brand-awareness]
event_tags: [dpa, retargeting-dynamic, catalog-sales]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: ig_reels_cover,        reason: "Cover de Reels estática — DPA é mult-card" }
    - { id: yt_shorts_cover,       reason: "Short cover single-image — não suporta carousel" }
    - { id: taboola_feed_thumbnail, reason: "Native — multi-product display reprovado" }
    - { id: taboola_feed_square,    reason: "Native — UI de catálogo fere tom editorial" }
    - { id: taboola_midarticle,     reason: "Native — catalog sales não se encaixa" }
    - { id: yt_masthead,            reason: "16:9 — carrossel vertical quebra em masthead" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para carrossel" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — cards do carrossel ilegíveis" }
---

# Dynamic Product Carousel

Ad card estático que serve como **template/visual de cada slide** do formato DPA (Dynamic Product Ads) do Meta — cada card gerado representa 1 produto do feed, com slot padronizado para imagem, nome, preço, "de/por", tag dinâmica. Usar como base visual para o Meta renderizar centenas de variantes automaticamente via catálogo.

## Psicologia

- **Relevância personalizada:** cada viewer vê os SKUs que tocou/navegou — relevância bate criatividade em retargeting.
- **Variedade reduz fadiga:** grid de opções mantém o ad vivo mesmo após múltiplas impressões (cada impressão pode mostrar produtos diferentes).

## Visual DNA

**Paleta (uso exato):**
- Fundo do card: branco puro (#FFFFFF) ou cinza e-commerce (#F9FAFB)
- Texto principal: preto (#111827)
- Preço antigo: cinza #9CA3AF riscado
- Preço novo: preto bold ou verde-destaque #10B981
- Tag dinâmica: cor-marca ou vermelho #EF4444 para desconto
- CTA: preto com texto branco ou cor-marca

**Tipografia:**
- Nome do produto: Inter SemiBold 20-24pt, truncado em 2 linhas
- Preço principal: Inter Bold 32-40pt
- Preço antigo: Inter Medium 18-22pt
- Tag: Inter Bold caixa alta
- CTA: Inter Bold

**Iluminação do produto:** padrão **consistente e-commerce** — key light soft 45° top-left, fill 50%, soft shadow (blur 20px, 15% opacidade). Todos os cards precisam ter iluminação idêntica para formar uma série coesa.

**Fundo:** solid color chapado com **2% noise** se necessário; zero decoração — foco absoluto no produto + dados.

**Saturação:** produto em tom natural; elementos de UI chapados.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — card individual do DPA):**
1. Top-left: tag dinâmica (cor-marca) — "{DYNAMIC_TAG}" (ex: "20% OFF", "FRETE GRÁTIS", "NOVO")
2. Imagem do produto centralizada ocupando 55-60% do card
3. Abaixo da imagem: nome do produto (2 linhas max, truncar)
4. Preço antigo riscado + preço novo em destaque, em sequência horizontal ou stack vertical
5. Star-rating micro (4.8/5 com estrelas) — opcional
6. CTA base-centro "COMPRAR" ou "VER PRODUTO"

**9:16 (vertical):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-20%: Tag dinâmica + headline categoria
- 20-60%: Produto hero centralizado, maior
- 60-75%: Nome + preços
- 75-85%: Star-rating
- 85-95%: CTA full-width

**16:9:** NÃO SUPORTADO. DPA é vertical/quadrado por natureza. Para wide, usar F443 (Spec Sheet) ou F102 (Flat-Lay).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5) — template do card DPA

```nano-banana-template
Create a clean Dynamic Product Ad card template in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (card-style e-commerce layout):
- Background: pure white #FFFFFF with very subtle 2% grain, no banding, no decorative elements — this is a product card template
- Top-left corner: small rectangular {TAG_COLOR} badge with white Inter Bold uppercase text "{DYNAMIC_TAG}" (e.g. "20% OFF" / "FRETE GRÁTIS" / "NOVO")
- Center-upper: photorealistic product shot of {PRODUCT_HERO_VISUAL}, clean consistent e-commerce lighting with soft key light at 45 degrees top-left, subtle drop shadow beneath (20px blur, 15% opacity), product occupying approximately 55-60% of the card, centered and frontal
- Below product: product name "{PRODUCT_NAME}" in Inter SemiBold black, 2 lines max with truncation ellipsis
- Just below name: horizontal price row — old price "{CURRENCY_SYMBOL}{OLD_PRICE}" in Inter Medium gray #9CA3AF with diagonal strike-through, followed by new price "{CURRENCY_SYMBOL}{NEW_PRICE}" in Inter Bold black 32pt
- Optional below price: tiny star-rating row "★★★★★ {RATING}" in Inter Medium gray
- Bottom center: solid black CTA button with white Inter Bold text "{CTA_TEXT}", full-width with 40px side margins

STYLE:
- Clean marketplace card aesthetic (Amazon / Mercado Livre / Shopify-card refined), template-ready for DPA
- Uniform e-commerce product lighting — this must be reusable for 100+ SKUs
- Mobile-first legibility, scroll-stopping at thumbnail
- All typography and UI elements use solid flat colors with correct spelling mandatory
- Only the product has photographic lighting — all UI is flat vector
- Zero decoration beyond the dynamic tag; card must feel like a programmatic catalog render
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. New price
3. Product name
4. Dynamic tag
5. CTA
6. Old price + star rating

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical DPA card layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-20%): Dynamic tag pill centered + small category headline
- Middle-upper (20-60%): Product hero centered and enlarged
- Middle (60-75%): Product name + old price struck + new price large
- Lower-middle (75-85%): Optional star rating
- Lower (85-95%): Black CTA button full-width

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold label, frontal"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/fashion/tech/beauty) |
| `PRODUCT_STYLE` | sim | — | `"ecommerce-clean"` (ecommerce-clean/premium/playful) |
| `OLD_PRICE` | não | — | `"129"` |
| `NEW_PRICE` | sim | — | `"89"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` / `"€"` |
| `DYNAMIC_TAG` | sim | — | `"20% OFF"` / `"FRETE GRÁTIS"` / `"NOVO"` / `"MAIS VENDIDO"` |
| `TAG_COLOR` | não | `"#EF4444"` | `"#EF4444"` / `"#10B981"` / `"#0A2540"` |
| `RATING` | não | `"4.8"` | `"4.7"` / `"4.9"` |
| `CTA_TEXT` | não | `"COMPRAR"` | `"VER PRODUTO"` / `"ADICIONAR"` |
| `TONE` | sim | `"ecommerce-neutral"` | `"ecommerce-neutral"` / `"premium"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (frase genérica para DPA):**
```
Produtos que fazem sentido pra você. 👇

Frete grátis acima de R$ 99.
Garantia de 7 dias.
```

**Primary Text — Variação B (DPA com CTA de exploração):**
```
Vê o que combina com você.

Mais de 30 suplementos testados pela Douravita — formulações pra quem passou dos 55.

Deslize pra explorar.
```

**Primary Text — Variação C (curto / retargeting):**
```
Preços de hoje. Estoque de hoje.
Deslize 👉
```

**Título do anúncio (headline):**
- A: `{nome_produto}`
- B: `A partir de R$ {preco_mais_baixo}`
- C: `Frete grátis | Garantia 7 dias`

## Variações A/B do Formato

1. **V1 — Card com Mini-Hero Story:** adicione um micro-badge "MAIS VENDIDO ESTA SEMANA" ou "ESCOLHA DO CHEF" em cards específicos (segmentação dinâmica). Aumenta autoridade seletiva sem quebrar o template.
2. **V2 — Card Dark Mode:** troque fundo branco por preto #0A0A0A + texto branco. Template "premium dark" — funciona bem para luxury/tech mas mais difícil de ler no feed.
3. **V3 — Card com Comparação:** em cards de produtos similares, adicione micro-linha "vs concorrente" com diferencial principal. Aumenta decisão mas exige dado real por SKU.

## Compliance (BR)

- **CDC Art. 31:** preço exibido em cada card deve corresponder ao preço real do SKU na loja no momento do clique (DPA puxa do feed do Meta, sincronizar preços é crítico).
- **Meta Ads DPA:** formato nativo do Meta — aprovação automática se o catálogo estiver conforme; erros de preço no feed bloqueiam campanhas inteiras.
- **Sincronização:** promo tag ("20% OFF") no card tem que bater com o desconto real no feed — discrepância reprova.
- **Produto saúde (Douravita):** nome do produto ok; sem claim terapêutico nos campos de título do feed.

## Export Specs

- Formato: PNG obrigatório para template (compressão JPG borra preço pequeno)
- Color space: sRGB
- Peso máx: 800 KB por card (DPA penaliza pesados)
- DPI: 72 (web)
- Nome do arquivo: `F455-{brand-slug}-dpa-template-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva / via feed do Meta:
- Seta/ícone do botão CTA
- Logo da marca em miniatura
- Termos legais (no overlay do Meta, não no card)
- URL do SKU (gerado pelo feed)
- Preços e nomes dinâmicos (injeção programática via catálogo Meta)
- Ícone de favorito/wishlist (UI do Meta cuida)

## Erros Comuns

1. **Iluminação inconsistente entre cards:** com 100 SKUs, qualquer variação quebra a série. Padronize pipeline de foto/rendering.
2. **Nome do produto longo sem truncamento:** quebra o layout e mata hierarquia. Sempre truncar em 2 linhas com ellipsis.
3. **Tag dinâmica inventada:** promo label precisa vir do feed. Tag "hardcoded" no template vira "20% OFF" em todos os cards — incluindo os sem desconto = reprovação.
