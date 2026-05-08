---
id: F362
template_version: 2.0
name: Von Restorff Effect / Stand Out
category: Cognitive Triggers & Psychology
subcategory: Visual Isolation & Attention
industry: multi
ad_type: static
angles:
- diferenciacao
- isolamento-visual
- atencao-pre-consciente
- singularidade
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: false
generation_steps: 1
best_for:
- brand-awareness
- engajamento
- feed-stopper
- retargeting
avoid_for:
- bofu-conversao-pura
- premium-luxo-muito-clean
event_tags:
- launch
- rebrand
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
    pixels: 1200x628
  - id: gdn_large_rectangle
    name: GDN Large Rectangle
    aspect: '1:1'
    pixels: 336x280
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — pattern interrupt é agressivo para editorial
  - id: taboola_feed_square
    reason: Native — viola feel de conteúdo
  - id: taboola_midarticle
    reason: Native — quebra fluxo de leitura editorial
  - id: gdn_leaderboard
    reason: 728x90 — grade + elemento isolado não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — padrão visual perde impacto
template_color_defaults:
  BG_PRIMARY: '#FAFAFA'
  BG_SECONDARY: '#0A0A0A'
  BG_SECONDARY_2: '#E5E7EB'
  TEXT_MUTED: '#9CA3AF'
  TEXT_MUTED_2: '#374151'
  ACCENT: '#F97316'
  ACCENT_2: '#FACC15'
  ACCENT_3: '#EC4899'
  ACCENT_4: '#10B981'
  CTA_TEXT: '#FFFFFF'
---

# Von Restorff Effect / Stand Out

Anúncio estático baseado em pattern interrupt visual: uma grade de 20-50 itens quase idênticos e UM (o produto/mensagem) visualmente diferente — cor, forma ou tamanho destoante. O olho humano detecta o elemento divergente em milissegundos e trava o scroll. Usar para brand awareness, feed-stopper e retargeting leve.

## Psicologia

- **Efeito de isolamento (Von Restorff):** um item que destoa de seus vizinhos é memorizado 2-3x mais que itens uniformes — neurociência básica da atenção seletiva.
- **Stop-scroll pré-consciente:** o processamento de pattern interrupt acontece antes da atenção consciente — o scroll literalmente para antes do prospect decidir olhar.

## Visual DNA

**Paleta (uso exato):**
- Fundo da grade: monocromático suave (branco #FAFAFA, preto #0A0A0A ou cinza #E5E7EB)
- Elementos "padrão" da grade: 1 cor discreta (cinza #9CA3AF ou preto fino) — quase imperceptíveis individualmente
- Elemento destaque: cor vibrante única (laranja #F97316, amarelo #FACC15, magenta #EC4899, verde vivo #10B981)
- Headline curta: preto ou branco (inverso do fundo), mínima
- CTA: cor do elemento destaque (coerência visual)

**Tipografia:**
- Headline: Montserrat Bold uppercase, MUITO concisa (3-5 palavras) — o visual carrega o peso
- Subheadline opcional: Inter Medium 14-16pt
- CTA: Montserrat Bold

**Iluminação:** a grade é flat design 2D (ícones simples, símbolos, produtos miniaturizados) — sem iluminação fotográfica. O elemento destaque pode ter leve glow/halo em torno (opcional) para reforçar diferenciação.

**Fundo:** cor sólida completamente uniforme. Zero noise, zero textura, zero distração — a UNIFORMIDADE é o que faz o elemento destaque brilhar.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Grade ocupando 75% do frame (ex.: 6 colunas x 8 linhas = 48 itens)
2. Todos os itens iguais em forma e cor discreta (ex.: círculos cinza)
3. 1 item em cor vibrante destoante, posicionado no terço direito ou centro-superior (onde o olho chega naturalmente)
4. Headline curta top 10% ou bottom 15%: "ACHE O DIFERENTE" ou "SEJA DIFERENTE AOS 55+"
5. CTA opcional no bottom: "QUERO SER O DIFERENTE"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Grade vertical 4 colunas x 10 linhas
- Elemento destaque em posição áurea (linha 3 ou 4, coluna 2 ou 3)
- Top 10%: Headline
- Bottom 15%: CTA full-width

**16:9 (wide — yt_masthead):** SUPORTADO. Grade horizontal 10 colunas x 4 linhas. Elemento destaque ao centro ou ligeiramente à direita. Headline/CTA à esquerda em coluna de texto.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Pattern Interrupt / Stand Out ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (grid with one isolated element):
- Background: completely uniform solid {BACKGROUND_COLOR} ({BG_PRIMARY} soft white OR {BG_SECONDARY} charcoal OR {BG_SECONDARY_2} light gray), zero texture, zero noise, completely flat
- Main area (75% of image): uniform grid of {GRID_ITEMS_COUNT} identical elements (for example: simple {PATTERN_ELEMENT} shapes — small gray circles, pill bottles, question marks, people silhouettes) arranged in {GRID_COLS} columns by {GRID_ROWS} rows, perfectly spaced, all drawn in the same muted gray color {TEXT_MUTED} or {TEXT_MUTED_2}, flat 2D minimal illustration style, no shadows
- One single element at position "{HIGHLIGHT_POSITION}" (typically right-third or upper-center) is drastically different: rendered in vibrant {HIGHLIGHT_COLOR} ({ACCENT} orange / {ACCENT_2} yellow / {ACCENT_3} magenta / {ACCENT_4} green) and optionally slightly larger (110% scale) with a subtle soft halo glow around it
- Top 10% of image: small headline "{HEADLINE}" in {HEADLINE_COLOR} Montserrat Bold uppercase, very concise (3-5 words max), centered
- Bottom 15% of image: CTA button "{CTA_TEXT}" in solid {HIGHLIGHT_COLOR} background with contrasting text, bold uppercase, rectangular rounded corners

STYLE:
- Extreme minimalism, pattern-interrupt aesthetic, gallery-poster feel
- All elements flat 2D, no 3D rendering, no gradients, no shadows on pattern items
- Only the highlighted element has a soft glow halo
- All text solid flat colors, correct spelling mandatory
- Scroll-stopping by design — works at any thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Highlighted unique element
2. Surrounding grid pattern (at least 20 items visible)
3. Headline
4. CTA
5. Subheadline (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical grid layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 8-14%: Headline centered
- 14-85%: Vertical grid 4 columns x 10 rows of identical muted elements, one highlighted element at row 3-4 column 2-3
- 85-95%: CTA full-width button in highlight color

Everything else identical to base.
```

### Override 16:9 (yt_masthead)

```
Replace COMPOSITION with horizontal wide layout:
- Left 30%: Headline stacked above CTA button in text column
- Right 70%: Horizontal grid 10 cols x 4 rows of identical elements, highlighted element at center or right-center

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` / `"digital-course"` |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"gallery-poster"` |
| `HEADLINE` | sim | — | `"SEJA O DIFERENTE AOS 55+"` |
| `PATTERN_ELEMENT` | sim | — | `"small gray circles"` / `"generic pill bottles"` / `"question mark icons"` |
| `GRID_ITEMS_COUNT` | sim | `"48"` | `"30"` / `"48"` / `"60"` |
| `GRID_COLS` | sim | `"6"` | `"5"` / `"6"` / `"8"` |
| `GRID_ROWS` | sim | `"8"` | `"6"` / `"8"` / `"10"` |
| `HIGHLIGHT_POSITION` | sim | `"upper-right third"` | `"upper-right third"` / `"center"` / `"lower-center"` |
| `HIGHLIGHT_COLOR` | sim | `"#F97316"` | `"#F97316"` / `"#FACC15"` / `"#EC4899"` / `"#10B981"` |
| `BACKGROUND_COLOR` | sim | `"#FAFAFA"` | `"#FAFAFA"` / `"#0A0A0A"` / `"#E5E7EB"` |
| `HEADLINE_COLOR` | sim | `"#0A0A0A"` | `"#0A0A0A"` / `"#FFFFFF"` |
| `CTA_TEXT` | não | `"QUERO SER DIFERENTE"` | `"COMEÇAR HOJE"` |
| `TONE` | sim | `"empowering"` | `"empowering"` / `"gallery-cool"` / `"provocative"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (identificação):**
```
Todo mundo aos 55 toma vitaminas iguais.
Com resultados iguais (ou nenhum).

Creatina Douravita é diferente. E os resultados também.

Seja o ponto laranja da sua rotina.
```

**Primary Text — Variação B (direta):**
```
Ache o diferente.
Achou? Esse é o seu próximo suplemento.

Creatina Douravita — a única que entrega resultado real depois dos 55.
```

**Primary Text — Variação C (cool):**
```
82% das pessoas 55+ seguem o mesmo script.
As outras 18% escolhem diferente.

Bem-vindo ao grupo dos 18%.
```

**Título do anúncio (headline):**
- A: `Seja o diferente aos 55+`
- B: `Ache o ponto laranja`
- C: `A creatina que se destaca`

## Variações A/B do Formato

1. **V1 — Fundo Preto Gallery:** troque fundo claro por #0A0A0A; elementos da grade em cinza escuro, destaque em amarelo ou magenta neon. Estética "contemporary art gallery", melhor para audiência jovem 45-55.
2. **V2 — Forma Destoante:** em vez de cor, o elemento destaque tem forma diferente (ex.: grade de círculos + 1 estrela). Mais sutil, funciona em feed denso onde cor compete.
3. **V3 — Produto Real no Destaque:** substitua o elemento abstrato destoante por uma foto pequena do produto real (pote de creatina) em cor vibrante. Converte melhor em retargeting — linka o efeito ao produto específico.

## Compliance (BR)

- **CDC Art. 37:** a mensagem "seja diferente" deve ser cumprível — se o produto é igual aos concorrentes, vira propaganda enganosa.
- **Meta Ads:** pattern interrupt é aceito; cuidado para o elemento destaque não ser interpretado como "trigger warning" (cruz, caveira) — pode disparar review.
- **ANVISA (saúde):** não comparar diretamente com "vitaminas genéricas" — pode ser visto como denigração de categoria. Preferir linguagem de "escolha consciente".

## Export Specs

- Formato: PNG (preferido — grade precisa de nitidez) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F362-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Glow/halo complexo em torno do elemento destaque (melhor adicionar em Figma com blur)
- QR code
- Logo da marca em miniatura
- Seta dentro do CTA
- URL
- Microcopy legal embutida

## Erros Comuns

1. **Grade não-uniforme:** se os elementos "padrão" já variam entre si, o efeito Von Restorff morre. Todos os itens da grade devem ser IDÊNTICOS em cor, forma e tamanho.
2. **Elemento destaque pequeno demais:** precisa ocupar 1.5-2x a área visual de 1 célula da grade (cor + tamanho ajudam). Destaque só por cor às vezes some em thumbnails.
3. **Headline competindo visualmente:** se a headline é grande/colorida, rouba a atenção do elemento destaque. Headline deve ser discreta — o visual é o que carrega.
