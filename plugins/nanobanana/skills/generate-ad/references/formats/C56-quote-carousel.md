---
id: C56
template_version: 2.0
name: Quote Carousel
category: Lifestyle & Brand
subcategory: Quote & Inspiracional
industry: multi
ad_type: carousel
angles:
- inspiracional
- brand-building
- save-worthy
- share-worthy
funnel_stages:
- tofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- brand-awareness
- save-rate
- share-rate
- engajamento
avoid_for:
- bofu-aggressive
- conversao-direta
- b2b-tecnico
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
    reason: Carrossel não roda em Stories
  - id: fb_stories
    reason: Carrossel não roda em Stories
  - id: ig_reels_cover
    reason: Reels cover é single-frame
  - id: yt_shorts_cover
    reason: Shorts não suporta multi-card
  - id: ig_explore
    reason: Explore renderiza slide 1 apenas
  - id: fb_marketplace
    reason: Marketplace é single-image
  - id: meta_audience_network
    reason: Audience Network não suporta multi-card
  - id: taboola_feed_thumbnail
    reason: Native é single-frame
  - id: taboola_feed_square
    reason: Native é single-frame
  - id: taboola_midarticle
    reason: Native é single-frame
  - id: yt_masthead
    reason: 16:9 não suporta carrossel
  - id: gdn_medium_rectangle
    reason: Display é single-frame
  - id: fb_right_column
    reason: Low-res desktop, single-image
template_color_defaults:
  BG_PRIMARY: '#0A0A0A'
  BG_SECONDARY: '#F5F1E8'
  TEXT_PRIMARY: '#FFFFFF'
  TEXT_PRIMARY_2: '#1A1A2E'
  TEXT_PRIMARY_3: '#D4AF37'
  TEXT_PRIMARY_4: '#6B7280'
---

# Quote Carousel

Carrossel onde cada slide é uma citação curta impactante — do fundador, de clientes, ou de autoridades do nicho. Formato altamente compartilhável, ideal para construir autoridade e voz de marca sem vender diretamente.

## Psicologia

- **Identificação tribal:** quotes funcionam como bandeiras — quem compartilha está dizendo "eu penso isso" e arrastando a marca junto.
- **Autoridade emprestada:** ao citar figuras respeitadas (médicos, pesquisadores, atletas), a marca absorve parte da credibilidade deles.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: preto profundo #0A0A0A ou creme editorial #F5F1E8
- Texto da citação: branco #FFFFFF (sobre preto) ou navy #1A1A2E (sobre creme)
- Aspas gigantes: dourado #D4AF37 ou coral #E94560
- Atribuição: cinza grafite #6B7280 ou dourado

**Tipografia:**
- Aspas gigantes "": Playfair Display Black serif, 300-400pt — elemento decorativo dominante
- Citação: Playfair Display Italic 44pt (ou Lora Italic) line-height 1.3
- Nome do autor: Montserrat Bold caixa alta, 22pt letterspacing 8%
- Título/role: Inter Regular, 18pt

**Iluminação (quando retrato aparecer):** retrato estilo editorial preto-e-branco, key light lateral 45°, rim light sutil — estética "New York Times portrait".

**Fundo:** cor sólida com 5% noise + textura de papel sutil. Pode ter vinheta discreta nas bordas para efeito editorial.

## Sequência de Slides

- **Slide 1 — Hook:** título-gancho ("7 frases que mudaram meu jeito de pensar sobre [tema]"), tag "7 QUOTES", seta.
- **Slide 2-7 — Cada quote:** aspas gigantes, citação curta (max 20 palavras), atribuição limpa.
- **Slide 8 — CTA:** reflexão final + CTA (salvar, seguir, link).

Número ideal: 5-8 slides (1 hook + 4-6 quotes + 1 CTA). Mais de 9 gera dropoff.

## Layout por Aspect Ratio

**1:1 (1080x1080):**
- Slide hook: headline center, tag top, seta bottom.
- Slides quote: aspas dourado top-left gigantes (40% slide), citação centralizada (5 linhas max), atribuição bottom-right.
- Slide CTA: quote final do fundador ou da marca + CTA rect.

**4:5 (1080x1350 — recomendado):**
- Slide hook: tag "7 QUOTES" top-center (pill), headline centralizado (4 linhas), line micro "para salvar" abaixo, seta bottom-right.
- Slides quote: aspas dourado gigantes top-left (ocupam 30% slide), citação centro (6 linhas max em 44pt), divider line gold 120px, atribuição two-line (nome em uppercase bold + role em regular) bottom-left, paginação bottom-right "3 DE 7".
- Slide CTA: quote do fundador + logo + CTA retangular + "siga pra mais" linha.

**9:16 / 16:9 NÃO SUPORTADO** (carrossel não roda nesses placements).

## Prompt Template Nano Banana Pro

### Base (todos os slides)

```nano-banana-template
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} in a Quote Carousel about "{TOPIC}", aspect ratio {ASPECT_RATIO}.

GLOBAL STYLE:
- Editorial book-design aesthetic — feels like a published anthology, not an ad
- Background: {BG_PRIMARY} with 5% subtle film grain and soft vignette, OR {BG_SECONDARY} with paper texture
- Typography: Playfair Display Black for oversized quote marks, Playfair Display Italic for the quote text, Montserrat Bold uppercase for attribution
- Palette: {TEXT_PRIMARY} quote text on black, or {TEXT_PRIMARY_2} on cream, {TEXT_PRIMARY_3} for quote marks and dividers, graphite {TEXT_PRIMARY_4} for role/title
- Flat-color typography, correct spelling mandatory, no drop shadows on text
- Output text in {LANGUAGE}

SLIDE-SPECIFIC COMPOSITION: {SLIDE_COMPOSITION}

LAYER PRIORITY (if model must crop, keep in this order):
1. Quote text
2. Oversized opening quotation mark
3. Attribution (name)
4. Attribution (role/context)
5. Divider line
6. Page indicator

Aspect ratio: {ASPECT_RATIO}
```

### Per-Slide Overrides

**Slide 1 (Hook):**
```
SLIDE_COMPOSITION:
- Background: black #0A0A0A with grain
- Top 15%: gold pill tag "{TOTAL_QUOTES} CITACOES" in black bold uppercase
- Center 25-70%: headline "{HOOK_HEADLINE}" in white Playfair Italic, max 4 lines, large mixed case
- Below headline: teaser "{HOOK_TEASER}" in gold Montserrat Bold uppercase, letterspacing 10%
- Bottom-right: gold arrow "→" with label "deslize"
```

**Mid slides (Quote slides):**
```
SLIDE_COMPOSITION:
- Background: solid deep black #0A0A0A with subtle grain, optional soft vignette
- Top-left: oversized gold opening quote glyph "ldquo" in Playfair Display Black, occupying 30% of slide width
- Center: the quote "{QUOTE_TEXT}" in white Playfair Display Italic, 44pt, line-height 1.3, max 6 lines, centered
- Below quote: gold horizontal divider line 120px wide
- Below divider: author name "{QUOTE_AUTHOR}" in white Montserrat Bold uppercase, letterspacing 10%
- Below name: role "{QUOTE_ROLE}" in graphite Inter Regular italic, example "pesquisador USP"
- Bottom-right: small page indicator "{QUOTE_NUMBER} DE {TOTAL_QUOTES}" in graphite
```

**Slide N (CTA):**
```
SLIDE_COMPOSITION:
- Background: cream #F5F1E8 with paper grain
- Top 25%: gold oversized quote mark
- Center 25-65%: closing quote "{CLOSING_QUOTE}" in navy Playfair Italic, 5 lines max
- Below: attribution "{CLOSING_AUTHOR}, {BRAND_NAME}" in navy Montserrat Bold uppercase
- Bottom 15-25%: navy rectangular CTA button with cream uppercase text "{CTA_TEXT}"
- Bottom micro: brand wordmark "{BRAND_NAME}" in navy small
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"DOURAVITA"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` |
| `TONE` | sim | `"inspiracional"` | `"inspiracional"` / `"autoritativo"` / `"filosofico"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TOPIC` | sim | — | `"longevidade depois dos 55"` |
| `TOTAL_QUOTES` | sim | `6` | `5`, `6`, `7` |
| `HOOK_HEADLINE` | sim | — | `"6 frases que mudam como voce pensa sobre envelhecer"` |
| `HOOK_TEASER` | sim | — | `"SALVE PRA RELER DEPOIS"` |
| `QUOTE_TEXT` | sim (por slide) | — | `"depois dos 55, massa muscular vale mais que dinheiro guardado"` |
| `QUOTE_AUTHOR` | sim (por slide) | — | `"DR PETER ATTIA"` |
| `QUOTE_ROLE` | sim (por slide) | — | `"medico longevidade, autor Outlive"` |
| `CLOSING_QUOTE` | sim | — | `"nao da pra comprar o corpo de 40 anos — mas da pra parar de perder o de hoje"` |
| `CLOSING_AUTHOR` | sim | — | `"IAN FRANCIO"` |
| `CTA_TEXT` | sim | `"CONHECER A DOURAVITA"` | `"SIGA PRA MAIS"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (reflexiva):**
```
6 frases sobre envelhecer que ninguem ensina na consulta medica de 10 minutos.

Salve pra reler depois dos 55. Ou antes — se voce quiser chegar la ainda com musculo.
```

**Primary Text — Variação B (autoridade):**
```
Compilei as frases que ouvi dos 5 maiores pesquisadores de longevidade do mundo.

O #3 e um estudo. Nao uma opiniao.

Deslize.
```

**Primary Text — Variação C (curto):**
```
Sarcopenia nao e "idade". E falta de informacao.

6 citacoes que vao mudar sua cabeca sobre envelhecer. Salve.
```

**Título do anúncio (headline):**
- A: `6 frases sobre longevidade`
- B: `O que ninguem te fala aos 55`
- C: `Salve: citacoes de longevidade`

## Variações A/B do Formato

1. **V1 — Retratos preto-e-branco:** cada slide tem retrato editorial do autor preto-e-branco ao fundo (70% opacidade), citação sobreposta em branco.
2. **V2 — Creme editorial:** inverta paleta — fundo creme, aspas vinho, tipografia navy. Estética mais acadêmica/livro.
3. **V3 — Kinfolk minimalist:** fundo off-white puro, sem aspas decorativas, só citação em Playfair Italic grande centralizada, atribuição micro. Máxima elegância.

## Compliance (BR)

- **CDC + Direito Autoral:** citações precisam ser atribuídas corretamente. Se citar autor vivo famoso, verificar se a frase é efetivamente dele (muito "quote falso" circula).
- **Meta Ads:** formato tem aprovação estável; se uma quote mencionar saúde/cura, aplicam restrições de saúde.
- **ANVISA:** se citar pesquisador com claim específico, a citação precisa ser fiel ao artigo original (não transformar recomendação em terapêutica).

## Export Specs

- Formato: PNG por slide (texto puro) ou JPG 95% se houver retratos
- Color space: sRGB
- Peso máx por slide: 1 MB
- Nome do arquivo: `C56-{topico-slug}-slide-{NN}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Fonte/referência da citação em letra micro (12pt) — mandatório se for claim científico
- Logo discreto rodapé
- Paginação "01/07"
- Ícone bookmark "SALVE"
- QR code / link

## Erros Comuns

1. **Quote longa demais:** acima de 20 palavras perde impacto. Cortar para ficar screenshot-able em 2s.
2. **Atribuição vaga:** "anônimo" ou "diz o povo" reduz autoridade. Sempre nome + credencial verificável.
3. **Quote genérica:** "acredite em você" não diferencia ninguém. Citações precisam ter borda, ângulo, dedo-na-ferida específica do nicho.
