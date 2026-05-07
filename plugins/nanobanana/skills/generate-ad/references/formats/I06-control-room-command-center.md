---
id: I06
template_version: 2.0
name: Control Room / Command Center
category: E-Commerce & DTC
subcategory: Illustrated Scene
industry: multi
ad_type: illustrated-scene
angles: [aspirational, control, automation, confidence]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, aspiration, bundle-value, saas-productivity]
avoid_for: [flash-sale, cold-audience, single-ingredient]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: horizontal }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350" }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
    - { id: gdn_billboard,       name: "GDN Billboard",          aspect: "16:9", pixels: "970x250" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — cena futurista é claramente ad" }
    - { id: taboola_feed_square,    reason: "Native — viola editorial" }
    - { id: taboola_midarticle,     reason: "Native — formato ad" }
    - { id: gdn_leaderboard,        reason: "728x90 — dashboards ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — perde detalhamento das telas" }
---

# Control Room / Command Center

Cena ilustrada aspiracional: uma pessoa confiante e relaxada, sentada ou em pé no centro de uma "sala de comando" — múltiplos monitores com dashboards, gráficos subindo, sistemas rodando automaticamente. É o estado "depois" — poder sem estresse. Tudo funcionando enquanto a pessoa toma um café.

## Psicologia

- **Aspiracional concreto:** mostra o sonho específico — não "ser rico", mas "ter tudo rodando sozinho enquanto eu descanso".
- **Controle sem esforço:** o oposto do caos — ativa desejo de alavancagem. Especialmente potente para audiências MOFU/BOFU já problema-conscientes.

## Visual DNA

**Paleta:**
- Fundo: near-black (#0A0A0A) com gradiente para azul-marinho profundo (#0B1E2A)
- Telas/dashboards: azul elétrico (#2DD4FF), verde dashboard (#10B981 para linhas positivas), âmbar (#C9A84C) em métricas de destaque
- Personagem: iluminado por glow das telas, roupa elegante casual (camisa escura, blazer, ou sweater premium)
- Texto: branco puro (#FFFFFF), labels em cyan
- Acentos: gold (#C9A84C) para elementos premium

**Tipografia:**
- Headline: Montserrat Black caixa alta
- Labels de dashboard (dentro das telas): Inter Mono ou SF Mono (ajuda a parecer real)
- Supporting: Inter SemiBold

**Iluminação:** 3 fontes: (1) key light frontal warm 3000K suave no rosto (para não parecer "luz de tela"), (2) rim cyan dos monitores atrás, (3) ambient fill escuro. Cria drama + relaxamento.

**Sombras:** personagem com sombra curta, poltrona com sombra profunda. Piso reflexivo de escritório premium.

**Estilo:** ilustração editorial premium, brush strokes visíveis, leve grain.

## Layout por Aspect Ratio

**1:1 (horizontal — ig_explore, fb_marketplace — RECOMENDADO):**
1. Top 12%: Headline com gradient fade
2. Centro 76%: personagem sentado em poltrona ergonômica ou em pé com xícara de café, no centro de uma grade de 6-9 monitores (arranjo em semicírculo curvo), cada tela com dashboard/métrica/gráfico diferente. Produto hero em destaque sutil na mesa.
3. Bottom 12%: supporting + micro-CTA

**4:5:** composição similar, mais espaço vertical acima e abaixo.

**9:16 (ig_stories):**
- Topo 15%: Headline
- 15-80%: personagem ao centro-baixo, monitores empilhados acima (3x2 ou 2x3 grade)
- 80-92%: supporting

**16:9 (yt_masthead / gdn_billboard):** SUPORTADO. Wide control room estendendo lateralmente, 12+ telas, personagem centralizado pequeno — "command bridge" cinematográfica.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cinematic illustrated ad creative in {ASPECT_RATIO} aspect ratio showing an aspirational command center scene. Bold editorial illustration style, painterly shading, premium art direction.

SCENE:
A single confident figure ({CHARACTER_DESCRIPTION}) sits or stands at the center of a sleek high-tech control room. The figure holds {HANDHELD_PROP} (coffee mug, tablet, or pen), shoulders relaxed, subtle half-smile, eyes scanning the screens with calm authority — NOT frantic, NOT stressed.

THE ROOM:
- Semicircular arrangement of 6 to 9 curved monitors surrounding the figure, each screen glowing cyan #2DD4FF with:
  * dashboard graphs trending up and to the right in green #10B981
  * pie charts, line charts, numeric counters ticking up
  * one screen shows the product {PRODUCT_HERO_VISUAL} as a clean hero shot
  * one screen shows {METRIC_LABEL_1} in large crisp numbers
  * one screen shows {METRIC_LABEL_2}
- Sleek ergonomic chair or standing desk in black leather with subtle gold accents #C9A84C
- Polished dark-obsidian floor with subtle reflection of the screens doubling the light
- Near-black ambient background #0A0A0A fading to deep navy #0B1E2A in the corners
- A small elegant side table next to the figure with the real product hero visible, warm accent lighting on it

LIGHTING:
- Primary: warm 3000K key light on the figure's face from front-upper, soft
- Rim: cyan 6500K from the monitors behind, outlining the figure's shoulders and hair
- Ambient: dark moody fill, rich shadows in the corners
- Volumetric subtle haze for depth

TEXT OVERLAY:
- Top (12 percent, safe zone): headline "{HEADLINE}" in white bold uppercase condensed sans-serif with black gradient fade behind
- Bottom strip (10 percent): "{SUPPORTING_TEXT}" in smaller Inter SemiBold, slight gold accent on key words
- Dashboard labels inside the monitors should be in Inter Mono, crisp and legible, only where natural

STYLE:
- Bold editorial illustration, painterly brush textures, premium commercial quality
- High contrast but mostly dark with glowing cool highlights
- The figure must look confident and RELAXED — the product has solved their problems
- Near-black background throughout, NEVER light or white
- 3 percent film grain overlay
- Output text in {LANGUAGE}, correct spelling mandatory
- Do not add extra unspecified characters, extra text, logos or watermarks
- Do not make it photorealistic or stock-photo-like

LAYER PRIORITY (if model must crop, keep in this order):
1. Central figure with relaxed posture
2. Curved monitor array with glowing dashboards
3. Headline
4. Product hero on the side table
5. Supporting text
6. Floor reflection

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Stack monitors vertically:
- Safe zones: avoid top 250 px and bottom 250 px
- Top (15-55 percent): 4-6 monitors arranged in grid above
- Middle-lower (50-85 percent): figure seated/standing at base, product on side table visible
- Warm rim light from the monitor array above
- Headline above top monitors, supporting at bottom

All style, palette, lighting identical to base.
```

### Override 16:9 (YouTube Masthead / Billboard)

```
Ultra-wide command bridge:
- 12+ curved monitors extending laterally
- Figure small-to-medium at the center-bottom
- Extra desktop dashboards on long desk, cables, coffee mug
- Cinematic bridge-style composition, film-like proportions
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Multivitamínico Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"amber glass bottle with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` |
| `CHARACTER_DESCRIPTION` | sim | — | `"woman late 50s in dark blazer, silver bob"` |
| `HANDHELD_PROP` | sim | `"elegant coffee mug"` | `"tablet"` / `"herbal tea"` |
| `METRIC_LABEL_1` | sim | — | `"ENERGIA: +68%"` |
| `METRIC_LABEL_2` | sim | — | `"SONO: 7H42"` |
| `HEADLINE` | sim | — | `"ESSA É MINHA SEGUNDA-FEIRA"` |
| `SUPPORTING_TEXT` | sim | — | `"CORPO FUNCIONANDO ENQUANTO VOCÊ VIVE"` |
| `TONE` | sim | `"aspirational-calm-authority"` | `"aspirational-calm-authority"` / `"bold"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (aspiração):**
```
Aos 55+, isso aqui é possível:

Acordar com energia.
Tomar café sem pressa.
Ver tudo funcionando — memória, imunidade, humor — porque o corpo está recebendo tudo que precisa.

Multivitamínico Douravita. 1 cápsula. 27 nutrientes.
```

**Primary Text — Variação B (direta):**
```
Imagina a segunda-feira sem fadiga, sem brain fog, sem "hoje não vai rolar".

É o que acontece quando o corpo recebe B12, D3, magnésio, zinco e mais 23 nutrientes todo dia.

Douravita Multi. 60 caps por R$ 129.
```

**Primary Text — Variação C (curta, confident):**
```
Corpo funcionando no automático.
Mente clara.
Energia constante.

Uma cápsula de Douravita por dia faz isso. Não é mágica — é química.
```

**Título do anúncio (headline):**
- A: `Sua segunda-feira aos 55+`
- B: `Corpo no automático`
- C: `1 cápsula, 27 nutrientes`

## Variações A/B do Formato

1. **V1 — Sala futurista:** monitores holográficos flutuantes em vez de telas físicas. Mais sci-fi, melhor para tech/SaaS.
2. **V2 — Em pé:** personagem em pé de braços cruzados observando as telas. Postura mais heróica/CEO. Melhor para produtos B2B/autoridade.
3. **V3 — Sala confortável:** substituir monitores por biblioteca/living com painéis discretos nas paredes. Menos tech, mais "vida boa". Melhor para lifestyle/bem-estar.

## Compliance (BR)

- **CDC Art. 37:** métricas mostradas nas telas não podem prometer resultado numérico garantido ("+68%") sem sem estudo — usar dados reais ou substituir por ícones. Para produção real, caso contrário = propaganda enganosa.
- **Meta Ads:** dashboards com gráficos financeiros podem trigger policy (finanças) — neutralizar para métricas de bem-estar.
- **ANVISA (Douravita):** benefícios das métricas devem vir de estudos reais citados na página de produto. Ou métricas genéricas ("ENERGIA", "HUMOR").

## Export Specs

- Formato: PNG (dashboards crispos) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `I06-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo da marca em miniatura
- URL / short link
- Termos legais ("*baseado em estudos internos", "*consulte médico")
- Selos regulatórios (ANVISA)
- QR code
- Ícone/seta do CTA

## Erros Comuns

1. **Personagem tenso:** se a postura parece estressada/concentrada, todo o conceito quebra. Forçar "relaxed shoulders", "calm half-smile", "slight breathing pause".
2. **Telas ilegíveis / garbled text:** dashboards com texto confuso parecem fake. Preferir ícones + 1 número grande por tela, mínimo de letras.
3. **Sala muito colorida/alegre:** perde o "premium aspiracional". Manter dark-with-cyan-glow, não explodir em rainbow-gaming RGB.
