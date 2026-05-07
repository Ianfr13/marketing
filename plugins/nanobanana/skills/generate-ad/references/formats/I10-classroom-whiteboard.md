---
id: I10
template_version: 2.0
name: Classroom / Whiteboard
category: E-Commerce & DTC
subcategory: Illustrated Scene
industry: multi
ad_type: illustrated-scene
angles: [authority, education, framework, curiosity]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [lead-gen, education-product, authority-building, course-webinar]
avoid_for: [flash-sale, impulse-buy, hot-price-offer]
event_tags: []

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
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — ilustração com texto é claramente ad" }
    - { id: taboola_feed_square,    reason: "Native — viola editorial" }
    - { id: taboola_midarticle,     reason: "Native — formato ad" }
    - { id: gdn_leaderboard,        reason: "728x90 — whiteboard ilegível" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — perde legibilidade" }
---

# Classroom / Whiteboard

Cena ilustrada de um personagem confiante apresentando num whiteboard ou chalkboard grande: o conteúdo do quadro É a proposta de valor. Framework visual, fórmula, lista de steps. O professor parece autoridade genuína — conhecedor, não vendedor.

## Psicologia

- **Autoridade visual:** figura ensinando gera respeito; o quadro dá "prova" de conhecimento estruturado.
- **Curiosity gap do framework:** um framework pela metade no quadro dispara "eu preciso aprender isso" — leva ao clique.

## Visual DNA

**Paleta:**
- Fundo: near-black (#0A0A0A) com luz quente focal no whiteboard (ilumina do quadro)
- Whiteboard/chalkboard: verde-escuro clássico (#1F3A2E) para giz, ou branco/off-white (#F5F2E8) para marker
- Texto no quadro: giz branco + amarelo + rosa-salmão; ou marker preto + vermelho + azul
- Personagem: iluminado pela luz do quadro, roupa acadêmica casual (sweater, camisa, blazer)
- Texto overlay: branco (#FFFFFF)

**Tipografia:**
- Headline: Montserrat Black caixa alta
- Texto do quadro: handwritten (Caveat, Permanent Marker, Kalam) — parece escrito à mão
- Labels/arrows no quadro: misturar handwriting com sans-serif bold para destaque
- Supporting overlay: Inter SemiBold

**Iluminação:** key light warm spotlight vindo de cima sobre o professor, rim cyan sutil. Luz refletida do quadro iluminando o rosto. Ambient escuro ao redor.

**Postura:** personagem apontando para o quadro com marker/giz na mão, meio-perfil para a câmera, confiante, midst-explicação.

**Estilo:** editorial illustration premium, brush strokes visíveis, handwriting convincente.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**
1. Top 12%: Headline com gradient fade
2. Centro 75%: whiteboard grande ocupando 65% da largura central, personagem em pé à esquerda apontando para o quadro
3. Conteúdo do quadro: framework/fórmula com 3-5 elementos, setas, handwriting mix de cores
4. Produto em mini-destaque à direita do quadro ou nas mãos do personagem
5. Bottom 13%: supporting + CTA

**9:16 (ig_stories):**
- Safe zones: 250px top / 250px bottom
- Whiteboard no centro vertical, personagem no terço inferior
- Headline acima do quadro, supporting no base

**16:9 (yt_masthead):** SUPORTADO. Whiteboard mais wide, personagem à esquerda com mais espaço, perfeito para cursos/webinars.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an illustrated classroom/whiteboard ad creative in {ASPECT_RATIO} aspect ratio. Bold editorial painterly style, premium commercial illustration quality.

SCENE:
A confident teacher/expert character ({CHARACTER_DESCRIPTION}) stands to the left side, mid-gesture, pointing to a large {BOARD_TYPE} (dark green chalkboard #1F3A2E OR off-white whiteboard #F5F2E8 — pick based on {BOARD_TYPE_CHOICE}) that occupies roughly 60 percent of the horizontal space in the center-right of the frame.

THE BOARD CONTENT:
The board displays a clear visual framework titled "{FRAMEWORK_TITLE}" at the top in large handwritten bold letters.
Below the title, render these framework elements with mixed chalk/marker colors (white, yellow, salmon for chalk; black, red, blue for marker):
- {BOARD_ELEMENT_1}
- {BOARD_ELEMENT_2}
- {BOARD_ELEMENT_3}
- {OPTIONAL_BOARD_ELEMENT_4}

Add handwritten arrows connecting elements, small sketch underlines, stars next to key items. The board should look like a real expert's working framework — not a corporate slide. Small smudges and imperfections add authenticity.

THE TEACHER:
- Body half-turned toward the board, marker or chalk in right hand pointing at "{BOARD_ELEMENT_2}" or center element
- Wardrobe: {CHARACTER_WARDROBE} — casual-academic (turtleneck, blazer, sweater over collared shirt)
- Expression: engaged, mid-explanation, confident half-smile
- Posture: upright, authoritative but not stiff
- Product {PRODUCT_HERO_VISUAL} visible on a nearby desk or in the character's other hand as a subtle reference to "the tool that proves this framework"

ENVIRONMENT:
- Near-black ambient background #0A0A0A with soft warm spotlight on the board and character
- Subtle reflection on a dark polished floor
- Small classroom-like details: stack of notebooks on the desk, a plant, a vintage desk lamp — just enough to feel like a real teaching space

LIGHTING:
- Warm 3000K spotlight from above-front on teacher and board
- Soft cyan 6500K rim from behind the teacher for depth
- The board itself has a subtle self-glow to draw attention
- Ambient dark surroundings with rich shadows

TEXT OVERLAY:
- Top (10 percent, safe zone): headline "{HEADLINE}" in white bold uppercase condensed sans-serif with black gradient fade behind
- Bottom (10 percent): "{SUPPORTING_TEXT}" in smaller Inter SemiBold white

STYLE:
- Bold editorial illustration, painterly brush textures, premium commercial quality
- High contrast, dark ambient with warm focal light on the lesson
- The handwriting on the board must be crisp, legible, correctly spelled — high priority
- Near-black background, NEVER light or white overall
- 3 percent film grain
- Output text in {LANGUAGE}, correct spelling mandatory
- Do not add extra unspecified characters, extra text, logos or watermarks
- Do not make it photorealistic

LAYER PRIORITY (if model must crop, keep in this order):
1. Board content (the framework)
2. Teacher character
3. Headline
4. Product reference
5. Supporting text
6. Desk/environment details

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Stack vertically:
- Safe zones: avoid top 250 px and bottom 250 px
- Top (15-65 percent): whiteboard fills the upper two-thirds with the framework
- Middle-lower (55-88 percent): teacher character below the board, pointing up at it
- Headline at very top (inside safe zone), supporting at bottom
- Warm spotlight focus, same rim light

All style, palette, lighting identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita Multi 60 Caps"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"amber glass bottle with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"editorial"` |
| `CHARACTER_DESCRIPTION` | sim | — | `"woman late 50s, silver glasses, nutritionist look"` |
| `CHARACTER_WARDROBE` | sim | — | `"cream turtleneck under navy blazer"` |
| `BOARD_TYPE` | sim | `"whiteboard"` | `"chalkboard"` / `"whiteboard"` |
| `BOARD_TYPE_CHOICE` | sim | — | `"whiteboard off-white"` |
| `FRAMEWORK_TITLE` | sim | — | `"COMO O CORPO AOS 55+ FUNCIONA"` |
| `BOARD_ELEMENT_1` | sim | — | `"B12 → energia"` |
| `BOARD_ELEMENT_2` | sim | — | `"Magnésio → sono"` |
| `BOARD_ELEMENT_3` | sim | — | `"Zinco → imunidade"` |
| `OPTIONAL_BOARD_ELEMENT_4` | não | — | `"D3 → humor + osso"` |
| `HEADLINE` | sim | — | `"A AULA QUE NENHUM MÉDICO DEU"` |
| `SUPPORTING_TEXT` | sim | — | `"27 NUTRIENTES EM 1 CÁPSULA"` |
| `TONE` | sim | `"authority-warm"` | `"authority-warm"` / `"bold"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (educativo):**
```
Ninguém te ensinou isso numa consulta de 8 minutos:

B12 → energia que some aos 50+
Magnésio → sono que você parou de ter
Zinco → imunidade frágil no inverno
D3 → humor instável + osso enfraquecendo

Multivitamínico Douravita cobre os 4 (e mais 23). 1 cápsula por dia.
```

**Primary Text — Variação B (autoridade):**
```
Depois dos 50, o corpo para de absorver o que sempre teve no prato.

Não é teoria — é bioquímica básica.

Multi Douravita 60 caps. 27 nutrientes biodisponíveis. R$ 129 pra 2 meses.
```

**Primary Text — Variação C (curta):**
```
A aula resumida:
Aos 55+, 1 multi certo = energia, sono, imunidade, humor.

Douravita Multi. R$ 129.
```

**Título do anúncio (headline):**
- A: `A aula que faltou`
- B: `Por que seu multi falha`
- C: `O que ninguém explicou`

## Variações A/B do Formato

1. **V1 — Chalkboard:** usar quadro-negro verde com giz colorido em vez de whiteboard. Mais nostálgico, feel "professor clássico".
2. **V2 — Tablet/iPad:** substituir whiteboard por tablet grande apresentando slide digital. Mais moderno, melhor para tech/SaaS.
3. **V3 — Aluno em primeiro plano:** inserir silhueta de aluno de costas em frente ao professor. POV "estou nessa aula".

## Compliance (BR)

- **CDC Art. 37:** afirmações no quadro devem ser verdadeiras (B12 → energia é aceito cientificamente). Evitar claims sem base (ex.: "cura fadiga crônica").
- **Meta Ads:** conteúdo educacional passa melhor que ad puro. "A aula que ninguém deu" é aceito.
- **ANVISA (suplemento Douravita):** claims funcionais OK no quadro; não prescrever doses terapêuticas específicas sem base clínica.

## Export Specs

- Formato: PNG (texto do quadro crispo) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `I10-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo da marca em miniatura
- URL / short link
- Termos legais ("*consulte médico")
- Selos regulatórios (ANVISA)
- QR code
- Ícone/seta do CTA

## Erros Comuns

1. **Handwriting ilegível:** se o modelo garble o texto do quadro, o formato morre. Usar palavras curtas, spellcheck duplo no prompt.
2. **Personagem com pose "modelo":** vende em vez de ensinar. Postura tem que ser mid-explicação, não pose de capa.
3. **Quadro vazio / só uma linha:** pouco conteúdo = framework pobre = sem autoridade. Mínimo 3 elementos + título + 1-2 setas.
