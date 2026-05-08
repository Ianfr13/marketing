---
id: F421
template_version: 2.0
name: Coming Soon / Teaser Card
category: Product Launch
subcategory: Pre-Launch Teaser
industry: multi
ad_type: static
angles:
- curiosidade
- antecipacao
- mistério
- exclusividade
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: false
generation_steps: 1
best_for:
- brand-awareness
- lead-capture
- pre-lancamento
- hype-building
avoid_for:
- bofu-direto
- produto-comoditizado
- conversao-imediata
event_tags:
- launch
- pre-launch
- teaser-week
- coming-soon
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
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1920x1080
  - id: taboola_feed_thumbnail
    name: Taboola Feed
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 não comporta silhueta + data
  - id: gdn_mobile_banner
    reason: 320x50 mata o mistério visual
  - id: fb_right_column
    reason: Low-res apaga a sutileza do teaser
template_color_defaults:
  BG_PRIMARY: '#0A0A0A'
  BG_SECONDARY: '#E94560'
  ACCENT: '#F59E0B'
  TEXT_PRIMARY: '#FFFFFF'
  CTA_TEXT: '#FFFFFF'
---

# Coming Soon / Teaser Card

Anúncio estático de pré-lançamento — silhueta parcial do produto, data ou contagem regressiva grande, zero revelação completa. Usar 7-21 dias antes de um lançamento para construir hype e capturar lista de interessados.

## Psicologia

- **Zeigarnik + curiosidade:** informação parcial (silhueta + data) gera loop mental aberto que só fecha quando o produto é revelado — engajamento cresce com o tempo.
- **Pertencimento ao grupo interno:** "ser avisado antes" ativa desejo de pertencer ao círculo privilegiado de quem vai saber primeiro.

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto profundo #0A0A0A OU azul-noite #0F172A (drama + mistério)
- Silhueta/light leak: um único destaque saturado (coral #E94560 ou dourado #F59E0B)
- Texto principal: branco puro #FFFFFF
- Data/contagem: branco ou amarelo neon #FDE047
- CTA (se presente): outline branco transparente, sem fill

**Tipografia:**
- "COMING SOON" / "EM BREVE": Montserrat Bold caixa alta com letter-spacing amplo (+0.15em)
- Data/número: Montserrat Black, 90-140pt
- Micro-copy (CTA ou subtítulo): Inter Regular 18pt

**Iluminação:** key light único de trás-cima (rim light) no produto — cria silhueta pura com borda iluminada. Sem fill light. Mood cinematográfico, high contrast.

**Sombras:** o próprio frame é a sombra. Produto emerge do escuro. Se houver drop shadow, é sutil (angle 90°, blur 40px, opacity 20%).

**Fundo:** escuro sólido com 6-8% grain para evitar banding, possível gradient radial centralizado no produto, light leak discreto em uma borda.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Centro: silhueta parcial do produto (apenas contorno iluminado, miolo escuro)
2. Top: "EM BREVE" ou "COMING SOON" em caps amplo, branco, Montserrat Bold
3. Bottom: data do lançamento em escala massiva (ex: "15.MAI" ou "15.05.2026")
4. Canto inferior ou rodapé: CTA outline "ENTRAR NA LISTA" / "AVISE-ME"
5. Logo da marca discreto no topo em opacidade 60%

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: "EM BREVE" em texto amplo
- 25-60%: silhueta do produto em destaque central, tamanho maior que em 4:5
- 60-80%: data massiva centralizada
- 80-90%: CTA outline
- 90-100%: logo marca (pode ser cortado)

**16:9 (wide — yt_masthead, taboola):** SUPORTADO. Layout horizontal: silhueta do produto à esquerda (40% largura), bloco de texto "EM BREVE — 15.MAI" à direita (50%), CTA outline centralizado no rodapé à direita. Aproveita o espaço negativo à favor do mood cinematográfico.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cinematic coming-soon teaser ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with 7% subtle grain texture and soft radial gradient from center, slight coral light-leak {BG_SECONDARY} from bottom-left corner at 15% opacity
- Center of frame (50% width): photorealistic silhouette of {PRODUCT_HERO_VISUAL} rendered with only a single rim light from behind-top, no fill light, product interior stays in shadow, only edges are illuminated in warm golden tone {ACCENT}
- Top 15%: text "{TEASER_HEADLINE}" in {TEXT_PRIMARY}, Montserrat Bold uppercase, wide letter-spacing, centered, small scale
- Bottom 25%: launch date "{LAUNCH_DATE}" in Montserrat Black massive scale (occupies 20% of image height), pure white with zero shadow on typography, centered
- Below the date: thin white outline CTA button (transparent fill, 2px white border, white text "{CTA_TEXT}"), small size
- Top-left corner: "{BRAND_NAME}" logo small at 60% opacity white

STYLE:
- Cinematic, high-end product reveal aesthetic (Apple keynote / luxury perfume teaser)
- All text elements use solid flat colors with correct spelling mandatory
- Negative space is the star — product is BARELY visible, just silhouette
- Single light source, high contrast, mood over information
- No gradients on typography, no fancy effects — restraint and elegance
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product silhouette with rim light
2. Launch date (massive)
3. Teaser headline
4. CTA outline button
5. Brand logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): "{TEASER_HEADLINE}" in wide-spaced uppercase, white
- Middle (25-60%): product silhouette with rim light, larger scale, centered
- Middle-lower (60-80%): "{LAUNCH_DATE}" in massive Montserrat Black, centered
- Lower (80-90%): outline CTA button
- Bottom: brand logo at 60% opacity (can be cropped)

Everything else (palette, lighting, restraint aesthetic) identical to base.
```

### Override 16:9 (Masthead/Taboola Wide)

```
Replace COMPOSITION with wide horizontal layout:
- Left 40%: product silhouette with rim light, centered vertically
- Right 50%: stacked text block — "{TEASER_HEADLINE}" on top (small), "{LAUNCH_DATE}" massive in middle, CTA outline below
- Right 10%: brand logo at top-right

Everything else (palette, lighting) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black supplement jar, sleek silhouette, front-facing"` |
| `TEASER_HEADLINE` | sim | `"EM BREVE"` | `"EM BREVE"` / `"COMING SOON"` / `"ALGO NOVO"` |
| `LAUNCH_DATE` | sim | — | `"15.MAI"` / `"15.05.2026"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium"` (premium/tech/luxury) |
| `TONE` | sim | `"cinematic-mysterious"` | `"cinematic-mysterious"` / `"minimalist"` / `"luxurious"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"AVISE-ME"` | `"ENTRAR NA LISTA"` / `"QUERO SABER"` |
| `ACCENT_COLOR` | não | `"#F59E0B"` | `"#E94560"` / `"#22D3EE"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (mistério puro):**
```
Algo novo está chegando na Douravita.

15 de maio.

Entre na lista pra saber em primeira mão — e garantir o preço de pré-venda antes de todo mundo.
```

**Primary Text — Variação B (curiosidade + pista):**
```
Você pediu. A gente ouviu.

15.MAI.

(Dica: tem a ver com longevidade.)

Entre na lista VIP → link na bio.
```

**Primary Text — Variação C (premium restraint):**
```
O produto mais aguardado da Douravita chega em 15 de maio.

Lista VIP aberta — quem entrar ganha 30% de pré-venda e brinde exclusivo.

Vagas limitadas ao primeiro lote.
```

**Título do anúncio (headline):**
- A: `Algo novo em 15.MAI`
- B: `Em breve: nova Douravita`
- C: `Entre na lista VIP`

## Variações A/B do Formato

1. **V1 — Apenas tipografia (sem produto):** remove a silhueta, deixa apenas "EM BREVE — 15.MAI" em tipografia massiva branca sobre preto, com pequeno símbolo/monograma da marca. Mais minimalista, funciona melhor em brand já consolidada.
2. **V2 — Contagem regressiva:** substitui a data por número grande "07 DIAS" que diminui a cada dia ("06 DIAS", "05 DIAS"...). Requer troca de criativo diário mas performance acelera na última semana.
3. **V3 — Light leak colorido:** substitui rim light dourado por coral (#E94560) ou ciano (#22D3EE) para produto feminino/tecnológico. Manter mesmo layout.

## Compliance (BR)

- **CDC:** se a peça promete "preço de pré-venda" ou "desconto", esse preço tem que existir de fato e ser cumprido. Não anunciar desconto fictício no teaser.
- **Meta Ads:** ads teaser têm maior tolerância de policy (sem claim de produto), mas se houver texto prometendo resultado ("o produto que vai te transformar"), aplicam-se as regras normais.
- **Produto saúde (Douravita):** teaser não pode antecipar claim terapêutico. "Algo novo pra longevidade" = ok. "O produto que vai acabar com sua fadiga" = claim proibido.

## Export Specs

- Formato: PNG (preferido — mantém pretos profundos sem banding) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F421-{produto-slug}-teaser-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Seta/ícone dentro do CTA (modelo gera inconsistente)
- QR code para lista VIP
- Emojis em Stories
- URL / short link
- Selos regulatórios (ANVISA, ABNT)
- Texto legal "*pré-venda com vagas limitadas"

## Erros Comuns

1. **Revelar demais:** se a silhueta já mostra cor, textura e nome do produto, quebra o loop de curiosidade. Manter apenas contorno.
2. **Data vaga ("em breve" sem dia):** reduz urgência pra entrar na lista. Data específica (mesmo que seja só mês) converte 2-3x mais que "em breve" isolado.
3. **CTA transacional ("Comprar"):** teaser não vende — captura lista. Usar "Avise-me", "Entrar na lista", "Quero saber".
