---
id: F300
template_version: 2.0
name: Card Design / Premium Metal
category: Finance
subcategory: Credit Cards & Premium Banking
industry: finance
ad_type: static
angles: [status, premium, aspiracional, exclusividade]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [conversao-direta, brand-awareness, premium-acquisition]
avoid_for: [b2b-enterprise, cold-mass-market]
event_tags: [launch, tier-upgrade]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — card premium não combina com estética native" }
    - { id: gdn_mobile_banner,      reason: "320x50 destrói detalhe metálico do cartão" }
    - { id: gdn_large_mobile,       reason: "320x100 idem" }
    - { id: fb_right_column,        reason: "Low-res desktop perde reflexos metálicos" }
---

# Card Design / Premium Metal

Anúncio estático que apresenta cartão de crédito premium (metal, black) como objeto de desejo. Foco no objeto + benefício exclusivo. Usa linguagem visual de produto de luxo para justificar anuidade alta ou convite exclusivo.

## Psicologia

- **Signaling social:** cartão metal é troféu físico — ver o objeto ativa desejo de posse independente do copy.
- **Exclusividade:** cor escura + metal + "invite-only" cria scarcity estrutural (não de tempo).

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto total (#0A0A0A) ou gradiente carvão (#1A1A1A → #0A0A0A)
- Cartão: metal escovado cinza-chumbo (#4A4E5A → #2C2F36) com reflexos dourados (#D4AF37) ou holográficos
- Destaque: dourado (#D4AF37) ou platina (#E5E4E2)
- Texto principal: branco puro (#FFFFFF)
- Sub: cinza-gelo (#D1D5DB)

**Tipografia:**
- Headline: serif premium (Playfair Display, Didot) 48pt para gravitas, OU sans minimalista (Inter Thin)
- Nome do produto: sans caps 28pt com tracking aumentado
- Body: Inter Regular 18pt
- CTA: Inter SemiBold 20pt

**Iluminação:** spotlight key light vindo de cima-direita 30°, specular hard no metal criando reflexo anisotrópico (típico de metal escovado). Rim light sutil no lado oposto para separar do fundo preto. Drop shadow longa (blur 40px, opacity 40%) com rotação 20°.

**Fundo:** cor sólida com textura sutil de linho escuro (3% opacity) ou noise premium. Opcional: luz volumétrica difusa no canto oposto.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**
1. Cartão centralizado em ângulo 20° (perspectiva isométrica) ocupando 55% da largura
2. Cartão flutuando sobre drop shadow longa
3. Top-center: headline curta "{HEADLINE}" (max 4 palavras)
4. Abaixo do cartão: tagline "{TAGLINE}" em 1 linha italic
5. Rodapé: CTA discreta em outline dourado (não sólido) "{CTA_TEXT}"

**9:16 (vertical — ig_stories, fb_stories):**
- Top 15-25%: headline centralizada
- 25-70%: cartão centralizado, rotação 20°, ainda maior
- 70-80%: tagline
- 80-90%: CTA
- 90-100%: logo da marca

**16:9 (yt_masthead):** SUPORTADO. Cartão à direita em ângulo 25°, texto à esquerda (headline + tagline + CTA verticalmente). Background puxa para a direita em degradê dark.

## Prompt Template Nano Banana Pro

### Base (1:1 e 4:5)

```nano-banana-template
Create a premium luxury credit card product ad in {ASPECT_RATIO} aspect ratio for {CARD_NAME}.

COMPOSITION (horizontal layout):
- Background: pure deep black #0A0A0A with subtle charcoal gradient on edges, dark linen texture at 3% opacity, single soft volumetric light haze in top-right corner
- Center: photorealistic render of a premium metal credit card in {CARD_COLOR} finish (brushed metal, matte black, or rose gold), rotated 20 degrees tilted up-right in near-isometric perspective, card occupies 55% of image width
- Card surface: hard specular highlight from top-right 30 degrees creating anisotropic brushed-metal reflection, subtle embossed bank logo and chip visible, minimal flat typography on card face
- Rim light on card left edge separating from background
- Drop shadow: long elongated shadow at 20 degree angle beneath card, 40px blur, 40% opacity
- Top-center: headline "{HEADLINE}" in white Playfair Display serif, 1-2 lines, max 4 words, elegant restraint
- Below card: tagline "{TAGLINE}" in white Inter Light italic, centered, single line
- Bottom: CTA as thin gold #D4AF37 outlined rectangle with gold text "{CTA_TEXT}", not a solid button

STYLE:
- Luxury fashion magazine aesthetic, restrained and premium, zero emoji, no bright colors
- Card is the hero — everything else whispers
- All text solid flat, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. The metal card itself
2. Headline
3. Tagline
4. CTA outlined button

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 15-25%: Headline centered
- 25-70%: Card centered, rotated 20 degrees, larger scale
- 70-80%: Tagline centered
- 80-90%: Gold outlined CTA
- 90-100%: Brand logo

Everything else (style, palette, lighting) identical to base.
```

### Override 16:9 (Masthead)

```
Replace COMPOSITION with landscape layout:
- Left 50%: Headline + tagline + CTA stacked vertically, left-aligned
- Right 50%: Card rotated 25 degrees, specular highlights more dramatic
- Dark gradient pulls toward right side
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CARD_NAME` | sim | — | `"Nubank Ultravioleta"` / `"Itaú Personnalité"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"luxury"` |
| `PRODUCT_CATEGORY` | sim | `"credit-card"` | `"credit-card"` |
| `CARD_COLOR` | sim | — | `"brushed gunmetal with violet accents"` |
| `HEADLINE` | sim | — | `"ELEVE SEU PADRÃO"` |
| `TAGLINE` | sim | — | `"Cartão de metal. Exclusivo por convite."` |
| `CTA_TEXT` | não | `"SOLICITAR"` | `"CONHECER BENEFÍCIOS"` |
| `TONE` | sim | `"luxury"` | `"luxury"` / `"understated"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#8B5CF6"` (accent do cartão) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (exclusividade):**
```
Não é para todo mundo. E é exatamente por isso que você quer.

Cartão de metal. Concierge 24h. Sala VIP em qualquer aeroporto do mundo.

Convite por análise.
```

**Primary Text — Variação B (benefício tangível):**
```
Lounge em Guarulhos, Heathrow, JFK. Sem anuidade no primeiro ano. Pontos que não expiram.

Um cartão pesado no bolso — e leve no dia-a-dia.
```

**Primary Text — Variação C (status discreto):**
```
Quem entende, entende.

O Cartão Black Douravita já está na carteira de quem não precisa contar que tem.
```

**Título do anúncio (headline):**
- A: `Cartão por convite`
- B: `Metal. Preto. Seu.`
- C: `Lounge em qualquer aeroporto`

## Variações A/B do Formato

1. **V1 — Rose Gold:** cartão em rose gold em vez de preto, fundo creme-escuro. Aponta pra público feminino premium; menos agressivo, mais boutique.
2. **V2 — Cartão Vertical (Orientado):** novo padrão de cartão vertical (Apple Card style) em vez de horizontal. Visual moderno, funciona melhor em 9:16.
3. **V3 — Dois Cartões:** duas cores do mesmo tier (black + titanium) sobrepostos em leque. Mostra variedade sem perder exclusividade.

## Compliance (BR)

- **CDC + BACEN Res. 4.935:** anúncio de cartão de crédito deve exibir CET anual e taxa de juros em pós-processamento.
- **Meta Ads:** produto financeiro exige disclosure "Serviços financeiros" + verificação de conta.
- **Lei 14.181:** "superendividamento" — evitar copy que incentive uso acima da capacidade ("gaste sem limite").

## Export Specs

- Formato: PNG (preferido — reflexos metálicos não comprimem bem em JPG), <1MB
- Color space: sRGB
- DPI: 72
- Nome do arquivo: `F300-{card-slug}-{color}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo da bandeira (Visa/Master) em vetor
- Chip EMV realista
- Disclaimer CET, taxa de juros, anuidade
- Logo da marca no cartão (alta resolução)
- URL / hotsite

## Erros Comuns

1. **Cartão chapado de frente:** reduz percepção 3D e desejo; sempre usar perspectiva 20° com specular.
2. **Muito texto na imagem:** formato premium exige silêncio visual — se tiver >15 palavras na imagem, reduzir.
3. **Cor do cartão genérica:** "cartão preto" é commodity; sempre especificar textura (escovado, fosco, holográfico) e acento cromático da marca.
