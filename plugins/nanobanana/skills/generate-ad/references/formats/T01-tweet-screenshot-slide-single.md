---
id: T01
template_version: 2.0
name: Tweet Screenshot Slide (Single Tweet)
category: Info Product
subcategory: Social Slide — Tweet Screenshot
industry: multi
ad_type: tweet-slide
angles:
- thread-narrative
- authority
- social-proof
- educational-hook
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
- brand-awareness
- carousel-hook
- thought-leadership
- educational-carousel
- social-native
avoid_for:
- flash-sale
- e-commerce-dtc-puro
- bofu-price
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: tweet-card
    recommended: true
  '4:5':
    pixels: 1080x1350
    layout: tweet-card
  '9:16':
    pixels: 1080x1920
    layout: tweet-card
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
    reason: 9:16 quebra layout do tweet card; espaço vazio fica proeminente
  - id: fb_stories
    reason: 9:16 quebra layout do tweet card; rodapé/topo perdidos
  - id: ig_reels_cover
    reason: 9:16 não comporta a proporção do cartão de tweet
  - id: yt_shorts_cover
    reason: 9:16 inadequado para tweet layout
  - id: taboola_feed_thumbnail
    reason: Native — imitação de tweet não se encaixa em editorial
  - id: taboola_feed_square
    reason: Native — contexto inadequado
  - id: fb_right_column
    reason: Low-res quebra leitura do texto do tweet
  - id: gdn_leaderboard
    reason: 728x90 — tweet card não cabe horizontalmente
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para tweet card
  - id: yt_masthead
    reason: 16:9 — tweet é portrait/square
template_color_defaults:
  BG_PRIMARY: '#FFFFFF'
  BG_SECONDARY: '#F7F9F9'
  ACCENT: '#0F1419'
  BADGE_BG: '#1D9BF0'
  ACCENT_2: '#536471'
  TEXT_PRIMARY: '#1D9BF0'
  BG_PRIMARY_2: '#CFD9DE'
  BORDER: '#536471'
---

# Tweet Screenshot Slide (Single Tweet)

Slide de carrossel no Instagram estilizado como captura de tela de um tweet/post do X (Twitter). Ideal como hook de carrossel thread, autoridade pessoal, educação rápida ou thought leadership. Um único tweet por slide, com foto de perfil, nome, selo verificado, @handle e corpo do tweet.

## Psicologia

- **Autoridade social + autenticidade:** o viewer reconhece o formato tweet e processa como "opinião pessoal real", não como ad — reduz radar publicitário.
- **Densidade de ideia:** forçar o conteúdo em 280 caracteres obriga a uma afirmação forte/clara — ótimo hook para carrossel.

## Visual DNA

**Paleta (tema light — padrão):**
- Fundo do slide: branco puro (#FFFFFF) ou branco quase puro (#F7F9F9)
- Texto principal do tweet: quase preto (#0F1419)
- Texto secundário (@handle, timestamp): cinza médio (#536471)
- Cor de link/destaque: azul Twitter (#1D9BF0)
- Badge verificado: azul (#1D9BF0) preenchido com checkmark branco
- Linhas divisórias/ícones de ação: cinza claro (#CFD9DE)

**Tipografia:**
- Nome de exibição: Chirp (fonte oficial do X) ou Inter/SF Pro Bold — 18-22px
- Handle + timestamp: mesma família, regular, 15-16px, cor cinza
- Corpo do tweet: 20-28px regular, line-height generoso (1.3-1.4)
- Ícones de ação: lucide-style ou Twitter outline icons

**Iluminação:** flat design — sem sombras no card, possível box-shadow sutil de 0 4px 16px rgba(0,0,0,0.04) se card estiver sobre fundo off-white.

**Textura:** 100% flat/digital — sem grão, sem ruído. Precisão vetorial.

## Anatomia do Tweet Card

1. **Profile pic** — círculo 56-80px à esquerda-topo
2. **Display name** — bold, imediatamente à direita da foto
3. **Verified badge** — azul, à direita do nome (opcional, controlado por variável)
4. **@handle** — abaixo do nome, cinza
5. **Menu (⋯)** — canto superior direito (decorativo, não funcional)
6. **Corpo do tweet** — abaixo, ocupando a maior parte do card
7. **Timestamp** — abaixo do corpo (formato: "3:47 PM · Nov 12, 2025")
8. **Linha divisória fina**
9. **Action icons** — reply, retweet, like, bookmark, share — cinza, com contagens opcionais

## Layout por Aspect Ratio

**1:1 (primário — 1080x1080, ig_feed/explore/fb_marketplace):**
1. Card do tweet centralizado, ocupando ~85% da largura, ~70-80% da altura
2. Padding externo branco/off-white em todos os lados (safe zone ~60-80px)
3. Alinhamento vertical: tweet centralizado no eixo vertical
4. Corpo do tweet dimensionado para preencher ~50-60% da altura do card

**4:5 (1080x1350 — fb_feed):**
1. Mesmo card, mesma largura, mais padding vertical top/bottom
2. Tweet ainda centralizado verticalmente
3. Safe zone extra no bottom (150px) para evitar a UI do Meta em Feed

**9:16:** NÃO SUPORTADO. Tweet card é wider-than-tall por natureza; forçar em 9:16 cria espaço morto acima e abaixo, com tweet card pequeno e afogado. Para stories, considerar formato alternativo estático ou T04 com hack específico.

**16:9:** NÃO SUPORTADO. Tweet em wide perde densidade visual e parece site mockup em vez de screenshot.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5 — tema light)

```nano-banana-template
Create a pixel-accurate rendering of a single tweet/X post screenshot, styled as if captured from the X mobile or web app with light theme. The output is a standalone Instagram carousel slide at {ASPECT_RATIO}.

BACKGROUND:
Solid pure white ({BG_PRIMARY}) or very light off-white ({BG_SECONDARY}) fill the entire slide. No gradient, no decoration, no branding.

TWEET CARD (centered on the slide, occupying ~85% width, ~70% height):
- Subtle box-shadow: 0 4px 16px rgba(0,0,0,0.04), crisp corners with 16px rounded radius
- Card padding: 24-32px on all sides

HEADER ROW (top of card):
- Left: circular profile picture, 56px diameter, containing {PROFILE_IMAGE_DESCRIPTION}
- Right of pic: display name "{DISPLAY_NAME}" in Chirp/Inter Bold, 19px, color {ACCENT}
- Immediately after name: verified badge (if {VERIFIED} is true) — {BADGE_BG} filled seven-point star with white checkmark, 20px
- Below name: handle "{HANDLE}" in regular 15px, color {ACCENT_2}
- Far right: three-dot menu icon "⋯" in {ACCENT_2}

TWEET BODY (below header, 16px margin top):
"{TWEET_TEXT}"
- Font: Chirp/Inter Regular, 22-26px, color {ACCENT}
- Line height: 1.35
- Automatic line wrapping; preserve explicit line breaks marked as \n
- Links/hashtags/mentions within the text rendered in {TEXT_PRIMARY} blue

TIMESTAMP (below tweet body, 16px margin top):
"{TIMESTAMP}" — e.g. "3:47 PM · Nov 12, 2025" — color {ACCENT_2}, 15px regular

DIVIDER LINE:
Thin horizontal line, full card width, color {BG_PRIMARY_2}, 1px, with 16px margin above/below

ACTION ROW (bottom of card):
Icons evenly distributed: reply (speech bubble outline), retweet (two arrows), like (heart outline), bookmark, share. All icons color {BORDER}, 20px, with small count numbers to the right of each when applicable ({REPLY_COUNT}, {RETWEET_COUNT}, {LIKE_COUNT}).

STYLE:
- Pixel-precise flat digital design — no grain, no shadow on text, no artistic effects
- Match X/Twitter's official design system exactly
- Correct spelling mandatory in DISPLAY_NAME, HANDLE, and TWEET_TEXT
- Output text in {LANGUAGE}
- The tweet must look indistinguishable from a real X screenshot
- Do NOT add brand logos, watermarks, footers, call-to-action buttons, or any element outside the tweet card

LAYER PRIORITY (if model must crop, keep in this order):
1. Tweet body text
2. Display name and handle
3. Profile picture + verified badge
4. Timestamp
5. Action icons
6. Surrounding white padding
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `DISPLAY_NAME` | sim | — | `"Ian Francio"` |
| `HANDLE` | sim | — | `"@ianfrancio"` |
| `VERIFIED` | sim | `true` | `true` / `false` |
| `PROFILE_IMAGE_DESCRIPTION` | sim | — | `"man in his 40s, short beard, clean studio headshot"` |
| `TWEET_TEXT` | sim | — | `"Aos 55, comecei a tomar creatina.\n\n60 dias depois: mais energia à tarde, mais força no treino, sono mais profundo.\n\nNão é milagre. É o suplemento mais estudado do mundo."` |
| `TIMESTAMP` | sim | — | `"3:47 PM · 12 Nov 2025"` |
| `THEME` | sim | `"light"` | `"light"` / `"dark"` (T04) |
| `LIKE_COUNT` | não | `""` | `"2.3K"` |
| `RETWEET_COUNT` | não | `""` | `"412"` |
| `REPLY_COUNT` | não | `""` | `"87"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"educational"` | `"educational"` / `"authoritative"` / `"playful"` |
| `TONE` | sim | `"authoritative"` | `"authoritative"` / `"playful"` / `"educational"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (thread expanding):**
```
Tuitei isso semana passada e virou reflexão.

👉 Todo homem/mulher acima dos 50 deveria considerar creatina.

O que começou como "coisa de marombeiro" virou um dos suplementos com mais evidência científica para saúde cerebral, força e longevidade.

Douravita Creapure® 300g — R$ 89, 90 dias de consumo.
```

**Primary Text — Variação B (proof social):**
```
Postei e acordou com 2 mil curtidas.

Parece que não sou o único que redescobriu a creatina depois dos 50. 🙂

Se você também quer testar — Douravita Creapure® 300g.
```

**Primary Text — Variação C (autoridade curta):**
```
60 dias, três diferenças claras. Sem milagre.

Creatina Douravita Creapure® 99.9% pura — o mesmo pote que me levou até aqui.
```

**Título do anúncio (headline):**
- A: `A creatina dos meus 55`
- B: `Sem milagre — só evidência`
- C: `O que mudou em 60 dias`

## Variações A/B do Formato

1. **V1 — Sem counts:** remove like/retweet/reply counts, deixa só os ícones. Aparência mais clean/neutra, menos "flex". Bom para audiência cética.
2. **V2 — Counts altos exibidos:** amplifica números (ex.: "12.4K likes, 2.1K retweets"). Gera social proof imediato. Usar quando há números reais para mostrar.
3. **V3 — Tweet com quote:** estiliza o tweet como "quoted reply" citando outro tweet famoso/autoridade. Pega prova emprestada.

## Compliance (BR)

- **Meta Ads — Impersonation:** o DISPLAY_NAME e HANDLE precisam ser da própria marca/pessoa real ou fictícia claramente rotulada. Não use nome/foto de pessoa pública real sem autorização.
- **Meta Ads — Native X look:** usar estética idêntica ao X é aceito como cultura de carrossel; mas evite copiar PERFEITAMENTE a cor/logo do X como se fosse endosso oficial (sem logo literal "X"/"Twitter").
- **CDC Art. 37:** se o tweet faz afirmação sobre produto, tem que ser verdade demonstrável ("700+ papers" → tem que haver).
- **ANVISA (saúde):** suplemento = não pode prometer cura. "Mais energia", "mais força" = ok (categoria sensorial). "Cura fadiga crônica" = reprovado.
- **Direito autoral:** design do tweet é a inspiração; não reproduzir o logo X/Twitter literal.

## Export Specs

- Formato: PNG (preferido — texto exige máxima nitidez) ou JPG 95% (arquivo <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `T01-{handle-slug}-{slide-n}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Logo literal "X" / "Twitter" dentro do slide (risco autoral)
- Logo da marca
- URL / short link
- CTA button sobreposto
- Hashtag sobre o slide

## Erros Comuns

1. **Handle sem @:** renderizar "ianfrancio" sem o "@" quebra a autenticidade do mockup. Forçar o símbolo.
2. **Badge verificado em cor errada:** frequentemente o modelo gera cinza/ouro. Deve ser AZUL #1D9BF0 com check branco.
3. **Corpo do tweet com alinhamento central:** tweet real é SEMPRE left-aligned. Centralizar destroi o mimetismo.
