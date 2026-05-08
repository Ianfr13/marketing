---
id: C71
template_version: 2.0
name: Step-by-Step Guide
category: E-Commerce & DTC
subcategory: Educational Carousel
industry: multi
ad_type: carousel
angles:
- educacao
- utilidade
- autoridade
- demonstracao
- como-fazer
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- brand-awareness
- save-share
- lead-gen
- educacao
- engajamento
avoid_for:
- flash-sale
- bofu-duro
- premium-luxo-silencioso
event_tags: []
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
  ACCENT: '#3B82F6'
---

# Step-by-Step Guide

Carrossel guia passo a passo genérico — ensina uma tarefa/habilidade prática em N passos sequenciais claros. Diferente do C68 (Recipe), esse é para processos não-culinários: "como organizar sua geladeira pra 55+", "como montar rotina matinal", "como escolher creatina". Ensina, gera autoridade, ancora produto no final.

## Psicologia

- **Clareza elimina paralisia:** audiência que "não sabe por onde começar" converte 3-4x melhor quando recebe ordem explícita. Step-by-step vira o catalisador de ação.
- **Micro-comprometimento sequencial:** cada slide pede um "ok, faz sentido" — ao chegar no slide final, o leitor já disse mental "sim" 6 vezes. CTA final vira inércia.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: off-white limpo (#FAFAF5)
- Headings: navy #1A1A2E
- Número de passo gigante: azul-instrução (#3B82F6) ou verde (#10B981)
- Texto body: grafite #374151
- Accent micro (ícones, bullets): coral #E94560 para alerta, verde para OK
- Bordas de card: navy 1px fina
- Slide capa e CTA: fundo navy #1A1A2E

**Tipografia:**
- Número do passo: Montserrat Black 180-220pt accent blue ou verde
- Label "PASSO {N} DE {N}": Inter Bold uppercase 18pt letter-spacing +3 navy 70%
- Heading do passo: Montserrat Bold 40pt navy
- Body: Inter Regular 22pt grafite, line-height 1.5
- Bullets de ação: Inter SemiBold 20pt grafite com bullets navy
- Mini-callout "ATENÇÃO": coral uppercase 14pt
- CTA: Montserrat Bold uppercase 26pt

**Iluminação:** elementos gráficos flat. Fotos/mockups (se usados) em natural light neutra com shadow suave 10px blur 14% opacidade. Ícones em line art minimalista navy/coral.

**Fundo:** off-white + 3% grain + linha horizontal navy 1px separando seções do slide opcional. Elementos visuais sentam em card rounded 12px com borda 1px.

**Consistência:** header "GUIA | {TOPIC}" top-left, counter top-right, footer com progress bar horizontal navy mostrando passo atual.

## Sequência de Slides

**Total: 8 slides (flexível 6-10).** Estrutura padrão Step-by-Step:

- **Slide 1 — Capa:** "COMO {OUTCOME} EM {N} PASSOS" + subtítulo + ícone hero.
- **Slide 2 — Antes de começar:** o que você precisa/qual o estado inicial (elimina atrito do passo 1).
- **Slides 3-7 — Um passo por slide:** número gigante + título do passo + instrução + micro-tip ou atenção.
- **Slide 8 — CTA/Resumo + Produto:** resumo dos N passos + bridge para produto (se aplicável) + CTA.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de passo (3-7):
1. Header (8%): "GUIA | {TOPIC}" navy esquerda, counter direita
2. Número gigante à esquerda ("01"-"05") ocupa 32% largura, azul accent, vertical center
3. Label "PASSO {N} DE {N}" uppercase navy pequeno topo-direita
4. Título do passo abaixo do label
5. Body explicativo 3-4 linhas
6. Bullets de ação (2-3 itens com check navy)
7. Mini-callout lateral "ATENÇÃO" ou "PRO TIP" em borda coral ou verde
8. Footer (8%): progress bar navy (barra segmentada, segmento atual preenchido azul) + brand + counter

Slide capa (1): fundo navy + headline branco + número total em azul gigante.
Slide antes (2): lista de "o que você precisa" com check icons.
Slide CTA (8): recap + produto à direita + CTA.

**9:16 (vertical):** NÃO SUPORTADO — carousel nativo Meta apenas em Feed.

**16:9:** NÃO SUPORTADO. Hierarquia vertical do número gigante descaracteriza em wide.

## Prompt Template Nano Banana Pro

**Contexto geral:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Header "GUIA | {TOPIC}" top-left, counter top-right, progress bar footer
- Style: editorial instructional guide, clean typography-first, correct spelling mandatory, no shadows behind text

### Slide 1 (Capa)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a Step-by-Step Guide carousel about {TOPIC} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: {BG_PRIMARY} with 4% grain and subtle radial vignette from center
- Top label "GUIA PRÁTICO" in {ACCENT} Inter Bold uppercase 24pt letter-spacing +3
- Below label: headline "{COVER_HEADLINE}" in white Montserrat Bold 54pt max 3 lines, with "{TOTAL_STEPS}" in blue accent for emphasis
- Below headline: subtitle "{COVER_SUBTITLE}" in white Inter Regular 24pt 80% opacity max 2 lines
- Center-lower: hero icon "{HERO_ICON}" in white flat line art, 25% frame height, minimal
- Below icon: progress preview — row of {TOTAL_STEPS} small navy outline circles connected by 2px navy line, representing steps
- Bottom-center: blue arrow ">" with caption "{SWIPE_CAPTION}" Inter Medium 18pt white 80%
- Top-right: counter "1/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 14pt white 60%

STYLE: instructional guide cover, clean editorial authority, Output text in {LANGUAGE}, correct spelling mandatory

LAYER PRIORITY:
1. Cover headline
2. Hero icon
3. Step count preview
4. GUIA PRÁTICO label
5. Subtitle
6. Swipe indicator
7. Brand/counter
```

### Slide 2 (Antes de Começar)

```
Create slide 2 of {TOTAL_SLIDES} for Step-by-Step Guide carousel, PREP slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: off-white #FAFAF5 with 3% grain
- Top header (8%): "GUIA | {TOPIC}" navy
- Below header: label "ANTES DE COMEÇAR" in blue #3B82F6 Inter Bold uppercase 20pt letter-spacing +3
- Below label: heading "{PREP_HEADING}" in Montserrat Bold 38pt navy max 2 lines
- Center: checklist of {PREP_ITEM_COUNT} items, each line: blue check icon 24px + item text "{PREP_ITEM}" in Inter SemiBold 22pt navy, max 2 lines per item
- Bottom section: optional small note "Tempo total: {TOTAL_TIME}" in Inter Italic 20pt graphite 80%
- Footer (8%): progress bar showing step 0 of {TOTAL_STEPS} + brand + counter

STYLE: editorial preparation page, calm anticipation, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Prep heading
2. Checklist
3. ANTES DE COMEÇAR label
4. Total time note
5. Header + footer
```

### Slide 3-7 (Um Passo)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Step-by-Step Guide carousel, STEP slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: off-white #FAFAF5 with 3% grain
- Top header (8%): "GUIA | {TOPIC}" in Inter Bold uppercase 18pt navy letter-spacing +2, counter right
- Left column (32% width, vertical center): massive numeral "{STEP_NUMBER_PADDED}" in Montserrat Black 220pt blue #3B82F6, flat solid
- Right column (62%):
  - Label "PASSO {STEP_NUMBER} DE {TOTAL_STEPS}" in navy Inter Bold uppercase 18pt letter-spacing +3 at 70% opacity
  - Below label: step title "{STEP_TITLE}" in Montserrat Bold 40pt navy max 2 lines
  - Below title: step description "{STEP_DESCRIPTION}" in Inter Regular 22pt graphite #374151 max 4 lines line-height 1.5
  - Below description: action bullets list of {ACTION_BULLET_COUNT} items, each with small navy square bullet + item text in Inter SemiBold 20pt graphite
- Right-bottom corner card: mini-callout with colored left-border (coral for "ATENÇÃO", green for "PRO TIP"), label in accent uppercase 14pt, content "{CALLOUT_TEXT}" in Inter Italic 18pt graphite max 3 lines
- Footer (8%): segmented progress bar showing {STEP_NUMBER}/{TOTAL_STEPS} filled blue + "{BRAND_NAME}" + counter

STYLE: editorial instructional page, clean typographic hierarchy, flat typography, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Step numeral
2. Step title
3. Step description
4. Action bullets
5. Callout box
6. Step label
7. Header + footer
```

### Slide 8 (Recap + CTA)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for Step-by-Step Guide carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: deep navy #1A1A2E with 4% grain, bookend with cover
- Top label "PRONTO" in blue #3B82F6 Inter Bold uppercase 24pt letter-spacing +3
- Below label: headline "{CTA_HEADLINE}" in white Montserrat Bold 48pt max 3 lines
- Center-left: compact recap list of all {TOTAL_STEPS} step titles, each preceded by filled blue circle with white numeral, in Inter SemiBold 20pt white
- Center-right: product hero "{PRODUCT_HERO_VISUAL}" with warm soft lighting 45 degrees, occupies 35% width
- Below: bridge copy "{BRIDGE_COPY}" in white Inter Regular 22pt 80% max 3 lines
- Rectangular blue #3B82F6 CTA button with white bold text "{CTA_TEXT}", 45% width, 8px rounded corners
- Below CTA: micro line "{CTA_MICRO}" in white 70% Inter Regular 18pt
- Top-right: "{TOTAL_SLIDES}/{TOTAL_SLIDES}" counter white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 16pt white 70%

STYLE: guide finale with recap, high contrast CTA, bookend with cover, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. CTA button
2. CTA headline
3. Step recap list
4. Product hero
5. Bridge copy
6. Brand mark
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `TOPIC` | sim | — | `"escolher creatina"` |
| `COVER_HEADLINE` | sim | — | `"COMO ESCOLHER CREATINA EM 5 PASSOS"` |
| `COVER_SUBTITLE` | sim | — | `"Sem cair em marca ruim ou dose errada."` |
| `TOTAL_STEPS` | sim | `"5"` | `"4"` / `"5"` / `"7"` |
| `TOTAL_SLIDES` | sim | `"8"` | steps + 3 (capa, prep, CTA) |
| `SLIDE_NUMBER` | sim | — | `"4"` |
| `STEP_NUMBER` | sim | — | `"2"` |
| `STEP_NUMBER_PADDED` | sim | — | `"02"` |
| `HERO_ICON` | sim | — | `"minimal flat line checklist with 5 items"` |
| `SWIPE_CAPTION` | sim | — | `"vamos por passo"` |
| `PREP_HEADING` | sim | — | `"O que você precisa antes"` |
| `PREP_ITEM_COUNT` | sim | — | `"3"` |
| `PREP_ITEM` | sim | — | `"Saber seu peso atual"` |
| `TOTAL_TIME` | sim | — | `"7 minutos"` |
| `STEP_TITLE` | sim | — | `"Procure o selo de pureza"` |
| `STEP_DESCRIPTION` | sim | — | `"Creatinas boas têm laudo de pureza 99.9% ou selo Creapure. Sem isso, cuidado."` |
| `ACTION_BULLET_COUNT` | sim | — | `"2"` |
| `CALLOUT_TEXT` | sim | — | `"Preço baixo sem laudo = resíduo pesado. Rim paga."` |
| `CTA_HEADLINE` | sim | — | `"JÁ SABE — AGORA ESCOLHE"` |
| `BRIDGE_COPY` | sim | — | `"A Douravita 300g passa pelos 5 filtros: pureza, dose certa, sabor neutro."` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar of Douravita creatine 300g with gold foil label"` |
| `CTA_TEXT` | sim | `"VER CREATINA"` | `"QUERO MEU POTE"` |
| `CTA_MICRO` | não | — | `"frete grátis acima R$ 99"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"didatico-direto"` | `"didatico-direto"` / `"coach"` / `"cientifico"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"premium"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (direto utilitário):**
```
Como escolher creatina em 5 passos — sem pagar caro em marca ruim ou tomar dose errada.

Tá tudo aqui. Salva pra levar na hora de comprar (próxima ou primeira vez).

👉 Desliza
```

**Primary Text — Variação B (provocativo):**
```
99% dos brasileiros compra creatina olhando só o preço.

50% toma dose errada. 30% compra produto sem laudo.

5 passos que consertam tudo isso — desliza.
```

**Primary Text — Variação C (autoridade):**
```
Já vendi +40 mil potes. Aprendi o que as pessoas erram.

Esse guia é o que eu mando pro meu pai quando ele pergunta. 5 passos, 7 min.
```

**Título do anúncio (headline):**
- A: `Como escolher creatina em 5 passos`
- B: `Guia rápido — não caia em marca ruim`
- C: `5 filtros antes de comprar`

## Variações A/B do Formato

1. **V1 — Guia Visual (com fotos):** trocar número gigante por foto documental por passo. Funciona para temas físicos (montagem, organização). Perde um pouco de clareza mas ganha identificação.
2. **V2 — Checklist Imprimível:** slide final com o guia todo em formato checklist imprimível. Aumenta save rate significativamente, converte em PDF lead.
3. **V3 — Guia com Decision Tree:** em vez de passos lineares, decision tree ("se sim, vai pro 3; se não, pro 5"). Funciona para temas com bifurcação (qual suplemento, qual treino). Mais complexo visualmente.

## Compliance (BR)

- **CDC + Art. 37:** passos devem ser verdadeiros e acionáveis. Se recomenda "procure laudo 99.9%", esse claim precisa bater com o produto próprio.
- **Meta Ads:** guias são normalmente aprovados. Evitar linguagem médica ("diagnostica sua dose") para não cair em filtro.
- **ANVISA (suplementos Douravita):** orientação de dose é OK se seguir bula/rótulo do produto (3g/dia é claim reconhecido). Não prescrever tratamento ("5 passos pra curar X") — reprovação certa.

## Export Specs

- Formato: PNG (preferido) ou JPG 90%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo aspect ratio em todos os slides do set
- Nome do arquivo: `C71-guia-{tema}-slide-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Seta "deslize" precisa
- Logo Douravita real
- QR code / short link no slide CTA
- Progress bar segmentada em vetor (Nano Banana quebra proporções)
- Ícones de check/X em vetor limpo
- Fine print legal

## Erros Comuns

1. **Passos sem ação explícita:** "saiba sobre pureza" é informação, não passo. Passo precisa ter verbo de ação ("procure o selo", "calcule a dose").
2. **Mais de 7 passos:** além de 5-7, a retenção cai. Se a tarefa tem 12 passos, desmembre em múltiplos carrosséis ou agrupe em fases.
3. **Pular o slide "antes de começar":** tirar o prep faz o leitor perceber atrito no passo 1. Slide 2 aquece e reduz desistência em 30%.
