---
id: C59
template_version: 2.0
name: FAQ / Q&A Carousel
category: Educação & Info Product
subcategory: Perguntas Frequentes
industry: multi
ad_type: carousel
angles:
- objection-crushing
- educacional
- authority
- conversao
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- objection-handling
- retargeting
- consideration
avoid_for:
- cold-audience
- brand-awareness-pura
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
  BG_PRIMARY: '#FAFAFA'
  TEXT_PRIMARY: '#1A1A2E'
  TEXT_PRIMARY_2: '#E94560'
  TEXT_PRIMARY_3: '#10B981'
---

# FAQ / Q&A Carousel

Carrossel que responde as 5-7 objeções mais comuns de quem ainda não comprou — cada slide é uma pergunta + resposta. Máquina de conversão para BOFU: elimina dúvidas finais e transforma "talvez" em "quero".

## Psicologia

- **Removing friction:** cada objeção respondida = uma barreira mental derrubada. Lista "tudo que segura a compra" em série vence até quem já ia fechar.
- **Autoridade transparente:** marca que responde abertamente sobre preço, prazo, efeito colateral vira percebida como mais honesta — confiança +30-40%.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white #FAFAFA ou bege suave #F5F1E8
- Pergunta (Q): navy deep #1A1A2E em caixa de aspas visual
- Resposta (A): navy regular com accent coral nos destaques
- Accent: coral #E94560 ou verde #10B981 (quando resposta é "sim, funciona")
- Bullet "Q/A": círculos coral para Q, círculos navy para A

**Tipografia:**
- Tag Q/A: Inter Bold, 28pt caixa alta em círculo colorido
- Pergunta: Montserrat ExtraBold, 42pt caixa alta
- Resposta: Inter Regular, 26pt line-height 1.5 (parágrafos de 3-5 linhas)
- Grifo: Inter Bold coral para palavras-chave da resposta

**Iluminação/estética:** flat editorial — mínimo ou zero fotografia. Se houver foto, será do produto small no CTA final.

**Fundo:** cor sólida com 3% noise + textura papel sutil. Estética "página de FAQ premium".

## Sequência de Slides

- **Slide 1 — Hook:** tag "FAQ", headline "7 perguntas que todo mundo faz antes de comprar", seta.
- **Slide 2 — Q1/A1:** pergunta mais comum (ex: "vai dar gás?").
- **Slide 3 — Q2/A2:** segunda mais comum (ex: "preciso ciclar?").
- **Slide 4 — Q3/A3:** terceira.
- **Slide 5 — Q4/A4:** quarta.
- **Slide 6 — Q5/A5:** quinta.
- **Slide 7 — CTA:** "ainda tem dúvida? fale com a gente" + produto + CTA.

Ideal: 5-8 slides. Priorizar as 3-5 objeções que mais bloqueiam venda.

## Layout por Aspect Ratio

**1:1 (1080x1080):**
- Hook: headline center, tag top, seta bottom.
- Q/A slides: Q top (40% altura) em caixa, A bottom (60%) em texto flowing.
- CTA: produto hero + CTA rect.

**4:5 (1080x1350 — recomendado):**
- Hook: tag "FAQ • {TOTAL} PERGUNTAS" top-center pill navy, headline 3 linhas center em Montserrat Black, seta bottom-right, paginação bottom-right "1/{TOTAL}".
- Q/A slides: círculo coral com "Q" top-left, pergunta em Montserrat Black uppercase center-top (25-50%), divider thin line navy, círculo navy com "A" center-left, resposta em Inter Regular (50-85%), bottom-right paginação.
- CTA: small produto hero top, headline "tem mais duvida?" + CTA rect + WhatsApp/link secondary CTA.

**9:16 / 16:9 NÃO SUPORTADO** (carrossel não roda nesses placements).

## Prompt Template Nano Banana Pro

### Base (todos os slides)

```nano-banana-template
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} in an FAQ Carousel for {PRODUCT_NAME}, aspect ratio {ASPECT_RATIO}.

GLOBAL STYLE:
- Editorial FAQ page aesthetic — Medium article / Notion doc feel
- Background: {BG_PRIMARY} with subtle 3% paper grain, no photography except on CTA slide
- Typography: Montserrat ExtraBold for questions (uppercase), Inter Regular for answers (mixed case), Inter Bold for tags
- Palette: {TEXT_PRIMARY} for primary text, {TEXT_PRIMARY_2} for Q circles and highlights, {TEXT_PRIMARY_3} optional for affirmative answers
- Circular badges: 60px circles with single bold letter "Q" (coral background, white letter) or "A" (navy background, white letter)
- Flat-color typography, correct spelling mandatory, no text drop-shadows
- Output text in {LANGUAGE}

SLIDE-SPECIFIC COMPOSITION: {SLIDE_COMPOSITION}

LAYER PRIORITY (if model must crop, keep in this order):
1. Question headline
2. Answer body
3. Q/A badges
4. Page indicator
5. Tag label
6. Brand mark

Aspect ratio: {ASPECT_RATIO}
```

### Per-Slide Overrides

**Slide 1 (Hook):**
```
SLIDE_COMPOSITION:
- Background: off-white #FAFAFA
- Top-center: coral pill "FAQ • {TOTAL_QUESTIONS} PERGUNTAS" in white bold uppercase
- Center 20-75%: headline "{HOOK_HEADLINE}" in navy Montserrat Black uppercase, max 4 lines, example "AS 7 PERGUNTAS QUE TODO MUNDO FAZ ANTES DE COMPRAR CREATINA"
- Below headline: line "{HOOK_SUBTEXT}" in graphite Inter Regular italic
- Bottom-right: coral arrow "→" with "deslize"
```

**Q/A slides:**
```
SLIDE_COMPOSITION:
- Background: off-white
- Top-left: small coral pill "PERGUNTA {QUESTION_NUMBER} DE {TOTAL_QUESTIONS}" in white bold uppercase
- 15-40% area: coral circle badge "Q" at top-left of block, followed by question "{QUESTION_TEXT}" in navy Montserrat ExtraBold uppercase, max 3 lines
- Thin 2px navy horizontal divider line centered between Q and A
- 45-85% area: navy circle badge "A" at top-left of answer block, followed by answer "{ANSWER_TEXT}" in navy Inter Regular, max 5-6 lines, with key phrases in Inter Bold coral
- Bottom-right: page indicator "{QUESTION_NUMBER}/{TOTAL_QUESTIONS}" in graphite
```

**CTA slide:**
```
SLIDE_COMPOSITION:
- Background: off-white with soft grain
- Top 10-30%: headline "{CTA_HEADLINE}" in navy Montserrat ExtraBold uppercase, example "AINDA TEM DUVIDA?"
- Center 30-60%: small product hero photograph of {PRODUCT_HERO_VISUAL} with clean studio lighting, 45-degree key
- 60-75%: coral rectangular primary CTA button full-width with white uppercase text "{CTA_TEXT}"
- 75-90%: secondary text "ou fale com a gente no WhatsApp" in navy with small WhatsApp-style icon placeholder
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"DOURAVITA"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"pote preto fosco Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` |
| `TONE` | sim | `"honesto"` | `"honesto"` / `"amigavel"` / `"tecnico"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TOTAL_QUESTIONS` | sim | `5` | `3`, `5`, `7` |
| `HOOK_HEADLINE` | sim | — | `"AS 5 PERGUNTAS QUE TODO MUNDO FAZ ANTES DE COMPRAR CREATINA"` |
| `HOOK_SUBTEXT` | sim | — | `"respondidas sem enrolacao"` |
| `QUESTION_TEXT` | sim (por slide) | — | `"VAI DAR GAS?"` |
| `ANSWER_TEXT` | sim (por slide) | — | `"Nao. Creatina monohidratada de pureza >99% nao causa gases. Gas aparece quando a creatina tem impurezas mal filtradas."` |
| `CTA_HEADLINE` | sim | — | `"AINDA TEM DUVIDA?"` |
| `CTA_TEXT` | sim | `"COMPRAR AGORA"` | `"QUERO A MINHA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (honesto):**
```
Toda semana a gente recebe as mesmas 5 perguntas no direct sobre creatina.

Entao montei o carrossel. 5 respostas sem enrolacao — com estudo, nao com opiniao.

Deslize.
```

**Primary Text — Variação B (objection-crushing):**
```
"Vai dar gas?" "Faz mal pro rim?" "Preciso ciclar?"

5 objecoes. 5 respostas baseadas em ciencia. 90 segundos de leitura.

Depois disso, nao tem mais desculpa.
```

**Primary Text — Variação C (convite):**
```
Antes de comprar creatina, le essas 5 perguntas.

Se depois ainda tiver duvida, manda no direct que a gente responde.
```

**Título do anúncio (headline):**
- A: `5 perguntas sobre creatina respondidas`
- B: `O FAQ que seu medico nao deu`
- C: `Antes de comprar, le isso`

## Variações A/B do Formato

1. **V1 — Dark mode:** fundo preto #0A0A0A, texto branco, coral para Q, verde para A. Visual tech/app-like.
2. **V2 — Chat interface:** cada Q/A aparece como bubble de conversa estilo WhatsApp. Q em bubble cinza esquerda, A em bubble verde direita. Super scroll-stopping.
3. **V3 — Magazine editorial:** layout 2-coluna estilo revista (Q na coluna esquerda magra, A na direita larga), tipografia serif.

## Compliance (BR)

- **CDC + CONAR:** respostas sobre saúde precisam ser baseadas em evidência. Citar estudo quando relevante. Evitar "promete", "garante cura".
- **Meta Ads:** FAQ sobre saúde tem aprovação estável se tom é educacional, não promessa. "Faz mal pro rim?" é ok; "Cura sarcopenia?" = reprovação.
- **ANVISA (suplementos):** respostas não podem se transformar em claims não autorizados. Tudo ligado a evidência científica citada.

## Export Specs

- Formato: PNG por slide (texto-heavy)
- Color space: sRGB
- Peso máx por slide: 1 MB
- Nome do arquivo: `C59-{produto-slug}-slide-{NN}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Citação de estudos em micro-fonte (12pt) no rodapé dos slides de resposta
- Ícone WhatsApp no slide CTA
- Logo da marca no rodapé
- Seta "→"
- QR / link
- Selos regulatórios

## Erros Comuns

1. **Perguntas fracas:** se a pergunta não é real objeção ("o produto é bom?"), o formato falha. Fazer levantamento de perguntas reais do SAC/direct.
2. **Resposta vaga:** "é seguro" sem fonte. Resposta precisa ter dado concreto, estudo ou processo verificável.
3. **Faltou a pergunta de preço:** "é caro?" é a objeção mais comum e quase sempre omitida por medo. Enfrentar com honestidade converte mais que evitar.
