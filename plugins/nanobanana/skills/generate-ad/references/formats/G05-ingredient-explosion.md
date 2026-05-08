---
id: G05
template_version: 2.0
name: Ingredient Explosion
category: DTC Creative
subcategory: Visual World
industry: multi
ad_type: dtc-creative
angles:
- energy-attention
- natural-ingredients
- scroll-stop
- freshness-claim
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 4
text_heavy: false
generation_steps: 1
best_for:
- natural-product-launch
- ingredient-showcase
- ig_feed
- ig_explore
- fb_feed
avoid_for:
- price-driven
- bofu-urgency
- tech-b2b
- digital-only-product
event_tags:
- product-launch
- reformulation
- clean-label-campaign
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: centered
    recommended: true
  '4:5':
    pixels: 1080x1350
    layout: vertical
    recommended: true
  '9:16':
    pixels: 1080x1920
    layout: vertical-explosion
  '16:9':
    pixels: 1200x628
    layout: wide
    supported: false
placements:
  supported:
  - id: ig_feed
    name: Instagram Feed
    aspect: '4:5'
    pixels: 1080x1350
    recommended: true
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
    recommended: true
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
    recommended: true
  - id: ig_stories
    name: Instagram Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_reels_cover
    name: Instagram Reels Cover
    aspect: '9:16'
    pixels: 1080x1920
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: yt_masthead
    reason: 16:9 — explosão dinâmica perde força em wide estático
  - id: gdn_leaderboard
    reason: 728x90 — ingredientes flutuantes ilegíveis em banner
  - id: gdn_mobile_banner
    reason: 320x50 — zero espaço para explosão de ingredientes
  - id: taboola_feed_thumbnail
    reason: Native — dinamismo visual destoa editorial
  - id: fb_right_column
    reason: Low-res — detalhe de ingredientes perde
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, rendered with crisp
  label legibility, occupying 22-28% of the image height
template_text_defaults:
  BG_COLOR_NAME: deep navy
  BG_HEX: '#0F172A'
  BRAND_NAME: Douravita
  INGREDIENTS_LIST: amber softgel capsules, fish-oil droplets, micro EPA crystals
  INGREDIENT_ARRANGEMENT: frozen-burst arc around the bottle
  INGREDIENT_RENDER_SPEC: macro freeze, droplets glossy, capsules amber translucent
  LIQUID_POWDER_CLAUSE: fish-oil amber droplets and softgel capsules in suspended
    motion
  SUBHEAD: EPA+DHA puro, sem mercúrio, na forma triglicerídea
  TEXT_COLOR: '#FFFFFF'
---

# Ingredient Explosion

Produto ao centro com seus ingredientes reais (frutas, folhas, grãos, especiarias, pó) explodindo em composição dinâmica flutuante, congelados a 1/4000s contra fundo de cor sólida saturada. Comunica em 0.5s: "isso aqui é feito de coisa de verdade". Formato fotográfico tradicional de embalagem premium (Huel, Athletic Greens, Olipop, Graza) agora em ad.

## Psicologia

- **Clean-label heurística:** ingredientes visíveis flutuando = "eu vejo o que entra no produto" → sinal pré-atenção de transparência e qualidade.
- **Dinamismo captura:** movimento congelado em foto estática ativa circuito de detecção de movimento mesmo em imagem parada → atenção involuntária.
- **Freshness cue:** gotas d'água, farinha em suspensão, folha rasgando — todos são cues evolutivos de alimento "acabado de colher". Dispara sensação de premium/natural.

## Visual DNA

**Paleta:**
- Fundo: UMA cor sólida saturada que CONTRASTA com os ingredientes (branco lácteo sobre azul profundo, frutas vermelhas sobre amarelo manteiga, folhas verdes sobre rosa)
- Ingredientes: cores naturais, hiper-saturadas em 15-20% (para "pop")
- Produto central: cores fiéis à embalagem
- Texto: branco #FFFFFF ou preto #0A0A0A contrastando com fundo

**Tipografia:**
- Headline: sans-serif bold condensado (Helvetica Neue Bold, Futura Bold, Inter Bold)
- Tamanho: 6-8% da altura
- Posição: top-center (para não competir com a explosão)
- Zero shadow, cor sólida

**Iluminação:**
- High-speed studio light (flash sincronizado a 1/8000s)
- Key light frontal forte + rim light atrás para destacar bordas dos ingredientes
- Shadow mínima (cenário em suspensão, não em superfície)
- Color temp 5500K (neutro absoluto — ingredientes precisam aparecer em cor real)

**Explosão:**
- 8-15 ingredientes visíveis, distribuídos em dispersão radial ao redor do produto
- Variedade de alturas e ângulos (evitar padrão "círculo perfeito")
- Incluir pó, líquido, gotas ou farinha em suspensão quando aplicável (amplifica dinamismo)
- Ingredientes flutuam com rotação natural, não travados em grid

**Fundo:**
- Cor sólida saturada, 3% film grain
- Sem gradiente, sem textura, sem sombra no fundo — explosão é a estrela

## Layout por Aspect Ratio

**1:1 / 4:5 (ig_feed, fb_feed, ig_explore — recomendado):**
1. Centro absoluto: produto hero (22-28% da altura)
2. Raio de 40-50% do centro: ingredientes flutuando, distribuídos radialmente
3. Top 10%: headline curto (3-5 palavras)
4. Bottom 8%: subheadline tiny (ingredientes listados em caps) + CTA discreto
5. Respiro: 10-15% das bordas sem ingredientes (evita claustrofobia)

**9:16 (stories/reels/shorts — override):**
- Produto em terço médio, explosão vertical dominante
- Ingredientes ocupam alturas diferentes (topo/meio/base)
- Headline top safe zone, CTA bottom safe zone

**16:9:** NÃO SUPORTADO. Explosão em wide achata radialmente e perde dinamismo. Usar G02 Visual Metaphor em wide se precisar de formato horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
You are a world-class advertising art director and commercial photographer creating a bold, conceptual Ingredient Explosion advertisement for {BRAND_NAME}. This is a high-budget high-speed studio shoot — think Athletic Greens, Huel, Olipop, Graza olive oil, Recess, Poppi campaigns.

THE CONCEPT: the {PRODUCT_NAME} sits at the dead center of the frame. Around it, its real ingredients — {INGREDIENTS_LIST} — are exploding outward in a dynamic, floating composition, frozen in mid-air by a 1/4000s high-speed flash. The scene communicates "this product is made of REAL things" in 0.5 seconds.

COMPOSITION ({ASPECT_RATIO}):
- Background: flat saturated {BG_COLOR_NAME} ({BG_HEX}), completely solid, subtle 3% film grain — NO gradient, NO texture, NO props
- Dead center: {HERO_SCENE}
- Ingredients exploding outward from behind the product in a radial dispersion pattern — {INGREDIENT_ARRANGEMENT}
- {LIQUID_POWDER_CLAUSE}
- Top 10%: headline "{HEADLINE}" in large bold condensed sans-serif (Helvetica Neue Bold or Futura Bold), {TEXT_COLOR}, 7% image height, positioned to not overlap the explosion
- Bottom 7%: subheadline "{SUBHEAD}" listing key ingredients in caps, smaller weight, + minimal CTA

INGREDIENTS (render each with hyperreal detail):
{INGREDIENT_RENDER_SPEC}

LIGHTING:
- High-speed studio strobe frozen at 1/4000s: sharp, bright, zero motion blur
- Key light: strong frontal strobe from upper-left at 45 degrees
- Rim light: back-right at -10 degrees, creating separation of ingredients from background
- Minimal shadow on background (ingredients are in suspension, not on a surface)
- Color temp 5500K neutral — ingredients must appear in true color

HYPERREAL TEXTURES:
- Fruits: visible pulp, seeds, water droplets on skin, realistic specular highlights
- Grains/seeds: individual grain detail, natural surface texture
- Leaves: veins visible, realistic edge detail, slight curl
- Powder: individual particles in suspension, slight blur-streak to imply motion
- Liquid: droplets with realistic light refraction, non-uniform sizes
- Product packaging: label sharp and crisp, correctly spelled branding

REFERENCE IMAGE 1 (must follow if provided): This is the ACTUAL product. Reproduce the packaging with photographic accuracy — exact label, colors, logo, typography.

COLOR DISCIPLINE:
- Background is ONE solid saturated color that contrasts with the ingredients
- Ingredients in their true natural colors, slightly enhanced saturation (10-15% boost)
- Product in true packaging colors
- No third-color intrusions

ANTI-GENERIC DIRECTIVE:
This is NOT a flat-lay ingredient shot. This is NOT a product-on-wood-board shot. The ingredients must be CAUGHT IN MID-AIR, physically exploding outward, frozen by high-speed flash. If it looks like a still-life, push it toward dynamism. The energy of the explosion is what sells "real ingredients inside."

Text crisp, legible, correctly spelled in {LANGUAGE}.

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical explosion arrangement respecting Meta safe zones (avoid top 250px and bottom 250px):
- Product positioned at 45-55% of vertical height (middle third)
- Ingredients explode outward AND vertically — some above the product near the top, some below near the bottom, spread across the full vertical axis
- Headline in top safe zone, CTA + subhead in bottom safe zone
- Everything else (lighting, textures, anti-generic directive) identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil DOURAVITA CREATINA label, 300g"` |
| `INGREDIENTS_LIST` | sim | — | `"pure creatine monohydrate powder, a single strawberry, a sprig of mint, a measuring spoon of white powder, a few granules of Himalayan salt"` |
| `INGREDIENT_ARRANGEMENT` | sim | — | `"8-12 elements distributed radially at various distances and heights from the center, some closer (20%) and some further (45%), rotated at different natural angles — no grid, no perfect circle"` |
| `INGREDIENT_RENDER_SPEC` | sim | — | `"- Pure creatine powder: fine white powder in suspension with visible individual particles, creating a subtle cloud trail behind the main burst\n- Strawberry: sliced in half, visible seeds, bright red flesh, slightly saturated, water droplets on skin\n- Mint sprig: three leaves, veins visible, slight tear on one leaf edge\n- Measuring spoon: chrome metal with reflective highlight, partially filled with creatine powder mid-spill\n- Himalayan salt: 3-5 pink granules, crystalline edges"` |
| `LIQUID_POWDER_CLAUSE` | sim | — | `"a subtle cloud of fine creatine powder in suspension behind the central product, with individual particles catching the light"` (or "no liquid/powder — just solid ingredients" if not applicable) |
| `BG_COLOR_NAME` | sim | — | `"deep royal blue"` / `"warm mustard yellow"` / `"emerald green"` |
| `BG_HEX` | sim | — | `"#1E3A8A"` / `"#E5B836"` / `"#0D8C5C"` |
| `HEADLINE` | sim | — | `"SÓ O QUE VOCÊ VÊ."` (max 6 palavras) |
| `SUBHEAD` | não | — | `"CREATINA · MENTA · MORANGO"` |
| `TEXT_COLOR` | sim | — | `"pure white #FFFFFF"` ou `"solid black #0A0A0A"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (transparência):**
```
Sem blá-blá-blá de marketing. 🔬

100% creatina monohidratada — pureza laboratorial testada.
Zero açúcar, zero aroma artificial, zero enrolação.
300g = 100 doses = 3 meses de rotina.

Simples assim.
```

**Primary Text — Variação B (ingredient-first):**
```
Você abre o pote. Dentro: pó branco.
Fim da lista. 🤍

Creatina Douravita 300g — o suplemento mais honesto que você já tomou.
Pureza acima de 99%. Sem aditivo, sem enganação.
```

**Primary Text — Variação C (quality claim):**
```
Pura. Testada. Laboratorial. ✓

Nossa creatina passa por cromatografia HPLC antes de ir pro pote.
É a mesma que atleta olímpico toma, mas pela metade do preço de importada.
Douravita 300g. 1 dose/dia, 100 dias.
```

**Título do anúncio (headline):**
- A: `Só o que você vê`
- B: `Ingredientes: 1`
- C: `Creatina pura e real`

## Variações A/B do Formato

1. **V1 — Splash de Líquido:** líquido (água, leite, café) explodindo ao redor do produto em vez de ingredientes sólidos — bom pra produtos bebível/pó.
2. **V2 — Frutas Apenas:** se for linha com sabores (whey, pré-treino) — apenas as frutas do sabor, sem outros elementos.
3. **V3 — Grãos Granulados:** grãos (café, cacau, trigo) em suspensão — tom rústico/natural.
4. **V4 — Explosão Monocromática:** ingredientes TODOS da mesma cor que o fundo (hiper-sofisticado, quase abstrato) — premium feel.
5. **V5 — Foguete/Geyser:** ingredientes todos explodindo VERTICALMENTE de dentro do pote aberto, como geyser/foguete — dinamismo extremo.
6. **V6 — Zoom Macro:** close extremo em 1 ingrediente (grão, fruta) com produto desfocado ao fundo — foco em qualidade de matéria-prima.

## Compliance (BR)

- **Saúde/Suplementos (ANVISA):** mostrar ingredientes reais é permitido e recomendado (transparência de rotulagem). Não pode mostrar ingredientes que NÃO estão no produto ("ingredient-washing").
- **Meta Ads:** explosões são bem rankeadas (dynamism = high engagement). Raramente reprovadas.
- **Douravita 55+:** evitar ingredientes excessivamente "juvenis" (energéticos coloridos, guaraná artificial). Preferir: creatina pura, ervas naturais, frutas simples.

## Export Specs

- Formato: PNG (preserva detalhe de partículas) ou JPG 94%
- Color space: sRGB
- Peso máx: 1.8 MB
- DPI: 72
- Nome do arquivo: `G05-{produto-slug}-{theme}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo em rodapé
- Refinamento de partículas de pó em Photoshop se saíram chapadas
- Adição de disclaimer ANVISA
- Ajuste de saturação individual dos ingredientes (Selective Color) para alinhar com paleta de fundo

## Erros Comuns

1. **Ingredientes "flat" sobre mesa:** se parece still-life, falhou. Tem que estar em suspensão mid-air congelada por flash.
2. **Excesso de ingredientes (>15):** vira bagunça. 8-12 é o sweet spot.
3. **Ingredientes que não estão no produto:** ilegal e quebra confiança. Só mostrar o que tá na lista de rotulagem.
4. **Produto pequeno no meio da explosão:** ingredientes roubam cena. Produto precisa 22-28% da altura.
5. **Fundo gradiente/com textura:** dilui dinamismo. UMA cor sólida saturada, ponto.
6. **Motion blur exagerado:** explosão é CONGELADA, não motion blur. Flash high-speed = nitidez total.
