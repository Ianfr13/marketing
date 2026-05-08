---
id: F498
template_version: 2.0
name: Awareness / Education First
category: Nonprofit & Causes
subcategory: Awareness & Education
industry: multi
ad_type: static
angles:
- education
- awareness
- curiosidade
- authority
- myth-busting
funnel_stages:
- tofu
funnel_stage_primary: mofu
audience_temp:
- cold
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- brand-awareness
- lead-gen
- thought-leadership
- list-building
avoid_for:
- bofu
- flash-sale
- impulse-buy
- warm-retargeting-direct-ask
event_tags:
- awareness-month
- world-day-of-x
- curriculum-launch
- myth-busting-campaign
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
  - id: taboola_feed_thumbnail
    name: Taboola Thumbnail
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_feed_square
    name: Taboola Square Native
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_midarticle
    name: Taboola Mid-Article
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1920x1080
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para estatística + fonte + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — insuficiente
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop destrói legibilidade do dado
template_color_defaults:
  BG_PRIMARY: '#FFFFFF'
  BG_SECONDARY: '#FAF9F6'
  TEXT_MUTED: '#6B7280'
  ACCENT: '#1D4ED8'
  TEXT_PRIMARY: '#1F2937'
  CTA_BG: '#1D4ED8'
  CTA_TEXT: '#FFFFFF'
---

# Awareness / Education First

Anúncio estático que informa antes de pedir — apresenta um fato, estatística ou mito desmentido relevante à causa, com fonte auditável citada. Visual editorial de artigo científico. Usar em topo de funil para audiências frias, campanhas de awareness month e list-building por curiosidade.

## Psicologia

- **Autoridade epistêmica:** fato com fonte citada (Harvard, OMS, IBGE) transfere credibilidade ao anunciante — doador que aprende primeiro doa depois com 3x mais retenção.
- **Curiosity gap:** estatística contra-intuitiva (ex: "67% dos brasileiros 55+ perdem massa muscular sem saber") ativa o reflexo de busca por informação — clique orgânico antes do ask.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco puro #FFFFFF ou papel editorial #FAF9F6
- Texto primário: carvão profundo #1F2937
- Destaque numérico: azul-dado #1D4ED8 ou verde-dado #059669
- Fonte citada: cinza médio #6B7280
- Linha/divisor: cinza claro #E5E7EB
- CTA: azul-dado sólido com texto branco

**Tipografia:**
- Estatística gigante: sans-serif ultra-bold condensada (Anton, Barlow Condensed)
- Headline/explicação: serifa editorial (Source Serif, Lora, Merriweather)
- Fonte citada: sans-serif caixa baixa itálica (Inter Italic)
- CTA: sans-serif bold (Inter Bold)

**Iluminação:** N/A — formato quase 100% tipográfico.

**Fundo:** branco liso com 2% grain sutil para evitar banding. Opcional: elemento gráfico conceitual minimalista (ícone, gráfico simplificado, símbolo matemático) em azul dessaturado.

**Saturação:** neutra. O único azul saturado é a estatística.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Topo: kicker small-caps cinza "VOCÊ SABIA?" ou "DADOS QUE PRECISAM SER DITOS"
2. Estatística gigante em azul-dado (ex: "67%") ocupando 35% da altura, ultra-bold
3. Headline explicativa em serifa (2 linhas) abaixo da estatística
4. Fonte citada em itálico pequeno: "Fonte: IBGE 2024 · PNAD Contínua"
5. Divisor horizontal fino
6. CTA outline azul (menos agressivo que preenchido): "Quero Saber Mais"
7. Logo da causa canto inferior-direito pequeno

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: kicker "VOCÊ SABIA?"
- 12-50%: estatística gigante centralizada
- 50-72%: headline explicativa serifa
- 72-80%: fonte citada
- 80-90%: CTA full-width outline
- 96%: logo pequeno

**16:9 (wide — yt_masthead, taboola, etc.):**
- SUPORTADO. Layout horizontal:
- Esquerda 40%: estatística gigante em azul-dado
- Centro-direita 50%: headline serifa + fonte citada + CTA pequeno alinhado à esquerda
- Canto inferior-direito: logo da causa

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial awareness nonprofit ad in {ASPECT_RATIO} aspect ratio for {CAUSE_NAME}, centered on a verifiable statistic.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} or editorial paper {BG_SECONDARY} with subtle 2 percent grain to avoid banding
- Top-center (8 percent): small-caps tracked kicker "{KICKER}" in {TEXT_MUTED} sans-serif
- Center-upper (35 percent height): massive statistic "{STAT_NUMBER}" in ultra-bold condensed sans-serif (Anton / Barlow Condensed style) in data-{ACCENT}, centered, dramatic scale, numeric and symbol characters only
- Below statistic: explanatory headline "{HEADLINE}" in editorial serif (Source Serif / Merriweather Bold style) dark charcoal {TEXT_PRIMARY}, 2 lines max, centered
- Below headline: source citation "{SOURCE}" in italic sans-serif medium gray small scale
- Thin horizontal divider line 1px medium gray spanning 60 percent width, centered
- Bottom (12 percent): rectangular outline CTA button with data-{CTA_BG} border and matching text "{CTA_TEXT}"
- Bottom-right corner: small wordmark logo of "{CAUSE_NAME}" in charcoal

STYLE:
- Editorial, Pew Research report polish, data-first credibility
- All text elements use solid flat colors with correct spelling mandatory
- No photography, no illustrations; typography and the single statistic are the entire composition
- Neutral palette with data-blue as the only saturated accent
- Feels like a New York Times magazine infographic, not a marketing ad
- Scroll-stopping through the scale of the number and the curiosity it sparks
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Statistic number
2. Headline explanation
3. Source citation
4. CTA button
5. Kicker
6. Cause logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-18%): small-caps kicker "{KICKER}" centered gray
- 18-52%: massive statistic "{STAT_NUMBER}" centered in data-blue ultra-bold condensed
- 52-72%: explanatory headline "{HEADLINE}" in editorial serif charcoal, 3 lines max centered
- 72-80%: source citation "{SOURCE}" in italic gray small
- 82-92%: full-width outline CTA button with data-blue border and text
- 96%: small cause logo centered

Everything else (white background, neutral palette, editorial polish) identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola / GDN Billboard)

```
Wide horizontal layout:
- Left 40 percent: massive statistic "{STAT_NUMBER}" centered in data-blue ultra-bold
- Right 55 percent: headline "{HEADLINE}" in editorial serif charcoal left-aligned + source citation below in italic gray + outline CTA button aligned left
- Bottom-right corner: small cause logo
- Top-left: small kicker "{KICKER}"

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CAUSE_NAME` | sim | — | `"Instituto Douravita"` |
| `KICKER` | sim | `"VOCÊ SABIA?"` | `"DADOS QUE PRECISAM SER DITOS"` |
| `STAT_NUMBER` | sim | — | `"67%"` |
| `HEADLINE` | sim | — | `"dos brasileiros com 55+ perdem massa muscular sem perceber."` |
| `SOURCE` | sim | — | `"Fonte: Estudo ELSI-Brasil · Fiocruz 2024"` |
| `CTA_TEXT` | sim | `"Quero Saber Mais"` | `"Ler o Estudo"` / `"Entender Melhor"` |
| `TONE` | sim | `"editorial"` | `"editorial"` / `"revelatory"` / `"calm-authority"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-awareness"` | `"nonprofit-awareness"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"data-viz"` / `"myth-busting"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `HIGHLIGHT_COLOR` | não | `"#1D4ED8"` | `"#059669"` / `"#DC2626"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (educação calma):**
```
67%.

É o percentual de brasileiros acima dos 55 anos que estão perdendo massa muscular sem perceber — a condição é chamada de sarcopenia e está por trás de quedas, fraturas, perda de autonomia.

A boa notícia: é reversível com nutrição adequada, proteína suficiente e treino de força. A má: pouca gente sabe que tem.

Criamos um guia gratuito em parceria com nutricionistas e geriatras. Baixe e envie pra sua mãe.
```

**Primary Text — Variação B (myth-busting):**
```
Todo mundo "sabe" que envelhecer é perder força.

Mas o estudo ELSI-Brasil (Fiocruz, 2024) mostrou o contrário: 67% das perdas são preveníveis — e metade é reversível, mesmo aos 70 anos.

O que explicam os 33% restantes? Explicamos no guia.
```

**Primary Text — Variação C (curto):**
```
67% dos brasileiros 55+ perdem massa muscular sem perceber.

E a maior parte disso dá pra reverter.
```

**Título do anúncio (headline):**
- A: `67% Perdem Massa Muscular Após os 55`
- B: `Sarcopenia: O Que os Dados Revelam`
- C: `A Ciência da Longevidade Ativa`

## Variações A/B do Formato

1. **V1 — Destaque Verde-Dado:** troque azul #1D4ED8 por verde #059669. Sensação mais "health data" — ideal para temas de saúde preventiva.
2. **V2 — Myth vs Fact:** divida o frame em duas colunas, esquerda = "MITO" com frase comum riscada, direita = "FATO" com estatística. Formato dialético.
3. **V3 — Gráfico Minimalista:** substitua número grande por mini-gráfico de barras (3 barras comparando países ou faixas etárias) com o destaque em azul. Mais data-viz, para audiências analíticas.

## Compliance (BR)

- **CDC Art. 37:** estatística DEVE ser verdadeira, atual (<3 anos) e ter fonte auditável. Número sem fonte = propaganda enganosa.
- **Meta Ads:** formato de awareness em saúde deve evitar claims absolutos ("causa doença X") — usar "está associado a" ou "é fator de risco para" conforme literatura.
- **ANVISA:** se a causa é de saúde, não indicar tratamento específico na imagem — educação geral, encaminhamento ao médico sempre.

## Export Specs

- Formato: PNG (texto vetorial crisp) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F498-{tema-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve gerar estes elementos — adicione em overlay:
- Logo oficial da causa em vetor
- Link completo da fonte (DOI ou URL do estudo) em fine print
- QR code para guia/material educativo completo
- Fine print sobre metodologia da estatística
- URL curta com UTM de awareness
- Ícone/flecha do botão CTA

## Erros Comuns

1. **Número sem fonte visível:** derruba credibilidade instantaneamente. Fonte SEMPRE abaixo da headline, mesmo que em fonte pequena.
2. **Estatística manipulada ("9 em cada 10 dizem..."):** autoridade só funciona com números auditáveis de órgãos oficiais. Evitar "pesquisas internas" sem metodologia.
3. **CTA direct-ask ("Doe Agora"):** quebra o contrato de educação-primeiro. CTA deve ser "Quero Saber Mais" / "Ler Estudo" — a doação vem depois, no nurture.
