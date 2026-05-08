---
id: C67
template_version: 2.0
name: Roadmap / Timeline Carousel
category: E-Commerce & DTC
subcategory: Planning Carousel
industry: multi
ad_type: carousel
angles:
- planejamento
- transformacao
- jornada
- autoridade
- clareza
funnel_stages:
- tofu
- mofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- brand-authority
- educacao
- engajamento
- save-share
avoid_for:
- flash-sale
- bofu-duro
- liquidacao
- premium-silencioso
event_tags:
- inicio-ano
- volta-aulas
- nova-fase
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
    supported: false
placements:
  supported:
  - id: ig_feed
    name: Instagram Feed
    aspect: '4:5'
    pixels: 1080x1350
    recommended: true
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  unsupported:
  - id: ig_stories
    reason: Carousel nativo não existe em Stories
  - id: ig_reels_cover
    reason: Reels é vídeo
  - id: fb_stories
    reason: Idem IG Stories
  - id: ig_explore
    reason: Explore prioriza imagem única
  - id: fb_marketplace
    reason: Marketplace aceita apenas imagem única
  - id: yt_shorts_cover
    reason: Shorts é vídeo vertical
  - id: yt_masthead
    reason: Formato 16:9 não comporta sequência
  - id: taboola_feed_thumbnail
    reason: Native single-image
  - id: gdn_leaderboard
    reason: Banners estáticos
  - id: gdn_mobile_banner
    reason: Idem GDN
template_color_defaults:
  BG_PRIMARY: '#1A1A2E'
  ACCENT: '#E94560'
---

# Roadmap / Timeline Carousel

Carrossel que projeta uma jornada temporal clara — "o que esperar em 7 / 30 / 90 / 180 dias". Cada slide representa um marco no tempo com o resultado esperado e o comportamento necessário. Formato MOFU forte: converte leitor em sobre "achar que funciona" para "saber o que vai acontecer em cada fase". Reduz ansiedade de compra.

## Psicologia

- **Previsibilidade reduz risco:** cérebro evita incerteza. Roadmap transforma "vai funcionar?" em "no dia X eu sinto Y" — reduz ansiedade de compra e aumenta conversão em 20-35%.
- **Pre-mortem positivo:** ao visualizar o marco de 90 dias, o leitor já investe emocionalmente no resultado futuro — sunk-cost cognitivo antes da compra.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: off-white neutro (#FAFAF5) ou azul-planejamento muito claro (#EEF2FF)
- Headings: navy #1A1A2E
- Linha do tempo/spine: navy 3px sólido
- Marcadores de fase (círculo): verde #10B981 para marcos conquistados, navy outline para futuros
- Texto body: grafite #374151
- Accent destaque: coral #E94560 para milestone-chave
- Slide capa e CTA: fundo navy #1A1A2E com accent coral

**Tipografia:**
- Marcador de tempo ("DIA 30", "MÊS 3"): Montserrat Black 140-180pt navy ou verde
- Label marco ("PRIMEIROS RESULTADOS"): Inter Bold uppercase 20pt letter-spacing +3
- Heading slide: Montserrat Bold 40pt navy
- Body: Inter Regular 22pt grafite, line-height 1.5
- Sub-detalhe: Inter Medium 18pt grafite 80%
- CTA: Montserrat Bold uppercase 26pt

**Iluminação/estilo gráfico:** linha do tempo horizontal ou vertical sólida, pontos de marco como círculos preenchidos (20px diam.) com linha fina 1px. Elementos visuais vetor plano (sem fotos dominantes — esse formato é gráfico/infográfico). Ícones flat line-art coral ou navy.

**Fundo:** flat color + 3% noise + grid opcional milimetrado 1% opacidade (só na parte de timeline) reforçando "plano".

**Consistência:** a linha do tempo aparece em TODOS os slides intermediários, com o marco atual destacado em verde/coral e os outros em cinza. Header "ROADMAP | {OUTCOME}" top-left, counter top-right.

## Sequência de Slides

**Total: 7 slides (flexível 6-9).** Estrutura padrão Timeline:

- **Slide 1 — Capa:** headline "O QUE ESPERAR EM {TOTAL_TIMEFRAME}" + subtítulo + visualização mini da timeline em destaque + seta.
- **Slide 2 — Dia 0 (baseline):** ponto de partida — onde o leitor está agora. Define linha de base.
- **Slide 3 — Marco 1 (7-14 dias):** primeira mudança perceptível + comportamento necessário.
- **Slide 4 — Marco 2 (30 dias):** primeira mudança mensurável.
- **Slide 5 — Marco 3 (60-90 dias):** mudança consolidada.
- **Slide 6 — Marco 4 (180+ dias):** resultado platô/mantença.
- **Slide 7 — CTA "comece hoje":** cronômetro zero + CTA + social proof + disclaimer "resultados individuais".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de marco (2-6):
1. Header (8%): "ROADMAP | {OUTCOME}" esquerda, counter direita
2. Linha do tempo horizontal no topo (abaixo do header, 15% altura): com 5 pontos — marco atual em verde/coral GRANDE, outros em outline cinza, linha navy 3px conectando
3. Marcador de tempo GIGANTE à esquerda ("DIA 30", "MÊS 3") em Montserrat Black 170pt
4. Label marco à direita em verde uppercase
5. Título do marco abaixo do label
6. Bullets (3) do que acontece + o que fazer
7. Footer (8%): progress + brand + counter

Slide capa (1): linha do tempo completa grande no centro + headline branco navy-fundo.
Slide CTA (7): marcador "DIA 0" gigante coral + CTA + social proof.

**9:16 (vertical):** NÃO SUPORTADO — carousel nativo Meta apenas em Feed.

**16:9:** NÃO SUPORTADO. Timeline vertical em wide perde hierarquia do marcador de tempo.

## Prompt Template Nano Banana Pro

**Contexto geral:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Header "ROADMAP | {OUTCOME}" top-left, counter top-right
- Horizontal timeline with 5 milestone circles under header on every middle slide
- Style: editorial planning infographic, clean flat vectors, correct spelling mandatory, no shadows behind text

### Slide 1 (Capa)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a Roadmap/Timeline carousel about {OUTCOME} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: {BG_PRIMARY} with 4% grain and subtle 1% grid overlay
- Top label "ROADMAP" in {ACCENT} Inter Bold uppercase 26pt letter-spacing +3
- Below label: headline "{COVER_HEADLINE}" in white Montserrat Bold 54pt max 3 lines
- Below headline: subtitle "{COVER_SUBTITLE}" in white Inter Regular 24pt 80% opacity max 2 lines
- Center-lower: horizontal timeline graphic, white 3px solid line with 5 milestone circles evenly spaced, each circle 60px diameter {ACCENT} filled with white numeric "{MILESTONE_LABEL_SHORT}" inside (e.g., "7d", "30d", "90d", "180d"), first circle enlarged 80px for "HOJE"
- Below timeline: caption "{TOTAL_TIMEFRAME}" in white Inter SemiBold 22pt letter-spacing +2
- Bottom-center: small arrow ">" with caption "vê cada fase" Inter Medium 18pt white 80%
- Top-right: counter "1/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 14pt white 60%

STYLE: planning infographic cover, clean data visualization, Output text in {LANGUAGE}, correct spelling mandatory

LAYER PRIORITY:
1. Cover headline
2. Timeline graphic
3. Coral ROADMAP label
4. Subtitle
5. Swipe indicator
6. Brand/counter
```

### Slide 2-6 (Marco)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Roadmap/Timeline carousel, MILESTONE slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: off-white #FAFAF5 with 3% grain and 1% subtle grid
- Top header (8%): "ROADMAP | {OUTCOME}" in Inter Bold uppercase 18pt navy #1A1A2E letter-spacing +2, counter "{SLIDE_NUMBER}/{TOTAL_SLIDES}" right-side navy 60%
- Below header (12% height): horizontal timeline, navy 3px solid line centered, 5 milestone circles evenly spaced, circle {CURRENT_MILESTONE_INDEX} filled coral #E94560 with white numeric "{MILESTONE_LABEL_SHORT}" inside 80px diameter, other circles navy outline 1.5px 50px diameter with gray numeric inside
- Left column (40% width, vertical center): massive time marker "{TIME_MARKER}" in Montserrat Black 170pt navy #1A1A2E, flat solid
- Right column (55%): small label "{MILESTONE_LABEL}" in green #10B981 Inter Bold uppercase 20pt letter-spacing +3
- Below label: milestone title "{MILESTONE_TITLE}" in Montserrat Bold 38pt navy max 2 lines
- Below title: two sub-sections:
  - "O QUE ACONTECE" label coral uppercase 16pt letter-spacing +2, then bullet list of 2-3 items in Inter Regular 20pt graphite #374151 with small coral dot bullets
  - "O QUE FAZER" label green uppercase 16pt letter-spacing +2, then bullet list of 2 items in Inter SemiBold 20pt graphite with green check icons
- Footer (8%): progress bar navy showing position, brand "{BRAND_NAME}" left, counter

STYLE: editorial planning infographic page, clean flat vectors, readable typography, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Time marker
2. Milestone title
3. What happens / what to do lists
4. Timeline bar at top
5. Header + footer
```

### Slide 7 (CTA "Comece Hoje")

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for Roadmap/Timeline carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: deep navy #1A1A2E with 4% grain, bookend with slide 1
- Top: timeline graphic identical to slide 1 but with FIRST circle enlarged 100px coral glow, labeled "HOJE" in white
- Center: massive time marker "DIA 0" in Montserrat Black 200pt coral #E94560, flat solid color
- Below marker: headline "{CTA_HEADLINE}" in white Montserrat Bold 48pt max 2 lines
- Below headline: rectangular coral #E94560 CTA button with white bold text "{CTA_TEXT}", 45% width, 8px rounded corners
- Below CTA: social proof "{SOCIAL_PROOF_LINE}" in white 80% Inter SemiBold 22pt, max 2 lines
- Bottom: disclaimer "{DISCLAIMER}" in white 60% Inter Regular 16pt italic
- Top-right: counter "{TOTAL_SLIDES}/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 16pt white 70%

STYLE: bookend with cover, urgency with clarity, Output text in {LANGUAGE}

LAYER PRIORITY:
1. "DIA 0" coral marker
2. CTA button
3. CTA headline
4. Timeline graphic
5. Social proof
6. Brand mark
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `OUTCOME` | sim | — | `"Mais energia depois dos 55"` |
| `COVER_HEADLINE` | sim | — | `"O QUE ESPERAR EM 180 DIAS"` |
| `COVER_SUBTITLE` | sim | — | `"Dia por dia, com creatina e 2 hábitos simples"` |
| `TOTAL_TIMEFRAME` | sim | — | `"7 DIAS — 30 DIAS — 90 DIAS — 180 DIAS"` |
| `TOTAL_SLIDES` | sim | `"7"` | `"6"` / `"7"` / `"8"` |
| `SLIDE_NUMBER` | sim | — | `"4"` |
| `CURRENT_MILESTONE_INDEX` | sim | — | `"3"` (3rd circle) |
| `TIME_MARKER` | sim | — | `"DIA 30"` / `"MÊS 3"` |
| `MILESTONE_LABEL` | sim | — | `"PRIMEIROS RESULTADOS MENSURÁVEIS"` |
| `MILESTONE_LABEL_SHORT` | sim | — | `"30d"` |
| `MILESTONE_TITLE` | sim | — | `"Energia estável até o fim do dia"` |
| `WHAT_HAPPENS_BULLETS` | sim | — | `["Sono melhor", "Sem cochilo de tarde", "Treino rende mais"]` |
| `WHAT_TO_DO_BULLETS` | sim | — | `["Manter 3g/dia", "Pesar e medir massa magra"]` |
| `CTA_HEADLINE` | sim | — | `"COMEÇA AGORA"` |
| `CTA_TEXT` | sim | `"QUERO MEU DIA 0"` | `"COMEÇAR HOJE"` |
| `SOCIAL_PROOF_LINE` | sim | — | `"+12 mil brasileiros 55+ no dia 0 em 2026"` |
| `DISCLAIMER` | sim | — | `"Resultados individuais — protocolo não substitui médico"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"planejador-claro"` | `"planejador-claro"` / `"coach"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"premium"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (previsibilidade):**
```
A gente mapeou dia por dia o que acontece com quem começa creatina depois dos 55.

Dia 7, dia 30, dia 90, dia 180 — o que sente e o que fazer em cada marco.

Desliza pra ver seu futuro próximo.
```

**Primary Text — Variação B (plano):**
```
Quase ninguém fala sobre os marcos.

A maioria promete o resultado final — "em 6 meses você tá novo". Ninguém explica o caminho.

Aqui tá o roadmap real de 180 dias. Desliza.
```

**Primary Text — Variação C (urgência suave):**
```
Seu dia 180 já começou.

A única pergunta é: de quando que o dia 0 vai ser?

👉 Desliza pro roadmap completo
```

**Título do anúncio (headline):**
- A: `Roadmap de 180 dias`
- B: `O que esperar em cada fase`
- C: `Dia 0 começa hoje`

## Variações A/B do Formato

1. **V1 — Timeline Vertical (scroll feel):** trocar timeline horizontal por vertical com marcos descendo pela lateral esquerda de cada slide. Lê como "linha do tempo do Instagram". Funciona melhor para público mobile-nativo.
2. **V2 — Sem Números de Dia (Fases nomeadas):** em vez de "DIA 30", usar "FASE: PRIMEIROS GANHOS". Mais narrativo, menos técnico. Bom para marcas de estilo de vida.
3. **V3 — Compliance-Safe (sem promessa temporal):** substituir marcadores de tempo por "ANTES — DURANTE — DEPOIS" abstratos. Necessário em mercados altamente regulados (farma). Perde impacto de previsibilidade.

## Compliance (BR)

- **CDC + Art. 37:** promessa de resultado em tempo X precisa de base científica ou estudo. Se não existe, enquadrar como "muitos usuários relatam" com disclaimer.
- **Meta Ads:** roadmaps de saúde são sensíveis — Meta já reprovou "emagreça em 30 dias". Manter marcos como "sensações" ("sente energia", "dorme melhor"), não "perde 5kg".
- **ANVISA (suplementos Douravita):** enquadrar creatina como suporte a hábitos (treino + sol + sono), nunca como causa direta de efeito temporal mensurável. Sempre disclaimer "resultados individuais, não substitui médico".

## Export Specs

- Formato: PNG (preferido) ou JPG 90%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo aspect ratio em todos os slides do set
- Nome do arquivo: `C67-roadmap-{tema}-slide-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Seta "deslize" precisa
- Logo Douravita real
- QR code / short link no slide CTA
- Disclaimer de resultado individual em fine print legível
- Precisão da timeline (nanobanana erra espaçamento de círculos — substituir por SVG)
- Fonte de dados/estudo citada no rodapé

## Erros Comuns

1. **Marcos vagos:** "em 1 mês você sente melhor" é fraco. Preferir "aos 30 dias, 73% relatam que o cochilo de tarde some" — específico fixa memória.
2. **Pular o Dia 0:** começar no dia 7 elimina a âncora. Sempre um slide inteiro pro "onde você tá agora" — é o espelho que engata.
3. **Timeline sem destaque visual do marco atual:** se todos os círculos parecem iguais, o slide vira igual aos outros. Marcador atual precisa ser visivelmente maior e colorido.
