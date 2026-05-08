---
id: G08
template_version: 2.0
name: Before/After Transformation (DTC)
category: DTC Creative
subcategory: Emotion-Based
industry: multi
ad_type: dtc-creative
angles: [transformation-emotion, problem-solution, proof-driven, scroll-stop]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 4
text_heavy: false
generation_steps: 1
best_for: [problem-aware-audience, conversion, proof-driven, ig_feed, fb_feed]
avoid_for: [cold-audience-brand-new, luxury-positioning, regulated-medical-claims]
event_tags: [transformation-campaign, testimonial-push, 30-day-challenge]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: split-vertical, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: split-horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: stacked-vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: yt_masthead,            reason: "16:9 — split horizontal vira banner plano, perde drama emocional" }
    - { id: gdn_leaderboard,        reason: "728x90 — 2 estados não cabem com legibilidade" }
    - { id: gdn_mobile_banner,      reason: "320x50 — split é impossível no espaço" }
    - { id: taboola_feed_thumbnail, reason: "Native — before/after percebido como clickbait agressivo" }
    - { id: fb_right_column,        reason: "Low-res — detalhe de 2 estados comprimido demais" }
funnel_stage_primary: mofu
---

# Before/After Transformation (DTC)

Split-screen com dois estados contrastantes: o "antes" (problema/dor/frustração) vs. o "depois" (solução/alívio/vitória). Versão DTC com alto art-direction — NÃO é before/after de esteroide (corpo), NÃO é foto "chulé" de testimonial. É composição editorial em paleta coordenada contando história emocional em 0.5s. Produto aparece como "ponte" entre os dois estados.

## Psicologia

- **Contrast effect:** percepção humana ancora em comparação. Ver A e B lado a lado amplifica a diferença percebida — mesmo que diferença real seja modesta.
- **Aspirational projection:** viewer se vê no "antes", projeta-se no "depois" → desejo de compra se ativa.
- **Visual proof > claim:** "emagreça em 30 dias" (texto) é menos convincente que ver um estado pré e um pós com composição crível.
- **Emotional transfer:** cor, lighting e expressão entre os dois estados fazem o trabalho pesado — NÃO é o texto que convence, é a dissonância visual entre "escuro/triste" e "claro/animado".

## Visual DNA

**Paleta (dividida em 2 estados):**
- **Estado BEFORE:** tons dessaturados, acinzentados, lighting frio (4200-4500K), green/blue cast sutil — sensação de peso/frustração
- **Estado AFTER:** tons quentes e saturados em uma cor específica da marca (dourado, coral, lavanda), lighting morno (5400-5800K), golden hour feel
- Produto: posicionado na LINHA DIVISÓRIA ou no lado AFTER, marcando "aqui começa a mudança"

**Tipografia:**
- Labels "ANTES" / "DEPOIS" (ou "ANTI-CREATINA" / "COM DOURAVITA"): sans-serif condensado bold caps, cor alto-contraste
- Headline opcional em topo: 3-5 palavras, tom de conquista
- Timer opcional: "30 DIAS" / "MÊS 1 vs MÊS 3" — cria credibilidade temporal

**Iluminação:**
- BEFORE: key light frio, shadows densas, ambiente fechado/indoor sem janela
- AFTER: key light quente, golden hour, ambiente aberto/janelas/sol natural
- Mesma pose/mesmo modelo quando possível — consistência aumenta credibilidade

**Modelo (se usado):**
- DIVERSIDADE OBRIGATÓRIA para Douravita 55+ — modelos reais 50-65 anos, não 30 filtrado
- Expressões genuínas: BEFORE = cansaço, frustração (não tristeza dramática exagerada); AFTER = soft smile, confidence, eyes alive
- Mesma pose aproximada para reforçar "é a mesma pessoa"

## Layout por Aspect Ratio

**1:1 (ig_explore — recomendado, split vertical):**
- Linha divisória central vertical
- Esquerda = BEFORE, Direita = AFTER
- Produto sobre ou cruzando a linha divisória
- Labels na base de cada lado
- Headline opcional em topo dominante

**4:5 (ig_feed, fb_feed — recomendado, split horizontal):**
- Linha divisória horizontal central
- Topo = BEFORE, Base = AFTER
- Produto atravessando a linha (pegue a cor da metade inferior)
- Labels ao lado direito de cada banda
- Headline em top-left ou centro

**9:16 (stories/reels/shorts):**
- Stack vertical simples: BEFORE ocupa 40% superior, AFTER ocupa 40% inferior, produto no centro (20% vertical)
- CTA no bottom safe zone

**16:9:** NÃO SUPORTADO. Wide não consegue dividir eficientemente; perde drama vertical/quadrado.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
You are a world-class advertising art director and commercial photographer creating a bold, conceptual Before/After Transformation advertisement for {BRAND_NAME}. This is NOT a cheap testimonial-style before/after — this is a high-budget editorial split-scene shoot. Think editorial campaigns from Dove, OLLY, and Ritual.

THE CONCEPT: the ad is split into two contrasting states of the same person/scene. The BEFORE state shows {BEFORE_STATE_DESCRIPTION} — dessaturated, cool-toned, frustrated. The AFTER state shows {AFTER_STATE_DESCRIPTION} — warm, saturated, confident. The same model/person appears in both states (consistency = credibility). The {PRODUCT_NAME} sits visually on the dividing line between the two states, as the cause of the transformation.

COMPOSITION ({ASPECT_RATIO}):
- {SPLIT_DIRECTION}: clear hard dividing line separating the two states — can be a clean straight line OR a torn-paper effect OR a soft cross-dissolve (choose "{DIVIDER_STYLE}")
- BEFORE side (left or top): {BEFORE_SIDE_SETUP}
  - Cool lighting 4200K, dessaturated tones, slight blue-grey color cast
  - Model: {MODEL_BEFORE_POSE}
  - Environment: {BEFORE_ENVIRONMENT}
  - Tonal clothing in muted grey / cool beige
- AFTER side (right or bottom): {AFTER_SIDE_SETUP}
  - Warm lighting 5400K golden hour, saturated in {AFTER_DOMINANT_COLOR} palette
  - Model: {MODEL_AFTER_POSE}
  - Environment: {AFTER_ENVIRONMENT}
  - Tonal clothing coordinated in {AFTER_DOMINANT_COLOR}
- On the dividing line OR in the AFTER side foreground: photorealistic {PRODUCT_HERO_VISUAL}, rendered at appropriate scale — 10-15% of image height, label crisp and legible, treated as the "bridge" between the two states
- Labels:
  - BEFORE: "{BEFORE_LABEL}" in clean bold sans-serif (Helvetica Neue Bold caps), positioned at bottom-corner of BEFORE side, color: {BEFORE_LABEL_COLOR}
  - AFTER: "{AFTER_LABEL}" in same typography, positioned at bottom-corner of AFTER side, color: {AFTER_LABEL_COLOR}
- Optional headline at top: "{HEADLINE}" in large bold sans-serif, 8% image height, bridging both sides, white or neutral color

LIGHTING (TWO DIFFERENT SETUPS):
- BEFORE: single key light from overhead fluorescent-feeling, 4200K cool, shadow-heavy, 4:1 key-to-fill ratio, slight desaturation
- AFTER: natural warm window light from side-front, 5400K, soft diffused, 2:1 key-to-fill, slight saturation boost
- The difference in lighting is the PRIMARY visual communication — more powerful than text

HYPERREAL TEXTURES:
- Model's skin realistic in both states (no plastic-smooth, no over-retouched)
- Fabric weaves visible in clothing
- Product label crisp and legible where it appears
- No artifical "halo" or filter — it must look like 2 real photos captured with different lighting

REFERENCE IMAGE 1 (must follow if provided): This is the ACTUAL product. Reproduce the packaging with photographic accuracy at the center of the frame.

COLOR DISCIPLINE:
- BEFORE palette: {BEFORE_COLOR_PALETTE} (dessaturated, cool)
- AFTER palette: saturated {AFTER_DOMINANT_COLOR} family
- Product: true packaging colors
- No third unrelated colors intruding

ANTI-GENERIC DIRECTIVE:
This should NOT look like a cheesy fitness-supplement before/after. This should NOT look like a Photoshop quick-filter job. It must look like a deliberate editorial shoot where both states were styled and lit intentionally. If the before state looks like the model just put on ugly clothes and frowned, push it further — dessaturate more, make the environment drab, make the lighting punishing. If the after state looks like a generic stock smile, push it to genuine warmth — golden hour, genuine expression.

Text crisp, legible, correctly spelled in {LANGUAGE}.

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack respecting Meta safe zones:
- Top 10-45% vertical: BEFORE state, cool lighting, dessaturated
- 45-50% vertical: dividing line + product hero (horizontal orientation crossing)
- 50-88% vertical: AFTER state, warm lighting, saturated
- Labels in respective corners at bottom of each section
- Headline in top safe zone (above 15%), CTA in bottom safe zone (below 88%)
- Everything else (lighting, textures, color discipline, anti-generic) identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil DOURAVITA CREATINA label, 300g"` |
| `BEFORE_STATE_DESCRIPTION` | sim | — | `"a 58-year-old Brazilian man sitting tired at his kitchen table, hand on forehead, coffee cup half-empty, afternoon fatigue written on his face"` |
| `AFTER_STATE_DESCRIPTION` | sim | — | `"the same man, 30 days later, standing in a golden-lit garden holding a watering can, mid-laugh, sleeves rolled up, vital and engaged"` |
| `SPLIT_DIRECTION` | sim | — | `"vertical split down the middle (BEFORE on left, AFTER on right)"` (para 1:1) ou `"horizontal split across the middle (BEFORE on top, AFTER on bottom)"` (para 4:5) |
| `DIVIDER_STYLE` | sim | — | `"clean straight line"` / `"torn paper edge"` / `"soft cross-dissolve gradient"` |
| `BEFORE_SIDE_SETUP` | sim | — | `"indoor kitchen, fluorescent overhead light, half-drawn blinds, cool grey-blue color cast"` |
| `AFTER_SIDE_SETUP` | sim | — | `"outdoor garden, golden hour sunlight from side, warm gold tones, open sky"` |
| `MODEL_BEFORE_POSE` | sim | — | `"seated, hand on forehead, shoulders slumped, tired neutral expression, eyes slightly downcast"` |
| `MODEL_AFTER_POSE` | sim | — | `"standing upright, shoulders relaxed back, mid-laugh with eyes crinkled, holding a watering can"` |
| `BEFORE_ENVIRONMENT` | sim | — | `"kitchen table with half-empty coffee, dim indoor lighting"` |
| `AFTER_ENVIRONMENT` | sim | — | `"backyard garden with flowers, golden hour light"` |
| `AFTER_DOMINANT_COLOR` | sim | — | `"warm gold"` / `"coral"` / `"lavender"` |
| `BEFORE_COLOR_PALETTE` | sim | — | `"muted greys, cool blues, dessaturated beige"` |
| `BEFORE_LABEL` | sim | — | `"DIA 1"` / `"ANTES"` / `"SEM DOURAVITA"` |
| `AFTER_LABEL` | sim | — | `"DIA 30"` / `"DEPOIS"` / `"COM DOURAVITA"` |
| `BEFORE_LABEL_COLOR` | sim | — | `"muted white #E5E5E5"` |
| `AFTER_LABEL_COLOR` | sim | — | `"pure white #FFFFFF"` ou `"dark gold #8B7500"` |
| `HEADLINE` | não | — | `"30 DIAS MUDARAM TUDO."` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (story-driven):**
```
Dia 1: cansaço no meio da tarde.
Dia 30: jardim, sorriso, energia pra um hobby novo.

Seu Pedro, 58 anos, começou a creatina Douravita como experimento. Hoje ele manda WhatsApp agradecendo.

1 dose por dia. 100 dias no pote. R$ 89.
```

**Primary Text — Variação B (emotional short):**
```
A diferença não tá no tamanho do músculo.
Tá no tamanho do dia que você consegue aproveitar.

Creatina Douravita 300g — pra 55+ que não querem abrir mão dos bons dias.
```

**Primary Text — Variação C (direct):**
```
30 dias. 1 dose por dia. Diferença real.

Douravita Creatina 300g, pureza HPLC acima de 99%.
Se não sentir, a gente devolve 100%.
```

**Título do anúncio (headline):**
- A: `30 dias mudaram tudo`
- B: `Dia 1 vs Dia 30`
- C: `Antes, depois — diferença real`

## Variações A/B do Formato

1. **V1 — Split Ambiente (sem modelo):** dois estados do MESMO cômodo/contexto — cozinha caótica vs cozinha clean, mesa bagunçada vs organizada. Bom pra produtos de lifestyle/organização.
2. **V2 — Split Objeto:** dois estados do mesmo objeto (mão com unhas fracas vs mão com unhas fortes; cabelo opaco vs cabelo brilhando). Foco em área específica.
3. **V3 — Triple-State:** 3 colunas — "DIA 1 / DIA 15 / DIA 30" — amplifica sensação de progressão temporal.
4. **V4 — Reverse Ad:** AFTER primeiro, BEFORE depois — "Esse é você em 30 dias. Esse é você hoje. Qual quer continuar sendo?"
5. **V5 — Torn Paper Split:** divisória rasgada realisticamente, como se arrancasse a página antiga.
6. **V6 — Split com Timestamp:** cada lado tem "07:00 - 15:00" vs "07:00 - 15:00 (com Douravita)" — foco no arco do dia.

## Compliance (BR)

- **Saúde/Suplementos (ANVISA):** before/after de suplemento NÃO PODE mostrar mudança corporal (emagrecimento, ganho muscular visível). PODE mostrar mudança de contexto/energia/humor ("cansado vs ativo"). Douravita usa o segundo sempre.
- **CONAR:** se claim é "em 30 dias", precisa ter base (estudo, depoimento real com registro). Evitar claims temporais específicos sem prova.
- **Meta Ads:** before/after corporal em saúde/supplement = reprovação automática. Before/after de energia/mood = aprovado.
- **Douravita 55+:** NUNCA representar o "before" como "velho decrépito" e "after" como "jovem rejuvenescido" — isso é ageism e aliena a audiência. O "before" é cansado/frustrado, o "after" é ativo/alegre — ambos são 55+, mesma idade.

## Export Specs

- Formato: PNG (preservar cores dessaturadas sem banding) ou JPG 92%
- Color space: sRGB
- Peso máx: 1.5 MB
- DPI: 72
- Nome do arquivo: `G08-{produto-slug}-{theme}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Linha divisória refinada em Figma (Nano Banana às vezes borra)
- Logo em rodapé
- Disclaimer "Resultados podem variar" (ANVISA exige em suplementos)
- Ajuste fino de dessaturação/saturação via adjustment layers (às vezes modelo não dessatura suficiente no BEFORE)
- Legenda de tempo se aplicável ("30 dias de uso")

## Erros Comuns

1. **Modelos diferentes em BEFORE e AFTER:** credibilidade destruída. Tem que ser claramente a mesma pessoa.
2. **Pose completamente diferente:** mesmo modelo mas poses divergentes parecem 2 fotos sem relação. Alinhar poses aproximadamente.
3. **Lighting consistente nos dois lados:** perde o contraste emocional. BEFORE precisa ser sensivelmente mais frio/escuro que AFTER.
4. **Filtro óbvio em vez de iluminação real:** parece Photoshop. Lighting setup precisa ser coerente e "crível".
5. **Headline dramático demais:** "Sua vida nunca mais será a mesma" mata a sutileza. Preferir "30 dias mudaram tudo" (específico + ancorado em tempo).
6. **Expressões forçadas:** BEFORE com cara de tragédia, AFTER com mega-sorriso = stock photo. Expressões sutis e genuínas vendem mais.
