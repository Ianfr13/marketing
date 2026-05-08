---
id: F247
template_version: 2.0
name: Runway / Lookbook Card
category: E-Commerce & DTC
subcategory: Beauty, Fashion & Luxury — Editorial
industry: fashion
ad_type: static
angles: [status, aspiracional, editorial, brand-building]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, desire-building, launch, collection-reveal, style-aspirational]
avoid_for: [conversao-direta-bofu, price-driven, b2b-enterprise]
event_tags: [fashion-week, colecao-nova, launch, seasonal-drop]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: editorial }
  "4:5":  { pixels: "1080x1350", layout: editorial, recommended: true }
  "9:16": { pixels: "1080x1920", layout: full-body }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native editorial 16:9 quebra o porte vertical da foto" }
    - { id: taboola_feed_square,    reason: "Native — lookbook parece editorial publicitário" }
    - { id: taboola_midarticle,     reason: "Native — formato fashion não combina com artigos" }
    - { id: yt_masthead,            reason: "Wide 16:9 — corta figure humana vertical" }
    - { id: gdn_leaderboard,        reason: "728x90 — impossível renderizar figura" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível renderizar figura" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_marketplace,         reason: "Contexto marketplace contradiz posicionamento editorial" }
    - { id: fb_right_column,        reason: "Low-res desktop — mata textura de tecido" }
funnel_stage_primary: tofu
---

# Runway / Lookbook Card

Anúncio estático editorial com foto de modelo em passarela, estúdio ou ambiente arquitetônico — posicionando a marca como high-fashion. Usar em lançamento de coleção, construção de desejo em topo de funil e aquecimento de audiência fria com branding forte.

## Psicologia

- **Transferência de status:** a estética editorial faz o cérebro equivaler a marca a casas de luxo consolidadas, mesmo que seja DTC.
- **Desejo aspiracional:** a figura humana em pose confiante cria identificação projetiva ("quero me ver assim").

## Visual DNA

**Paleta (uso exato):**
- Fundo: concreto liso (#D4CFC7), off-white editorial (#EDE8E1), ou preto absoluto (#0A0A0A) para drama
- Acento tipográfico: preto grafite (#111111) ou off-white (#F5F2EC)
- Tom de pele e roupa: preservados sem filtro — grade editorial neutra
- Pontual: um único tom de destaque da coleção (ex.: bordô #8B1A1A ou verde-oliva #4A5D3A)

**Tipografia:**
- Nome da coleção: serif high-contrast (Didot, Bodoni, GT Sectra) em light weight
- Tag "LOOKBOOK" ou estação: sans-serif condensada Bold caixa alta com tracking amplo (200+)
- Crédito de edição: micro-text serif italic no rodapé

**Iluminação do produto/modelo:** key light hard a 30° com fill suave oposto. Rembrandt ou butterfly lighting no rosto. Sombra profunda mas detalhe mantido (não blown-out). Iluminação deve sugerir estúdio Profoto ou luz natural de passarela.

**Fundo:** liso/arquitetônico com 0 pattern. Grão fino 4% estilo filme Portra 400 para textura editorial.

**Saturação:** baixa a neutra, tendendo a desaturada. Sem Instagram-filter. Preto profundo verdadeiro, branco com leve calor.

## Layout por Aspect Ratio

**1:1 / 4:5 (editorial — ig_feed, fb_feed, ig_explore):**
1. Modelo em pé ocupando 60-75% da altura, posicionado no terço esquerdo ou centralizado com crop meio-corpo
2. Tag "LOOKBOOK — [STAÇÃO/ANO]" no topo em tracking amplo
3. Nome da coleção em serif fino no canto oposto ao modelo (~18% da altura do canvas)
4. Crédito de edição ("Photographed by... / Styling by...") em micro-text no rodapé
5. Sem CTA grande na imagem — opcionalmente apenas "SHOP THE COLLECTION" em caixa alta fina na base

**9:16 (vertical full-body — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Figura em corpo inteiro, verticalidade máxima
- Top 10%: tag "LOOKBOOK" centralizado
- 10-85%: modelo full-body, pose estática, uma perna ligeiramente à frente
- 85-92%: nome da coleção em serif fino
- 92-100%: "SHOP THE COLLECTION" em caixa alta (fora da safe zone, ok se perder)

**16:9:** NÃO SUPORTADO. Formato editorial fashion é vertical por natureza — wide corta a figura ou perde a textura. Usar F137 (Lifestyle Banner Editorial) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-fashion Runway / Lookbook Card editorial ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME} {COLLECTION_NAME} collection.

COMPOSITION (editorial layout):
- Setting: {SETTING_DESCRIPTION} with clean architectural background in {BACKGROUND_COLOR}
- Subject: photorealistic editorial portrait of {MODEL_DESCRIPTION} wearing {OUTFIT_DESCRIPTION}, confident runway-stance or editorial pose, positioned in the left third of frame occupying 60-70% of canvas height
- Lighting: hard key light from 30 degrees with gentle fill opposite, Rembrandt pattern on the face, preserved shadow detail, editorial studio quality reminiscent of Mario Testino or Steven Meisel
- Top area: small tag "{LOOKBOOK_TAG}" in uppercase sans-serif with wide letter-spacing, thin weight, color {TEXT_COLOR}
- Opposite side of the model: collection name "{COLLECTION_NAME}" in light-weight high-contrast serif typography (Didot / Bodoni style), color {TEXT_COLOR}, arranged vertically or in 2 lines
- Bottom micro-text: "{EDITORIAL_CREDIT}" in small serif italic, barely visible

STYLE:
- Editorial high-fashion magazine aesthetic, Vogue / Dazed / AnOther magazine sensibility
- Film grain texture subtle 4%, Portra 400 film simulation feel
- Desaturated neutral grade, no Instagram filter, preserved skin tones and fabric texture
- Single flat accent color only if it comes from the outfit itself
- All typography flat, hairline weights preferred, correct spelling mandatory
- Quiet confidence — no hard sell, no discount, no CTA button
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Model figure
2. Collection name typography
3. Lookbook tag
4. Background setting
5. Editorial credit

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical full-body layout:
- Safe zones: avoid top 250px and bottom 250px
- Full canvas: model in full-body runway stance, occupying vertical axis completely
- Top (10%): centered tag "{LOOKBOOK_TAG}"
- Bottom (85-92%): collection name "{COLLECTION_NAME}" in light serif, centered
- Bottom edge (92-100%): optional "SHOP THE COLLECTION" in thin uppercase (may be cropped by Stories UI)

Everything else (lighting, grade, film grain, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `COLLECTION_NAME` | sim | — | `"Longevity Edit — Outono 26"` |
| `MODEL_DESCRIPTION` | sim | — | `"Brazilian woman age 55, silver hair, natural makeup, athletic build"` |
| `OUTFIT_DESCRIPTION` | sim | — | `"tailored black blazer, minimalist white tee, olive wide-leg trousers"` |
| `SETTING_DESCRIPTION` | sim | — | `"minimal studio with seamless concrete wall, single spotlight"` |
| `BACKGROUND_COLOR` | sim | `"#D4CFC7"` | `"#D4CFC7"` / `"#EDE8E1"` / `"#0A0A0A"` |
| `TEXT_COLOR` | sim | `"#111111"` | `"#111111"` or `"#F5F2EC"` on dark bg |
| `LOOKBOOK_TAG` | sim | `"LOOKBOOK — OUTONO 26"` | `"SS26"` / `"EDITORIAL"` / `"COLLECTION III"` |
| `EDITORIAL_CREDIT` | não | `"Photographed in São Paulo"` | `"Photographed by [Name]"` |
| `PRODUCT_CATEGORY` | sim | — | `"fashion"` / `"beauty-luxury"` / `"wellness-premium"` |
| `PRODUCT_STYLE` | sim | `"luxury"` | `"luxury"` / `"minimalist"` / `"editorial"` |
| `TONE` | sim | `"editorial-quiet"` | `"editorial-quiet"` / `"dramatic-dark"` / `"soft-romantic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (editorial silencioso):**
```
Longevity Edit, Outono 26.

Uma coleção para quem entendeu que cuidar do corpo aos 55 é mais elegante do que qualquer peça de luxo.

Disponível agora em douravita.com.br
```

**Primary Text — Variação B (narrativa da coleção):**
```
Cada cápsula da nova linha foi formulada com o mesmo rigor de uma peça de alta-costura: cortes limpos, matéria-prima nobre, propósito exato.

Longevity Edit — Outono 26.
```

**Primary Text — Variação C (convite aspiracional):**
```
Envelhecer como arte.

Conheça a Longevity Edit — a primeira coleção Douravita pensada como um guarda-roupa para o seu corpo.
```

**Título do anúncio (headline):**
- A: `Longevity Edit — Outono 26`
- B: `A nova coleção chegou`
- C: `Envelhecer como arte`

## Variações A/B do Formato

1. **V1 — Preto Absoluto:** fundo #0A0A0A, tipografia em off-white #F5F2EC, modelo iluminado por single rim light. Máximo drama. Use para launch de coleção única.
2. **V2 — Outdoor Architectural:** substitua studio por arquitetura brutalista real (concreto bruto, escadaria, espelho d'água). Modelo menor no frame, ambiente domina. Tom mais Balenciaga.
3. **V3 — Dupla / Pair:** duas modelos interagindo sutilmente, poses complementares. Funciona para coleção unisex ou "ritual a dois".

## Compliance (BR)

- **CDC:** se a peça mostrada na foto não estiver disponível para compra, é obrigatório indicar "Peça de referência editorial, modelo à venda em variantes". Evitar bait-and-switch.
- **Meta Ads:** modelo deve aparentar ≥18 anos em roupas adultas; se beleza/cosméticos, evitar retoque excessivo que viole diretriz de "beauty standard distortion".
- **Produto saúde (Douravita):** se a coleção for de suplementos, não posicionar o produto como acessório estético ("fashion pill") — o conteúdo editorial é sobre lifestyle, não sobre eficácia.

## Export Specs

- Formato: PNG (recomendado para preservar grão e textura) ou JPG 95% (<1MB)
- Color space: sRGB (Display P3 permitido para feed moderno)
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F247-{colecao-slug}-{look}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em wordmark discreto (rodapé)
- URL / handle do Instagram
- Selo "NEW COLLECTION" se aplicável
- Código de desconto
- Ícone de carrinho ou CTA transacional (quebra a estética)
- Preço (nunca em lookbook — só em ficha de produto)

## Erros Comuns

1. **Pose sorridente de catálogo:** destrói a estética editorial. Expressão neutra, olhar fora de câmera ou direto forte é obrigatório.
2. **Overlay de preço ou desconto:** fórmula lookbook não convive com promo. Se precisa empurrar venda, use F121 (Price-Drop).
3. **Fundo com pattern ou cenário "vida real":** cozinha, sala de casa, praia random quebram o contrato editorial. Use concreto, studio seamless, arquitetura icônica ou natureza composta.
