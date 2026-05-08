---
id: T02
template_version: 2.0
name: Tweet Screenshot Slide (Two-Stack)
category: Info Product
subcategory: Social Slide — Tweet Screenshot
industry: multi
ad_type: tweet-slide
angles:
- thread-narrative
- educational-hook
- rhythm
- social-proof
funnel_stages:
- tofu
- mofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- carousel-expansion
- thought-leadership
- educational-carousel
- rhythm-slides
avoid_for:
- flash-sale
- bofu-price
- long-tweets
- image-heavy-tweets
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: two-tweet-stack
    recommended: true
  '4:5':
    pixels: 1080x1350
    layout: two-tweet-stack
  '9:16':
    pixels: 1080x1920
    layout: two-tweet-stack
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
    reason: 9:16 quebra layout do tweet card empilhado
  - id: fb_stories
    reason: 9:16 quebra layout; dois cards pequenos ficam ilegíveis
  - id: ig_reels_cover
    reason: 9:16 não comporta dois tweet cards
  - id: yt_shorts_cover
    reason: 9:16 inadequado
  - id: taboola_feed_thumbnail
    reason: Native — tweet mockup não é editorial
  - id: taboola_feed_square
    reason: Native — inadequado
  - id: fb_right_column
    reason: Low-res quebra leitura de dois tweets
  - id: gdn_leaderboard
    reason: 728x90 — dois tweets não cabem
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
  BG_PRIMARY: '#E6ECF0'
  BORDER: '#536471'
---

# Tweet Screenshot Slide (Two-Stack)

Slide de carrossel Instagram com DOIS tweets curtos empilhados, separados por um divisor cinza fino. Perfeito para criar ritmo no carrossel: sequências rápidas de ideias conectadas, listas, antes/depois em formato de tweet. Texto-only — sem imagens embutidas.

## Psicologia

- **Ritmo cumulativo:** dois tweets curtos em sequência criam flow de leitura acelerado — o viewer absorve duas ideias como uma "batida dupla", aumentando retenção no slide.
- **Concisão forçada:** dois tweets curtos em um slide exige que cada ideia seja mais condensada, eliminando gordura retórica. Mais clareza por pixel.

## Visual DNA

**Paleta (tema light — padrão):**
- Fundo slide: branco puro (#FFFFFF) ou off-white (#F7F9F9)
- Texto dos tweets: quase preto (#0F1419)
- @handle, timestamp: cinza médio (#536471)
- Link/hashtag color: azul Twitter (#1D9BF0)
- Badge verificado: azul (#1D9BF0) filled
- Divisor entre tweets: cinza claro (#E6ECF0), 1px de espessura, full-width
- Action icons: cinza (#536471)

**Tipografia:**
- Display name: Chirp/Inter Bold 18-20px
- Handle + timestamp: regular 14-15px, cinza
- Corpo do tweet: 20-24px regular, line-height 1.3-1.35 (levemente mais compacto que T01 para caber dois)

**Iluminação:** flat design, box-shadow card sutil 0 4px 16px rgba(0,0,0,0.04).

**Textura:** zero grão, precisão vetorial.

## Regras de Conteúdo (Two-Stack)

- **Cada tweet ≤ 150 caracteres** (comporta bem sem diminuir fonte demais)
- **Nenhum tweet com imagem embutida** — tweets com imagem vão sozinhos em T03
- **Tweets consecutivos do mesmo autor** (mesmo profile pic, name, handle) ou DOIS autores diferentes (ex.: conversa entre duas pessoas)
- **Divisor cinza entre os dois** — NUNCA remover

## Layout por Aspect Ratio

**1:1 (primário — 1080x1080, ig_feed/explore/fb_marketplace):**
1. Card único ocupando ~85% da largura, ~80% da altura
2. Tweet 1 no topo (0-48% da altura do card)
3. Divisor cinza claro horizontal full-width do card (~48%)
4. Tweet 2 embaixo (52-100% da altura do card)
5. Cada tweet com sua própria header row (pic + name + handle + timestamp opcional) e corpo
6. Action icons APENAS no segundo tweet (ou em nenhum, simplificando)

**4:5 (1080x1350 — fb_feed):**
- Mesmo card, padding vertical maior no topo e rodapé
- Tweets ainda centralizados no eixo vertical

**9:16:** NÃO SUPORTADO. Dois tweets empilhados em 9:16 deixam cards pequenos e ilegíveis; espaço morto nas margens inutilizável.

**16:9:** NÃO SUPORTADO. Perde densidade; para wide use outra estratégia.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5 — tema light, dois tweets)

```nano-banana-template
Create a pixel-accurate rendering of TWO stacked tweet/X post screenshots on a single Instagram carousel slide at {ASPECT_RATIO}. Light theme. Output must look indistinguishable from a real X app screenshot with two consecutive tweets displayed in a thread.

BACKGROUND:
Solid pure white ({ACCENT}) or very light off-white ({ACCENT_2}) fills the entire slide. No gradient, no decoration.

OUTER CARD (centered, ~85% width, ~82% height):
- Subtle box-shadow 0 4px 16px rgba(0,0,0,0.04), 16px rounded corners, 24-32px internal padding

TWEET 1 (top half of the card):

Header row:
- Circular profile pic 56px, containing {PROFILE_IMAGE_1_DESCRIPTION}
- Display name "{DISPLAY_NAME_1}" in bold 19px {ACCENT_3}
- Verified badge (if {VERIFIED_1} is true) — {BADGE_BG} checkmark, 20px
- Handle "{HANDLE_1}" below, regular 15px {ACCENT_4}
- Optional: three-dot menu "⋯" top right in {ACCENT_4}

Body:
"{TWEET_TEXT_1}" in regular 22px {ACCENT_3}, line-height 1.35, max ~150 characters

DIVIDER:
Thin horizontal line, full card width, color {BG_PRIMARY}, 1px, with 20-24px margin above and below

TWEET 2 (bottom half of the card):

Header row (same structure as Tweet 1):
- Circular profile pic 56px, containing {PROFILE_IMAGE_2_DESCRIPTION}
- Display name "{DISPLAY_NAME_2}" in bold 19px
- Verified badge (if {VERIFIED_2} is true)
- Handle "{HANDLE_2}" below, regular 15px {ACCENT_4}

Body:
"{TWEET_TEXT_2}" in regular 22px, max ~150 characters

Action icons (bottom of Tweet 2 only, optional per {SHOW_ACTIONS}):
Reply, retweet, like, bookmark icons in {BORDER} outline style, 20px

STYLE:
- Match X/Twitter design system exactly — flat, pixel-precise, zero grain
- Left-aligned text in tweet bodies (never center)
- Correct spelling mandatory in all display names, handles, tweet text
- Output text in {LANGUAGE}
- The output must be indistinguishable from a real X screenshot
- Do NOT add brand logos, watermarks, footers, CTAs, or any element outside the card

LAYER PRIORITY (if model must crop, keep in this order):
1. Tweet 1 body and Tweet 2 body (both readable)
2. Both display names and handles
3. Divider line (ensures two-tweet reading)
4. Profile pictures
5. Action icons
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `DISPLAY_NAME_1` | sim | — | `"Ian Francio"` |
| `HANDLE_1` | sim | — | `"@ianfrancio"` |
| `VERIFIED_1` | sim | `true` | `true` / `false` |
| `PROFILE_IMAGE_1_DESCRIPTION` | sim | — | `"man in 40s, short beard, studio headshot"` |
| `TWEET_TEXT_1` | sim | — | `"Aos 55, voltei a treinar depois de 20 anos parado."` |
| `DISPLAY_NAME_2` | sim | — | `"Ian Francio"` (ou segundo autor) |
| `HANDLE_2` | sim | — | `"@ianfrancio"` |
| `VERIFIED_2` | sim | `true` | `true` / `false` |
| `PROFILE_IMAGE_2_DESCRIPTION` | sim | — | (mesma pessoa ou autor diferente) |
| `TWEET_TEXT_2` | sim | — | `"Depois de 60 dias com creatina, entendi por que é o suplemento mais estudado do mundo."` |
| `THEME` | sim | `"light"` | `"light"` / `"dark"` (T04 equivalente) |
| `SHOW_ACTIONS` | não | `false` | `true` / `false` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"educational"` | `"educational"` / `"authoritative"` / `"playful"` |
| `TONE` | sim | `"educational"` | `"educational"` / `"authoritative"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (narrativa curta):**
```
Duas frases que resumem meus últimos 90 dias.

A primeira eu custei a dizer em voz alta.
A segunda virou pilar da minha rotina.

Douravita Creatina Creapure® 300g — R$ 89, 90 dias no pote.
```

**Primary Text — Variação B (thread teaser):**
```
Resumo da thread:
→ Comecei
→ Funcionou

O que funcionou? Creatina. E sim, depois dos 50 pode (e deveria).

Douravita Creapure® — link na bio.
```

**Primary Text — Variação C (reflexão pessoal):**
```
Não foi uma decisão grande. Foi uma pequena — manter um pote de creatina no armário.

A diferença em 60 dias é o que me faz tuitar sobre isso.
```

**Título do anúncio (headline):**
- A: `2 tweets. 60 dias. Uma creatina.`
- B: `A decisão pequena que virou rotina`
- C: `Voltei aos treinos aos 55`

## Variações A/B do Formato

1. **V1 — Dois autores (conversa):** Tweet 1 de uma pessoa, Tweet 2 de outra respondendo/endossando. Gera social proof cross-author.
2. **V2 — Tweet 1 pergunta, Tweet 2 resposta:** estrutura pergunta-resposta dentro do próprio slide, sem depender de "autor respondendo".
3. **V3 — Actions no Tweet 2 com counts altos:** acrescenta likes/retweets visíveis apenas no segundo tweet, reforçando que ele "viralizou".

## Compliance (BR)

- **Meta Ads — Impersonation:** nomes/handles precisam ser reais ou claramente fictícios. Não usar celebridade sem autorização.
- **CDC Art. 37:** afirmações somadas dos dois tweets precisam ser verdadeiras e coerentes. Evitar claim não comprovado em qualquer dos dois.
- **ANVISA:** suplementos — sem claim terapêutico em nenhum dos tweets.
- **Direito autoral:** design do X é referência; não reproduzir logotipo X/Twitter literal.

## Export Specs

- Formato: PNG (preferido — texto fino exige) ou JPG 95% (arquivo <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `T02-{handle-slug}-{slide-n}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Logo X/Twitter literal
- Logo da marca
- URL / short link
- CTA button sobreposto
- Hashtag sobre o slide

## Erros Comuns

1. **Divisor ausente entre tweets:** viewer lê como UM tweet longo. Forçar linha cinza clara visível.
2. **Tweets longos (>150 char):** em two-stack obriga shrink da fonte, vira ilegível. Se um tweet for longo, usar T01 (single).
3. **Autor diferente com mesma foto:** se DISPLAY_NAME_1 ≠ DISPLAY_NAME_2, PROFILE_IMAGE_1 e 2 devem ser diferentes. Verificar explicitamente no prompt.
