---
id: F493
template_version: 2.0
name: Event / Gala Invitation
category: Nonprofit & Causes
subcategory: Fundraising Events & Galas
industry: multi
ad_type: static
angles: [evento, escassez, exclusividade, aspirational, social-proof]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [ticket-sales, lead-gen, donor-retention, brand-awareness]
avoid_for: [cold-audience, commodity-retail, impulse-buy]
event_tags: [gala-season, year-end-fundraiser, anniversary-event, black-tie]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: vertical-card }
  "4:5":  { pixels: "1080x1350", layout: vertical-card, recommended: true }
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
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — convite black-tie viola visual editorial" }
    - { id: taboola_feed_square,    reason: "Native — aspecto aspirational não casa com artigos informativos" }
    - { id: taboola_midarticle,     reason: "Native — mid-article exige humildade visual" }
    - { id: yt_masthead,            reason: "16:9 quebra hierarquia do convite vertical" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para data + local + CTA" }
    - { id: gdn_mobile_banner,      reason: "320x50 — insuficiente para convite" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res desktop destrói a estética black-tie" }
---

# Event / Gala Invitation

Convite estático para evento filantrópico — jantar beneficente, gala, leilão anual. Estética black-tie com tipografia editorial, data em destaque e foto atmosférica de salão. Usar para venda de ingressos/mesa e patrocínio de evento; funciona excepcionalmente em retargeting para quem doou no último ano.

## Psicologia

- **Exclusividade aspiracional:** convite formal ativa o senso de pertencimento a um grupo de "pessoas que importam" — o ingresso é vendido como acesso, não como bilhete.
- **Escassez temporal:** data fixa do evento cria deadline real (não artificial) que elimina procrastinação na decisão de compra de mesa/ingresso.

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto profundo #0A0A0A ou bordô #4A1D2A
- Texto primário: champanhe #EDD7B7 ou branco puro
- Destaque: dourado metálico #D4A84B nos números e ornamentos
- Divisor: linha fina dourada (1px)
- CTA: dourado sólido com texto preto OU outline dourado com texto champanhe

**Tipografia:**
- Nome do evento: serifa display (Bodoni, Didot, Playfair Display Black)
- Data: sans-serif geométrica (Futura, Montserrat Light)
- "Save the Date" kicker: small-caps tracked-out em sans-serif
- Body: serifa regular (Lora, Cormorant)

**Iluminação do elemento visual:** se houver foto atmosférica, luz quente de lustres, bokeh dourado desfocado, contraste alto (preto profundo + highlights champanhe). Tons quentes, sombras densas.

**Fundo:** preto liso com leve 4% grain cinematográfico OU foto atmosférica de salão com overlay preto 60%. Opcional: ornamento art-deco dourado em moldura retangular fina.

**Saturação:** neutra nos champanhes e dourados. Se foto atmosférica, levemente dessaturada -10%.

## Layout por Aspect Ratio

**1:1 / 4:5 (vertical-card — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Moldura retangular dourada fina com ornamento art-deco nos cantos (opcional)
2. Topo: kicker small-caps champanhe "SAVE THE DATE" ou "O CONVITE"
3. Nome do evento em serifa display gigante centralizado (30% da altura)
4. Edição do evento em itálico abaixo ("3ª Edição", "Anual 2026")
5. Divisor linha fina dourada horizontal
6. Data em números grandes (dia + mês) centralizada
7. Local + cidade em uma linha pequena
8. CTA rectangular outline dourado ou sólido no rodapé
9. Logo da causa discreto canto inferior-centro

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: kicker "SAVE THE DATE"
- 12-40%: nome do evento em serifa display gigante
- 40-50%: edição + divisor dourado
- 50-70%: data e local
- 70-85%: CTA outline dourado full-width
- 95%: logo da causa pequeno

**16:9:** NÃO SUPORTADO. Convite é formato vertical por convenção editorial. Para placements 16:9, usar F492 (Corporate Partnership).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an elegant black-tie gala invitation nonprofit ad in {ASPECT_RATIO} aspect ratio for the event "{EVENT_NAME}" hosted by {CAUSE_NAME}.

COMPOSITION (vertical card layout):
- Background: deep black #0A0A0A with subtle 4 percent cinematic film grain, premium matte finish
- Optional thin gold #D4A84B rectangular frame border with minimal art-deco ornaments at each corner, inset 40px from edges
- Top center (10 percent): small-caps tracked kicker "{INVITATION_KICKER}" in champagne #EDD7B7 sans-serif
- Upper-center (30 percent height): event name "{EVENT_NAME}" in massive serif display typography (Bodoni Black / Playfair Display Black style) in champagne #EDD7B7, centered, tight leading, dramatic scale
- Just below name: edition label "{EVENT_EDITION}" in italic serif regular champagne, small scale
- Middle divider: single horizontal hairline in gold #D4A84B, 60 percent width, centered
- Center-lower: date "{EVENT_DATE}" in geometric sans-serif (Futura Light style) large, gold #D4A84B
- Below date: location "{EVENT_LOCATION}" in serif regular champagne, single line centered
- Bottom (15 percent): rectangular outline CTA button with gold #D4A84B border and champagne text "{CTA_TEXT}"
- Bottom-center (5 percent): small wordmark logo of "{CAUSE_NAME}" in understated champagne

STYLE:
- Black-tie editorial aesthetic, museum-gala polish, old-world glamour
- All text elements use solid flat colors with correct spelling mandatory
- Gold elements have a subtle metallic sheen, not bright yellow
- Clean symmetry, generous black space, no decorative clutter beyond art-deco corners
- Feels like a letterpress invitation mailed in a black envelope
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Event name in large serif
2. Event date
3. Event location
4. CTA button
5. Invitation kicker
6. Art-deco frame (can crop)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): kicker "{INVITATION_KICKER}" centered champagne
- 20-45%: event name "{EVENT_NAME}" in massive champagne serif display, centered
- 45-55%: edition label + horizontal gold hairline divider
- 55-72%: date "{EVENT_DATE}" in large gold geometric sans-serif
- 72-82%: location "{EVENT_LOCATION}" centered
- 82-92%: full-width outline CTA button with gold border and champagne text
- 96%: small cause wordmark centered

Everything else (palette, grain, art-deco elements, tone) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CAUSE_NAME` | sim | — | `"Instituto Douravita"` |
| `EVENT_NAME` | sim | — | `"Noite da Longevidade"` |
| `EVENT_EDITION` | sim | — | `"3ª Edição · 2026"` |
| `EVENT_DATE` | sim | — | `"15 de Novembro"` |
| `EVENT_LOCATION` | sim | — | `"Copacabana Palace · Rio de Janeiro"` |
| `INVITATION_KICKER` | sim | `"SAVE THE DATE"` | `"O CONVITE"` / `"GALA ANUAL"` |
| `CTA_TEXT` | sim | `"Garantir Minha Mesa"` | `"Comprar Ingresso"` / `"Patrocinar"` |
| `TONE` | sim | `"black-tie"` | `"black-tie"` / `"cocktail"` / `"editorial"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-event"` | `"nonprofit-event"` |
| `PRODUCT_STYLE` | sim | `"black-tie"` | `"black-tie"` / `"cocktail"` / `"garden-party"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#4A1D2A"` (substitui preto por bordô) |
| `USE_ART_DECO_FRAME` | não | `"true"` | `"true"` / `"false"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (convite formal):**
```
15 de novembro. Copacabana Palace.

A 3ª Noite da Longevidade reúne a ciência, a cultura e os apoiadores que fazem possível prolongar vidas saudáveis no Brasil.

Mesas limitadas. Dress code black-tie. Toda a arrecadação vai direto para pesquisa aplicada.

Garanta sua presença.
```

**Primary Text — Variação B (curadoria + exclusividade):**
```
Chef premiado. Leilão de arte contemporânea. Palestrantes da Harvard Medical School.

A Noite da Longevidade é mais que um jantar beneficente — é a noite em que decisores, pesquisadores e patronos se encontram em uma única mesa.

Mesas a partir de R$ 15 mil. Ingressos individuais esgotam primeiro.
```

**Primary Text — Variação C (curto):**
```
Uma noite. Uma mesa. Dez anos a mais de vida saudável para milhares.

Noite da Longevidade · 15 nov · Copacabana Palace.
```

**Título do anúncio (headline):**
- A: `Noite da Longevidade 2026`
- B: `Jantar Beneficente — Copa Palace`
- C: `Gala Anual · Mesas Limitadas`

## Variações A/B do Formato

1. **V1 — Bordô:** substitua fundo preto por bordô #4A1D2A, mantendo champanhe e dourado. Sensação mais romântica/outonal, ideal para eventos em maio-outubro.
2. **V2 — Foto Atmosférica:** substitua fundo liso por foto do salão com lustres, overlay preto 70%. Aumenta aspiração visual, ótimo para retargeting.
3. **V3 — Art-Deco Forte:** ornamento dourado mais elaborado nos cantos + tipografia serifa estreita (Didot). Estilo Great Gatsby, para eventos temáticos anos 20.

## Compliance (BR)

- **CDC Art. 37:** valor do ingresso deve estar claro na landing + informação sobre o que está incluso (jantar, leilão, bebidas).
- **Meta Ads:** eventos filantrópicos NÃO são categoria "Social Issues" — não precisam de declaração especial, mas o pixel de conversão deve segregar ticket-sales de donation.
- **ANVISA/ABNT:** se o evento servir bebidas alcoólicas, não destacar bebida como benefício visual (Lei Seca para publicidade de álcool).

## Export Specs

- Formato: PNG (preserva grain cinematográfico e dourado metálico) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F493-{evento-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve gerar estes elementos — adicione em overlay:
- Logo oficial da causa em vetor
- Logos de patrocinadores do evento (rodapé)
- QR code para compra de ingresso
- Fine print sobre política de cancelamento e dress code
- URL curta do evento
- Ícone/flecha do botão CTA

## Erros Comuns

1. **Tipografia moderna sans-serif no nome do evento:** quebra o tom black-tie. Sempre serifa display (Bodoni, Didot, Playfair Black).
2. **Dourado saturado tipo neon:** perde o ar metálico. Usar #D4A84B fosco, nunca #FFD700.
3. **Data em formato ambíguo (15/11 ou 11/15):** em mídia BR usar "15 de Novembro" por extenso para evitar confusão de formato americano/brasileiro.
