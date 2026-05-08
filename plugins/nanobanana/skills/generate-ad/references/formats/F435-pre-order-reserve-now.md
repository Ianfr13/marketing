---
id: F435
template_version: 2.0
name: Pre-Order / Reserve Now
category: Launches & Crowdfunding
subcategory: Pre-Sale & Reservation
industry: multi
ad_type: static
angles:
- antecipacao
- exclusividade
- scarcity-temporal
- early-bird
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- launch
- pre-sale
- lead-gen
- early-access
avoid_for:
- flash-sale
- cold-impulse
- commodity
event_tags:
- launch
- pre-order
- reservation
- waitlist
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
    reason: Native — CTA de reserva viola diretriz editorial
  - id: taboola_feed_square
    reason: Native — tag PRÉ-VENDA parece retail promo
  - id: taboola_midarticle
    reason: Native — botão reserva parece promo agressiva
  - id: yt_masthead
    reason: Vertical-first, wide quebra hierarquia produto+data
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para data de entrega + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — idem
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res perde tag de PRE-ORDER e benefícios
template_color_defaults:
  BG_PRIMARY: '#F8F5F0'
  BG_SECONDARY: '#0B1E3F'
  ACCENT: '#2F855A'
  ACCENT_2: '#B7804A'
  BG_PRIMARY_2: '#1A1A1A'
  ACCENT_3: '#D97706'
  CTA_BG: '#111111'
  CTA_TEXT: '#FFFFFF'
---

# Pre-Order / Reserve Now

Anúncio estático de pré-venda com destaque para o período de reserva e a data de entrega confirmada. Produto hero em bodegón premium, tag "PRÉ-VENDA" prominente, data de envio em mono-espaçada. Usar para lançamentos com estoque controlado, produtos em desenvolvimento com validação por demanda, ou para evitar ruptura e garantir cashflow antecipado.

## Psicologia

- **Antecipação + compromisso:** reserva é micro-compromisso que reduz desistência futura — quem reserva tem 3-5x mais chance de comprar que quem só clica.
- **Escassez de vaga + bonus early-bird:** limite de reservas gera FOMO ("enquanto durar") e brindes por pré-compra aceleram decisão sem descontar o ticket principal.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white premium (#F8F5F0) ou azul profundo (#0B1E3F) para versão luxury
- Tag "PRÉ-VENDA": verde botânico (#2F855A) ou bronze (#B7804A)
- Produto: iluminação clean, estética editorial
- Texto principal: preto grafite (#1A1A1A) ou branco
- Acento data/entrega: laranja âmbar (#D97706) ou amarelo (#FBBF24)
- CTA: preto sólido #111111 ou bronze

**Tipografia:**
- Tag "PRÉ-VENDA": DM Mono Bold uppercase, letter-spacing +150
- Nome do produto: Playfair Display SemiBold (editorial) ou Inter Black (moderno)
- Data de entrega: DM Mono Bold, com setinha "→"
- Benefícios early-bird: Inter Medium
- CTA: Inter SemiBold uppercase

**Iluminação do produto:** soft key light a 30° vindo de cima-esquerda, luz difusa (softbox amplo), shadow suave. Produto em fundo limpo, levemente off-center. Drop shadow: ângulo 30°, blur 40px, opacidade 20%.

**Fundo:** off-white com textura de papel cotton sutil (noise 4%) — sensação de catálogo premium / página de preview editorial.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Tag "PRÉ-VENDA" em faixa superior fina (verde ou bronze) — largura total
2. Produto hero centralizado no terço superior, 45% da largura
3. Nome do produto em tipografia editorial abaixo do produto
4. Linha "ENTREGA A PARTIR DE [DATA]" em mono-espaçada com seta "→"
5. Três benefícios early-bird em lista com marcadores: "10% de desconto early", "brinde exclusivo", "acesso antecipado"
6. Preço de pré-venda em destaque (opcional, se for menor que o final)
7. CTA retangular na base ("RESERVAR AGORA")
8. Mini-contador de vagas restantes

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-12%: tag PRÉ-VENDA em faixa superior
- 12-50%: produto hero verticalizado, centralizado
- 50-62%: nome do produto editorial
- 62-75%: data de entrega com seta
- 75-88%: benefícios early-bird empilhados
- 88-95%: CTA
- 95-100%: contador de vagas

**16:9:** NÃO SUPORTADO. Wide não acomoda bem a hierarquia produto→data→benefícios. Para exposição wide, usar F121 com tag de pré-venda.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial Pre-Order reservation ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, with the visual language of a premium product preview page.

COMPOSITION (horizontal layout):
- Background: {BACKGROUND_TONE} ({BG_PRIMARY} OR {BG_SECONDARY}) with subtle 4% cotton-paper texture
- Top 8%: thin full-width bar in botanical {ACCENT} OR {ACCENT_2} containing "PRÉ-VENDA" label in DM Mono Bold uppercase letter-spacing +150, white text
- Upper-middle 15-50%: photorealistic hero of {PRODUCT_HERO_VISUAL}, editorial bodegón style, 45% of image width, centered slightly left, soft key light from upper-left at 30 degrees with broad softbox quality, subtle drop shadow at 30 degrees, 20% opacity, 40px blur
- Center 50-60%: product name "{PRODUCT_NAME}" in Playfair Display SemiBold OR Inter Black, dark graphite {BG_PRIMARY_2} on light background OR white on dark, large centered
- Just below 60-68%: delivery line "ENTREGA A PARTIR DE {DELIVERY_DATE}" in DM Mono Bold uppercase, {ACCENT_3}, with a thin right-arrow "→" between "ENTREGA" and date
- Middle-lower 68-82%: three stacked benefit lines with minimalist bullet marks, each in Inter Medium: "▸ {BENEFIT_1}", "▸ {BENEFIT_2}", "▸ {BENEFIT_3}"
- Optional price block 82-88%: small "preço de pré-venda {PRE_ORDER_PRICE}" below benefits
- Bottom 8%: solid rectangular CTA button in {CTA_BG} OR bronze, white text "{CTA_TEXT}", clean typography
- Very bottom strip: tiny mono text "{RESERVATION_COUNTER}" (e.g. "142 / 500 vagas restantes")

STYLE:
- Editorial product-preview aesthetic — catalog-like, confident, slow-feeling
- Opposite of a flash sale: calm, deliberate, premium
- Product looks photographed for a brand book, not a promo flyer
- All text in solid flat colors, correct spelling mandatory
- Typography hierarchy: product name > delivery date > benefits > CTA
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. PRÉ-VENDA tag
3. Product name
4. Delivery date
5. CTA button
6. Benefits
7. Reservation counter (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 0-12%: PRÉ-VENDA tag bar full-width
- Middle-upper 12-50%: product hero centered, enlarged
- 50-62%: product name editorial
- 62-75%: delivery line with arrow
- 75-88%: three benefit lines stacked
- 88-95%: CTA button full-width
- 95-100%: reservation counter

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 2026"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with gold foil label, brand-new 2026 edition, clean studio lighting"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium-editorial"` | `"premium-editorial"` / `"minimalist"` / `"luxury"` |
| `DELIVERY_DATE` | sim | — | `"15 MAI 2026"` |
| `BENEFIT_1` | sim | — | `"10% desconto early-bird"` |
| `BENEFIT_2` | sim | — | `"Brinde exclusivo: shaker graduado"` |
| `BENEFIT_3` | sim | — | `"Acesso antecipado ao lote zero"` |
| `PRE_ORDER_PRICE` | não | — | `"R$ 79"` |
| `BACKGROUND_TONE` | sim | `"off-white"` | `"off-white"` / `"deep-navy"` |
| `CTA_TEXT` | sim | `"RESERVAR AGORA"` | `"GARANTIR MINHA VAGA"` |
| `RESERVATION_COUNTER` | sim | — | `"142 / 500 vagas restantes"` |
| `TONE` | sim | `"editorial-calm"` | `"editorial-calm"` / `"luxury-reserve"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (early-bird direto):**
```
Creatina Douravita 2026 em pré-venda.

O que você garante ao reservar hoje:
▸ 10% de desconto (R$ 79 em vez de R$ 89)
▸ Shaker graduado exclusivo de brinde
▸ Acesso ao lote zero numerado

Entrega a partir de 15 de maio. 142 vagas restantes.
```

**Primary Text — Variação B (narrativa + FOMO):**
```
A próxima edição da Creatina Douravita está saindo do forno.

Pra quem reservar agora: preço antigo mantido, brinde, e pote numerado (apenas no lote zero).

Quando abrir oficialmente, vai ser R$ 89 e sem brinde. Escolha aí.
```

**Primary Text — Variação C (concisa):**
```
Pré-venda aberta. Entrega 15 mai.

R$ 79. Shaker de brinde. Lote numerado.
Só pras primeiras 500 pessoas.
```

**Título do anúncio (headline):**
- A: `Creatina 2026 — Pré-venda`
- B: `Reserve com 10% OFF`
- C: `Entrega garantida em maio`

## Variações A/B do Formato

1. **V1 — Fundo Navy Luxury:** trocar off-white por azul profundo #0B1E3F, tag em bronze foil, texto branco. Estética de pré-venda de relógio/whisky — converte melhor em audiência premium.
2. **V2 — Timeline Horizontal:** adicionar uma linha do tempo visual no meio mostrando "hoje → fábrica → entrega 15 mai" com 3 marcos. Mais transparente, bom para produto ainda em produção.
3. **V3 — Depoimento de Beta Testers:** adicionar mini-aspa com frase de pessoa que testou a nova fórmula ("já uso há 30 dias — [nome]"). Aumenta credibilidade da pré-venda.

## Compliance (BR)

- **CDC + Art. 35:** data de entrega prometida é vinculante — se atrasar, consumidor tem direito a desistência + reembolso. Não prometer data que não pode cumprir.
- **Meta Ads:** "pré-venda" é termo aceito; evitar "pré-lançamento vitalício" e promessas absolutas sem cobertura contratual.
- **ANVISA (suplemento Douravita):** rótulo da pré-venda deve ser idêntico (ou aprovado) ao que será entregue. Não usar arte que não corresponda à embalagem final.

## Export Specs

- Formato: PNG (preserva tipografia editorial fina) ou JPG 92% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F435-{produto-slug}-{lote}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code de reserva
- Logo pequeno da marca (rodapé)
- Legal fine print ("*entrega sujeita à confirmação logística")
- URL / short link
- Selos regulatórios (ANVISA, GMP)
- Contador de vagas dinâmico (se usar como template de retargeting)

## Erros Comuns

1. **Sem data de entrega concreta:** "em breve" não converte — precisa de mês+dia específico. Reservar sem deadline é o mesmo que lista de espera fria.
2. **Benefícios iguais aos do lançamento oficial:** se a pré-venda não oferece nada exclusivo, o comprador espera o lançamento. Precisa de early-bird real (preço, brinde ou acesso).
3. **Estética idêntica ao Price-Drop (F121):** pré-venda não é promoção — é antecipação. Usar paleta clean/editorial, não o vermelho-laranja agressivo.
