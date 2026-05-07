---
id: F452
template_version: 2.0
name: Price Drop on Viewed Item
category: E-Commerce & DTC
subcategory: Retargeting & Recovery
industry: multi
ad_type: static
angles: [retargeting, price-drop, ancoragem, fomo]
funnel_stages: [bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, retargeting, price-sensitive, view-to-purchase]
avoid_for: [cold-audience, brand-awareness, premium-luxo, tofu]
event_tags: [retargeting-price, dynamic-pricing, flash-drop]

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
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — price-drop viola tom editorial" }
    - { id: taboola_feed_square,    reason: "Native — UI retail reprovada" }
    - { id: taboola_midarticle,     reason: "Native — retargeting explícito fere diretriz" }
    - { id: yt_masthead,            reason: "16:9 — hierarquia de preço não cabe em wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para arrow + preço velho+novo" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — preço pequeno perde legibilidade" }
---

# Price Drop on Viewed Item

Anúncio estático de retargeting específico de "o item que você viu ficou mais barato" — mockup do produto + seta gráfica caindo + comparação preço antes/depois em hierarquia muito clara. Usar para reativar viewers de PDP que não adicionaram ao carrinho, audiência price-sensitive warm.

## Psicologia

- **Ancoragem ressignificada:** o cérebro já formou referência de preço na visita; o drop ativa "oportunidade perdida se não agir".
- **Surpresa positiva + FOMO:** a mudança entre "vi ontem" e "agora está mais barato" gera sensação de sorte/privilegio temporário.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco limpo (#FFFFFF) ou cinza e-commerce (#F9FAFB)
- Texto principal: preto (#111827)
- Preço antigo: cinza médio #9CA3AF riscado
- Preço novo: verde-destaque (#10B981) ou cor-marca
- Seta "caindo": vermelho-alerta #EF4444 ou verde-economia #10B981
- Tag "PREÇO BAIXOU": amarelo #FACC15 sólido com texto preto
- CTA: preto sólido com texto branco

**Tipografia:**
- Headline: Inter Bold 28-36pt
- Preço novo: Inter Black 64-80pt (elemento dominante)
- Preço antigo: Inter Medium 28-36pt
- Tag "PREÇO BAIXOU": Inter Bold caixa alta
- CTA: Inter Bold

**Iluminação do produto:** key light soft 45° top-left, fill 40%, **marketplace shadow** (blur 22px, 18% opacidade). Produto frontal/ortogonal, apresentação PDP clean.

**Fundo:** solid color com **2% noise**; elemento gráfico de seta grande atrás do preço para reforçar direção de queda.

**Saturação:** produto em tom natural; seta e tag em cor chapada vibrante.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top-left: tag pill "PREÇO BAIXOU" em amarelo
2. Produto hero à esquerda-centro (38% largura)
3. À direita: preço antigo riscado no topo, seta grande verde/vermelha descendo no meio, preço novo dominante abaixo
4. Savings callout: "você economiza R${X}" em cor-accent pequeno
5. Badge top-right: "{TIME_WINDOW}" (ex: "queda nas últimas 24h")
6. CTA retangular base: "COMPRAR AGORA"
7. Micro-copy de escassez opcional abaixo do CTA

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-22%: Tag "PREÇO BAIXOU" centered + headline curta
- 22-50%: Produto hero centralizado
- 50-70%: Preço antigo riscado em cima, seta gigante no meio, preço novo grande embaixo
- 70-80%: Savings callout
- 80-92%: CTA full-width
- 92-98%: Micro-copy escassez

**16:9:** NÃO SUPORTADO. Hierarquia vertical de preço antigo/seta/preço novo exige altura. Usar F125 (Price-Drop Banner Horizontal) para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a price-drop retargeting ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} showing that the previously-viewed item is now cheaper.

COMPOSITION (horizontal layout):
- Background: clean white #FFFFFF with very subtle 2% grain, no banding
- Top-left: yellow #FACC15 pill-shaped tag with black Inter Bold uppercase text "PREÇO BAIXOU"
- Left-center (38% width): photorealistic product shot of {PRODUCT_HERO_VISUAL}, clean marketplace-style lighting with soft key light at 45 degrees top-left and soft drop shadow (22px blur, 18% opacity), product frontal and level
- Right-center vertical block:
  * Top: old price "{CURRENCY_SYMBOL}{OLD_PRICE}" in Inter Medium gray #9CA3AF with diagonal strike-through, 32pt
  * Middle: large downward arrow graphic, thick, in green #10B981 (or red if dramatic), 120pt tall, slightly behind the price
  * Bottom: new price "{CURRENCY_SYMBOL}{NEW_PRICE}" in Inter Black solid green #10B981, 72pt, dominant
- Below new price: small savings callout "VOCÊ ECONOMIZA {CURRENCY_SYMBOL}{SAVINGS_AMOUNT}" in Inter SemiBold dark gray
- Top-right corner: rectangular black #111827 badge with white Inter Bold text "{TIME_WINDOW}" (e.g. "QUEDA NAS ÚLTIMAS 24H")
- Bottom center: solid black #111827 rectangular CTA button with white Inter Bold text "{CTA_TEXT}"
- Below CTA: micro-copy "{SCARCITY_LINE}" in gray Inter Regular 14pt

STYLE:
- Clean e-commerce retargeting aesthetic, price-focused, data-driven look
- Mobile-first legibility, scroll-stopping at thumbnail
- All text elements use solid flat colors with correct spelling mandatory
- Only the product has photographic lighting — all UI elements and arrow are flat vector
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. New price (dominant)
2. Product hero
3. Old price + arrow
4. "PREÇO BAIXOU" tag
5. CTA
6. Savings callout + scarcity

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-22%): Yellow "PREÇO BAIXOU" pill tag centered
- Middle-upper (22-50%): Product hero centered
- Middle (50-70%): Old price small struck through, large downward green arrow in the middle, new price large below in green
- Lower-middle (70-80%): Savings callout
- Lower (80-92%): Black CTA full-width
- Bottom (92-98%): Scarcity micro-copy

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold label, frontal shot"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/tech/fashion/home) |
| `PRODUCT_STYLE` | sim | — | `"ecommerce-clean"` (ecommerce-clean/premium/minimalist) |
| `OLD_PRICE` | sim | — | `"129"` |
| `NEW_PRICE` | sim | — | `"89"` |
| `SAVINGS_AMOUNT` | sim | — | `"40"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` / `"€"` |
| `TIME_WINDOW` | sim | `"QUEDA NAS ÚLTIMAS 24H"` | `"PREÇO DE HOJE"` / `"NOVO VALOR"` |
| `CTA_TEXT` | não | `"COMPRAR AGORA"` | `"GARANTIR"` / `"VER PRODUTO"` |
| `SCARCITY_LINE` | não | `"oferta válida enquanto durar o estoque"` | `"últimas 8 unidades"` |
| `TONE` | sim | `"data-driven-urgent"` | `"data-driven-urgent"` / `"friendly"` / `"premium-discount"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (observação direta):**
```
Aquela Creatina Douravita que você olhou dia desses? 👀

Ficou R$ 40 mais barata.

De R$ 129 por R$ 89 — hoje.
Últimas 12 unidades.
```

**Primary Text — Variação B (oportunidade):**
```
Às vezes o mercado ajuda.

Creatina Douravita 300g caiu de R$ 129 pra R$ 89 — movimento raro.

Pega antes que o estoque volte ao normal.
```

**Primary Text — Variação C (curto):**
```
-R$ 40 na Creatina que você viu.
R$ 89. Hoje.

Toca pra ver. 👆
```

**Título do anúncio (headline):**
- A: `Creatina caiu R$ 40`
- B: `R$ 89 (novo preço)`
- C: `Preço baixou hoje`

## Variações A/B do Formato

1. **V1 — Gráfico de Linha Descendo:** substitua a seta por um gráfico de linha estilizado mostrando o preço caindo nos últimos dias. Mais "data visualization", apela para analítico. Reduz impacto emocional.
2. **V2 — Split Side-by-Side:** divida o frame em duas colunas — esquerda "ANTES R$129" com produto sombreado; direita "AGORA R$89" com produto brilhante. Mais narrativo, CTR maior em cold warm.
3. **V3 — Timer Embutido:** adicione countdown "volta ao preço normal em 04:12:22" acima do CTA. Urgência máxima. Atenção com compliance (prova de reversão de preço).

## Compliance (BR)

- **CDC Art. 37:** preço antigo deve ter sido praticado efetivamente nos últimos 30 dias. "De R$ 129 por R$ 89" sem histórico real = propaganda enganosa.
- **Meta Ads:** retargeting explícito ("item que você viu") pode ser bloqueado — preferir linguagem neutra ("novo valor", "preço atualizado").
- **Dinâmica de preço:** se o preço flutua de hora em hora, garantir que o valor exibido é o valor real no checkout no momento do clique.
- **Produto saúde (Douravita):** sem claim terapêutico — foco em preço e estoque.

## Export Specs

- Formato: PNG (preço precisa nitidez total) ou JPG 92%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F452-{produto-slug}-drop-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code
- Logo da marca em miniatura
- Termos legais do preço ("*válido por tempo limitado")
- URL curto
- Timer dinâmico (se usar variação V3)

## Erros Comuns

1. **Preço antigo e novo com mesmo tamanho:** hierarquia morta. Preço novo precisa ser 2x maior para ancorar a economia.
2. **Seta decorativa tímida:** seta pequena/fina não comunica queda. Precisa ser grossa, grande, saturada.
3. **Desconto <15%:** redução tímida não justifica o formato — nesses casos usar F131 (Bundle Value) em vez de price-drop.
