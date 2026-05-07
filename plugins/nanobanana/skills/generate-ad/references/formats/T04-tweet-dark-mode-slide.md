---
id: T04
template_version: 2.0
name: Tweet Dark Mode Slide
category: Info Product
subcategory: Social Slide — Tweet Screenshot
industry: multi
ad_type: tweet-slide
angles:
- thread-aesthetic
- premium
- late-night
- reflective
funnel_stages:
- tofu
- mofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- thought-leadership
- premium-feel
- late-night-content
- reflective-copy
- aesthetic-carousel
avoid_for:
- flash-sale
- bofu-price-agressivo
- tom-informal
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: tweet-card-dark
    recommended: true
  '4:5':
    pixels: 1080x1350
    layout: tweet-card-dark
  '9:16':
    pixels: 1080x1920
    layout: tweet-card-dark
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
    reason: 9:16 quebra layout do tweet card
  - id: fb_stories
    reason: 9:16 inadequado
  - id: ig_reels_cover
    reason: 9:16 não comporta proporção
  - id: yt_shorts_cover
    reason: 9:16 inadequado
  - id: taboola_feed_thumbnail
    reason: Native — tweet mockup não é editorial
  - id: taboola_feed_square
    reason: Native — inadequado
  - id: fb_right_column
    reason: Low-res quebra leitura
  - id: gdn_leaderboard
    reason: 728x90 — tweet não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: yt_masthead
    reason: 16:9 — tweet é portrait/square
template_color_defaults:
  BG_PRIMARY: '#000000'
  ACCENT: '#E7E9EA'
  BADGE_BG: '#1D9BF0'
  TEXT_MUTED: '#71767B'
  ACCENT_2: '#71767B'
  ACCENT_3: '#1D9BF0'
  TEXT_MUTED_2: '#2F3336'
  BORDER: '#71767B'
---

# Tweet Dark Mode Slide

Slide de carrossel Instagram estilizado como tweet do X em modo escuro (dim ou lights-out). Estética premium, late-night, reflexiva — ideal para copy contemplativo, thought leadership sério, ou contraste visual dentro de um carrossel com slides claros. Um tweet por slide; pode ou não ter imagem embutida.

## Psicologia

- **Percepção de premium/gravidade:** fundo escuro + tipografia branca sinaliza "conteúdo sério" e "late-night reflection" — aumenta percepção de profundidade do conteúdo mesmo sem mudar o texto.
- **Contraste e pausa visual:** em um carrossel com T01/T02/T03 (tudo claro), o T04 cria pausa visual — o viewer literalmente para e relê. Retenção aumenta no slide escuro.

## Visual DNA

**Paleta (tema dark — lights-out preto puro):**
- Fundo slide: preto puro (#000000)
- Texto principal do tweet: branco off (#E7E9EA)
- Handle, timestamp: cinza (#71767B)
- Link/destaque: azul ciano Twitter (#1D9BF0)
- Badge verificado: azul (#1D9BF0) com checkmark branco
- Divisor/ícones: cinza muito escuro (#2F3336)
- Ícones de ação: cinza (#71767B)

**Paleta alternativa (tema dim — dark grey):**
- Fundo slide: cinza escuro azulado (#15202B) em vez de preto puro
- Restante dos tokens idênticos

**Tipografia:**
- Display name: Chirp/Inter Bold 19-20px #E7E9EA
- Handle + timestamp: regular 14-15px #71767B
- Corpo do tweet: 22-26px regular #E7E9EA, line-height 1.35
- Timestamp: 14-15px #71767B

**Iluminação:** flat digital, sem box-shadow perceptível (card contrasta com fundo preto naturalmente). Se houver imagem embutida, mantém iluminação fotográfica própria.

**Textura:** 100% flat, zero grão — precisão vetorial.

## Layout por Aspect Ratio

**1:1 (primário — 1080x1080, ig_feed/explore/fb_marketplace):**
1. Card ocupa 100% da largura e altura — o próprio slide É o card (sem margem externa, pois o fundo preto do card e do slide são iguais)
2. OU, alternativamente, card interno ~90% × ~80% com padding preto externo (para isolar visualmente)
3. Header row (pic + nome + handle): topo (8-20% altura do slide)
4. Corpo do tweet: 25-75% altura do slide, dominante
5. Timestamp: 78-82%
6. Divisor e actions: 84-94%

**4:5 (1080x1350 — fb_feed):**
- Mesma estrutura, com padding top/bottom extra
- Tweet centralizado no eixo vertical

**9:16:** NÃO SUPORTADO. Mesma razão de T01 — tweet card não adapta a portrait extremo.

**16:9:** NÃO SUPORTADO.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5 — tema dark lights-out)

```nano-banana-template
Create a pixel-accurate rendering of a single tweet/X post screenshot in DARK (lights-out) THEME, styled as a standalone Instagram carousel slide at {ASPECT_RATIO}. Output must look indistinguishable from a real X app screenshot in dark mode.

BACKGROUND:
Pure black ({BG_PRIMARY}) fills the entire slide — no gradient, no texture, no decoration. The slide is the card (no inner border needed since the card background matches the slide background in lights-out mode).

HEADER ROW (top area, 8-20% of slide height, with appropriate side padding of 48-64px):
- Circular profile pic 64px, containing {PROFILE_IMAGE_DESCRIPTION}
- Display name "{DISPLAY_NAME}" in bold 20px {ACCENT} (off-white)
- Verified badge (if {VERIFIED} is true) — {BADGE_BG} checkmark, 22px
- Handle "{HANDLE}" below name, regular 15px {TEXT_MUTED} (muted gray)
- Three-dot menu "⋯" top right in {ACCENT_2}

TWEET BODY (25-75% of slide height, dominant element):
"{TWEET_TEXT}" in regular 24-28px {ACCENT}, line-height 1.35
- Left-aligned, automatic wrapping, preserve \n line breaks
- Links/hashtags/mentions rendered in {ACCENT_3} cyan-blue

TIMESTAMP (below tweet body, ~78-82%):
"{TIMESTAMP}" in {ACCENT_2}, 15px regular

DIVIDER LINE (~84%):
Thin horizontal, full width of content area, color {TEXT_MUTED_2} (very dark gray), 1px

ACTION ROW (~86-94%):
Reply, retweet, like, bookmark, share icons in {BORDER} outline, 22px, with optional count numbers {REPLY_COUNT}, {RETWEET_COUNT}, {LIKE_COUNT} also in {BORDER} 14px

STYLE:
- Pure lights-out dark theme — black background, off-white text
- Pixel-precise flat digital design, zero grain, no artificial artistic effects
- Left-aligned tweet body (never center)
- Correct spelling mandatory in DISPLAY_NAME, HANDLE, TWEET_TEXT
- Output text in {LANGUAGE}
- Indistinguishable from a real X dark-mode screenshot
- Do NOT add brand logos, watermarks, footers, CTAs, or elements outside the expected tweet layout

LAYER PRIORITY (if model must crop, keep in this order):
1. Tweet body text (largest readable element)
2. Display name and handle
3. Profile pic + verified badge
4. Timestamp
5. Action icons
```

### Variante "Dim" (tema dark azulado)

```
Replace the #000000 background with #15202B (dim/dark-blue-gray Twitter theme). Keep all other tokens identical:
- Text remains #E7E9EA
- Muted text remains #71767B
- Divider becomes slightly lighter #38444D
- Everything else identical to lights-out base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `DISPLAY_NAME` | sim | — | `"Ian Francio"` |
| `HANDLE` | sim | — | `"@ianfrancio"` |
| `VERIFIED` | sim | `true` | `true` / `false` |
| `PROFILE_IMAGE_DESCRIPTION` | sim | — | `"man in 40s with short beard, studio headshot"` |
| `TWEET_TEXT` | sim | — | `"Aos 55, o pior não é o cansaço. É a voz que diz que já era, que depois dos 50 não adianta mais. A creatina não calou essa voz. Mas me deu energia para ignorar."` |
| `TIMESTAMP` | sim | — | `"11:42 PM · 12 Nov 2025"` |
| `THEME` | sim | `"dark"` | `"dark"` (lights-out) / `"dim"` (dark-blue-gray) |
| `LIKE_COUNT` | não | `""` | `"4.1K"` |
| `RETWEET_COUNT` | não | `""` | `"612"` |
| `REPLY_COUNT` | não | `""` | `"198"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"reflective"` | `"reflective"` / `"premium"` / `"authoritative"` |
| `TONE` | sim | `"reflective"` | `"reflective"` / `"late-night"` / `"authoritative"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (reflexão / history):**
```
Escrevi isso de madrugada, sem esperar que chegasse em 4 mil pessoas.

Parece que a maioria das pessoas da minha idade conhece essa voz interna. E poucas conhecem o alívio de finalmente ter energia para ignorá-la.

Douravita Creatina Creapure® — o pote que me acompanha há 14 meses.
```

**Primary Text — Variação B (afirmação direta):**
```
Depois dos 50 adianta, sim.

Não é sobre mágica. É sobre escolher os poucos hábitos que entregam resultado real. Para mim, creatina virou um deles.

Douravita Creapure® 99.9% — R$ 89.
```

**Primary Text — Variação C (promessa interna):**
```
Energia para ignorar a voz do "já era".

Isso é o que a creatina faz. Não cura idade — dá combustível para você continuar discordando dela.
```

**Título do anúncio (headline):**
- A: `A voz do "já era" — e o que calei`
- B: `Aos 55, ainda adianta`
- C: `Energia para discordar da idade`

## Variações A/B do Formato

1. **V1 — Tema "dim" azul-cinza (#15202B):** troca preto puro por dim blue. Um pouco mais suave para os olhos, ainda premium. Usar em carrossel com slides T01/T03 claros — contraste menos abrupto.
2. **V2 — Tweet com imagem embutida em dark:** combina T03 + dark mode. Imagem fica naturalmente realçada sobre preto. Bom para produto com foto cinematográfica low-key.
3. **V3 — Quote de autoridade como dark:** o tweet é uma citação de autor conhecido (ou do próprio fundador) sobre a categoria. Dark reforça autoridade/gravitas.

## Compliance (BR)

- **Meta Ads — Impersonation:** identidade no DISPLAY_NAME e HANDLE precisa ser real ou fictícia clara. Dark mode não muda regras.
- **Meta Ads — Tom reflexivo:** tweets de "noite/voz interna" podem disparar policy de mental health caso mencionem sofrimento explícito. Manter reflexão sobre energia/hábito, sem termos sensíveis ("depressão", "não quero mais", etc.).
- **CDC Art. 37:** afirmações no tweet precisam ser verdadeiras e demonstráveis; tom poético não isenta.
- **ANVISA:** suplementos — sem claim terapêutico. "Energia para ignorar a voz" = metáfora (ok). "Creatina curou minha depressão" = reprovado.
- **Direito autoral:** design do X é referência; não reproduzir logotipo literal.

## Export Specs

- Formato: PNG (preferido — texto sobre preto exige nitidez para evitar banding) ou JPG 95% (arquivo <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `T04-{handle-slug}-{slide-n}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Logo X/Twitter literal
- Logo da marca dentro do slide
- URL / short link
- CTA button sobreposto
- Hashtag sobre o slide

## Erros Comuns

1. **Cinza-escuro em vez de preto puro:** modelo às vezes gera #1C1C1E ou afins. Para "lights-out", FORÇAR #000000 puro. Para "dim", FORÇAR #15202B.
2. **Texto branco absoluto (#FFFFFF):** real X dark mode usa off-white #E7E9EA — #FFFFFF parece glare no preto puro. Manter o off-white.
3. **Foto de perfil com fundo branco em dark:** a profile pic fica com borda branca que destoa. Pedir "profile photo with dark or neutral background" para o avatar combinar.
