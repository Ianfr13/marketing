---
id: F439
template_version: 2.0
name: Exclusive Color / Variant
category: Launches & Crowdfunding
subcategory: Variant & Limited Edition
industry: multi
ad_type: static
angles: [exclusividade, colecionavel, novidade, variacao-limitada]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [launch-variante, cross-sell-base, collector-edition, seasonal]
avoid_for: [cold-audience-commodity, flash-sale, b2b-enterprise]
event_tags: [launch, limited-edition, color-drop, seasonal-variant]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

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
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — promo de variante colorida viola diretriz editorial" }
    - { id: taboola_feed_square,    reason: "Native — tag EXCLUSIVE parece promo agressiva" }
    - { id: taboola_midarticle,     reason: "Native — lançamento de cor/variante fora de contexto editorial" }
    - { id: gdn_leaderboard,        reason: "728x90 — produto colorido não lê em banner estreito" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
---

# Exclusive Color / Variant

Anúncio estático lançando uma nova cor, sabor ou variante limitada do produto existente, com linha de variantes disponíveis exibida e a nova em destaque. Estética editorial limpa, cor da nova variante dominando a paleta. Usar para linhas fashion, cosméticos, suplementos com sabores, edições sazonais e colecionáveis.

## Psicologia

- **Escassez colecionável + variedade:** nova variante dispara instinto colecionador em quem já tem — upsell natural na base existente sem reposicionar preço.
- **Novidade pura (dopaminergic):** cor/sabor novo ativa dopamina de exploração ("quero a de outubro") — ciclo sustentável de lançamentos pequenos e recorrentes.

## Visual DNA

**Paleta (uso exato):**
- A paleta é ditada pela cor da variante — ela ocupa 40-60% da imagem
- Fundo complementar: off-white neutro (#F5F5F0) OU tom análogo à cor da variante (30% mais claro/saturado)
- Texto principal: preto #0A0A0A ou branco, dependendo do contraste com a variante
- Tag "EXCLUSIVE" / "NOVA COR": branco sobre faixa preta OR preto sobre branco
- Acento secundário mínimo: dourado (#B7804A) ou preto

**Tipografia:**
- Nome da variante: Playfair Display Italic SemiBold OU Inter Black (depende do tom premium/moderno)
- Tag "EXCLUSIVE" / "EDIÇÃO LIMITADA": DM Mono Bold uppercase letter-spacing +250
- Nome da coleção: Inter SemiBold caixa alta
- Micro-info (quantidade limitada, lançamento): DM Mono Medium
- CTA: Inter SemiBold uppercase

**Iluminação do produto:** soft key light a 30° vindo de cima-esquerda, iluminação editorial tipo campanha de fragrância. Rim light sutil na cor da variante para realçar. Shadow suave: ângulo 30°, blur 40px, opacidade 18%.

**Fundo:** monocromático na cor análoga à variante OU off-white limpo com sutil textura (noise 3%). Sem elementos competindo com a cor do produto.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Tag "EDIÇÃO LIMITADA" ou "EXCLUSIVE" no topo, faixa fina preta ou branca
2. Produto em destaque (50-60% da altura), centralizado OU levemente off-center à esquerda, iluminado editorialmente
3. Abaixo ou ao lado do produto: nome da variante em tipografia editorial grande ("ÂMBAR DE OUTUBRO")
4. Linha inferior com a linha completa de variantes em miniatura (3-5 mini-ícones de cor com nomes), com a nova destacada em círculo ou contorno
5. Micro-info de escassez ("apenas 1.000 unidades", "outubro 2026")
6. CTA retangular discreto ("GARANTIR A NOVA COR")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-10%: tag EDIÇÃO LIMITADA
- 10-60%: produto hero vertical, centralizado, iluminação editorial
- 60-68%: nome da variante em destaque
- 68-80%: linha de variantes em miniatura
- 80-88%: micro-info de escassez
- 88-95%: CTA
- 95-100%: nome da coleção

**16:9 (wide — yt_masthead):** SUPORTADO. Layout horizontal tipo editorial de campanha — produto à esquerda 40%, bloco de texto à direita 60% com nome da variante, linha de variantes e CTA.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial Exclusive Variant launch ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} — new {VARIANT_TYPE} "{VARIANT_NAME}", with the visual language of a premium fragrance or fashion campaign.

COMPOSITION (horizontal layout):
- Background: {BACKGROUND_TONE} — either off-white neutral #F5F5F0 OR a monochromatic tone analogous to the variant color {ANALOGOUS_TONE} (30% lighter/more saturated), with subtle 3% grain
- Top 8%: thin centered bar — "EDIÇÃO LIMITADA" or "EXCLUSIVE" in DM Mono Bold uppercase letter-spacing +250, white on black OR black on white, contrasting with background
- Center 15-70%: photorealistic hero of {PRODUCT_HERO_VISUAL} in the new {VARIANT_COLOR_HEX} finish/flavor, occupying 50% of image width, centered or slightly off-center, soft key light from upper-left at 30 degrees, subtle rim light in variant color on right edge, editorial campaign quality, drop shadow at 30 degrees 18% opacity 40px blur
- Below product 70-80%: variant name "{VARIANT_NAME}" in Playfair Display Italic SemiBold OR Inter Black, color depends on contrast (dark graphite #0A0A0A on light BG or white on dark BG), large centered
- Bottom-middle 80-90%: horizontal strip showing the full variant line-up — 3-5 small product icons in a row, each in its variant color with a tiny DM Mono label below. The new "{VARIANT_NAME}" one is highlighted with a thin dark circle or outline
- Very bottom 90-95%: small micro-info line "{LIMITED_INFO}" (e.g. "apenas 1.000 unidades · {LAUNCH_PERIOD}") in DM Mono Medium gray
- Bottom 5%: subtle rectangular CTA button, thin outline only (not filled), "{CTA_TEXT}" in Inter SemiBold uppercase

STYLE:
- Editorial campaign aesthetic — fragrance / fashion / collectible visual language
- Variant color dominates without overwhelming product detail
- Product must look premium and photographed specifically for this campaign
- All text in solid flat colors, correct spelling mandatory
- Hierarchy: product > variant name > limited edition tag > line-up strip > CTA
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero in new variant
2. Variant name
3. EDIÇÃO LIMITADA tag
4. Line-up strip
5. CTA button
6. Limited info (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 0-10%: EDIÇÃO LIMITADA tag centered
- Middle 10-60%: product hero centered, enlarged, editorial lighting
- 60-68%: variant name in large editorial type
- 68-80%: line-up strip of variants (horizontal row of mini icons)
- 80-88%: limited info line
- 88-95%: CTA with thin outline
- 95-100%: collection name

Everything else (palette, lighting, typography) identical to base.
```

### Override 16:9 (yt_masthead)

```
Replace COMPOSITION with wide editorial layout:
- Left 40%: product hero centered, editorial lighting
- Right 60%: stacked text block — EDIÇÃO LIMITADA tag top, variant name large middle, line-up strip, limited info, CTA at bottom

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial-premium"` | `"editorial-premium"` / `"fashion"` / `"minimalist"` |
| `VARIANT_TYPE` | sim | — | `"sabor"` (color / flavor / finish / scent) |
| `VARIANT_NAME` | sim | — | `"ÂMBAR DE OUTUBRO"` |
| `VARIANT_COLOR_HEX` | sim | — | `"#B45309"` |
| `ANALOGOUS_TONE` | sim | — | `"warm amber cream #F5E9D4"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-amber creatine jar with gold foil label, October edition variant"` |
| `BACKGROUND_TONE` | sim | `"monochromatic-analogous"` | `"monochromatic-analogous"` / `"off-white-neutral"` |
| `LIMITED_INFO` | sim | — | `"apenas 1.000 unidades"` |
| `LAUNCH_PERIOD` | sim | — | `"outubro 2026"` |
| `CTA_TEXT` | sim | `"GARANTIR A NOVA COR"` | `"QUERO A DE OUTUBRO"` |
| `TONE` | sim | `"campaign-editorial"` | `"campaign-editorial"` / `"collector-limited"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (novidade colecionável):**
```
Apresentando: ÂMBAR DE OUTUBRO.

Edição limitada da Creatina Douravita com sabor de outono — cardamomo, canela e baunilha. Apenas 1.000 potes numerados.

A versão clássica segue disponível. Essa aqui, quando acabar, acabou.
```

**Primary Text — Variação B (editorial):**
```
Outubro merecia uma creatina própria.

Lançamos a ÂMBAR DE OUTUBRO — mesma fórmula premium, mas com notas sazonais (cardamomo + canela + baunilha).

Edição de 1.000 unidades. Embalagem numerada. Nunca mais volta.
```

**Primary Text — Variação C (colecionador):**
```
Quarta edição sazonal Douravita: ÂMBAR DE OUTUBRO. 🍂

Tem gente que já tá colecionando os sabores desde o primeiro lançamento.
Se você também é do time, link no perfil.
```

**Título do anúncio (headline):**
- A: `Âmbar de Outubro — edição limitada`
- B: `Nova cor. Nunca mais volta.`
- C: `1.000 potes numerados de outono`

## Variações A/B do Formato

1. **V1 — Coleção Completa:** mostrar todas as 4-5 variantes da linha em composição coletiva, com a nova em destaque levemente maior ou frente. Bom para campanhas de "colecione todos".
2. **V2 — Mood Board Ambiente:** posicionar o produto em cenário contextual (folha seca de outono, xícara de chá, cobertor) em vez de bodegón limpo. Mais emocional, campanha editorial.
3. **V3 — Detalhe Macro:** close extremo do rótulo ou da textura da cor da variante, produto inteiro aparece só na thumbnail. Para público premium que aprecia detalhes.

## Compliance (BR)

- **CDC + Art. 37:** "apenas 1.000 unidades" precisa ser literal — se vender 1.200, é enganosa. Travar estoque no sistema.
- **Meta Ads:** ads sazonais/edições limitadas rodam bem; evitar "vai acabar hoje" se a janela for maior que 24h.
- **ANVISA (suplemento Douravita):** variante de sabor precisa ter rótulo aprovado individualmente na ANVISA (cada SKU tem registro próprio). Não lançar variante sem reg.

## Export Specs

- Formato: PNG (preserva fidelidade de cor da variante) ou JPG 94% (arquivos <1MB)
- Color space: sRGB (com perfil embedded para fidelidade de cor em Meta)
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F439-{produto-slug}-{variant-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code
- Logo pequeno da marca (rodapé)
- Legal fine print ("*edição numerada enquanto durar o estoque")
- URL / short link
- Selos regulatórios (ANVISA)
- Label de número individual da edição (01/1000, etc.)

## Erros Comuns

1. **Cor da variante suja ou imprecisa:** se a cor do produto não corresponde ao hex declarado (dispersão de impressão ou grading), o ad perde legitimidade editorial. Exportar com perfil sRGB embedded.
2. **Ausência da linha completa:** se o viewer não vê as outras variantes, não entende que é "coleção" — vira produto único sem a vantagem do colecionável.
3. **Tag "EXCLUSIVE" grande demais:** a tipografia da tag deve ser sóbria e pequena. Se ocupa espaço demais, vira flyer promocional e perde o tom editorial.
