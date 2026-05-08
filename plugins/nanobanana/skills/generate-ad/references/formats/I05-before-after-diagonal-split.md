---
id: I05
template_version: 2.0
name: Before/After Diagonal Split
category: E-Commerce & DTC
subcategory: Illustrated Scene
industry: multi
ad_type: illustrated-scene
angles:
- transformation
- pain-aspirational
- timeframe
- dramatic-change
funnel_stages:
- tofu
- mofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: false
generation_steps: 1
best_for:
- brand-awareness
- transformation
- pain-point
- skincare-health-fitness
avoid_for:
- flash-sale
- b2b-enterprise
- abstract-service
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: diagonal
  '4:5':
    pixels: 1080x1350
    layout: diagonal
    recommended: true
  '9:16':
    pixels: 1080x1920
    layout: diagonal
  '16:9':
    pixels: 1200x628
    layout: diagonal
    supported: true
placements:
  supported:
  - id: ig_feed
    name: Instagram Feed
    aspect: '4:5'
    pixels: 1080x1350
    recommended: true
  - id: ig_stories
    name: Instagram Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_reels_cover
    name: Instagram Reels Cover
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1920x1080
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — before/after é claramente ad
  - id: taboola_feed_square
    reason: Native — viola editorial
  - id: taboola_midarticle
    reason: Native — formato ad
  - id: gdn_leaderboard
    reason: 728x90 — corte diagonal fica ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — divisão diagonal impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — perde delta emocional
template_color_defaults:
  TEXT_MUTED: '#4A5568'
  TEXT_MUTED_2: '#1E3A8A'
  ACCENT: '#C9A84C'
  ACCENT_2: '#E07A5F'
  ACCENT_3: '#2DD4FF'
  BG_PRIMARY: '#0A0A0A'
---

# Before/After Diagonal Split

Cena ilustrada com divisor diagonal dinâmico (não 50/50 flat): canto superior-esquerdo = "antes" (frio, cinza, sobrecarregado); canto inferior-direito = "depois" (quente, colorido, vencendo). Dinamismo da diagonal é mais impactante que split horizontal comum.

## Psicologia

- **Transformação temporal:** o diagonal sugere movimento entre dois estados — não é estático como um split horizontal.
- **Contraste emocional puro:** temperatura de cor (frio → quente) é lida pelo cérebro antes do conteúdo, gerando "delta sentimento" imediato.

## Visual DNA

**Paleta:**
- Fundo: near-black (#0A0A0A) base
- Lado "antes" (topo-esquerda): dessaturado cool — cinza-azulado (#4A5568), toque de azul-frio (#1E3A8A)
- Lado "depois" (base-direita): saturado warm — dourado quente (#C9A84C), rosa-terracota (#E07A5F), acentos azul-vivo (#2DD4FF)
- Linha diagonal: glow sutil ao longo da divisão, transição suave com 40px de gradient
- Texto: branco (#FFFFFF) com labels coloridos

**Tipografia:**
- Headline (opcional no topo): Montserrat Black
- Labels "ANTES" / "DEPOIS" / timestamp: sans-serif bold
- Supporting: Inter SemiBold

**Iluminação:** lado "antes" = cool 5500K flat diffuse (sem direção, apagada). Lado "depois" = warm 3000K directional golden-hour, soft key light 45° criando modelagem viva no personagem.

**Postura do personagem:** "antes" = curvado, cabeça baixa, roupas largas. "Depois" = ereto, sorriso genuíno, roupas ajustadas, confiante.

**Textura:** brush strokes visíveis, grão 3%.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**
1. Divisor diagonal do canto superior-direito para inferior-esquerdo (inclinação ~20°)
2. Triângulo superior-esquerdo (45% do frame): "ANTES" — personagem cansado
3. Triângulo inferior-direito (55% do frame): "DEPOIS" — personagem transformado
4. Label "ANTES" flutuando em cima do lado esquerdo; "DEPOIS" em cima do direito
5. Opcional: timestamp pequeno ("DIA 1" / "DIA 90")

**9:16 (vertical — ig_stories, fb_stories):**
- Diagonal mais íngreme (30°), quase vertical
- Safe zones: top 250px / bottom 250px
- Headline no topo (se houver), supporting no rodapé

**16:9 (yt_masthead):** SUPORTADO. Diagonal horizontal bem inclinada (10-15°), wide space.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cinematic illustrated ad creative in {ASPECT_RATIO} aspect ratio with a DRAMATIC DIAGONAL SPLIT, bold painterly graphic novel style.

COMPOSITION:
The image is divided by a dynamic diagonal line cutting from the top-right corner down to the bottom-left corner at roughly 20 degrees. The diagonal has a 40 px soft gradient transition with a faint glowing edge along the division.

UPPER-LEFT TRIANGLE — "BEFORE {TIMEFRAME} of {PRODUCT_NAME}":
- Cold desaturated palette: {TEXT_MUTED} with {TEXT_MUTED_2} accents
- Flat cool 5500K diffuse lighting, no direction, everything looks lifeless
- Figure ({CHARACTER_DESCRIPTION}) in hunched posture, shoulders slumped, tired expression, loose dim clothing
- Environmental details: {BEFORE_SETTING} (cluttered background, dull lighting, overcast ambient)
- Faint text label floating in this zone: "{BEFORE_LABEL}" in desaturated white bold sans-serif

LOWER-RIGHT TRIANGLE — "AFTER {TIMEFRAME} of {PRODUCT_NAME}":
- Saturated warm palette: {ACCENT} and terracotta {ACCENT_2} with cyan accent {ACCENT_3}
- Warm 3000K directional golden-hour lighting from the upper right, subtle rim light
- Same figure, now confident: upright posture, genuine smile, well-fitted clothing
- Environmental details: {AFTER_SETTING} (bright atmosphere, life-signaling props like plants, sunrise, movement)
- Product {PRODUCT_HERO_VISUAL} integrated into the scene — held in hand, on a table, or glowing nearby
- Text label floating in this zone: "{AFTER_LABEL}" in gold bold sans-serif

DIAGONAL DIVIDER:
- Soft glow along the diagonal transition, warm gold where it meets the "after" side, cool blue where it meets the "before"
- Faint particle effect at the divider suggesting movement or flow of time

TEXT OVERLAY (if HEADLINE provided):
- Top center (safe zone, 10 percent height): headline "{HEADLINE}" in white bold uppercase condensed sans-serif with black gradient fade behind
- Optional tiny timestamps in the corners ("DIA 1" upper-left, "DIA {TIMEFRAME_DAYS}" lower-right)

STYLE:
- Bold graphic novel / cinematic illustration, painterly brush textures
- Color temperature contrast between the two sides must be DRAMATIC — cold-dead vs warm-alive
- Same character clearly recognizable on both sides
- Near-black ambient background {BG_PRIMARY}, NEVER light or white
- 3 percent film grain overlay
- Output text in {LANGUAGE}, correct spelling mandatory
- Do not add extra unspecified characters, extra text, logos or watermarks
- Do not make it photorealistic or stock-photo-like

LAYER PRIORITY (if model must crop, keep in this order):
1. Both sides of the character (same face/body)
2. Diagonal divider
3. Headline
4. Before/After labels
5. Product hero
6. Environmental details

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Use a steeper diagonal (30 to 45 degrees) creating a top-half "before" and bottom-half "after":
- Top area (15-50 percent, cold): before state, cluttered pain
- Bottom area (50-88 percent, warm): after state, confident transformation
- Safe zones respected (top 250 px, bottom 250 px)
- Headline above top area, labels inside each zone

All style, palette, lighting identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Colágeno + Vit C Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"white jar with rose-gold label, 300g collagen powder"` |
| `PRODUCT_CATEGORY` | sim | — | `"beauty-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"soft"` |
| `CHARACTER_DESCRIPTION` | sim | — | `"woman late 50s, curly hair"` |
| `TIMEFRAME` | sim | — | `"90 dias"` |
| `TIMEFRAME_DAYS` | sim | — | `"90"` |
| `BEFORE_LABEL` | sim | `"ANTES"` | `"ANTES DOS 60"` |
| `AFTER_LABEL` | sim | — | `"DEPOIS DE 90 DIAS"` |
| `BEFORE_SETTING` | sim | — | `"dull bathroom mirror, overcast morning"` |
| `AFTER_SETTING` | sim | — | `"sunny garden, flowers blooming, active motion"` |
| `HEADLINE` | não | — | `"A MESMA MULHER, 90 DIAS DEPOIS"` |
| `TONE` | sim | `"aspirational-transformation"` | `"aspirational-transformation"` / `"bold"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (história):**
```
90 dias entre essas duas mulheres. Mesma pessoa. Mesma idade.

A única diferença foi 1 scoop de Colágeno + Vit C todo dia no café da manhã.

Pele, articulação, cabelo, unha — o corpo aos 55+ pede o que parou de produzir. Quando você devolve, o espelho responde.
```

**Primary Text — Variação B (direta):**
```
Do cansaço no dia 1 ao brilho no dia 90.

Colágeno Douravita 300g. Dissolução limpa no café ou suco. 5g de peptídeos bioativos + 80% do VD de Vit C por dose.

Compromisso de 90 dias ou dinheiro de volta.
```

**Primary Text — Variação C (emocional):**
```
Não é milagre. É biologia.

Depois dos 50, produção natural de colágeno cai 30%. Reposição diária devolve firmeza, elasticidade e energia visível em 90 dias.
```

**Título do anúncio (headline):**
- A: `Mesma mulher, 90 dias`
- B: `Antes e depois real`
- C: `Colágeno em 90 dias`

## Variações A/B do Formato

1. **V1 — Diagonal inversa:** "antes" no canto inferior-esquerdo, "depois" no superior-direito. Sugestão de ascensão.
2. **V2 — 3 estágios em 2 diagonais:** divida em 3 zonas (dia 1 / dia 45 / dia 90). Mais informacional, ótimo para produtos de uso longo.
3. **V3 — Antes colorido, depois ainda mais colorido:** em vez de cinza-frio no "antes", ambos os lados são saturados, mas o "depois" é hipersaturado. Positivo, menos "dark hook".

## Compliance (BR)

- **CDC Art. 37:** o "antes" não pode mostrar doença específica (pele com acne severa, por exemplo) — manter em "cansaço geral", "falta de viço". Evita violação de propaganda enganosa.
- **Meta Ads:** before/after corporais são altamente escrutinados — NÃO usar com perda de peso visível. OK para energia, pele, cabelo.
- **ANVISA (colágeno Douravita):** colágeno hidrolisado tem permissão para "apoio à saúde de pele e articulações" — não pode prometer "rejuvenescimento", "cura de rugas".

## Export Specs

- Formato: PNG (transições de cor suaves) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `I05-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo da marca em miniatura
- URL / short link
- Termos legais ("*resultados variam", "*consulte médico")
- Selos regulatórios (ANVISA)
- QR code
- Ícone/seta do CTA
- Disclaimer de "resultado ilustrativo" (obrigatório para before/after no Brasil)

## Erros Comuns

1. **Personagens diferentes nos dois lados:** o modelo tende a gerar duas pessoas. Forçar "same exact woman/man, same face, same hair" duas vezes no prompt.
2. **Delta de cor fraco:** se os dois lados ficam em paleta parecida, a transformação não lê. Cool vs warm é non-negotiable.
3. **Before exagerado (doença):** violou policy Meta. Manter em "cansaço/desorganização visual", não em patologia.
