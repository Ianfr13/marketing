---
id: C70
template_version: 2.0
name: Tool Stack / Resources
category: E-Commerce & DTC
subcategory: Curated List Carousel
industry: multi
ad_type: carousel
angles: [curadoria, autoridade, utilidade, afiliacao, valor-gratuito]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [brand-awareness, save-share, lead-gen, afiliado, engajamento]
avoid_for: [flash-sale, bofu-direto, premium-luxo-exclusivo]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed, name: "Instagram Feed", aspect: "4:5", pixels: "1080x1350", recommended: true }
    - { id: fb_feed, name: "Facebook Feed", aspect: "4:5", pixels: "1080x1350" }
  unsupported:
    - { id: ig_stories,         reason: "Carousel nativo não existe em Stories" }
    - { id: ig_reels_cover,     reason: "Reels é vídeo" }
    - { id: fb_stories,         reason: "Idem IG Stories" }
    - { id: ig_explore,         reason: "Explore prioriza imagem única" }
    - { id: fb_marketplace,     reason: "Marketplace aceita apenas imagem única" }
    - { id: yt_shorts_cover,    reason: "Shorts é vídeo vertical" }
    - { id: yt_masthead,        reason: "Formato 16:9 não comporta sequência" }
    - { id: taboola_feed_thumbnail, reason: "Native single-image" }
    - { id: gdn_leaderboard,    reason: "Banners estáticos" }
    - { id: gdn_mobile_banner,  reason: "Idem GDN" }
funnel_stage_primary: tofu
---

# Tool Stack / Resources

Carrossel de curadoria — lista de ferramentas/recursos/produtos que o criador usa e recomenda em um domínio ("meu stack de saúde 55+", "as 8 ferramentas que mudaram meu marketing"). Cada slide = 1 item com nome, por que usa, resultado. Alto save rate, forte posicionamento de autoridade e ideal para cross-sell + afiliação.

## Psicologia

- **Autoridade por curadoria:** quem lista "minhas ferramentas" se posiciona como curador/expert — o produto da casa entra junto, ancorado pela vizinhança de itens bem escolhidos.
- **Efeito lista fechada + vizinhança:** produto próprio aparece lado-a-lado com produtos reconhecidos — herda credibilidade por associação (transferência cognitiva).

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: off-white clean (#F8F9FA) ou dark-theme charcoal (#1C1D20) — dependendo do público (B2C claro, tech/B2B escuro)
- Headings: navy #1A1A2E ou branco (dependendo do modo)
- Accent principal: azul-elétrico (#3B82F6) para tech ou verde #10B981 para wellness
- Texto body: grafite #374151
- Ícones de ferramenta: flat line art minimalista 80-120px
- Tag de categoria: pill rounded em accent com texto branco
- Slide capa e CTA: inverso do modo (dark se feed light, light se feed dark)

**Tipografia:**
- Número do item: Montserrat Black 120-140pt accent color
- Nome da ferramenta (grande): Montserrat Bold 50pt navy/charcoal
- Tag categoria: Inter Bold uppercase 14pt letter-spacing +2, branco em pill
- Descrição "PARA QUE SERVE": Inter Regular 22pt grafite, 2 linhas
- "POR QUE USO": Inter SemiBold 20pt grafite, com 1 palavra highlighted
- CTA: Montserrat Bold uppercase 26pt

**Iluminação (ícones/logos):** logos/ícones renderizados flat sem sombra; eventuais mockups de screen (app, produto) com soft shadow 14px blur 18% opacidade. Nenhuma iluminação dramática — estética "catálogo editorial de ferramentas".

**Fundo:** flat color + 3% noise + pequeno grid sutil 1% opacidade que evoca "planilha organizada". Ícones sobre fundo com micro-card de 20px rounded opcional.

**Consistência:** header "MEU STACK | {DOMAIN}" top-left, counter top-right, sistema de tag de categoria consistente ("SUPLEMENTO", "LIVRO", "APP") com cor por categoria.

## Sequência de Slides

**Total: 8 slides (flexível 6-10).** Estrutura padrão Stack:

- **Slide 1 — Capa:** "MEU STACK DE {DOMAIN}" + tagline + visual grid 6 ícones small.
- **Slide 2-6 — Um item por slide:** ícone/mockup grande + número + nome + tag categoria + "pra que serve" + "por que uso".
- **Slide 7 — O meu (produto da marca):** item da casa com mesma estética, mas com âncora emocional ("o que eu criei porque não existia").
- **Slide 8 — CTA Lista Completa:** "kit completo via link" ou "PDF com os links" + CTA.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de item (2-7):
1. Header (8%): "MEU STACK | {DOMAIN}" navy/charcoal esquerda, counter direita
2. Número do item pequeno top-left (~"03")
3. Ícone/mockup centralizado (50% altura) em card rounded opcional
4. Tag de categoria abaixo do ícone (pill rounded em accent)
5. Nome da ferramenta grande abaixo
6. "PARA QUE SERVE" label pequeno + 2 linhas
7. "POR QUE USO" label pequeno + 1-2 linhas
8. Footer (8%): progress + brand + counter

Slide capa (1): grid 6 mini-ícones + título grande.
Slide produto casa (7): mesmo layout mas com accent especial (borda dourada ou selo "made in house").
Slide CTA (8): lista compilada + CTA link-in-bio.

**9:16 (vertical):** NÃO SUPORTADO — carousel nativo Meta apenas em Feed.

**16:9:** NÃO SUPORTADO. Grid de ferramentas precisa da verticalidade.

## Prompt Template Nano Banana Pro

**Contexto geral:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Header "MEU STACK | {DOMAIN}" top-left, counter top-right
- Style: editorial curated list, minimal tech/wellness aesthetic, correct spelling mandatory, no shadows behind text

### Slide 1 (Capa)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a Tool Stack/Resources carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: {MODE_BG} with 4% grain and subtle 1% grid overlay
- Top label "MEU STACK" in accent {ACCENT_COLOR} Inter Bold uppercase 26pt letter-spacing +3
- Below label: headline "{COVER_HEADLINE}" in {MODE_TEXT} Montserrat Bold 54pt max 3 lines
- Below headline: subtitle "{COVER_SUBTITLE}" in {MODE_TEXT} Inter Regular 24pt 80% opacity max 2 lines
- Center: grid 3x2 of 6 small tool icons "{STACK_ICONS_PREVIEW}", each icon in rounded card 120x120px with 2px accent border, flat line art style, evenly spaced with 40px gutter
- Bottom-center: small accent arrow ">" with caption "cada item por que uso" Inter Medium 18pt {MODE_TEXT} 80%
- Top-right: counter "1/{TOTAL_SLIDES}" {MODE_TEXT} 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 14pt {MODE_TEXT} 60%

STYLE: curated list cover, editorial minimal, Output text in {LANGUAGE}, correct spelling mandatory

LAYER PRIORITY:
1. Cover headline
2. Icon grid preview
3. MEU STACK label
4. Subtitle
5. Swipe indicator
6. Brand/counter
```

### Slide 2-7 (Um Item)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Tool Stack carousel, ITEM slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: {MODE_BG} with 3% grain and 1% subtle grid
- Top header (8%): "MEU STACK | {DOMAIN}" in Inter Bold uppercase 18pt {MODE_TEXT_HEADER} letter-spacing +2, counter "{SLIDE_NUMBER}/{TOTAL_SLIDES}" right-side {MODE_TEXT_HEADER} 60%
- Top-left: small item number "{ITEM_NUMBER_PADDED}" in Montserrat Black 60pt accent color
- Center-upper: large tool icon or product mockup "{ITEM_VISUAL}" — flat line art style for abstract tools, editorial product mockup for physical items, centered in rounded card 400x400px with 2px accent border and subtle shadow 10px blur 14% opacity
- Below icon: category tag pill in accent color with white text "{CATEGORY_TAG}" Inter Bold uppercase 14pt letter-spacing +2, rounded-full, 32px height
- Below tag: tool name "{TOOL_NAME}" in Montserrat Bold 48pt {MODE_TEXT_HEADING} max 2 lines
- Below name: "PARA QUE SERVE" label in accent uppercase 14pt letter-spacing +2, then body "{TOOL_PURPOSE}" in Inter Regular 22pt {MODE_TEXT_BODY} max 2 lines
- Below that: "POR QUE USO" label in accent uppercase 14pt, then body "{WHY_I_USE}" in Inter SemiBold 22pt {MODE_TEXT_BODY} max 2 lines with one keyword highlighted in accent
- Footer (8%): progress bar accent + "{BRAND_NAME}" {MODE_TEXT_FOOTER} left + counter right

STYLE: editorial curated item card, clean minimal, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Tool icon/mockup
2. Tool name
3. Category tag
4. Purpose + why-use blocks
5. Item number
6. Header + footer
```

### Slide 7 Alternativo (Produto da Casa)

```
Same layout as item slide, with these additions:
- The card border around the icon is gold #D4A574 or special accent, 3px thick
- Small "MADE IN HOUSE" ribbon in top-right of the card in gold
- Below the "POR QUE USO" section, add a short sentence in accent italic: "{HOUSE_STORY_LINE}" (e.g., "Criei esse porque nenhum outro no mercado era puro o bastante")
```

### Slide Final (CTA Lista Completa)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for Tool Stack carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: {MODE_BG_INVERTED} with 4% grain (inverse of feed — if feed is light, this is dark)
- Top label "STACK COMPLETO" in accent Inter Bold uppercase 24pt letter-spacing +3
- Below label: headline "{CTA_HEADLINE}" in {MODE_TEXT_INVERTED} Montserrat Bold 48pt max 3 lines
- Center: list of all {TOTAL_ITEMS} tool names with small accent dots, in Inter SemiBold 22pt {MODE_TEXT_INVERTED}
- Below list: CTA subtext "{CTA_SUBTEXT}" in {MODE_TEXT_INVERTED} Inter Regular 22pt 80% max 2 lines
- Rectangular accent CTA button with contrasting bold text "{CTA_TEXT}", 45% width, 8px rounded corners
- Below CTA: micro line "{CTA_MICRO}" in {MODE_TEXT_INVERTED} 70% Inter Regular 18pt
- Top-right: "{TOTAL_SLIDES}/{TOTAL_SLIDES}" counter
- Bottom-left: "{BRAND_NAME}" Inter Regular 16pt

STYLE: bookend inverse, high contrast CTA, Output text in {LANGUAGE}

LAYER PRIORITY:
1. CTA button
2. CTA headline
3. Tool list summary
4. Brand mark
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `DOMAIN` | sim | — | `"saúde depois dos 55"` |
| `MODE` | sim | `"light"` | `"light"` / `"dark"` |
| `ACCENT_COLOR` | sim | — | `"#10B981"` (wellness) / `"#3B82F6"` (tech) |
| `COVER_HEADLINE` | sim | — | `"MEU STACK PRA SAÚDE 55+"` |
| `COVER_SUBTITLE` | sim | — | `"8 coisas que eu realmente uso todo dia"` |
| `TOTAL_ITEMS` | sim | `"6"` | `"5"` / `"6"` / `"8"` |
| `TOTAL_SLIDES` | sim | `"8"` | items + 1 capa + 1 CTA |
| `SLIDE_NUMBER` | sim | — | `"4"` |
| `ITEM_NUMBER_PADDED` | sim | — | `"03"` |
| `ITEM_VISUAL` | sim | — | `"flat line art icon of a black supplement jar labeled CREATINE"` |
| `CATEGORY_TAG` | sim | — | `"SUPLEMENTO"` / `"LIVRO"` / `"APP"` / `"ROTINA"` |
| `TOOL_NAME` | sim | — | `"Creatina monohidrato"` |
| `TOOL_PURPOSE` | sim | — | `"Reverter perda de massa magra e energia aos 55+."` |
| `WHY_I_USE` | sim | — | `"3g todo dia há 2 anos. Única coisa que não nego: consistência."` |
| `HOUSE_STORY_LINE` | não | — | `"Criei porque nenhuma no mercado tinha pureza 99.9%"` |
| `STACK_ICONS_PREVIEW` | sim | — | `"6 flat icons: jar, book, smartwatch, shoe, water bottle, sun"` |
| `CTA_HEADLINE` | sim | — | `"PDF COM TODOS OS LINKS"` |
| `CTA_SUBTEXT` | sim | — | `"Os 6 itens, com links diretos, no seu email em 1 min."` |
| `CTA_TEXT` | sim | `"QUERO O PDF"` | `"BAIXAR LISTA"` |
| `CTA_MICRO` | não | — | `"100% grátis"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"curador-honesto"` | `"curador-honesto"` / `"tech-review"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"tech"` / `"premium"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (curador direto):**
```
O stack exato que eu uso pra saúde depois dos 55.

6 itens: um livro, um app, um relógio, uma rotina, dois suplementos. Tá tudo aqui.

Desliza pra ver cada um e por quê.
```

**Primary Text — Variação B (história curadoria):**
```
Testei 40 coisas em 3 anos.

6 ficaram. Esses são.

👉 Cada um com o motivo de ter ficado. Sem afiliado em nenhum exceto um (o que eu criei).
```

**Primary Text — Variação C (lista fechada):**
```
"Me manda sua rotina completa" — recebo isso 20x por semana.

Aqui tá, em 6 slides. Livro, app, relógio, 2 suplementos, 1 rotina.

Salva pra consultar depois.
```

**Título do anúncio (headline):**
- A: `Meu stack 55+`
- B: `6 itens que eu uso todo dia`
- C: `Livro + app + 2 suplementos`

## Variações A/B do Formato

1. **V1 — Dark Mode Tech:** trocar para fundo charcoal #1C1D20 + accent azul-elétrico. Funciona melhor para audiência tech/B2B (stack de SaaS, dev tools).
2. **V2 — Scorecard (rating por item):** adicionar rating de 1-5 estrelas dourado em cada item. Mais densidade informacional, funciona em review-heavy niches (skincare, electronics).
3. **V3 — Stack Temporal (quando uso):** agrupar itens por momento do dia (manhã/tarde/noite) em vez de por categoria. Mais intuitivo para rotinas de wellness.

## Compliance (BR)

- **CDC + Art. 37:** recomendar ferramentas de terceiros é OK. Se existe relação de afiliação, precisa divulgar #ad ou "link afiliado" na legenda (IAB/CONAR).
- **Meta Ads:** listas de produtos podem ser aprovadas se não violarem políticas de marca (logos de terceiros podem cair em infração de trademark). Usar ícones estilizados em vez de logos reais é mais seguro.
- **ANVISA (suplementos Douravita):** incluir a creatina da casa na lista é OK se seguir disclaimer padrão (não substitui médico, não trata doença).

## Export Specs

- Formato: PNG (preferido) ou JPG 90%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo aspect ratio em todos os slides do set
- Nome do arquivo: `C70-stack-{tema}-slide-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Seta "deslize" precisa
- Logo Douravita real
- Logos reais de terceiros (quando usados) com permissão ou trocados por ícones estilizados
- QR code / short link no slide CTA
- Disclaimer de afiliação se aplicável (#ad)
- Fine print "resultados individuais"

## Erros Comuns

1. **Stack sem produto próprio:** formato perde ROI se todos os itens são afiliados/third-party — incluir pelo menos 1 produto da casa (slide 7) com narrativa honesta.
2. **Itens sem "por que eu uso":** só nomear sem a razão pessoal vira catálogo frio. O "por que" é o diferencial do formato curadoria.
3. **Categorias inconsistentes:** misturar "LIVRO", "SUPLEMENTO" e "minha xícara favorita" quebra a confiança editorial. Manter 4-5 categorias claras.
