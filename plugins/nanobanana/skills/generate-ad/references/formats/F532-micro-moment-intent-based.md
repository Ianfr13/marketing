---
id: F532
template_version: 2.0
name: Micro-Moment / Intent-Based
category: Lead Generation
subcategory: Intent Capture
industry: multi
ad_type: static
angles:
- intent-based
- micro-moment
- contextual
- pergunta-direta
funnel_stages:
- tofu
- mofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- intent-capture
- search-like
- demanda-latente
- question-hooks
avoid_for:
- premium-luxo
- brand-awareness-puro
- bofu-urgente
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
  - id: ig_stories
    name: Instagram Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_reels_cover
    name: Instagram Reels Cover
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
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — UI de busca simulada viola editorial
  - id: taboola_midarticle
    reason: Native — CTA pós-busca não encaixa em content passivo
  - id: yt_masthead
    reason: Formato 16:9 — simulação de SERP otimizada para vertical mobile
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para search bar + resposta
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — UI de busca perde legibilidade
template_color_defaults:
  BG_PRIMARY: '#FFFFFF'
  BG_SECONDARY: '#F3F4F6'
  BORDER: '#E5E7EB'
  BORDER_2: '#0F172A'
  BG_PRIMARY_2: '#22C55E'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
---

# Micro-Moment / Intent-Based

Anúncio estático que captura um micro-momento de intenção — simula a barra de busca do Google com a pergunta que o prospect acabou de digitar ("melhor creatina para quem tem 55 anos?") e apresenta o produto como a resposta. Usar para conectar demanda latente com solução direta.

## Psicologia

- **Reconhecimento contextual:** ver a própria pergunta escrita literalmente ativa "isso é sobre mim" — o cérebro entra em modo "quero saber, quero ir, quero fazer, quero comprar" (framework Google micro-moments).
- **Efeito de conclusão de busca:** apresentar "a resposta" no próprio criativo pula a fricção de pesquisar — atalho cognitivo que reduz abandono.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco puro (#FFFFFF) ou cinza-claro neutro (#F3F4F6) — simula Google
- Search bar: branco com border cinza (#E5E7EB) 2px e shadow suave
- Texto da pergunta (dentro da search bar): navy (#0F172A)
- Accent de produto/resposta: azul Google-like (#4285F4) ou verde (#22C55E)
- CTA: preto sólido (#000000) ou navy

**Tipografia:**
- Search query: Inter Regular ou Roboto Regular 28pt (fonte neutra tipo SERP)
- Headline/Resposta: Inter Bold caixa alta, 36pt
- Subcopy de resposta: Inter Medium 22pt
- CTA: Inter Bold caixa alta, 24pt

**Iluminação:** flat design UI puro — sem fotografia pesada. Search bar com drop shadow sutil, ângulo 90°, blur 16px, preto 8% opacidade. Cartão de "resultado" com shadow ângulo 90°, 20px blur, 10% opacidade.

**Fundo:** branco ou off-white com noise 2%. Opcional: ícone sutil de lupa no canto superior-esquerdo (30% opacidade) para reforçar "estética search engine".

**Ícones:** lupa, cursor de texto "|" piscando, flecha de resultado, thumbs-up (resposta confiável). Linha fina (1px) separando busca de resposta.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10%: small "VOCÊ PESQUISOU" label + ícone lupa
2. Search bar (10-22%): retângulo branco full-width com cursor piscando ao lado do texto da pergunta (aspas simulando digitação em tempo real)
3. Linha divisória fina
4. Headline resposta (25-38%): "A resposta está aqui" em navy bold
5. Cartão de resposta (38-78%): centro — produto hero à esquerda + resposta textual à direita com 3 bullets curtos (tipo featured snippet)
6. CTA (82-92%): full-width preto com texto branco
7. Bottom 8%: microcopy "Baseado em [N] estudos / revisões"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-20%): label "VOCÊ PESQUISOU" + lupa
- 20-30%: search bar com pergunta
- 30-45%: headline resposta
- 45-82%: cartão de resposta vertical (produto em cima + bullets embaixo)
- 82-92%: CTA full-width

**16:9:** NÃO SUPORTADO. Layout de SERP simulada funciona melhor em vertical mobile. Usar F527 ou F532 variante wide se precisar horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Micro-Moment / Search Intent ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: clean {BG_PRIMARY} or very {BG_SECONDARY}, with subtle 2% noise texture
- Top (6-12%): small uppercase label "{SEARCH_LABEL}" in navy Inter Bold 14pt alongside small outlined magnifying glass icon 20px
- Search bar (12-24%): full-width white rounded rectangle with 2px light gray border {BORDER} and soft shadow at 90 degrees 16px blur 8% opacity, containing the search query "{SEARCH_QUERY}" in Inter Regular 28pt {BORDER_2}, with a blinking cursor "|" at the end
- Thin 1px divider line at ~27%
- Headline (28-40%): "{HEADLINE}" in navy Inter Bold uppercase 36pt, max 2 lines, centered
- Answer card (40-80%): white card with 20px rounded corners, soft shadow at 90 degrees 20px blur 10% opacity, containing on the left a photographic shot of {PRODUCT_HERO_VISUAL} with clean studio lighting, and on the right 3 bullet points "{BULLET_1}", "{BULLET_2}", "{BULLET_3}" in Inter Medium 22pt navy with small {BG_PRIMARY_2} checkmarks
- Small "verified" badge or star rating at the bottom of the card
- CTA (82-94%): solid rectangular CTA full-width, {CTA_BG} with white bold uppercase text "{CTA_TEXT}", 16px rounded corners
- Bottom (94-98%): microcopy "{TRUST_MICROCOPY}" in small navy Inter Medium 14pt

STYLE:
- Search-engine / SERP-result aesthetic, clean and trustworthy
- All text uses solid flat colors with correct spelling mandatory
- Feels like a Google "featured snippet" bringing the answer
- Product photography is clean, neutral, informative (not sales-y)
- Scroll-stopping: search bar stands out from typical feed content
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Search query bar
2. Answer card with product
3. Headline
4. CTA
5. Bullets and microcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-20%): search label + magnifying glass icon
- 20-30%: search bar full-width with query text and cursor
- 30-42%: headline in navy bold
- 42-82%: answer card vertical — product on top 40%, 3 bullets below
- 82-92%: full-width black CTA with white bold text

Everything else (style, palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar of creatine with gold foil label, clean studio lighting"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"informative"` | `"informative"` / `"clinical"` / `"clean"` |
| `SEARCH_LABEL` | sim | `"VOCÊ PESQUISOU"` | `"TODO MUNDO PROCURA"` |
| `SEARCH_QUERY` | sim | — | `"melhor creatina depois dos 55 anos"` |
| `HEADLINE` | sim | — | `"A RESPOSTA QUE VOCÊ BUSCA"` |
| `BULLET_1` | sim | — | `"3g diários de creatina pura"` |
| `BULLET_2` | sim | — | `"Fabricação nacional com laudo"` |
| `BULLET_3` | sim | — | `"Aprovada por nutricionistas"` |
| `TRUST_MICROCOPY` | sim | — | `"Baseado em 50+ estudos clínicos"` |
| `TONE` | sim | `"informative"` | `"informative"` / `"authoritative"` / `"friendly"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"VER PRODUTO"` | `"CONHECER AGORA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (educativo):**
```
"Melhor creatina depois dos 55."

Essa é a pergunta mais feita por quem começa a suplementar agora. Resposta curta:

✅ Monohidratada pura, 3g/dia
✅ Com laudo de pureza
✅ Fabricada no Brasil

Douravita marca todos os critérios. Link com guia completo.
```

**Primary Text — Variação B (autoridade):**
```
Revisão sistemática de 2023 (International Journal of Sport Nutrition):

Creatina monohidratada segue sendo o único suplemento com evidência forte pra manter massa muscular depois dos 55.

Douravita: 3g/dia, pureza confirmada, feita aqui.
```

**Primary Text — Variação C (direto):**
```
Pergunta: qual creatina depois dos 55?
Resposta: monohidratada pura, 3g/dia.

Douravita entrega isso. Link na bio.
```

**Título do anúncio (headline):**
- A: `Creatina depois dos 55`
- B: `Resposta pra sua busca`
- C: `Você pesquisou — aqui está`

## Variações A/B do Formato

1. **V1 — Google-Style Clean:** fundo branco absoluto, fonte sans-serif simples, ícone lupa azul #4285F4. Simula SERP literal. Aprovação alta.
2. **V2 — ChatGPT/AI Answer:** substitui search bar por balão de chat IA com pergunta + resposta formatada. Funciona em 2025+ conforme público aceita estética IA.
3. **V3 — Featured Snippet Card:** só cartão de resposta sem search bar visível. Mais limpo, menos agressivo — funciona em marcas premium.

## Compliance (BR)

- **CDC + Art. 37:** claims de "aprovado por nutricionistas" precisam ser verificáveis. Ter parecer técnico arquivado.
- **Meta Ads:** criativos que simulam UI do Google podem ser reprovados como "uso indevido de marca". Manter search bar genérica, sem logo/cor exata do Google.
- **Produto saúde (Douravita):** ANVISA — não afirmar no criativo que o produto "trata" ou "previne" condições. Manter foco nutricional + evidência geral de categoria.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F532-{produto-slug}-{intent-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicionar em overlay via Figma/Canva:
- Seta/ícone CTA
- QR code
- Logo Douravita miniatura
- Disclaimer legal
- URL / short link
- Selos ANVISA/ABNT

## Erros Comuns

1. **Search query genérica:** "melhor suplemento" não ativa reconhecimento. Usar query específica do funil/persona ("creatina depois dos 55", "magnésio pra sono").
2. **Resposta com jargão de venda:** bullets como "o melhor do mercado" quebram a estética informativa. Usar linguagem de snippet/factual.
3. **Copiar UI do Google literalmente:** logo e cores idênticas geram reprovação do Meta e possível violação de marca. Manter estilo "inspirado em SERP" sem imitar marca.
