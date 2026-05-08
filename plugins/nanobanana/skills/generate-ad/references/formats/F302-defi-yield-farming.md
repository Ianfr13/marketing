---
id: F302
template_version: 2.0
name: DeFi / Yield Farming
category: Finance
subcategory: Crypto & DeFi
industry: finance
ad_type: static
angles:
- rendimento
- apy
- autonomia
- cripto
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
- lead-gen
- app-install
- retargeting
avoid_for:
- conservative-audience
- senior-55+
- b2b-enterprise
event_tags:
- apy-surge
- new-pool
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — DeFi/yield viola diretriz Taboola
  - id: taboola_midarticle
    reason: Native — APY chamativo reprova
  - id: yt_masthead
    reason: Categoria crypto sensível Google
  - id: gdn_leaderboard
    reason: Crypto + APY alto não cabe em 728x90
  - id: gdn_mobile_banner
    reason: 320x50 inviável
  - id: fb_right_column
    reason: Crypto reprova taxa alta em right column
template_color_defaults:
  BG_PRIMARY: '#0F0F1E'
  BG_SECONDARY: '#1A1A2E'
  ACCENT: '#10B981'
  BADGE_BG: '#FFFFFF'
  CTA_TEXT: '#FFFFFF'
---

# DeFi / Yield Farming

Anúncio estático promovendo pool de yield farming / staking DeFi. APY numérico gigante como hero. Usar para MOFU/BOFU de audiência já cripto-educada — TOFU cripto exige formato educacional.

## Psicologia

- **Ancoragem de APY:** ver "12.5% APY" ao lado de "0.1% Poupança" cria contraste emocional instantâneo.
- **Ganância racionalizada:** número explícito transforma desejo em "cálculo financeiro" — trava a decisão.

## Visual DNA

**Paleta (uso exato):**
- Fundo: dark crypto (#0F0F1E → #1A1A2E) ou verde-neon (#065F46 → #10B981)
- APY destaque: verde-neon (#10B981) ou amarelo-gain (#FFD60A)
- Texto principal: branco puro (#FFFFFF)
- Accent: ciano (#06B6D4) para tokens
- Cinza-dados: #94A3B8

**Tipografia:**
- APY: Space Grotesk Black / Orbitron, numérico monumental
- Headline: Inter Bold 36pt caixa alta
- Body: JetBrains Mono para números técnicos (TVL, tokens)
- CTA: Space Grotesk SemiBold 22pt

**Iluminação:** glow verde-neon (40px blur, 50% opacity) sob o APY. Símbolo de token com leve reflexo metálico. Grid vetorial 3% opacity no fundo.

**Fundo:** gradiente dark + partículas digitais sutis. Noise 4%.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**
1. Centro-esquerda: APY gigante "{APY_PERCENT}%" em verde-neon (ocupa 40% da altura)
2. Top do APY: rótulo "APY" pequeno + tooltip "(anualizado)"
3. Centro-direita: ícones de tokens empilhados (3-4 tokens da pool) com ticker
4. Top-left: headline "{HEADLINE}" 2 linhas
5. Rodapé: TVL "{TVL_VALUE}" + audit badge + CTA
6. Tag canto: "Powered by {PROTOCOL_NAME}"

**9:16 (vertical — ig_stories, fb_stories):**
- Top 15%: headline
- 15-50%: APY dominante centralizado
- 50-70%: tokens + TVL
- 70-85%: CTA
- 85-100%: audit badge + protocol tag

**16:9:** NÃO SUPORTADO. APY vertical precisa altura; banner wide perde o efeito ancoragem.

## Prompt Template Nano Banana Pro

### Base (1:1 e 4:5)

```nano-banana-template
Create a DeFi yield farming ad in {ASPECT_RATIO} aspect ratio for {PROTOCOL_NAME}.

COMPOSITION (horizontal layout):
- Background: deep crypto dark gradient from {BG_PRIMARY} to {BG_SECONDARY}, subtle vector grid at 3% opacity, small digital dust particles scattered
- Center-left: massive APY number "{APY_PERCENT}%" in neon {ACCENT} Orbitron-style bold numerals, occupies 40% of image height, strong green glow beneath at 40px blur 50% opacity
- Small label above APY: "APY" in white mono uppercase with small "(anualizado)" tooltip
- Center-right: stacked column of 3 token logos (circular crypto token icons for {TOKEN_LIST}) with tickers in JetBrains Mono, metallic reflective finish
- Top-left: headline "{HEADLINE}" in white Inter Bold uppercase, 2 lines
- Bottom strip: TVL value "TVL: {TVL_VALUE}" in grey mono + {BADGE_BG} audit badge with checkmark "Audited by {AUDITOR_NAME}"
- Bottom-right: CTA button with gradient green-to-cyan fill and white text "{CTA_TEXT}"
- Corner watermark: "Powered by {PROTOCOL_NAME}"

STYLE:
- Cypherpunk DeFi aesthetic, neon on dark, technical data-first
- APY number is hero, everything else is supporting data
- All text solid flat, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. APY percentage
2. Headline
3. Token stack
4. TVL + audit badge
5. CTA
6. Protocol tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 15%: Headline centered
- 15-50%: APY dominant centered with green glow
- 50-70%: Tokens horizontal row + TVL below
- 70-85%: Gradient CTA
- 85-100%: Audit badge + protocol tag

Everything else (style, palette, lighting) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PROTOCOL_NAME` | sim | — | `"AaveBR"` / `"Pendle"` |
| `PRODUCT_STYLE` | sim | `"defi-neon"` | `"defi-neon"` / `"minimalist-defi"` |
| `PRODUCT_CATEGORY` | sim | `"defi"` | `"defi"` |
| `APY_PERCENT` | sim | — | `"12.5"` |
| `TOKEN_LIST` | sim | — | `"USDC, ETH, MATIC"` |
| `TVL_VALUE` | sim | — | `"$45M"` |
| `AUDITOR_NAME` | sim | — | `"CertiK"` |
| `HEADLINE` | sim | — | `"RENDA SUAS STABLES\nCOM TAXA DE CDB"` |
| `CTA_TEXT` | não | `"DEPOSITAR AGORA"` | `"EXPLORAR POOL"` |
| `TONE` | sim | `"technical"` | `"technical"` / `"hype"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (técnica):**
```
12.5% APY em stables auditado pela CertiK.

Sem lockup. Sem imposto na origem. Saque a qualquer momento.

TVL: $45M. Mais de 8.000 wallets ativas.
```

**Primary Text — Variação B (contraste):**
```
Poupança: 0.5% ao ano.
CDB: 12% ao ano (com IR).
PoolBR Genesis: 12.5% APY em USDC, sem custódia.

A diferença é que aqui a chave é sua.
```

**Primary Text — Variação C (curtíssima):**
```
APY de 12.5%. Stables. Auditado.

Conecta a wallet, deposita, renda.
```

**Título do anúncio (headline):**
- A: `12.5% APY auditado`
- B: `Renda em stables`
- C: `Sem lockup, sem custódia`

## Variações A/B do Formato

1. **V1 — Verde-Fundo:** fundo verde (#065F46) + APY em amarelo. Visual mais "dinheiro tradicional", converte melhor em audiência semi-educada cripto.
2. **V2 — Comparação lateral:** APY do produto vs Poupança/CDB lado-a-lado. Ancoragem explícita, mais texto mas CTR maior.
3. **V3 — Chart Overlay:** pequeno gráfico de APY histórico (sparkline) atrás do número. Passa noção de consistência.

## Compliance (BR)

- **CVM Resolução 175:** "rendimento garantido" em cripto ≠ investimento tradicional. Manter "APY variável" explícito + "rendimento passado não garante futuro".
- **Meta Ads:** DeFi tem taxa de reprovação alta — usar cripto vocabulary com cuidado, evitar "investimento" literal.
- **Receita Federal:** ganhos em DeFi são tributáveis (IR 15%+). Disclosure em hotsite.

## Export Specs

- Formato: PNG (glow neon em vetor) ou JPG 92%, <1MB
- Color space: sRGB
- DPI: 72
- Nome do arquivo: `F302-{protocol-slug}-{apy}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logos oficiais de tokens (USDC, ETH vetoriais)
- Logo do auditor (CertiK, Trail of Bits)
- Disclaimer "Rentabilidade não garantida"
- QR code do contract
- URL do protocolo

## Erros Comuns

1. **APY >50% sem contexto:** rende clique mas Meta reprova + comunidade desconfia de scam. Manter APY entre 5-20% pra credibilidade.
2. **Sem audit badge:** DeFi anúncio sem "Audited by X" tem CTR mas CPA 3x pior (audiência informada não clica).
3. **Tokens genéricos:** "stablecoin" não converte; sempre listar tickers específicos (USDC, DAI) com logo.
