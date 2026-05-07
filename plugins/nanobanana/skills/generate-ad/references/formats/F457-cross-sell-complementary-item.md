---
id: F457
template_version: 2.0
name: Cross-Sell / Complementary Item
category: E-Commerce & DTC
subcategory: Retargeting & Upsell
industry: multi
ad_type: static
angles: [cross-sell, aov-expansion, complemento, kit]
funnel_stages: [bofu]
audience_temp: [hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [aov-expansion, cross-sell-pos-compra, retargeting-customer, ltv-growth]
avoid_for: [cold-audience, first-time-buyer, tofu, brand-awareness]
event_tags: [post-purchase, companion-product, add-on]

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
    - { id: taboola_feed_thumbnail, reason: "Native — lógica de cross-sell fere tom editorial" }
    - { id: taboola_feed_square,    reason: "Native — UI de 'combina com' é retail" }
    - { id: taboola_midarticle,     reason: "Native — promoção agressiva não se encaixa" }
    - { id: yt_masthead,            reason: "16:9 — dupla de produtos + sinal '+' quebra em wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — 2 produtos não cabem" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — produtos pequenos ficam ilegíveis" }
---

# Cross-Sell / Complementary Item

Anúncio estático para clientes que já compraram o produto A — mostra o produto A (owned) + sinal "+" + produto B (recommended) com mensagem "combina com o que você já tem". Usar para aumentar AOV pós-compra, construir kit, aumentar LTV.

## Psicologia

- **Continuidade do consumo:** cérebro busca "fechar o conjunto" — se tenho A, falta B para completar a rotina.
- **Endosso implícito:** "clientes que compraram A também compraram B" reduz decisão por prova social de si mesmo.

## Visual DNA

**Paleta (uso exato):**
- Fundo: creme-neutro (#FAF9F6) ou off-white premium (#F8F9FA)
- Texto principal: preto (#111827)
- Sinal "+" e linhas conectoras: cor-marca ou verde-economia (#10B981)
- Tag "combina com": azul-suave (#3B82F6) ou cor-marca
- Preço bundle: preto bold grande
- CTA: preto sólido com texto branco

**Tipografia:**
- Headline "COMBINA PERFEITAMENTE COM SEU {PRODUCT_A}": Inter Bold 28-36pt
- Nome dos produtos: Inter SemiBold 20-24pt
- Preço bundle: Inter Black 48-56pt
- Savings tag: Inter Bold caixa alta
- CTA: Inter Bold

**Iluminação dos produtos:** lighting uniforme entre A e B — key light 45° top-left, fill 50%, sombras suaves e consistentes (blur 22px, 15% opacidade). Ambos precisam parecer "do mesmo shoot".

**Fundo:** solid color cremoso com **2% noise** + linha conectora decorativa fina ligando os 2 produtos.

**Saturação:** produtos em tom natural; UI e conectores em cor chapada.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline top-center: "COMBINA COM SEU {PRODUCT_A}"
2. Dois produtos lado a lado: A à esquerda (marcado como "seu") e B à direita (marcado como "adicione")
3. Sinal "+" grande no centro entre os 2 produtos, em cor-accent
4. Abaixo do "+" (opcional): sinal "=" com preço do kit em evidência
5. Tag "CLIENTES QUE TÊM {PRODUCT_A} AMARAM" top-right em azul
6. Preço bundle + economia ("economize R${X}") abaixo dos produtos
7. CTA retangular base-centro: "ADICIONAR AO KIT"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-22%: Headline + tag "combina com"
- 22-45%: Produto A com label "seu {PRODUCT_A}" / "você já tem"
- 45-50%: Sinal "+" grande centralizado
- 50-75%: Produto B com label "adicione {PRODUCT_B}"
- 75-85%: Preço bundle + savings
- 85-95%: CTA full-width

**16:9:** NÃO SUPORTADO. Composição A+B+preço não cabe em wide com hierarquia clara. Usar F443 em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cross-sell / complementary product ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}, pairing {PRODUCT_A_NAME} with {PRODUCT_B_NAME}.

COMPOSITION (horizontal layout, pairing composition):
- Background: warm cream #FAF9F6 with very subtle 2% grain, no banding, faint decorative dotted line connecting the two products
- Top-center: headline "COMBINA COM SEU {PRODUCT_A_NAME}" in Inter Bold dark gray uppercase, 2 lines max
- Just below headline: small blue #3B82F6 pill tag with white uppercase text "CLIENTES QUE TÊM {PRODUCT_A_NAME} AMARAM"
- Center-left (35% width): photorealistic product shot of {PRODUCT_A_VISUAL}, uniform studio lighting at 45 degrees top-left, soft shadow (22px blur, 15% opacity), small label below "seu {PRODUCT_A_NAME}" in Inter Medium gray
- Center: large green #10B981 plus sign "+" at 120pt size, centered between the two products
- Center-right (35% width): photorealistic product shot of {PRODUCT_B_VISUAL}, SAME lighting direction and shadow style as Product A, small label below "{PRODUCT_B_NAME}" in Inter SemiBold black (the new product being sold)
- Below products: equals-sign result row — "= {CURRENCY_SYMBOL}{BUNDLE_PRICE}" in Inter Black 48pt, with small green tag "VOCÊ ECONOMIZA {CURRENCY_SYMBOL}{SAVINGS_AMOUNT}"
- Bottom center: solid black rectangular CTA button with white Inter Bold text "{CTA_TEXT}"

STYLE:
- Clean premium pairing aesthetic, editorial catalog feel
- Uniform lighting between Product A and Product B — they must look like part of the same shoot/family
- Mobile-first legibility, scroll-stopping
- All typography and UI elements use solid flat colors with correct spelling mandatory
- Only the products have photographic lighting — "+" sign and UI are flat vector
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product B (the new one being sold)
2. Product A (the owned one)
3. "+" sign
4. Bundle price
5. Headline
6. Savings tag
7. CTA

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-22%): Headline + blue "clientes amaram" pill tag
- Upper (22-45%): Product A centered, labeled "você já tem"
- Middle (45-50%): Large green "+" centered
- Lower-middle (50-75%): Product B centered, labeled "{PRODUCT_B_NAME}"
- Lower (75-85%): Bundle price + savings tag
- Bottom (85-95%): Black CTA button full-width

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_A_NAME` | sim | — | `"Creatina 300g"` |
| `PRODUCT_A_VISUAL` | sim | — | `"matte-black jar with gold creatine label"` |
| `PRODUCT_B_NAME` | sim | — | `"Magnésio Dimalato"` |
| `PRODUCT_B_VISUAL` | sim | — | `"dark-amber glass bottle with magnesium label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/fashion/tech) |
| `PRODUCT_STYLE` | sim | — | `"premium-pairing"` (premium-pairing/minimalist-catalog) |
| `BUNDLE_PRICE` | sim | — | `"139"` |
| `SAVINGS_AMOUNT` | sim | — | `"15"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `CTA_TEXT` | não | `"ADICIONAR AO KIT"` | `"COMPRAR JUNTOS"` / `"COMPLETAR COMBO"` |
| `TONE` | sim | `"friendly-curated"` | `"friendly-curated"` / `"premium"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (pareamento ciente):**
```
Se você toma Creatina, o Magnésio triplica o efeito. 💪

A creatina precisa de magnésio pra ser bem absorvida. 72% das pessoas são deficientes.

Leve os dois juntos por R$ 139 (em vez de R$ 154).

Já tem creatina em casa? Só adiciona o magnésio.
```

**Primary Text — Variação B (autoridade + economia):**
```
Dois suplementos que trabalham melhor juntos.

Creatina + Magnésio Dimalato — a dupla que nossos nutricionistas recomendam pra quem passou dos 55.

Economiza R$ 15 levando em kit.
```

**Primary Text — Variação C (curto):**
```
Sua creatina pede magnésio pra funcionar melhor.

Kit Creatina + Magnésio = R$ 139 (economize R$ 15).

Vê o combo. 👇
```

**Título do anúncio (headline):**
- A: `Creatina + Magnésio | R$ 139`
- B: `A dupla do pós-55`
- C: `Economize R$ 15 no kit`

## Variações A/B do Formato

1. **V1 — Triângulo (3 produtos):** expanda para A + B + C (ex: Creatina + Magnésio + Multivitamínico). Aumenta AOV, mas diminui foco — usar para audiência já muito engajada.
2. **V2 — Side-by-Side Comparativo:** substitua o "+" por um "|" e mostre cada produto com seu benefício específico ("energia" vs "sono"). Menos "kit" e mais "portfolio curado".
3. **V3 — Rotina em Sequência:** desenhe uma linha do tempo horizontal "manhã → tarde → noite" com cada produto encaixado num horário. Muito bom para suplementos de rotina.

## Compliance (BR)

- **CDC:** bundle price deve refletir soma real menos desconto; "economize R$ X" tem que ser verdadeiro vs preços individuais.
- **Meta Ads:** cross-sell pós-compra é amplamente aprovado; só reprovado se "clientes que amaram" for invenção (base com dado real).
- **LGPD:** targeting de pós-compra requer opt-in prévio + política de privacidade.
- **Produto saúde (Douravita):** afirmar que "um potencializa o outro" requer respaldo científico + não pode virar claim terapêutico direto ("cura Y"). Preferir "complementa", "combina", "rotina".

## Export Specs

- Formato: PNG obrigatório (2 produtos precisam nitidez) ou JPG 92%
- Color space: sRGB
- Peso máx: 1.2 MB
- DPI: 72 (web)
- Nome do arquivo: `F457-{brand-slug}-{productA-slug}-plus-{productB-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code do kit
- Logo da marca em miniatura
- Termos legais do kit ("*preço de kit válido por X dias")
- URL curto
- Selos regulatórios (ANVISA por produto)

## Erros Comuns

1. **Iluminação diferente entre A e B:** faz parecer colagem grosseira. Lighting uniforme é obrigatório.
2. **Produto A (owned) maior/mais destacado que B:** inverte hierarquia. B é o que está sendo vendido; A é contexto.
3. **Sem savings tag:** sem "economize R$ X", o cérebro não justifica o kit. Sempre ancorar a economia vs comprar separado.
