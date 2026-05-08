---
id: F432
template_version: 2.0
name: Flash Drop / 24h Only
category: Launches & Crowdfunding
subcategory: Time-Gated Launch
industry: multi
ad_type: static
angles:
- urgencia
- fomo
- escassez-temporal
- exclusividade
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
- conversao-direta
- flash-sale
- retargeting
- drop-launch
avoid_for:
- cold-audience
- b2b-enterprise
- premium-luxo
- brand-awareness
event_tags:
- drop
- flash-sale
- 24h
- limited-launch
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
    recommended: true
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
    reason: Native — urgência aggressive viola diretriz editorial
  - id: taboola_feed_square
    reason: Native — countdown parece retail, não native
  - id: taboola_midarticle
    reason: Native — timer visual viola diretriz
  - id: yt_masthead
    reason: 16:9 wide quebra hierarquia do timer dominante
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para timer + produto + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — idem
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res perde legibilidade do timer grande
template_color_defaults:
  BG_PRIMARY: '#0A0A0A'
  BG_SECONDARY: '#1E1B4B'
  ACCENT: '#DC2626'
  ACCENT_2: '#FFE600'
  TEXT_PRIMARY: '#FFFFFF'
  TEXT_PRIMARY_2: '#FFE600'
  ACCENT_3: '#8BB8FF'
  ACCENT_4: '#D1D5DB'
  CTA_BG: '#FFE600'
  CTA_TEXT: '#FFFFFF'
---

# Flash Drop / 24h Only

Anúncio estático de lançamento relâmpago com janela temporal explícita (24h, 48h, até meia-noite). Timer visual gigante domina a cena, produto aparece secundário. Usar para drops exclusivos, pré-venda de edição limitada e picos de conversão em data específica.

## Psicologia

- **Escassez temporal = decisão imediata:** janela fechada e curta (24h) trava deliberação e força ação — efeito "deadline" documentado em behavioral economics.
- **FOMO de evento exclusivo:** "drop" tem estética de evento cultural (sneaker drop, music drop), não de promoção — eleva valor percebido mesmo sem desconto.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: preto profundo (#0A0A0A) ou gradiente preto→roxo escuro (#0A0A0A → #1E1B4B)
- Timer / número gigante: branco puro (#FFFFFF) ou amarelo neon (#FFE600)
- Texto secundário: cinza claro (#D1D5DB)
- Acento de urgência: vermelho sinalizador (#DC2626) em badge ou linha
- Produto: iluminado com key light frio para destacar do preto

**Tipografia:**
- Timer "24H" / contagem: sans-serif ultra-bold mono-espaçada (Space Grotesk Black, JetBrains Mono Bold) — MAIOR elemento da imagem, ocupa 30-40% da altura
- "FLASH DROP" tag: Inter Black uppercase, caixa alta, letter-spacing +200
- Body copy: Inter Medium
- Data/hora: DM Mono Medium

**Iluminação do produto:** key light frio azulado (#8BB8FF) a 45° vindo de cima-esquerda, fill sutil. Rim light roxo-violeta na borda direita para separar do fundo preto. Shadow dura sob o produto: ângulo 60°, blur 15px, preto 50% opacidade.

**Fundo:** preto profundo com sutil gradiente radial do centro (+2% brilho) para criar foco. Grão 5%. Opcional: pontos de luz desfocados (bokeh) para estética de "evento noturno".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Tag "FLASH DROP" no topo, centralizada, em faixa fina vermelha ou amarela
2. "24H" ou countdown dominante no centro-topo (35% da altura) em branco ou amarelo neon
3. Produto hero no centro-baixo (30% da largura), iluminado com luz fria sobre preto
4. Data/hora de início e fim logo abaixo do produto ("24.04.25 • 00h00 → 23h59")
5. CTA retangular contrastante na base ("GARANTIR AGORA")
6. Scarcity line no rodapé ("apenas 500 unidades")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-15%: tag FLASH DROP + data
- 15-45%: timer gigante "24H" centralizado
- 45-80%: produto hero com spotlight
- 80-90%: CTA retangular
- 90-100%: scarcity line

**16:9:** NÃO SUPORTADO. Wide quebra a hierarquia vertical do timer. Para exposição wide, usar F121 com variação de drop.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-impact Flash Drop launch ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, with the visual language of a premium sneaker drop event.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with a subtle radial gradient brightening the center by 2%, with fine 5% film grain, optional soft bokeh of {BG_SECONDARY} light points in far background
- Top 10%: thin horizontal {ACCENT} or {ACCENT_2} bar with "FLASH DROP" label in white Inter Black uppercase letter-spacing +200
- Upper-middle 15-45%: massive "{TIMER_TEXT}" (e.g. "24H ONLY", "48H DROP", "UNTIL MIDNIGHT") in ultra-bold mono-spaced sans-serif (Space Grotesk Black style), {TEXT_PRIMARY} or neon {TEXT_PRIMARY_2}, occupying 35% of image height, centered, solid flat color, zero text shadow
- Center-lower 45-75%: photorealistic hero of {PRODUCT_HERO_VISUAL} floating on black, lit by cool bluish key {ACCENT_3} from upper-left at 45 degrees, subtle purple rim light on the right edge, hard drop shadow beneath at 60 degrees, 50% opacity, 15px blur
- Just below product: small label "{DATE_WINDOW}" in DM Mono Medium, {ACCENT_4}
- Bottom 15%: solid rectangular CTA button in {CTA_BG} or neon red with dark text "{CTA_TEXT}", clean typography, no icons inside button
- Very bottom strip: "{SCARCITY_LINE}" in small white Inter Medium

STYLE:
- Premium event aesthetic — treat as a drop, not a promo
- High contrast, cinematic black background, neon-pop accents
- Product looks premium and lit like a hero shot at a launch event
- All text in solid flat colors, correct spelling mandatory
- Scroll-stopping: timer readable at Instagram thumbnail size (~200px)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Timer text (24H / countdown)
2. Product hero
3. FLASH DROP tag
4. CTA button
5. Date window
6. Scarcity line (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 0-15%: FLASH DROP tag centered + date line below
- Middle-upper 15-45%: huge timer text "{TIMER_TEXT}" centered, same typography rules
- Middle-lower 45-80%: product hero centered and enlarged, cool lighting, hard shadow
- Lower 80-90%: yellow CTA button full-width
- Bottom 90-100%: scarcity line

Everything else (palette, lighting, typography, grain, grading) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita Edição Limitada"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with metallic gold LIMITED EDITION seal, premium supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"streetwear"` / `"luxury"` |
| `TIMER_TEXT` | sim | `"24H ONLY"` | `"24H ONLY"` / `"48H DROP"` / `"UNTIL MIDNIGHT"` |
| `DATE_WINDOW` | sim | — | `"24.04.26 • 00:00 → 23:59"` |
| `SCARCITY_LINE` | sim | — | `"apenas 500 unidades"` |
| `CTA_TEXT` | sim | `"GARANTIR AGORA"` | `"GARANTIR AGORA"` / `"ENTRAR NO DROP"` |
| `TONE` | sim | `"drop-event"` | `"drop-event"` / `"streetwear"` / `"luxury-limited"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `ACCENT_COLOR` | não | `"#FFE600"` | `"#DC2626"` / `"#8BFFB0"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (drop exclusivo):**
```
FLASH DROP 24H — Creatina Douravita Edição Limitada

Apenas 500 potes numerados. Lote único, embalagem exclusiva.

Disponível agora até meia-noite. Quando acabar, acabou.

🔗 Link na bio
```

**Primary Text — Variação B (escassez + autoridade):**
```
500 potes. 24 horas. Sem reposição.

Nosso lote comemorativo de Creatina chegou — mesma fórmula laboratorial, embalagem numerada.

Histórico: no último drop, esgotou em 6h.
```

**Primary Text — Variação C (direta / playful):**
```
Relógio correndo. 🕐

Edição limitada da Creatina Douravita liberada até meia-noite.

Quem dorme no ponto, perde.
```

**Título do anúncio (headline):**
- A: `24H — Edição Limitada Douravita`
- B: `500 potes numerados. Só hoje.`
- C: `Flash Drop — disponível agora`

## Variações A/B do Formato

1. **V1 — Countdown Dinâmico:** substituir "24H ONLY" por contador regressivo "12:34:56" em display LED verde (#00FF66) sobre preto — estética de ticker de bolsa/hacker. Maior urgência, funciona bem em retargeting quente.
2. **V2 — Sneaker-Drop Layout:** produto em silhueta lateral (não frontal) sobre fundo preto, com "DROP #001" em tipografia editorial grande. Zero timer, a tag "DROP" carrega a urgência. Mais "collab" / streetwear.
3. **V3 — Neon Cyberpunk:** trocar paleta para violeta→magenta (#7C3AED → #EC4899) com timer em neon rosa e produto com rim light ciano. Funciona em público jovem / gaming.

## Compliance (BR)

- **CDC + Art. 37:** "24h only" deve ser cumprido literalmente — se o produto continua disponível após o prazo, é publicidade enganosa. Manter janela real.
- **Meta Ads:** ads com countdown timer dinâmico (relógio se movendo) só funcionam em Reels/vídeo; estáticos usam timer fixo tipográfico.
- **ANVISA (suplemento Douravita):** edição limitada não pode implicar fórmula diferente ou efeito superior — "edição limitada" se refere à embalagem/quantidade, não ao produto.

## Export Specs

- Formato: PNG (fundo preto preserva melhor em PNG) ou JPG 92% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F432-{produto-slug}-{timer}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Ícone/seta do botão CTA
- QR code
- Logo pequeno da marca (rodapé)
- Legal fine print ("*consulte condições de venda")
- URL / short link
- Countdown dinâmico real (só para vídeo/Reels)
- Selos regulatórios (ANVISA)

## Erros Comuns

1. **Timer pequeno demais:** se "24H" não ocupa pelo menos 30% da altura, o cérebro não ancora a urgência. Aumente tipograficamente.
2. **Fundo branco ou claro:** o formato nasce na estética de drop noturno — fundo preto é obrigatório. Fundo branco parece promoção comum.
3. **Sem janela temporal concreta:** "por tempo limitado" genérico não converte. Precisa de data + hora explícita ("até 23:59 de hoje").
