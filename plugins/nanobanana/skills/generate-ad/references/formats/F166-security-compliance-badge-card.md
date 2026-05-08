---
id: F166
template_version: 2.0
name: Security / Compliance Badge Card
category: B2B, SaaS & Lead Gen
subcategory: Trust & Compliance
industry: multi
ad_type: static
angles:
- trust
- authority
- risk-reduction
- compliance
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
- enterprise-prospects
- regulated-industries
- cart-abandonment
- trust-building
avoid_for:
- impulse-purchase
- playful-audiences
- cold-emotional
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
    supported: true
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
  - id: ig_stories
    name: Instagram Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_feed_thumbnail
    name: Taboola Native
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_midarticle
    name: Taboola Midarticle
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 — selos perdem detalhe
  - id: gdn_mobile_banner
    reason: 320x50 — inviável
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — selos ilegíveis
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  TEXT_PRIMARY: '#0F172A'
  BORDER: '#FFFFFF'
  BORDER_2: '#E5E7EB'
  BADGE_BG: '#6B7280'
  ACCENT: '#10B981'
  CTA_TEXT: '#FFFFFF'
---

# Security / Compliance Badge Card

Anúncio estático centrado em selos de segurança e certificações regulatórias (ANVISA, ISO, GMP, LGPD, SOC 2, HIPAA, SSL) como prova de confiabilidade. Usar quando o produto opera em indústria regulada e o bloqueio de compra é desconfiança, não preço.

## Psicologia

- **Autoridade institucional:** selos reconhecidos (ANVISA, ISO) transferem credibilidade de instituição regulatória para a marca — atalho de confiança de alto poder.
- **Redução de risco percebido:** ver selos antes do CTA elimina a objeção "e se for produto pirata?" — converte audiência hesitante em hesitação zero.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white #F8F9FA ou azul-institucional #0F172A
- Card central: branco #FFFFFF com borda sutil #E5E7EB
- Selos: cores originais das instituições (preservar identidade visual oficial)
- Texto primário: #0F172A
- Cor de confirmação: verde #10B981
- CTA: azul corporativo #1E40AF ou preto #000000

**Tipografia:**
- Label "CERTIFICADO POR": Inter SemiBold 20pt letter-spacing amplo
- Headline: Montserrat Bold 42-48pt em 2-3 linhas
- Nomes dos selos: Inter SemiBold 18pt
- Descrição micro abaixo do selo: Inter Regular 14pt
- CTA: Montserrat Bold caixa alta 22pt

**Iluminação:** visual institucional, flat. Selos com shadow sutil (0px 4px 12px opacity 8%). Sem iluminação fotográfica.

**Fundo:** sólido ou gradiente muito suave (white-to-light-gray). Linhas geométricas sutis ou padrão de grid sutil em 5% opacidade. Noise 2%.

**Saturação:** baixa-média — é formato sério, não celebrativo. Apenas selos mantêm suas cores originais.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top-center: label "CERTIFICADO POR" em pill pequena
2. Headline em 2 linhas ocupando 20% vertical
3. Centro: grid 2x2 ou 3x2 de selos/certificações com borda/card individual para cada um (ANVISA, ISO 9001, GMP, LGPD, etc.)
4. Cada selo tem legenda micro abaixo ("Registro MS X.YYYY.ZZZ")
5. Bottom: linha de confirmação com checkmark verde + CTA

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 5-15%: Label institucional
- 15-30%: Headline
- 30-80%: Grid vertical de selos (2 colunas x 3 linhas ou 1 coluna x 4-5 selos)
- 80-90%: CTA pill
- 90-95%: Linha de confirmação

**16:9 (suportado — taboola, yt_masthead):**
- Split 40/60: esquerda = label + headline + CTA; direita = grid horizontal de selos (ex: 4x1).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a professional Security / Compliance Badge Card in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with subtle geometric grid pattern in gray at 5% opacity, 2% noise texture, clean and institutional
- Top-center (5-12%): pill-shaped label "{COMPLIANCE_LABEL}" in Inter SemiBold uppercase 20pt with wide letter-spacing, dark navy text on light background
- Upper area (12-30%): headline "{HEADLINE}" in Montserrat Bold 44pt {TEXT_PRIMARY}, centered, max 2 lines
- Center area (30-80%): grid of {BADGE_COUNT} certification badges arranged in a {GRID_ARRANGEMENT} grid, each inside a rounded rectangle card {BORDER} with 1px border {BORDER_2}, 60px padding, soft drop shadow 0px 4px 12px opacity 8%
 - Each badge card contains: the official certification logo/seal in its authentic colors (rendered as circular or shield icon), centered at top, name of certification "{BADGE_1_NAME}" etc. in Inter SemiBold 18pt below, and micro description "{BADGE_1_DESC}" in Inter Regular 14pt {BADGE_BG}
  - Badges: {BADGE_LIST}
- Bottom (82-92%): confirmation line with green checkmark icon {ACCENT} and text "{CONFIRMATION_TEXT}" in Inter SemiBold 18pt dark navy, centered
- Bottom (92-98%): pill-shaped CTA button "{CTA_TEXT}" in solid {CTA_COLOR} with white bold text

STYLE:
- Institutional, trustworthy, regulatory-grade aesthetic
- Badges must look official and recognizable (authentic colors of each institution)
- All typography flat solid color with correct spelling mandatory
- No photography — purely typographic + iconographic
- Composition calm and orderly, not flashy
- Readable at Instagram thumbnail size (~200px)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Grid of certification badges
2. Headline
3. Confirmation line
4. CTA button
5. Compliance label
6. Micro descriptions

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (5-15%): Compliance label pill
- 15-30%: Headline
- 30-80%: Badges grid in 2 columns x 3 rows, larger per badge
- 80-90%: Confirmation line
- 90-95%: CTA pill full-width
- Everything else identical to base
```

### Override 16:9 (Taboola/Masthead)

```
Replace COMPOSITION with split:
- Left 40%: label, headline, CTA stacked
- Right 60%: badges in horizontal row of 4 or 2x2 grid
- Everything else identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_STYLE` | sim | — | `"institutional-trust"` |
| `PRODUCT_CATEGORY` | sim | — | `"compliance-seals"` |
| `COMPLIANCE_LABEL` | sim | `"CERTIFICADO POR"` | `"APROVADO POR"` / `"AUDITORIA EXTERNA"` |
| `HEADLINE` | sim | — | `"O mesmo suplemento aprovado pelas maiores autoridades."` |
| `BADGE_COUNT` | sim | `"4"` | `"4"` / `"6"` |
| `GRID_ARRANGEMENT` | sim | `"2x2"` | `"2x2"` / `"3x2"` / `"4x1"` |
| `BADGE_LIST` | sim | — | `"ANVISA, ISO 9001, GMP, LGPD compliant"` |
| `BADGE_1_NAME` | sim | — | `"ANVISA"` |
| `BADGE_1_DESC` | sim | — | `"Registro MS 6.7890.0001"` |
| `CONFIRMATION_TEXT` | sim | — | `"Auditado trimestralmente • Garantia de conformidade"` |
| `CTA_TEXT` | sim | `"Ver certificações"` | `"Comprar com segurança"` |
| `CTA_COLOR` | sim | `"#1E40AF"` | `"#1E40AF"` / `"#000000"` |
| `TONE` | sim | `"institutional"` | — |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | — |
| `ASPECT_RATIO` | sim | `"4:5"` | — |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (redução de risco):**
```
Se o seu suplemento não tem ANVISA, GMP e ISO, ele não está dizendo tudo pra você.

A Douravita passa por:
🏛 ANVISA (registro MS)
🧪 GMP (Good Manufacturing Practices)
📋 ISO 9001 (gestão de qualidade)
🔍 Lote rastreável (cada pote tem origem auditada)

Você merece saber o que tá tomando. A gente mostra.
```

**Primary Text — Variação B (autoridade direta):**
```
Toda cápsula da Douravita passa por 4 auditorias antes de chegar na sua porta.

ANVISA. GMP. ISO. Rastreabilidade de lote.

Não é marketing. É o mínimo que um suplemento que você toma todo dia precisa ter.
```

**Primary Text — Variação C (comparativo sutil):**
```
70% dos suplementos vendidos no Brasil não têm registro ativo na ANVISA.

A Douravita tem. E mais 3 certificações além.

Abre o certificado completo aqui:
```

**Título do anúncio (headline):**
- A: `Certificado por ANVISA + 3`
- B: `Compre com segurança`
- C: `4 auditorias antes do seu pote`

## Variações A/B do Formato

1. **V1 — Dark institutional:** fundo azul #0F172A, cards de selo em branco flutuante. Mais premium enterprise-grade, usar para SaaS/finance.
2. **V2 — Com foto de processo:** substitua 2 dos 4 selos por foto real de auditoria/laboratório. Humaniza, mas reduz densidade de autoridade.
3. **V3 — Selo único hero:** substitua o grid por UM selo gigante central (ex: ANVISA grande). Mais impacto, menos densidade informacional. Usar quando uma certificação é dominante.

## Compliance (BR)

- **CDC:** todos os selos exibidos devem ser reais e verificáveis — exibir ISO 9001 sem certificação ativa = propaganda enganosa.
- **Meta Ads:** alegações regulatórias (ANVISA, GMP) são OK desde que fáticas; incluir número de registro na landing aumenta aprovação.
- **Produto saúde (Douravita):** ANVISA exige que o registro MS seja exibido íntegro (não apenas "ANVISA" genérico). Lote rastreável é diferencial; exibir exemplo de batch code na landing.
- **LGPD:** se o card mencionar LGPD compliance, é preciso ter DPO e política de privacidade atualizada.

## Export Specs

- Formato: PNG (preferido, selos com detalhe crisp) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F166-{compliance-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva (crítico — o modelo INVENTA selos):
- Selos oficiais em SVG/PNG original de cada instituição (ANVISA, ISO, GMP, LGPD)
- Números de registro reais (MS, lote, ISO cert number)
- Logo Douravita no rodapé
- URL de verificação/consulta pública
- Termos legais pequenos
- Documento de auditoria anexado na landing

## Erros Comuns

1. **Selos inventados pelo modelo:** Nano Banana tende a criar selos que parecem oficiais mas não são. SEMPRE substituir os selos renderizados por assets oficiais na pós-produção.
2. **Excesso de selos (>6):** mais que 6 selos confunde e parece defensivo — escolher os 3-4 mais reconhecidos pelo público-alvo.
3. **Selos sem número de registro:** exibir "ANVISA" sem o registro MS real soa genérico — sempre acompanhar o selo com número verificável.
