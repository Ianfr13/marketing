---
id: C65
template_version: 2.0
name: Template / Resource Carousel
category: E-Commerce & DTC
subcategory: Lead Magnet Carousel
industry: multi
ad_type: carousel
angles:
- lead-magnet
- valor-gratuito
- utilidade
- curiosidade
- autoridade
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
- lead-gen
- list-building
- brand-awareness
- save-share
avoid_for:
- bofu-puro
- flash-sale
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
    reason: Explore prioriza imagem única e Reels
  - id: fb_marketplace
    reason: Marketplace aceita apenas imagem única
  - id: yt_shorts_cover
    reason: Shorts é vídeo vertical
  - id: yt_masthead
    reason: Formato 16:9 não comporta sequência
  - id: taboola_feed_thumbnail
    reason: Native single-image, não aceita carousel
  - id: gdn_leaderboard
    reason: Banners estáticos
  - id: gdn_mobile_banner
    reason: Idem GDN
template_color_defaults:
  BG_PRIMARY: '#1A1A2E'
  ACCENT: '#F4A261'
---

# Template / Resource Carousel

Carrossel que apresenta um recurso prático gratuito (checklist, planilha, protocolo, mapa mental, calendário) de forma que cada slide mostre uma página/aba/seção do template. O CTA final pede o email em troca do PDF/planilha completos. Alto save rate + alto lead rate: o carrossel já entrega valor, o download aprofunda.

## Psicologia

- **Preview tangível:** mostrar páginas reais do recurso (não só capa) dissolve a barra "será que é bom?" — reduz atrito do opt-in em 30-40%.
- **Reciprocidade + completude:** o leitor vê 80% do valor antes do gate; dar email pelos 20% restantes parece justo, não "invasivo".

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: papel creme (#F8F4E9) ou off-white suave (#FAFAF5) — percepção "papel impresso"
- Headings: navy #1A1A2E
- Accent principal: verde-útil (#10B981) ou mostarda editorial (#F4A261)
- Texto body: grafite #374151
- Bordas de "página" do template: linha fina navy 1px + sombra solta 2px offset
- Slide capa e CTA: fundo navy #1A1A2E com accent mostarda

**Tipografia:**
- Nome do recurso (capa): Playfair Display Bold 70pt (aparência editorial/livro)
- Label tipo ("CHECKLIST", "PROTOCOLO"): Inter Bold uppercase 20pt letter-spacing +3
- Heading slide: Montserrat Bold 38pt navy
- Texto de preview do template: Inter Regular 20pt (simular texto do doc)
- Checkbox/bullets: filled box verde com marca branca
- CTA: Montserrat Bold uppercase 26pt

**Iluminação:** as "páginas" do template aparecem como mockups com leve shadow 6px offset + 12px blur opacidade 18% — sugere papel deitado sobre mesa. Sem key light dramático: luz difusa plana (parece foto top-down de mesa).

**Fundo:** flat creme/off-white + 3% grain + textura de papel opcional (fibras 4% opacidade). Slides com mockup de 2 páginas mostram um "spread" lado-a-lado levemente rotacionado.

**Consistência:** header fixo com nome do recurso + ícone tipo-de-arquivo (PDF, XLSX, etc.), counter top-right, progress bar footer.

## Sequência de Slides

**Total: 7 slides (flexível 6-9).** Estrutura padrão Template:

- **Slide 1 — Capa do recurso:** mockup grande da capa do PDF/planilha + nome + "N páginas/abas" + tipo (PDF/XLSX) + tagline + seta.
- **Slide 2 — "O que tem dentro":** sumário visual do que o recurso cobre (4-6 bullets com ícones).
- **Slides 3-5 — Preview de páginas/abas:** cada slide mostra UMA página real do template com alguns campos preenchidos como exemplo. Flecha sutil "esse é só um preview".
- **Slide 6 — Para quem é (e quem NÃO é):** clarifica público, filtra leads ruins.
- **Slide 7 — CTA Opt-in:** headline "Baixe gratuitamente" + ícone email/download + CTA + micro-prova (quantos já baixaram).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de preview (3-5):
1. Header (8%): nome do recurso + ícone tipo de arquivo
2. Label "PÁGINA X" ou "ABA X" em verde accent uppercase
3. Mockup da página centralizado ocupando 65% altura — bordas finas navy + soft shadow
4. Legenda curta abaixo do mockup explicando o que a página entrega
5. Footer: progress bar + counter + brand

Slide capa (1): mockup grande navy centralizado + nome serif + metadados.
Slide CTA (7): ícone envelope navy + headline branco + CTA mostarda + social proof.

**9:16 (vertical):** NÃO SUPORTADO — carousel nativo Meta apenas em Feed. Converter em sequência de Stories com "swipe up".

**16:9:** NÃO SUPORTADO. Mockups de página vertical perdem legibilidade em wide.

## Prompt Template Nano Banana Pro

**Contexto geral para TODOS os slides:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Header with resource name + file-type icon top-left, counter top-right, progress bar footer
- Style: editorial book-like lead magnet preview, correct spelling mandatory, no shadows behind text

### Slide 1 (Capa do Recurso)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a Template/Resource carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: {BG_PRIMARY} with 4% grain and subtle radial vignette
- Center: large mockup of the resource cover "{RESOURCE_MOCKUP_DESCRIPTION}" — a realistic top-down {RESOURCE_TYPE} (PDF/spreadsheet/planner) mockup, soft shadow beneath at 15 degrees blur 20px opacity 25%, slight 4-degree tilt for life, occupies 55% frame height
- Above mockup: label "{RESOURCE_TYPE_LABEL}" in mustard {ACCENT} Inter Bold uppercase 22pt letter-spacing +3
- Below mockup: resource name "{RESOURCE_NAME}" in white Playfair Display Bold 52pt max 2 lines
- Below name: metadata line "{RESOURCE_METADATA}" in white Inter Regular 22pt 80% opacity
- Bottom-center: mustard arrow ">" with caption "veja o que tem dentro" Inter Medium 18pt white 80%
- Top-right: counter "1/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 14pt white 60%

STYLE: editorial lead magnet cover, premium yet accessible, Output text in {LANGUAGE}, correct spelling mandatory

LAYER PRIORITY:
1. Resource mockup
2. Resource name
3. Type label
4. Metadata
5. Swipe indicator
6. Brand/counter
```

### Slide 2 (Sumário Visual)

```
Create slide 2 of {TOTAL_SLIDES} for Template/Resource carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: warm paper cream #F8F4E9 with 3% grain and optional 4% fiber texture
- Top header (8%): "{RESOURCE_NAME}" in Inter Bold uppercase 18pt navy #1A1A2E with small file-type icon
- Below header: slide heading "O QUE TEM DENTRO" in Montserrat Bold 40pt navy
- Center block: vertical list of {BULLET_COUNT} items, each with:
  - filled green #10B981 checkbox on the left with white checkmark
  - bullet text "{BULLET_TEXT}" in Inter SemiBold 24pt navy
  - small hand-drawn editorial icon on the right indicating the topic
- Footer (10%): progress bar green showing 2/{TOTAL_SLIDES}, counter right, brand left

STYLE: editorial magazine table-of-contents page, flat warm colors, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Slide heading
2. Bullet list with checkboxes
3. Icons
4. Header + footer
```

### Slide 3-5 (Preview de Página)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Template/Resource carousel, PAGE PREVIEW slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: warm paper cream #F8F4E9 with 3% grain
- Top header identical to slide 2 with file-type icon
- Label "{PAGE_LABEL}" in green #10B981 Inter Bold uppercase 20pt letter-spacing +3
- Center: realistic mockup of the resource page "{PAGE_MOCKUP_DESCRIPTION}" — top-down view of a {RESOURCE_TYPE} page with sample fields filled out (e.g., checklist items, spreadsheet cells, planner entries), white page background with navy border 1px, soft shadow 6px offset 12px blur 18% opacity, slight 3-degree tilt, occupies 60% frame height
- Below mockup: caption "{PAGE_CAPTION}" in Inter Regular 20pt graphite #374151 max 3 lines
- Footer: progress bar green showing {SLIDE_NUMBER}/{TOTAL_SLIDES}, counter, brand

STYLE: editorial page-preview, mockup looks printable and real, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Page mockup with sample content
2. Page label
3. Caption
4. Header + footer
```

### Slide 6 (Para Quem É)

```
Create slide 6 of {TOTAL_SLIDES} for Template/Resource carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: warm paper cream #F8F4E9 with 3% grain
- Top header identical
- Slide heading "PARA QUEM É" in Montserrat Bold 40pt navy
- Two columns below heading:
  - Left column (48%): label "IDEAL SE" in green #10B981 Inter Bold uppercase 18pt, then 3 bullets of ideal user in Inter SemiBold 22pt navy with green checkbox icons
  - Right column (48%): label "NÃO É PRA" in coral #E94560 Inter Bold uppercase 18pt, then 3 bullets of non-ideal user in Inter SemiBold 22pt graphite #374151 with coral X icons
- Footer: progress bar, counter, brand

STYLE: editorial qualifying page, clear contrast between green/coral columns, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Slide heading
2. Two columns with check/X lists
3. Header + footer
```

### Slide 7 (CTA Opt-in)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for Template/Resource carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: deep navy #1A1A2E with 4% grain, bookend with slide 1
- Top area: envelope-with-download icon in mustard #F4A261 flat line art, 18% frame height
- Below icon: headline "{CTA_HEADLINE}" in white Montserrat Bold 48pt max 3 lines
- Below headline: subtext "{CTA_SUBTEXT}" in white Inter Regular 24pt 80% max 2 lines
- Center: rectangular mustard #F4A261 CTA button with navy bold text "{CTA_TEXT}", 50% width, 8px rounded corners
- Below CTA: social proof line "{SOCIAL_PROOF_LINE}" in white 75% Inter SemiBold 22pt
- Bottom: "100% gratuito — sem spam" fine copy in white 60% Inter Regular 18pt
- Top-right: "{TOTAL_SLIDES}/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 16pt white 70%

STYLE: clean opt-in finale, bookend with cover, high-contrast CTA, Output text in {LANGUAGE}

LAYER PRIORITY:
1. CTA button
2. CTA headline
3. Envelope icon
4. Social proof
5. Brand mark
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `RESOURCE_NAME` | sim | — | `"Protocolo Creatina 55+"` |
| `RESOURCE_TYPE` | sim | `"PDF"` | `"PDF"` / `"spreadsheet"` / `"planner"` |
| `RESOURCE_TYPE_LABEL` | sim | — | `"PDF GRATUITO"` / `"PLANILHA"` |
| `RESOURCE_METADATA` | sim | — | `"12 páginas — leitura de 8 min"` |
| `RESOURCE_MOCKUP_DESCRIPTION` | sim | — | `"PDF cover with navy hero, white title, editorial layout"` |
| `TOTAL_SLIDES` | sim | `"7"` | `"6"` / `"7"` / `"9"` |
| `SLIDE_NUMBER` | sim | — | `"4"` |
| `BULLET_COUNT` | sim | `"5"` | `"4"` / `"5"` / `"6"` |
| `BULLET_TEXT` | sim | — | `"Dose correta por idade e peso"` |
| `PAGE_LABEL` | sim | — | `"PÁGINA 3 — CALENDÁRIO"` |
| `PAGE_MOCKUP_DESCRIPTION` | sim | — | `"calendar grid with creatine dosing circles filled on 30 days"` |
| `PAGE_CAPTION` | sim | — | `"Calendário de 30 dias com check automático."` |
| `CTA_HEADLINE` | sim | — | `"BAIXE O PROTOCOLO COMPLETO"` |
| `CTA_SUBTEXT` | sim | — | `"Chega no seu email em 1 minuto."` |
| `CTA_TEXT` | sim | `"QUERO O PDF"` | `"BAIXAR AGORA"` |
| `SOCIAL_PROOF_LINE` | sim | — | `"+3.200 brasileiros 55+ já baixaram"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"util-direto"` | `"util-direto"` / `"editorial"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"premium"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (utilidade direta):**
```
O protocolo de creatina que a gente usa com nossos clientes 55+ — em PDF, 12 páginas, gratuito.

Dose, horário, calendário, checklist. Tá tudo aqui.

Desliza pra ver por dentro antes de baixar.
```

**Primary Text — Variação B (curiosidade):**
```
12 páginas que a gente nunca tinha tornado público.

Protocolo completo de creatina depois dos 55 — dose, horário, combinações, calendário imprimível.

Desliza. No final, o link pra baixar.
```

**Primary Text — Variação C (prova social):**
```
Já baixado por +3.200 pessoas em 2 meses.

O Protocolo Creatina 55+ da Douravita tá de volta, gratuito.

Veja por dentro nos próximos slides.
```

**Título do anúncio (headline):**
- A: `Protocolo creatina 55+ grátis`
- B: `PDF de 12 páginas`
- C: `Dose + calendário + checklist`

## Variações A/B do Formato

1. **V1 — Planilha Excel/Sheets:** trocar mockup PDF por abas de planilha (calculadora de dose, tracker). Puxa público mais técnico/engajado. Formato funciona melhor em Facebook Feed (audiência mais funcional).
2. **V2 — Planner Impresso:** estética "bullet journal" mais handdrawn, menos corporate. Funciona para público que valoriza ritual/analógico (55+). Custa menos credibilidade técnica.
3. **V3 — Preview em 1 Slide:** comprimir preview em slide único com 3 mockups lado-a-lado em perspectiva. Menos "save rate" mas mais cliques pra landing page (CTA aparece antes).

## Compliance (BR)

- **LGPD:** CTA leva a form de email → a landing precisa de consentimento explícito + política de privacidade. O anúncio pode mencionar "sem spam" mas não substitui o opt-in válido.
- **Meta Ads:** lead magnet não pode prometer cura/resultado garantido. "Protocolo" é ok; "cura definitiva" não. Manter linguagem educativa.
- **ANVISA (suplementos Douravita):** conteúdo educativo sobre creatina é OK se não prescrever dose específica como tratamento médico. Incluir disclaimer "consulte profissional" no PDF e no slide 6.

## Export Specs

- Formato: PNG (preferido) ou JPG 90%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo aspect ratio em todos os slides do set
- Nome do arquivo: `C65-{recurso-slug}-slide-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Seta "deslize" precisa
- Logo Douravita real
- QR code / short link no slide CTA
- Ícones oficiais de tipo de arquivo (Adobe PDF, Google Sheets)
- Selo "100% grátis" se existir versão gráfica oficial
- URL / short link de opt-in

## Erros Comuns

1. **Mostrar só a capa:** carrossel que só mostra capa + CTA perde o principal benefício do formato — o preview. Sempre incluir 2-4 páginas internas.
2. **Preview com texto ilegível:** mockup bonito mas o texto da página tá borrado/genérico não sustenta promessa de valor. Texto do mockup precisa ser lido e fazer sentido.
3. **Capa sem metadata (páginas/tempo):** leitor não sabe se é um e-book gigante ou checklist rápido. "12 páginas — 8 min" ancora expectativa.
