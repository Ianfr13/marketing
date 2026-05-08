---
id: M26
template_version: 2.0
name: CNN Breaking News (Realistic)
category: E-Commerce & DTC
subcategory: Meme — Photo Template
industry: multi
ad_type: meme-static
angles:
- breaking-announcement
- authority
- urgency
- fomo
funnel_stages:
- tofu
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- cold
- warm
- hot
complexity: 3
text_heavy: false
generation_steps: 2
best_for:
- lancamento
- anuncio-oferta
- brand-awareness
- pattern-interrupt
- flash-sale
avoid_for:
- tom-sobrio
- premium-luxo
- b2b-enterprise
event_tags:
- launch
- flash-sale
- breaking-offer
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: horizontal
    recommended: true
  '4:5':
    pixels: 1080x1350
    layout: horizontal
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
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — imitação de noticiário é reprovada
  - id: taboola_feed_square
    reason: Native — parody de mídia editorial quebra regras
  - id: taboola_midarticle
    reason: Native — inadequado em contexto jornalístico real
  - id: fb_right_column
    reason: Low-res perde legibilidade do ticker
  - id: gdn_leaderboard
    reason: 728x90 — banner CNN não cabe em banner estreito
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para ticker + headline
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: yt_masthead
    reason: 16:9 — meme é portrait/square-first
template_color_defaults:
  BG_PRIMARY: '#C8102E'
  TEXT_PRIMARY: '#FFD60A'
---

# CNN Breaking News (Realistic)

Meme foto-realista baseado no template "CNN Breaking News" — uma tela de transmissão ao vivo com faixa vermelha de "BREAKING NEWS" e ticker inferior. Use para anunciar lançamento, oferta ou virada importante da marca com tom de urgência institucional/humorada. Ângulo: breaking announcement.

## Psicologia

- **Autoridade emprestada:** o formato imita estética de noticiário de impacto — viewer processa como "importante" antes de ler.
- **Urgência + FOMO:** "BREAKING" é gatilho temporal automático. Mesmo sabendo que é meme, o sistema límbico reage.

## Visual DNA

**Paleta (template CNN-style):**
- Vermelho institucional breaking (#C8102E a #E63946) na faixa top e ticker
- Preto (#0A0A0A) em barras
- Branco puro (#FFFFFF) em textos principais
- Amarelo destaque (#FFD60A) em detalhes opcionais (timestamps, "LIVE")
- Tela de fundo: estúdio de TV borrado ou cena de tema + pessoa âncora

**Tipografia:**
- Faixa BREAKING: sans-serif condensada bold caixa alta (Impact, Bebas Neue, Oswald Black)
- Headline central (o anúncio): Impact bold caixa alta, outline preto 4-6px
- Ticker: sans-serif regular condensada (Arial Narrow, Roboto Condensed)

**Iluminação:** luz de estúdio TV clássica — rim light no âncora, fundo levemente desfocado. Preservar estética news-broadcast.

**Textura:** leve scanlines opcional para reforçar feel "tela de TV". Evitar grão amador — estética é broadcast polido.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Topo (0-12%): faixa vermelha "BREAKING NEWS" em branco
2. Área central (12-70%): cena de fundo (âncora ou imagem temática) com HEADLINE principal sobreposto na metade inferior — box vermelho/preto
3. Área inferior (70-85%): segundo box com sub-headline/contexto (opcional)
4. Ticker inferior (85-95%): faixa preta com texto branco ou vermelho com texto branco, rolando mensagem secundária
5. Canto superior direito: logo "LIVE" circular vermelho ou timestamp
6. Zero footer, zero logo de marca dentro — o "BREAKING NEWS" é o frame

**9:16 (vertical — ig_stories, fb_stories):**
- Faixa BREAKING no topo (safe zone below 250px)
- Cena/imagem central ocupa 20-60%
- Headline principal dominante centralizado 55-75%
- Sub-headline 75-82%
- Ticker 85-92%
- Elementos ampliados ~25% para leitura vertical

**16:9:** NÃO SUPORTADO. Paradoxalmente, CNN real é 16:9 — mas o meme é estética nostálgica portrait/square para feed. Para 16:9 real use formato estático de lançamento (F-series).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Use the "CNN Breaking News" meme photo template as the base image. Recreate the EXACT visual composition, framing, lighting, and broadcast-style design from the template: a TV news broadcast screenshot with a red "BREAKING NEWS" banner at the top, a headline bar across the lower-middle, and a scrolling ticker at the bottom. Match the polished news-broadcast aesthetic — studio lighting, crisp graphics, red/black/white color grading.

Top banner (red background {BG_PRIMARY}, white text, bold condensed sans-serif uppercase): "BREAKING NEWS"

Main scene (center, 12-65% vertical): {SCENE_DESCRIPTION} — can be a generic news anchor at a desk OR a themed visual related to {PRODUCT_NAME}. Keep it slightly blurred studio-style background if anchor is present.

Main headline bar (red or black rectangle, white bold text, Impact-style uppercase, 4-6px black outline on text if on busy background): "{HEADLINE}" — positioned 55-75% vertical, max 10 words, dominant element.

Sub-headline bar (thin black bar, white text or {TEXT_PRIMARY}): "{SUBHEADLINE}" — positioned just below headline, max 8 words, optional.

Bottom ticker ({BG_PRIMARY} background, white text, smaller condensed sans-serif, horizontal scroll simulation): "{TICKER_TEXT}" — positioned 85-95% vertical, informational secondary message, max 12 words.

Top-right corner: small red circular "LIVE" badge OR timestamp in white.

STYLE:
- Broadcast-polished, match CNN/news network visual language exactly
- Correct spelling mandatory on all text elements (BREAKING, LIVE, headline, ticker)
- Output text in {LANGUAGE}
- High contrast, readable at thumbnail size
- Do NOT add brand logos, watermarks, footers, or CTAs
- Aspect ratio: {ASPECT_RATIO}

LAYER PRIORITY (if model must crop, keep in this order):
1. BREAKING NEWS top banner
2. Main headline bar
3. Central scene
4. Ticker
5. LIVE badge / timestamp
```

### Override 9:16 (Stories)

```
Recompose vertically while preserving the broadcast layout:
- Safe zones: avoid top 250px and bottom 250px
- BREAKING NEWS banner: 10-18% vertical (below safe zone top)
- Scene/imagery: 20-55% vertical
- Main headline bar: 58-72% vertical, dominant
- Sub-headline: 74-80%
- Ticker: 82-88% (above safe zone bottom)
- Elements scaled ~25% larger than base

Everything else (palette, broadcast aesthetic, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"bold"` | `"bold"` / `"playful"` / `"urgent"` |
| `HEADLINE` | sim | — | `"DOURAVITA LANÇA CREATINA CREAPURE POR R$ 89"` (max 10 palavras) |
| `SUBHEADLINE` | não | — | `"Oferta válida até domingo"` (max 8 palavras) |
| `TICKER_TEXT` | sim | — | `"Estoque limitado · Frete grátis acima de R$ 99 · 90 dias de consumo por pote"` (max 12 palavras) |
| `SCENE_DESCRIPTION` | sim | — | `"news anchor at desk OR product shot of the creatine jar with gold label"` |
| `TONE` | sim | `"urgent"` | `"urgent"` / `"playful"` / `"authoritative"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `TEMPLATE_REFERENCE_PATH` | sim | — | `"brand-assets/meme-references/realistic/cnn-breaking-news-template.jpg"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (urgência clara):**
```
Saiu do forno.

Creatina Douravita 300g com selo Creapure® — a creatina mais pura do planeta — saindo por R$ 89 nesta semana de lançamento.

Preço de lançamento acaba domingo. Depois volta para R$ 149.
```

**Primary Text — Variação B (tom playful news):**
```
ÚLTIMA HORA: creatina Creapure® por menos de R$ 1/dia de consumo.

Antes que o editor me obrigue a tirar — garante o seu.
🔗 link na bio
```

**Primary Text — Variação C (autoridade / lançamento):**
```
Depois de 14 meses de teste, lançamos nossa creatina.

99.9% pura (selo Creapure® alemão). 300g rendem 90 dias. R$ 89 só esta semana.

Mais de 1.200 pessoas já compraram nas primeiras 48h.
```

**Título do anúncio (headline):**
- A: `Lançamento: creatina Creapure® R$ 89`
- B: `Breaking: R$ 89 até domingo`
- C: `A creatina mais pura, preço de lançamento`

## Variações A/B do Formato

1. **V1 — Cena produto ao invés de âncora:** substitui o jornalista por um shot do produto em close com iluminação broadcast. Mais direto ao fundo, mantendo o frame de notícia. Usar quando o produto tem apelo visual forte.
2. **V2 — BBC News / Globo style:** troca paleta CNN por paleta do BBC (vermelho mais escuro, tipografia serif) ou Globo (azul escuro). Dá identidade regional.
3. **V3 — Multi-box com infográfico:** adiciona um terceiro box lateral tipo "estatística" ("700+ ESTUDOS") para reforçar autoridade. Funciona para lançamentos com dado forte.

## Compliance (BR)

- **Meta Ads — Imitação de noticiário:** política Meta proíbe anúncios que pareçam notícia real de fonte editorial. O formato "BREAKING NEWS" é aceito como meme/parody, desde que:
  - Não use logotipos/marcas de emissoras reais (CNN, Globo, BBC) na imagem
  - HEADLINE deixe claro que é anúncio comercial ("DOURAVITA LANÇA...") e não notícia de terceiros
  - Cena/estúdio seja genérico, sem identificar canal real
- **CDC Art. 37:** urgência temporal precisa ser verdadeira. Se diz "acaba domingo", deve realmente acabar.
- **ANVISA (suplementos):** não usar HEADLINE/SUBHEADLINE com alegação terapêutica. Foco em preço, lançamento, disponibilidade.
- **Direito autoral:** não reproduzir logotipo "CNN" literal. Usar apenas a estrutura visual genérica de breaking news.

## Export Specs

- Formato: PNG (preferido para texto nítido) ou JPG 92% (arquivo <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `M26-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Logo real de emissora (não usar — risco legal)
- Logo da marca (opcional, apenas como canto inferior pequeno)
- URL / short link
- Selos regulatórios (ANVISA, Creapure®)
- Hashtags dentro da imagem
- Botão CTA sobreposto

## Erros Comuns

1. **Uso de logo CNN/Globo real:** risco de takedown por direito autoral. Forçar "generic news network, no real broadcaster logo".
2. **HEADLINE ambíguo com notícia real:** "CREATINA CURA ALZHEIMER" parece fake news, Meta reprova. HEADLINE precisa ser claramente comercial ("LANÇAMENTO", "OFERTA", "NOVO").
3. **Ticker ilegível:** texto muito pequeno ou contraste baixo. Manter ticker com altura mínima 4% da altura do frame.
