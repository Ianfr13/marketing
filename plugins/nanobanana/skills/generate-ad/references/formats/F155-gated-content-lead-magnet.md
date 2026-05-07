---
id: F155
template_version: 2.0
name: Gated Content Lead Magnet
category: Lead Generation
subcategory: Content Upgrade
industry: multi
ad_type: static
angles:
- lead-gen
- valor-gratis
- educacao
- autoridade
- download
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
- lista-email
- autoridade
- topo-funil-educativo
avoid_for:
- bofu-urgencia
- compra-impulso
- audiencia-ja-convertida
event_tags:
- content-launch
- quarterly-report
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
  - id: taboola_feed_square
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_midarticle
    name: Taboola Midarticle
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: yt_masthead
    reason: 16:9 achata mockup do ebook/guia
  - id: gdn_leaderboard
    reason: 728x90 — sem espaco para mockup + promessa
  - id: gdn_mobile_banner
    reason: 320x50 — impossivel
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — mockup do ebook fica borrao
template_color_defaults:
  BG_PRIMARY: '#F8FAFC'
  BG_SECONDARY: '#EFF6FF'
  TEXT_PRIMARY: '#1E3A8A'
  BADGE_BG: '#FBBF24'
  BADGE_TEXT: '#000000'
  TEXT_MUTED: '#10B981'
  CTA_BG: '#000000'
  TEXT_MUTED_2: '#6B7280'
  CTA_TEXT: '#FFFFFF'
---

# Gated Content Lead Magnet

Anuncio estatico que oferece um conteudo educativo gratuito (ebook, guia PDF, checklist, planilha, mini-curso) em troca de um email. Mostra mockup do material + promessa + beneficios + CTA "baixar". Usar para topo/meio de funil quando a venda direta ainda e prematura e autoridade precisa ser construida.

## Psicologia

- **Reciprocidade:** receber algo de valor de graca cria divida psicologica — o usuario tende a retribuir com engajamento e eventualmente compra.
- **Valor percebido tangivel:** mockup realista do ebook/guia transforma arquivo digital em objeto concreto — "tenho em maos" e mais desejavel que "recebi um link".

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente suave (#F8FAFC → #EFF6FF) ou cor de brand escurecida
- Mockup do material: cor real da capa (preferir cores contrastantes)
- Tipografia do titulo do ebook: grande, bold, impactante
- Headings: azul dark (#1E3A8A) ou preto
- Badge "GRATIS": amarelo (#FBBF24) ou verde (#10B981)
- Checks de beneficios: verde (#10B981) ou azul (#3B82F6)
- CTA: preto (#000000) ou azul escuro com texto branco

**Tipografia:**
- Headline: Montserrat Bold 38pt caixa alta
- Titulo do ebook (na capa do mockup): Playfair Display Bold ou Montserrat Black 48pt
- Beneficios: Inter Medium 20pt
- CTA: Montserrat Bold 22pt
- Subcopy: Inter Regular 16pt

**Iluminacao do mockup:** mockup 3D com sombra lateral (angulo 135°, blur 25px, opacidade 25%) — simula pagina flutuante. Luz suave frontal, sem specular forte.

**Fundo:** gradiente com 3% noise. Elementos decorativos opcionais: texturas sutis, circulos desfocados 15% opacidade.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline topo (max 8 palavras): "{HEADLINE_LEAD_MAGNET}"
2. Mockup 3D do material esquerda-centro (40% largura) — capa do ebook/guia inclinada 12° no eixo Y
3. A direita do mockup:
   - Label "{ASSET_TYPE} GRATIS" em badge amarelo top
   - Subheadline descrevendo o que esta dentro (max 15 palavras)
   - 3-4 beneficios em checks: "O que voce vai aprender/receber"
4. CTA retangular base: "{CTA_TEXT}" (ex: "BAIXAR AGORA")
5. Microcopy rodape: "{NO_SPAM_COPY}"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: Headline
- 12-50%: Mockup do ebook centralizado e ampliado
- 50-85%: Lista de beneficios + badge "GRATIS"
- 85-95%: CTA full-width + microcopy

**16:9:** NAO SUPORTADO. Mockup vertical de ebook perde forca em wide. Para wide, usar F156 (Lead Magnet Banner).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-conversion Lead Magnet Card ad in {ASPECT_RATIO} aspect ratio offering "{ASSET_TITLE}" as a free {ASSET_TYPE}.

COMPOSITION (horizontal layout):
- Background: soft gradient from {BG_PRIMARY} to {BG_SECONDARY} with 3% grain, optional blurred decorative shapes at 15% opacity
- Top 12%: Headline "{HEADLINE_LEAD_MAGNET}" in Montserrat Bold uppercase {TEXT_PRIMARY}, max 8 words across 1-2 lines
- Left 40%: photorealistic 3D mockup of {ASSET_MOCKUP_VISUAL} (ebook cover, PDF guide, checklist mockup, or notebook-style page), tilted 12 degrees on Y-axis for dynamism, soft lateral drop shadow at 135 degrees 25% opacity 25px blur, mockup cover shows title "{ASSET_TITLE}" in Playfair Display Bold or Montserrat Black 48pt equivalent scale
- Right 55%: top {BADGE_BG} pill badge with {BADGE_TEXT} bold text "{ASSET_TYPE} GRATIS" (e.g., "EBOOK GRATIS", "GUIA GRATIS", "CHECKLIST GRATIS")
- Below badge: subheadline "{ASSET_SUBHEAD}" in Inter SemiBold 22pt dark navy, max 15 words
- Below subheadline: 3 to 4 benefit rows each with {TEXT_MUTED} checkmark icon and benefit text "{BENEFIT_N}" in Inter Medium 20pt dark gray, left-aligned
- Bottom 10%: rectangular CTA button in {CTA_BG} with white bold text "{CTA_TEXT}", full width minus padding
- Microcopy below CTA: "{NO_SPAM_COPY}" in Inter Regular 14pt {TEXT_MUTED_2}, centered

STYLE:
- Clean content-marketing aesthetic, educational and trustworthy
- Photorealistic 3D mockup is the visual hero
- Flat UI for text blocks and CTA
- High legibility at thumbnail scale, all text with correct spelling mandatory
- Mobile-first contrast
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Ebook/asset mockup with title visible
2. "GRATIS" badge
3. CTA button
4. Subheadline
5. Benefits list
6. Headline
7. No-spam disclaimer

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 12%: Headline centered
- 12-50%: mockup centered and enlarged, still tilted 12 degrees, shadow maintained
- 50-85%: "GRATIS" badge + subheadline + 3 benefits stacked vertically
- 85-95%: full-width CTA + microcopy

Everything else (style, palette, mockup lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `ASSET_TITLE` | sim | — | `"GUIA DA CREATINA 55+"` |
| `ASSET_TYPE` | sim | — | `"EBOOK"` / `"GUIA"` / `"CHECKLIST"` / `"PLANILHA"` |
| `ASSET_MOCKUP_VISUAL` | sim | — | `"hardcover ebook with deep blue cover and gold typography, slightly tilted"` |
| `HEADLINE_LEAD_MAGNET` | sim | — | `"O QUE A GENTE APRENDEU EM 10 ANOS DE SUPLEMENTACAO"` |
| `ASSET_SUBHEAD` | sim | — | `"40 paginas com protocolos de dosagem por perfil, timing e combinacoes seguras."` |
| `BENEFIT_1` | sim | — | `"Dose certa por idade e objetivo"` |
| `BENEFIT_2` | sim | — | `"Combinacoes que potencializam resultado"` |
| `BENEFIT_3` | sim | — | `"Erros comuns que anulam o efeito"` |
| `BENEFIT_4` | nao | — | `"Tabela de timing (antes/depois do treino)"` |
| `CTA_TEXT` | sim | `"BAIXAR GRATIS"` | `"QUERO O GUIA"` |
| `NO_SPAM_COPY` | sim | `"Sem spam. Descadastre a qualquer momento."` | `"Seu email seguro. Nao repassamos."` |
| `TONE` | sim | `"educational-warm"` | `"educational-warm"` / `"authoritative"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"premium"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (educativa):**
```
Apos os 55, a resposta do corpo a creatina muda. Dose, timing e combinacao precisam ser ajustados.

Escrevemos o guia que a gente gostaria de ter lido quando comecou: 40 paginas, sem papo furado, com tabela de dose por perfil.

Gratis. Link na bio.
```

**Primary Text — Variação B (autoridade):**
```
10 anos cuidando da suplementacao de 55+. Tudo que aprendemos virou guia PDF.

Dose certa por idade, combinacoes que potencializam, erros que anulam resultado. 40 paginas, sem enrolacao.

Gratis. Baixa ai e le com calma.
```

**Primary Text — Variação C (direta):**
```
Guia gratis: Creatina depois dos 55.

Dose, timing, combinacoes, erros. Tudo em 40 paginas.

Baixa agora — link na bio. Sem spam.
```

**Título do anuncio (headline):**
- A: `Guia gratis da creatina 55+`
- B: `40 paginas sobre dose certa`
- C: `Tudo sobre creatina depois dos 55`

## Variações A/B do Formato

1. **V1 — Flat 2D Cover:** em vez de mockup 3D tilted, usar capa 2D chapada grande (70% do frame). Estilo moderno editorial, funciona bem em feed minimalista.
2. **V2 — Multi-Asset Bundle:** mostrar 3 mockups empilhados (ebook + checklist + planilha) — percepcao de volume. CTA "BAIXAR KIT COMPLETO".
3. **V3 — Preview Pagina Aberta:** mockup mostra pagina interna aberta com trecho legivel — "trailer" do conteudo, aumenta curiosidade.

## Compliance (BR)

- **LGPD:** coleta de email exige consentimento explicito + politica de privacidade linkada. "Sem spam" no criativo e obrigatorio como transparencia.
- **Meta Ads:** lead magnets tem aprovacao alta. Evitar promessa de "SEGREDO" ou "EXCLUSIVO" — dispara politica de "exaggerated claims".
- **Produto saude (Douravita):** ebook nao pode prescrever tratamento. Linguagem educativa e indicativa, sempre com disclaimer "consulte profissional de saude" no conteudo.

## Export Specs

- Formato: PNG (preferido, mockup com detalhes nitidos) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso max: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F155-{asset-slug}-leadmagnet-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo nao deve tentar gerar estes elementos — adicionar em overlay via Figma:
- Seta/icone do botao CTA
- Logo da marca na capa do ebook (vetorizado)
- Link para politica de privacidade em footer
- URL / short link
- QR code
- Selo de "N paginas" se quiser reforcar

## Erros Comuns

1. **Mockup mal feito:** ebook 3D torto ou distorcido parece amador — destroi autoridade. Se nao tem mockup profissional, usar flat 2D bem diagramado.
2. **Promessa generica:** "ebook sobre creatina" nao converte. Precisa ser especifico ("creatina pra quem passa dos 55", "dose certa por perfil").
3. **CTA sem "gratis":** esquecer de sinalizar gratuidade baixa CTR em 40%+. Palavra "GRATIS" ou "FREE" em CTA ou badge e obrigatoria.
