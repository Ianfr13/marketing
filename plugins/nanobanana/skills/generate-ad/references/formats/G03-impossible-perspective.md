---
id: G03
template_version: 2.0
name: Impossible Perspective
category: DTC Creative
subcategory: Visual World
industry: multi
ad_type: dtc-creative
angles: [curiosity-wonder, scroll-stop, scale-play, pov-unusual]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 4
text_heavy: false
generation_steps: 1
best_for: [scroll-stop, brand-awareness, ig_feed, ig_explore, shareable-creative]
avoid_for: [bofu-urgency, flash-sale, b2b-enterprise, educational-trust]
event_tags: [product-launch, brand-campaign, category-redefine]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: centered, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: vertical, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical-pov }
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
    - { id: yt_masthead,            reason: "16:9 — perspectiva impossível precisa verticalidade ou quadrado" }
    - { id: gdn_leaderboard,        reason: "728x90 — escala dramática ilegível em banner" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para render POV" }
    - { id: taboola_feed_thumbnail, reason: "Native — efeito visual dramático viola tom editorial" }
    - { id: fb_right_column,        reason: "Low-res — POV perde renderização crítica" }
---

# Impossible Perspective

Câmera em um ângulo fisicamente impossível que cria wonder imediato: POV de dentro do pote olhando pra mão do consumidor chegando, vista aérea transformando o produto em piscina da sua própria cor, macro onde o produto vira arranha-céu, ou top-down em que pessoas miniaturas se banham em cima do produto. O ângulo sozinho já para o scroll — a estranheza gera curiosidade sem depender de headline.

## Psicologia

- **Novelty detection:** o cérebro humano dispara atenção em estímulos não familiares (princípio de salience em visual processing). POVs impossíveis são intrinsecamente novos = scroll stop automático.
- **Wonder precede compra:** "Como foi feita essa foto?" é engagement genuíno. A mente fica presa na imagem 2-3x mais tempo que em uma foto comum, dando tempo pro brand do produto registrar.
- **Shareable por mistério:** POVs impossíveis são compartilhados porque são "estranhos de um jeito bom". Esse share orgânico é o que faz esses ads virais em feed.

## Visual DNA

**Paleta:**
- Base cromática derivada do produto (se pote é lavanda, a "piscina" aérea é lavanda)
- Alta saturação deliberada para ampliar o estranhamento
- Fundo geralmente monocromático para não competir com o POV

**Perspectivas disponíveis (escolha UMA):**
1. **Inside-out POV:** câmera dentro do pote/embalagem olhando para cima, mão do consumidor chegando para pegar/abrir — fish-eye suave
2. **Top-down Pool:** vista zenital, produto ao centro e líquido/conteúdo dele transbordando em formato de piscina onde pessoas miniaturas nadam/bronzeiam
3. **Macro Skyscraper:** produto fotografado com lente macro em ângulo baixo extremo (câmera no chão olhando pra cima), aparece como um arranha-céu; mini-pessoas na base olhando para cima
4. **Dutch Tilt Extremo:** 45°+ de inclinação, produto dominando diagonal do frame, sensação de cair/voar
5. **Under-the-Glass:** câmera embaixo de superfície transparente, produto em cima, efeito de aquário invertido
6. **Cross-section (corte seccional):** produto cortado ao meio revelando interior estilizado (ingredientes flutuando, micro-universo dentro)

**Tipografia:**
- Headline: sans-serif ultra-bold minimalista (Futura Extra Bold, Helvetica Neue Black)
- Cor: branco #FFFFFF contrastando com fundo
- Tamanho: 6-8% da altura — o POV é o herói, tipografia é apoio
- Posição: top-center ou bottom-corner (nunca no meio — não compete com o ângulo)

**Iluminação:**
- Consistente com o POV escolhido (ex.: inside-out = luz difusa vinda de fora pra dentro; top-down = luz zenital; macro skyscraper = luz lateral rasante)
- Hiper-realista: sombras, reflexos e refrações físicas corretas
- Evitar CGI fake-looking — parecer foto real, não render 3D

## Layout por Aspect Ratio

**1:1 (ig_explore, marketplace — recomendado):**
- POV ocupa 100% do frame, headline em canto (top-left ou bottom-right) com 10% da altura reservada
- Sem elementos laterais competindo

**4:5 (ig_feed, fb_feed — recomendado):**
- POV ocupa 85% do frame vertical
- Top 10%: headline curto (3-5 palavras)
- Bottom 5%: logo + CTA tiny (opcional)

**9:16 (stories/reels/shorts):**
- POV full-screen, headline sobre área segura superior (evitar top 250px do UI Meta)
- CTA em bottom safe-zone
- Perfeita para POVs top-down ou inside-out (orientação vertical amplifica)

**16:9:** NÃO SUPORTADO. POV impossível exige foco central/vertical; formato wide dilui o ângulo.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
You are a world-class advertising art director and commercial photographer creating a bold, conceptual Impossible Perspective advertisement for {BRAND_NAME}. This is a high-budget campaign — think OLLY's POV-inside-the-jar ad, Heinz's hyper-macro ketchup drop, Apple's absurd-scale product shots.

THE CONCEPT: {POV_TYPE_SENTENCE}. The camera angle is physically impossible or extremely unusual — that strangeness is the entire reason someone stops scrolling. The viewer should think "wait, how is this shot?" for 2-3 seconds before noticing the brand.

POV TYPE: {POV_TYPE}
- If "inside-out POV": camera is placed INSIDE the product container, looking up/outward. A human hand reaches into the frame from above/outside. Slight fish-eye wide-angle distortion.
- If "top-down pool": bird's-eye view from directly above. The product sits at center, and its contents/color have spilled outward to form a stylized swimming pool shape — miniature people are sunbathing or swimming in this pool of {PRODUCT_COLOR_NAME}.
- If "macro skyscraper": camera at ground level looking up at an extreme angle. The product appears as a massive skyscraper towering over tiny human figures at its base. Forced-perspective scale.
- If "dutch tilt": camera rotated 45+ degrees, product dominates diagonal, creating falling/flying sensation.
- If "under-the-glass": camera below a transparent surface, product sitting on top, showing the underside of the product's base with light refraction through the surface.
- If "cross-section": product sliced clean in half with surgical precision, interior showing ingredients/micro-world in stylized arrangement, rendered hyper-realistically not as cartoon.

COMPOSITION ({ASPECT_RATIO}):
- Background: saturated monochromatic {BG_COLOR_NAME} ({BG_HEX}), completely solid or extremely simple — the angle is the hero, backdrop must NOT distract
- Main subject: {PRODUCT_HERO_VISUAL} shot with the {POV_TYPE} angle
- {SCALE_ELEMENT_CLAUSE}
- Top 10%: headline "{HEADLINE}" in white bold sans-serif (Futura Extra Bold), 8% image height, solid flat white #FFFFFF, positioned to not overlap the focal point of the POV
- Bottom 5-6%: small micro-text "{SUBHEAD}" or logo

LIGHTING (must match POV logic):
- For inside-out: diffused bright light from outside, warm daylight coming through the jar opening
- For top-down pool: overhead soft light, gentle shadows from miniature figures
- For macro skyscraper: low-angle rim light behind product, creating dramatic silhouette edges
- For cross-section: clean studio lighting revealing interior detail with zero harsh shadows
- Color temp 5400K

HYPERREAL TEXTURES:
- Label typography must be crisp and legible (product branding is non-negotiable)
- Micro-details: droplets, pores, material grain, fiber — whatever is appropriate to the POV
- Scale must feel PHYSICALLY real, not CGI-plastic — it's a photo of an impossible thing, not a cartoon

REFERENCE IMAGE 1 (must follow if provided): This is the ACTUAL product. The packaging must be reproduced with photographic accuracy — exact label, colors, logo — even when shot from an unusual angle.

COLOR DISCIPLINE:
- Dominant color is {BG_COLOR_NAME} + the product's true colors — nothing else bright
- If scale figures are present, their clothing is tonal to the scene (not random colors)

ANTI-GENERIC DIRECTIVE:
This is NOT a product-on-table shot. This is NOT a hand-holding-product shot. The angle MUST be strange enough that someone pauses and asks "how?". If the final image could have been taken with a standard catalog setup, start over and push the POV further.

Text crisp, legible, spelled correctly in {LANGUAGE}.

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with full-bleed vertical POV respecting Meta safe zones (avoid top 250px and bottom 250px):
- POV fills the entire frame, edge to edge
- Headline floats in safe zone at ~18% from top, centered or left-aligned, white bold
- Subheadline + CTA in bottom safe zone at ~85% from top
- 9:16 is ideal for inside-out, macro skyscraper, and top-down POVs (vertical amplifies scale)
- Everything else (lighting logic, textures, anti-generic directive) identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil DOURAVITA CREATINA label, 300g, screw-top lid"` |
| `POV_TYPE` | sim | — | `"inside-out POV"` / `"top-down pool"` / `"macro skyscraper"` / `"dutch tilt"` / `"under-the-glass"` / `"cross-section"` |
| `POV_TYPE_SENTENCE` | sim | — | `"we are INSIDE the open jar of creatina, camera pointing upward, looking out through the opening at a hand reaching in with a scoop"` |
| `PRODUCT_COLOR_NAME` | sim | — | `"warm gold"` / `"soft lavender"` / `"electric green"` |
| `BG_COLOR_NAME` | sim | — | `"deep charcoal"` / `"saturated gold"` |
| `BG_HEX` | sim | — | `"#0A0A0A"` / `"#F5DEB3"` |
| `SCALE_ELEMENT_CLAUSE` | sim | — | `"a tiny Brazilian hiker miniature, about 3cm tall, standing at the base of the jar pointing upward in awe"` (or "no scale element — pure POV" if not needed) |
| `HEADLINE` | sim | — | `"VISTA DE DENTRO."` (max 6 palavras) |
| `SUBHEAD` | não | — | `"Douravita Creatina"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (wonder + benefit):**
```
Assim é visto de dentro. ✨

Creatina Douravita 300g — a dose diária que cuida de você por dentro.
Pureza laboratorial, 1 colher por dia, resultado que aparece em 30 dias.

Olha de perto.
```

**Primary Text — Variação B (curiosity hook):**
```
Você já viu um suplemento de dentro?

A gente abriu o pote pra te mostrar exatamente o que tá entrando no seu corpo todo dia.
Creatina Douravita — nada escondido, tudo dourado.
```

**Primary Text — Variação C (straight benefit):**
```
Cada colher é um dia a mais com energia aos 55+.

Creatina Douravita 300g — rende 100 dias. 1 dose/dia.
Pureza testada, preço justo, resultado real.
```

**Título do anúncio (headline):**
- A: `Bom dia por dentro`
- B: `Vista de dentro do pote`
- C: `A verdade dentro do frasco`

## Variações A/B do Formato

1. **V1 — POV Top-Down Pool:** vista aérea, creatina em pó formando "piscina" branca-dourada onde miniaturas de adultos 55+ fazem hidroginástica. Playful + wellness.
2. **V2 — Macro Skyscraper:** pote ocupa verticalmente como arranha-céu em Nova York, mini-pessoas no chão olhando pra cima com surpresa. Epic scale.
3. **V3 — Cross-Section:** pote cortado ao meio revelando interior com dourado brilhante, ingredientes flutuando, micro-universo dentro. Educational + aspirational.
4. **V4 — Under-the-Glass:** pote sobre mesa de vidro visto de baixo, refração da luz criando aura.
5. **V5 — Dutch Tilt:** pote diagonal dramático 45°, sensação de queda/voo, fundo puro.
6. **V6 — POV Primeira Pessoa:** câmera como olhos do consumidor olhando pra mesa onde tá o pote pela manhã, com café e janela ensolarada (POV rotineiro mas angular baixo incomum).

## Compliance (BR)

- **Saúde/Suplementos (ANVISA):** POV não pode sugerir ingestão médica ou resultado terapêutico. "Bom dia por dentro" é OK — é aspiracional abstrato. "Limpa suas artérias por dentro" não é OK.
- **Meta Ads:** POVs "inside the body" literais (ex.: dentro do estômago) são reprovados. Mantenha a metáfora no objeto/embalagem, não no corpo humano.
- **Douravita 55+:** se usar miniaturas de pessoas, representar 55+ (não 20-30). Mãos mostradas devem ser de mãos maduras (linhas de expressão, textura real).

## Export Specs

- Formato: PNG (preserva detalhe POV) ou JPG 92%
- Color space: sRGB
- Peso máx: 1.5 MB (POV tem mais detalhe = arquivo maior)
- DPI: 72
- Nome do arquivo: `G03-{produto-slug}-{pov-type}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo em rodapé (Nano Banana às vezes distorce em POV extremo — colocar manualmente)
- URL / handle
- Disclaimer ANVISA
- Refinamento do label do produto se deformou por causa do POV (Photoshop liquify)

## Erros Comuns

1. **POV "quase normal":** se alguém olha e pensa "ah, foto de produto normal", falhou. Empurre o ângulo 20° a mais — o valor está no estranhamento.
2. **Produto irreconhecível pelo ângulo:** POV tem que ser estranho MAS o produto precisa ser identificável. Se fica abstrato demais, perde conversão. O label tem que aparecer em algum momento.
3. **Lighting inconsistente com o POV:** luz que não bate com a física do ângulo entrega que é fake/CGI. Coerência física é o que vende o realismo.
4. **Muitos elementos:** POV já é visualmente pesado — não lote com props extras, texto grande, logos grandes. Menos é mais.
5. **Miniaturas caricatas:** se usar mini-pessoas, renderizar com detalhe realista (roupas, expressões). Mini-pessoas cartoon destroem o efeito hiper-real.
