---
id: F352
template_version: 2.0
name: Comparison / Why Choose Us
category: EdTech, Courses & Coaching
subcategory: Competitive Positioning
industry: multi
ad_type: static
angles:
- comparison
- diferenciacao
- autoridade
- decision-frame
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
- objecao-concorrencia
- retargeting
- high-ticket
avoid_for:
- cold-audience
- brand-awareness
- premium-luxo-puro
event_tags:
- launch
- enrollment-season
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
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — comparação direta é agressiva para editorial native
  - id: taboola_feed_square
    reason: Native — listas comparativas parecem retail
  - id: taboola_midarticle
    reason: Native — viola guidelines de native content
  - id: gdn_leaderboard
    reason: 728x90 — tabela comparativa não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_marketplace
    reason: Marketplace é retail, comparação soa off-topic
  - id: fb_right_column
    reason: Low-res — tabela fica embaralhada
  - id: meta_audience_network
    reason: Placement genérico perde nuance da comparação
template_color_defaults:
  BG_PRIMARY: '#F3F4F6'
  BG_SECONDARY: '#D1FAE5'
  BG_SECONDARY_2: '#1F2937'
  TEXT_PRIMARY: '#111827'
  TEXT_PRIMARY_2: '#4B5563'
  BG_PRIMARY_2: '#6B7280'
  BG_PRIMARY_3: '#059669'
  ACCENT: '#374151'
  ACCENT_2: '#9CA3AF'
  ACCENT_3: '#10B981'
  BORDER: '#E5E7EB'
  CTA_BG: '#059669'
  CTA_TEXT: '#FFFFFF'
---

# Comparison / Why Choose Us

Anúncio estático em duas colunas (ou três) comparando sua oferta com alternativas — "faculdade vs nosso curso", "concorrente X vs nós", "fazer sozinho vs conosco". Checkmarks verdes na sua coluna, Xs cinzas na coluna rival. Usar para prospect em fase de decisão que já está comparando opções.

## Psicologia

- **Frame de decisão + contraste visual:** quando o cérebro vê duas colunas lado a lado, ele ENTRA em modo comparativo — e você controla o frame da comparação.
- **Efeito de dominância assimétrica:** ao listar apenas critérios onde você ganha, a escolha racional vira "óbvia" — remove o custo mental de decidir.

## Visual DNA

**Paleta (uso exato):**
- Fundo: dividido ao meio — lado esquerdo cinza claro (#F3F4F6), lado direito verde-menta suave (#D1FAE5) OU azul marca (#DBEAFE)
- Cabeçalho da coluna "nossa": verde profundo (#059669) com texto branco
- Cabeçalho da coluna "rival": cinza médio (#6B7280) com texto branco
- Check (✓): verde vivo (#10B981) — ícone flat simples
- X (✗): cinza (#9CA3AF) — ícone flat simples, sem vermelho agressivo
- Texto de critério: preto carvão (#111827)
- CTA: verde sólido (#059669) com texto branco

**Tipografia:**
- Headline: Montserrat Bold uppercase, 2 linhas
- Nome das colunas (ex.: "FACULDADE" vs "CURSO DOURAVITA"): Inter Bold caixa alta 24pt
- Critérios: Inter Medium 16-18pt, 1 linha cada
- CTA: Montserrat Bold

**Iluminação:** mínima — formato é tipográfico/infográfico. Se houver logo pequeno em cada cabeçalho, flat sem sombra. Opcional: dropshadow sutil sob cada célula (10% opacidade) para dar sensação de "card".

**Fundo:** divisão limpa sem noise pesado. Linha central de 2px em cinza escuro separando as colunas. 3% grain apenas no fundo externo para quebrar flatness.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Headline topo 15%: "POR QUE ESCOLHER [NOSSO PRODUTO]?"
2. Subheadline opcional 5%: "Comparativo honesto em 5 critérios"
3. Área comparativa 65%:
   - Dividida em 2 colunas verticais iguais
   - Cabeçalho coluna esquerda: "[ALTERNATIVA]" em cinza
   - Cabeçalho coluna direita: "[NOSSO PRODUTO]" em verde
   - 5 linhas horizontais, cada uma com:
     - Célula esquerda: critério + X cinza
     - Célula direita: mesmo critério cumprido + ✓ verde
4. CTA base 10%: "ESCOLHER [NOSSO PRODUTO]"
5. Micro-copy "*comparação baseada em pesquisa pública"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: avoid top 250px and bottom 250px
- Top 12%: Headline
- 12-20%: 2 cabeçalhos de coluna lado a lado
- 20-85%: 4-5 linhas de comparação empilhadas (menos linhas que 4:5 para caber)
- 85-95%: CTA full-width

**16:9 (wide — yt_masthead):** SUPORTADO. Ideal para apresentação institucional. 3 colunas possível (alternativa A | alternativa B | nós). Layout horizontal aproveita o wide naturalmente.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean comparison table ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} vs {COMPETITOR_LABEL}.

COMPOSITION (horizontal two-column comparison):
- Background: split vertically — left half {BG_PRIMARY}, right half {BG_SECONDARY}, 2px {BG_SECONDARY_2} separator line in the exact center
- Top 12% area: headline "{HEADLINE}" in bold {TEXT_PRIMARY} uppercase, Montserrat Bold, centered spanning both columns
- Top 5% below headline: subtitle "{SUBHEADLINE}" in {TEXT_PRIMARY_2} Inter Medium, centered
- Column headers (occupying 8% below subtitle):
 - Left column header: {BG_PRIMARY_2} bar with white bold text "{COMPETITOR_LABEL}" (ex: "FACULDADE", "OUTRO CURSO", "FAZER SOZINHO") uppercase
 - Right column header: {BG_PRIMARY_3} bar with white bold text "{PRODUCT_LABEL}" uppercase
- Main comparison area (60% image height): {CRITERIA_COUNT} rows of comparison, each row has:
 - Left cell: criterion text "{CRITERION}" in {ACCENT} Inter Medium + gray X icon {ACCENT_2} (size 32px, flat)
  - Right cell: same criterion text + green checkmark {ACCENT_3} (size 32px, flat) — implying our product delivers on it
- Each row separated by a thin 1px {BORDER} divider line
- Bottom 15%: centered CTA button "{CTA_TEXT}" in {CTA_BG} background with white bold text, rectangular rounded corners
- Very bottom: tiny "{DISCLAIMER}" line in 40% opacity

CRITERIA (list all {CRITERIA_COUNT}):
{CRITERIA_LIST}

STYLE:
- Clean editorial infographic, trust-first, honest feel
- All text solid flat colors, correct spelling mandatory
- Icons flat 2D, no gradients, no shadows on icons
- No aggressive red X — use neutral gray to avoid "attack ad" vibe
- Scroll-stopping: columns readable at Instagram thumbnail
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Column headers
3. Top 3 comparison rows
4. CTA
5. Remaining rows
6. Disclaimer (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical comparison layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 10%: Headline centered
- 10-20%: Two column headers side by side
- 20-88%: 4 comparison rows stacked vertically (reduce from 5 to 4 for legibility)
- 88-95%: CTA full-width green button

Everything else identical to base.
```

### Override 16:9 (yt_masthead)

```
Replace COMPOSITION with wide horizontal comparison:
- Optional 3 columns instead of 2: far-left alternative A, center alternative B, far-right our product
- Top 10%: Headline spanning full width
- 10-80%: Three column headers + 4 comparison rows (fewer rows, but 3 columns)
- 80-95%: Horizontal CTA bar bottom-left, disclaimer bottom-right

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Curso Longevidade Douravita"` |
| `PRODUCT_LABEL` | sim | — | `"DOURAVITA"` |
| `COMPETITOR_LABEL` | sim | — | `"FACULDADE"` / `"OUTRO CURSO"` / `"FAZER SOZINHO"` |
| `PRODUCT_CATEGORY` | sim | `"digital-course"` | `"digital-course"` / `"health-supplement"` / `"coaching"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"institutional"` / `"modern"` |
| `HEADLINE` | sim | — | `"POR QUE ESCOLHER DOURAVITA?"` |
| `SUBHEADLINE` | não | — | `"Comparativo honesto em 5 critérios"` |
| `CRITERIA_COUNT` | sim | `"5"` | `"4"` / `"5"` / `"6"` |
| `CRITERIA_LIST` | sim | — | `"Preço acessível / Acesso vitalício / Suporte direto / Prático para 55+ / Começar hoje"` |
| `CTA_TEXT` | não | `"COMEÇAR AGORA"` | `"ESCOLHER DOURAVITA"` |
| `DISCLAIMER` | sim | `"*comparação baseada em critérios públicos"` | — |
| `TONE` | sim | `"confident"` | `"confident"` / `"analytical"` / `"friendly-challenger"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (direta):**
```
Por que escolher Douravita em vez de voltar pra faculdade aos 60?

✅ 12x R$ 29 (não milhares por semestre)
✅ Acesso vitalício
✅ Suporte direto com especialista
✅ Foco em longevidade — não em teoria
✅ Começa hoje, sem vestibular

A escolha fica clara.
```

**Primary Text — Variação B (história curta):**
```
Ana, 58 anos, pensou em voltar a estudar saúde.
Descobriu que a faculdade mais próxima custava R$ 24 mil/ano.

Fez o Bootcamp Longevidade Douravita por R$ 297.
Começou na semana seguinte.

Veja por que outras 1.200 pessoas fizeram a mesma escolha.
```

**Primary Text — Variação C (playful):**
```
FACULDADE: vestibular, 4 anos, R$ 100 mil, diploma bonito.
DOURAVITA: cadastro, 8 semanas, R$ 297, resultado prático.

Você decide.
```

**Título do anúncio (headline):**
- A: `Douravita vs Faculdade — comparativo`
- B: `Por que pagar milhares quando...`
- C: `A escolha mais inteligente aos 55+`

## Variações A/B do Formato

1. **V1 — 3 Colunas:** alternativa A | alternativa B | nós. Use quando há duas alternativas relevantes (ex.: faculdade vs curso rival vs Douravita). Menos critérios por coluna (3-4) para caber legibilidade.
2. **V2 — Fundo Escuro:** base preto (#0A0A0A) em vez de claro, verde neon para checks, cinza para Xs. Mais agressivo/tech — funciona para produto digital-tech, evitar em saúde 55+.
3. **V3 — Ícones em vez de texto:** cada critério representado por 1 ícone + 3 palavras. Mais visual, menos denso, testa melhor em audiência fria que não vai ler linhas longas.

## Compliance (BR)

- **CDC Art. 37:** não pode fazer afirmação falsa sobre o concorrente. Use critérios objetivos e verificáveis; o "*comparação baseada em critérios públicos" protege juridicamente.
- **Concorrência desleal (Lei 9.279):** citar marca rival nominal exige cuidado. Preferir categoria ("OUTRO CURSO", "FACULDADE") em vez do nome específico do concorrente quando possível.
- **Meta Ads:** comparativos agressivos com marca nominal de concorrente têm alta taxa de reprovação. Manter tom "informativo", não "ataque".

## Export Specs

- Formato: PNG (preferido — legibilidade da tabela) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F352-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Seta dentro do botão CTA
- QR code
- Logo da marca rival (perigo legal — não gere)
- Logo da sua marca em miniatura (rodapé)
- URL
- Asteriscos de rodapé com texto longo de comparativo

## Erros Comuns

1. **Comparar com rival nominal forte sem base factual:** gera risco de processo e reprovação no Meta. Use categoria genérica + disclaimer.
2. **Critérios onde o rival ganharia:** se você honestamente perde em 1 dos 5 critérios, NÃO inclua esse critério — escolha os 5 onde você é claramente melhor (sem mentir, mas selecionando).
3. **Muitas linhas (>6):** a tabela vira ruído. Máximo 5 critérios em feed, 4 em stories.
