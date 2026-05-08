---
id: C53
template_version: 2.0
name: Before/After Swipe
category: E-Commerce & DTC
subcategory: Transformation
industry: multi
ad_type: carousel
angles:
- transformation
- social-proof
- conversao
- prova-visual
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: false
generation_steps: 1
best_for:
- conversao-direta
- social-proof
- transformation
- retargeting
avoid_for:
- cold-audience
- brand-awareness
- b2b-enterprise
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
    supported: false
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
    reason: Carrossel nativo não roda em Stories
  - id: fb_stories
    reason: Carrossel nativo não roda em Stories
  - id: ig_reels_cover
    reason: Reels cover é single-frame
  - id: yt_shorts_cover
    reason: Shorts não suporta multi-card
  - id: ig_explore
    reason: Explore renderiza slide 1 apenas — transformation sem after
  - id: fb_marketplace
    reason: Marketplace é single-image
  - id: meta_audience_network
    reason: Audience Network não suporta multi-card
  - id: taboola_feed_thumbnail
    reason: Native — before/after agressivo viola diretrizes
  - id: taboola_feed_square
    reason: Native — before/after reprovado
  - id: taboola_midarticle
    reason: Native — before/after de saúde é heavy gatekeeping
  - id: yt_masthead
    reason: 16:9 não suporta carrossel
  - id: gdn_medium_rectangle
    reason: Display é single-frame
  - id: fb_right_column
    reason: Low-res desktop, single-image
template_color_defaults:
  BADGE_BG: '#DC2626'
  BADGE_TEXT: '#059669'
  BADGE_TEXT_2: '#FFFFFF'
---

# Before/After Swipe

Carrossel de transformação onde o swipe literal do usuário revela o "depois". Slide 1 = antes, Slide 2 = depois, slides seguintes = prova/bastidor/CTA. Formato altíssima conversão em fitness, beleza, home-makeover e saúde.

## Psicologia

- **Reveal & reward:** o gesto físico de deslizar vira recompensa visual — dopamina na entrega do "depois".
- **Prova visual concreta:** cérebro confia mais em imagem lado-a-lado do que em número isolado ("perdeu 8kg" tem 3x menos conversão que a foto do antes/depois).

## Visual DNA

**Paleta (uso exato):**
- Slide "Antes": fundo neutro frio — cinza azulado #6B7280, luz dessaturada, tarja "ANTES" em vermelho #DC2626 canto superior
- Slide "Depois": fundo neutro quente — creme dourado #FEF3C7, luz saturada, tarja "DEPOIS" em verde #059669 canto superior
- Texto overlay: branco puro #FFFFFF com tarja preta semitransparente 80%
- CTA: preto #000000 com texto branco
- Slide de prova: paleta neutra clean (off-white #FAFAFA, navy #1A1A2E)

**Tipografia:**
- Tarjas ANTES/DEPOIS: Montserrat Black, 48pt caixa alta
- Headline de prova: Montserrat ExtraBold
- Depoimento: Inter Regular italic, 28pt
- CTA: Montserrat Bold uppercase

**Iluminação das fotos:** ANTES com luz fluorescente plana, levemente azulada/dessaturada (simulando banheiro ou consultório). DEPOIS com key light golden-hour a 45°, rim light quente, tom de pele saturado e saudável. Contraste de temperatura de cor é o hero do formato.

**Fundo dos slides de texto:** sólido com 3% noise. Nunca usar gradientes extravagantes — o formato pede sobriedade para a foto falar.

## Sequência de Slides

- **Slide 1 — ANTES:** foto do estado inicial, tarja vermelha "ANTES" top-left, timestamp opcional ("JAN 2024"), seta "deslize →" rodapé.
- **Slide 2 — DEPOIS:** foto do estado final (mesma pessoa/objeto, mesmo enquadramento), tarja verde "DEPOIS", timestamp ("JUN 2024"), diff-metric em destaque (ex: "-8kg em 5 meses").
- **Slide 3 — Detalhe/close-up:** zoom em detalhe específico da transformação (pele, braço, espaço).
- **Slide 4 — Depoimento:** quote em tipografia grande sobre fundo neutro.
- **Slide 5 — Produto/método:** foto do produto (Creatina Douravita) como "o que fez acontecer".
- **Slide 6 — CTA:** garantia + CTA transacional.

Total recomendado: 5-7 slides. Mínimo viável: 3 (antes/depois/CTA).

## Layout por Aspect Ratio

**1:1 (1080x1080):**
- Slides 1 e 2: foto full-bleed, tarja top-left 400x80px, timestamp bottom-right pequeno.
- Slide 3: close-up full-bleed ou split duplo (antes+depois lado a lado).
- Slide 4 (depoimento): fundo off-white, aspas gigantes canto superior, texto centro (4 linhas max).
- Slide 5: produto hero centro, nome+categoria abaixo.
- Slide 6: CTA rect bottom com selo de garantia acima.

**4:5 (1080x1350 — recomendado):**
- Slides 1 e 2: foto 1080x1200 (89% do slide), barra inferior 150px com tarja e caption/timestamp.
- Slide 3: dois crops verticais lado a lado (antes|depois), divisor branco 8px, tarja unificada "EM 5 MESES" abaixo.
- Slide 4: aspas grandes top-left, depoimento centro em 5 linhas max, nome+cidade rodapé.
- Slide 5: produto centralizado (50% altura), headline "O QUE FEZ A DIFERENÇA" em cima, microtexto abaixo.
- Slide 6: selo "GARANTIA 30 DIAS" top, preço/oferta meio, CTA rect bottom.

**9:16 / 16:9 NÃO SUPORTADO** (carrossel não roda nesses placements).

## Prompt Template Nano Banana Pro

### Base (todos os slides)

```nano-banana-template
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} in a Before/After Transformation Carousel for {PRODUCT_NAME}, aspect ratio {ASPECT_RATIO}.

GLOBAL STYLE:
- Photographic realism for before/after slides — NOT illustrated, NOT graphic
- Before slide temperature: cool, desaturated, flat fluorescent lighting, slight blue cast
- After slide temperature: warm golden-hour lighting, saturated, healthy skin tones, 45-degree key with rim light
- Frame consistency: same angle, same distance, same crop between before/after
- Text overlays: Montserrat Black uppercase tags, flat solid color, no drop shadows on type
- Palette: {BADGE_BG} for BEFORE tag, {BADGE_TEXT} for AFTER tag, {BADGE_TEXT_2} type with 80% black semi-transparent bar
- All flat-color typography, correct spelling mandatory
- Output text in {LANGUAGE}

SLIDE-SPECIFIC COMPOSITION: {SLIDE_COMPOSITION}

LAYER PRIORITY (if model must crop, keep in this order):
1. Subject of transformation (person/object)
2. BEFORE/AFTER tag
3. Timestamp/metric chip
4. Body caption
5. Swipe arrow
6. Brand mark

Aspect ratio: {ASPECT_RATIO}
```

### Per-Slide Overrides

**Slide 1 (Antes):**
```
SLIDE_COMPOSITION:
- Full-bleed photograph of {SUBJECT_DESCRIPTION_BEFORE}, cool white balance, flat lighting, no makeup retouching, neutral expression, simple background
- Top-left: red rectangular tag "ANTES" in white Montserrat Black uppercase, 400px wide, subtle drop shadow
- Bottom-right: timestamp chip "{BEFORE_DATE}" in white text on black semi-transparent rounded rectangle
- Bottom-center: small white arrow "→" with label "deslize"
```

**Slide 2 (Depois):**
```
SLIDE_COMPOSITION:
- Full-bleed photograph of {SUBJECT_DESCRIPTION_AFTER}, same angle and distance as Slide 1, warm golden-hour 45-degree key light with rim light, saturated healthy tones, confident relaxed expression
- Top-left: green rectangular tag "DEPOIS" in white Montserrat Black uppercase
- Top-right: metric chip "{TRANSFORMATION_METRIC}" in bold green text on white rounded pill, example "-8 KG EM 5 MESES"
- Bottom-right: timestamp chip "{AFTER_DATE}"
```

**Slide 3 (Detalhe/Split):**
```
SLIDE_COMPOSITION:
- Vertical split 50/50 — left half is cropped before photo (cool), right half is cropped after photo (warm)
- 8px white divider between halves
- Bottom 15%: white bar with centered caption "{PROGRESS_CAPTION}" in navy bold, example "EM 5 MESES"
```

**Slide 4 (Depoimento):**
```
SLIDE_COMPOSITION:
- Background: off-white #FAFAFA with subtle 3% grain
- Top-left: oversized opening quote glyph in navy #1A1A2E
- Center: testimonial "{TESTIMONIAL_TEXT}" in navy Inter Italic, max 5 lines, centered
- Below testimonial: attribution "{TESTIMONIAL_NAME}, {TESTIMONIAL_AGE}" in graphite Montserrat Bold uppercase
- Optional small circle portrait crop top-right
```

**Slide 5 (Produto):**
```
SLIDE_COMPOSITION:
- Top 15%: headline "O QUE FEZ A DIFERENCA" in navy bold uppercase
- Center 20-75%: hero studio photograph of {PRODUCT_HERO_VISUAL}, 45-degree key light, clean shadow
- Bottom 15%: product name "{PRODUCT_NAME}" in navy bold + one-line benefit
```

**Slide 6 (CTA):**
```
SLIDE_COMPOSITION:
- Background: warm creme #FEF3C7 with 3% grain
- Top 20%: green seal "GARANTIA 30 DIAS" as a badge
- Center 25-60%: headline "{CTA_HEADLINE}" in navy Montserrat ExtraBold uppercase
- Bottom 20%: black rectangular CTA button full-width, white uppercase text "{CTA_TEXT}"
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"pote preto fosco Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"premium"` |
| `TONE` | sim | `"prova"` | `"prova"` / `"inspiracional"` / `"direto"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `SUBJECT_DESCRIPTION_BEFORE` | sim | — | `"homem 58 anos camiseta cinza bracos finos postura desleixada iluminacao fria"` |
| `SUBJECT_DESCRIPTION_AFTER` | sim | — | `"mesmo homem 5 meses depois camiseta branca bracos mais firmes postura ereta expressao confiante golden hour"` |
| `BEFORE_DATE` | sim | — | `"JAN 2025"` |
| `AFTER_DATE` | sim | — | `"JUN 2025"` |
| `TRANSFORMATION_METRIC` | sim | — | `"+4KG DE MASSA"` |
| `PROGRESS_CAPTION` | sim | — | `"EM 5 MESES"` |
| `TESTIMONIAL_TEXT` | sim | — | `"voltei a sentir forca pra brincar com meus netos"` |
| `TESTIMONIAL_NAME` | sim | — | `"Jose Carlos"` |
| `TESTIMONIAL_AGE` | sim | — | `"58 anos"` |
| `CTA_HEADLINE` | sim | — | `"COMECE A SUA TRANSFORMACAO"` |
| `CTA_TEXT` | sim | `"COMPRAR AGORA"` | `"QUERO A MINHA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (storytelling):**
```
Jose Carlos tem 58 anos. Em janeiro achava que idade era desculpa pra perder forca.

5 meses de creatina depois, ele voltou a brincar com os netos sem sentar no sofa.

A transformacao ta no carrossel. Desliza.
```

**Primary Text — Variação B (direto):**
```
+4kg de massa muscular em 5 meses. Depois dos 58.

Foto antes, foto depois. Sem photoshop.

Creatina Douravita 300g — a mesma que ele usou.
```

**Primary Text — Variação C (prova + oferta):**
```
Voce nao tem 20 anos pra ficar sem forca. Nem 80 pra aceitar.

5 meses. 1 pote de creatina. +4kg de musculo. 
Antes, depois, e o produto no carrossel.
```

**Título do anúncio (headline):**
- A: `+4kg em 5 meses, aos 58`
- B: `Antes e depois da creatina`
- C: `A transformacao que nao exige treino pesado`

## Variações A/B do Formato

1. **V1 — Split único:** unir antes/depois num só slide (split 50/50) no slide 1 e abrir com o impacto — slides seguintes são prova/produto. Funciona bem em audiência fria.
2. **V2 — Sequência temporal:** slides 1/2/3/4 mostram progressão mês 1 / mês 2 / mês 3 / mês 5 (4 fotos em vez de 2). Mais rico para transformation lenta.
3. **V3 — Minimalista preto-branco:** fotos em P&B até o slide do produto, que aparece colorido. Estética editorial premium — boa pra beleza/luxo.

## Compliance (BR)

- **CDC + CONAR Art. 27:** transformações precisam ter base real (pessoa real, mesmo enquadramento, sem photoshop). Rodapé "resultado individual, não representa garantia" é recomendado.
- **Meta Ads:** before/after em saúde/corpo é **alto risco** de reprovação. Evitar foco em "barriga", "peso" direto — preferir "massa muscular", "energia", "postura". Nunca sugerir cura.
- **ANVISA (suplementos):** não atribuir a mudança exclusivamente ao suplemento. Usar linguagem de suporte ("junto com treino e dieta").

## Export Specs

- Formato: JPG 90% para fotos (<1MB), PNG para slides de texto
- Color space: sRGB
- Peso máx por slide: 1 MB
- Nome do arquivo: `C53-{produto-slug}-slide-{NN}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

- Tarjas ANTES/DEPOIS finais (modelo pode grafar "BEFORE/AFTER" em inglês — substituir se acontecer)
- Disclaimer legal ("resultado individual") no rodapé em 12pt
- Selo de garantia
- Logo pequeno
- QR code / link

## Erros Comuns

1. **Enquadramento diferente entre antes/depois:** quebra credibilidade. Mesma pessoa, mesmo angulo, mesma distancia, mesma roupa/contexto.
2. **Iluminacao identica:** se antes e depois têm a mesma luz, o depois perde impacto. Antes = plano/frio; Depois = golden/quente.
3. **Sem contexto de tempo:** "antes/depois" sem data vira suspeito. Sempre timestamp ("JAN 2025 → JUN 2025").
