---
id: G14
template_version: 2.0
name: Authority Play
category: E-Commerce & DTC
subcategory: Trust & Credibility
industry: multi
ad_type: dtc-creative
angles:
- trust-authority
- brand-building
- founder-story
- credentials
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
complexity: 4
text_heavy: true
generation_steps: 1
best_for:
- trust-building
- nova-marca
- objecao-de-autoridade
- category-leader
avoid_for:
- flash-sale
- urgencia-pura
- comedic-brands
event_tags:
- launch
- pr-moment
- retail-expansion
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: editorial
  '4:5':
    pixels: 1080x1350
    layout: editorial
    recommended: true
  '9:16':
    pixels: 1080x1920
    layout: portrait-stack
  '16:9':
    pixels: 1200x628
    layout: wide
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
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_feed_thumbnail
    name: Taboola Feed Thumb
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_midarticle
    name: Taboola Mid-Article
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1920x1080
  - id: gdn_billboard
    name: GDN Billboard
    aspect: '97:25'
    pixels: 970x250
  unsupported:
  - id: ig_reels_cover
    reason: 9:16 — formato editorial perde densidade de credenciais
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para foto fundador + badges
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop — foto de autoridade fica borrada
template_color_defaults:
  BG_PRIMARY: '#F3EFE8'
  BADGE_BG: '#1A1A1A'
  BADGE_BG_2: '#C9A96E'
  ACCENT: '#C9A96E'
  CTA_TEXT: '#FFFFFF'
---

# Authority Play

Anúncio editorial-documental que estabelece autoridade da marca via foto do fundador (ou especialista), story curto da origem, badges de mídia ("As seen in"), seals de certificação e callouts de retail availability. Usar para novas marcas construindo credibilidade, categorias saturadas onde diferenciação vem por autoridade e audiências frias que nunca ouviram falar do produto.

## Psicologia

- **Autoridade / halo effect:** presença física do fundador ou especialista transfere credibilidade pessoal para o produto — ativa atalho heurístico "pessoa séria = produto sério".
- **Prova institucional:** badges de mídia reconhecida e certificações funcionam como "terceiros confiáveis endossaram", removendo peso da decisão individual.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white editorial (#F3EFE8) ou preto sóbrio (#0F0F0F) — escolha por brand
- Foto fundador: colorida natural, alta dinâmica, desaturada levemente
- Texto: carvão (#1A1A1A) sobre claro / bege creme (#E6DFD2) sobre preto
- Brand accent: usar cor oficial do produto (ex: Douravita dourado #C9A96E) em detalhes finos
- Badges "As seen in": grayscale dos logos originais de mídia (NYT, Forbes, Folha) — nunca colorizar

**Tipografia:**
- Headline: serif editorial de peso alto (Canela Bold, GT Sectra, Tiempos Headline) — OU sans-serif geométrica editorial (Neue Haas Grotesk Bold)
- Founder quote: serif regular humanista (Lora, Source Serif)
- Credenciais/body: Inter Regular
- "AS SEEN IN": tracking 150+, caixa alta, Inter SemiBold pequeno

**Iluminação da foto do fundador:** retrato editorial estilo revista — key light suave a 45° vindo do lado, fill light de rebote, rim light sutil no cabelo/ombro. Profundidade de campo rasa (f/2.8), background levemente desfocado. Sensação "Monocle magazine", não "LinkedIn corporativo".

**Fundo:** textura papel jornalístico com 3% grain. Se usar preto, gradient radial muito sutil do centro.

**Saturação:** cores da foto levemente dessaturadas (-10%) para sensação editorial. Brand accent em pequenas doses (fios, divisores, início de parágrafo).

## Layout por Aspect Ratio

**1:1 / 4:5 (editorial — foto à esquerda, texto à direita):**
1. Esquerda 45%: retrato grande do fundador/especialista (ou produto sendo segurado por mãos de artesão), crop vertical
2. Direita 55%: stack vertical:
   - Top: small caps "FUNDADOR · DOURAVITA" ou "{CREDENTIAL_TAG}"
   - Headline serif 2-3 linhas: quote ou missão da marca
   - Body 3-4 linhas: story ou credenciais
   - Nome + título: "{FOUNDER_NAME}, {FOUNDER_TITLE}"
3. Base 15-20%: faixa "AS SEEN IN" com 3-5 logos de mídia em grayscale, alinhados horizontalmente
4. Canto inferior direito: badge circular "DISPONÍVEL EM" ou "NOW AT {RETAILER}" / "CRN CERTIFIED" / "ANVISA xxx"
5. CTA discreto no rodapé: link sublinhado ou botão outline preto

**9:16 (portrait-stack):**
- Safe zones: top 250px / bottom 250px
- Top 35%: foto fundador full-width crop
- 35-50%: Small caps credential tag + Headline serif centralizada
- 50-70%: Body + nome
- 70-82%: "AS SEEN IN" horizontal strip
- 82-92%: Badge certificação + CTA outline

**16:9 (wide — Taboola, YouTube Masthead, GDN Billboard):**
- SUPORTADO. Layout landscape:
- Esquerda 40%: foto fundador, crop quadrado
- Centro 40%: Headline serif + body curto (2 linhas)
- Direita 20%: coluna vertical com badges "AS SEEN IN" empilhados + certificação
- CTA outline na base da coluna central

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium editorial Authority Play ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (editorial magazine layout, split left-right):
- Background: warm off-white paper texture {BG_PRIMARY} with subtle 3% film grain, Monocle-magazine editorial feel
- Left 45% of frame: large vertical portrait of {FOUNDER_PERSONA} photographed in editorial style — key light at 45 degrees from left, soft fill light, subtle rim light on shoulder, shallow depth of field, background softly blurred, the subject is {FOUNDER_ACTIVITY} (e.g. holding the product, in their lab, at their workshop), color grading is slightly desaturated editorial, natural skin tones, looking directly at camera or three-quarter angle, confident-but-approachable expression
- Right 55% of frame, vertical text block with generous margins:
  * Top small caps tag "{CREDENTIAL_TAG}" in Inter SemiBold with 150 tracking, dark charcoal {BADGE_BG}
  * A thin horizontal gold rule {BADGE_BG_2} below the tag
  * Main headline "{HEADLINE}" in a bold editorial serif (Canela Bold / GT Sectra style), 2-3 lines, solid flat charcoal, left-aligned
  * Body paragraph 3-4 short lines in Inter Regular explaining the {FOUNDER_STORY} and credentials
  * Attribution line: "{FOUNDER_NAME}, {FOUNDER_TITLE}" in Inter Medium italic, small
- Bottom 15-20% strip across full width:
  * Thin charcoal divider line
  * Small caps label "AS SEEN IN" centered or left-aligned
  * Row of {MEDIA_COUNT} grayscale media logos ({MEDIA_BADGES}) aligned horizontally with equal spacing — all logos are desaturated to pure grayscale, never colorized
- Bottom-right corner: small circular seal or badge "{CERTIFICATION_BADGE}" in charcoal + gold accent, with certifying body name
- Very bottom: minimal outlined CTA "{CTA_TEXT}" in Inter Bold, thin charcoal border, no fill

STYLE:
- Editorial magazine polish, like a feature spread in Monocle, The New York Times Style, or Kinfolk
- All text solid flat colors with correct spelling mandatory, no text gradients
- The only saturated accent is the gold brand rule ({ACCENT}) — everything else is sober
- The founder photo has genuine photographic depth (real lens bokeh, real light) while text is flat typography
- Scroll-stopping through authority and quiet confidence, not aggression
- Feels like journalism, not advertising
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Founder portrait
2. Headline serif
3. Credential tag
4. AS SEEN IN row
5. Certification badge
6. CTA

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with a vertical stacked layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (0-35%): founder portrait full-width, same editorial lighting and color grading
- Middle-upper (35-52%): credential tag + gold rule + headline serif centered
- Middle-lower (52-72%): body paragraph + founder name/title
- Lower (72-84%): AS SEEN IN horizontal strip with grayscale media logos
- Bottom (84-94%): circular certification badge next to outlined CTA button
```

### Override 16:9 (Taboola / YouTube Masthead / GDN Billboard)

```
Replace COMPOSITION with a landscape three-column layout:
- Left 40%: founder portrait cropped to square, same editorial lighting
- Center 40%: credential tag small caps + headline serif (2 lines max) + short body (1 line)
- Right 20%: vertical stack of AS SEEN IN label + 3-4 stacked grayscale media logos + certification badge at bottom
- CTA outline button below the center body copy

Palette, typography, paper texture identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` / `"heritage"` |
| `FOUNDER_NAME` | sim | — | `"Dr. Ian Francio"` |
| `FOUNDER_TITLE` | sim | — | `"Fundador Douravita, Farmacêutico"` |
| `FOUNDER_PERSONA` | sim | — | `"Brazilian man 40s, lab coat, confident"` |
| `FOUNDER_ACTIVITY` | sim | — | `"holding the product in a clean laboratory"` |
| `CREDENTIAL_TAG` | sim | — | `"FUNDADOR · DOURAVITA"` |
| `HEADLINE` | sim | — | `"Formulamos a creatina que eu queria tomar aos 60."` |
| `FOUNDER_STORY` | sim | — | `"Após 10 anos de pesquisa, desenvolvi..."` |
| `MEDIA_COUNT` | sim | `"4"` | `"3"` a `"5"` |
| `MEDIA_BADGES` | sim | — | `"Folha de S.Paulo, Estadão, Veja, Exame"` |
| `CERTIFICATION_BADGE` | sim | — | `"ANVISA 6.4567.89"` ou `"Creapure® Certified"` |
| `TONE` | sim | `"editorial-authority"` | `"editorial-authority"` / `"heritage"` / `"clinical"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"CONHECER A HISTÓRIA"` | `"VER NOSSO MANIFESTO"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (story-driven):**
```
"Formulamos a creatina que eu queria tomar aos 60."

Depois de 10 anos pesquisando suplementação para longevidade, o Dr. Ian Francio criou a Douravita para responder uma pergunta simples: o que eu daria para os meus pais?

A resposta virou produto.
```

**Primary Text — Variação B (credenciais-first):**
```
Creapure® certificada. ANVISA registrada. Coberta por Folha, Estadão e Veja Saúde.

A Creatina Douravita não é mais um suplemento — é o resultado de uma década de pesquisa em longevidade para brasileiros 55+.

Leia como o Dr. Ian Francio formulou.
```

**Primary Text — Variação C (manifesto curto):**
```
Toda marca diz que é "premium". Poucas mostram por quê.

Creatina Douravita: matéria-prima Creapure®, fórmula desenvolvida por farmacêutico, testada em mais de 12 mil clientes acima dos 50.

Autoridade não é marketing. É método.
```

**Título do anúncio (headline):**
- A: `A creatina que eu tomaria aos 60`
- B: `Formulada por quem pesquisa longevidade`
- C: `Creapure® — só a Douravita tem`

## Variações A/B do Formato

1. **V1 — Dark Heritage:** fundo preto (#0F0F0F), foto do fundador com alto contraste chiaroscuro, texto bege creme (#E6DFD2), fio dourado como único acento. Sensação de "herança centenária" — ideal para marcas com DNA artesanal/tradicional.
2. **V2 — Lab/Technical:** substitua foto do fundador por still-life do produto em ambiente laboratorial (bancada limpa, pipeta, microscópio desfocado atrás), mantenha badges + certificações. Funciona para produtos onde a ciência é o herói, não a pessoa.
3. **V3 — Press Quote Hero:** remova foto grande do fundador, use um quote gigante de mídia reconhecida como elemento central ("'A creatina mais pura do Brasil' — Veja Saúde") em serif. Foto do fundador vira thumbnail pequeno no rodapé com nome e título. Funciona melhor quando a marca já tem cobertura forte de imprensa.

## Compliance (BR)

- **CDC + propaganda enganosa:** badges "As seen in" só podem ser usados se a cobertura for real e verificável. Guardar PDFs/links das publicações citadas.
- **Meta Ads:** políticas proíbem alegações médicas ou de eficácia não comprovadas mesmo em contexto editorial. Headline do fundador não pode prometer cura/tratamento — foco em missão, pesquisa, filosofia.
- **ANVISA (suplementos Douravita):** número de registro (ANVISA 6.XXXX.XX) pode ser exibido, mas não pode sugerir endosso do órgão. "Creapure®" é marca registrada — só usar se matéria-prima for efetivamente Creapure®.
- **LGPD:** foto do fundador requer autorização de uso de imagem arquivada.

## Export Specs

- Formato: PNG (preferido para preservar detalhes de texto editorial e texturas) ou JPG 92%
- Color space: sRGB
- Peso máx: 1 MB (para 4:5) / 1.5 MB (para 16:9 em Taboola)
- DPI: 72
- Nome do arquivo: `G14-{brand-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logos reais de mídia (substituir placeholders grayscale por SVGs oficiais)
- Selo ANVISA oficial
- Selo Creapure® ou outras certificações com TM correto
- Ícone de seta no CTA
- QR code
- URL / short link
- Assinatura manuscrita digital do fundador (quando aplicável)
- Logo da marca em miniatura no topo

## Erros Comuns

1. **Foto de fundador com cara de stock:** o "CEO sorrindo de braços cruzados em escritório corporativo" mata autoridade. Usar iluminação editorial real, expressão natural, ambiente específico (lab, workshop, campo).
2. **Logos de mídia colorizados:** ao colorir os badges "As seen in", perde-se a estética editorial e parece banner de retail. Manter sempre grayscale.
3. **Headline corporativa genérica:** "Excelência em Saúde" não constrói autoridade. Use quote pessoal do fundador ou missão específica — primeira pessoa sempre ganha de institucional.
