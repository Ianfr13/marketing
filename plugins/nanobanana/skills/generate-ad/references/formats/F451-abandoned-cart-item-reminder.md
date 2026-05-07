---
id: F451
template_version: 2.0
name: Abandoned Cart / Item Reminder
category: E-Commerce & DTC
subcategory: Retargeting & Recovery
industry: multi
ad_type: static
angles: [retargeting, lembrete, fomo, conveniencia]
funnel_stages: [bofu]
audience_temp: [hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, cart-recovery, retargeting, ltv-expansion]
avoid_for: [cold-audience, brand-awareness, premium-luxo, tofu]
event_tags: [cart-abandonment, retargeting, dynamic]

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
    - { id: taboola_feed_thumbnail, reason: "Native — visual de carrinho viola tom editorial" }
    - { id: taboola_feed_square,    reason: "Native — UI de e-commerce reprovado" }
    - { id: taboola_midarticle,     reason: "Native — retargeting explícito fere diretriz" }
    - { id: yt_masthead,            reason: "16:9 — hero do carrinho não cabe no wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para produto + UI de carrinho" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — tag de carrinho borra" }
---

# Abandoned Cart / Item Reminder

Anúncio estático de retargeting para quem deixou item no carrinho — mockup do produto dentro de UI estilizada de carrinho (badge "no seu carrinho"), com incentivo de conclusão (frete grátis, desconto, escassez). Usar para cart recovery automatizado, bofu warm, audiência com intenção comprovada.

## Psicologia

- **Efeito Zeigarnik:** tarefa incompleta (carrinho aberto) gera desconforto cognitivo — o ad alivia ao mostrar o item "ainda te esperando".
- **Posse mental:** o cérebro já "comprou" o item ao adicionar no carrinho; o ad reafirma a posse e reduz fricção final.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cinza-claro e-commerce (#F3F4F6) ou branco off (#FAFAFA)
- Texto principal: preto (#111827)
- Destaque "NO SEU CARRINHO": cor-marca ou azul-notificação (#3B82F6)
- Preço: preto bold grande; preço antigo riscado em cinza (#9CA3AF)
- CTA: verde-checkout (#10B981) ou cor-marca com texto branco
- Ícone de carrinho: preto simples

**Tipografia:**
- Headline: Inter Bold 32-40pt
- "NO SEU CARRINHO" tag: Inter Medium 14-16pt caixa alta
- Preço principal: Inter Black 48-64pt
- Nome do produto: Inter SemiBold 22-26pt
- CTA: Inter Bold

**Iluminação do produto:** key light soft 45° top-left, fill 40%, **soft e-commerce shadow** sob produto (blur 20px, 15% opacidade). Lighting limpo tipo PDP (product detail page) de marketplace — sem drama.

**Fundo:** solid color chapado com **2% noise** para evitar banding; sensação de "UI real do app".

**Saturação:** produto natural; elementos de UI (tag, botão, badges) em cor chapada forte.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top-left: ícone de carrinho + tag "NO SEU CARRINHO" com fundo azul pill-shape
2. Produto hero à esquerda-centro (40% largura), estilo PDP marketplace
3. À direita do produto: nome do produto (2 linhas max), preço novo grande, preço antigo riscado menor
4. Incentive badge top-right: "FRETE GRÁTIS" ou "{DISCOUNT_TAG}" em cor-marca
5. Linha divisória fina
6. CTA retangular base: "FINALIZAR COMPRA" verde ou cor-marca
7. Micro-copy abaixo do CTA: "{STOCK_URGENCY}" em cinza

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-22%: Tag "NO SEU CARRINHO" + headline pessoal
- 22-55%: Produto hero centralizado, maior
- 55-75%: Nome + preço novo + preço antigo + incentivo badge
- 75-88%: CTA full-width
- 88-95%: Micro-copy de escassez

**16:9:** NÃO SUPORTADO. UI de carrinho + produto quebra em wide. Usar F455 (Dynamic Product Carousel) para placements wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a retargeting / cart-abandonment reminder ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout, e-commerce PDP style):
- Background: light gray #F3F4F6 with very subtle 2% grain, clean e-commerce app feel, no banding
- Top-left: small shopping cart icon (flat black, minimalist) beside a blue #3B82F6 pill-shaped tag with white Inter Medium uppercase text "NO SEU CARRINHO"
- Left-center (40% width): photorealistic product shot of {PRODUCT_HERO_VISUAL}, clean marketplace-style lighting with soft key light at 45 degrees top-left and subtle drop shadow (20px blur, 15% opacity), product level and frontal
- Right-center: stacked text block — line 1 "{PRODUCT_NAME}" in Inter SemiBold black 2 lines max, line 2 old price "{CURRENCY_SYMBOL}{OLD_PRICE}" in gray #9CA3AF with diagonal strike-through, line 3 new price "{CURRENCY_SYMBOL}{NEW_PRICE}" in Inter Black very large solid black
- Top-right corner: small rectangular {BRAND_ACCENT_COLOR} badge with white bold Inter text "{INCENTIVE_TAG}" (e.g. "FRETE GRÁTIS" or "10% OFF")
- Horizontal thin divider line 1px gray
- Bottom center: solid green #10B981 rectangular CTA button with white Inter Bold text "{CTA_TEXT}"
- Just below CTA: micro-copy "{STOCK_URGENCY}" in gray Inter Regular 14pt, centered

STYLE:
- Clean e-commerce app / marketplace UI aesthetic (Amazon / Shopify PDP refined)
- Mobile-first legibility, scroll-stopping at thumbnail
- All text and UI elements use solid flat colors with correct spelling mandatory
- Only the product has photographic lighting — all UI elements are flat vector
- Scroll-stopping but not aggressive; feels like a friendly nudge from the app
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Price block (new price dominant)
3. "NO SEU CARRINHO" tag
4. CTA button
5. Incentive badge
6. Stock urgency micro-copy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-22%): Cart icon + "NO SEU CARRINHO" pill tag centered, headline below
- Middle-upper (22-55%): Product hero centered and enlarged
- Middle-lower (55-75%): Product name, old price struck, new price large, incentive badge adjacent
- Lower (75-88%): Green CTA button full-width
- Bottom (88-95%): Stock urgency micro-copy

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold label DOURAVITA CREATINA 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/beauty/fashion/tech) |
| `PRODUCT_STYLE` | sim | — | `"ecommerce-clean"` (ecommerce-clean/premium/playful) |
| `OLD_PRICE` | não | — | `"149"` |
| `NEW_PRICE` | sim | — | `"89"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` / `"€"` |
| `INCENTIVE_TAG` | sim | `"FRETE GRÁTIS"` | `"FRETE GRÁTIS"` / `"10% OFF"` / `"GARANTIA"` |
| `BRAND_ACCENT_COLOR` | não | `"#E94560"` | `"#E94560"` / `"#0A2540"` |
| `CTA_TEXT` | não | `"FINALIZAR COMPRA"` | `"COMPRAR AGORA"` / `"VOLTAR AO CARRINHO"` |
| `STOCK_URGENCY` | sim | `"restam 3 em estoque"` | `"seu cupom expira em 24h"` |
| `TONE` | sim | `"helpful-nudge"` | `"helpful-nudge"` / `"urgent"` / `"premium"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (lembrete gentil):**
```
Ei, você esqueceu algo no carrinho. 🛒

Sua Creatina Douravita 300g ainda está te esperando — por R$ 89 (e com frete grátis).

Seu cupom expira em 24h.
```

**Primary Text — Variação B (urgência):**
```
Última chance: seu carrinho expira em 24h.

Creatina Douravita 300g — R$ 89.
Frete grátis incluso.

Toca pra finalizar.
```

**Primary Text — Variação C (direto / zero fricção):**
```
R$ 89. Frete grátis. Carrinho aberto.

Finaliza antes de perder o cupom. 👆
```

**Título do anúncio (headline):**
- A: `Seu carrinho está esperando`
- B: `R$ 89 + frete grátis`
- C: `Cupom expira em 24h`

## Variações A/B do Formato

1. **V1 — Mockup de Celular:** embrulhe o formato em um mockup de iPhone mostrando a tela do app — mais imersivo, aumenta "sensação de UX real". Reduz cleanliness mas aumenta CTR em cold-warm.
2. **V2 — Countdown Timer:** substitua STOCK_URGENCY por um timer visual ("02:14:33") grande em cor-accent. Gatilho de escassez mais forte, mas exige atualização dinâmica ou tolerância visual de timer "estático".
3. **V3 — Multi-Item Cart:** mostre 2-3 produtos empilhados no carrinho em vez de 1 hero. Estimula cross-sell e aumenta AOV — usar quando carrinho abandonado tem múltiplos itens.

## Compliance (BR)

- **CDC:** preço exibido deve corresponder ao real no carrinho. "Frete grátis" precisa cumprir a condição (acima de valor X).
- **LGPD:** retargeting baseado em cookies exige banner de consentimento no site; o ad em si é ok, mas rastreamento precisa conformidade.
- **Meta Ads:** retargeting explícito "você deixou no carrinho" pode ser reprovado como "referência a atividade do usuário" — preferir linguagem neutra ("item disponível", "oferta para você").
- **Produto saúde (Douravita):** sem claim de efeito terapêutico no retargeting — manter foco em preço/frete/escassez.

## Export Specs

- Formato: PNG (UI de carrinho com borders nítidos) ou JPG 92%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F451-{produto-slug}-cart-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code de recuperação
- Logo da marca em miniatura
- Termos legais do cupom ("*cupom válido até...")
- URL curto
- Ícone de cadeado de segurança (opcional no CTA)

## Erros Comuns

1. **Carrinho "genérico" sem tag NO SEU CARRINHO:** vira price-drop comum e perde o gatilho Zeigarnik. A tag é o elemento psicológico-chave.
2. **CTA vago ("Saiba mais"):** bofu retargeting precisa transacional — "Finalizar", "Comprar", "Voltar ao carrinho".
3. **Meta reprovação por referência direta:** "Você esqueceu seu carrinho" pode ser bloqueado. Usar "seu item preferido te espera" ou redação neutra.
