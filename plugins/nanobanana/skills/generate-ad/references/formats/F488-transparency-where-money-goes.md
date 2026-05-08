---
id: F488
template_version: 2.0
name: Transparency / Where Money Goes
category: Nonprofit & Social Impact
subcategory: Transparency / Accountability
industry: multi
ad_type: static
angles:
- transparencia
- confianca
- prestacao-de-contas
- credibilidade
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
- trust-building
- donor-retention
- pre-donation-conversion
- accountability
avoid_for:
- cold-audience
- quick-impulse
- ecom-transacional
- humor-playful
event_tags:
- annual-report
- transparency-week
- accountability-month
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
  - id: taboola_feed_square
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1920x1080
  unsupported:
  - id: taboola_midarticle
    reason: Native — gráfico financeiro quebra leitura mid-article
  - id: gdn_leaderboard
    reason: 728x90 — donut chart não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço pra breakdown
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: yt_shorts_cover
    reason: Exige leitura > 3s do gráfico
  - id: fb_right_column
    reason: Low-res — legenda do gráfico pixela
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  BG_SECONDARY: '#FFFFFF'
  ACCENT: '#6B7280'
  TEXT_PRIMARY: '#111827'
  BORDER: '#059669'
  BORDER_2: '#6B7280'
  BORDER_3: '#F59E0B'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
---

# Transparency / Where Money Goes

Anúncio estático que mostra para onde cada real doado é direcionado — donut chart ou barra segmentada com breakdown ("78% programas, 15% gestão, 7% captação"). Formato-chave para construir confiança e destravar doações de audiências céticas. Reduz objeção "ONG fica com o dinheiro".

## Psicologia

- **Redução de risco percebido:** transparência sobre destinação reduz ambiguidade — o doador racional precisa ver "pra onde vai" antes de decidir.
- **Autoridade por auditabilidade:** apresentar números quebrados sinaliza governança e diminui sensação de que a organização esconde informação.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco #FFFFFF ou off-white #F8F9FA (clean/editorial)
- Cores do donut chart: verde #059669 (programas), cinza #6B7280 (gestão), amarelo #F59E0B (captação) — semáfora mental
- Texto principal: #111827
- CTA: preto sólido #000000 ou cor-brand

**Tipografia:**
- Headline: Montserrat Bold 32-40pt
- Números do chart: Montserrat Black 28-36pt
- Labels segmentos: Inter SemiBold 16-20pt
- Body: Inter Regular 16-20pt
- CTA: Inter SemiBold 18-22pt

**Iluminação:** formato flat-design, sem iluminação tradicional. Chart em flat colors com stroke fino 2px. Sombra leve 4px no bloco do chart para feeling "documento/relatório".

**Fundo:** branco limpo com 2% noise para evitar banding. Opcional: textura sutil de papel pautado/linho em 3% opacity para feeling "documento auditado".

**Saturação:** fundo neutro limpo; segmentos do chart em cor média (nem saturados demais nem pastéis).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 12%: label "RELATÓRIO DE TRANSPARÊNCIA {YEAR}"
2. Headline: "Para onde vai cada real doado"
3. Centro-esquerda: donut chart grande (40% da largura), com percentuais dentro ou ao lado
4. Centro-direita: legenda dos segmentos com 3-4 linhas: cor + label + percentual + valor absoluto
5. Fonte abaixo: "Auditado por {AUDITOR}" em cinza pequeno
6. CTA base "VER RELATÓRIO COMPLETO"
7. Micro-footer: CNPJ da organização + selo de certificação

**9:16 (vertical — ig_stories, fb_stories, ig_reels_cover):**
- Safe zones: top 250px, bottom 250px
- 12-22%: Label + headline
- 22-55%: Donut chart grande centralizado
- 55-78%: Legenda em 3-4 linhas abaixo do chart
- 78-92%: CTA full-width + auditor

**16:9 (wide — yt_masthead, taboola_feed_thumbnail):**
- Split: chart à esquerda (40% da largura), legenda + headline + CTA empilhados à direita

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Transparency / Where Money Goes accountability ad in {ASPECT_RATIO} aspect ratio for {ORGANIZATION_NAME}.

COMPOSITION (horizontal report-style layout):
- Background: clean {BG_PRIMARY} or {BG_SECONDARY} with subtle 2% film grain and optional 3% paper-grid texture for audited-document feel, no banding
- Top area (8-15%): small uppercase micro-label "RELATÓRIO DE TRANSPARÊNCIA {YEAR}" in Inter SemiBold {ACCENT} with wide letter tracking
- Just below label: headline "{HEADLINE}" in bold Montserrat {TEXT_PRIMARY}, 1-2 lines
- Left-center (40% width): large donut chart with 3-4 segments — segment 1 programs in {BORDER} ({PROGRAMS_PERCENT}%), segment 2 management in {BORDER_2} ({MANAGEMENT_PERCENT}%), segment 3 fundraising in {BORDER_3} ({FUNDRAISING_PERCENT}%), optional segment 4, flat color fills with thin 2px stroke separating segments, center of donut shows total annual figure "{TOTAL_RAISED}" in Montserrat Black dark
- Right-center: legend block with 3-4 rows, each row has a small colored square matching chart segment + label "{LABEL}" + percent + absolute value in "R$ X mil/mi" format, Inter SemiBold
- Below chart and legend (78-85%): source line "Auditado por {AUDITOR_NAME}" in small italic gray Inter Regular
- Bottom (85-95%): rectangular CTA button in {CTA_BG} with white Inter SemiBold text "{CTA_TEXT}", clean typography only, no icons inside button
- Tiny footer: "{ORGANIZATION_NAME} — CNPJ {CNPJ}" in small gray Inter Regular

STYLE:
- Clean editorial financial-report aesthetic, documentary rigor
- All text elements use solid flat colors with correct spelling mandatory
- Chart segments use flat fills — no gradients, no 3D effects
- Trustworthy, institutional tone — like a trustworthy non-profit annual report
- Scroll-stopping via chart immediacy + specific numbers
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Donut chart
2. Headline
3. Legend with percentages
4. CTA
5. Auditor source
6. Footer with CNPJ (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- 12-22%: "RELATÓRIO DE TRANSPARÊNCIA {YEAR}" label + "{HEADLINE}" centered
- 22-55%: Donut chart centered and enlarged
- 55-78%: Legend rows stacked below chart, each with color square + label + percent
- 78-85%: "Auditado por {AUDITOR_NAME}" centered
- 85-92%: Full-width CTA button "{CTA_TEXT}"

Everything else (style, palette, typography rules) identical to base.
```

### Override 16:9 (yt_masthead, taboola)

```
Replace COMPOSITION with horizontal split:
- Left 40% of width: donut chart vertically centered
- Right 60% of width: stacked vertically — "RELATÓRIO DE TRANSPARÊNCIA {YEAR}" label at top, "{HEADLINE}" bold, legend rows, "Auditado por {AUDITOR_NAME}" line, black CTA button at bottom

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `ORGANIZATION_NAME` | sim | — | `"Instituto Douravita"` |
| `YEAR` | sim | — | `"2025"` |
| `HEADLINE` | sim | `"Para onde vai cada real doado"` | `"Nossa Prestação de Contas 2025"` |
| `TOTAL_RAISED` | sim | — | `"R$ 2,4 mi"` |
| `PROGRAMS_PERCENT` | sim | — | `"78"` |
| `MANAGEMENT_PERCENT` | sim | — | `"15"` |
| `FUNDRAISING_PERCENT` | sim | — | `"7"` |
| `SEGMENT_LABELS` | sim | — | `"Programas, Gestão, Captação"` |
| `AUDITOR_NAME` | sim | — | `"KPMG Brasil"` |
| `CNPJ` | sim | — | `"12.345.678/0001-90"` |
| `TONE` | sim | `"institutional"` | `"institutional"` / `"modern"` / `"editorial"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"VER RELATÓRIO COMPLETO"` | `"BAIXAR DEMONSTRATIVO"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-cause"` | `"nonprofit-cause"` |
| `PRODUCT_STYLE` | sim | `"institutional"` | `"institutional"` / `"editorial"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (direta):**
```
Em 2025, o Instituto Douravita arrecadou R$ 2,4 mi. Aqui está para onde foi cada real:

78% → Programas de longevidade
15% → Gestão administrativa
7% → Captação

Auditado por KPMG Brasil. Relatório completo no link.
```

**Primary Text — Variação B (confiança):**
```
A gente acredita que ONG séria presta contas antes de pedir doação.

R$ 2,4 mi em 2025. 78% direto pra programas que impactam idosos 55+.

Relatório completo com balanço auditado: link na bio.
```

**Primary Text — Variação C (convite a auditar):**
```
Onde a sua doação vai parar, exatamente?

Em 2025, 78% virou programa direto pra idosos. 15% pagou a equipe. 7% reinvestido em captação.

Auditor KPMG. Número por número no relatório.
```

**Título do anúncio (headline):**
- A: `Prestação de Contas 2025`
- B: `78% vai direto pra quem precisa`
- C: `Transparência Douravita 2025`

## Variações A/B do Formato

1. **V1 — Barra horizontal segmentada:** substitui donut por barra 100% segmentada horizontal, com percentuais dentro. Mais ocidental-editorial, menos "infográfico".
2. **V2 — Tema dark editorial:** fundo #0F172A, texto claro, chart com tons saturados. Tom premium — atrai doadores executivos/corporate.
3. **V3 — Breakdown por programa específico:** em vez de programas/gestão/captação genéricos, mostra 4-5 programas específicos com cifras ("Consultoria longevidade: R$ 840k"). Mais granular, maior credibilidade.

## Compliance (BR)

- **Lei 9.790 (OSCIP) + Decreto 8.726:** OSCIPs são obrigadas a publicar balanço anual auditado. Cifras devem bater com DRE publicada.
- **Meta Ads:** transparência ad é permitida em qualquer categoria nonprofit; CNPJ no footer facilita verificação da página.
- **CFC (Contabilidade):** citar auditor exige permissão e consistência com laudo real. Auditor fictício é crime contra fé pública.

## Export Specs

- Formato: PNG (preserva nitidez do chart) — JPG não recomendado para este formato
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F488-{org-slug}-transparencia-{year}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Ícone/seta dentro do botão CTA
- QR code para relatório PDF
- Logo da organização em miniatura
- Logo do auditor em miniatura
- URL / short link para demonstrativo
- Selos OSCIP / GuideStar / IDIS / Receita Federal
- Links para balanço no CFC

## Erros Comuns

1. **Percentuais não auditáveis:** números redondos suspeitos ("80% programas, 10% gestão, 10% captação") parecem inventados. Preferir percentuais específicos.
2. **Sem auditor externo:** transparência sem auditor não gera confiança — marca como "autodeclaração". Sempre mencionar auditor independente.
3. **CTA de venda:** formato é trust-building, não fechamento. "Doe agora" aqui quebra tom. Usar "Ver relatório", "Baixar demonstrativo" e deixar conversão para ad seguinte.
