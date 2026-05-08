---
id: F244
template_version: 2.0
name: Press / As Seen In
category: E-Commerce & DTC
subcategory: Authority & Press
industry: multi
ad_type: static
angles: [authority, social-proof, credibility, press-validation]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [brand-authority, cold-traffic-trust, premium-positioning, press-coverage-activation]
avoid_for: [fast-fashion-impulse, micro-brand-no-coverage, pure-discount]
event_tags: [press-coverage, launch, milestone, award]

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
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumbnail", aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_midarticle,  name: "Taboola Mid-Article",    aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: gdn_leaderboard,        reason: "728x90 — logos de veículo em fila ficam ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res destrói logos de imprensa" }
funnel_stage_primary: mofu
---

# Press / As Seen In

Anúncio estático que mostra **logos de veículos de imprensa/mídia** que cobriram a marca — "VOCÊ VIU NA GLOBO, FOLHA, GQ, VEJA". Empresta credibilidade jornalística para a marca. Usado em tráfego frio, posicionamento premium e após pico de coverage (entrevista, matéria, prêmio). Um dos formatos mais eficientes para reduzir desconfiança inicial.

## Psicologia

- **Transferência de autoridade institucional:** veículos tradicionais carregam décadas de confiança pública; a marca "herda" essa legitimidade por aparecer ao lado.
- **Redução de percepção de risco:** "se a Folha/GQ/Veja falou, provavelmente é sério" — baixa a barreira em audiência fria com alto custo de erro.

## Visual DNA

**Paleta (uso exato):**
- Fundo: creme editorial (#F4E8D4) ou grafite (#1A1A1A) — paleta de caderno de jornal
- Logos de imprensa: preservados em suas cores originais (geralmente preto ou cor do veículo)
- Accent: dourado (#D4A574) ou vermelho clássico jornalístico (#B5253B)
- Texto principal: grafite (#2A2A2A) sobre claro / creme (#F4E8D4) sobre escuro
- Divisor central: linha fina (#CCCCCC 1-2px)

**Tipografia:**
- Headline "AS SEEN IN" / "NA IMPRENSA": serif editorial clássica (Playfair Display, Georgia, Times New Roman Bold) em caixa alta — feel jornalístico
- Sub-headline/contexto: serif regular (Georgia Regular, Lora)
- Quotes/destaques: serif italic (Cormorant Italic)
- Brand wordmark: sans-serif refinada (Inter)

**Iluminação:** formato é majoritariamente tipográfico — iluminação se aplica só se houver produto em cena (natural editorial 45°, soft, sombra blur 20px opacidade 25%).

**Fundo:** textura papel jornal fine-art 5% grain ou flat color. Opcional: sutil linhas horizontais de guia (como em layout de jornal impresso).

**Saturação:** baixa, vibe editorial clássica, sem cores gritantes exceto accent específico.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Headline "NA IMPRENSA" / "AS SEEN IN" em serif bold caps no topo, centralizada
2. Sub-headline explicativa abaixo ("A Douravita foi destaque em…") em serif regular menor
3. Grid/fileira de 4-6 logos de veículos de imprensa, em escala de cinza ou cor original, distribuídos em 2 linhas × 3 colunas
4. Quote destacada (opcional): citação de matéria em italic abaixo dos logos ("'Referência em suplementação para longevidade.' — GQ Brasil")
5. Produto OU marca wordmark em canto inferior
6. Data/ano da cobertura em mono pequeno no canto

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-20%: Headline "NA IMPRENSA"
- 20-30%: Sub-headline
- 30-75%: Stack vertical de logos (1 ou 2 por linha, mais espaço por logo)
- 75-85%: Quote em italic centralizada
- 85-95%: Wordmark + ano

**16:9 (Masthead, Taboola):**
- Headline à esquerda 40%, fileira horizontal de logos à direita 60%
- Funciona como "headline bar" editorial clássico

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial "As Seen In / Press" authority static ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}, showcasing press mentions from major outlets.

COMPOSITION (editorial press-page layout):
- Background: {BACKGROUND_COLOR_HEX} flat with 5% fine newsprint paper grain texture, editorial magazine page aesthetic
- Top area (10-15%): headline "{HEADLINE_TEXT}" in Playfair Display Bold caps 60pt, {TEXT_COLOR}, centered, with a thin horizontal line 1px {ACCENT_HEX} underneath spanning 60% of width
- Sub-headline (15-22%): "{SUBHEADLINE}" in Georgia Regular 20pt, {TEXT_COLOR}, centered, max 1 line
- Middle area (22-65%): grid of {PRESS_LOGO_COUNT} press-outlet logos arranged in {LOGO_GRID} ({PRESS_LOGOS_LIST}), each logo at equal visual weight, in either grayscale {GRAYSCALE_STATE} or original brand colors, generous whitespace between logos, rendered as clean vector-style marks
- Below logos (65-78%): pull quote "{FEATURED_QUOTE}" in Cormorant Italic 24pt, {TEXT_COLOR}, 2 lines max, with open-close quote marks, source attribution "— {QUOTE_SOURCE}" in Georgia Regular 16pt after the quote
- Bottom area (78-92%): optional small product thumbnail {PRODUCT_HERO_VISUAL} in corner OR centered brand wordmark
- Bottom-right corner: tiny mono text "{COVERAGE_YEAR}" e.g., "2025" in IBM Plex Mono 12pt, {TEXT_COLOR}

STYLE:
- Editorial newspaper page aesthetic, New York Times / Folha de S. Paulo feel
- Typography dominates — this is a text-focused design
- Logos rendered cleanly as vector shapes, not photographs — NEVER invent logo names, use only the exact strings provided
- Paper grain visible, gives trust-document feel
- If product is shown, it's small and secondary
- All text solid flat color, correct spelling mandatory, press outlet names must be spelled exactly as given
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline "AS SEEN IN"
2. Press outlet logos
3. Sub-headline
4. Pull quote
5. Brand wordmark or product
6. Coverage year (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical press page:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): Headline "{HEADLINE_TEXT}" centered with underline
- Upper (20-30%): Sub-headline centered
- Middle (30-75%): Vertical stack of press logos — 1 or 2 logos per row, more generous spacing per logo than horizontal layout
- Lower (75-85%): Pull quote italic centered with attribution
- Bottom (85-95%): Brand wordmark + coverage year

Everything else (palette, typography, style) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `HEADLINE_TEXT` | sim | `"NA IMPRENSA"` | `"NA IMPRENSA"` / `"AS SEEN IN"` / `"DESTAQUE EM"` |
| `SUBHEADLINE` | sim | — | `"A Douravita foi coberta pelos principais veículos do país em 2025"` |
| `PRESS_LOGO_COUNT` | sim | `"6"` | `"4"` / `"6"` / `"8"` |
| `LOGO_GRID` | sim | — | `"2 rows × 3 columns"` / `"3 rows × 2 columns"` |
| `PRESS_LOGOS_LIST` | sim | — | `"GQ Brasil, Veja, Folha de São Paulo, Exame, Forbes Brasil, Valor Econômico"` |
| `GRAYSCALE_STATE` | sim | `"grayscale"` | `"grayscale"` / `"original colors"` |
| `FEATURED_QUOTE` | sim | — | `"Referência em suplementação para longevidade ativa no Brasil."` |
| `QUOTE_SOURCE` | sim | — | `"GQ Brasil, Agosto 2025"` |
| `PRODUCT_HERO_VISUAL` | não | — | `"matte-black jar with gold label, small, corner placement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial-authority"` | `"editorial-authority"` / `"classic-newspaper"` / `"minimal-premium"` |
| `COVERAGE_YEAR` | sim | — | `"2025"` / `"2024—2025"` |
| `BACKGROUND_COLOR_HEX` | sim | `"#F4E8D4"` | `"#F4E8D4"` / `"#FFFFFF"` / `"#1A1A1A"` |
| `TEXT_COLOR` | sim | `"#2A2A2A"` | `"#2A2A2A"` / `"#F4E8D4"` |
| `ACCENT_HEX` | sim | `"#B5253B"` | `"#B5253B"` / `"#D4A574"` |
| `TONE` | sim | `"editorial-authoritative"` | `"editorial-authoritative"` / `"classic-journalistic"` / `"minimal-premium"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoridade):**
```
2025 foi um ano diferente pra gente.

GQ, Veja, Folha, Exame — os veículos que acompanham tendências sérias abriram espaço pra contar o que a Douravita está fazendo em suplementação para longevidade.

O que estamos fazendo de diferente? Respondemos no link da bio.
```

**Primary Text — Variação B (humilde):**
```
A gente não gosta muito de alardear cobertura na imprensa.

Mas acho justo registrar: em 2025, nossa linha de creatina e colágeno foi destacada em 6 grandes veículos brasileiros.

Obrigado pela confiança. Seguimos.
```

**Primary Text — Variação C (convidativa):**
```
"Referência em suplementação para longevidade ativa no Brasil." — GQ Brasil

É o tipo de coisa que não escrevem sobre qualquer marca. Vem conhecer o que tá por trás dessa frase.
```

**Título do anúncio (headline):**
- A: `Douravita na GQ, Veja, Folha`
- B: `Destaque na imprensa 2025`
- C: `A marca que a imprensa destacou`

## Variações A/B do Formato

1. **V1 — Fundo Preto Premium:** fundo grafite (#1A1A1A) + logos em branco/cinza + accent dourado. Vibe mais "premium empresa", funciona para B2B e finanças.
2. **V2 — Full Quote Focus:** substituir grid de logos por quote gigante em serif italic ocupando 60% da imagem + pequena linha de logos compactos abaixo. Foco no que foi dito, não em quantos falaram.
3. **V3 — Capa de Revista Real:** mostrar uma capa ou página de revista verdadeira (mockup) com a marca destacada + outros logos menores ao redor. Prova visual mais forte mas exige direitos de uso.

## Compliance (BR)

- **CDC Art. 37:** logos de veículos SÓ podem ser usados se a marca foi genuinamente coberta. Usar logo sem cobertura real = propaganda enganosa grave (sujeita a processo do veículo).
- **Direito autoral / marca registrada:** logos de veículos são marca registrada. Uso publicitário pode exigir licença; geralmente permitido em "fair use editorial" mas risco existe.
- **Meta Ads:** ad com muitos logos de mídia às vezes é flagged por automated review (parece aggregator). Ter prints das matérias disponíveis em caso de apelação.
- **Quote attribution:** quote precisa ser literal ou com contexto claro — parafrase não documentada = engano.

## Export Specs

- Formato: PNG (logos + tipografia editorial precisam de crispness absoluto)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F244-{marca-slug}-press-{ano}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos:
- Logos reais de veículos de imprensa (modelo aproxima letras — SEMPRE inserir vetores oficiais em pós-produção)
- URLs específicos das matérias
- Thumbnails reais das páginas de revista
- Disclaimer legal ("*veja matérias completas em...")
- Selo/prêmio específico com formato protegido
- QR code para clipping press

## Erros Comuns

1. **Logos inventados pelo modelo:** Nano Banana vai tentar "desenhar" logos e frequentemente erra tipografia do veículo. Sempre inserir vetores oficiais DEPOIS. Deixar placeholders no prompt ou usar grid vazio com labels.
2. **Excesso de logos:** mais de 8 logos em feed achata cada um. 4-6 é o sweet spot. Qualidade > quantidade de endorsement.
3. **Headline genérica:** "TEMOS MÍDIA" é vago. "NA IMPRENSA — 2025" ou "AS SEEN IN" com data/contexto cria autoridade específica e datada.
