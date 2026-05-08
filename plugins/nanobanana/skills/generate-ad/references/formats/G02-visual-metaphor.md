---
id: G02
template_version: 2.0
name: Visual Metaphor
category: DTC Creative
subcategory: Visual World
industry: multi
ad_type: dtc-creative
angles:
- curiosity-emotional
- concept-forward
- scroll-stop
- shareable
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
- scroll-stop
- brand-story
- shareable-creative
- ig_feed
- fb_feed
avoid_for:
- flash-sale
- price-driven
- bofu-urgency
- b2b-enterprise
event_tags:
- brand-launch
- campaign-concept
- product-category-redefine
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
    layout: vertical-stack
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
    reason: 16:9 — metáfora perde punchline em formato wide
  - id: gdn_leaderboard
    reason: 728x90 — conceito visual não cabe em banner estreito
  - id: gdn_mobile_banner
    reason: 320x50 — piada visual fica invisível
  - id: taboola_feed_thumbnail
    reason: Native — conceito aspiracional destoa de editorial
  - id: fb_right_column
    reason: Low-res desktop — metáfora precisa de detalhe para funcionar
template_color_defaults:
  TEXT_PRIMARY: '#FFFFFF'
  BG_PRIMARY: '#FFFFFF'
  BG_SECONDARY: '#0A0A0A'
  CTA_TEXT: '#FFFFFF'
---

# Visual Metaphor

Transforma o produto (ou objeto relacionado) em uma metáfora visual direta do seu benefício principal. Luvas de boxe com rótulo do produto = "Knock Yourself Out" para sleep aid. Pote de creatina como troféu de ouro. Saco de whey como capa de super-herói. A ideia tem que ser compreendida em 0.5 segundo e fazer o viewer sorrir antes de pensar.

## Psicologia

- **Conceptual blending (Fauconnier):** cérebro funde dois frames conhecidos (produto + objeto metáfora) e gera um terceiro significado instantâneo. Esse "aha" libera dopamina — o engagement vem do prazer do insight, não do produto.
- **Humor de reconhecimento:** metáfora bem feita arranca meio-sorriso. Emoção positiva associada à marca = preferência latente.
- **Memorabilidade:** imagens-conceito são 3-5x mais lembradas que fotos "normais" (cf. pictorial superiority effect).

## Visual DNA

**Paleta:**
- Fundo sólido saturado em UMA cor (preto #0A0A0A, vermelho #E63946, amarelo #FFD60A, azul elétrico #2563EB, etc.) — depende da energia da metáfora
- Objeto metáfora: em suas cores naturais se for produto real transformado; caso seja render fantasy, usar cor do produto original
- Produto real: cores fiéis à embalagem
- Texto: branco #FFFFFF sempre (ou preto se fundo for pastel)

**Tipografia:**
- Headline: sans-serif ultra-bold condensada (Impact, Anton, Futura Extra Bold)
- Máximo 6 palavras, idealmente 3 (ex.: "Knock Yourself Out.")
- Tracking apertado, caixa alta, sem shadow, cor única
- Posição: top-left ou bottom-center, nunca dividida no meio

**Iluminação:**
- Dramática editorial: key light contrastado (5:1) vindo de 45° alto-lateral
- Rim light opcional para destacar bordas do objeto metáfora
- Shadow densa, definida — não é foto de catálogo, é foto de capa de revista

**Objeto metáfora — princípios:**
- Deve ser **imediatamente reconhecível** (luva de boxe, troféu, capa, chave, coroa, foguete, âncora, bomba-relógio)
- Deve carregar o **rótulo/branding do produto real** com precisão fotográfica (label, cor, logo) OU ter a forma/textura do produto morphado
- Evitar metáforas obscuras ou culturalmente restritas (ex.: objetos regionais)

## Layout por Aspect Ratio

**1:1 / 4:5 (ig_feed, fb_feed, ig_explore — recomendado):**
1. Centro 60% da imagem: objeto metáfora hero, fotografado com lighting editorial
2. Top 18%: headline curto e punchy (3-5 palavras)
3. Bottom 10-12%: subheadline tiny (opcional) + produto original em miniatura no canto (referência visual opcional) + CTA
4. Fundo liso saturado, sem ruído — a metáfora é o herói, tudo mais é mínimo

**9:16 (stories/reels/shorts — override):**
- Stack vertical: headline top, objeto metáfora centro-gigante (ocupa 60% vertical), CTA base
- Safe zones: evitar top 250px e bottom 250px
- Metáfora dominante — pode "cortar" bordas para enfatizar escala

**16:9:** NÃO SUPORTADO. Metáfora vertical/quadrada carrega melhor o foco conceitual. Horizontal dilui o "aha" momentâneo.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
You are a world-class advertising art director and commercial photographer creating a bold, conceptual Visual Metaphor advertisement for {BRAND_NAME}. This is a high-budget editorial campaign — think Liquid Death, OLLY, Heinz, Cards Against Humanity levels of creative ambition.

THE CONCEPT: {METAPHOR_CONCEPT_SENTENCE}. The metaphor must be readable in 0.5 seconds — someone scrolling the feed sees the image and INSTANTLY gets the joke/insight, even before reading the headline. The headline + visual together deliver the punchline.

COMPOSITION ({ASPECT_RATIO}):
- Background: flat saturated {BG_COLOR_NAME} ({BG_HEX}), completely solid, subtle 3% film grain to avoid compression banding, no gradient, no props, no distractions
- Center (occupying 55-65% of frame): hero shot of {METAPHOR_OBJECT_DESCRIPTION}. The object is photographed with editorial lighting — NOT catalog-flat. It must carry the {PRODUCT_NAME} branding/label with photographic accuracy: {PRODUCT_BRANDING_DETAIL}
- Top 15%: headline "{HEADLINE}" in large bold white sans-serif (Impact / Futura Extra Bold), caps, 10-12% of image height, tracking tight, zero shadow, solid flat {TEXT_PRIMARY} — positioned so it reads BEFORE the eye reaches the metaphor object
- Bottom 8%: small subheadline "{SUBHEAD}" in white light weight, {CTA_TEXT} as small understated CTA — minimal, metaphor does the work

LIGHTING:
- Editorial dramatic: key light at 45-degree high-side, 5:1 key-to-fill ratio
- Rim light from back-right to separate the metaphor object from the saturated background
- Hard shadow on the surface below the object — defined, not blurry
- Color temp 5200K, slight warm cast

HYPERREAL TEXTURES:
- Every fiber of the metaphor object is visible (leather stitching on boxing gloves, fabric weave, metallic sheen, plastic matte, paper grain)
- {PRODUCT_BRANDING_DETAIL} is rendered with crisp, legible, correctly spelled typography — zero text artifacts
- Tiny highlights and micro-reflections in the correct direction based on the key light

REFERENCE IMAGE 1 (must follow if provided): This is the ACTUAL product packaging. You MUST reproduce this exact packaging branding — colors, logo, label text — onto the metaphor object with photographic accuracy.

COLOR DISCIPLINE:
- Background is ONE saturated color, period
- Metaphor object wears the product's branding (inherits product's colors)
- Text is {BG_PRIMARY} (or {BG_SECONDARY} if background is pastel light)
- No extra props, no secondary objects, no background details

ANTI-GENERIC DIRECTIVE:
This should NOT look like a stock photo or a product-on-table shot. It should look like a concept-driven ad that Wieden+Kennedy or Mother would pitch — the kind that makes someone stop scrolling, laugh, screenshot it, and DM it to a friend with "LMAO look at this ad". If the metaphor isn't instantly legible and a little bit clever, start over.

Text must be crisp, perfectly legible, spelled correctly in {LANGUAGE}.

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack respecting Meta safe zones (avoid top 250px and bottom 250px):
- Top (15-22%): headline "{HEADLINE}" centered, white bold caps, same typography spec as base
- Center dominant (25-80% vertical): metaphor object enlarged to fill most of frame, same editorial lighting specs, can slightly crop edges to emphasize scale
- Bottom (82-88%): small subheadline + CTA
- Everything else (color discipline, lighting, textures, anti-generic directive) identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `METAPHOR_CONCEPT_SENTENCE` | sim | — | `"the creatina jar has been transformed into a golden Olympic weightlifting trophy"` |
| `METAPHOR_OBJECT_DESCRIPTION` | sim | — | `"a gleaming golden weightlifting trophy shaped like a kettlebell, with a ribbon across the front"` |
| `PRODUCT_BRANDING_DETAIL` | sim | — | `"the trophy has the DOURAVITA CREATINA gold-foil label wrapped around its middle band, exactly matching the real product packaging — logo, typography, color all photorealistic"` |
| `BG_COLOR_NAME` | sim | — | `"deep royal blue"` / `"midnight black"` / `"electric red"` |
| `BG_HEX` | sim | — | `"#1E3A8A"` / `"#0A0A0A"` / `"#E63946"` |
| `HEADLINE` | sim | — | `"GANHE O DIA"` (max 6 palavras, ideal 3-4) |
| `SUBHEAD` | não | — | `"Creatina Douravita 300g"` |
| `CTA_TEXT` | não | `"SHOP NOW"` | `"CONHEÇA"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (punchline + insight):**
```
Todo dia é um pódio. 🏆

Creatina Douravita 300g — a dose diária que transforma 55+ em década de ouro.
Pureza laboratorial. Gold standard de verdade.

Sobe no pódio.
```

**Primary Text — Variação B (story-driven):**
```
Chamam de suplemento. A gente chama de troféu diário.

Creatina Douravita 300g — a única dose que seu dia precisa pra ter força de ganhar.
Pega o seu.
```

**Primary Text — Variação C (playful):**
```
Spoiler: o troféu cabe na gaveta. 🥇

Creatina Douravita 300g, 1 dose/dia, rendimento pra 3 meses.
Você não precisa treinar pra olimpíada. Só pra viver melhor aos 55+.
```

**Título do anúncio (headline):**
- A: `Ganhe o Dia`
- B: `Troféu diário`
- C: `O pódio cabe na sua mão`

## Variações A/B do Formato

1. **V1 — Luva de Boxe (Sleep/Relax):** substitua o troféu por luvas de boxe com rótulo do produto — "KNOCK YOURSELF OUT" para produto de sono/relaxamento.
2. **V2 — Capa de Super-Herói (Whey/Protein):** produto é usado como capa em manequim minimalista — "SUIT UP" / "DAILY CAPE".
3. **V3 — Fonte da Juventude (Colágeno):** pote derramando líquido dourado num recipiente antigo — "DRINK YOUR YEARS BACK".
4. **V4 — Chave Ouro (Multivitamínico):** produto em forma de chave de ouro — "THE ONE KEY".
5. **V5 — Bomba-Relógio ao contrário (Anti-Stress):** produto como bomba-relógio com timer parado — "PAUSE LIFE".
6. **V6 — Espada de Gladiador (Energy):** produto como empunhadura de espada — "SHARP EVERY DAY".

Regra para escolher metáfora: o benefício primário do produto deve mapear para o símbolo universal do objeto (sleep→knockout, strength→trophy/sword, youth→fountain/key, calm→pause button).

## Compliance (BR)

- **Saúde/Suplementos (ANVISA):** metáfora não pode alegar cura ou resultado médico. "Troféu" evoca performance genérica — OK. "Cura do envelhecimento" — NÃO. Mantenha metáforas aspiracionais/identitárias.
- **Meta Ads:** metáforas com armas (espada, faca, pistola) podem ser reprovadas mesmo em contexto produto. Preferir objetos não-violentos.
- **Douravita 55+:** evitar metáforas "juvenis/agressivas" (skate, graffiti) — usar símbolos de conquista madura (medalha, relógio de ouro, pergaminho, chave antiga).

## Export Specs

- Formato: PNG (preserva contraste de metáfora + texto) ou JPG 92%
- Color space: sRGB
- Peso máx: 1.2 MB
- DPI: 72
- Nome do arquivo: `G02-{produto-slug}-{metafora-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo pode errar estes elementos — adicione em overlay via Figma:
- Logo da marca em miniatura (rodapé)
- URL / handle
- Disclaimer ANVISA (se suplemento)
- Ajustes finos de tipografia (Impact é sensível a kerning)

## Erros Comuns

1. **Metáfora obscura:** se o viewer precisa de 3 segundos para "entender", falhou. Teste em 5 pessoas mostrando 0.5s — 4 de 5 têm que sacar a piada.
2. **Branding do produto ausente no objeto metáfora:** o objeto PRECISA carregar o rótulo da marca, senão é só uma foto genérica de troféu/luva/capa.
3. **Fundo poluído:** a metáfora é frágil — qualquer elemento extra no frame dilui o impacto. Cor sólida, zero props.
4. **Headline explicando a metáfora:** se você precisa escrever "o troféu representa sua vitória diária", a metáfora não funcionou visualmente. Headline deve AMPLIFICAR o visual, não explicá-lo.
5. **Lighting chapado de catálogo:** metáfora precisa de drama editorial. Lighting flat mata o "wow".
