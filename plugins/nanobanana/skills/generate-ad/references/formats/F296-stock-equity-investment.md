---
id: F296
template_version: 2.0
name: Stock/Equity Investment
category: Fintech, Crypto & Invest
subcategory: Brokerage & Investing
industry: finance
ad_type: static
angles: [oportunidade, democratizacao, autoridade-grafico, low-entry]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [app-install, lead-gen, conversao-abertura-conta, onboarding]
avoid_for: [hot-audience-reativacao, premium-hnw, b2b-enterprise]
event_tags: [ipo-lancamento, pre-earnings, volatilidade-mercado]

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
    - { id: taboola_feed_thumbnail, reason: "Native — tickers e gráficos violam editorial" }
    - { id: taboola_feed_square,    reason: "Native — promessa de retorno é red flag" }
    - { id: taboola_midarticle,     reason: "Native — ativo financeiro exige contexto regulatório" }
    - { id: yt_masthead,            reason: "16:9 — gráfico de linha perde impacto quando horizontalizado" }
    - { id: gdn_leaderboard,        reason: "728x90 — impossível acomodar gráfico + ticker + CTA" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — tickers viram ilegíveis" }
---

# Stock/Equity Investment

Anúncio estático que promove abertura de conta em corretora ou compra da primeira ação/ETF. Mostra um gráfico de linha ascendente, ticker destacado, retorno percentual e call para começar com valor baixo. Usar para democratizar investimento e capturar primeira conta.

## Psicologia

- **Autoridade Visual do Gráfico:** linha subindo a 45° ativa leitura de "crescimento" antes de qualquer palavra — o cérebro interpreta o gráfico como prova de oportunidade.
- **Democratização + Low Entry:** "comece com R$ 1" remove barreira de capital e ativa FOMO de deixar dinheiro parado sem render.

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto profundo (#0A0A0F) ou gradiente navy→preto (#0F172A → #020617)
- Linha do gráfico: verde mercado (#22C55E) com glow sutil
- Ticker/símbolo: branco (#FFFFFF) em fonte mono ou display
- Percentual positivo: verde (#22C55E) com seta para cima
- CTA: verde corretora (#10B981) ou amarelo destaque (#FBBF24)
- Acento: roxo tech (#8B5CF6) se for cripto/inovação

**Tipografia:**
- Ticker: mono bold (JetBrains Mono Bold, IBM Plex Mono)
- Percentual e preço: display tabular bold (Space Grotesk Bold)
- Headline: Montserrat Bold caixa alta
- Body: Inter Regular
- CTA: Inter SemiBold caixa alta

**Iluminação do produto:** sem produto físico — se houver mockup de app com a tela de trade, usar inclinação 15° no eixo Y, iluminação ambiente leve, drop shadow a 45° blur 30px opacidade 30%.

**Fundo:** preto com grid sutil estilo terminal Bloomberg (linhas 1px cinza #1F2937 opacidade 15%, espaçamento 40px). Partículas de luz esverdeada ao redor do gráfico como glow.

**Saturação:** alta no verde do gráfico e CTA; fundo baixa saturação. Contraste máximo.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top-left: Ticker em destaque "PETR4" ou "NASDAQ:AAPL" em mono bold branco
2. Top-right: percentual "+24,7%" em verde com seta ▲ e período "(12M)"
3. Centro-meio (50-70% da largura): linha de gráfico ascendente estilizada, glow verde, pontos-chave sinalizados
4. Abaixo do gráfico: preço atual "R$ 38,92" em display bold
5. 75-85%: Headline "COMECE A INVESTIR\nCOM R$ 1"
6. Base: CTA verde "ABRIR CONTA GRÁTIS"
7. Top-left selo opcional "0 CORRETAGEM" em faixa

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: 250px topo e base
- Top 12-22%: Ticker + percentual lado a lado
- 22-55%: Gráfico linha grande centralizado, ocupando 80% da largura
- 55-65%: Preço atual em destaque
- 65-80%: Headline
- 80-90%: CTA full-width
- 90-100%: Selo de corretagem zero

**16:9:** NÃO SUPORTADO. Gráfico de linha fica esticado e perde verticalidade do movimento. Usar F125 horizontal ou F297 (variação wide).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a stock investment ad in {ASPECT_RATIO} aspect ratio for {BROKERAGE_NAME}.

COMPOSITION (horizontal UI-first layout):
- Background: deep black #0A0A0F with subtle Bloomberg-style grid pattern of 1px dark gray lines at 15% opacity spaced every 40px, plus faint green glow emanating from the chart area
- Top-left (10-22% from top): ticker symbol "{TICKER}" in white JetBrains Mono Bold large, with smaller company name "{COMPANY_NAME}" underneath in white Inter Regular
- Top-right (10-22% from top): performance indicator "+{PERFORMANCE_PERCENT}%" in bright green #22C55E with upward triangle arrow icon, and period label "({PERIOD})" in smaller gray text
- Center (28-62% height): stylized ascending line chart in bright green #22C55E with soft glow halo around the line, line thickness 4px, with 2-3 key data points marked with small circles, horizontal axis implied, minimal gridlines
- Below chart (64-74%): current price "{CURRENCY_SYMBOL}{CURRENT_PRICE}" in white Space Grotesk Bold large, tabular digits
- Middle-bottom (75-85%): headline "{HEADLINE}" in white Montserrat Bold uppercase, max 2 lines
- Bottom center (87-95%): rectangular CTA button rounded 12px, green #10B981 fill, white bold uppercase text "{CTA_TEXT}"
- Top-left pill badge (above ticker): "{ZERO_FEE_BADGE}" in yellow #FBBF24 with black text, small

STYLE:
- Bloomberg terminal aesthetic meets modern mobile brokerage (XP/Rico/Nubank Invest)
- All UI elements flat, no photographic lighting
- Chart line has subtle green glow, otherwise flat typography
- All text solid flat colors with correct spelling mandatory
- High contrast, premium fintech feel, never cheesy
- No dollar sign icons, no stacks of cash, no bulls/bears clichés
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Ticker + performance percent
2. Chart line
3. Headline
4. CTA
5. Current price
6. Zero fee badge

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (12-22%): Ticker left, performance percent right, same row
- Upper-middle (22-55%): Chart centered, 80% width, larger glow
- Middle (55-68%): Current price centered
- Lower-middle (68-82%): Headline
- 82-92%: Full-width CTA button
- Bottom strip (92-100%): Zero fee pill badge

Everything else (palette, typography, chart style) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BROKERAGE_NAME` | sim | — | `"XP Invest"` |
| `TICKER` | sim | — | `"PETR4"` |
| `COMPANY_NAME` | sim | — | `"Petrobras PN"` |
| `PRODUCT_CATEGORY` | sim | `"brokerage"` | `"brokerage"` / `"etf-fund"` / `"crypto-exchange"` |
| `PRODUCT_STYLE` | sim | `"modern-fintech"` | `"modern-fintech"` / `"premium-private"` / `"beginner-friendly"` |
| `PERFORMANCE_PERCENT` | sim | — | `"24,7"` (positive only in this format) |
| `PERIOD` | sim | `"12M"` | `"12M"` / `"6M"` / `"YTD"` |
| `CURRENT_PRICE` | sim | — | `"38,92"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `HEADLINE` | sim | — | `"COMECE A INVESTIR\nCOM R$ 1"` |
| `CTA_TEXT` | sim | `"ABRIR CONTA GRÁTIS"` | `"COMEÇAR A INVESTIR"` |
| `ZERO_FEE_BADGE` | não | `"0 CORRETAGEM"` | `"0 TAXA POR 90 DIAS"` |
| `TONE` | sim | `"confident-terminal"` | `"confident-terminal"` / `"friendly-beginner"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoridade + democratização):**
```
18,4% nos últimos 12 meses. E você fora.

IVVB11 replica as 500 maiores empresas do mundo — Apple, Microsoft, Nvidia — e hoje a cota custa menos que um tanque de gasolina.

Abra sua conta em 5 minutos. Corretagem zero.
```

**Primary Text — Variação B (simplicidade):**
```
Você não precisa entender bolsa pra começar a investir.

Com R$ 1 você já compra sua primeira fração de ETF. Com R$ 50 você já tem uma carteira.

A gente explica o resto no app.
```

**Primary Text — Variação C (FOMO elegante):**
```
A poupança rendeu 6,1% em 2024.

O mesmo dinheiro no S&P 500 rendeu 18%. Em dólar.

Dá pra mudar isso em 5 minutos pelo celular.
```

**Título do anúncio (headline):**
- A: `Comece com R$ 1 no IVVB11`
- B: `+18% em 12 meses — S&P 500 BDR`
- C: `ETF do S&P 500 no seu celular`

## Variações A/B do Formato

1. **V1 — Fundo branco light:** inverter para fundo branco (#FAFAFA) com linha verde e ticker preto. Aparência de relatório Morningstar — mais sóbrio, funciona pra audiência acima de 45 anos.
2. **V2 — Candlestick em vez de linha:** trocar linha por velas japonesas das últimas 30 sessões. Aparência mais técnica — atrai audiência que já opera, pior pra iniciantes.
3. **V3 — Com mockup de app:** adicionar smartphone mostrando a tela da corretora à direita do gráfico. Humaniza o produto e reduz fricção de imaginar o uso.

## Compliance (BR)

- **CVM Res. 35/21:** publicidade de investimentos exige aviso de "rentabilidade passada não garante rentabilidade futura" — aplicar em overlay no link ou pós-roll.
- **Meta Ads + CVM:** categoria "financial products" exige verificação de anunciante no BR; corretora precisa constar na CVM.
- **Douravita context:** se a marca não é corretora, usar como parceria de afiliado ou co-marketing com corretora regulada — nunca simular ser a própria corretora.

## Export Specs

- Formato: PNG (gráfico com detalhes finos) ou JPG 95% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F296-{corretora-slug}-{ticker}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Não incluir no prompt — overlay via Figma/Canva:
- Seta/ícone do CTA
- Disclaimer CVM em fonte pequena ("*rentabilidade passada não garante futura")
- Logo da corretora em miniatura
- URL/deep link
- Selos regulatórios (CVM, BSM)
- QR code do app store

## Erros Comuns

1. **Percentual fictício/inflado:** nunca mostrar "+200%" — ativa filtro automático de scam no Meta e perde confiança. Manter em faixa crível (8-35%).
2. **Gráfico genérico tipo stock-photo:** linha sem contexto de ticker parece cripto-scam. Sempre amarrar ticker real + período.
3. **CTA genérico ("Saiba mais"):** formato é lead-gen, CTA precisa ser transacional ("Abrir Conta", "Começar a Investir", "Baixar App").
