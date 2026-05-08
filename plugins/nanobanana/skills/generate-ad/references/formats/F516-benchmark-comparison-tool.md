---
id: F516
template_version: 2.0
name: Benchmark / Comparison Tool
category: Lead Generation & Interactive
subcategory: Self-Benchmarking
industry: multi
ad_type: static
angles:
- curiosidade-competitiva
- autoavaliacao
- racional
- autoridade
- gap-identification
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen-b2b
- saas-audit
- ecom-mid-funnel
- email-capture-alta-intencao
avoid_for:
- audiencia-cold-impulso
- produto-emocional-puro
- baixo-ticket
event_tags:
- end-of-year-review
- q-benchmarks
- industry-report-season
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
    name: Taboola Feed Thumbnail
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_midarticle
    name: Taboola Mid-Article
    aspect: '16:9'
    pixels: 1200x628
  - id: gdn_billboard
    name: GDN Billboard
    aspect: '16:9'
    pixels: 970x250
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 — gráfico de benchmark não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — inviável para comparação visual
  - id: fb_right_column
    reason: Low-res desktop compromete detalhe do gráfico
template_color_defaults:
  BG_PRIMARY: '#FFFFFF'
  BG_SECONDARY: '#F9FAFB'
  TEXT_PRIMARY: '#111827'
  BG_PRIMARY_2: '#E5E7EB'
  BG_PRIMARY_3: '#9CA3AF'
  BG_PRIMARY_4: '#10B981'
  ACCENT: '#F97316'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
---

# Benchmark / Comparison Tool

Anúncio estático que mostra um gráfico de benchmark comparando o usuário (ou marca do usuário) com a média do mercado — barra/linha/ponto destacado + "você está aqui" vs "média do setor" + CTA "ver meu benchmark". Usar para lead-gen qualificado, audit tools, relatórios personalizados que dependem de dado do usuário.

## Psicologia

- **Curiosidade competitiva:** "como estou comparado aos outros?" é pergunta compulsiva — especialmente em B2B/profissional. O gráfico parcialmente preenchido gera fome de completude.
- **Gap identification:** ver distância visual entre "você" e "top performers" ativa dissonância cognitiva que pede resolução (= download/consulta/produto).

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco #FFFFFF ou cinza muito claro #F9FAFB (estética dashboard limpo)
- Grid do gráfico: cinza claro #E5E7EB 1px
- Barra/ponto "você": vermelho-laranja #F97316 ou amarelo #FACC15 (destaque)
- Barra/ponto "média mercado": cinza médio #9CA3AF
- Barra/ponto "top performers": verde #10B981
- Texto principal: cinza-escuro #111827
- CTA: preto sólido #000000 com texto branco

**Tipografia:**
- Headline: sans-serif bold (Inter Bold, Manrope Bold)
- Labels do gráfico: Inter Medium
- Números: tabular bold
- CTA: Inter Bold caixa alta
- Micro-copy: Inter Regular 12pt

**Iluminação:** nenhuma — estética data-viz flat dashboard. Drop shadow muito sutil (1px blur, 5% opacidade) nos elementos do gráfico.

**Fundo:** solid white ou muito claro com dotted grid 2% opacidade. Sem textura orgânica.

**Saturação:** paleta baixa saturação, laranja e verde são os destaques.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline top (1-2 linhas): "Você está acima ou abaixo da média?"
2. Gráfico central (ocupa 55% do frame) — barras horizontais ou pontos em escala, 3 elementos:
   - "Top 10%" (verde, posição alta)
   - "Média do mercado" (cinza, posição média)
   - "Você" (laranja, com seta anotativa "VOCÊ ESTÁ AQUI")
3. Texto contextual abaixo do gráfico (ex: "Seu score: 62. Média: 71.")
4. CTA "VER MEU BENCHMARK" na base
5. Logo + micro-copy rodapé

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 8-15%: logo + headline 1 linha
- 15-70%: gráfico dominante vertical (barras empilhadas) com os 3 pontos comparados
- 70-82%: texto contextual + "Você está no percentil X"
- 82-92%: CTA full-width
- 92-100%: micro-copy fonte

**16:9 (Taboola / GDN Billboard — wide):** suportado. Layout: headline top-full-width, gráfico horizontal ocupando 65% (com 3 pontos/barras), texto contextual + CTA à direita (35%).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean data-visualization benchmark comparison static ad in {ASPECT_RATIO} aspect ratio for the benchmark tool "{BENCHMARK_TOOL_NAME}".

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} or very {BG_SECONDARY} with optional 2% dotted grid pattern
- Top (5-18%): headline "{HEADLINE}" in {TEXT_PRIMARY} bold sans-serif (Inter Bold), 1 to 2 lines, left-aligned, with optional emphasis word underlined or highlighted
- Middle (20-70%): horizontal bar chart or dot plot occupying 55 percent of frame width, with thin {BG_PRIMARY_2} 1px grid lines, showing 3 labeled elements from bottom to top:
 - "{LOW_LABEL}" bar in mid {BG_PRIMARY_3} at low position with value "{LOW_VALUE}"
  - "{MID_LABEL}" bar in medium gray at middle position with value "{MID_VALUE}"
 - "{TOP_LABEL}" bar in vibrant {BG_PRIMARY_4} at high position with value "{TOP_VALUE}"
 - "{YOU_LABEL}" bar in vibrant {ACCENT} with annotative arrow and small label "VOCE ESTA AQUI" in bold orange, positioned between mid and top
- Below chart: contextual line "{CONTEXT_LINE}" in dark gray (e.g. "Seu score: 62 / Media do mercado: 71 / Top 10 percent: 89")
- Bottom (82-92%): rectangular CTA button {CTA_BG} with white bold uppercase text "{CTA_TEXT}"
- Bottom-left: small brand logo and micro-copy "{MICROCOPY}" in gray regular 12pt

STYLE:
- Clean data-journalism dashboard aesthetic, flat data-viz design
- No photographic lighting; subtle 1px drop shadow on bars only
- All text is solid flat colors with correct spelling mandatory
- Bar lengths tabular-aligned to numerical values
- "VOCE" bar stands out via orange color and arrow annotation
- Feels like a Bloomberg/FT chart simplified for social
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. "VOCE" bar and annotation
2. Chart with 3 benchmark bars
3. Headline
4. Context line
5. CTA button
6. Logo and micro-copy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (8-15%): brand logo + 1-line headline "{HEADLINE}"
- Middle-upper (15-70%): vertical bar chart with 3 stacked or side-by-side bars:
  - Top bar: "{TOP_LABEL}" in green with value
  - Middle bar: "{MID_LABEL}" in gray with value
  - Bottom bar: "{YOU_LABEL}" in orange with arrow annotation "VOCE ESTA AQUI"
- Middle-lower (70-82%): context line "{CONTEXT_LINE}" centered
- Bottom (82-92%): full-width black CTA button with white bold uppercase text "{CTA_TEXT}"
- Bottom (92-100%): micro-copy "{MICROCOPY}"

Everything else (palette, chart grid, typography rules) identical to base.
```

### Override 16:9 (Taboola / GDN Billboard wide)

```
Replace COMPOSITION with horizontal editorial layout:
- Top (10-25%): full-width headline "{HEADLINE}"
- Left 65%: horizontal bar chart with 3 bars labeled and the orange "VOCE" bar with arrow
- Right 35%: vertically stacked context line and black CTA button with white text
- Bottom strip: micro-copy "{MICROCOPY}"

Everything else identical to base. Ensure legibility at 628px height.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BENCHMARK_TOOL_NAME` | sim | — | `"Benchmark de Longevidade Douravita"` |
| `HEADLINE` | sim | — | `"Voce esta acima ou abaixo da media dos brasileiros 55+?"` |
| `LOW_LABEL` | sim | — | `"Abaixo da media"` |
| `LOW_VALUE` | sim | — | `"45"` |
| `MID_LABEL` | sim | — | `"Media do mercado"` |
| `MID_VALUE` | sim | — | `"71"` |
| `TOP_LABEL` | sim | — | `"Top 10%"` |
| `TOP_VALUE` | sim | — | `"89"` |
| `YOU_LABEL` | sim | — | `"Voce"` |
| `CONTEXT_LINE` | sim | — | `"Seu score estimado: 62 / Top 10 percent: 89"` |
| `CTA_TEXT` | sim | `"VER MEU BENCHMARK"` | `"FAZER MEU BENCHMARK"` |
| `MICROCOPY` | sim | — | `"Baseado em 2.847 respostas / Douravita 2026"` |
| `TONE` | sim | `"rational-competitive"` | `"rational-competitive"` / `"saas-analytical"` |
| `PRODUCT_CATEGORY` | sim | `"benchmark-tool"` | `"benchmark-tool"` / `"audit-lead-magnet"` |
| `PRODUCT_STYLE` | sim | `"data-viz-clean"` | `"data-viz-clean"` / `"dashboard-flat"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `PALETTE_VARIANT` | não | `"white-clean"` | `"white-clean"` / `"dark-dashboard"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (curiosidade competitiva):**
```
Score médio de longevidade dos brasileiros 55+: 71/100.
Top 10%: 89/100.

Onde você está?

Em 2 minutos a gente calcula — baseado em 5 marcadores (energia, sono, força, humor, nutrição).
Link na bio. Sem cadastro pra começar.
```

**Primary Text — Variação B (gap):**
```
A diferença entre o brasileiro 55+ médio e o top 10% é de 18 pontos. Tem muita coisa em 18 pontos.

Descobre onde VOCÊ está e o que te separa do próximo tier. Leva 2 minutos.
```

**Primary Text — Variação C (direta):**
```
Teste grátis. 2 minutos. 1 score de 0 a 100.
Descobre se você está acima ou abaixo da média aos 55+.
```

**Título do anúncio (headline):**
- A: `Teste seu score de longevidade`
- B: `Acima ou abaixo da média 55+?`
- C: `Benchmark Douravita em 2 minutos`

## Variações A/B do Formato

1. **V1 — Dark Dashboard:** fundo branco → cinza-escuro #111827, texto branco, barras verde/laranja mantidas. Tom mais "SaaS premium", melhor em B2B/finance.
2. **V2 — Gráfico de Radar/Spider:** trocar barras por radar com 5 eixos (energia, sono, músculo etc.) mostrando "você" vs "média". Mais visual, ideal para múltiplos marcadores.
3. **V3 — Só 2 Pontos (Você vs Média):** simplificar para 2 barras (remove top 10%). Mais direto, funciona em cold audience que precisa de simplicidade.

## Compliance (BR)

- **Meta Ads — Claims Verificáveis:** valores de benchmark devem ter fonte citada. Se o ad alega "média 71" mas nenhum estudo sustenta = reprovação.
- **CDC + Transparência:** disclaimer de metodologia obrigatório ("*baseado em n=X, período, fonte"). Sem fonte visível, CRÍTICA ao anúncio.
- **LGPD:** se benchmark exige inputs sensíveis (saúde, renda), opt-in explícito + criptografia declarada na landing.

## Export Specs

- Formato: PNG (preservar nitidez de barras/grid) ou JPG 95% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F516-{benchmark-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay (Figma/Canva):
- Seta/ícone dentro do CTA
- Logo da marca em miniatura
- Fine print ("*benchmark baseado em amostra citada; resultado individual pode variar")
- URL curto do tool
- Selos (LGPD, ISO)

## Erros Comuns

1. **"Você" invisível:** se a barra/ponto "você" não tem destaque visual (cor diferente + arrow), o gráfico vira dado genérico — perde o gancho pessoal. Sempre usar cor vibrante única + annotação.
2. **Muitos pontos comparados (5+):** sobrecarrega. Máximo 3-4 categorias de benchmark (ex: abaixo / média / você / top 10%). Mais que isso exige landing, não anúncio.
3. **Sem fonte de dados:** benchmark sem "n=X, fonte" parece fabricado. Micro-copy com origem é obrigatório mesmo que pequeno.
