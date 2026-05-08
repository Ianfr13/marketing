---
id: F413
template_version: 2.0
name: Apadrinhamento / Indique e Ganhe BR
category: E-Commerce & DTC
subcategory: Referral & Growth Loop
industry: multi
ad_type: static
angles:
- social-proof
- reciprocidade
- referral
- comunidade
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
- lead-gen
- referral-growth
- reativacao-cliente
- viralizacao-organica
avoid_for:
- cold-audience
- premium-luxo
- b2b-enterprise
event_tags:
- referral-program
- indique-ganhe
- aniversario-marca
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
    reason: Native — recompensa explícita viola editorial
  - id: taboola_midarticle
    reason: Native — estética promo não parece conteúdo
  - id: yt_masthead
    reason: 16:9 não comporta os dois ícones lado-a-lado
  - id: gdn_leaderboard
    reason: 728x90 estreito para headline + valor recompensa
  - id: gdn_mobile_banner
    reason: 320x50 sem espaço para duplicidade amigo+você
  - id: fb_right_column
    reason: Low-res desktop apaga os dois avatares
template_color_defaults:
  BG_PRIMARY: '#FFF4E6'
  TEXT_PRIMARY: '#1A1A2E'
  ACCENT: '#FBBF24'
  BADGE_BG: '#10B981'
  BADGE_TEXT: '#FFFFFF'
  TEXT_MUTED: '#1A1A2E'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
---

# Apadrinhamento / Indique e Ganhe BR

Anúncio estático que promove programa de indicação no estilo brasileiro — dois avatares (você + amigo) lado a lado, cada um ganhando o mesmo benefício. Usar para ativar crescimento viral em base existente, aniversário de marca ou relançamento.

## Psicologia

- **Reciprocidade dupla:** mostrar benefício espelhado (você ganha X, amigo ganha X) dispara senso de justiça — reduz fricção de compartilhar por sentir que o amigo também ganha.
- **Pertencimento:** ícone de "indique um amigo" em layout brasileiro (emojis + tom coloquial) sinaliza comunidade, não venda.

## Visual DNA

**Paleta (uso exato):**
- Fundo: creme quente #FFF4E6 ou verde-menta #D1FAE5 (tom amigável, não-promo)
- Destaque/CTA: coral-rosa #E94560
- Headings: azul-noite #1A1A2E
- Valor/recompensa: verde-sucesso #10B981 em pill/badge
- Detalhe conector (seta entre avatares): amarelo solar #FBBF24

**Tipografia:**
- Headline: Montserrat Bold caixa alta, 44-52pt
- Valor da recompensa (R$ X): Montserrat Black, 68-84pt
- Corpo: Inter SemiBold 20pt
- CTA: Montserrat Bold 22pt caixa alta

**Iluminação:** ilustração flat 2D (avatares) ou 3D soft-shadow (Memoji-style). Se usar foto real, key light frontal difusa, sem sombras duras — tom convite, não urgência.

**Sombras:** drop shadow suave nos cards (angle 90°, blur 24px, opacidade 12%). Pill de recompensa com leve elevação.

**Fundo:** cor chapada com 3% grain sutil OU padrão geométrico muito leve (dots 2% opacity).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline topo: "INDIQUE UM AMIGO E GANHE {VALOR}"
2. Dois avatares circulares lado a lado (você à esquerda, amigo à direita), ocupando 45% da largura total
3. Seta bidirecional amarela conectando os dois avatares
4. Abaixo de cada avatar: pill verde com "+R$ {VALOR}" idêntico
5. Subheadline: "Vocês dois ganham. Simples assim."
6. CTA coral na base: "QUERO MEU LINK"
7. Rodapé discreto: nome do programa

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: headline grande centralizada
- 25-55%: avatares empilhados verticalmente (você em cima, amigo embaixo) conectados por seta vertical amarela
- 55-75%: valor da recompensa em destaque centralizado
- 75-88%: CTA
- 88-100%: rodapé nome do programa (fora da safe zone ok)

**16:9:** NÃO SUPORTADO. Formato perde hierarquia quando esticado horizontalmente — os dois avatares ficam pequenos demais. Usar variante banner F416 se precisar wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a friendly referral program ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: warm cream color {BG_PRIMARY} with 3% subtle grain texture overlay, no banding
- Top 15%: headline "{HEADLINE_PT}" in {TEXT_PRIMARY}, Montserrat Bold uppercase, 2 lines max, centered
- Center 40%: two circular avatar portraits side by side with 120px gap between them, left avatar labeled "{USER_LABEL}" below in navy, right avatar labeled "{FRIEND_LABEL}" below in navy — avatars are friendly illustrated characters in 3D Memoji style, soft shadow beneath each
- Between the two avatars: bidirectional curved arrow in solar {ACCENT}, slightly rotated for energy
- Below each avatar name: identical pill-shaped badge in success {BADGE_BG} with {BADGE_TEXT} bold text "+{CURRENCY_SYMBOL}{REWARD_VALUE}", 16px rounded corners, subtle elevation shadow
- Below the pills: subheadline "{SUBHEADLINE_PT}" in {TEXT_MUTED}, Inter SemiBold, centered
- Bottom 12%: {CTA_BG} rounded rectangle CTA button with white bold text "{CTA_TEXT}", clean typography, no icon inside button
- Program name "{PROGRAM_NAME}" in small navy text at the very bottom center

STYLE:
- Friendly, community-driven aesthetic, warm and inviting (not aggressive retail)
- All text elements use solid flat colors with correct spelling mandatory
- Avatars feel like real people, diverse and Brazilian-coded
- Flat 2D illustration mixed with soft 3D avatars, soft shadows only
- Mobile-first readability: legible at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline with reward value
2. Two avatars + connecting arrow
3. Reward pills
4. CTA button
5. Subheadline
6. Program name

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): headline "{HEADLINE_PT}" centered, larger scale
- Middle-upper (25-50%): first avatar ("{USER_LABEL}") centered with reward pill directly beneath
- Middle (50-55%): vertical bidirectional arrow in solar yellow #FBBF24
- Middle-lower (55-75%): second avatar ("{FRIEND_LABEL}") centered with identical reward pill beneath
- Lower (78-88%): coral CTA button full-width
- Bottom (90%+): program name (can be cropped)

Everything else (palette, typography, avatar style) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PROGRAM_NAME` | sim | — | `"Clube Douravita Indica"` |
| `HEADLINE_PT` | sim | — | `"INDIQUE UM AMIGO\nE GANHEM R$ 30 CADA"` |
| `SUBHEADLINE_PT` | sim | — | `"Vocês dois ganham. Simples assim."` |
| `USER_LABEL` | sim | `"VOCÊ"` | `"VOCÊ"` |
| `FRIEND_LABEL` | sim | `"SEU AMIGO"` | `"SEU AMIGO"` / `"AMIGA"` |
| `REWARD_VALUE` | sim | — | `"30"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/beauty/tech/fashion/food) |
| `PRODUCT_STYLE` | sim | — | `"friendly-community"` (friendly-community/premium/playful) |
| `TONE` | sim | `"friendly"` | `"friendly"` / `"playful"` / `"premium"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"QUERO MEU LINK"` | `"INDICAR AGORA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#1E3A8A"` (substitui o coral do CTA) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (direto):**
```
Indique um amigo pro Clube Douravita Indica e vocês dois ganham R$ 30 no próximo pedido.

Sem pegadinha, sem letrinha miúda. Seu amigo compra, vocês dois ganham.

Pega seu link no botão e manda no grupo da família.
```

**Primary Text — Variação B (prova social):**
```
Mais de 4 mil pessoas já indicaram alguém pra Douravita esse ano.

E ganharam R$ 30 cada — de verdade, no PIX ou no próximo pote.

Sua vez. Pega seu link único abaixo.
```

**Primary Text — Variação C (playful):**
```
Seu grupo do zap tá cheio de gente tomando suplemento ruim? 😅

Indica a Douravita e vocês dois ficam R$ 30 mais ricos.

Boa ação + dinheiro de volta. Ninguém perde.
```

**Título do anúncio (headline):**
- A: `Indique e ganhe R$ 30`
- B: `R$ 30 pra você + R$ 30 pro amigo`
- C: `Clube Douravita Indica`

## Variações A/B do Formato

1. **V1 — Verde-menta + foto real:** troque fundo por #D1FAE5 e use fotos reais de 2 pessoas sorrindo ao invés de Memoji. Performance melhor em audiência warm que reconhece rostos reais.
2. **V2 — Split vertical dividido:** metade esquerda (você) em creme, metade direita (amigo) em azul claro, seta amarela atravessa a divisão no centro. Mais visual, menos "card".
3. **V3 — Recompensa em destaque massivo:** reduza avatares para 60%, amplie o valor "R$ 30 + R$ 30" no centro em Montserrat Black 96pt. Melhor CTR quando valor é atrativo (>R$ 50).

## Compliance (BR)

- **CDC:** regras do programa devem estar claras em landing — anúncio não pode omitir condições essenciais ("indicado precisa comprar", etc.). Adicione "*consulte regras" em pós-processamento.
- **Meta Ads:** programas de referral são permitidos, mas evite prometer "dinheiro fácil" ou "ganhe sem esforço" na imagem — trigger de moderação.
- **Produto saúde (Douravita):** não prometer efeitos terapêuticos na imagem — foco é no benefício financeiro da indicação, não no produto.

## Export Specs

- Formato: PNG (preferido para texto nítido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F413-{programa-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Ícone de compartilhar dentro do CTA (modelo gera torto)
- QR code para link da landing
- Logo da marca em miniatura (rodapé)
- Micro-copy legal ("*consulte regras em douravita.com.br/indica")
- URL / short link
- Selos regulatórios (ANVISA, se aplicável)

## Erros Comuns

1. **Recompensa assimétrica:** se você ganha mais que o amigo (ex: R$ 30 vs R$ 10), percepção vira "vou usar o amigo" — conversão cai. Manter valores idênticos visualmente.
2. **Avatares genéricos/silhuetas:** reduz identificação. Use avatares com personalidade brasileira (diversidade étnica, roupas casuais, expressão sorridente).
3. **CTA vago ("Saiba mais"):** não converte. Precisa ser possessivo e acionável ("Quero meu link", "Gerar meu código").
