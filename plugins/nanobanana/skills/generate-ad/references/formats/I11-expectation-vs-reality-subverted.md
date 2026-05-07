---
id: I11
template_version: 2.0
name: Expectation vs Reality (Subverted)
category: E-Commerce & DTC
subcategory: Illustrated Scenes
industry: multi
ad_type: illustrated-scene
angles: [social-proof-humor, positive-twist, over-delivery, surprise-delight]
funnel_stages: [mofu, bofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [break-skepticism, quality-storytelling, brand-differentiation, trust-building]
avoid_for: [pure-urgency, liquidation, b2b-enterprise-formal]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: split-horizontal }
  "4:5":  { pixels: "1080x1350", layout: split-horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: split-vertical }
  "16:9": { pixels: "1200x628",  layout: side-by-side, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — split panel parece criativo comercial" }
    - { id: taboola_feed_square,    reason: "Native — ilustração agressiva viola diretriz editorial" }
    - { id: taboola_midarticle,     reason: "Native — formato promocional reconhecível" }
    - { id: yt_masthead,            reason: "16:9 — split vertical quebra em wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — dois painéis ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — ilegível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res — ilustração perde detalhe" }
---

# Expectation vs Reality (Subverted)

Anúncio ilustrado em dois painéis com o twist positivo: "o que você pensa que vai receber" vs "o que você realmente recebe" — porém **ambos os painéis são impressionantes**, com o segundo superando o primeiro. Subverte o meme clássico (geralmente usado para decepção) transformando em prova de over-delivery. Usar para quebrar ceticismo em categorias onde a audiência espera baixa qualidade.

## Psicologia

- **Pattern interrupt por reversal:** o cérebro reconhece o template "expectation vs reality" (preparado para uma piada de decepção) e recebe o oposto — surpresa positiva gera forte encoding emocional.
- **Over-delivery perceptual:** mostrar que a realidade supera a expectativa ativa viés de reciprocidade antes mesmo da compra ("eles se importam mais do que eu esperava").

## Visual DNA

**Paleta (uso exato):**
- Fundo geral: dark premium (#0A0A0A) ou navy profundo (#0D1F2D)
- Painel esquerdo ("expectation"): ilustração em tons mais frios/desaturados (mas não feia), acento azul claro (#6BAED6)
- Painel direito ("reality"): ilustração em tons mais saturados e quentes, acento dourado (#F4B942) ou do brand
- Texto headline: branco puro (#FFFFFF) em bold extreme
- Labels "EXPECTATION" / "REALITY": contrastes — cinza médio (#7C7C7C) vs brand color saturado
- Divisor central: linha fina dourada (#F4B942) ou gradient vertical

**Tipografia:**
- Labels de painel: sans-serif geométrica caixa alta (Druk Wide, Neue Haas Grotesk Black)
- Copy descritivo: Inter Medium
- Headline principal: Montserrat Black ou Druk Condensed

**Iluminação das ilustrações:** estilo ilustrado digital 3D-inspired (pixar-lite / dribbble-clean), luz direcional suave com sombras coloridas. Painel esquerdo luz 30% menos saturada; painel direito luz quente vibrante como spotlight. Ambos com highlights especulares sutis.

**Background:** fundo escuro sólido ou com textura grain sutil + confetti/particle details no painel "reality" para elevar.

**Saturação:** painel esquerdo: -20% sat (ainda atraente); painel direito: +15% sat (rico, dourado, vivo). O contraste cria a narrativa visual do "upgrade".

## Layout por Aspect Ratio

**1:1 / 4:5 (split horizontal — lado a lado):**
1. Divisor vertical central (fina linha dourada ou gap de 20px)
2. Painel esquerdo (50% largura): label "EXPECTATIVA" top, ilustração do produto/cenário como a audiência imagina (ok, mas básico), descrição curta "O que você pensa"
3. Painel direito (50% largura): label "REALIDADE" top em dourado, ilustração mais rica/elaborada do mesmo produto/cenário (over-delivered), descrição "O que você recebe"
4. Top overlay (15%): headline punchy "AMBOS SÃO VERDADE. UM É MELHOR."
5. Base (10-15%): CTA retangular dourado ou outline + nome da marca discreto

**9:16 (split vertical — empilhado):**
- Safe zones: top 250px / bottom 250px
- Top 10%: Headline
- 10-50%: Painel superior "EXPECTATIVA" (full width, 40% altura)
- 50-55%: Divisor horizontal dourado com seta apontando para baixo
- 55-90%: Painel inferior "REALIDADE" (full width, 35% altura)
- 90-100%: CTA

**16:9:** NÃO SUPORTADO. Split em wide achata as ilustrações e mata o contraste narrativo. Redirecionar para I01 (single-panel hero) em placements wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a bold dual-panel illustrated Expectation vs Reality ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, with a subverted positive twist where the Reality panel visibly exceeds the Expectation panel.

COMPOSITION (split horizontal, left and right panels divided by a thin vertical golden line #F4B942):

OVERALL:
- Background: deep dark premium #0A0A0A with subtle 3% grain, overall premium mood
- Top 12% of frame: headline "{HEADLINE}" centered in bold uppercase sans-serif (Druk Condensed / Montserrat Black style), pure white solid flat
- Bottom 10-15%: golden rectangular CTA with dark text "{CTA_TEXT}" centered, plus small brand tag "{BRAND_NAME}" below

LEFT PANEL (EXPECTATION — still attractive but plain):
- Top of panel: label "{EXPECTATION_LABEL}" in medium gray #7C7C7C, small caps, letter spacing wide
- Center: clean illustrated scene depicting {EXPECTATION_CONCEPT}, rendered in 3D-inspired clean illustration style (like Dribbble/Figma isometric), slightly desaturated cool tones (azure blue #6BAED6 accents), soft directional lighting from left, subtle specular highlights, minimal decoration
- Bottom: 1-line description "{EXPECTATION_COPY}" in Inter Medium light gray

RIGHT PANEL (REALITY — visibly elevated, richer):
- Top of panel: label "{REALITY_LABEL}" in saturated gold #F4B942, small caps, letter spacing wide, slightly bolder weight
- Center: richer illustrated scene depicting {REALITY_CONCEPT} — same subject as left panel but with obvious quality upgrades (more detail, premium textures, dynamic composition, warm golden spotlight lighting, specular highlights on premium surfaces, small confetti/sparkle particles floating around the product to signal delight), saturated warm palette, golden accents, luxurious feel
- Bottom: 1-line description "{REALITY_COPY}" in Inter Medium bright white

STYLE:
- Both panels are beautifully illustrated — this is NOT a disappointment meme, it's a positive subversion
- Clean digital 3D-inspired illustration style (like modern Dribbble, Apple illustration, Duolingo premium)
- Clear visual hierarchy: left panel is good, right panel is OBVIOUSLY better through color saturation, detail, and warmth
- All text solid flat colors with correct spelling mandatory
- Scroll-stopping through the surprise of positive over-delivery
- Keep the golden vertical divider crisp and thin
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Both panel illustrations (equal priority)
2. Headline at top
3. REALITY label and copy
4. EXPECTATION label and copy
5. CTA button
6. Brand tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with a split-vertical (stacked) layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (5-15%): Headline "{HEADLINE}" centered, bold uppercase white
- Upper panel (15-50%): EXPECTATION label + desaturated illustration of {EXPECTATION_CONCEPT} + short copy
- Middle divider (48-52%): thin horizontal golden line #F4B942 with a small downward arrow or sparkle icon
- Lower panel (52-88%): REALITY label in gold + richer saturated illustration of {REALITY_CONCEPT} with confetti particles + short copy in white
- Bottom (88-95%): golden CTA button full-width + brand tag

Everything else (palette, illustration style, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"playful"` / `"minimalist"` |
| `HEADLINE` | sim | — | `"AMBOS SÃO VERDADE. UM É MELHOR."` |
| `EXPECTATION_LABEL` | sim | `"EXPECTATIVA"` | `"EXPECTATIVA"` / `"O QUE VOCÊ IMAGINA"` |
| `EXPECTATION_CONCEPT` | sim | — | `"a generic white plastic creatine jar on a kitchen counter"` |
| `EXPECTATION_COPY` | sim | — | `"Potinho de plástico barato."` |
| `REALITY_LABEL` | sim | `"REALIDADE"` | `"REALIDADE"` / `"O QUE VOCÊ RECEBE"` |
| `REALITY_CONCEPT` | sim | — | `"a premium matte-black jar with gold foil label, wrapped in tissue inside a branded box with thank-you note"` |
| `REALITY_CONCEPT_DETAIL` | não | — | `"gold wax seal, handwritten card"` |
| `REALITY_COPY` | sim | — | `"Unboxing premium. Selo dourado. Cartão à mão."` |
| `TONE` | sim | `"playful-premium"` | `"playful-premium"` / `"warm-surprise"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"EXPERIMENTAR AGORA"` | `"PEÇA O SEU"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (twist narrativo):**
```
Você imagina um pote de plástico com rótulo básico.

Mas quando a caixa Douravita chega, tem papel de seda, selo dourado e um cartão escrito à mão.

Porque creatina pra quem tem mais de 55 merece mais que "potinho de suplemento".
```

**Primary Text — Variação B (direto + curioso):**
```
Expectativa vs realidade — só que o plot twist é positivo.

A maioria dos suplementos chega num pote genérico.
A Douravita chega numa experiência.

Dá uma olhada no unboxing de quem já recebeu.
```

**Primary Text — Variação C (over-delivery pitch):**
```
A gente podia cortar custo no unboxing. Ninguém ia ligar.

Mas quem compra Creatina Douravita recebe caixa preta fosca, selo em cera dourada e cartão escrito à mão — porque detalhe também é cuidado.

Experimenta e conta se vale a pena.
```

**Título do anúncio (headline):**
- A: `Ambos são verdade. Um é melhor.`
- B: `Plot twist: a realidade é melhor`
- C: `Suplemento ou experiência?`

## Variações A/B do Formato

1. **V1 — Monochromatic Upgrade:** mantenha painel esquerdo em preto & branco total (só tons de cinza), painel direito em cor saturada do brand. Contraste vira "antes de conhecer a marca" vs "depois". Mais dramático, menos playful.
2. **V2 — 3-Panel Escalation:** em vez de 2 painéis, use 3 — "expectativa / o que outros entregam / o que você recebe". Funciona para posicionamento competitivo direto. Requer layout 9:16 ou carrossel.
3. **V3 — Photo + Illustration Hybrid:** painel esquerdo ilustrado (genérico), painel direito foto real do unboxing/produto. Quebra a expectativa do próprio formato ilustrado — sensação "realidade superou até a ilustração".

## Compliance (BR)

- **CDC / propaganda enganosa:** a promessa visual do painel "realidade" deve corresponder ao que o cliente realmente recebe. Se o unboxing mostrado não for o real, é propaganda enganosa.
- **Meta Ads:** políticas aceitam comparações com "generic" desde que não mencionem marca concorrente. Nunca nomear competidor na expectativa.
- **ANVISA (suplementos Douravita):** ilustrações não podem sugerir transformação corporal ou cura — manter foco em experiência de marca/unboxing, não em efeito do produto.

## Export Specs

- Formato: PNG (preferido para ilustrações com contraste de cor) ou JPG 92%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `I11-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone no CTA
- QR code
- Logo da marca em miniatura no rodapé
- Termos legais em fonte pequena
- URL / short link
- Selos regulatórios (ANVISA)
- Badges de certificação (Creapure®)

## Erros Comuns

1. **Painel "expectativa" feio demais:** se o painel esquerdo parecer propositalmente ruim, a audiência percebe manipulação e rejeita. Manter competente-mas-plano — o contraste vem da elevação, não da degradação.
2. **Diferença sutil demais entre painéis:** se em thumbnail não dá pra ver o upgrade instantaneamente, o twist morre. Saturação, detalhe, luz e confetti precisam marcar DIFERENÇA CLARA.
3. **Copy abstrata:** "A realidade é ainda melhor" não diz nada. Descrição concreta ("selo dourado, cartão à mão") ativa imaginação sensorial e vende.
