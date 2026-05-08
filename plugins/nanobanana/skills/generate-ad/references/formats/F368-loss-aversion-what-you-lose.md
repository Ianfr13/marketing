---
id: F368
template_version: 2.0
name: Loss Aversion / What You Lose
category: Psychology, Viral & Trends
subcategory: Pain & Loss Framing
industry: multi
ad_type: static
angles:
- loss-aversion
- pain-framing
- fomo
- regret-minimization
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
- abandono-carrinho
- retargeting
- escalada-urgencia
avoid_for:
- cold-traffic-first-touch
- brand-awareness-premium
- publico-ansioso
event_tags:
- retargeting
- last-call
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
    reason: Native — copy de perda é percebido como clickbait
  - id: taboola_feed_square
    reason: Native — framing negativo viola diretrizes editoriais
  - id: taboola_midarticle
    reason: Native — emoção negativa prejudica contexto de artigo
  - id: yt_masthead
    reason: 16:9 não recomendado — intensidade emocional se perde
  - id: gdn_leaderboard
    reason: 728x90 — texto de perda precisa de mais espaço
  - id: gdn_mobile_banner
    reason: 320x50 — impossível desenvolver framing emocional
  - id: fb_right_column
    reason: Low-res desktop — tipografia emocional não lê
template_color_defaults:
  BG_PRIMARY: '#0A0A0A'
  BG_SECONDARY: '#1F0A0A'
  TEXT_PRIMARY: '#F5F5F0'
  ACCENT: '#FFB800'
  ACCENT_2: '#FF4545'
  TEXT_MUTED: '#7A7A7A'
  TEXT_PRIMARY_2: '#FFB800'
  CTA_TEXT: '#FF4545'
---

# Loss Aversion / What You Lose

Anúncio estático que mostra o que o cliente PERDE ao não comprar — não o que ganha. Enquadra tempo, dinheiro, saúde ou oportunidade em linguagem de perda concreta. Usar para retargeting quente, carrinho abandonado ou escalada final de urgência.

## Psicologia

- **Loss Aversion (Kahneman-Tversky):** dor de perder R$ 100 é ~2x maior que prazer de ganhar R$ 100 — framing de perda converte melhor em bofu.
- **Regret Minimization:** imaginar o self futuro arrependido acelera decisão ("daqui a 3 meses você vai se perguntar por que não começou hoje").

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente escuro (#0A0A0A → #1F0A0A) ou vermelho-tijolo muted (#4A1C1C) — peso emocional, não festivo
- Texto principal: branco levemente quente (#F5F5F0)
- Número/estatística: amarelo urgente (#FFB800) ou vermelho de alerta (#FF4545)
- Itens "perdidos" riscados: cinza #7A7A7A com strike-through diagonal
- CTA: amarelo sólido (#FFB800) com texto preto, ou vermelho com texto branco

**Tipografia:**
- Headline: sans-serif bold (Inter Bold ou Montserrat Bold), caixa alta moderada, leading apertado
- Estatística grande: condensada ultra-bold (Oswald, Bebas Neue) para impacto numérico
- Body: Inter Medium
- CTA: Inter Bold caixa alta

**Iluminação do produto (se houver):** side-lit com key light a 70° lateral — cria sombra dramática, mood "low-key". Specular mínimo. Drop shadow longa: ângulo 90°, blur 40px, 50% opacidade.

**Fundo:** gradiente radial escuro com vinheta — centro mais claro, bordas quase pretas. 4% noise para textura cinema.

**Saturação:** baixa no fundo, alta apenas no número/estatística e no CTA. Contraste extremo para direcionar olhar.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline em 2 linhas no topo, formato "Toda vez que você X, você perde Y"
2. Número gigante no centro (ex: "R$ 1.400" ou "12 anos") ocupando 30% da altura
3. Unidade/descrição abaixo do número em fonte menor
4. 2-3 itens em lista com ícones minimais + strike-through diagonal (o que está sendo perdido)
5. CTA amarelo/vermelho na base em destaque
6. Microcopy de escassez ou deadline logo abaixo do CTA

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-20%: Headline
- 20-55%: Número GIGANTE dominante centralizado + unidade
- 55-80%: 3 itens riscados em lista vertical
- 80-90%: CTA
- 90-100%: microcopy deadline

**16:9:** NÃO SUPORTADO. Peso emocional do framing de perda se dissolve em formato wide. Usar F121 (Price-Drop Flash Card) ou F372 (Almost There) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an emotionally-weighted Loss Aversion ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (dark-dramatic loss framing):
- Background: dark radial gradient from near-{BG_PRIMARY} center to deeper shadow {BG_SECONDARY} edges, with 4% cinematic film grain overlay and subtle vignette
- Top 18%: headline "{HEADLINE}" in {TEXT_PRIMARY}, bold sans-serif, moderate caps, tight leading, left-aligned
- Center (25-55%): massive loss number "{LOSS_NUMBER}" in ultra-bold condensed sans (Oswald/Bebas style) rendered in urgent {ACCENT} or alert {ACCENT_2}, occupying 30% of canvas height, slight drop shadow behind for separation
- Just below number: unit/descriptor "{LOSS_UNIT}" in smaller white bold caps
- Middle-lower (55-75%): 3 items in a vertical list, each preceded by a small minimal line icon, each item has a diagonal strike-through in {TEXT_MUTED}, items are the things user LOSES by not acting
- Bottom (75-88%): prominent CTA rectangular button in {TEXT_PRIMARY_2} with black bold uppercase text "{CTA_TEXT}", or {CTA_TEXT} with white text
- Bottom strip (88-95%): small warm-white microcopy "{DEADLINE_MICROCOPY}"

STYLE:
- Low-key cinematic mood, weighty, not festive
- All text elements flat solid colors with correct spelling mandatory
- Side-lit product (if present) at 70 degrees with dramatic shadow
- Photography is editorial / mood-board, not stock
- Readable at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Loss number (huge)
2. Headline
3. Loss items list
4. CTA
5. Deadline microcopy (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (0-20%): Headline "{HEADLINE}", warm white, centered
- Middle (20-55%): Loss number dominant, centered, + unit below
- Middle-lower (55-80%): 3 loss items, stacked vertically, each with strike-through
- Lower (80-90%): CTA full width, yellow or red
- Bottom (90-100%): deadline microcopy

Everything else (palette, mood, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | não | — | `"matte-black jar, side-lit, dramatic"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"serious"` | `"serious"` / `"cinematic"` / `"urgent"` |
| `HEADLINE` | sim | — | `"Cada mês sem creatina\né 1 mês perdido de força"` |
| `LOSS_NUMBER` | sim | — | `"R$ 1.400"` / `"90 dias"` / `"12%"` |
| `LOSS_UNIT` | sim | — | `"desperdiçados em suplemento fraco"` |
| `LOSS_ITEMS` | sim | — | `["Massa muscular", "Recuperação", "Progresso no treino"]` |
| `CTA_TEXT` | sim | `"COMEÇAR HOJE"` | `"RECUPERAR AGORA"` |
| `DEADLINE_MICROCOPY` | sim | — | `"Oferta acaba em 48h"` |
| `TONE` | sim | `"serious-urgent"` | `"serious-urgent"` / `"empathetic"` / `"aggressive"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (regret direto):**
```
Daqui a 3 meses, você vai olhar pra trás e pensar:
"Por que não voltei antes?"

Cada semana sem creatina = ganho que não volta rápido.
Não deixa o próximo trimestre ser o mesmo.
```

**Primary Text — Variação B (custo da inércia):**
```
R$ 89 parece muito?
Comparado a 3 meses repetindo o mesmo treino sem evoluir, é barato.

Creatina Douravita 300g — o que você perde em 90 dias parado é maior que o investimento.
```

**Primary Text — Variação C (empatia):**
```
Ninguém fala sobre isso, mas: parar suplemento não é "pausa". É retroceder.

A gente sabe. Por isso criamos o programa de retorno: 15% off pra quem volta em 7 dias.
Não deixa mais tempo passar.
```

**Título do anúncio (headline):**
- A: `Cada mês parado é 1 mês perdido`
- B: `O que você perde em 90 dias`
- C: `90 dias pra recuperar · vale a pena?`

## Variações A/B do Formato

1. **V1 — Monocromático vermelho:** fundo completamente vermelho-tijolo #4A1C1C com número em amarelo. Intensidade emocional máxima — usar só em bofu frio (48h final).
2. **V2 — Foto humana:** trocar produto por rosto side-lit pensativo (olhar distante). Cresce empatia, CTR melhor em público 35-55.
3. **V3 — Timer como número:** substituir "R$ 1.400" por contador "47:23:11" (simulado) — urgência literal temporal. Cuidado com Meta policy de "fake countdown".

## Compliance (BR)

- **CDC Art. 37:** alegações de perda devem ser verdadeiras e mensuráveis — "R$ 1.400 perdidos" precisa de fundamentação clara na landing (base de cálculo).
- **Meta Ads:** policies de "personal attributes" — NÃO usar "você" apontando para inseguranças pessoais ("você está gordo"); usar sempre situação externa/genérica.
- **Produto saúde (Douravita):** ANVISA proíbe criar medo de doença para vender suplemento ("você vai ficar fraco" é OK; "você vai ter osteoporose se não tomar" NÃO é OK).

## Export Specs

- Formato: PNG (preferido — texto crisp sobre fundo escuro) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F368-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay:
- Seta/ícone dentro do botão CTA
- QR code
- Logo da marca em miniatura
- Termos legais em fonte pequena
- URL / short link
- Selos regulatórios (ANVISA)
- Contadores temporais reais (se usados)

## Erros Comuns

1. **Dupla perda + dupla urgência:** se adicionar "perda + timer + escassez + desconto", o ad parece scam — usar APENAS 1 elemento de pressão além da perda.
2. **Loss number sem base:** "R$ 1.400 perdidos" sem explicação quebra confiança — sempre ter cálculo na landing.
3. **Framing culpabilizante:** "você devia" / "você deveria ter" afasta — usar "custo de não agir" em terceira pessoa do singular.
