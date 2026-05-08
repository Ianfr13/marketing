---
id: C68
template_version: 2.0
name: Recipe / Formula Carousel
category: E-Commerce & DTC
subcategory: Educational Carousel
industry: multi
ad_type: carousel
angles:
- educacao
- valor-gratuito
- utilidade
- demonstracao
- autoridade
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- brand-awareness
- save-share
- lead-gen
- engajamento
- produto-centrado
avoid_for:
- flash-sale
- bofu-duro
- liquidacao
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: horizontal
  '4:5':
    pixels: 1080x1350
    layout: horizontal
    recommended: true
  '9:16':
    pixels: 1080x1920
    layout: vertical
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
  unsupported:
  - id: ig_stories
    reason: Carousel nativo não existe em Stories
  - id: ig_reels_cover
    reason: Reels é vídeo
  - id: fb_stories
    reason: Idem IG Stories
  - id: ig_explore
    reason: Explore prioriza imagem única
  - id: fb_marketplace
    reason: Marketplace aceita apenas imagem única
  - id: yt_shorts_cover
    reason: Shorts é vídeo vertical
  - id: yt_masthead
    reason: Formato 16:9 não comporta sequência
  - id: taboola_feed_thumbnail
    reason: Native single-image
  - id: gdn_leaderboard
    reason: Banners estáticos
  - id: gdn_mobile_banner
    reason: Idem GDN
template_color_defaults:
  BG_PRIMARY: '#FDF9F0'
  ACCENT: '#C17A4D'
  ACCENT_2: '#2C2C2C'
---

# Recipe / Formula Carousel

Carrossel estilo receita de livro editorial — ingredientes, passo a passo, resultado final. Usado para demonstrar USO do produto dentro de uma "receita" diária, transformando commodity em ritual. Bom para alimentação, suplementos, skincare e qualquer produto de uso recorrente. Funciona como "salve-pra-tentar" em feed.

## Psicologia

- **Pertencimento por ritual:** receita tira o produto da prateleira e coloca na rotina — ancora o produto como ingrediente, não como compra. Aumenta retenção e LTV.
- **Demonstração concreta reduz incerteza de uso:** "como eu uso essa creatina?" é a terceira objeção mais comum. Mostrar a receita exata elimina.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: off-white de livro (#FDF9F0) ou bege-cozinha suave (#F4EDE0)
- Headings: charcoal #2C2C2C
- Accent: cobre/terracota (#C17A4D) ou verde-sábio (#7C9A6B) — tom editorial-culinário
- Texto body: grafite #374151
- Bordas/separadores: cobre 1px
- Slides visuais: foto top-down dos ingredientes em superfície natural (madeira, mármore claro)
- Slide capa/CTA: fundo navy ou preto quente com accent cobre

**Tipografia:**
- Nome da receita (capa): Playfair Display Bold Italic 62pt (serif editorial de livro de receita)
- Label seção ("INGREDIENTES", "PREPARO"): Inter Bold uppercase 18pt letter-spacing +3, cobre
- Heading slide: Montserrat Bold 36pt charcoal
- Body/passos: Inter Regular 22pt grafite, line-height 1.5
- Medidas/quantidades: Inter SemiBold 24pt charcoal (destaque)
- CTA: Montserrat Bold uppercase 26pt

**Iluminação das fotos:** natural overhead light (foto top-down clássica de food), soft shadow abaixo dos objetos, tons quentes. Ingredientes fotografados como "ingredientes puros" sem styling exagerado. Drop shadow 45° blur 14px opacidade 22%.

**Fundo:** off-white de livro + 4% grain + textura de papel envelhecido opcional 3%. Páginas visuais aceitam textura de madeira/mármore na foto de fundo.

**Consistência:** header "RECEITA | {RECIPE_NAME_SHORT}" top-left, counter top-right, rodapé com "{SERVINGS} porções | {TIME} min | {DIFFICULTY}".

## Sequência de Slides

**Total: 7 slides (flexível 6-9).** Estrutura padrão Recipe:

- **Slide 1 — Capa da Receita:** foto hero do resultado final (smoothie, prato, ritual montado) + nome da receita em serif italic + metadados (porções, tempo).
- **Slide 2 — Ingredientes (lista visual):** top-down dos ingredientes separados + lista textual ao lado com quantidades.
- **Slide 3 — Passo 1:** foto do primeiro passo + instrução curta.
- **Slide 4 — Passo 2:** foto do segundo passo + instrução.
- **Slide 5 — Passo 3:** foto do terceiro passo + instrução.
- **Slide 6 — Resultado final + dica:** foto final montada + dica pro tip.
- **Slide 7 — CTA Produto:** foco no produto-estrela usado (creatina, suplemento) + CTA "garanta o ingrediente principal".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de passo (3-5):
1. Header (8%): "RECEITA | {RECIPE_NAME_SHORT}" charcoal esquerda, counter direita
2. Label "PASSO {N}" em cobre uppercase letter-spacing +3
3. Heading do passo abaixo do label
4. Foto do passo (top-down) centralizada ocupando 55% altura — bordas suaves, shadow
5. Instrução curta 2-3 linhas abaixo da foto em grafite
6. Footer (8%): metadados receita + progress + brand + counter

Slide capa (1): foto hero grande (70% altura) + título serif abaixo.
Slide ingredientes (2): grid 2 colunas — foto dos ingredientes à esquerda, lista textual à direita.
Slide CTA (7): produto (creatina) em foto editorial + headline + CTA.

**9:16 (vertical):** NÃO SUPORTADO — carousel nativo Meta apenas em Feed.

**16:9:** NÃO SUPORTADO. Receitas editoriais precisam da verticalidade do livro.

## Prompt Template Nano Banana Pro

**Contexto geral:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Header "RECEITA | {RECIPE_NAME_SHORT}" top-left, counter top-right, metadata footer
- Style: editorial cookbook page, warm natural light, correct spelling mandatory, no shadows behind text

### Slide 1 (Capa)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a Recipe/Formula carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: warm paper {BG_PRIMARY} with 4% grain and 3% vintage paper texture
- Top 55% height: top-down hero photo "{HERO_DISH_PHOTO}" of the finished recipe on a natural surface (light wood or light marble), warm overhead natural light with soft shadows at 45 degrees 14px blur 22% opacity, photographed in editorial cookbook style (not food-blog), subtle steam or condensation if applicable, no hands in frame
- Below photo: copper label "RECEITA DA CASA" in Inter Bold uppercase 20pt copper {ACCENT} letter-spacing +3
- Below label: recipe name "{RECIPE_NAME}" in Playfair Display Bold Italic 56pt charcoal {ACCENT_2}, max 3 lines
- Metadata strip below name: "{SERVINGS} porção • {TIME_MINUTES} min • {DIFFICULTY}" in Inter SemiBold 22pt charcoal 80%, with thin copper dividers between items
- Bottom-center: small copper arrow ">" with caption "veja a receita" Inter Medium 18pt charcoal 70%
- Top-right: counter "1/{TOTAL_SLIDES}" Inter Medium charcoal 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 14pt charcoal 60%

STYLE: editorial cookbook cover, warm inviting, save-worthy, Output text in {LANGUAGE}, correct spelling mandatory

LAYER PRIORITY:
1. Hero dish photo
2. Recipe name
3. Metadata strip
4. "RECEITA DA CASA" label
5. Swipe indicator
6. Brand/counter
```

### Slide 2 (Ingredientes)

```
Create slide 2 of {TOTAL_SLIDES} for Recipe/Formula carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: warm paper #FDF9F0 with 4% grain
- Top header (8%): "RECEITA | {RECIPE_NAME_SHORT}" charcoal with copper divider
- Below header: label "INGREDIENTES" in Inter Bold uppercase 22pt copper #C17A4D letter-spacing +3
- Split 50/50:
  - Left column: top-down photograph of all ingredients separated on a natural light surface "{INGREDIENTS_PHOTO}" — small piles and labeled bowls, soft overhead light, warm tones, visible textures of each ingredient
  - Right column: numbered ingredient list with quantities, each line: quantity in Inter SemiBold 24pt charcoal, ingredient name in Inter Regular 22pt graphite #374151, thin copper 1px divider between items
- Footer (8%): metadata + progress + brand + counter

STYLE: editorial cookbook ingredients page, photo has editorial food-styling feel, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Ingredients photo
2. Ingredients list with quantities
3. "INGREDIENTES" label
4. Header + footer
```

### Slide 3-5 (Passo a Passo)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Recipe/Formula carousel, STEP slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: warm paper #FDF9F0 with 4% grain
- Top header identical
- Label "PASSO {STEP_NUMBER} DE {TOTAL_STEPS}" in copper #C17A4D Inter Bold uppercase 20pt letter-spacing +3
- Below label: step title "{STEP_TITLE}" in Montserrat Bold 36pt charcoal max 2 lines
- Center: top-down process photo "{STEP_PHOTO_DESCRIPTION}" showing the action being performed on a natural surface, warm natural light, hands visible if necessary but not dominating, occupies 55% frame height
- Below photo: instruction text "{STEP_INSTRUCTION}" in Inter Regular 22pt graphite #374151 max 3 lines, with key measurements highlighted in Inter SemiBold charcoal
- Right-bottom mini tip box: "DICA" in copper uppercase 14pt, then short tip in Inter Italic 18pt charcoal
- Footer (8%): metadata + progress + brand + counter

STYLE: editorial cookbook step-by-step, clean food-styling, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Step photo
2. Step title
3. Step instruction
4. Step label
5. Dica box
6. Header + footer
```

### Slide 6 (Resultado + Pro Tip)

```
Create slide 6 of {TOTAL_SLIDES} for Recipe/Formula carousel, RESULT slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: warm paper #FDF9F0 with 4% grain
- Top header identical
- Upper 50%: final plated photo "{FINAL_DISH_PHOTO}" — the finished recipe beautifully served, top-down or 30-degree angle, warm natural light, inviting
- Below photo: label "PRONTO" in copper uppercase 24pt letter-spacing +3
- Below label: heading "{CLOSING_HEADING}" in Playfair Display Italic 38pt charcoal max 2 lines
- Below heading: 2-line description "{CLOSING_DESCRIPTION}" in Inter Regular 22pt graphite
- Bottom section: copper-bordered box labeled "PRO TIP" with tip text "{PRO_TIP}" in Inter SemiBold 20pt charcoal, max 3 lines
- Footer with metadata + brand + counter

STYLE: satisfying recipe conclusion, cookbook warmth, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Final dish photo
2. Closing heading
3. Pro tip box
4. Closing description
5. Header + footer
```

### Slide 7 (CTA Produto)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for Recipe/Formula carousel, PRODUCT CTA slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: warm charcoal #2C2C2C with subtle 4% grain
- Copper label "INGREDIENTE PRINCIPAL" in Inter Bold uppercase 22pt copper #C17A4D letter-spacing +3
- Center-left: product hero photo "{PRODUCT_HERO_VISUAL}" with warm studio light 45 degrees from top-left, subtle specular highlights, occupies 45% width
- Center-right: headline "{CTA_HEADLINE}" in white Playfair Display Bold 42pt max 3 lines
- Below headline: bridge copy "{BRIDGE_COPY}" in white Inter Regular 22pt 80% max 3 lines
- Rectangular copper #C17A4D CTA button with white bold text "{CTA_TEXT}", 40% width, 8px rounded corners
- Below CTA: social proof "{SOCIAL_PROOF_LINE}" in white 75% Inter SemiBold 20pt
- Top-right: counter "{TOTAL_SLIDES}/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 16pt white 70%

STYLE: editorial product finale, warm dark backdrop, premium feel, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Product hero
2. CTA headline
3. CTA button
4. Bridge copy
5. Social proof
6. Brand mark
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `RECIPE_NAME` | sim | — | `"Shake de creatina com café e banana"` |
| `RECIPE_NAME_SHORT` | sim | — | `"SHAKE DA MANHÃ"` |
| `SERVINGS` | sim | `"1"` | `"1"` / `"2"` |
| `TIME_MINUTES` | sim | — | `"3"` |
| `DIFFICULTY` | sim | `"FÁCIL"` | `"FÁCIL"` / `"MÉDIO"` |
| `TOTAL_SLIDES` | sim | `"7"` | `"6"` / `"7"` / `"9"` |
| `TOTAL_STEPS` | sim | `"3"` | `"3"` / `"4"` |
| `SLIDE_NUMBER` | sim | — | `"4"` |
| `STEP_NUMBER` | sim | — | `"2"` |
| `HERO_DISH_PHOTO` | sim | — | `"creamy tall glass of cappuccino-colored smoothie with banana slice and black creatine jar beside, morning light, warm wood surface"` |
| `INGREDIENTS_PHOTO` | sim | — | `"top-down of measured ingredients: scoop of creatine powder, espresso shot, banana slices, oat milk, on light marble"` |
| `STEP_TITLE` | sim | — | `"Bata 30 segundos"` |
| `STEP_PHOTO_DESCRIPTION` | sim | — | `"hand pouring espresso into blender jar with creatine powder visible"` |
| `STEP_INSTRUCTION` | sim | — | `"Bata tudo por 30 segundos até ficar cremoso e sem grumos."` |
| `PRO_TIP` | sim | — | `"Troque o café por cacau puro se for à noite — creatina funciona igual."` |
| `FINAL_DISH_PHOTO` | sim | — | `"glass of creamy smoothie served on wooden board with one banana slice garnish, black creatine jar out of focus"` |
| `CLOSING_HEADING` | sim | — | `"Seu novo café da manhã"` |
| `CLOSING_DESCRIPTION` | sim | — | `"3 minutos, 380 kcal, 3g de creatina."` |
| `CTA_HEADLINE` | sim | — | `"A CREATINA QUE FAZ ESSA RECEITA"` |
| `BRIDGE_COPY` | sim | — | `"Monohidrato puro, sem aditivo, sem sabor — encaixa em qualquer receita."` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar of Douravita creatine 300g with gold foil label"` |
| `CTA_TEXT` | sim | `"QUERO O POTE"` | `"GARANTIR"` |
| `SOCIAL_PROOF_LINE` | sim | — | `"+12 mil brasileiros 55+ já usam"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"editorial-culinario"` | `"editorial-culinario"` / `"artesanal"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"artesanal"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (receita direto):**
```
O shake que a gente toma todo dia de manhã.

Café, banana, leite de aveia, creatina. 3 minutos no liquidificador. 380 kcal.

Receita completa nos próximos slides. Salva antes de esquecer.
```

**Primary Text — Variação B (ritual):**
```
Creatina não precisa ser chata.

A gente montou esse shake há 2 anos e nunca mais trocou — café, banana, leite de aveia, 3g de creatina Douravita.

Passo a passo: desliza. 👉
```

**Primary Text — Variação C (produto integrado):**
```
"Como eu tomo a creatina?" é a pergunta que mais chega.

Essa é a receita oficial da casa — simples, 3 min, funciona.

Desliza pra ver cada passo.
```

**Título do anúncio (headline):**
- A: `Shake de creatina — receita oficial`
- B: `Seu novo café da manhã`
- C: `3 min, 3g, uma receita`

## Variações A/B do Formato

1. **V1 — Ilustração em vez de Foto:** substituir fotos top-down por ilustrações flat editorial (estilo NY Times cooking). Funciona bem para receitas mais abstratas (rotinas, fórmulas) onde foto fica pobre.
2. **V2 — Split Ingredient-Focused:** um slide inteiro por ingrediente com benefício ("banana: potássio + estabiliza glicemia"). Mais educativo, converte melhor em nicho health-curious.
3. **V3 — Receita Noturna (Escura):** paleta invertida — fundo charcoal warm com accent dourado. Funciona para receitas relax/noite (chá, shake pré-sono). Bom contraste ao feed diurno.

## Compliance (BR)

- **CDC + Art. 37:** receita não pode implicar cura ou tratamento. Ingredientes com claim de saúde precisam de base (ANVISA aprova bananas, café, leite como alimentos — sem problema).
- **Meta Ads:** receitas são normalmente aprovadas. Se a receita envolve "emagrecimento", cuidado com headline exagerado.
- **ANVISA (suplementos Douravita):** creatina como ingrediente da receita é OK; descrever benefício na legenda como suporte a treino/energia (não cura). Não prescrever dose médica — "1 scoop (3g)" é uso padrão do produto, tudo bem.

## Export Specs

- Formato: PNG (preferido, preserva textura editorial) ou JPG 92%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo aspect ratio em todos os slides do set
- Nome do arquivo: `C68-receita-{slug}-slide-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Seta "deslize"
- Logo Douravita real
- QR code / short link no slide CTA
- Selos regulatórios (ANVISA) no slide produto
- Fine print legal "*consulte profissional" se claim de saúde
- Tratamento de cor coerente (LUT único para todas fotos do set)
- Números/medidas exatas (Nano Banana troca números com frequência)

## Erros Comuns

1. **Ingredientes sem quantidades:** "café + banana + creatina" sem ml/g vira sugestão, não receita. Quantidade ancora utilidade real.
2. **Passos com foto genérica:** fotos de stock de "mão mexendo no liquidificador" sinalizam preguiça. Fotos precisam mostrar os ingredientes exatos que estão na receita.
3. **CTA desconectado da receita:** ir direto pra "compre a creatina" sem o bridge "é essa que faz o shake" perde o contrato educativo. Sempre fazer ponte explícita.
