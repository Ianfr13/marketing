---
id: F351
template_version: 2.0
name: Scholarship / Financial Aid
category: EdTech, Courses & Coaching
subcategory: Access & Inclusion
industry: education
ad_type: static
angles:
- acessibilidade
- inclusao
- lead-gen
- oportunidade
funnel_stages:
- tofu
- mofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- cold-audience
- inclusao
- application-campaign
avoid_for:
- conversao-direta-bofu
- premium-luxo
- urgencia-pura
event_tags:
- back-to-school
- scholarship-season
- enem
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
    pixels: 1200x628
  unsupported:
  - id: gdn_mobile_banner
    reason: 320x50 — não cabe benefício + CTA de inscrição
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res — perde impacto emocional do selo
  - id: fb_marketplace
    reason: Marketplace é retail; bolsa de estudo soa deslocado
template_color_defaults:
  BG_PRIMARY: '#1E3A8A'
  BG_SECONDARY: '#7F1D1D'
  BORDER: '#D4AF37'
  TEXT_PRIMARY: '#FFFFFF'
  ACCENT: '#FBBF24'
  TEXT_MUTED: '#FEF3C7'
  ACCENT_2: '#FEF3C7'
  CTA_BG: '#FFFFFF'
  CTA_TEXT: '#1E3A8A'
---

# Scholarship / Financial Aid

Anúncio estático que comunica bolsa de estudo, auxílio financeiro ou desconto por mérito/acesso. Selo institucional em destaque, elegibilidade em linha única, CTA para aplicação. Usar para cursos, pós-graduação, bootcamps e infoprodutos educacionais que oferecem ponto de entrada subsidiado.

## Psicologia

- **Oportunidade exclusiva + acessibilidade:** bolsa ativa simultaneamente FOMO ("poucas vagas") e alívio ("cabe no meu bolso"), aumentando click em 40-60% vs ad de curso cheio.
- **Transferência de prestígio:** selo "BOLSA" carrega carga institucional de mérito — o prospect sente que está sendo "escolhido", não só vendido.

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul marinho institucional (#1E3A8A) ou bordô acadêmico (#7F1D1D)
- Selo "BOLSA": dourado metalizado (#D4AF37) com borda circular ornamental ou laurel
- Headline: branco puro (#FFFFFF)
- Percentual de bolsa ("50%", "100%"): dourado (#FBBF24) caixa alta gigante
- Body/elegibilidade: creme (#FEF3C7)
- CTA: branco (#FFFFFF) com texto azul marinho (#1E3A8A)

**Tipografia:**
- Headline: serif clássica bold (Playfair Display, EB Garamond Bold) — carrega autoridade acadêmica
- Percentual da bolsa: sans-serif ultra-bold condensada (Anton, Bebas Neue)
- Body/elegibilidade: Inter Medium
- CTA: Inter Bold uppercase

**Iluminação:** se houver mockup de pessoa estudando ou diploma/livro, key light 45° soft warm, drop shadow 30° blur 25px opacidade 25% — luz de "biblioteca" sofisticada, não de estúdio agressivo.

**Fundo:** sólido com textura leve (5% noise) + opcional overlay de linhas finas douradas decorativas nos cantos (moldura implícita). Tom "convite formal".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top-left: selo circular dourado "BOLSA" com laurel (ou "SCHOLARSHIP"), rotação -5°
2. Headline centralizada topo 20%: "BOLSA DE ESTUDOS"
3. Percentual gigante central (ocupa 35% da altura): "ATÉ 100%"
4. Subtítulo abaixo: "no Curso [Nome] — inscrições abertas"
5. Mid-lower: 3 bullets de elegibilidade em 1 linha cada
6. CTA base: "QUERO MINHA BOLSA"
7. Safe zone inferior: "*sujeito a análise"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: avoid top 250px and bottom 250px
- Top 10-15%: Selo "BOLSA" centralizado
- 15-30%: Headline
- 30-60%: Percentual gigante
- 60-80%: 3 bullets de elegibilidade stack vertical
- 80-90%: CTA full-width
- 90-95%: Disclaimer

**16:9 (wide — yt_masthead, taboola):** SUPORTADO. Selo à esquerda, percentual central grande, bullets à direita, CTA em faixa horizontal inferior. Ideal para campanhas institucionais de larga escala.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a prestigious institutional Scholarship ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, offered by {INSTITUTION_NAME}.

COMPOSITION (horizontal layout):
- Background: solid {BACKGROUND_COLOR} (deep institutional {BG_PRIMARY} or academic burgundy {BG_SECONDARY}), with 5% fine noise texture, thin decorative gold lines in the corners forming an implied frame
- Top-left corner: circular gold seal with ornamental laurel border, rotated -5 degrees, containing bold text "{SEAL_TEXT}" in metallic {BORDER}, emblem style
- Top 15-25% area: serif headline "{HEADLINE}" in {TEXT_PRIMARY} bold, Playfair Display or EB Garamond style, 2 lines max, centered
- Center hero (35% image height): massive percentage "{SCHOLARSHIP_PERCENT}" in {ACCENT} ultra-bold condensed sans-serif (Anton / Bebas Neue), dominant element of the composition
- Directly below percentage: subtitle "{SUBTITLE}" in {TEXT_MUTED} Inter Medium, single line
- Mid-lower section: 3 eligibility bullet points "{ELIGIBILITY_1}", "{ELIGIBILITY_2}", "{ELIGIBILITY_3}" in {ACCENT_2} Inter Medium, each with a small gold check icon at the start
- Bottom center: CTA button "{CTA_TEXT}" in {CTA_BG} background with navy text {CTA_TEXT} bold uppercase, rectangular rounded corners
- Very bottom: tiny disclaimer "{DISCLAIMER}" in 40% opacity cream

STYLE:
- Prestigious institutional design, academic elegance, warm authoritative feel
- All text elements solid flat colors, correct spelling mandatory
- The gold seal has subtle metallic sheen — everything else flat
- No agressive sale aesthetics — this is an opportunity, not a discount
- Scroll-stopping: percentage readable at Instagram thumbnail
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Gold seal
2. Scholarship percentage
3. Headline
4. CTA
5. Eligibility bullets
6. Disclaimer (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 10-18%: Gold seal centered with "{SEAL_TEXT}"
- 18-30%: Headline "{HEADLINE}" centered serif white bold
- 30-60%: Scholarship percentage giant gold centered
- 60-82%: 3 eligibility bullets stacked vertically
- 82-92%: CTA full-width white button
- 92-96%: Disclaimer small

Everything else identical to base.
```

### Override 16:9 (yt_masthead, Taboola)

```
Replace COMPOSITION with horizontal wide layout:
- Left 25%: Gold seal with "{SEAL_TEXT}"
- Center 40%: Headline stacked above giant percentage
- Right 25%: 3 eligibility bullets vertical
- Bottom 10% horizontal strip: CTA button left-aligned, disclaimer right-aligned

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Bootcamp Longevidade Douravita"` |
| `INSTITUTION_NAME` | sim | — | `"Douravita Academy"` |
| `PRODUCT_CATEGORY` | sim | `"digital-course"` | `"digital-course"` / `"bootcamp"` / `"pos-graduacao"` |
| `PRODUCT_STYLE` | sim | `"institutional"` | `"institutional"` / `"academic"` / `"modern-academic"` |
| `SEAL_TEXT` | sim | `"BOLSA"` | `"BOLSA"` / `"SCHOLARSHIP"` / `"AUXÍLIO"` |
| `HEADLINE` | sim | — | `"Bolsa de Estudos\n2026"` |
| `SCHOLARSHIP_PERCENT` | sim | — | `"ATÉ 100%"` |
| `SUBTITLE` | sim | — | `"no Bootcamp de Longevidade"` |
| `ELIGIBILITY_1` | sim | — | `"Idade 55+"` |
| `ELIGIBILITY_2` | sim | — | `"Brasileiros residentes"` |
| `ELIGIBILITY_3` | sim | — | `"Inscrição até 30/05"` |
| `BACKGROUND_COLOR` | sim | `"#1E3A8A"` | `"#1E3A8A"` / `"#7F1D1D"` |
| `CTA_TEXT` | não | `"QUERO MINHA BOLSA"` | `"INSCREVER AGORA"` |
| `DISCLAIMER` | sim | `"*sujeito a análise"` | `"*sujeito a análise socioeconômica"` |
| `TONE` | sim | `"institutional"` | `"institutional"` / `"warm-academic"` / `"empowering"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (oportunidade institucional):**
```
Até 100% de bolsa no Bootcamp Longevidade 55+.

Inscrições abertas. Número limitado de vagas subsidiadas.
Análise socioeconômica + mérito.

Link na bio para aplicar.
```

**Primary Text — Variação B (inclusão emocional):**
```
A idade não pode ser barreira para aprender a viver melhor.

Por isso abrimos bolsas de até 100% para pessoas acima de 55 que querem transformar a segunda metade da vida.

Candidate-se. Leva 5 minutos.
```

**Primary Text — Variação C (direta):**
```
Bolsa de até 100%.
Aplicação em 5 minutos.
Resposta em 48h.

Bootcamp Longevidade Douravita. Inscrições até 30/05.
```

**Título do anúncio (headline):**
- A: `Bolsa até 100% — Longevidade 55+`
- B: `Aplique para bolsa de estudos`
- C: `Inscrições abertas 2026`

## Variações A/B do Formato

1. **V1 — Fundo Bordô Acadêmico:** troque navy por bordô #7F1D1D. Percebido como "universidade tradicional" — ideal para pós-graduação ou curso longo.
2. **V2 — Com Rosto do Aluno:** adicione foto circular de um ex-bolsista sorrindo no canto, com quote curto "Mudou minha vida". Prova social forte, reduz CPA em audiência fria.
3. **V3 — Bolsa 50% em Destaque:** em vez de "ATÉ 100%", destacar "50%" fixo (mais crível) com lista de critérios claros. Converte melhor em leads qualificados — remove a dúvida "100% é pegadinha".

## Compliance (BR)

- **MEC/Lei 9.870 (ensino):** bolsa de estudo precisa ter critérios transparentes e contrato explícito. Evitar usar "100%" se só 5% dos aplicantes recebem — propaganda enganosa.
- **CDC Art. 37:** elegibilidade deve ser cumprível e publicada — não inventar requisitos após a inscrição.
- **Meta Ads:** política de oportunidades educacionais não pode prometer emprego garantido ou retorno financeiro. Foco no acesso ao estudo, não em ROI individual.

## Export Specs

- Formato: PNG (preferido — textura do selo dourado) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F351-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Seta/ícone dentro do botão CTA (gera torto)
- QR code
- Logo da instituição em miniatura (rodapé)
- Regulamento em fonte pequena (termos completos)
- URL de inscrição
- Selos regulatórios (MEC, SERES) — adicionar em overlay

## Erros Comuns

1. **"100%" sem critério claro:** gera descrença. Sempre ancorar com 1-3 requisitos de elegibilidade visíveis na imagem.
2. **Estética de outlet/liquidação:** bolsa é inclusão, não desconto. Se o visual parecer "PROMO -50%", a autoridade institucional cai e o CTR despenca.
3. **Prazo ausente:** sem data limite de inscrição, a urgência morre. Incluir "inscrições até DD/MM" em pelo menos uma linha.
