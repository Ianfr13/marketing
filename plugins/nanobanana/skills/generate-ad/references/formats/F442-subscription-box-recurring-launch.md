---
id: F442
template_version: 2.0
name: Subscription Box / Recurring Launch
category: E-Commerce & DTC
subcategory: Subscription & Recurring
industry: multi
ad_type: static
angles: [recorrencia, descoberta, curadoria, surpresa]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, retencao, ltv-expansion, recorrencia, community-building]
avoid_for: [premium-luxo, b2b-enterprise, cold-audience, produto-unico]
event_tags: [monthly-drop, launch, seasonal-box, member-exclusive]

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
    - { id: taboola_feed_thumbnail, reason: "Native — caixa com CTA promocional viola tom editorial" }
    - { id: taboola_feed_square,    reason: "Native — selo de assinatura parece retail" }
    - { id: taboola_midarticle,     reason: "Native — composição comercial demais" }
    - { id: yt_masthead,            reason: "Formato 16:9 — hero da caixa não cabe na largura" }
    - { id: gdn_leaderboard,        reason: "728x90 — estreito demais para caixa + itens revelados" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para hierarquia completa" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res desktop — perde detalhe dos itens curados" }
---

# Subscription Box / Recurring Launch

Anúncio estático de caixa de assinatura com reveal dos itens da edição atual — caixa-hero aberta com produtos organizados em grid ao redor, selo de "Edição [MES/ANO]" e CTA recorrente. Usar para adquirir assinantes novos, divulgar drop mensal e reativar cancelamentos.

## Psicologia

- **Antecipação + Curadoria:** o cérebro ama "presente embrulhado" — reveal parcial da caixa aciona dopamina de surpresa controlada.
- **Valor empilhado:** ver 5-8 produtos no mesmo frame quebra a percepção de preço unitário (ancoragem de bundle).

## Visual DNA

**Paleta (uso exato):**
- Fundo: cor-tema da edição (azul-noite #1A1A2E, rosa-edição #E94560, ou gradiente)
- Caixa/embalagem: branco off-white (#F8F9FA) com selo da marca
- Texto principal: branco puro (#FFFFFF)
- Destaque/CTA: rosa-coral (#E94560) sólido
- Data/badge: amarelo-gold (#FFD60A) quando edição limitada

**Tipografia:**
- Headline ("EDIÇÃO [MÊS]"): Montserrat Black caixa alta, kerning +20
- Nome do box: Serif elegante (Playfair Display) para aura premium
- Preço/assinatura: Montserrat Bold
- Body/CTA: Inter SemiBold

**Iluminação do produto:** key light soft box 45° top-left, fill light 30% à direita, **soft shadow** realista sob caixa (ângulo 60°, blur 40px, opacidade 25%). Iluminação de produtos internos levemente spill do top para enfatizar volume. Reflexos naturais na superfície dos itens embalados.

**Fundo:** solid color com **3% noise** + rim light sutil na borda superior da composição — evita banding e dá profundidade sem distrair.

**Saturação:** produtos centrais com saturação +10%, fundo neutro para não competir com o hero.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Caixa-hero aberta, centralizada no eixo horizontal, ocupando 50% da altura
2. 5-7 produtos internos dispostos em arco ou grid ao redor/em frente à caixa (flat-lay-ish)
3. Headline "EDIÇÃO [MES]" top-center em caixa alta
4. Subheadline com nº de itens + valor economizado top-center secundário
5. Selo circular "{EDITION_TAG}" top-right (rotação -5°)
6. CTA retangular base-central
7. Micro-copy de frequência ("entregue todo mês") abaixo do CTA

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: Headline EDIÇÃO [MÊS] + subheadline
- 25-55%: Caixa-hero aberta centralizada, maior que no 4:5
- 55-80%: Produtos internos em stack vertical (2-3 filas de itens)
- 80-90%: CTA full-width
- 90-100%: Micro-copy recorrência (pode perder)

**16:9:** NÃO SUPORTADO. Composição de caixa + itens empilhados quebra em wide. Usar F443 (Spec Sheet) ou F102 (Flat-Lay Horizontal) em placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-end Subscription Box reveal ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME} monthly box.

COMPOSITION (horizontal layout):
- Background: solid color {BACKGROUND_COLOR} with subtle 3% film grain texture and soft rim light on the upper edge, no banding
- Center: photorealistic hero shot of an open subscription box (white/off-white cardboard with brand logo embossed on the lid), box tilted 15 degrees forward to reveal inside contents, soft studio lighting from top-left at 45 degrees, realistic drop shadow beneath at 60-degree angle with 25% opacity 40px blur
- Around/in front of the box: arrangement of {ITEM_COUNT} curated products ({PRODUCT_MIX}), organized in a flat-lay-inspired arc, each item shot with consistent lighting and slight specular highlights, products oriented toward camera
- Top-center: bold headline "EDIÇÃO {EDITION_LABEL}" in Montserrat Black uppercase white, kerning tight, solid flat
- Just below headline: subheadline "{ITEM_COUNT} produtos | economia de {SAVINGS_AMOUNT}" in Inter Medium white
- Top-right corner: circular yellow #FFD60A badge with black bold text "{EDITION_TAG}", rotated -5 degrees, fully inside safe area
- Bottom center: rectangular coral #E94560 CTA button with white bold text "{CTA_TEXT}"
- Below CTA: thin micro-copy "{FREQUENCY_LINE}" in Inter Regular white 60% opacity

STYLE:
- Premium editorial commercial photography, product-box curation vibe (FabFitFun / Birchbox aesthetic elevated)
- Clean composition, mobile-first legibility, scroll-stopping at thumbnail size
- All typography uses solid flat colors with correct spelling mandatory
- Only products and box have photographic lighting — all UI elements are flat
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Box hero with open lid
2. Curated products around box
3. Headline "EDIÇÃO {EDITION_LABEL}"
4. Edition badge
5. CTA
6. Micro-copy frequency

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-25%): Headline "EDIÇÃO {EDITION_LABEL}" centered white Montserrat Black, subheadline below
- Middle-upper (25-55%): Box hero enlarged and centered, lid open toward viewer
- Middle-lower (55-80%): Curated products stacked in 2-3 horizontal rows beneath/in front of the box
- Lower (80-90%): Coral CTA button full-width with white text
- Bottom strip (90-95%): Frequency micro-copy

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita Monthly"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement-box"` (health/beauty/lifestyle/food) |
| `PRODUCT_STYLE` | sim | — | `"premium"` (minimalist/premium/playful/eco) |
| `PRODUCT_MIX` | sim | — | `"1 jar of creatine, 1 bottle of magnesium, 1 sachet of collagen, 1 wellness card, 1 shaker bottle"` |
| `ITEM_COUNT` | sim | — | `"5"` |
| `EDITION_LABEL` | sim | — | `"MAIO 2026"` |
| `EDITION_TAG` | sim | — | `"EDIÇÃO LIMITADA"` / `"MEMBERS ONLY"` |
| `SAVINGS_AMOUNT` | sim | — | `"R$ 120"` |
| `BACKGROUND_COLOR` | sim | `"#1A1A2E"` | `"#1A1A2E"` / `"#E94560"` / `"#0A2540"` |
| `CTA_TEXT` | não | `"ASSINAR AGORA"` | `"QUERO MINHA CAIXA"` |
| `FREQUENCY_LINE` | não | `"entregue todo mês | cancele quando quiser"` | `"todo mês na sua porta"` |
| `TONE` | sim | `"premium-discovery"` | `"premium-discovery"` / `"playful"` / `"luxury"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (curadoria):**
```
A Caixa Douravita de Maio chegou. 📦

Dentro dela:
✅ Creatina 300g (R$ 89)
✅ Magnésio Dimalato (R$ 65)
✅ Colágeno + Vit C (R$ 59)
✅ Coenzima Q10 (R$ 72)
✅ Shaker edição limitada

Valor avulso: R$ 285.
Pagando por assinatura: R$ 165.

Só em maio. Depois vira outra caixa.
```

**Primary Text — Variação B (recorrência / estilo de vida):**
```
Você não precisa decidir o que tomar todo mês.

A gente manda — 5 suplementos curados pra quem passou dos 55, direto na sua porta, todo dia 10.

Sem contrato. Cancela quando quiser.

A caixa de maio abre as assinaturas HOJE.
```

**Primary Text — Variação C (escassez):**
```
Só 400 caixas de maio. Quando acabar, acabou.

5 produtos premium de longevidade por R$ 165 (valor avulso: R$ 285).

Garanta a sua antes de sexta.
```

**Título do anúncio (headline):**
- A: `Caixa Douravita Maio 2026`
- B: `5 suplementos por R$ 165/mês`
- C: `Assinatura de longevidade`

## Variações A/B do Formato

1. **V1 — Fundo Rosa-Coral:** substitua background azul-noite por coral #E94560 + selo edition em branco. Mais vibrante, leitura "lifestyle/beauty". Usa quando `PRODUCT_STYLE: playful` ou target feminino.
2. **V2 — Caixa Fechada + Teaser:** mostre a caixa fechada com lid levemente entreaberta e apenas 1 produto "espiando". Aumenta curiosidade e CTR, reduz value-stack perception (usar quando já há awareness da marca).
3. **V3 — Flat-Lay Puro:** remova a caixa e faça flat-lay top-down com 5-7 itens em grid perfeito, labels escritas sobre cada item. Estética editorial tipo revista, melhor para warm audience que já entende o conceito.

## Compliance (BR)

- **CDC:** valor economizado deve refletir soma real dos preços avulsos dos últimos 30 dias. Não inflar.
- **Assinatura recorrente (Lei 14.181/21):** CTA e caption devem deixar claro que é cobrança recorrente, com política de cancelamento acessível.
- **Meta Ads:** ads de subscription com claim "cancele quando quiser" precisam de landing page cumprindo a promessa — caso contrário é reprovado.
- **Produto saúde (Douravita):** não prometer resultado clínico na imagem. Headlines de curadoria são ok; "cura X" ou "emagrece Y" não.

## Export Specs

- Formato: PNG (preferido para textura de caixa nítida) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F442-{box-slug}-{edicao}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code de assinatura
- Logo da marca em miniatura (rodapé)
- Termos legais ("*cobrança mensal, cancele quando quiser")
- URL / short link
- Selos regulatórios (ANVISA) quando caixa inclui suplemento

## Erros Comuns

1. **Caixa sem "vida" visual:** caixa fechada e produtos escondidos matam o reveal — o formato vive do flat-lay aberto. Sempre mostrar 3+ itens.
2. **Edition tag ausente:** sem "EDIÇÃO [MÊS]" visível, o formato perde a urgência recorrente e vira box genérica.
3. **Mix de produto confuso:** mais de 8 itens no frame viram ruído. Limite a 5-7 e deixe respirar.
