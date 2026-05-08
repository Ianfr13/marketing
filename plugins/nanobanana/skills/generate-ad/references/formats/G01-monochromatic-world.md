---
id: G01
template_version: 2.0
name: Monochromatic World
category: DTC Creative
subcategory: Visual World
industry: multi
ad_type: dtc-creative
angles:
- aspiration-premium
- brand-identity
- scroll-stop
- color-commitment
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
- brand-awareness
- premium-positioning
- scroll-stop
- ig_feed
- ig_explore
avoid_for:
- performance-bofu
- flash-sale
- price-driven
- b2b-enterprise
event_tags:
- brand-launch
- seasonal-campaign
- rebrand-moment
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: centered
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
    reason: 16:9 wide quebra a força monocromática vertical
  - id: gdn_leaderboard
    reason: 728x90 — cor saturada em banner fica visualmente agressivo
  - id: gdn_mobile_banner
    reason: 320x50 — produto e cor não ancoram em banner estreito
  - id: taboola_feed_thumbnail
    reason: Native — cor saturada destoa de contexto editorial
  - id: taboola_midarticle
    reason: Native — formato aspiracional viola CTR orgânico
  - id: fb_right_column
    reason: Low-res — satura demais e perde nuance do produto
template_color_defaults:
  TEXT_PRIMARY: '#FFFFFF'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL} — the product is the
  ONLY element in the frame rendered with its true original colors. Product occupies
  roughly 18% of image height, rendered with crisp label legibility.
template_text_defaults:
  BRAND_NAME: Douravita
  DOMINANT_COLOR_NAME: navy
  DOMINANT_HEX: '#1E3A8A'
  MODEL_CLAUSE: no human model — product-only composition
  MODEL_WARDROBE_CLAUSE: n/a
  SET_PROPS: matte navy paper backdrop, single thin gold accent line
  TEXT_PRIMARY: '#FFFFFF'
---

# Monochromatic World

Ad DTC de alto impacto em que a cena inteira é tomada por uma única cor saturada que casa com a embalagem do produto. Cenário, adereços, figurino, iluminação e fundo vivem no mesmo universo cromático — o único contraste visual vem do produto em si e do headline em branco. Inspiração direta: OLLY Sleep all-purple, Liquid Death all-silver, Glossier all-pink.

## Psicologia

- **Commitment de cor = patrimônio de marca:** exposição repetida a uma paleta única cria memória visual (ver "distinctive brand assets", Byron Sharp). A marca fica reconhecível pela cor antes do logo.
- **Attention por ruptura cromática:** feed do Instagram é caótico multicor; um frame totalmente drenado em UMA cor saturada quebra o padrão e para o scroll em 0.3s.
- **Aspirational framing:** cena art-directed comunica "premium" sem precisar dizer — o viewer infere orçamento de produção alto → marca desejável.

## Visual DNA

**Paleta (uso exato):**
- **Dominante:** 95% da imagem em UMA cor saturada derivada da embalagem (ex.: lavanda #B8A8E0 para Sleep, verde-lima #CFFF3D para energy, rosa-choque #FF4D8F para beauty)
- **Contraste permitido:** apenas (a) o próprio produto, (b) texto em branco puro #FFFFFF ou preto #0A0A0A — nunca outras cores vibrantes
- **Pele humana:** quando houver modelo, mantém tom natural mas com gel light da cor dominante lavando cena (unified color cast)
- **Sem outras cores saturadas no frame** — zero vermelhos em cena roxa, zero azuis em cena amarela

**Tipografia:**
- Headline: sans-serif ultra-bold, Helvetica Neue Black / Futura Extra Bold / Söhne Breit
- Tamanho: 8-12% da altura da imagem
- Cor: branco #FFFFFF (em fundos médios/escuros) ou preto #0A0A0A (em fundos pastel claros)
- Alinhamento: centro ou top-center, tracking apertado
- Zero shadow, zero gradient, zero outline

**Iluminação:**
- Soft box grande (100cm+) a 45° alto-frontal, gel de cor dominante suavemente aplicado para unificar shadow areas
- Ratio de contraste 3:1 — shadows ainda legíveis, mas com drama
- Specular highlight no produto mantém a embalagem nítida e destacada

**Set design / adereços:**
- Tudo na cor dominante: pedestais geométricos, cortinas, tecidos drapejados, frutas pintadas, escadas cúbicas, esferas acrílicas
- Referência direta: OLLY Sleep — modelo de robe roxo sentada em escada cúbica roxa, fundo roxo, pote roxo na mão
- Texturas variam (matte, velvet, acrylic, paper) mas nunca a cor

**Fundo:**
- Cyclorama infinito na cor dominante, SEM linha de horizonte visível
- Film grain 3% para evitar banding em compressão Meta

## Layout por Aspect Ratio

**4:5 / 1:1 (ig_feed, fb_feed, ig_explore — recomendado):**
1. Centro-inferior: produto em destaque (15-22% da altura), recebendo luz direta
2. Opcional: modelo segurando o produto, figurino 100% na cor dominante, pose relaxada (não forçada)
3. Top 15%: headline max 6 palavras, centralizado, branco
4. Bottom 8%: CTA pequeno + micro-logo (opcional)
5. 70-80% do frame é o universo cromático vazio/adereços — respira, não lota

**9:16 (stories/reels/shorts — override):**
- Stack vertical: headline top (safe zone abaixo de 250px), modelo+produto centro dominante, CTA na base
- Modelo aparece em foto inteira (de pé ou sentada em pedestal cromático)
- Evitar elementos em top/bottom 250px por causa de UI overlay do Meta

**16:9:** NÃO SUPORTADO. Formato wide dilui commitment cromático vertical e enfraquece hierarquia produto-headline. Usar G09 Color-Drenched Aspiration com layout wide se necessário.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
You are a world-class advertising art director and commercial photographer creating a bold, conceptual Monochromatic World advertisement for {BRAND_NAME}. This is a high-budget editorial campaign shoot with full set design, wardrobe styling, and art direction — NOT a generic product shot.

THE CONCEPT: we have built an entire monochromatic universe drenched in saturated {DOMINANT_COLOR_NAME} ({DOMINANT_HEX}). The set, the backdrop, the props, {MODEL_WARDROBE_CLAUSE}, the lighting gel — everything exists in this single {DOMINANT_COLOR_NAME} world. The ONLY visual contrast in the entire frame comes from (a) the product packaging itself, and (b) the white headline text. No other bright colors are allowed to intrude.

COMPOSITION ({ASPECT_RATIO}):
- Seamless {DOMINANT_COLOR_NAME} cyclorama backdrop, no visible horizon line, smooth gradient from slightly darker {DOMINANT_COLOR_NAME} at edges to slightly lighter {DOMINANT_COLOR_NAME} at center
- Center-lower third: {HERO_SCENE}
- {MODEL_CLAUSE}
- Geometric set pieces in the same saturated {DOMINANT_COLOR_NAME}: {SET_PROPS} (matte finish, varied textures but identical hue)
- Top 15% of frame: headline "{HEADLINE}" in large bold white sans-serif (Helvetica Neue Black / Futura Bold style), centered, 10% of image height, tracking tight, zero shadow, pure flat {TEXT_PRIMARY} — this is the FIRST thing the eye lands on after the color
- Bottom 8%: small CTA text "{CTA_TEXT}" in white, 3% image height, centered

LIGHTING:
- Large soft box 45-degree high-front at 5600K, gelled with subtle {DOMINANT_COLOR_NAME} wash to unify all shadow areas into the color world
- 3:1 key-to-fill ratio — dramatic but legible shadows
- Specular highlight on product packaging to keep it sharp and differentiated from the colored set

COLOR DISCIPLINE (non-negotiable):
- 95% of the frame is saturated {DOMINANT_COLOR_NAME}
- The only exceptions are the product's original packaging colors and the white headline / CTA text
- Human skin (if model present) retains natural tone but is subtly color-cast by the gel — unified look
- ZERO other bright colors. No red, no blue, no green intrusions unless the product itself contains them
- Subtle 3% film grain on backdrop to prevent compression banding

HYPERREAL TEXTURES:
- Visible weave on fabric drapes, matte powder finish on geometric set pieces, fingertip skin pores on model hands if visible, crisp label typography on product, tiny condensation beads if product is refrigerated

ANTI-GENERIC DIRECTIVE:
This should NOT look like a generic lifestyle photo or a product-on-table shot. It should look like a bold OLLY / Glossier / Liquid Death campaign — the kind of image that a creative director at a top DTC agency would approve, the kind that makes someone stop scrolling, screenshot it, and send it to a friend. Text must be crisp, perfectly legible, spelled correctly in {LANGUAGE}.

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout respecting Meta safe zones:
- Avoid top 250px (profile/header overlay) and bottom 250px (CTA swipe bar)
- Headline (15-22% from top): "{HEADLINE}" centered white bold, same typography spec
- Center dominant (25-75% vertical): model full-body or 3/4 body holding product, wardrobe 100% in {DOMINANT_COLOR_NAME}, seated on or beside geometric {DOMINANT_COLOR_NAME} pedestal
- Product highlighted in model's hands or beside them on pedestal
- Bottom (80-88%): CTA in white
- Everything else (color discipline, lighting, textures, anti-generic directive) identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil DOURAVITA CREATINA label, 300g, screw-top lid"` |
| `DOMINANT_COLOR_NAME` | sim | — | `"warm golden vanilla"` / `"deep lavender purple"` / `"saturated coral pink"` |
| `DOMINANT_HEX` | sim | — | `"#F5DEB3"` / `"#6B3FA0"` / `"#FF6B8A"` |
| `MODEL_CLAUSE` | sim (ou `"no model, product hero only"`) | — | `"A woman in her early 30s seated on a cubic {DOMINANT_COLOR_NAME} pedestal, wearing an oversized {DOMINANT_COLOR_NAME} oversized knit sweater and matching trousers, mid-laugh with eyes crinkled naturally, holding the product in both hands at chest level"` |
| `MODEL_WARDROBE_CLAUSE` | sim se modelo | — | `"the model's oversized knit sweater and trousers"` |
| `SET_PROPS` | sim | — | `"cubic pedestals, a draped velvet curtain, a trio of acrylic spheres, a matte-painted ladder"` |
| `HEADLINE` | sim | — | `"SNOOZE BUTTON ON REPEAT"` (max 6 words) |
| `CTA_TEXT` | não | `"SHOP NOW"` | `"COMPRE AGORA"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `TONE` | não | `"aspirational"` | `"aspirational"` / `"playful"` / `"editorial"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (aspiracional pura):**
```
A creatina que vive no mesmo universo que você. 💛

Pureza laboratorial, design premium, efeito comprovado aos 55+.
Uma dose por dia, todos os dias. Simples assim.

Faça parte do universo dourado.
```

**Primary Text — Variação B (identity framing):**
```
Tem gente que toma creatina pra performar.
Tem gente que toma pra ter mais um bom dia amanhã.

Creatina Douravita 300g — pensada pra quem já viveu o suficiente pra saber o que importa.
```

**Primary Text — Variação C (playful/editorial):**
```
Dourada por dentro. Dourada por fora. 💫

Creatina Douravita: pureza de laboratório, elegância de tapete vermelho.
Porque depois dos 55, você merece um suplemento que combina com você.
```

**Título do anúncio (headline):**
- A: `Força Dourada`
- B: `O universo Douravita`
- C: `Creatina pra quem já chegou`

## Variações A/B do Formato

1. **V1 — Sem modelo (Pure Product World):** remova o modelo; o produto aparece solo sobre pedestal central, cercado apenas pelos adereços geométricos. Usar quando o produto já tem "aura" própria (embalagem premium) ou quando a audiência não responde a modelos humanos.
2. **V2 — Color Burst do produto:** o produto quebra a regra de cor única — traz um splash da própria cor do produto sobre o fundo monocromático (ex.: jarro preto sobre fundo todo dourado). Contraste ainda maior.
3. **V3 — POV do produto:** câmera baixa, produto sobre pedestal ocupa 40% da altura, modelo aparece desfocada ao fundo reagindo/olhando pro produto. Muda a hierarquia de atenção.
4. **V4 — Duplo monocromático:** dois produtos da mesma linha lado a lado, cada um em seu universo (ex.: versão AM / versão PM). Bom pra lançamento de SKU.

## Compliance (BR)

- **Saúde/Suplementos (ANVISA):** não pode prometer resultado visual no headline ("emagrece", "cura") — mantenha aspiracional abstrato ("força", "energia", "rotina"). ✓ Este formato naturalmente evita claims por usar headlines curtos identitários.
- **Meta Ads:** formato raramente reprovado — visual "aspirational" é bem rankeado pelo algoritmo Meta. Se usar modelo, garantir diversidade e não usar imagens que sugiram "before/after" corporal.
- **Public 55+ (Douravita):** preferir modelos 50+ reais, cabelos grisalhos visíveis, linhas de expressão preservadas. Evitar modelos 20-30 (disconnection com ICP).

## Export Specs

- Formato: PNG (preservação de cor saturada sem banding) ou JPG 92%
- Color space: sRGB (não use P3 — Meta converte e a cor shifta)
- Peso máx: 1.2 MB
- DPI: 72
- Nome do arquivo: `G01-{produto-slug}-{cor-dominante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem pode errar estes elementos — adicione em overlay via Figma:
- Logo da marca em miniatura (rodapé, em branco, 2% da altura)
- URL ou @handle (se for para paid social sem landing page)
- Disclaimer legal em fonte pequena (se suplemento: "Este produto não é um medicamento")
- Ajuste fino de saturação no Photoshop para garantir que a cor dominante bate com o Pantone da marca (tolerância ±5 em sat)

## Erros Comuns

1. **Cor dominante não bate com o produto:** o poder do formato é identificação marca-cor. Se o pote é preto-com-dourado e você drena a cena em verde, não funciona. Use a cor PRIMÁRIA da embalagem.
2. **Contaminação cromática:** um vaso de plantas verde no fundo "porque ficou bonito" — quebra tudo. Se não está na cor dominante, sai do frame.
3. **Modelo com expressão travada (stock photo face):** a emoção precisa ser genuína (mid-laugh, soft smile, eyes crinkled). Pose de catálogo destrói o impacto aspiracional.
4. **Headline longo:** mais de 6 palavras e o frame vira outdoor de estrada. Max 6, idealmente 3-4.
5. **Produto pequeno/perdido:** ele é o único contraste — se mede menos de 12% da altura, o olho não ancora nele.
