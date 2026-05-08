---
id: F291
template_version: 2.0
name: Crypto Price / Bull Run
category: Finance
subcategory: Crypto — Preço & Ciclo de Alta
industry: finance
ad_type: static
angles:
- fomo
- urgencia
- oportunidade
- ciclo-alta
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- retargeting
- captacao-trader
- evento-sazonal
avoid_for:
- cold-audience-conservadora
- 55-plus-sem-cripto-literacy
- luxo-tradicional
event_tags:
- halving
- bull-run
- ath
- altcoin-season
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
    supported: true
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
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: fb_marketplace
    reason: Marketplace proíbe anúncios de ativos financeiros especulativos
  - id: taboola_feed_thumbnail
    reason: Native — FOMO cripto viola diretriz editorial
  - id: taboola_feed_square
    reason: Idem — claims de % de alta são reprovados
  - id: taboola_midarticle
    reason: Idem
  - id: gdn_leaderboard
    reason: 728x90 — gráfico + preço não cabem legíveis
  - id: gdn_mobile_banner
    reason: 320x50 — impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — perde legibilidade do gráfico
template_color_defaults:
  BG_PRIMARY: '#0A0A0F'
  BG_SECONDARY: '#0F1B2E'
  BG_PRIMARY_2: '#00F0A0'
  BG_SECONDARY_2: '#E63946'
  TEXT_PRIMARY: '#FFFFFF'
  ACCENT: '#00F0A0'
  CTA_BG: '#00F0A0'
  CTA_TEXT: '#FFFFFF'
---

# Crypto Price / Bull Run

Anúncio estático com gráfico de alta dominante (candlestick ou linha subindo), preço atual do ativo em destaque, % de alta em verde, logo da cripto visível. Usar durante ciclos de alta reconhecidos (bull run, halving, ATH) para captar trader ativo e investidor entrante com FOMO.

## Psicologia

- **FOMO visível:** gráfico em alta + % verde ativam circuito de "estou perdendo isso agora" — principal driver de decisão em cripto.
- **Autoridade de dashboard:** visual inspirado em trading terminal (Binance/Coinbase) sinaliza "este é o lugar certo, não brincadeira".

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto profundo (#0A0A0F) com gradiente radial sutil em azul-marinho (#0F1B2E)
- Gráfico de alta (candlesticks / linha): verde-bull (#00F0A0) para velas positivas, vermelho sutil (#E63946) para velas negativas
- Preço principal: branco (#FFFFFF) dominante
- % de alta: verde-bull (#00F0A0) em destaque
- Logo da cripto: cor oficial do token (BTC laranja #F7931A, ETH cinza #627EEA, SOL verde-roxo gradient)
- CTA: verde-bull sólido ou amarelo (#FFD60A) para máximo contraste

**Tipografia:**
- Preço: mono bold (JetBrains Mono Bold, Söhne Mono Bold) — 80-130pt
- % alta: mono bold — 40-60pt
- Headline: sans-serif geométrica (Space Grotesk, Neue Haas Grotesk Display) — 30-38pt
- Ticker/símbolo: mono caixa alta — 24-32pt
- CTA: Inter Bold caixa alta

**Iluminação:** puramente digital — sem produto físico. Glow/emissive nos gráficos (linhas de luz), não shadows.

**Sombra:** gráficos com glow verde 30px blur 40% opacidade. Zero drop shadow tradicional.

**Fundo:** grid sutil (10% opacidade), opcional starfield de partículas tipo "trading terminal". 4% noise.

**Saturação:** acentos neon saturados (verde bull); fundo dark neutro.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Fundo: gráfico candlestick/linha ocupando 60-70% do frame, ascendente da base-esquerda para topo-direita
2. Top-left: headline em 2 linhas
3. Top-right: logo da cripto + ticker "BTC" / "ETH"
4. Centro-direita: preço atual GIGANTE em branco "US$ 67.832"
5. Abaixo do preço: "+12.4% 24h" em verde-bull com ícone de seta subindo
6. Bottom-right: CTA pílula verde
7. Bottom-left: micro-disclaimer "Alta volatilidade. Não é recomendação."

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: headline + ticker no canto superior direito
- 15-45%: preço gigante centralizado "US$ 67.832" + "+12.4%" abaixo
- 45-75%: gráfico de alta full-width
- 75-88%: CTA pílula verde full-width
- 88-100%: micro-disclaimer de risco

**16:9 (wide — yt_masthead):** SUPORTADO. Layout horizontal de dashboard: gráfico toma toda largura de fundo; preço + % em overlay à direita; headline + CTA à esquerda.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a trading-terminal style Crypto Bull Run ad in {ASPECT_RATIO} aspect ratio for {PLATFORM_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with subtle radial gradient to {BG_SECONDARY}, thin grid pattern overlay at 10% opacity, scattered star-like particles, 4% film grain to prevent banding in darks
- Primary background element: ascending candlestick chart or line chart occupying 60-70% of the frame, rising from bottom-left to top-right, green bull candles {BG_PRIMARY_2} dominant, occasional red wicks {BG_SECONDARY_2} for realism, with emissive glow on line/wicks (30px blur, 40% opacity)
- Top-left: headline "{HEADLINE}" in geometric sans-serif (Space Grotesk / Neue Haas Grotesk Display), {TEXT_PRIMARY}, 2 lines max
- Top-right: abstract circular token logo representing {CRYPTO_NAME} in its canonical color "{TOKEN_COLOR_HEX}", next to ticker symbol "{CRYPTO_TICKER}" in mono bold uppercase white
- Center-right: MASSIVE current price "{CURRENCY_SYMBOL} {CURRENT_PRICE}" in mono bold typography (JetBrains Mono Bold), pure white, occupying 30-35% of image height, zero shadow, crisp flat typography
- Just below the price: percentage change "+{PERCENT_CHANGE}% {TIMEFRAME}" in green-bull {ACCENT} mono bold, with upward arrow icon ↑, large and prominent
- Bottom-right: rounded pill CTA button in green-bull {CTA_BG} with black bold uppercase text "{CTA_TEXT}"
- Bottom-left: tiny disclaimer "{RISK_DISCLAIMER}" in white 50% opacity

STYLE:
- Dark trading terminal aesthetic — Binance / Coinbase Pro visual language
- Chart is the emotional anchor — must feel alive, not decorative
- Everything emissive (glow over shadow) — elements feel lit from within
- Numbers render precisely, currency and percentage formatting correct
- All text uses solid flat colors, correct spelling mandatory
- Token logo abstracted — never reproduce official crypto project logos exactly (avoid trademark)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Current price with token ticker
2. Percentage change with up arrow
3. Ascending chart
4. Headline
5. CTA button
6. Risk disclaimer (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (12-22%): Headline + small ticker+logo in upper-right corner
- Upper-middle (22-45%): Massive current price centered, percentage change in green below with up arrow
- Middle (45-75%): Ascending chart filling width, candlesticks or line
- Lower (75-88%): Full-width green-bull rounded pill CTA
- Bottom (88-98%): Risk disclaimer

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (YouTube Masthead)

```
Replace COMPOSITION with wide trading-dashboard layout:
- Full background: ascending chart spanning entire width
- Left 35%: headline (top), CTA pill (bottom)
- Right 35%: ticker+logo (top), massive price (middle), percentage change (below price)
- Center 30%: negative space with chart visible
- Risk disclaimer along bottom edge

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PLATFORM_NAME` | sim | — | `"Mercado Bitcoin"` / `"Binance BR"` |
| `PRODUCT_STYLE` | sim | `"dark-trader"` | `"dark-trader"` / `"retro-terminal"` / `"clean-fintech"` |
| `PRODUCT_CATEGORY` | sim | `"crypto-exchange"` | `"crypto-exchange"` / `"wallet"` / `"broker"` |
| `CRYPTO_NAME` | sim | — | `"Bitcoin"` |
| `CRYPTO_TICKER` | sim | — | `"BTC"` |
| `TOKEN_COLOR_HEX` | sim | — | `"#F7931A"` (BTC) / `"#627EEA"` (ETH) |
| `CURRENT_PRICE` | sim | — | `"67.832"` |
| `CURRENCY_SYMBOL` | sim | `"US$"` | `"US$"` / `"R$"` |
| `PERCENT_CHANGE` | sim | — | `"12.4"` |
| `TIMEFRAME` | sim | `"24h"` | `"24h"` / `"7d"` / `"30d"` |
| `HEADLINE` | sim | — | `"Bitcoin\nem nova máxima."` |
| `TONE` | sim | `"urgencia-fomo"` | `"urgencia-fomo"` / `"analitico"` / `"educacional"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"Comprar BTC"` | `"Começar"` / `"Ver Cotação"` |
| `RISK_DISCLAIMER` | sim | `"Cripto: alto risco. Não é recomendação de investimento."` | `"Volatilidade elevada. Estude antes de investir."` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#FFD60A"` (acento amarelo exchange) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (FOMO / urgência):**
```
Bitcoin a US$ 67.832. +12,4% em 24h.

Quem esperou 2 anos pra entrar "quando desse certo" ainda está esperando.
Quem começou a comprar R$ 50 por semana em 2023 hoje está realizando.

Compre Bitcoin no Mercado Bitcoin — a partir de R$ 1.
```

**Primary Text — Variação B (educacional / contexto):**
```
O ciclo de alta do Bitcoin geralmente dura 12-18 meses após o halving. Estamos no mês 8.

Historicamente, 70% do movimento acontece nos últimos 4 meses. Não é garantia — é padrão.

Estude. Decida. Compre pelo app.
```

**Primary Text — Variação C (direta):**
```
BTC +12% em 24h.

App grátis. Compra a partir de R$ 1. PIX instantâneo.
```

**Título do anúncio (headline):**
- A: `Bitcoin em nova máxima`
- B: `BTC +12,4% em 24h`
- C: `Compre Bitcoin a partir de R$ 1`

## Variações A/B do Formato

1. **V1 — Dashboard retro-terminal:** substitua estética moderna por terminal anos 80 com fonte monoespaçada tipo IBM, tela verde-fósforo sobre preto. Nicho de traders hardcore / cypherpunks.
2. **V2 — Portfolio multi-ativo:** em vez de 1 cripto, mostre 3 tokens lado a lado com preço + %. Diversificação como mensagem. Funciona em campanhas educacionais de altcoin season.
3. **V3 — Heatmap em vez de gráfico:** substitua chart por heatmap de mercado (vermelho/verde em grid). Visual reconhecível pra quem vive no CoinMarketCap.

## Compliance (BR)

- **CVM Resolução 175/2022 + Lei 14.478/2022:** anúncio de cripto deve incluir aviso de risco explícito. Nunca prometer retorno, nunca chamar de "investimento garantido". Termos como "oportunidade única" são marginais — usar "ativo de alto risco".
- **Meta Ads — política cripto:** apenas anunciantes com autorização "crypto ads" podem veicular. Exige verificação de jurisdição e da exchange. Ad de token individual (altcoin desconhecida) é normalmente reprovado.
- **CDC Art. 37:** % de alta deve referir-se a período declarado e ser verificável no momento da veiculação (caduca rápido — idealmente criar ad com "dados de [data]" e atualizar semanalmente).
- **Receita Federal / IN 1888:** embora não afete diretamente o ad, lembrar o usuário de declaração fiscal quando relevante no landing.

## Export Specs

- Formato: PNG (preferido para nitidez em pretos profundos) ou JPG 95% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F291-{cripto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo oficial da exchange (não usar o do token — trademark)
- QR code para app
- Seta do CTA
- Selo CVM / autorização de atuação
- Termos legais completos (disclaimers de risco longos)
- URL / short link
- Timestamp de cotação ("dados de DD/MM/YY HH:mm")

## Erros Comuns

1. **Dados desatualizados:** preço de cripto muda por minuto. Rodar ad com cotação de 3 semanas atrás é reprovação + reputação. Fixar timestamp em overlay e atualizar em cadência semanal.
2. **Logo oficial do token:** reproduzir logo do Bitcoin/Ethereum tal qual viola trademark. Usar abstração circular com cor canônica, nunca o símbolo exato.
3. **Promessa de ganho:** "ganhe X% em 30 dias" = reprovação CVM + Meta + risco de ação civil pública. Manter linguagem descritiva do passado, nunca preditiva.
