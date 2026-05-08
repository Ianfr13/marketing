---
id: C54
template_version: 2.0
name: Story Arc / Narrative Sequence
category: Educação & Info Product
subcategory: Narrativa & Storytelling
industry: multi
ad_type: carousel
angles:
- storytelling
- emotional
- engajamento
- brand-building
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 4
text_heavy: true
generation_steps: 1
best_for:
- brand-awareness
- engajamento
- emotional-connection
- founder-story
avoid_for:
- bofu-aggressive
- premium-luxo-transacional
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
    reason: Explore renderiza apenas slide 1 — arc perde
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
  BG_PRIMARY: '#F5F1E8'
  BG_PRIMARY_2: '#1A1A2E'
  BG_SECONDARY: '#C65D3A'
  BG_SECONDARY_2: '#F5F1E8'
  BG_SECONDARY_3: '#0A0A0A'
---

# Story Arc / Narrative Sequence

Carrossel em arco narrativo clássico: setup → conflito → virada → resolução → moral → CTA. Funciona como minidocumentário de 7 slides — constrói marca, conecta emocionalmente e é o formato com maior tempo-médio-em-post do IG.

## Psicologia

- **Arco aristotélico:** cérebro é viciado em narrativa 3-atos — setup+conflito+resolução retém até o fim mesmo em anúncio.
- **Transportation theory:** quando imerso numa história, o consumidor reduz ceticismo em ~40% e aceita claims que rejeitaria no formato direto.

## Visual DNA

**Paleta (uso exato):**
- Fundo: creme editorial #F5F1E8 ou off-white #FAFAFA
- Texto principal: navy escuro #1A1A2E
- Accent narrativo: terra cotta #C65D3A ou verde musgo #4A6741
- Tarja de slide: preto #0A0A0A (cap 1/2/3)
- CTA: preto sólido com texto branco

**Tipografia:**
- Capítulo/Ato: Playfair Display Black serif, 60pt caixa alta com letter-spacing -2%
- Headline: Montserrat ExtraBold, 44pt
- Corpo narrativo: Lora Regular ou Inter Regular, 24pt line-height 1.5
- Pull quote: Playfair Italic, 38pt

**Iluminação das imagens:** cinematográfica, golden-hour ou sunset, key light a 30° com fill quente. Estética editorial tipo "documentário The Atlantic" — nunca comercial.

**Fundo:** creme sólido com 4% noise + textura sutil de papel (opcional overlay). Slide de clímax pode usar fundo preto para contraste.

## Sequência de Slides

- **Slide 1 — Setup (Ato 1):** headline gancho ("antes de ter uma marca, eu tinha um problema"), foto de contexto, tag "CAP 1 DE 6".
- **Slide 2 — Incidente provocador:** o evento que quebrou o normal ("aos 54 anos o medico me disse...").
- **Slide 3 — Conflito (Ato 2):** tentativas falhas, obstáculos ("tentei 7 suplementos em 2 anos").
- **Slide 4 — Virada:** o insight ou descoberta ("descobri que a dose certa era diferente").
- **Slide 5 — Resolução (Ato 3):** resultado da jornada ("6 meses depois voltei a ter energia pra viver").
- **Slide 6 — Moral/Tese:** lição universalizada, transição pra marca ("foi por isso que criamos a Douravita").
- **Slide 7 — CTA:** convite para o leitor entrar na história dele.

Total recomendado: 6-8 slides.

## Layout por Aspect Ratio

**1:1 (1080x1080):**
- Slide 1: imagem top (60%), tag "CAP 1" navy top-left, headline bottom (40%) em navy bold.
- Slides 2-5: layout alternado — foto-direita-texto-esquerda, foto-esquerda-texto-direita (ritmo visual).
- Slide 6: só texto, fundo preto, tipografia dominante.
- Slide 7: CTA centralizado, foto pequena como decoração.

**4:5 (1080x1350 — recomendado):**
- Slide 1: imagem 1080x800 top, bloco de texto creme 550px bottom com tag "CAP 1 DE 6" micro e headline 3-linhas.
- Slides 2-5: imagem 1080x700 meio-topo, texto abaixo 550px — headline navy + 3-4 linhas de body.
- Slide 6: fundo preto #0A0A0A, pull-quote em creme (aspas gigantes em Playfair), atribuição "— [fundador]".
- Slide 7: CTA retangular em navy ou preto, subheadline acima, logo da marca discreto.

**9:16 / 16:9 NÃO SUPORTADO** (carrossel não roda nesses placements).

## Prompt Template Nano Banana Pro

### Base (todos os slides)

```nano-banana-template
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} in a Story Arc Narrative Carousel for {BRAND_NAME}, aspect ratio {ASPECT_RATIO}.

GLOBAL STYLE:
- Editorial documentary aesthetic — The Atlantic / Monocle feel, never commercial
- Background: {BG_PRIMARY} solid with subtle 4% paper-grain texture
- Photography when present: cinematic golden-hour or soft overcast light, 30-degree key with warm fill, shallow depth of field, real candid moments, no stock-photo feel
- Typography: Playfair Display Black for chapter tags, Montserrat ExtraBold for headlines, Lora Regular or Inter Regular for body
- Palette: {BG_PRIMARY_2} for primary text, terracotta {BG_SECONDARY} for accents, {BG_SECONDARY_2} background, {BG_SECONDARY_3} for climax slide
- Flat-color typography, correct spelling mandatory, no text drop-shadows
- Output text in {LANGUAGE}

SLIDE-SPECIFIC COMPOSITION: {SLIDE_COMPOSITION}

LAYER PRIORITY (if model must crop, keep in this order):
1. Contextual photograph
2. Chapter headline
3. Narrative body
4. Chapter tag
5. Page indicator
6. Brand mark

Aspect ratio: {ASPECT_RATIO}
```

### Per-Slide Overrides

**Slide 1 (Setup):**
```
SLIDE_COMPOSITION:
- Top 60%: cinematic photograph of {SETUP_VISUAL}, golden-hour soft light, shallow DOF, documentary feel
- Bottom 40%: cream card
  - Small terracotta tag "CAP 1 DE {TOTAL_CHAPTERS}" in Montserrat Bold uppercase, letterspacing 8%
  - Headline "{SETUP_HEADLINE}" in navy Playfair Black, max 3 lines, mixed case with elegant large first letter
  - Bottom-right corner of cream card: arrow "→" in terracotta
```

**Slides 2 through N-2 (Middle chapters):**
```
SLIDE_COMPOSITION:
- Alternating layout by slide parity — even slides: photograph left 50%, text right 50%; odd slides: photograph right 50%, text left 50%
- Photograph of {CHAPTER_VISUAL}, consistent cinematic light
- Text side: chapter tag "CAP {CHAPTER_NUMBER}" micro at top, headline "{CHAPTER_HEADLINE}" in navy ExtraBold uppercase (2 lines max), body "{CHAPTER_BODY}" in Lora Regular navy (4-5 lines max)
- Page indicator bottom center: dots with current chapter highlighted in terracotta
```

**Slide N-1 (Climax/Moral):**
```
SLIDE_COMPOSITION:
- Background switches to black #0A0A0A with subtle grain
- Center: giant opening quote glyph in cream Playfair Italic top-left
- Main text: moral/thesis "{CLIMAX_QUOTE}" in cream Playfair Italic, max 5 lines, centered
- Below quote: attribution "— {FOUNDER_NAME}, {FOUNDER_ROLE}" in terracotta Montserrat Bold uppercase, letterspacing 8%
```

**Slide N (CTA):**
```
SLIDE_COMPOSITION:
- Background back to cream
- Top 20%: headline "{CTA_HEADLINE}" in navy Playfair Black (invitation, not imperative, example "E se a sua historia começasse hoje?")
- Center 20-65%: soft editorial photograph of {CTA_VISUAL} — product or founder looking off-frame, contemplative
- Bottom 25%: navy rectangular CTA button full-width with cream uppercase text "{CTA_TEXT}"
- Bottom micro: brand wordmark {BRAND_NAME} in navy
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"DOURAVITA"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"documentary"` |
| `TONE` | sim | `"emocional"` | `"emocional"` / `"reflexivo"` / `"documental"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TOTAL_CHAPTERS` | sim | `6` | `5`, `6`, `7` |
| `SETUP_HEADLINE` | sim | — | `"antes da Douravita eu tinha 54 anos e um diagnostico"` |
| `SETUP_VISUAL` | sim | — | `"homem 54 anos sentado cozinha caseira luz golden-hour olhando pela janela"` |
| `CHAPTER_HEADLINE` | sim (por slide) | — | `"O medico disse que eu perdi 12% da massa muscular"` |
| `CHAPTER_BODY` | sim (por slide) | — | `"sai do consultorio achando que era pra vida toda"` |
| `CHAPTER_VISUAL` | sim (por slide) | — | `"exame de bioimpedancia sobre mesa de consultorio"` |
| `CLIMAX_QUOTE` | sim | — | `"descobri que massa muscular nao era sobre treinar pesado — era sobre dar pro corpo o que ele precisa"` |
| `FOUNDER_NAME` | sim | — | `"Ian Francio"` |
| `FOUNDER_ROLE` | sim | — | `"fundador Douravita"` |
| `CTA_HEADLINE` | sim | — | `"e se a sua historia comecasse hoje?"` |
| `CTA_VISUAL` | sim | — | `"pote preto de creatina Douravita sobre mesa de madeira com cafe"` |
| `CTA_TEXT` | sim | `"COMECAR"` | `"QUERO CONHECER"` / `"LER A HISTORIA COMPLETA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (founder direct):**
```
Eu tinha 54 anos quando o medico me disse que eu ja tinha perdido 12% da minha massa muscular. 

Achei que era o comeco do fim.

Fui descobrir que era o comeco da Douravita. Deslize pra ver a historia completa.
```

**Primary Text — Variação B (teaser filosofico):**
```
Toda marca comeca com um problema.

A nossa comecou com um diagnostico aos 54. E uma duvida: sera que depois dessa idade ainda da pra voltar?

6 slides. A resposta completa.
```

**Primary Text — Variação C (reflexivo):**
```
As vezes a gente precisa ouvir uma ma noticia pra recomecar.

Essa e a historia de como eu recomecei — e por que criei a Douravita. Deslize.
```

**Título do anúncio (headline):**
- A: `A historia por tras da Douravita`
- B: `Aos 54 ele recebeu um diagnostico`
- C: `Por que eu criei a Douravita`

## Variações A/B do Formato

1. **V1 — P&B até clímax:** slides 1-5 em preto e branco, slide 6 (clímax) e slide 7 (CTA) em cor. Percebido como cinematográfico.
2. **V2 — Newspaper editorial:** fundo creme, fonte Times ou Georgia, layout de coluna de jornal, fotos em halftone. Estética "reportagem especial".
3. **V3 — Minimalist only-text:** zero fotos, cada slide é só tipografia gigante sobre cor sólida diferente por capítulo. Mais ousado, bom para founder com voz forte.

## Compliance (BR)

- **CDC + CONAR:** história precisa ser verídica. Se "fundador" é persona construída, precisa de disclosure ou pode gerar problemas com PROCON.
- **Meta Ads:** founder stories têm aprovação estável; se mencionar saúde, evitar claims terapêuticos na narrativa.
- **ANVISA (suplementos):** não narrar que "o suplemento curou" — sempre contextualizar como parte de mudança de estilo de vida.

## Export Specs

- Formato: JPG 90% para slides com foto (<1MB), PNG para slides só-texto
- Color space: sRGB
- Peso máx por slide: 1 MB
- Nome do arquivo: `C54-{marca-slug}-slide-{NN}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

- Paginação "01/06" inferior (Canva)
- Logo da marca discreto no rodapé
- Seta de swipe "→"
- QR code ou link in bio no CTA
- Selos regulatórios quando relevante
- Assinatura manuscrita do fundador (se for estilo da marca)

## Erros Comuns

1. **Pular o conflito:** setup → resolução sem conflito não é arco, é folheto. O slide 3-4 precisa ter fricção real ("tentei, falhei, tentei de novo").
2. **Clímax sem frase memorável:** o slide penúltimo precisa ser screenshot-worthy — uma tese que o leitor salvaria ou compartilharia sozinha.
3. **CTA imperativo demais:** após arco emocional, "COMPRE AGORA" quebra o tom. Usar "conhecer", "ler mais", "começar a sua história".
