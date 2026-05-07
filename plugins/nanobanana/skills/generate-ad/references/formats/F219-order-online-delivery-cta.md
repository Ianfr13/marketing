---
id: F219
template_version: 2.0
name: Order Online / Delivery CTA
category: Food & Beverage
subcategory: Direct Response Delivery
industry: food
ad_type: static
angles: [conversao, conveniencia, urgencia, delivery]
funnel_stages: [bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, delivery-app, local-services, retargeting]
avoid_for: [premium-luxo, b2b-enterprise, cold-audience, brand-awareness]
event_tags: [weekend, lunch-rush, dinner-rush, holiday]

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
    - { id: taboola_feed_thumbnail, reason: "Native — CTA de delivery direto viola diretriz editorial" }
    - { id: taboola_feed_square,    reason: "Native — botão de pedido na imagem é reprovado" }
    - { id: taboola_midarticle,     reason: "Native — aparência de promo retail, não native" }
    - { id: yt_masthead,            reason: "16:9 quebra hierarquia prato+CTA dominante" }
    - { id: gdn_leaderboard,        reason: "728x90 — prato hero fica ilegível" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para prato + CTA" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res desktop — food photo perde textura" }
---

# Order Online / Delivery CTA

Anúncio estático que transforma um prato hero apetitoso em convite direto ao pedido online, exibindo badges dos apps (iFood, Rappi, Uber Eats) e selo de entrega rápida. Usar quando o objetivo é conversão imediata em horário de pico de fome (almoço 11h-13h, janta 19h-21h) ou retargeting de quem já visitou o cardápio.

## Psicologia

- **Gatilho de fome (priming visual):** close-up de comida em ângulo 45° com vapor/umidade ativa salivação antes da leitura — decisão de pedir acontece em <2 segundos.
- **Atalho de conveniência:** mostrar logos dos apps conhecidos remove fricção cognitiva ("já uso esse, é só abrir").

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente quente tangerina→vermelho (#FF6B35 → #E63946) OU preto premium (#0A0A0A) se marca high-end
- Prato hero: cores naturais saturadas +15%, nunca dessaturado
- Texto principal: branco puro (#FFFFFF)
- Badge "PEÇA AGORA": amarelo impacto (#FFD60A) com texto preto
- Logos dos apps: cores oficiais (iFood vermelho #EA1D2C, Rappi laranja #FF441F, Uber Eats preto/verde)

**Tipografia:**
- Headline: Montserrat Black caixa alta, 60pt
- Nome do prato: Playfair Display ou Lora (serif apetitoso), 42pt itálico
- Preço/CTA: Anton condensado, 80pt
- Delivery time badge: Inter Bold, 24pt

**Iluminação do produto:** key light quente 3200K a 45° top-right, **soft light** com difusor grande (evita highlights plastificados em molhos). Fill light cool 5600K à esquerda (3:1 ratio) para tridimensionalidade. Contact shadow: ângulo 60°, blur 35px, preto 30%. Vapor/steam animado estático.

**Fundo:** gradiente + 5% grão. Opcional: textura de madeira rústica se o posicionamento é "comida caseira".

**Saturação:** prato +15%, fundo -5% (deixa comida "pular").

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Prato hero em close 45° ocupando 55% da área central-esquerda, com vapor subindo
2. Top-right: badge circular "ENTREGA 30MIN" amarelo rotacionado -5°
3. Direita-centro: nome do prato em serif itálico branco + preço grande abaixo
4. Base: faixa horizontal com 3 logos de apps (iFood/Rappi/Uber Eats) em row
5. CTA retangular amarelo com texto preto "PEÇA AGORA" full-width na base
6. Headline top-left "FOME BATEU?" ou similar em 2 linhas

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: Headline "FOME AGORA?"
- 15-55%: Prato hero centralizado em close, vapor subindo
- 55-70%: Nome do prato + preço grande
- 70-82%: Row horizontal de logos dos apps
- 82-92%: CTA amarelo full-width "PEÇA AGORA"
- 92-100%: Badge "ENTREGA 30MIN" (fora da safe zone ok)

**16:9:** NÃO SUPORTADO. Prato hero em 45° perde dominância em wide; apps em row ficam microscópicos. Usar F220 (Menu Showcase) para placements horizontais.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a mouth-watering Order Online / Delivery CTA ad in {ASPECT_RATIO} aspect ratio for {RESTAURANT_NAME}.

COMPOSITION (horizontal layout):
- Background: warm saturated gradient from tangerine #FF6B35 to deep red #E63946 with subtle 5% film grain, no banding
- Center-left (55% of frame): photorealistic overhead-45-degree hero shot of {DISH_HERO_VISUAL}, soft warm 3200K key light from top-right with diffuser, subtle 5600K fill from left at 3:1 ratio, gentle steam wisps rising from the food, natural saturation boosted 15%, contact shadow beneath the plate at 60 degrees with 30% opacity
- Top-right corner: circular yellow #FFD60A badge with bold black text "{DELIVERY_TIME_BADGE}" rotated -5 degrees
- Top-left: headline "{HEADLINE}" in Montserrat Black uppercase white, max 2 lines
- Right-center: dish name "{DISH_NAME}" in Playfair Display italic white serif, beneath it large price "{CURRENCY_SYMBOL}{PRICE}" in Anton condensed white
- Bottom area (10% above base): horizontal row of three delivery app logos "{DELIVERY_APPS}" evenly spaced, each logo in its official brand colors on a white rounded pill badge
- Bottom strip: full-width yellow #FFD60A rectangular CTA button with bold black text "{CTA_TEXT}", clean typography only, no icon inside

STYLE:
- Commercial food photography aesthetic, appetizing glossy finish
- Dish looks fresh, saucy, textured — not plastic, not overproduced
- All text elements use solid flat colors with correct spelling mandatory
- High readability at Instagram thumbnail size
- Scroll-stopping via hunger trigger: warm colors + visible steam
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Dish hero with steam
2. Price and dish name
3. CTA button
4. Delivery time badge
5. Headline
6. Delivery app logos row

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): Headline "{HEADLINE}" centered in white Montserrat Black uppercase
- Upper-middle (20-55%): Dish hero centered and enlarged, same lighting and steam specs, shot closer to frame edges for mobile impact
- Middle (55-72%): Dish name "{DISH_NAME}" in Playfair italic white, price "{CURRENCY_SYMBOL}{PRICE}" in Anton condensed beneath
- Lower-middle (72-82%): Horizontal row of delivery app logos on white pill badges
- Lower (82-92%): CTA full-width yellow button with black text "{CTA_TEXT}"

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `RESTAURANT_NAME` | sim | — | `"Burger Station SP"` |
| `DISH_NAME` | sim | — | `"Double Cheese Bacon"` |
| `DISH_HERO_VISUAL` | sim | — | `"double cheeseburger with melted cheddar, crispy bacon, sesame brioche bun, lettuce, glossy sauce dripping"` |
| `PRODUCT_CATEGORY` | sim | — | `"food"` (food/beverage/dessert) |
| `PRODUCT_STYLE` | sim | — | `"comfort"` (comfort/premium/casual/fast-food/healthy) |
| `PRICE` | sim | — | `"39,90"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `HEADLINE` | sim | `"FOME AGORA?"` | `"SEM TEMPO? SEM DESCULPA."` |
| `DELIVERY_TIME_BADGE` | sim | `"ENTREGA 30MIN"` | `"PRONTO EM 25'"` |
| `DELIVERY_APPS` | sim | `"iFood, Rappi, Uber Eats"` | `"iFood, 99Food"` |
| `TONE` | sim | `"hungry"` | `"hungry"` / `"indulgent"` / `"fast"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | não | `"PEÇA AGORA"` | `"PEDIR AGORA"` / `"ORDER NOW"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BG_STYLE_OVERRIDE` | não | — | `"dark-premium"` (troca gradiente por #0A0A0A) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (fome imediata):**
```
A fome bateu? A gente resolve em 30 minutos. 🔥

✅ Shake Creatina + Banana por R$ 24,90
✅ Entrega em até 30min
✅ iFood, Rappi ou Uber Eats

É clicar, pedir e receber. Tá esperando o quê?
```

**Primary Text — Variação B (conveniência):**
```
Sem tempo para preparar? Nós temos.

Shake pós-treino 100% natural, com creatina Douravita já batida e gelada chega na sua porta em 30min.

Pede pelo app preferido — link nas opções abaixo.
```

**Primary Text — Variação C (direta / playful):**
```
Treinou pesado? Então alimenta direito.

Shake Creatina + Banana por R$ 24,90. Chega em 30min. Funciona.

iFood · Rappi · Uber Eats — escolhe o seu.
```

**Título do anúncio (headline):**
- A: `Peça agora — 30min`
- B: `Shake pós-treino R$ 24,90`
- C: `Fome? Clique e receba`

## Variações A/B do Formato

1. **V1 — Fundo Preto Premium:** substitua gradiente laranja por preto #0A0A0A, mantenha comida saturada. Posicionamento "steakhouse" ou "gourmet delivery". Use quando `PRODUCT_STYLE: premium`.
2. **V2 — Sem Logos de Apps:** remova row inferior e aumente prato em 20%. Funciona quando só um app é usado (site próprio ou WhatsApp). CTA vira "PEDIR NO WHATSAPP".
3. **V3 — Combo Duplo:** mostra 2 pratos lado a lado com preço de combo em badge diagonal. CTR maior para ticket médio alto.

## Compliance (BR)

- **CDC + Art. 37:** preço exibido deve corresponder ao preço final com taxas (ou avisar "+ taxa de entrega"). Omissão é propaganda enganosa.
- **Meta Ads:** uso de logos de iFood/Rappi/Uber Eats deve respeitar brand guidelines dos apps (sem modificar cor/proporção). Reprovações são comuns se logo está editado.
- **Restaurante com alegação saudável:** evitar "emagrece", "cura" — manter em "natural", "fresco", "proteico" (ANVISA RDC 259/2002).

## Export Specs

- Formato: JPG 90% recomendado (food photo comprime bem) ou PNG (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F219-{prato-slug}-{variante}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Ícones vetoriais oficiais dos apps de delivery (sempre usar PNG oficial do press kit)
- QR code do cardápio
- Logo da marca em miniatura (rodapé)
- Disclaimer "*taxa de entrega à parte"
- URL / short link
- Horário de funcionamento em fonte pequena

## Erros Comuns

1. **Prato em cima (top-down 90°):** pior ângulo para delivery; mata volume e apetite. Manter 45° sempre.
2. **Logos dos apps editados:** cor trocada ou distorcida = reprovação instantânea do Meta + risco de quebra de contrato com o app.
3. **Sem badge de tempo:** "30min" ou "rápido" precisa estar visível no thumbnail — é o principal driver de clique, não o preço.
