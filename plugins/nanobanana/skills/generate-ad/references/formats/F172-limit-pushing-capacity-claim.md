---
id: F172
template_version: 2.0
name: Limit-Pushing / Capacity Claim
category: SaaS & Lead Gen
subcategory: Authority & Scale Proof
industry: tech
ad_type: static
angles:
- autoridade
- escala
- capacidade
- confianca-tecnica
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- b2b-lead-gen
- enterprise-pitch
- trust-builder
- category-authority
avoid_for:
- cold-audience-creative
- b2c-lifestyle
- premium-luxo-emocional
event_tags:
- product-launch
- scale-milestone
- enterprise-push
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
  - id: taboola_feed_thumbnail
    name: Taboola Feed Thumbnail
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_midarticle
    name: Taboola Mid-Article
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1920x1080
  - id: gdn_billboard
    name: GDN Billboard
    aspect: '16:9'
    pixels: 970x250
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 — números grandes não cabem com contexto
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para stat dominante
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res — número grande perde pixels
  - id: ig_reels_cover
    reason: Reels cover prioriza imagem/rosto; stat textual não performa
template_color_defaults:
  BG_PRIMARY: '#1A1A2E'
  ACCENT: '#D1D5DB'
  ACCENT_2: '#FFFFFF'
  ACCENT_3: '#00D9FF'
  ACCENT_4: '#7C3AED'
  CTA_TEXT: '#FFFFFF'
---

# Limit-Pushing / Capacity Claim

Anúncio estático que transforma uma métrica de escala ("10 milhões de transações/mês", "99.99% uptime", "+50 mil empresas") no elemento visual dominante. O número é a arte. Usar quando a maior barreira da audiência é "será que aguenta a minha operação?".

## Psicologia

- **Heurística de grandes números:** o cérebro interpreta números com muitos dígitos como sinal de solidez — mesmo sem processar o significado exato.
- **Efeito halo de autoridade técnica:** claims de uptime/capacidade sugerem maturidade de engenharia e reduzem risco percebido em decisões B2B.

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul profundo sólido (#1A1A2E) ou preto (#0A0A0A) para máximo contraste com o número
- Número dominante: branco puro (#FFFFFF) ou gradiente elétrico (#00D9FF → #7C3AED)
- Texto de apoio (label): cinza claro (#D1D5DB) 60% da altura do número
- Acento/highlight: verde-neon (#10B981) para uptime / ciano (#00D9FF) para volume
- Logo e CTA: branco ou brand color

**Tipografia:**
- Número: sans-serif grotesque ultra-bold (Inter Display Black, Neue Haas Grotesk Black, Söhne Breit) — maior elemento, 280-420pt
- Sufixo/unidade (M, K, %): mesma família, 50% do tamanho do número
- Label: Inter Medium caixa alta com tracking +4%
- CTA: Inter Semibold caixa alta

**Iluminação:** sem produto físico; é tipografia. Aplicar leve glow radial (60px blur, 15% opacity) atrás do número para simular "peso de luz". Se usar gradiente no número, direção top-left → bottom-right a 135°.

**Fundo:** solid com 3% grain OU mesh gradient escuro (dark blue → black) com bolhas de cor sutis. Zero padrões geométricos no fundo — poluem o número.

**Tratamento de dado:** se houver gráfico de apoio (mini-chart), estilo "terminal" com linhas monoespaçadas, zero 3D.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Topo (0-15%): Label pequeno caixa alta ("CAPACIDADE COMPROVADA" / "ESCALA REAL")
2. Centro (15-70%): Número gigante centralizado, ocupando 55% da altura. Unidade colada ("10M+", "99.99%")
3. 70-80%: Uma linha de contexto ("transações processadas por mês")
4. 80-90%: CTA secundário ("Ver Case" / "Falar com Especialista")
5. 90-100%: Logo + micro-trust (SOC 2, ISO 27001 como texto)

**9:16 (vertical — ig_stories, fb_stories):**
- Safe zones: evitar top 250px e bottom 250px
- 15-30%: Label + subheadline curta
- 30-75%: Número dominante centralizado, ainda maior proporcionalmente (ocupa 45% da altura)
- 75-85%: Contexto em 2 linhas
- 85-95%: CTA pill
- 95-100%: Logo micro

**16:9 (wide — yt_masthead, taboola, gdn_billboard):** SUPORTADO. Layout rearranja: número à esquerda (60% da largura), label + contexto + CTA empilhados à direita (40%). Ideal para billboards horizontais B2B.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium B2B Limit-Pushing Capacity Claim ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (number-dominant layout):
- Background: {BG_PRIMARY} solid with subtle mesh gradient of darker pockets, 3% film grain, no banding
- Faint radial glow behind the number: 600px diameter, color {GLOW_COLOR}, 15% opacity, centered
- Top (8-14%): small uppercase label "{CLAIM_LABEL}" in Inter Medium with +4% letter-spacing, color {ACCENT}
- Center (20-70%): massive number "{HERO_NUMBER}{UNIT}" in ultra-bold grotesque sans-serif (Inter Display Black style), {ACCENT_2} or linear gradient from {ACCENT_3} to {ACCENT_4} at 135 degrees, occupying 55% of image height, perfectly centered, zero drop shadow on the number itself, crisp vector-style edges
- Below number (72-80%): one-line context "{CONTEXT_LINE}" in Inter Regular {ACCENT}, max 10 words
- Lower third (82-92%): ghost outline CTA button "{CTA_TEXT}" with 2px border in {ACCENT_COLOR}, white bold text, transparent fill
- Bottom row (93-100%): brand logo mark left, trust badges text "SOC 2 . ISO 27001 . GDPR" right, all muted gray

STYLE:
- Enterprise B2B editorial aesthetic, think Stripe/Snowflake/Datadog
- Typography-first composition — the number is the art
- All text with correct spelling mandatory
- No icons, no illustrations, no stock imagery
- Scroll-stopping via sheer typographic weight
- Mobile-first legibility: the hero number readable at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Hero number with unit
2. Context line
3. Claim label
4. CTA button
5. Trust badge row

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-30%: Label "{CLAIM_LABEL}" + small subheadline
- 30-75%: Hero number "{HERO_NUMBER}{UNIT}" dominant, centered, 45% of image height
- 75-85%: Context line in 2 lines
- 85-95%: CTA pill
- 95-100%: Brand logo + trust row

Keep all palette, typography, glow specs identical to base.
```

### Override 16:9 (Taboola / Masthead / Billboard)

```
Replace COMPOSITION with two-column wide layout:
- Left column (0-60% width): Hero number "{HERO_NUMBER}{UNIT}" centered vertically, 80% of column height
- Right column (60-100% width): stacked - label (top), context line (middle), CTA button (bottom-middle), brand logo + trust row (bottom)
- Vertical divider line 1px {ACCENT_COLOR} at 20% opacity between columns

Keep all palette and typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Sales Brain"` |
| `PRODUCT_CATEGORY` | sim | — | `"SaaS-B2B"` (SaaS / fintech / infra / edtech) |
| `PRODUCT_STYLE` | sim | `"premium-technical"` | `"premium-technical"` / `"enterprise-serious"` / `"startup-bold"` |
| `HERO_NUMBER` | sim | — | `"10M"` |
| `UNIT` | não | — | `"+"` / `"%"` / `"/s"` |
| `CLAIM_LABEL` | sim | — | `"ESCALA COMPROVADA"` |
| `CONTEXT_LINE` | sim | — | `"mensagens processadas por mês"` |
| `CTA_TEXT` | sim | `"FALAR COM ESPECIALISTA"` | `"VER ARQUITETURA"` |
| `GLOW_COLOR` | não | `"#00D9FF"` | `"#7C3AED"` / `"#10B981"` |
| `ACCENT_COLOR` | não | `"#00D9FF"` | `"#10B981"` (uptime) |
| `TONE` | sim | `"authority"` | `"authority"` / `"confident"` / `"bold"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BRAND_LOGO_DESC` | não | — | `"minimalist wordmark"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoridade direta):**
```
+8.200 pessoas acima dos 55 recebem a creatina Douravita todo mês pelo Clube. Sem falha de entrega desde 2023.

Quando você entra, vira mais um número que a gente não vai deixar cair.
```

**Primary Text — Variação B (prova de escala):**
```
A gente começou com 40 clientes. Hoje são 8.200.

E o que ninguém promete: 99% das entregas saem no prazo. A logística é montada só pra isso.

Se você ainda compra creatina na loja, tá na hora de mudar.
```

**Primary Text — Variação C (ângulo humano):**
```
8.200 é gente. Não é lead, não é seguidor, não é curtida.

São 8.200 pessoas que ativaram o Clube da Douravita e recebem a creatina em casa todo mês.

A gente entrega faz 3 anos. Pode confiar.
```

**Título do anúncio (headline):**
- A: `+8.200 assinantes ativos`
- B: `99% das entregas no prazo`
- C: `3 anos entregando todo mês`

## Variações A/B do Formato

1. **V1 — Mono Preto:** fundo preto absoluto (#0A0A0A), número em branco puro sem glow. Leitura "institucional sério". Use para claims mais conservadores ("uptime 99.99%").
2. **V2 — Gradiente Vivo:** número com gradiente ciano → roxo + glow mais intenso (30% opacity). Leitura "startup de ponta". Use para claims de volume/crescimento.
3. **V3 — Com Mini-Chart:** substituir contexto de texto por mini-gráfico de linha monocromático mostrando crescimento do número ao longo do tempo. Adiciona prova visual.

## Compliance (BR)

- **CDC Art. 37:** claim numérico precisa ser auditável — guardar fonte/evidência. Se for autodeclarado, usar "+" ou arredondar (evita fiscalização).
- **Meta Ads:** evitar claim de performance médica/financeira sem disclaimer (ex: "99% de cura" é reprovado). Claims operacionais (uptime, volume) passam.
- **Saúde (Douravita):** claims podem falar de base de clientes / entregas, mas NÃO de resultado ("98% ganharam massa") — isso vira prop. enganosa ANVISA.

## Export Specs

- Formato: PNG (texto crisp) preferível; JPG 90% aceitável (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F172-{produto-slug}-{numero-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logos SOC2/ISO/GDPR reais em vetor (modelo gera errado 80% das vezes)
- Logo da marca final em alta-fidelidade
- QR code
- URL / short link
- Legenda de fonte do dado (*Dado Jan/2026, etc)
- Selos ANVISA / ABNT (saúde)

## Erros Comuns

1. **Número sem unidade:** "10.000" vs "10.000+" muda impacto. O "+" sinaliza ultrapassar — sempre adicionar se aplicável.
2. **Fundo poluído:** qualquer padrão atrás compete com o número. Manter fundo monocromático com no máximo 1 elemento sutil (glow).
3. **Claim frágil:** se o número não impressiona no contexto da audiência, não use o formato. "500 clientes" num mercado de SaaS enterprise parece pequeno — prefira % ou múltiplo relativo.
