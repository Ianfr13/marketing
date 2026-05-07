---
id: F140
template_version: 2.0
name: Exit Intent / Last Chance Offer
category: E-Commerce & DTC
subcategory: Retargeting & Recovery
industry: multi
ad_type: static
angles: [retargeting, urgencia, ultima-chance, cart-abandonment, fomo]
funnel_stages: [bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [cart-recovery, retargeting, win-back, flash-recovery]
avoid_for: [premium-luxo, b2b-enterprise, cold-audience, brand-awareness]
event_tags: [cart-abandonment, retargeting, flash-sale, last-chance]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Tom agressivo de ultima-chance viola diretrizes editoriais native" }
    - { id: taboola_feed_square,    reason: "Countdown/urgencia explicita nao passa em native" }
    - { id: taboola_midarticle,     reason: "Parece retail promocional, nao native content" }
    - { id: yt_masthead,            reason: "Formato 16:9 dilui impacto da urgencia vertical" }
    - { id: gdn_leaderboard,        reason: "728x90 - texto de urgencia nao cabe legivel" }
    - { id: gdn_mobile_banner,      reason: "320x50 - sem espaco para countdown + CTA" }
    - { id: gdn_large_mobile,       reason: "320x100 - idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res desktop derruba legibilidade do timer" }
---

# Exit Intent / Last Chance Offer

Criativo de retargeting para audiencia que visitou o site, adicionou ao carrinho ou abandonou checkout — reforca escassez temporal ("ultima chance") com countdown, selo de urgencia e oferta unica. Usar apos 24-72h do abandono para reverter carrinhos frios.

## Psicologia

- **Loss Aversion + Commitment:** quem ja demonstrou interesse sente perda dobrada ao ver que a janela esta fechando; a expressao "ultima chance" aciona o bias de comprometimento.
- **Escassez temporal explicita:** countdown visivel (mesmo que estatico na imagem) reduz a latencia de decisao — cerebro trata prazo como ameaca.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente radial preto (#0A0A0A) para vermelho-sangue (#7F1D1D) — sensacao de "atencao"
- Faixa de alerta: amarelo sinal (#FACC15) com texto preto
- Headline: branco puro (#FFFFFF)
- Countdown/timer: vermelho brilhante (#EF4444) com glow sutil
- CTA: branco (#FFFFFF) com texto preto sobre botao piscante

**Tipografia:**
- Headline "ULTIMA CHANCE": Anton ou Impact, caixa alta, condensada, tracking -2%
- Countdown: IBM Plex Mono Bold — estetica de placar/timer
- Body: Inter SemiBold

**Iluminacao do produto:** rim light vermelho (45° esquerda) + fill frio (-45° direita) simulando "alerta". Drop shadow preto 40% opacidade, 30px blur, angulo 90°.

**Fundo:** gradiente radial com 4% noise; halo luminoso ao redor do produto para contraste em feed dark-mode.

**Efeitos:** faixa diagonal "LAST CHANCE" rotacionada -15° no topo, leve emboss para parecer selo carimbado.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal):**
1. Top: faixa diagonal amarela "ULTIMA CHANCE" cruzando canto superior direito (-15°)
2. Upper-left: headline em 2 linhas ("SUA CESTA\nEXPIRA EM...")
3. Center-left: countdown digital grande (HH:MM:SS) em fonte mono vermelha
4. Center-right: produto hero inclinado 10° com halo luminoso
5. Lower-center: preco + economia destacada em pill amarela
6. Bottom: CTA branco full-width "FINALIZAR AGORA"

**9:16 (vertical):**
- Top 15%: faixa "ULTIMA CHANCE" horizontal amarela
- 15-30%: headline "SUA OFERTA EXPIRA"
- 30-55%: produto hero centralizado
- 55-75%: countdown em destaque maximo
- 75-88%: preco + economia
- 88-100%: CTA dentro da safe zone

**16:9:** NAO SUPORTADO. Hierarquia vertical do countdown nao sobrevive ao wide. Usar F125 ou gerar versao customizada.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-tension Exit-Intent / Last-Chance Offer ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: radial gradient from deep black #0A0A0A at edges to blood red #7F1D1D at center, with subtle 4% film grain overlay, no banding
- Top-right diagonal banner (-15 degrees rotation): bright yellow #FACC15 stripe with bold black text "{URGENCY_TAG}" in condensed caps, slight emboss shadow
- Top-left: headline "{HEADLINE}" in white bold uppercase, Anton style, max 2 lines, tight tracking
- Center-left: countdown display "{COUNTDOWN}" in IBM Plex Mono Bold, bright red #EF4444 with soft red glow, mimicking a stadium timer, zero pixel-perfect segments
- Center-right (40% width): photorealistic {PRODUCT_HERO_VISUAL}, studio lighting with red rim light from 45-degree left and cool fill light from -45-degree right, subtle white halo ring around the product, product tilted 10 degrees for dynamism, hard drop shadow beneath at 90-degree angle with 40% opacity
- Mid-lower zone: price pill in yellow #FACC15 with black bold text "{PRICE_DISPLAY}" and smaller black strikethrough of {OLD_PRICE}
- Bottom: full-width white CTA button with black bold text "{CTA_TEXT}", flat clean typography, no icon inside button

STYLE:
- High-contrast urgent commercial design, cinematic red-and-black palette
- Every text element in solid flat color with correct spelling mandatory
- Only product has photographic lighting, all UI elements are flat vector style
- Scroll-stopping in dark-mode feeds, legible at 200px thumbnail
- Premium product presentation despite aggressive urgency framing
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Countdown display
2. Product hero
3. Headline
4. Urgency banner
5. CTA
6. Price pill

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top band (10-18%): horizontal yellow urgency banner with "{URGENCY_TAG}" centered
- 18-30%: headline "{HEADLINE}" centered, white bold uppercase
- 30-55%: product hero centered and enlarged, same rim-light specs
- 55-75%: countdown "{COUNTDOWN}" dominant center with red glow
- 75-88%: price pill with strikethrough old price
- 88-95%: full-width CTA button "{CTA_TEXT}"

Everything else (style, palette, lighting, typography) identical to base.
```

## Variáveis

| Variavel | Obrigatoria | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with gold foil label, premium supplement aesthetic"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium"` |
| `HEADLINE` | sim | — | `"SUA CESTA\nEXPIRA EM"` |
| `URGENCY_TAG` | sim | `"ULTIMA CHANCE"` | `"ULTIMA CHANCE"` / `"SO HOJE"` |
| `COUNTDOWN` | sim | — | `"02:14:38"` |
| `PRICE_DISPLAY` | sim | — | `"R$ 89"` |
| `OLD_PRICE` | nao | — | `"R$ 149"` |
| `CTA_TEXT` | nao | `"FINALIZAR AGORA"` | `"RECUPERAR CARRINHO"` |
| `TONE` | sim | `"urgent"` | `"urgent"` / `"aggressive"` / `"empathetic-urgent"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_ACCENT_OVERRIDE` | nao | — | `"#1E3A8A"` (substitui vermelho) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variacao A (perda explicita):**
```
Vimos que voce quase levou a Creatina Douravita hoje.

Guardamos o desconto de 40% por mais algumas horas — depois o preco volta.

Seu carrinho esta salvo. Basta finalizar.
```

**Primary Text — Variacao B (empatia + urgencia):**
```
Sabemos que a vida corre.

Por isso estendemos sua reserva por mais 3h.
R$ 89 em vez de R$ 149. Carrinho ativo, so conferir no checkout.

Depois disso nao conseguimos segurar mais.
```

**Primary Text — Variacao C (direta):**
```
Seu carrinho expira hoje.

Creatina 300g por R$ 89 (antes R$ 149).
Finaliza antes da meia-noite e leva.
```

**Titulo do anuncio (headline):**
- A: `Seu carrinho expira em 3h`
- B: `Ultima chance: R$ 60 OFF`
- C: `Reservamos sua oferta`

## Variações A/B do Formato

1. **V1 — Countdown branco sobre preto puro:** remova o gradiente vermelho, use fundo preto solido + countdown branco com outline vermelho. Percepcao menos "promocional", mais "premium last call".
2. **V2 — Polaroid do produto:** produto hero dentro de moldura polaroid inclinada, como se alguem tivesse tirado uma foto rapida do "item perdido". Emocional, bom para retargeting quente.
3. **V3 — Split dividido por timer:** linha tracejada diagonal separa metade esquerda (produto + carrinho abandonado visual) da metade direita (countdown + CTA). Reforca a narrativa de "momento de decisao".

## Compliance (BR)

- **CDC + Art. 37:** o countdown nao pode ser ficticio — se expirar e reativar sempre, e propaganda enganosa. Rodar em windows reais (3h, 24h, 48h) por usuario.
- **Meta Ads:** tom agressivo + countdown podem acionar revisao manual. Evitar palavras como "ACABA HOJE" se o carrinho ainda existe amanha.
- **Produto saude (Douravita):** suplementos nao podem prometer resultado no criativo de urgencia — manter texto focado em preco/disponibilidade.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso max: 1 MB
- DPI: 72
- Nome do arquivo: `F140-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Countdown dinamico real (overlay via video ou template dinamico de ads tool)
- Logo da marca em miniatura
- URL / short link
- Selos regulatorios (ANVISA, ABNT)
- Micro-copy de garantia ("*7 dias para trocar")
- Seta/icone do CTA (frequentemente torta)

## Erros Comuns

1. **Countdown estetico sem logica:** mostrar "00:14:38" em todos os usuarios quebra credibilidade — calibrar por segmento de retargeting.
2. **Desconto menor que o visto no site:** se o retargeting oferece o mesmo preco que o usuario viu, nao ha motivo para voltar — sempre adicionar diferencial (frete, brinde, desconto extra).
3. **CTA passivo:** "Saiba mais" mata conversao em BOFU. Usar verbos de finalizacao: "Finalizar", "Recuperar", "Garantir".
