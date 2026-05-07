---
id: F286
template_version: 2.0
name: Interest Rate / APY Card
category: Finance
subcategory: Fintech — Rendimento & Investimento
industry: finance
ad_type: static
angles: [rendimento, comparacao, autoridade-numero, ancoragem]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, retargeting, cadastro-conta, comparacao-concorrente]
avoid_for: [cold-audience, brand-awareness, b2b-enterprise]
event_tags: [selic-decisao, cdi-alta, fim-de-ano]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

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
    - { id: taboola_feed_thumbnail, name: "Taboola Feed",        aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,            name: "YouTube Masthead",    aspect: "16:9", pixels: "1200x628" }
    - { id: gdn_large_rectangle,    name: "GDN Large Rectangle", aspect: "1.2:1", pixels: "336x280" }
  unsupported:
    - { id: gdn_leaderboard,        reason: "728x90 — número grande do % não cabe" }
    - { id: gdn_mobile_banner,      reason: "320x50 — % impossível de ancorar" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res desktop — perde impacto do número" }
---

# Interest Rate / APY Card

Anúncio estático que coloca a taxa de rendimento (CDI, %, APY) como elemento visual dominante — número gigante em tipografia pesada, cartão-produto ao lado, comparativo com poupança ou concorrente no rodapé. Usar para captar clientes de fintech em campanhas de aquisição/migração com foco em rendimento da conta ou CDB.

## Psicologia

- **Ancoragem numérica:** cérebro compara "130% do CDI" com a memória do rendimento atual — decisão brota do gap visual.
- **Autoridade do número:** tipografia gigante em sans-serif institucional comunica "banco sério, não app de vovô" — reduz objeção de risco.

## Visual DNA

**Paleta (uso exato):**
- Fundo: roxo profundo (#6B3FA0) para Nubank-like; azul-marinho (#1E3A8A) para conservador; preto-petróleo (#0E1B2E) para premium
- Taxa/APY: branco puro (#FFFFFF) ou verde-lucro (#00C27A) — o elemento mais pesado
- Texto secundário: branco 80% opacidade
- CTA: branco sólido com texto na cor do fundo, OU verde-lucro #00C27A
- Comparativo: cinza (#9CA3AF) para "poupança X%" riscado ou subordinado

**Tipografia:**
- Taxa/APY: sans-serif ultra-bold (Inter ExtraBold, Neue Haas Grotesk Display Black) — 140-220pt (maior elemento)
- Headline: Inter Bold caixa alta — 28-36pt
- Comparativo: Inter Regular — 14-18pt
- CTA: Inter Bold caixa alta — 20-24pt

**Iluminação:** se houver cartão-produto, key light soft a 45° com specular suave; sem hard shadow que compete com o número. Cartão ligeiramente inclinado 10° para dinamismo.

**Sombra:** número com zero shadow (flat). Cartão com drop shadow 45° blur 30px 25% opacidade.

**Fundo:** gradiente radial sutil (10% mais claro no centro atrás do número), 3% noise. Sem texturas complexas — o número é o hero.

**Saturação:** fundo saturado institucional, texto e CTA em cores puras. Evitar gradientes multicoloridos que distraiam do %.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Centro-esquerda (55% largura): taxa gigante "130%" com unidade "do CDI" menor logo abaixo — ocupa 50-60% da altura
2. Direita (35% largura): cartão/produto levemente inclinado 10°, iluminado
3. Top-left: headline curta em 1-2 linhas acima da taxa
4. Bottom-left abaixo da taxa: comparativo pequeno "Poupança rende X% — você perde Y% ao ano"
5. Bottom-right: CTA pílula
6. Micro-legal line rodapé (CDI, FGC, data base)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: headline centralizada
- 15-55%: taxa GIGANTE centro absoluto (ocupa 40% altura), unidade logo abaixo
- 55-72%: cartão/produto centralizado
- 72-82%: comparativo (2 linhas max)
- 82-92%: CTA pílula full-width
- 92-100%: micro-legal (CDI, FGC, data)

**16:9 (wide — yt_masthead, taboola):** SUPORTADO. Layout horizontal: esquerda 50% = taxa + headline + CTA; direita 45% = cartão iluminado + comparativo pequeno abaixo.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-impact Interest Rate / APY ad card in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: saturated institutional solid color "{BG_COLOR_HEX}" (default deep purple #6B3FA0), with subtle radial gradient 10% lighter at the center-left, 3% film grain, no banding
- Center-left (55% width): MASSIVE percentage number "{APY_VALUE}" in ultra-bold condensed sans-serif (Neue Haas Grotesk Display Black / Inter ExtraBold), pure white #FFFFFF, occupying 50-60% of image height, zero shadow, flat typography, "%" sign same weight
- Just below the number: unit label "{APY_UNIT}" (e.g. "do CDI", "ao ano", "APY") in Inter Bold caixa alta, 30% smaller than the number, white
- Right 35% of frame: photorealistic hero shot of {PRODUCT_HERO_VISUAL} — credit card, phone showing bank app, or savings product — tilted 10 degrees for dynamism, soft key light at 45 degrees from top, clean specular highlights, drop shadow beneath at 45 degrees with 30px blur and 25% opacity
- Top-left (above the number): headline "{HEADLINE}" in Inter Bold uppercase, white, 1-2 lines max
- Below the big number: comparison line "{COMPARISON_LINE}" in small Inter Regular, white at 70% opacity — e.g. "Poupança rende 6% a.a. Você perde dinheiro."
- Bottom-right: rounded pill CTA button in "{CTA_BG_HEX}" (default bright green #00C27A) with black or white bold text "{CTA_TEXT}"
- Bottom-left: tiny micro-legal line "{LEGAL_LINE}" in white 50% opacity

STYLE:
- Clean institutional fintech aesthetic, Nubank / Revolut / Wise visual language
- The percentage is the HERO — everything else is secondary
- Only the product card has photographic lighting — all text is flat vector
- All text uses solid flat colors, correct spelling mandatory
- Numbers (both big APY and comparison) must render precisely with no visual artifacts
- Scroll-stopping at Instagram thumbnail size — the % must be readable at 200px tall
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Big APY percentage number
2. Unit label below number
3. Headline
4. Product card
5. CTA button
6. Comparison line + legal (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (12-22%): Headline "{HEADLINE}" centered, white uppercase bold
- Middle (22-55%): MASSIVE percentage "{APY_VALUE}" centered, 40% of frame height, unit "{APY_UNIT}" immediately below
- Lower-middle (55-72%): Product card centered with same lighting specs
- Lower (72-82%): Comparison line 2 lines max
- Lower-bottom (82-92%): Full-width rounded pill CTA
- Bottom (92-98%): Micro-legal line

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola)

```
Replace COMPOSITION with wide horizontal layout:
- Left 50%: headline (top), massive APY + unit (middle), CTA pill (bottom)
- Right 45%: product card tilted + comparison line below it + micro-legal at very bottom
- Background: institutional color widened with same radial gradient

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Conta Nubank Ultravioleta"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"purple Nubank credit card, premium matte finish, tilted 10 degrees"` |
| `PRODUCT_STYLE` | sim | `"fintech-institucional"` | `"fintech-institucional"` / `"premium-black"` / `"conservative-navy"` |
| `PRODUCT_CATEGORY` | sim | `"conta-digital"` | `"conta-digital"` / `"CDB"` / `"tesouro-direto"` / `"crypto-yield"` |
| `APY_VALUE` | sim | — | `"130%"` |
| `APY_UNIT` | sim | — | `"do CDI"` |
| `HEADLINE` | sim | — | `"Rendimento real.\nLiquidez diária."` |
| `COMPARISON_LINE` | sim | — | `"Poupança rende 6,17% a.a. Você deixa dinheiro na mesa."` |
| `BG_COLOR_HEX` | sim | `"#6B3FA0"` | `"#6B3FA0"` / `"#1E3A8A"` / `"#0E1B2E"` |
| `CTA_BG_HEX` | sim | `"#00C27A"` | `"#00C27A"` / `"#FFFFFF"` |
| `CTA_TEXT` | sim | `"Abrir Conta"` | `"Começar"` / `"Investir Agora"` |
| `LEGAL_LINE` | sim | `"CDI base mar/2025. FGC garantido até R$ 250 mil."` | `"*Rent. bruto. IR regressivo."` |
| `TONE` | sim | `"institucional-direto"` | `"institucional-direto"` / `"playful"` / `"premium-conservador"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#EB3A3A"` (fintech vermelha) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (comparação direta):**
```
Poupança rende 6,17% a.a. O CDB Parceiro rende 130% do CDI — hoje, isso é mais do que o dobro.

Com liquidez diária e garantia do FGC.

É o mesmo dinheiro parado — só que trabalhando.
```

**Primary Text — Variação B (autoridade / FGC):**
```
130% do CDI. Liquidez diária. FGC até R$ 250 mil.

Aplicação a partir de R$ 100. Abre a conta, escolhe o CDB, pronto.

Sem taxa de custódia, sem vender a alma.
```

**Primary Text — Variação C (direta / playful):**
```
Enquanto a poupança te enrola, o CDI te paga.

130% do CDI, liquidez diária. Abre a conta em 5 minutos.
```

**Título do anúncio (headline):**
- A: `130% do CDI — liquidez diária`
- B: `CDB que rende mais que a poupança`
- C: `O dobro da poupança, com FGC`

## Variações A/B do Formato

1. **V1 — Fundo preto premium:** substitua roxo por preto-petróleo #0E1B2E, taxa em verde neon #00F0A0. Percebido como "private banking digital". Bom para ticket alto / público 35+.
2. **V2 — Número + gráfico micro:** reduza taxa em 20% e adicione mini-gráfico linha ascendente (últimos 12 meses de rendimento) logo abaixo do número. Aumenta credibilidade, reduz impacto puro.
3. **V3 — Split vs Poupança:** divida frame em 2 colunas — esquerda "Poupança 6%" cinza, direita "130% CDI" em destaque. Comparação visceral; melhor em retargeting quente que já conhece a marca.

## Compliance (BR)

- **BACEN Resolução 4.898/2021 e CMN 4.753:** publicidade de produto financeiro deve informar rentabilidade histórica com a nota "rentabilidade passada não garante rentabilidade futura". Incluir em micro-legal.
- **FGC (Lei 9.710/98):** se citar "FGC garantido", incluir valor-limite (R$ 250 mil por CPF/instituição) no LEGAL_LINE. Omitir = propaganda enganosa.
- **CDC Art. 37:** taxa mostrada deve ser a atual, não cherry-picked do pico. Atualizar data base no legal toda campanha.
- **Meta Ads — política financeira:** exige segmentação etária e anúncio certificado como "financial product ad" em alguns mercados. Não prometer retorno garantido sem qualificação.
- **ANBIMA — código de autorregulação:** se for fundo/CDB distribuído por corretora, citar "leia o prospecto antes de investir" em overlay quando aplicável.

## Export Specs

- Formato: PNG (preferido para nitidez do número gigante) ou JPG 92% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F286-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da instituição em miniatura no rodapé
- Selo FGC oficial
- QR code para abertura de conta
- URL / short link
- Disclaimers longos ("rentabilidade passada não garante futuro", etc.)
- Seta do CTA
- Carimbo de certificação (ANBIMA, BACEN)

## Erros Comuns

1. **% pequeno:** se o número não ocupa ≥40% da altura, cérebro não ancora e o ad vira "mais um banner". Aumentar taxa tipograficamente até quase tocar bordas.
2. **Comparação sem fonte:** colocar "poupança 6%" sem data/base = risco de reprovação. Sempre ancorar em LEGAL_LINE com fonte e data.
3. **Promessa de retorno garantido:** headline "ganhe X por mês" é reprovada pelo Meta + BACEN. Usar "rende até", "potencial de", ou taxa declarada do produto.
