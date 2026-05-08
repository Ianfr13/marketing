---
id: F139
template_version: 2.0
name: Membership / Subscribe & Save
category: E-Commerce & DTC
subcategory: Recorrencia e LTV
industry: multi
ad_type: static
angles:
- recorrencia
- economia-recorrente
- conveniencia
- ltv
- membership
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
- assinatura
- ltv-expansion
- retargeting-recorrente
- subscribe-save
avoid_for:
- compra-unica
- brand-awareness
- cold-audience
event_tags:
- launch-subscription
- annual-renewal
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — assinatura com preco violates editorial
  - id: taboola_feed_square
    reason: Native — CTA recorrente e reprovado
  - id: taboola_midarticle
    reason: Native — percepcao de subscribe model e promo
  - id: yt_masthead
    reason: 16:9 achata hierarquia de beneficios listados
  - id: gdn_leaderboard
    reason: 728x90 — sem espaco para lista de beneficios
  - id: gdn_mobile_banner
    reason: 320x50 — impossivel
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — beneficios ficam ilegiveis
template_color_defaults:
  BG_PRIMARY: '#1E1B4B'
  BG_SECONDARY: '#312E81'
  BG_PRIMARY_2: '#FFFFFF'
  BADGE_BG: '#D4AF37'
  BG_PRIMARY_3: '#4F46E5'
  ACCENT: '#10B981'
  CTA_BG: '#FBBF24'
  CTA_TEXT: '#FFFFFF'
---

# Membership / Subscribe & Save

Anuncio estatico que apresenta um plano de assinatura com beneficios visiveis: desconto recorrente, entrega automatica, brindes exclusivos. Usar para converter compradores unicos em assinantes, lancar novo tier de membership ou reativar clientes com oferta de upgrade.

## Psicologia

- **Aversao a perda continua:** assinatura nao e compra — e um beneficio que a pessoa "ja tem". Cancelar parece perder, entao a retencao e alta.
- **Conveniencia automatizada:** "nao precisar lembrar de comprar de novo" reduz carga cognitiva — o cerebro recompensa a automacao com adocao.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente azul-noite suave (#1E1B4B → #312E81) ou roxo-dourado (#3B1C58 → #6D28D9)
- Card de plano: branco puro (#FFFFFF) com sombra grande
- Headings: branco (#FFFFFF) no fundo escuro, preto (#1F2937) dentro do card
- Preco recorrente: azul royal (#4F46E5) bold
- Beneficios checks: verde (#10B981)
- Badge membro: dourado metalico (#D4AF37) ou roxo (#7C3AED)
- CTA: amarelo vibrante (#FBBF24) com texto preto, ou verde (#10B981) com texto branco

**Tipografia:**
- Headline fundo: Montserrat Bold 40pt caixa alta branca
- Nome do plano: Montserrat Black 32pt
- Preco: Montserrat Black 56pt
- "/mes": Inter Regular 22pt
- Beneficios: Inter Medium 20pt
- CTA: Montserrat Bold 22pt caixa alta

**Iluminacao do produto:** key light soft a 45° com rim light quente para dar destaque premium. Drop shadow: angulo 45°, blur 25px, opacidade 30% (fundo escuro exige sombra mais forte).

**Fundo:** gradiente com 5% noise. Card de plano flutua com sombra externa grande (angulo 90°, blur 50px, opacidade 40%).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline topo branco sobre fundo escuro (max 7 palavras): "{HEADLINE_MEMBERSHIP}"
2. Card central flutuante (70% largura, bordas arredondadas 16px): nome do plano + preco + 4-5 beneficios com checks + CTA embutido ou logo abaixo
3. Dentro do card: badge "MEMBRO" top-right em dourado rotacao -5°
4. Lista de beneficios com checks verdes e texto escuro
5. Produto hero pequeno ao lado do card (opcional, 25% largura) para ancorar visualmente o que se assina
6. Rodape: disclaimer de cancelamento em branco 70% "{CANCEL_DISCLAIMER}"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: Headline
- 15-30%: Produto hero pequeno
- 30-85%: Card central flutuante full-width com plano + preco + 4 beneficios + CTA interno
- 85-95%: Disclaimer

**16:9:** NAO SUPORTADO. Lista vertical de beneficios perde forca em wide. Para wide, usar F142 (Subscription Banner Wide).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium Membership / Subscribe & Save card ad in {ASPECT_RATIO} aspect ratio for {PLAN_NAME}.

COMPOSITION (centered floating card):
- Background: deep gradient from midnight {BG_PRIMARY} to royal {BG_SECONDARY}, subtle 5% grain, no banding
- Top 15%: Headline "{HEADLINE_MEMBERSHIP}" centered in Montserrat Bold uppercase white, max 7 words, high contrast
- Center (70% width): floating white card {BG_PRIMARY_2} with 16px rounded corners, large external drop shadow at 90 degrees with 40% opacity and 50px blur for pronounced lift
- Inside card top area: plan name "{PLAN_NAME}" in Montserrat Black 32pt dark gray, with small gold pill badge "MEMBRO" {BADGE_BG} rotated -5 degrees in top-right corner
- Inside card center: large price "{CURRENCY_SYMBOL}{MONTHLY_PRICE}" in Montserrat Black 56pt royal {BG_PRIMARY_3}, followed by "/mes" in Inter Regular 22pt medium gray
- Below price: 4 to 5 benefit rows, each with {ACCENT} checkmark icon and benefit text in Inter Medium 20pt dark gray, left-aligned
- Inside card bottom: rectangular CTA button in {CTA_BG} with black bold text "{CTA_TEXT}", full card width, clean typography
- Optional right of card (25% width): hero shot of {PRODUCT_HERO_VISUAL}, soft studio lighting from top-left at 45 degrees, rim light warm tones
- Bottom 8%: disclaimer "{CANCEL_DISCLAIMER}" in Inter Regular 14pt white 70% opacity, centered

STYLE:
- Premium subscription aesthetic, SaaS-meets-DTC card design
- High contrast card-on-dark-gradient for scroll-stopping lift
- Flat UI elements, only optional product hero is photographic
- All text with correct spelling mandatory
- Mobile-first legibility at thumbnail scale
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Floating plan card with price
2. Member badge
3. Benefits list
4. CTA button inside card
5. Headline
6. Product hero
7. Disclaimer

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 15%: Headline centered, white bold uppercase
- 15-30%: small product hero centered above card
- 30-85%: floating white card full-width with plan name, price, 4 benefit rows with green checks, yellow CTA button inside
- 85-95%: disclaimer in white 70% opacity

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PLAN_NAME` | sim | — | `"DOURAVITA PRIME"` |
| `MONTHLY_PRICE` | sim | — | `"79"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `HEADLINE_MEMBERSHIP` | sim | — | `"SUA CREATINA TODO MES,\nCOM 15% OFF"` |
| `BENEFIT_1` | sim | — | `"Entrega automatica todo mes"` |
| `BENEFIT_2` | sim | — | `"15% off em todos os pedidos"` |
| `BENEFIT_3` | sim | — | `"Frete gratis sem minimo"` |
| `BENEFIT_4` | sim | — | `"Brinde a cada 3 meses"` |
| `BENEFIT_5` | nao | — | `"Acesso antecipado a lancamentos"` |
| `PRODUCT_HERO_VISUAL` | nao | — | `"matte-black jar with gold foil label, 300g creatine"` |
| `CTA_TEXT` | sim | `"ASSINAR AGORA"` | `"COMECAR"` / `"QUERO SER MEMBRO"` |
| `CANCEL_DISCLAIMER` | sim | `"Cancele quando quiser. Sem fidelidade."` | `"Sem multa. Cancele pelo app."` |
| `TONE` | sim | `"premium-confident"` | `"premium-confident"` / `"friendly"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (conveniencia):**
```
Acabou a creatina no meio do mes? No Douravita Prime isso nao acontece mais.

Entrega automatica, 15% de desconto fixo, frete gratis e brinde surpresa a cada 3 meses.

R$79/mes. Cancele quando quiser — sem multa.
```

**Primary Text — Variação B (economia acumulada):**
```
Calcule: 12 meses comprando avulso = R$1.068
12 meses no Prime = R$948.

R$120 de economia + frete gratis + brinde surpresa trimestral.

Faz mais sentido assinar.
```

**Primary Text — Variação C (simples):**
```
Prime.
Todo mes, sua creatina chega. 15% off automatico. Sem lembrar.

R$79/mes. Cancele se quiser.
```

**Título do anuncio (headline):**
- A: `Prime: R$79/mes`
- B: `Creatina no automatico`
- C: `Membro paga 15% menos`

## Variações A/B do Formato

1. **V1 — Tres Tiers Lado-a-Lado:** tres cards (Basic, Prime, Ultra) com o card do meio destacado maior. Classico SaaS, ideal para educacao de plano.
2. **V2 — Fundo Claro Minimalista:** trocar gradiente escuro por off-white + card preto com detalhes dourados. Mais clean, funciona para audiencia design-aware.
3. **V3 — Timeline de Beneficios:** substituir lista por linha do tempo (mes 1, 3, 6, 12) mostrando o que o membro ganha ao longo do ano. Alta taxa de compartilhamento.

## Compliance (BR)

- **CDC Art. 50 + Lei do e-commerce 7962/13:** assinatura exige opcao de cancelamento "facil e a qualquer tempo" — cancel disclaimer e obrigatorio e deve ser cumprido.
- **Meta Ads:** subscribe-and-save e aprovado, mas CTA "ASSINAR" pode disparar pedido de politica. Manter link direto para pagina com termos claros.
- **Produto saude (Douravita):** assinatura de suplemento nao pode sugerir obrigatoriedade de uso continuo por razoes terapeuticas. Manter copy em conveniencia e economia, nao tratamento.

## Export Specs

- Formato: PNG (preferido, card com bordas arredondadas fica nitido) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso max: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F139-{plan-slug}-membership-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo nao deve tentar gerar estes elementos — adicionar em overlay via Figma:
- Seta/icone do botao CTA
- Logo da marca em miniatura
- Termos completos em link (nao na imagem)
- URL / short link
- QR code
- Selos regulatorios ANVISA

## Erros Comuns

1. **Cancel disclaimer ausente:** sem linha clara de "cancele quando quiser" o CTR cai 30% (audiencia teme fidelidade escondida). Sempre incluir.
2. **Muitos beneficios:** 6+ checks poluem o card e baixam a conversao. Maximo 5, os 3 primeiros devem ser os mais fortes.
3. **Preco sem contexto /mes:** escrever so "R$79" sem "/mes" confunde o usuario sobre ser compra unica ou recorrente. Sempre explicitar periodicidade.
