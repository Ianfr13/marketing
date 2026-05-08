---
id: F278
template_version: 2.0
name: Biohacking / Optimization
category: Saúde
subcategory: Biohacking & Performance Optimization
industry: health
ad_type: static
angles:
- autoridade
- performance
- dados
- otimizacao
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- retargeting
- launch
- upsell-premium
avoid_for:
- cold-audience
- budget-baixo
- audiencia-generalista
event_tags:
- new-year-reset
- launch
- longevity-month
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
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_feed_thumbnail
    name: Taboola Feed
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: fb_marketplace
    reason: Marketplace é compra impulsiva — biohacking exige contexto
  - id: gdn_leaderboard
    reason: 728x90 — dados e gráficos não cabem legíveis
  - id: gdn_mobile_banner
    reason: 320x50 — text_heavy impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — perde legibilidade dos dados
template_color_defaults:
  BG_PRIMARY: '#0A0A0F'
  BG_SECONDARY: '#0F1B2E'
  TEXT_PRIMARY: '#FFFFFF'
  TEXT_PRIMARY_2: '#00F0A0'
  ACCENT: '#00D9FF'
  CTA_BG: '#00F0A0'
  TEXT_MUTED: '#8B92A8'
  CTA_TEXT: '#FFFFFF'
---

# Biohacking / Optimization

Anúncio estático com estética futurista-clínica — dashboard de métricas biométricas (HRV, sono, VO2, glicose) visualizado como data viz escura, produto/serviço posicionado como "upgrade do sistema operacional humano". Usar para público informado que busca performance mensurável e valoriza prova quantitativa.

## Psicologia

- **Controle via dados:** gráficos e métricas transformam "sentir-se melhor" em "score mensurável" — ativa o cérebro de quem já tem wearable/Oura/Whoop.
- **Tribo de outliers:** estética dark-tech sinaliza "isto não é suplemento genérico de farmácia, é do ecossistema Huberman/Attia" — fideliza early adopters.

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto profundo (#0A0A0F) com gradiente radial azul-escuro (#0F1B2E) no centro
- Destaque principal: verde-neon performance (#00F0A0) ou âmbar-lab (#FFB400)
- Linhas de dados: ciano elétrico (#00D9FF) e magenta suave (#FF3E88)
- Tipografia primária: branco (#FFFFFF) e cinza técnico (#8B92A8)
- CTA: verde-neon sólido (#00F0A0) sobre preto

**Tipografia:**
- Headline: sans-serif geométrica bold (Neue Haas Grotesk Display, Space Grotesk) — 34-44pt
- Métricas/dados: mono técnica (JetBrains Mono, IBM Plex Mono) — 14-20pt
- Labels secundárias: Inter Medium caixa alta, letterspacing aumentado
- CTA: Inter Bold caixa alta

**Iluminação:** produto (se houver) iluminado com key light dura a 30° topo-direita, rim light ciano na borda oposta para contraste neon. Specular metálico marcado.

**Sombra:** drop shadow de 60° com blur 40px, opacidade 50% preto sobre fundo dark (glow mais que sombra).

**Fundo:** textura de grade/grid sutil (10% opacidade), com pontos de luz tipo starfield. Noise 4% para evitar banding em pretos.

**Saturação:** fundo dessaturado, acentos em neon saturado para contraste de "display".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top-left: headline em 2 linhas com ponto neon acima (indicador "live")
2. Centro-esquerda: card de dashboard com 3 KPIs principais (ex: "HRV 72ms ↑", "Sono REM 94min", "VO2 Max 48")
3. Direita (40% largura): produto ou mockup de app com dados em tempo real, iluminação dark-lab
4. Mid-bottom: gráfico linha horizontal minimalista (waveform ou time series) atravessando o frame
5. Bottom-right: CTA neon pílula
6. Bottom-left: labels técnicos pequenos tipo "n=48 | p<0.01" para ancorar autoridade

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: headline + indicador live
- 15-45%: stack vertical de 3 cards KPI (um por linha), com números grandes em mono
- 45-70%: produto/mockup centralizado
- 70-82%: gráfico linha horizontal + labels técnicos
- 82-92%: CTA neon full-width
- 92-100%: micro-compliance

**16:9 (wide — yt_masthead, taboola):** SUPORTADO. Layout em duas colunas: esquerda = stack de 3 KPI cards + headline; direita = produto/mockup + gráfico contínuo. Usar muita respiração dark entre elementos.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a futuristic Biohacking Optimization ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with subtle radial gradient to {BG_SECONDARY} at center, thin 10% opacity grid pattern overlay, scattered star-like light points, 4% film grain to prevent banding
- Top-left: headline "{HEADLINE}" in geometric bold sans-serif (Neue Haas Grotesk Display), {TEXT_PRIMARY}, 2 lines, with a small neon {TEXT_PRIMARY_2} circular indicator above it suggesting a "live" signal
- Center-left: glass-morphic dashboard card with 3 KPI tiles showing "{KPI_1_LABEL}: {KPI_1_VALUE}", "{KPI_2_LABEL}: {KPI_2_VALUE}", "{KPI_3_LABEL}: {KPI_3_VALUE}" — metric values in technical mono typography (JetBrains Mono), large, white, with small {ACCENT} arrow indicators
- Right 40% of frame: photorealistic {PRODUCT_HERO_VISUAL} with dark-lab studio lighting — hard key light from top-right at 30 degrees, cyan rim light on opposite edge creating neon separation, sharp metallic specular highlights
- Middle-bottom: thin horizontal waveform / time-series graph spanning the frame, drawn in neon green and cyan lines, minimalist
- Bottom-right: neon {CTA_BG} rounded pill CTA button with black bold text "{CTA_TEXT}"
- Bottom-left: tiny technical labels "{CITATION_LINE}" in {TEXT_MUTED} mono typography establishing authority

STYLE:
- Dark-tech editorial aesthetic — inspired by Whoop, Oura, Levels Health visual language
- Glow over drop-shadow — elements feel emissive, not pasted
- Product has dark-lab photographic lighting with neon rim; all UI/text is flat vector
- Data visualizations feel real and precise, not decorative
- All text uses solid flat colors, correct spelling mandatory
- Numbers and acronyms must be technically plausible
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline with live indicator
2. KPI dashboard card
3. Product hero
4. CTA button
5. Waveform graph
6. Citation labels (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (12-22%): Headline "{HEADLINE}" centered with neon indicator above
- Upper-middle (22-48%): Vertical stack of 3 KPI tiles, one per line, large mono numbers
- Middle (48-70%): Product or app mockup centered, dark-lab lighting
- Lower-middle (70-82%): Thin horizontal waveform + tiny citation labels
- Lower (82-92%): Full-width neon green rounded pill CTA with black bold text
- Bottom (92-98%): Micro-compliance line

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola)

```
Replace COMPOSITION with wide horizontal layout:
- Left 50%: headline with live indicator (top), 3 KPI cards stacked vertically (mid), citation labels (bottom)
- Right 45%: product hero with dark-lab lighting + continuous waveform graph beneath; neon CTA pill in lower-right corner
- Background: same deep black gradient with grid pattern, widened

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita Longevidade Stack"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"3 matte-black supplement jars aligned, Douravita branding, dark lab setting"` |
| `PRODUCT_STYLE` | sim | `"dark-tech"` | `"dark-tech"` / `"lab-clinical"` / `"biohacker-premium"` |
| `PRODUCT_CATEGORY` | sim | `"longevity-stack"` | `"longevity-stack"` / `"nootropic"` / `"wearable"` |
| `HEADLINE` | sim | — | `"O protocolo.\nQuantificado."` |
| `KPI_1_LABEL` | sim | — | `"HRV"` |
| `KPI_1_VALUE` | sim | — | `"+18% em 30d"` |
| `KPI_2_LABEL` | sim | — | `"Sono REM"` |
| `KPI_2_VALUE` | sim | — | `"94 min / noite"` |
| `KPI_3_LABEL` | sim | — | `"VO2 Max"` |
| `KPI_3_VALUE` | sim | — | `"48 ml/kg/min"` |
| `CITATION_LINE` | sim | `"n=48 | p<0.01 | estudo interno Douravita 2025"` | `"meta-análise 12 RCTs, PubMed 2024"` |
| `TONE` | sim | `"tech-autoridade"` | `"tech-autoridade"` / `"cientifico-frio"` / `"performance"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"Acessar Protocolo"` | `"Ver Estudo"` / `"Começar Stack"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#FFB400"` (âmbar substituindo verde neon) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoridade / dados):**
```
Stack de 3 compostos. Dose clínica. Zero proprietary blend.

Creatina (5g) + Magnésio L-Treonato (2g) + Ômega-3 concentrado (3g DHA/EPA).

Em 30 dias, no nosso estudo piloto: HRV +18%, REM +12 min, força +12% em 12 semanas.

Não é milagre. É dose correta dos ativos certos.
```

**Primary Text — Variação B (tribo / performance):**
```
O mesmo protocolo que Peter Attia e Andrew Huberman defendem — sem importar.

Douravita Longevidade Stack: creatina clínica + magnésio cognitivo + ômega-3 concentrado. Fórmula brasileira, qualidade lab, preço justo.

Pra quem trata saúde como projeto de engenharia.
```

**Primary Text — Variação C (direta / técnica):**
```
Protocolo completo. Um pedido, 30 dias.

Douravita Longevidade Stack — dados no link.
```

**Título do anúncio (headline):**
- A: `Stack quantificado. 30 dias de dados.`
- B: `Protocolo Huberman, versão nacional`
- C: `Creatina + Mg + Ômega-3 em dose clínica`

## Variações A/B do Formato

1. **V1 — Âmbar em vez de neon verde:** substitua #00F0A0 por âmbar-lab #FFB400. Percebido como "clínico antigo / reliable" em vez de "tech novo". Bom para audiência 45+ que desconfia de estética cyber.
2. **V2 — Wearable mockup em vez de pote:** substitua produto por smartwatch/Oura ring com UI de dados visível. Posicione produto Douravita como elemento menor/suporte. Funciona quando o ad é sobre o "stack + tracker", não só o suplemento.
3. **V3 — Full data viz:** remova produto completamente; dedique 70% do frame a um gráfico grande (antes/depois de HRV, sono, VO2). Texto menor. Funciona como "content ad" educativo para cold audience de longevidade.

## Compliance (BR)

- **ANVISA RDC 243/2018:** mesmo com estética "tech", suplemento segue sendo suplemento. Nenhum claim de tratamento, cura ou prevenção de doença. "Melhora performance cognitiva" é reprovado; "auxilia no desempenho mental" é aceitável.
- **CDC Art. 37:** se citar números de estudo (HRV +18%), o estudo precisa existir e ser verificável. Inclua citação com n, p-valor, data. Meta pode pedir comprovação.
- **CFM:** não se posicionar como "protocolo médico" — usar "rotina", "stack", "programa", evitando "prescrição" e "protocolo clínico oficial".
- **Meta Ads:** claims quantitativos de saúde exigem ancoragem (estudo interno citado ou referência pública). Sem citação, o ad é reprovado em review.

## Export Specs

- Formato: PNG (preferido para nitidez em pretos profundos sem banding) ou JPG 95%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F278-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo Douravita em miniatura no rodapé
- QR code para landing do estudo/protocolo
- Seta do CTA
- Selos ANVISA, GMP
- Termos legais em fonte pequena ("*resultados individuais variam")
- URL / short link
- Barra de progresso/citação bibliográfica completa

## Erros Comuns

1. **Números inventados sem base:** colocar "HRV +42%" sem estudo por trás = reprovação no Meta + risco regulatório. Sempre amarrar KPI a estudo real ou marcar claramente como "exemplo hipotético".
2. **Visual cyber-berrante:** neon demais vira estética de criptomoeda duvidosa. Usar acentos neon com moderação, manter fundo dark sóbrio — performance premium, não casino.
3. **Claim de cura/tratamento:** "reverta o envelhecimento" ou "protocolo anti-Alzheimer" = ANVISA + CFM + Meta reprovam. Manter linguagem de otimização e performance, nunca de doença.
