---
id: F530
template_version: 2.0
name: Scarcity / Only X Left
category: E-Commerce & DTC
subcategory: Urgency & Scarcity
industry: multi
ad_type: static
angles:
- escassez-estoque
- urgencia
- conversao
- fomo
funnel_stages:
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- edicao-limitada
- ultimas-unidades
- retargeting
avoid_for:
- cold-audience
- premium-luxo
- sempre-verde
event_tags:
- limited-edition
- low-stock
- last-units
- exclusivo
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
    reason: Native — escassez agressiva viola editorial
  - id: taboola_midarticle
    reason: Native — selo de unidades restantes reprovado
  - id: yt_masthead
    reason: Formato 16:9 — ticker de estoque otimizado para feed
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para contador + produto
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — selo de escassez perde legibilidade
template_color_defaults:
  BG_PRIMARY: '#0F172A'
  BADGE_BG: '#EF4444'
  BG_PRIMARY_2: '#EF4444'
  BG_SECONDARY: '#F59E0B'
  BG_SECONDARY_2: '#334155'
  CTA_BG: '#FDE047'
  CTA_TEXT: '#FFFFFF'
---

# Scarcity / Only X Left

Anúncio estático com contador de estoque visível — "Só 12 unidades", "Últimos 3 kits", "Restam 47/100 lotes". Destaca escassez real de estoque (não temporal). Usar em BOFU quando há edição limitada ou lote restrito verificável.

## Psicologia

- **Escassez de estoque:** raridade aumenta valor percebido — "só 12 unidades" sinaliza demanda alta e oferta rara (efeito Cialdini).
- **Aversão à perda:** perder a chance de comprar dói mais do que ganhar a compra — o número baixo visível ativa o cérebro reptiliano de "último saco de arroz".

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto quase puro (#0F0F0F) ou navy profundo (#0F172A)
- Contador de estoque: vermelho-alarme (#EF4444) ou âmbar (#F59E0B) — cor depende de quão baixo está
- Texto principal: branco (#FFFFFF)
- Accent: amarelo-flash (#FDE047) para CTA
- Barra de progresso de estoque: cinza #334155 fundo + preenchido vermelho/âmbar

**Tipografia:**
- Número do estoque gigante: Archivo Black ou Inter Black 160pt — elemento dominante
- Label "RESTAM": Inter SemiBold caixa alta 20pt
- Headline: Montserrat Black caixa alta, 36pt
- CTA: Inter Bold caixa alta, 24pt

**Iluminação:** produto com key light 45°, luz hard. Spotlight circular atrás do produto (gradient radial branco 20% → transparente). Drop shadow ângulo 90°, blur 20px, 40% opacidade.

**Fundo:** sólido escuro com 4% noise. Ticker-style pattern horizontal discreto na base (linhas alternadas 2% opacidade).

**Ícones:** caixa de estoque, pacotes empilhados em outline 2px. Alerta ⚠ vermelho próximo ao número quando estoque <20%. Barra de progresso de estoque.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10%: label "ESTOQUE QUASE NO FIM" em pill vermelha pequena
2. Hero contador (10-42%): número GIGANTE vermelho/âmbar à esquerda + label "RESTAM" em branco; à direita, barra horizontal de progresso (só 20% preenchida)
3. Headline (42-54%): "EDIÇÃO LIMITADA DE MARÇO" em branco bold
4. Produto hero (54-80%): centro-direita com spotlight radial
5. CTA (82-92%): full-width amarelo com texto preto bold
6. Bottom 8%: microcopy "Sem reposição prevista"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-22%): badge + headline
- Middle-upper (22-45%): número gigante centralizado + barra de progresso logo abaixo
- Middle-lower (45-78%): produto hero com spotlight
- 78-90%: CTA full-width
- 90-95%: microcopy

**16:9:** NÃO SUPORTADO. Contador em formato wide dispersa atenção. Usar F121 para horizontal promocional.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Scarcity / Only X Left ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with 4% noise texture, subtle horizontal ticker-style lines at 2% white opacity along the bottom
- Top (6-14%): small {BADGE_BG} rounded pill badge with white bold uppercase text "{STOCK_WARNING_LABEL}"
- Hero counter block (14-44%): left side shows MASSIVE number "{STOCK_COUNT}" in alarm {BG_PRIMARY_2} or {BG_SECONDARY} Archivo Black 160pt, with small uppercase label "{STOCK_LABEL}" in white Inter SemiBold 20pt above it; right side shows a horizontal stock progress bar 500px wide 24px tall, rounded, {BG_SECONDARY_2} background with same-accent color fill at {STOCK_PERCENT}% width, optional small warning icon ⚠
- Headline (44-56%): "{HEADLINE}" in white Montserrat Black uppercase 36pt, max 2 lines
- Product hero (56-82%): photographic shot of {PRODUCT_HERO_VISUAL} positioned center-right with a soft radial spotlight behind (white gradient 20% to transparent), hard key light from top-left at 45 degrees, drop shadow 90 degrees 20px blur 40% opacity
- CTA (84-94%): solid rectangular CTA full-width, {CTA_BG} with black bold uppercase text "{CTA_TEXT}", 16px rounded corners
- Bottom (94-98%): microcopy "{NO_RESTOCK_NOTE}" in small white Inter Medium 14pt centered

STYLE:
- BOFU scarcity aesthetic, dark premium with alarm accents
- All text uses solid flat colors with correct spelling mandatory
- Stock counter number dominates — it is the anchor
- Product retains editorial finish despite aggressive context
- Scroll-stopping: massive red number on dark background cuts through feed
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Stock count number
2. Product hero
3. Headline
4. CTA
5. Progress bar
6. Microcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-22%): badge + headline in 2 lines
- Middle-upper (22-45%): massive stock count number centered + horizontal progress bar below it
- Middle-lower (45-78%): product hero centered with radial spotlight
- 78-90%: yellow full-width CTA with black bold text
- 90-95%: no-restock microcopy

Everything else (style, palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g — Lote Limitado"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar of creatine with gold foil label, premium supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"aggressive"` / `"editorial"` |
| `STOCK_COUNT` | sim | — | `"12"` (baixo e crível, idealmente 3-50) |
| `STOCK_LABEL` | sim | `"RESTAM"` | `"RESTAM"` / `"ÚLTIMAS"` / `"DISPONÍVEIS"` |
| `STOCK_WARNING_LABEL` | sim | — | `"ESTOQUE QUASE NO FIM"` |
| `STOCK_PERCENT` | sim | — | `"15"` (quanto da barra está preenchido) |
| `HEADLINE` | sim | — | `"EDIÇÃO LIMITADA DE MARÇO"` |
| `NO_RESTOCK_NOTE` | sim | — | `"Sem reposição prevista"` |
| `TONE` | sim | `"urgent-premium"` | `"urgent-premium"` / `"alarm"` / `"editorial"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"GARANTIR O MEU"` | `"COMPRAR ÚLTIMO"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (escassez pura):**
```
Restam 12 potes do lote de março.

A gente fabrica em lotes pequenos pra garantir frescor. Quando acaba, acaba — próximo lote só em maio.

Se quer garantir o seu, agora é a hora.
```

**Primary Text — Variação B (explicação):**
```
Por que só 12 potes?

Porque a gente não produz em escala de commodity. Cada lote é testado, etiquetado e liberado só quando passa em todos os controles.

Resultado: 12 unidades agora, próximo lote em maio.
```

**Primary Text — Variação C (direto):**
```
12 potes. Depois acaba.

Próximo lote em maio.
```

**Título do anúncio (headline):**
- A: `Restam 12 unidades`
- B: `Último lote de março`
- C: `Acabando — últimos potes`

## Variações A/B do Formato

1. **V1 — Ticker Horizontal:** contador vira um ticker de bolsa na base rolando "12 RESTAM · 12 RESTAM · 12 RESTAM". Percepção "ao vivo / real time". Usa bem em 1:1.
2. **V2 — Heatmap:** grid visual de 100 quadradinhos com 88 "vendidos" (cinza) e 12 "disponíveis" (vermelho). Prova escassez visualmente sem depender apenas de número.
3. **V3 — Vendidos + Restantes:** split 2 colunas — "88 VENDIDOS" em verde + "12 RESTAM" em vermelho. Prova social + escassez juntas.

## Compliance (BR)

- **CDC + Art. 37:** contador de estoque precisa ser real. Informar "12 restam" quando há 2.000 é propaganda enganosa. Usar dados verificáveis de inventário.
- **Meta Ads:** escassez fake ("10 restam" permanentemente no criativo rodando há 6 meses) gera reprovação + rebaixamento de conta. Atualizar ou usar número genuinamente baixo.
- **Produto saúde (Douravita):** não vincular escassez a urgência médica ("corre antes que sua saúde piore"). Manter escassez como fato comercial, não medo de saúde.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F530-{produto-slug}-stock{N}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicionar em overlay via Figma/Canva:
- Seta/ícone CTA
- QR code
- Logo Douravita miniatura
- Disclaimer "Estoque atualizado em [data]"
- URL / short link
- Selos ANVISA/ABNT

## Erros Comuns

1. **Número redondo alto (100, 500):** não dispara escassez — "12 restam" é mais potente que "100 restam". Ideal: 3-50.
2. **Sem contexto do limite:** "Só 12 restam" sem explicar por que ("lote de março", "edição limitada") parece manipulação. Sempre justificar a raridade.
3. **CTA vago:** "Saiba mais" mata a urgência. Usar "Garantir o meu", "Comprar antes que acabe".
