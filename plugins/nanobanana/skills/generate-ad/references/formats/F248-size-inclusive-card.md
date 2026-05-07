---
id: F248
template_version: 2.0
name: Size Inclusive Card
category: E-Commerce & DTC
subcategory: Beauty, Fashion & Luxury — Inclusive
industry: fashion
ad_type: static
angles: [inclusao, representatividade, size-range, brand-values]
funnel_stages: [tofu, mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, new-audience, trust-building, conversao-direta, inclusive-positioning]
avoid_for: [premium-luxo-exclusivo, b2b-enterprise, tokenism-superficial]
event_tags: [mes-da-mulher, size-inclusion-week, launch-linha]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: group }
  "4:5":  { pixels: "1080x1350", layout: group, recommended: true }
  "9:16": { pixels: "1080x1920", layout: stacked }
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
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Thumbnail 16:9 — grupo vertical de modelos não cabe" }
    - { id: yt_masthead,            reason: "Wide 16:9 — quebra composição em grupo vertical" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para múltiplas figuras" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: gdn_leaderboard,        reason: "728x90 — idem" }
    - { id: fb_right_column,        reason: "Low-res — perde detalhe facial e corpo" }
---

# Size Inclusive Card

Anúncio estático que apresenta múltiplas modelos em corpos/tamanhos diferentes (plus size, petite, tall, mid-size) vestindo a mesma peça ou produto, com grade de tamanhos explicitada. Usar para abrir audiência nova, construir confiança e sinalizar que a marca atende um range real.

## Psicologia

- **Identificação imediata:** ver corpo semelhante ao próprio remove a objeção invisível "será que serve em mim?" antes de ela se formar.
- **Sinal de valores da marca:** inclusão genuína (não tokenista) comunica cuidado com cliente, aumenta NPS e recompra.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white quente (#F5EFE6) ou pastel neutro (#E8DED0)
- Texto principal: preto grafite (#1A1A1A)
- Highlights de tamanho: faixa sólida colorida por modelo (#D97757 terracota, #6B8E5A sálvia, #3B5998 denim, #C9A25A mostarda)
- Pele e roupas: grade natural preservada, sem saturação artificial

**Tipografia:**
- Tag principal "TODAS COUBEMOS" ou nome da linha: sans-serif humanista (Inter, Graphik) Bold
- Labels de tamanho sob cada modelo: Inter Regular caixa alta com tracking amplo (200)
- Range de tamanhos (PP — 5XL): Montserrat Black

**Iluminação:** key light suave frontal (softbox grande) a 15° acima, fill quase 1:1 para eliminar sombra agressiva — iluminação democrática, sem "hero lighting" em nenhuma modelo. Drop shadow suave e igual sob todas: ângulo 90° direto abaixo, blur 40px, preto 20% opacidade.

**Fundo:** cor sólida sem pattern, grão fino 3%. Todas as modelos sobre a mesma superfície/linha de chão implícita.

**Saturação:** média; tons de pele mantidos com naturalidade. Nenhuma modelo mais iluminada ou saturada que as outras.

## Layout por Aspect Ratio

**1:1 / 4:5 (group — ig_feed, fb_feed, ig_explore):**
1. Tag "TODOS OS CORPOS" / "SIZE INCLUSIVE" no topo em caixa alta
2. 3-5 modelos em linha horizontal, meio-corpo ou corpo inteiro, espaçadas igualmente
3. Cada modelo tem um label de tamanho embaixo ("TAM P" / "TAM XG" / "TAM 5XL")
4. Range de tamanhos explícito na base: "DE PP ATÉ 5XL"
5. Nome da linha/coleção em serif discreto ao centro superior ou inferior
6. CTA opcional lateral: "VER GRADE COMPLETA"

**9:16 (stacked — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: tag "TODOS OS CORPOS"
- 10-85%: 2-3 modelos empilhadas verticalmente em bloco meio-corpo, cada uma com seu label de tamanho ao lado
- 85-92%: range "DE PP ATÉ 5XL" em Black
- 92-100%: CTA "VER GRADE" (fora da safe zone)

**16:9:** NÃO SUPORTADO. Grupo de 3-5 modelos em linha horizontal perde escala em wide; rostos ficam muito pequenos. Para banners wide, usar F137 (Lifestyle Banner) com 1-2 modelos.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Size Inclusive Card ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME} {PRODUCT_LINE_NAME}.

COMPOSITION (group horizontal layout):
- Background: warm off-white solid color {BACKGROUND_COLOR} with subtle 3% grain
- Subjects: {NUMBER_OF_MODELS} photorealistic Brazilian women of diverse body types — {MODELS_DESCRIPTION} — standing in a horizontal line, evenly spaced, each facing camera with relaxed confident posture, all wearing the same {OUTFIT_DESCRIPTION} in their respective sizes
- Each model occupies equal visual weight, none dominant, no hero lighting on one model
- Lighting: soft frontal key light from 15 degrees above, near-equal fill, democratic shadowing, uniform soft drop shadow beneath all models at 90 degrees angle, 20% opacity, 40px blur
- Top area: tag "{INCLUSIVE_TAG}" in uppercase sans-serif bold, centered
- Below each model: size label "{SIZE_LABEL_FORMAT}" (example: "TAM P", "TAM M", "TAM G", "TAM XG", "TAM 5XL") in uppercase Inter with wide tracking, charcoal #1A1A1A
- Bottom-center: range statement "{SIZE_RANGE}" (example: "DE PP ATÉ 5XL") in black ultra-bold condensed typography
- Upper-center or below tag: collection name "{PRODUCT_LINE_NAME}" in light serif

STYLE:
- Inclusive editorial photography, authentic not tokenistic, each body type posed with equal confidence
- Consistent uniform lighting across all subjects — no one photographed better than others
- Preserved natural skin tones and hair textures across diversity
- Outfits fit well on each body type (no visible pulling or poor tailoring)
- All text elements flat solid colors with correct spelling mandatory
- Warm trusted brand aesthetic, not overly commercial
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Group of models with uniform lighting
2. Size labels under each model
3. Range statement
4. Inclusive tag header
5. Collection name

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stacked layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10%): Inclusive tag "{INCLUSIVE_TAG}" centered
- Middle (10-85%): 2 to 3 models stacked vertically in mid-body crops, each with size label to the side (not below), same lighting rules, same outfit
- Lower (85-92%): range statement "{SIZE_RANGE}" in bold condensed
- Bottom (92-100%): optional CTA "VER GRADE COMPLETA" in uppercase

Everything else (lighting uniformity, grade, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_LINE_NAME` | sim | — | `"Linha Conforto Longevidade"` |
| `NUMBER_OF_MODELS` | sim | `"4"` | `"3"` / `"4"` / `"5"` |
| `MODELS_DESCRIPTION` | sim | — | `"ages 45-65, ranging petite to plus-size, diverse skin tones, natural silver to brown hair"` |
| `OUTFIT_DESCRIPTION` | sim | — | `"relaxed cream ribbed longsleeve and olive joggers, activewear cut"` |
| `INCLUSIVE_TAG` | sim | `"TODOS OS CORPOS"` | `"SIZE INCLUSIVE"` / `"VISTE QUEM VOCÊ É"` |
| `SIZE_LABEL_FORMAT` | sim | `"TAM P / M / G / XG / 5XL"` | customizável |
| `SIZE_RANGE` | sim | `"DE PP ATÉ 5XL"` | `"DO 36 AO 54"` / `"XS—5XL"` |
| `BACKGROUND_COLOR` | sim | `"#F5EFE6"` | `"#F5EFE6"` / `"#E8DED0"` |
| `PRODUCT_CATEGORY` | sim | — | `"fashion-activewear"` / `"lifestyle-apparel"` |
| `PRODUCT_STYLE` | sim | `"inclusive-warm"` | `"inclusive-warm"` / `"minimalist"` / `"editorial"` |
| `TONE` | sim | `"celebratory-authentic"` | `"celebratory-authentic"` / `"quiet-confident"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"VER GRADE COMPLETA"` | `"COMPRAR NO MEU TAMANHO"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (pertencimento):**
```
Aos 55, 60, 65 — o seu corpo mudou. Nossa grade acompanha.

Linha Conforto Douravita, agora DO 36 AO 54.
Porque ninguém devia deixar de se cuidar por não achar o próprio tamanho.

Achou o seu? É só clicar.
```

**Primary Text — Variação B (dado + convite):**
```
70% das brasileiras acima de 50 anos vestem M ou maior — mas a maioria das marcas só faz até G.

A gente decidiu fazer diferente: Linha Conforto Douravita vai do 36 ao 54.

Confira a grade completa.
```

**Primary Text — Variação C (leveza):**
```
Não é "curvy", "plus", "petite" — é gente.

Linha Conforto Douravita, a mesma peça, a sua grade: do 36 ao 54.
```

**Título do anúncio (headline):**
- A: `Do 36 ao 54 — todas coubemos`
- B: `Sua grade, sem concessão`
- C: `Linha Conforto Douravita`

## Variações A/B do Formato

1. **V1 — Closeup de Caimento:** em vez de 4 modelos em linha, 2 modelos grandes lado a lado em meio-corpo, mostrando caimento da peça em corpos diferentes. Funciona como prova visual de ajuste.
2. **V2 — Flat Lay de Grade:** produto em flat lay com as várias peças em diferentes tamanhos abertas lado a lado, sem modelos. Mais conceitual, menos emocional. Use para reaquecimento.
3. **V3 — Rosto + Tamanho (Triptico):** 3 retratos em closeup com label de tamanho grande sob cada, cores de fundo diferentes. Alto contraste, bom em Stories.

## Compliance (BR)

- **CDC:** todas as medidas mostradas precisam corresponder ao estoque real — listar "disponibilidade sujeita a estoque" se aplicável. Tamanho extremo (5XL) sem estoque real é propaganda enganosa.
- **Meta Ads:** evitar linguagem que pressuponha "antes e depois de emagrecer" ou estigmatize corpos — o formato é sobre inclusão, não transformação.
- **Representatividade:** uso de modelos reais (não modelos tratadas para parecer diferentes corpos). Créditos das modelos no post quando contratadas.
- **Produto saúde (Douravita):** se a linha for de suplementos em vez de roupas, adaptar — "todos os corpos" vira "todas as fases" e os tamanhos viram doses/ciclos.

## Export Specs

- Formato: PNG ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F248-{linha-slug}-{grupo}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em wordmark (rodapé)
- URL / handle
- Botão CTA gráfico com seta
- Selo "Frete grátis acima de R$ X"
- Badge "ESTOQUE REAL" se estiver destacando disponibilidade
- Crédito do fotógrafo e stylist (texto pequeno)

## Erros Comuns

1. **Uma modelo "hero" no centro e outras menores nas laterais:** hierarquiza os corpos e anula a mensagem de inclusão. Todas com o mesmo peso visual, ponto.
2. **Outfits diferentes por modelo:** perde o ponto de "mesma peça, corpos diferentes". A peça tem que ser a mesma para evidenciar caimento.
3. **Tokenismo:** incluir 1 modelo plus-size entre 4 magras, ou 1 modelo negra entre brancas, é lido como marketing. O equilíbrio deve ser genuíno.
