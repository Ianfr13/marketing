---
id: F456
template_version: 2.0
name: Last Chance / Expiring Offer
category: E-Commerce & DTC
subcategory: Urgency & Scarcity
industry: multi
ad_type: static
angles:
- urgencia
- fomo
- deadline
- ultima-chance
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
- retargeting-final
- deadline-closing
- inventory-clear
avoid_for:
- cold-audience
- brand-awareness
- premium-luxo-extremo
- evergreen
event_tags:
- last-day
- closing-sale
- final-hours
- countdown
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
    reason: Native — urgência extrema viola diretriz editorial
  - id: taboola_feed_square
    reason: Native — countdown reprovado como retail agressivo
  - id: taboola_midarticle
    reason: Native — formato grita demais
  - id: yt_masthead
    reason: 16:9 — hierarquia vertical de timer + preço quebra
  - id: gdn_leaderboard
    reason: 728x90 — countdown + produto não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — idem
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — timer pequeno ilegível
template_color_defaults:
  BG_PRIMARY: '#0A0A0A'
  BG_SECONDARY: '#991B1B'
  BADGE_BG: '#DC2626'
  ACCENT: '#FACC15'
  ACCENT_2: '#EF4444'
  BADGE_TEXT: '#FFFFFF'
  CTA_BG: '#FACC15'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, dramatic hard key
  light at 45 degrees top, 40% opacity hard shadow (15px blur), subtle red rim light
  on product edges for alert feel
---

# Last Chance / Expiring Offer

Anúncio estático de deadline terminal — countdown timer (ou hora final) grande + selo "ÚLTIMA CHANCE" + produto + CTA transacional. Usar no último dia/hora de oferta, na véspera do Black Friday terminar, em retargeting final antes de cortar a campanha.

## Psicologia

- **Aversão à perda:** janela de fechamento ativa sistema 1 decision-making — cérebro decide rápido para não "perder".
- **Deadline tangível:** ver "23:45:12" contando regressivamente dobra a taxa de conversão vs "oferta por tempo limitado" genérico.

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto #0A0A0A com gradient radial sutil de vermelho (#991B1B → #0A0A0A)
- Texto principal: branco puro (#FFFFFF)
- Countdown/hora: vermelho-alerta #EF4444 ou amarelo #FACC15
- Selo "ÚLTIMA CHANCE": vermelho sólido #DC2626 com texto branco
- Preço: amarelo #FACC15 para impacto
- CTA: amarelo ou branco com texto preto (máximo contraste)

**Tipografia:**
- "ÚLTIMA CHANCE": Montserrat Black caixa alta, kerning tight
- Countdown: fonte display numérica (Druk, Anton, Roboto Mono) 72-96pt
- Preço: Inter Black
- CTA: Inter Bold

**Iluminação do produto:** key light dramático 45° de cima, fill 30%, **hard shadow** para senso de intensidade (blur 15px, 40% opacidade). Rim light vermelho sutil nas bordas do produto para reforçar tom "alerta".

**Fundo:** gradient radial preto→bordô com **5% noise** + partículas/linhas sutis de movimento. Pode ter padrão estroboscópico sutil.

**Saturação:** produto em tom natural; tudo o mais (timer, selo, preço) em cor chapada saturada.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top-center: selo "ÚLTIMA CHANCE" grande em vermelho sólido
2. Countdown gigante centralizado (HH:MM:SS) em vermelho ou amarelo, fonte mono
3. Produto hero pequeno à esquerda-inferior
4. À direita: preço amarelo grande + pequena linha "preço de hoje"
5. Badge "TERMINA HOJE" top-right (rotação -5°)
6. CTA retangular base: "COMPRAR AGORA" em amarelo com texto preto
7. Micro-copy "após o prazo volta a R${X}" abaixo do CTA

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: Selo "ÚLTIMA CHANCE"
- 25-50%: Countdown gigante centralizado ocupando protagonismo
- 50-70%: Produto hero + preço amarelo
- 70-85%: Micro-copy do "volta a R$X"
- 85-95%: CTA full-width amarelo

**16:9:** NÃO SUPORTADO. Countdown dominante exige altura. Usar F121 (Price-Drop) em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a dramatic Last-Chance / Expiring-Offer ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout, high-urgency):
- Background: {BG_PRIMARY} with subtle radial gradient glow from {BG_SECONDARY} at the center fading to black, plus 5% film grain texture, no banding, with faint diagonal streak light patterns
- Top-center: {BADGE_BG} rectangular tag with white Montserrat Black uppercase text "ÚLTIMA CHANCE", kerning tight, 2-3 degree tilt
- Center: massive countdown timer display "{COUNTDOWN_TIME}" in monospace Druk / Roboto Mono style, rendered in {ACCENT} (or {ACCENT_2}), 88pt size, dominant visual element, with small labels "HORAS : MINUTOS : SEGUNDOS" underneath in Inter Medium white
- Lower-left (30% width): {HERO_SCENE}
- Lower-right: {ACCENT} price "{CURRENCY_SYMBOL}{NEW_PRICE}" in Inter Black 64pt, with tiny white label "preço de hoje" above it
- Top-right corner: circular {BADGE_BG} badge with {BADGE_TEXT} bold text "{DEADLINE_TAG}" (e.g. "TERMINA HOJE"), rotated -5 degrees
- Bottom center: {CTA_BG} rectangular CTA button with black Inter Bold text "{CTA_TEXT}"
- Below CTA: small white 70% opacity micro-copy "{POST_DEADLINE_PRICE_LINE}" (e.g. "depois volta a {CURRENCY_SYMBOL}{ORIGINAL_PRICE}")

STYLE:
- Dramatic high-stakes urgency aesthetic, late-night-infomercial energy elevated to premium
- High contrast black + yellow/red color scheme, scroll-stopping at thumbnail
- All text elements use solid flat colors with correct spelling mandatory
- Only the product has photographic lighting — all UI, countdown, and badges are flat typography
- Countdown numbers must be crisp and readable (monospace)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Countdown timer
2. "ÚLTIMA CHANCE" tag
3. Price
4. CTA
5. Product hero
6. Deadline tag badge
7. Post-deadline micro-copy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-25%): Red "ÚLTIMA CHANCE" tag centered
- Middle-upper (25-50%): Massive countdown timer centered, yellow mono font
- Middle (50-70%): Product hero small + yellow price below it
- Lower-middle (70-85%): Post-deadline micro-copy white 70% opacity
- Lower (85-95%): Yellow CTA button full-width with black text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with gold label, dramatic lighting"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/fashion/tech) |
| `PRODUCT_STYLE` | sim | — | `"urgent-dramatic"` (urgent-dramatic/premium-dark) |
| `COUNTDOWN_TIME` | sim | — | `"05:23:47"` / `"23:45:12"` |
| `NEW_PRICE` | sim | — | `"89"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` / `"€"` |
| `DEADLINE_TAG` | sim | `"TERMINA HOJE"` | `"24H"` / `"SÓ ATÉ MEIA-NOITE"` |
| `POST_DEADLINE_PRICE_LINE` | não | — | `"depois volta a R$ 149"` |
| `CTA_TEXT` | não | `"COMPRAR AGORA"` | `"GARANTIR"` / `"NÃO PERDER"` |
| `TONE` | sim | `"urgent-dramatic"` | `"urgent-dramatic"` / `"aggressive"` / `"final-hours"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (urgência terminal):**
```
5 horas. 🚨

É o que sobra da oferta de Creatina Douravita 300g por R$ 89.

À meia-noite volta a R$ 149.

Se você já pensou em começar, é agora.
```

**Primary Text — Variação B (deadline factual):**
```
Depois de hoje, R$ 60 a mais.

Creatina Douravita 300g — R$ 89 até meia-noite.
R$ 149 a partir de amanhã.

Sua escolha.
```

**Primary Text — Variação C (curto):**
```
⏳ Oferta termina à meia-noite.
Creatina Douravita R$ 89.

Pega. 👆
```

**Título do anúncio (headline):**
- A: `Até meia-noite — R$ 89`
- B: `Última chance: R$ 89`
- C: `Termina hoje`

## Variações A/B do Formato

1. **V1 — Fundo Amarelo Alto:** troque fundo preto por amarelo #FACC15 + texto preto + countdown preto. Alta visibilidade no feed, quebra com o padrão escuro. Reduz "prestígio" mas aumenta CTR em feed saturado.
2. **V2 — Estoque em Vez de Tempo:** substitua countdown por "ÚLTIMAS 14 UNIDADES" — usar quando a urgência é estoque (não tempo). Mais defensável legalmente se tempo for manipulável.
3. **V3 — Split "Hoje vs Amanhã":** divida frame em 2 — metade esquerda "HOJE R$89"; metade direita "AMANHÃ R$149". Clareza máxima, menos drama — usar para audiência calma.

## Compliance (BR)

- **CDC + Art. 37:** preço "depois volta a R$ 149" tem que refletir o preço real que voltará a ser praticado. Senão = enganoso.
- **Meta Ads:** countdowns são aprovados, mas "última chance" recorrente (toda semana) é detectado e bloqueado. Usar só em deadline real.
- **Timer estático no ad:** deixar claro na caption que "horário pode variar por fuso" — evitar timer que "nunca acaba".
- **Produto saúde (Douravita):** sem claim terapêutico — foco em preço e prazo.

## Export Specs

- Formato: PNG obrigatório (countdown numeric precisa nitidez absoluta)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F456-{produto-slug}-last-chance-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code
- Logo da marca em miniatura
- Timer dinâmico (se houver, atualizar via feed ou trocar criativo por hora)
- Termos legais ("*oferta válida até 23h59 de DD/MM")
- URL curto

## Erros Comuns

1. **Countdown pequeno:** timer é o elemento-chave. Se não ocupa 30-40% da altura, perde o gatilho.
2. **Sem "depois volta a R$X":** sem preço pós-deadline, cérebro não quantifica o "que perco se esperar". Sempre ancorar o "amanhã".
3. **Uso abusivo (toda semana):** Meta e audiência detectam — CTR colapsa após 3-4 repetições. Reservar para deadlines reais.
