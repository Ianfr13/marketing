---
id: F254
template_version: 2.0
name: Refill / Sustainable Packaging
category: E-Commerce & DTC
subcategory: Beauty & Wellness — Sustainability
industry: multi
ad_type: static
angles: [sustentabilidade, economia, recorrencia, eco-conscious, valor-compartilhado]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [recompra, loyalty, subscription, brand-values, conversao-direta]
avoid_for: [cold-audience-promo, fast-fashion-culture, discount-only-shopper]
event_tags: [earth-day, mes-do-meio-ambiente, sustentabilidade, reduce-reuse]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: dual-pack }
  "4:5":  { pixels: "1080x1350", layout: dual-pack, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical-cycle }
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
    - { id: taboola_midarticle,  name: "Taboola Mid-Article",    aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native 16:9 — composição do casal de produtos quebra" }
    - { id: yt_masthead,            reason: "Wide — sem espaço para hierarquia refill+base" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: gdn_leaderboard,        reason: "728x90 — idem" }
    - { id: fb_right_column,        reason: "Low-res — perde detalhe de material eco" }
---

# Refill / Sustainable Packaging

Anúncio estático que mostra o pote base durável ao lado do refil econômico, com dado de impacto ambiental e preço comparativo. Posiciona a marca como eco-consciente e cria hábito de recompra por refil. Usar para aumentar LTV, comunicar valores, e ativar audiência ESG-driven.

## Psicologia

- **Economia + causa:** refill custa menos E gera menos lixo — o cérebro premia essa decisão duplamente (racional + moral), aumentando recompra.
- **Identidade eco:** comprar refill sinaliza "sou parte da solução" — ativa identidade positiva que fideliza mais que desconto puro.

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde-sálvia (#B7C9AD), terra claro (#D7C3A6), ou creme reciclado (#EDE4D0)
- Base durável: tom sóbrio (vidro âmbar, cerâmica creme, alumínio escovado)
- Refil: pack leve (papelão kraft #A77C52, pouch reciclado #D1C3A0)
- Texto: off-black (#2B2B2B) ou verde-floresta (#2D4A32)
- Acento "sustentabilidade": verde-sinal (#16A34A) discreto

**Tipografia:**
- Headline: sans-serif humanista (Inter, Graphik) Medium
- Dado de impacto: serif condensada com numerais elegantes (IBM Plex Serif Bold)
- Labels "BASE" / "REFIL": sans-serif caixa alta tracking amplo

**Iluminação:** luz natural difusa (softbox grande ou janela velada), quase chapada, para preservar textura real dos materiais eco (papelão, vidro reciclado). Shadow suave: 90° abaixo, blur 35px, 15% opacidade.

**Fundo:** cor sólida orgânica ou textura de papel reciclado 5% visível (não demais).

**Saturação:** média-baixa, tons terra e vegetais. Nenhum plástico brilhante, nada saturado.

## Layout por Aspect Ratio

**1:1 / 4:5 (dual-pack — ig_feed, fb_feed, ig_explore):**
1. Composição em dupla: base durável à esquerda, refil à direita, ambos em escala proporcional (base maior)
2. Seta curva conectando um ao outro ("→" de papelão fino)
3. Headline topo ("COMPRE UMA. REABASTEÇA PRA SEMPRE.")
4. Data point à esquerda ou entre os dois: "-78% de plástico · -35% de preço"
5. Preços lado a lado: "BASE R$ 169 · REFIL R$ 89"
6. Base do canvas: tag "REFILL PROGRAM" em pequeno caixa alta
7. CTA retangular verde-floresta com texto em creme

**9:16 (vertical-cycle — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-15%: headline
- 15-45%: base durável centralizada, iluminada
- 45-55%: seta descendente + texto "reabasteça com"
- 55-80%: refil centralizada, escala menor que base
- 80-88%: data point impact
- 88-95%: CTA
- 95-100%: tag "REFILL PROGRAM"

**16:9:** NÃO SUPORTADO. Composição dual perde impacto em wide. Para wide, usar Taboola mid-article (1200x628 já está listado) ou F137.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Refill / Sustainable Packaging ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (dual-pack horizontal):
- Background: organic {BACKGROUND_COLOR} solid color with subtle recycled paper texture overlay at 5% opacity
- Left side: photorealistic {BASE_PRODUCT_VISUAL} positioned prominently, sober material (amber glass / cream ceramic / brushed aluminum), occupying ~45% of canvas width
- Right side: photorealistic {REFILL_PRODUCT_VISUAL} in eco-friendly format (kraft paper box, compostable pouch, flat-pack), smaller scale (~30% of canvas width), positioned next to base
- Center: hand-drawn style arrow (thin kraft-paper vector arrow) curving from refill toward base, indicating "pours into"
- Top area: headline "{HEADLINE}" in Inter Medium, warm off-black #2B2B2B, max 2 lines
- Below base and refill: labels "BASE" and "REFIL" in uppercase sans-serif with wide tracking
- Right of or below labels: prices "{CURRENCY_SYMBOL}{BASE_PRICE}" / "{CURRENCY_SYMBOL}{REFILL_PRICE}" in IBM Plex Serif Bold numerals
- Middle stat bar: impact data "{IMPACT_DATA}" (example: "-78% de plástico · -35% de preço") in forest green #2D4A32
- Bottom: small uppercase tag "REFILL PROGRAM" with subtle green leaf icon (abstract geometric leaf, no detail)
- CTA button: solid forest green rectangle with cream uppercase text "{CTA_TEXT}"

STYLE:
- Earthy editorial sustainability aesthetic, documentary photography feel
- Authentic material textures (real paper, glass, aluminum) — no plastic gloss
- Soft diffused natural lighting, light neutral shadows
- Muted saturation, warm earth tones dominant
- All text elements flat solid colors with correct spelling mandatory
- Feels like Patagonia / Allbirds / Aesop sustainability campaign
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Base and refill products dual composition
2. Headline
3. Price comparison
4. Impact data
5. CTA button
6. REFILL PROGRAM tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical cycle layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-15%): headline "{HEADLINE}"
- Upper (15-45%): base product centered, full composition
- Mid-divider (45-55%): vertical kraft arrow pointing down + caption "reabasteça com" in small serif italic
- Lower (55-80%): refill product centered, slightly smaller scale
- Lower-middle (80-88%): impact data "{IMPACT_DATA}" centered
- Near-bottom (88-95%): full-width forest green CTA
- Bottom (95-100%): tag "REFILL PROGRAM"

Everything else (earth tones, natural lighting, recycled texture) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita — Programa Refil"` |
| `BASE_PRODUCT_VISUAL` | sim | — | `"amber glass apothecary jar with brushed aluminum cap, Douravita debossed wordmark, premium durable base container"` |
| `REFILL_PRODUCT_VISUAL` | sim | — | `"kraft paper standup pouch with minimal Douravita print, compostable inner liner, flat pack"` |
| `HEADLINE` | sim | — | `"COMPRE UMA.\nREABASTEÇA PRA SEMPRE."` |
| `BASE_PRICE` | sim | — | `"169"` |
| `REFILL_PRICE` | sim | — | `"89"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` |
| `IMPACT_DATA` | sim | — | `"-78% de plástico · -35% de preço"` |
| `BACKGROUND_COLOR` | sim | `"#B7C9AD"` | `"#B7C9AD"` / `"#D7C3A6"` / `"#EDE4D0"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` / `"beauty-skincare"` |
| `PRODUCT_STYLE` | sim | `"earthy-sustainable"` | `"earthy-sustainable"` / `"minimalist-eco"` |
| `TONE` | sim | `"calm-values"` | `"calm-values"` / `"matter-of-fact-eco"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"ASSINAR REFIL"` | `"COMPRAR O KIT BASE + REFIL"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (economia + causa):**
```
Pela primeira vez na Douravita: Programa Refil.

Você compra o pote de vidro uma vez (R$ 169). Depois, só paga R$ 89 pela recarga em papel reciclado. Sempre.

35% mais barato. 78% menos plástico. Zero mudança de hábito.
```

**Primary Text — Variação B (dado + simplicidade):**
```
O pote que você comprou ano passado não precisa virar lixo.

Programa Refil Douravita: refil em papel kraft compostável que cabe pelo correio sem pagar frete alto. Você reabastece, ele dura.

R$ 89 por recarga. Para sempre.
```

**Primary Text — Variação C (convite tranquilo):**
```
Algumas escolhas pequenas acumulam em anos.
Essa é uma delas: -78% de plástico por pote, 1 vez por mês.

Programa Refil Douravita. Já está no ar.
```

**Título do anúncio (headline):**
- A: `Refil: -35% no preço, -78% no plástico`
- B: `Compre uma. Reabasteça pra sempre.`
- C: `Programa Refil Douravita`

## Variações A/B do Formato

1. **V1 — Corte de Seção:** refil sendo "despejado" dentro do pote base em cena cinemática (pó caindo). Muito tátil, alto engajamento em Stories. Remove grid dual.
2. **V2 — Badge Carbon Neutral:** adicione grande selo circular "Carbon Neutral Certified" ocupando canto superior direito. Foco mais em certificação e menos em economia.
3. **V3 — Timeline de Uso:** horizontalmente mostre "Mês 1: compre base" → "Mês 2: refil 1" → "Mês 3: refil 2" → "Mês 12: 0 novos potes na sua casa". Narrativa de hábito.

## Compliance (BR)

- **CDC:** claim "-78% de plástico" precisa ter base métrica real (comparação do peso/gramatura de material entre base e refil). Guardar documentação.
- **Autorregulamentação publicitária (CONAR — Greenwashing):** claims ambientais precisam ser específicos e verificáveis. "Eco-friendly" genérico é proibido desde 2022. "Papelão kraft reciclado" com % e certificação é permitido.
- **Meta Ads:** claims ESG têm sido checados em auditoria desde 2024. Ter certificação FSC/PEFC/Compostável na packaging é recomendado.
- **Produto saúde (Douravita — ANVISA):** embalagem refil precisa preservar o produto com segurança alimentar. Declarar validade pós-abertura na embalagem base.

## Export Specs

- Formato: PNG (preservar textura papel) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F254-{produto-slug}-{refil}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em wordmark fino (rodapé)
- QR code
- Selo FSC / Certificação de compostável
- URL / short link
- Ícone de folha verde decorativo
- Termos legais ("*impacto calculado por unidade vs embalagem única")
- Registro ANVISA

## Erros Comuns

1. **Refil "claramente plástico":** se o refil parece só um saquinho plástico transparente, a mensagem eco cai. Use kraft papelão, pouch compostável, material visivelmente natural.
2. **Claim "eco" sem número:** "mais sustentável" não converte e pode dar greenwashing. Sempre com dado concreto: -X% de plástico, -Y% de CO2.
3. **Saturação ou cores puras:** verde neon ou azul royal destroem a estética. Fique em earth tones, verde-sálvia, creme, terra.
