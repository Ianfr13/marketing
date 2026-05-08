---
id: T03
template_version: 2.0
name: Tweet + Image Slide
category: Info Product
subcategory: Social Slide — Tweet Screenshot
industry: multi
ad_type: tweet-slide
angles:
- thread-visual
- social-proof
- product-reveal
- demonstracao
funnel_stages:
- tofu
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
- hot
complexity: 2
text_heavy: false
generation_steps: 1
best_for:
- carousel-hook
- product-shot-native
- screenshot-proof
- demonstration
- ui-reveal
avoid_for:
- flash-sale-hard
- promocional-agressivo
- texto-puro
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: tweet-with-image
    recommended: true
  '4:5':
    pixels: 1080x1350
    layout: tweet-with-image
  '9:16':
    pixels: 1080x1920
    layout: tweet-with-image
    supported: false
  '16:9':
    pixels: 1200x628
    layout: wide
    supported: false
placements:
  supported:
  - id: ig_feed
    name: Instagram Feed
    aspect: '1:1'
    pixels: 1080x1080
    recommended: true
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: ig_stories
    reason: 9:16 quebra card; imagem embutida + tweet fica comprimido
  - id: fb_stories
    reason: 9:16 inadequado para card tweet com imagem
  - id: ig_reels_cover
    reason: 9:16 não comporta a proporção
  - id: yt_shorts_cover
    reason: 9:16 inadequado
  - id: taboola_feed_thumbnail
    reason: Native — tweet mockup não é editorial
  - id: taboola_feed_square
    reason: Native — inadequado
  - id: fb_right_column
    reason: Low-res quebra leitura + imagem
  - id: gdn_leaderboard
    reason: 728x90 — tweet com imagem não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: yt_masthead
    reason: 16:9 — tweet é portrait/square
template_color_defaults:
  ACCENT: '#FFFFFF'
  ACCENT_2: '#F7F9F9'
  ACCENT_3: '#0F1419'
  BADGE_BG: '#1D9BF0'
  ACCENT_4: '#536471'
  BG_PRIMARY: '#CFD9DE'
  BORDER: '#536471'
---

# Tweet + Image Slide

Slide de carrossel Instagram estilizado como tweet do X com imagem embutida abaixo do texto. Ideal para mostrar produto, screenshot de UI, mockup, before/after ou captura de tela — mantendo a estética autêntica de rede social. Texto curto; imagem faz o trabalho pesado.

## Psicologia

- **Prova visual + contexto conversacional:** o tweet curto contextualiza emocionalmente a imagem, enquanto a imagem entrega prova objetiva. O combo é mais persuasivo que qualquer das partes isolada.
- **Feed-native authenticity:** o formato imita exatamente como recomendações orgânicas no X circulam — viewer processa como "post compartilhado", não como anúncio.

## Visual DNA

**Paleta (tema light — padrão):**
- Fundo slide: branco puro (#FFFFFF) ou off-white (#F7F9F9)
- Texto tweet: quase preto (#0F1419)
- Handle/timestamp: cinza (#536471)
- Link/destaque: azul Twitter (#1D9BF0)
- Badge verificado: azul (#1D9BF0)
- Imagem embutida: bordas arredondadas 16px, sem filtro

**Tipografia:**
- Display name: Chirp/Inter Bold 19-20px
- Handle: regular 15px cinza
- Corpo do tweet: 22-24px regular, line-height 1.35 (texto curto — 1-3 linhas)
- Timestamp: 14-15px cinza

**Iluminação:** card flat com box-shadow sutil. A imagem embutida pode ter iluminação própria (produto fotografado, screenshot, mockup) — essa é a única região não-flat do slide.

**Textura:** card e textos 100% flat; apenas a imagem embutida carrega textura/iluminação.

## Regras de Conteúdo (Tweet com Imagem)

- **Texto do tweet ≤ 120 caracteres** (1-3 linhas, deixa espaço para imagem)
- **Imagem preferencialmente landscape ou quadrada** — nunca portrait muito alto
- **Imagem ocupa 40-50% da altura do card** — proporção 16:9 ou 4:3 preferidas
- **Zero logos/CTA sobre a imagem** — deixar limpa, feed-native

## Layout por Aspect Ratio

**1:1 (primário — 1080x1080, ig_feed/explore/fb_marketplace):**
1. Card ocupando ~85% largura, ~85% altura
2. Header (pic + nome + handle): topo do card (0-12% altura do card)
3. Corpo do tweet (texto curto): 15-30% altura do card
4. Imagem embutida com rounded corners 16px: 32-75% altura do card, full-width interno (respeitando padding 24-32px)
5. Timestamp + actions icons: 78-95% altura do card

**4:5 (1080x1350 — fb_feed):**
- Mesmo card, mais padding top/bottom no slide
- Proporção interna preservada

**9:16:** NÃO SUPORTADO. Tweet com imagem em 9:16 fica muito comprimido verticalmente; cada elemento perde tamanho.

**16:9:** NÃO SUPORTADO. Em wide, imagem embutida fica desproporcional ao texto.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5 — tema light, tweet + imagem)

```nano-banana-template
Create a pixel-accurate rendering of a single tweet/X post screenshot with an embedded image, styled as a standalone Instagram carousel slide at {ASPECT_RATIO}. Light theme. Output must look indistinguishable from a real X app screenshot with one tweet that has an image attached.

BACKGROUND:
Solid pure white ({ACCENT}) or very light off-white ({ACCENT_2}) fills the entire slide. No gradient, no decoration.

OUTER CARD (centered, ~85% width, ~85% height):
- Subtle box-shadow 0 4px 16px rgba(0,0,0,0.04), 16px rounded corners, 24-32px internal padding

HEADER ROW:
- Circular profile pic 56px, containing {PROFILE_IMAGE_DESCRIPTION}
- Display name "{DISPLAY_NAME}" in bold 19px {ACCENT_3}
- Verified badge (if {VERIFIED} is true) — {BADGE_BG} checkmark, 20px
- Handle "{HANDLE}" below, regular 15px {ACCENT_4}
- Three-dot menu "⋯" top right in {ACCENT_4}

TWEET BODY (short — max 120 characters, 1-3 lines):
"{TWEET_TEXT}" in regular 22px {ACCENT_3}, line-height 1.35

EMBEDDED IMAGE (below body, 16px margin top):
- Rounded corners 16px
- Occupies full inner width of card, aspect ratio 16:9 or 4:3 landscape
- Content: {EMBEDDED_IMAGE_DESCRIPTION} — rendered photographically/realistically, with appropriate lighting for its subject matter
- This is the ONLY region of the slide with photographic lighting — everything else is flat

TIMESTAMP (below image, 16px margin top):
"{TIMESTAMP}" in {ACCENT_4}, 15px regular

DIVIDER LINE:
Thin horizontal, full card width, {BG_PRIMARY}, 1px, 12px margin above/below

ACTION ROW:
Reply, retweet, like, bookmark, share icons in {BORDER} outline, 20px, with optional count numbers {REPLY_COUNT}, {RETWEET_COUNT}, {LIKE_COUNT}

STYLE:
- Card and text: flat, pixel-precise, zero grain
- Embedded image: realistic photographic or screenshot rendering, as described
- Left-aligned tweet text (never center)
- Correct spelling mandatory in DISPLAY_NAME, HANDLE, TWEET_TEXT
- Output text in {LANGUAGE}
- The output must be indistinguishable from a real X screenshot with image
- Do NOT add brand logos, watermarks, footers, CTAs, or elements outside the card
- Do NOT add any text, logos, or overlays on the embedded image itself

LAYER PRIORITY (if model must crop, keep in this order):
1. Embedded image content
2. Tweet body text
3. Display name and handle
4. Profile pic + verified badge
5. Timestamp
6. Action icons
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `DISPLAY_NAME` | sim | — | `"Ian Francio"` |
| `HANDLE` | sim | — | `"@ianfrancio"` |
| `VERIFIED` | sim | `true` | `true` / `false` |
| `PROFILE_IMAGE_DESCRIPTION` | sim | — | `"man in 40s with short beard, studio headshot"` |
| `TWEET_TEXT` | sim | — | `"Meu armário há 14 meses. Não troco."` (max 120 caracteres) |
| `EMBEDDED_IMAGE_DESCRIPTION` | sim | — | `"matte-black plastic jar of creatine with gold foil label reading DOURAVITA CREATINA 300g, placed on a wooden shelf with soft morning window light"` |
| `TIMESTAMP` | sim | — | `"3:47 PM · 12 Nov 2025"` |
| `THEME` | sim | `"light"` | `"light"` / `"dark"` (T04) |
| `LIKE_COUNT` | não | `""` | `"2.3K"` |
| `RETWEET_COUNT` | não | `""` | `"412"` |
| `REPLY_COUNT` | não | `""` | `"87"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"authentic"` | `"authentic"` / `"editorial"` / `"screenshot"` |
| `TONE` | sim | `"authentic"` | `"authentic"` / `"authoritative"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autenticidade):**
```
Eu tuitei a foto do meu armário e as pessoas pediram o link.

É só esse pote aí: Douravita Creatina 300g, Creapure® 99.9%.

90 dias de consumo. R$ 89. Fica no armário porque abro e está pronta.
```

**Primary Text — Variação B (curiosidade):**
```
14 meses tomando a mesma creatina. Zero vontade de testar outra.

Douravita Creapure® — a única que passou no meu teste de laudo independente.
```

**Primary Text — Variação C (direto):**
```
Pote preto, tampa dourada, 300g.

Não é por estética — é porque funciona. Douravita Creatina Creapure®.
```

**Título do anúncio (headline):**
- A: `O pote que não sai do armário`
- B: `14 meses com a mesma creatina`
- C: `Creatina Creapure® 99.9%`

## Variações A/B do Formato

1. **V1 — Screenshot de UI:** troca imagem do produto por captura de tela do app/site/dashboard. Bom para SaaS ou demonstração.
2. **V2 — Before/after na imagem:** imagem embutida é split before/after. Mantém feel de tweet mas entrega comparação.
3. **V3 — Meme/gráfico simples embutido:** a imagem pode ser um gráfico estatístico simples, quote card, ou infográfico leve. Funciona para conteúdo educacional.

## Compliance (BR)

- **Meta Ads — Impersonation:** nome/handle precisam ser reais ou fictícios; não usar celebridade sem autorização.
- **Meta Ads — Imagem embutida:** o mesmo rigor de ad aplicável (sem conteúdo violento, sexual, proibido). Se imagem é screenshot, não mostrar informação sensível.
- **CDC Art. 37:** se a imagem embutida for "before/after", precisa de disclaimer ou base real — não manipular.
- **ANVISA (saúde):** imagem de produto OK; texto do tweet não pode ter claim terapêutico.
- **Direito autoral:** se screenshot mostra UI de terceiros (Netflix, Airbnb etc.), só para uso editorial/informacional — não sugerir endosso.

## Export Specs

- Formato: PNG (texto e imagem juntos) ou JPG 95% (arquivo <1.5MB por conta da imagem embutida)
- Color space: sRGB
- Peso máx: 1.5 MB
- DPI: 72 (web)
- Nome do arquivo: `T03-{handle-slug}-{slide-n}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Logo X/Twitter literal
- Logo da marca sobre a imagem
- URL / short link
- CTA button sobreposto
- Hashtag sobre o slide
- Legendas/disclaimer dentro da imagem

## Erros Comuns

1. **Texto dentro da imagem embutida:** modelo às vezes coloca label/texto sobreposto na imagem (ex.: "CREATINA" flutuando). Reforçar "NO text or overlays on the embedded image".
2. **Imagem portrait muito alta:** se a imagem é 9:16 vertical, o card fica desproporcional. Forçar 16:9 ou 4:3 landscape.
3. **Imagem stylizada demais:** se o modelo renderiza a imagem com look de meme/ilustração em vez de foto/screenshot real, perde autenticidade. Reforçar "photographic realism" ou "literal screenshot render".
