---
id: F242
template_version: 2.0
name: Seasonal Collection / Trend
category: E-Commerce & DTC
subcategory: Seasonal & Trend
industry: multi
ad_type: static
angles: [seasonality, trend, fomo, freshness, newness]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-launch, seasonal-drop, collection-reveal, fashion-retail-dtc]
avoid_for: [evergreen-utility, b2b-saas, deep-bofu-promo]
event_tags: [summer, winter, spring, fall, back-to-school, pride, festa-junina, carnaval, holiday]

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
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumbnail", aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: gdn_leaderboard,        reason: "728x90 — estética editorial sazonal precisa altura" }
    - { id: gdn_mobile_banner,      reason: "320x50 — coleção inteira não cabe" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res destrói vibe sazonal" }
---

# Seasonal Collection / Trend

Anúncio estático que apresenta **coleção nova ou produto dentro de estação/tendência específica** — verão, inverno, volta às aulas, festa junina, novembro rosa, moodboard de tendência visual. Usa paleta sazonal, props que comunicam timing ("tem hora certa"), e posiciona o produto como parte do zeitgeist atual. Gera FOMO de não-estar-atualizado.

## Psicologia

- **Relevância temporal (agora-ou-nunca):** estação é prazo natural; espectador sente que precisa agir antes de "passar o momento".
- **Pertencimento cultural:** coleção sazonal sinaliza que a marca entende o momento do consumidor — cria sensação de marca "atual", não datada.

## Visual DNA

**Paleta (uso exato) — varia por estação:**
- **Verão:** laranja queimado (#E76F51) + azul piscina (#4A90B8) + amarelo sol (#F4D06F) + creme areia (#F4E8D4)
- **Inverno:** azul ártico (#4A6B8A) + cinza fumaça (#8A8A8A) + bordô quente (#6B2132) + creme neve (#F4F4F2)
- **Primavera:** verde brote (#A3C47B) + rosa pêssego (#F4A896) + lilás lavanda (#C6A8D4) + creme (#FAF3E0)
- **Outono:** mostarda (#D4A574) + vermelho tijolo (#B5553D) + verde-oliva (#6B7F3F) + marrom madeira (#5D4A3A)
- Accent: sempre um tom saturado da estação + neutro quente

**Tipografia:**
- Headline de coleção: serif display (Playfair Display Bold, Cormorant Bold) OU display decorativa com DNA sazonal
- Nome da coleção: script italic (Cormorant Italic) ou sans condensed light
- Tag de estação: mono small-caps (Plex Mono Bold)
- Preço/CTA (se houver): sans clean (Inter)

**Iluminação:** key light reflete a estação — verão = golden hour 45° quente; inverno = luz difusa fria azul-acinzentada; primavera = manhã soft pastel; outono = side-light âmbar baixo. Sombras projetadas conforme estação (blur 25-35px, opacidade 25-30%).

**Fundo:** textura sazonal — areia fina de verão, neve granulada de inverno, pétalas de primavera, folhas secas de outono. Props (óculos de sol, cachecol, ramo de cerejeira, abóbora) em densidade moderada.

**Saturação:** alta na paleta sazonal sem exagerar. Fundo pode ser mais contrastado que o usual do catálogo — é permitido.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Produto (ou cluster de 2-3 produtos da coleção) em cena sazonal — não studio isolado
2. Props sazonais ao redor: 3-5 elementos característicos (óculos/sunscreen/areia pra verão; cachecol/luva/caneca pra inverno)
3. Headline em serif grande no topo-esquerda ("VERÃO 2026" / "COLEÇÃO OUTONO")
4. Nome da coleção em script abaixo ("coastal breeze" / "golden embers")
5. Tag de estação canto ("SEASONAL DROP" / "NEW SEASON")
6. Wordmark + CTA discreto inferior

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-20%: Tag de estação + headline grande
- 20-70%: Cena sazonal com produtos + props na vertical
- 70-80%: Nome da coleção em script
- 80-90%: CTA + wordmark

**16:9 (Masthead, Taboola):**
- Cena sazonal panorâmica à esquerda 60%, texto/collection name à direita 40%
- Funciona como lookbook cover horizontal

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a seasonal editorial collection static ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}, featuring {PRODUCT_CLUSTER} for the {SEASON_NAME} collection "{COLLECTION_NAME}".

COMPOSITION (seasonal lifestyle scene):
- Background: {SEASONAL_SURFACE} (fine beach sand / textured wool blanket / scattered dried autumn leaves / pastel linen) in {SEASON_PALETTE_SURFACE}, natural seasonal lighting
- {SEASON_LIGHT_DIRECTION} key light from {LIGHT_ANGLE} degrees at {LIGHT_TEMPERATURE}, seasonal mood — {SEASONAL_LIGHT_DETAIL}
- Center-left area: {PRODUCT_CLUSTER_VISUAL} — grouping of 2-3 products from the collection arranged organically, natural shadows below (blur 30px opacity 28%)
- Surrounding props: {SEASONAL_PROP_1}, {SEASONAL_PROP_2}, {SEASONAL_PROP_3}, {SEASONAL_PROP_4} — seasonal characteristic items scattered naturally around the products
- Top-left: headline "{HEADLINE}" in Playfair Display Bold caps 60pt, {HEADLINE_COLOR}, max 3 words
- Just below headline: collection name "{COLLECTION_NAME}" in Cormorant Italic 30pt, {ACCENT_HEX}, lowercase
- Top-right corner: small tag pill "{SEASON_TAG}" ({SEASON_TAG_EN}) in Plex Mono Bold caps, {ACCENT_HEX} outline rounded rectangle
- Bottom-left: subtle brand wordmark {BRAND_NAME} in refined typography
- Bottom-right (optional): small CTA text "{CTA_TEXT}" in sans medium caps

STYLE:
- Seasonal editorial lookbook aesthetic, magazine cover feel
- Color palette strictly on-season — no off-season tones bleeding in
- Products feel like they belong to the moment (context > product-isolated)
- Light quality matches season: warm golden for summer/fall, soft cool for winter, pastel bright for spring
- Surface texture is tactile — you can "feel" the sand/wool/leaves
- All text solid flat color, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product cluster
2. Headline
3. Collection name italic
4. Seasonal surface & props
5. Brand wordmark
6. Season tag pill
7. CTA text (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical seasonal spread:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): Season tag + headline centered or left-aligned
- Main (20-70%): Vertical seasonal scene with product cluster centered, seasonal props arranged around
- Mid (70-80%): Collection name in italic centered
- Lower (80-90%): CTA + brand wordmark

Everything else (palette, light, props) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CLUSTER` | sim | — | `"Creatina + Multivitamínico + Colágeno"` |
| `PRODUCT_CLUSTER_VISUAL` | sim | — | `"three supplement jars (black, amber, cream) arranged in an organic triangle"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial-seasonal"` | `"editorial-seasonal"` / `"minimal-moodboard"` / `"lookbook"` |
| `SEASON_NAME` | sim | — | `"VERÃO"` / `"INVERNO"` / `"PRIMAVERA"` / `"OUTONO"` |
| `COLLECTION_NAME` | sim | — | `"sol a pino"` / `"quentinho"` / `"renovação"` / `"dourado"` |
| `HEADLINE` | sim | — | `"VERÃO 2026"` / `"OUTONO"` |
| `SEASONAL_SURFACE` | sim | — | `"fine golden beach sand"` / `"cream wool blanket"` / `"pastel linen"` / `"autumn leaf carpet"` |
| `SEASON_PALETTE_SURFACE` | sim | — | `"warm golden creams"` / `"cool whites and grays"` |
| `SEASON_LIGHT_DIRECTION` | sim | — | `"warm golden hour"` / `"soft cool diffused"` / `"pastel morning"` / `"amber side"` |
| `LIGHT_ANGLE` | sim | — | `"45"` / `"30"` |
| `LIGHT_TEMPERATURE` | sim | — | `"5200K golden"` / `"6500K cool"` / `"4800K amber"` |
| `SEASONAL_LIGHT_DETAIL` | sim | — | `"long warm shadows, gentle sun flare"` / `"blue-cool diffused overcast"` |
| `SEASONAL_PROP_1` | sim | — | `"sunglasses"` / `"knitted scarf"` / `"pastel flower sprig"` / `"pumpkin"` |
| `SEASONAL_PROP_2` | sim | — | `"seashell"` / `"steaming ceramic mug"` / `"pink petal"` / `"dried wheat"` |
| `SEASONAL_PROP_3` | sim | — | `"linen hat"` / `"soft throw"` / `"spring leaf"` / `"cinnamon stick"` |
| `SEASONAL_PROP_4` | sim | — | `"iced drink glass"` / `"open book"` / `"tulip"` / `"amber honey jar"` |
| `SEASON_TAG` | sim | — | `"EDIÇÃO DE VERÃO"` / `"COLEÇÃO OUTONO"` |
| `SEASON_TAG_EN` | sim | — | `"SUMMER EDITION"` / `"FALL COLLECTION"` |
| `HEADLINE_COLOR` | sim | — | `"#E76F51"` / `"#4A6B8A"` / `"#A3C47B"` / `"#D4A574"` |
| `ACCENT_HEX` | sim | — | `"#F4D06F"` / `"#6B2132"` / `"#F4A896"` / `"#B5553D"` |
| `CTA_TEXT` | não | — | `"EXPLORAR COLEÇÃO"` |
| `TONE` | sim | `"editorial-lookbook"` | `"editorial-lookbook"` / `"playful-trend"` / `"minimal-mood"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (sazonal + oferta):**
```
Chegou: coleção de Verão Douravita. 🌅

Creatina + Magnésio + Multivitamínico pra rotina de calor intenso, praia, treino mais pesado, suor, desidratação, cansaço da tarde.

Kit das 3 com 15% OFF até 31/01. Link na bio.
```

**Primary Text — Variação B (educativa):**
```
No verão, o corpo pede 3 coisas:

✔ Mais eletrolitos (magnésio)
✔ Mais resistência muscular (creatina)
✔ Mais proteção imune (multi + Vit C)

Por isso a edição "Sol a Pino" junta os 3 essenciais pra essa época. Pega o kit.
```

**Primary Text — Variação C (tendência):**
```
2026 chegou com uma pauta clara: longevidade ativa.

Nossa coleção de verão entende o recado — os 3 suplementos que sustentam corpo em movimento nos dias mais quentes.

Coleção limitada. Link na bio.
```

**Título do anúncio (headline):**
- A: `Verão Douravita — kit 3x`
- B: `Edição "Sol a Pino" chegou`
- C: `Coleção Verão 2026`

## Variações A/B do Formato

1. **V1 — Moodboard Grid:** substituir cena única por grid 2×2 ou 3×3 misturando produto + props + textura + swatch de cor. Mais editorial/Pinterest, ótimo para seguidores de moda/beleza.
2. **V2 — Flat-Lay Editorial:** vista aérea 90° com produtos + props dispostos em composição simétrica tipo magazine spread. Clean e replicável para todas as estações.
3. **V3 — Macro Close:** close extremo de UM produto sobre superfície sazonal (só areia, só neve, só pétalas) sem cluster. Mais minimalista, destaca textura do fundo sazonal.

## Compliance (BR)

- **CDC Art. 37:** se menciona "edição limitada" e oferta permanece em estoque após o "fim", é propaganda enganosa. Respeitar janela sazonal declarada.
- **Meta Ads:** props sazonais não podem apelar a medo ("no verão você envelhece mais rápido"). Manter no aspiracional/positivo.
- **ANVISA (Douravita):** kits sazonais não podem prometer efeito combinado não testado. Manter bullets de benefício individual por produto.
- **Datas com risco religioso/cultural:** verificar contexto — Carnaval ok, Páscoa precisa cuidado em fórmulas com colágeno bovino, etc.

## Export Specs

- Formato: JPG 92% (fotos sazonais com textura) ou PNG se tipografia for muito ornada
- Color space: sRGB (paleta sazonal sofre em Adobe RGB)
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F242-{marca-slug}-{estacao}-{collection-slug}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos:
- Datas específicas de validade da coleção ("até 31/01")
- Preço riscado / valor promocional
- Logo vetorial da marca
- URL / QR code
- Selo regulatório
- CTA button com ícone/seta

## Erros Comuns

1. **Paleta fora de estação:** usar cores de outono (mostarda/vermelho tijolo) em anúncio de verão quebra o código sazonal. O cérebro detecta dissonância em <1s.
2. **Props genéricos:** óculos de sol + seashell já é clichê. Buscar props que tenham DNA da marca (se Douravita é Brasil 55+, talvez chapéu panamá em vez de sunglasses estilosas).
3. **Headline atemporal:** "Nova Coleção" não é sazonal. Tem que ter referência explícita ao período ("Verão 2026", "Outono", "Volta às Aulas") — senão perde o gatilho de timing.
