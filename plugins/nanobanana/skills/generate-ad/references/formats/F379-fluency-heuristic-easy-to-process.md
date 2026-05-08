---
id: F379
template_version: 2.0
name: Fluency Heuristic / Easy to Process
category: Psychology, Viral & Trends
subcategory: Cognitive Bias / Processing Fluency
industry: multi
ad_type: static
angles:
- clareza
- simplicidade
- confianca
- conversao
funnel_stages:
- tofu
- mofu
- bofu
audience_temp:
- cold
- warm
- hot
complexity: 1
text_heavy: false
generation_steps: 1
best_for:
- conversao-direta
- cold-audience
- 55-plus-clarity
- brand-awareness
avoid_for:
- nicho-tecnico-complexo
- storytelling-longo
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: horizontal
    recommended: true
  '4:5':
    pixels: 1080x1350
    layout: horizontal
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
  - id: fb_right_column
    name: Facebook Right Column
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
  - id: gdn_medium_rectangle
    name: GDN Medium Rectangle
    aspect: '1:1'
    pixels: 300x250
  - id: gdn_large_rectangle
    name: GDN Large Rectangle
    aspect: '1:1'
    pixels: 336x280
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: gdn_mobile_banner
    reason: 320x50 — ainda assim estreito demais para claim principal
  - id: gdn_leaderboard
    reason: 728x90 — proporção quebra o layout centralizado
template_color_defaults:
  BG_PRIMARY: '#F8F7F2'
  TEXT_PRIMARY: '#0F172A'
  CTA_BG: '#2563EB'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, soft diffuse studio
  lighting from above, minimal specular highlights, soft drop shadow beneath at 90
  degrees with 15% opacity and wide blur, product straight on and centered
template_text_defaults:
  BACKGROUND_COLOR: '#F8F8F4'
  BRAND_NAME: Douravita
  CTA_COLOR: '#1E3A8A'
  SUBHEAD: Três passos. Sem complicação. Só ômega-3 puro.
  TEXT_PRIMARY: '#0A0A0A'
---

# Fluency Heuristic / Easy to Process

Anúncio estático com design extremamente simples: uma ideia, uma imagem, uma frase, um botão. A premissa é que quanto mais fácil é processar a mensagem, mais verdadeira e confiável ela parece. Usar para cold audience, público 55+, mensagens fundacionais de marca e propostas de valor diretas.

## Psicologia

- **Heurística da fluência:** quando algo é fácil de processar (fonte legível, contraste alto, pouca informação), o cérebro interpreta como familiar, verdadeiro e seguro (Alter & Oppenheimer 2009).
- **Cognitive ease reduz fricção:** menos elementos = menos decisões = menos atrito para o CTA.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white cremoso (#F8F7F2) ou azul calmo (#E0F2FE)
- Texto principal: azul profundo (#0F172A) ou preto antracite (#111111)
- Acento/CTA: azul vivo (#2563EB) ou verde confiança (#10B981)
- Destaque secundário: amarelo suave (#FEF3C7) em fundo raro

**Tipografia:**
- Headline: sans-serif geométrica alta legibilidade (Inter Bold, DM Sans Bold, Poppins SemiBold), 48-64pt
- Subhead: Inter Regular, 24-28pt
- CTA: Inter SemiBold, 22pt
- Max 3 níveis tipográficos (mais que isso quebra fluência)

**Iluminação do produto:** key light soft, difusa, vinda do topo (flat lay ou frontal), sem sombras dramáticas. Specular suave. Drop shadow soft: ângulo 90°, blur 40px, preto 15% opacidade.

**Fundo:** cor sólida completamente limpa, sem texturas, sem gradientes complexos, sem noise — 100% flat para máxima fluência visual.

**Saturação:** baixa a média — cores suaves que não competem pela atenção.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Centralização absoluta: produto + frase únicos no eixo Y da imagem
2. Headline single line centro-cima (máx 6 palavras)
3. Produto hero no centro geométrico (30% da largura)
4. Subhead de apoio (1 linha, opcional) abaixo do produto
5. CTA pill-button base (40% da largura, ancorada à linha de 15% do rodapé)
6. Logo mini no rodapé inferior direito

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: top 250px / bottom 250px
- Top (15-25%): Headline centralizada
- Meio (25-60%): Produto hero grande, centralizado
- 60-75%: Subhead curta
- 75-88%: CTA pill button
- Resto: respiração negativa

**16:9 (suportado — Taboola feed, gdn_billboard):**
- Lado esquerdo 40%: produto hero
- Lado direito 60%: headline + subhead + CTA empilhados
- Muita respiração ao redor dos elementos

## Prompt Template Nano Banana Pro

### Base (aspect 1:1, 4:5, 16:9)

```nano-banana-template
Create an ultra-minimalist, easy-to-process ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION:
- Background: flat solid color {BACKGROUND_COLOR} (default {BG_PRIMARY}), zero texture, zero gradient, zero noise, pure flat surface
- Center (30% width): {HERO_SCENE}
- Upper area (25% from top): headline "{HEADLINE}" in large bold {TEXT_PRIMARY}, Inter Bold or DM Sans Bold style, single line centered, max 6 words, ample whitespace around it, solid flat color
- Below product: subhead "{SUBHEAD}" in medium-weight dark gray, Inter Regular, single short line, centered, 40% of headline size
- Bottom area (15% from bottom): pill-shaped CTA button in {CTA_COLOR} (default {CTA_BG}) with bold white text "{CTA_TEXT}", centered, 40% of image width, clean typography only
- Tiny minimalist brand name "{BRAND_NAME}" in light gray at bottom-right corner, 10% of image width

STYLE:
- Extreme minimalism, maximum whitespace, one idea per square inch
- All text elements use solid flat colors with correct spelling mandatory
- Only three visual elements total: product, headline, CTA — nothing else competes
- Typography hierarchy uses max 3 size levels (headline largest, subhead medium, CTA small)
- Premium editorial design, think Apple or Muji aesthetic
- Feels calm, trustworthy, easy to read at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Product hero
3. CTA
4. Subhead
5. Brand name (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-25%): headline "{HEADLINE}" centered, large bold dark navy
- Middle (25-60%): product hero enlarged, centered, same soft lighting
- 60-75%: subhead "{SUBHEAD}" centered
- 75-88%: pill-shaped CTA button centered, full-width-minus-margins
- Bottom: brand name tiny, centered

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"premium"` |
| `HEADLINE` | sim | — | `"Força que você sente em 30 dias"` |
| `SUBHEAD` | não | — | `"Creatina pura. Sem enchimento."` |
| `TONE` | sim | `"calm"` | `"calm"` / `"confident"` / `"friendly"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `BACKGROUND_COLOR` | não | `"#F8F7F2"` | `"#E0F2FE"` (calm blue) |
| `CTA_COLOR` | não | `"#2563EB"` | `"#10B981"` (confiança verde) |
| `CTA_TEXT` | não | `"EXPERIMENTAR"` | `"COMEÇAR"` / `"SAIBA MAIS"` |
| `BRAND_NAME` | sim | `"DOURAVITA"` | `"DOURAVITA"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (simplicidade direta):**
```
Um por dia. 12 vitaminas. 8 minerais.

Sem complicação. Sem mistura de 7 potes diferentes.

Você toma uma cápsula no café da manhã e pronto.

Desenhado para brasileiros 55+ que querem cuidar da saúde sem virar químico amador.
```

**Primary Text — Variação B (alívio de fricção):**
```
A gente sabe que você já cansou de comprar 5 vidros diferentes toda semana.

O Multivitamínico Douravita junta o que o corpo 55+ precisa em UMA cápsula por dia.

Simples de tomar. Fácil de lembrar. Feito pra durar.
```

**Primary Text — Variação C (confiança calma):**
```
Saúde não precisa ser complicada.

Um multivitamínico honesto, formulado pra brasileiros a partir dos 55. Sem promessa mágica, sem rótulo agressivo.

Só o essencial, todo dia.
```

**Título do anúncio (headline):**
- A: `Um por dia. Simples assim`
- B: `12 vitaminas em 1 cápsula`
- C: `Saúde descomplicada pra quem tem 55+`

## Variações A/B do Formato

1. **V1 — Palette Azul Calmo:** troque fundo cremoso por azul suave #E0F2FE + texto marinho #0F172A. Percebido como "medicinal-friendly" — ideal para saúde.
2. **V2 — Centralização Tipográfica Pura:** remova o produto visual. Apenas headline + CTA no centro absoluto com muito respiro. Extremo fluency — máximo quando cold audience.
3. **V3 — Split Horizontal (16:9):** esquerda produto, direita texto. Usar para Taboola e display 16:9, mantém a clareza em wide.

## Compliance (BR)

- **CDC:** claims curtos são mais fáceis de auditar — evitar superlativos ("o melhor") sem substanciação.
- **Meta Ads:** formato aprovado praticamente sempre (baixa agressividade visual). Texto em imagem fica fácilmente abaixo do limite de 20%.
- **Produto saúde (Douravita):** mesmo com copy leve, não prometer cura, emagrecimento ou efeito terapêutico específico. Preferir claims de categoria ("apoio nutricional") a efeito.

## Export Specs

- Formato: PNG (preferido — fundos sólidos ficam ruins em JPG)
- Color space: sRGB
- Peso máx: 500 KB (design simples comprime bem)
- DPI: 72
- Nome do arquivo: `F379-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Ícone/seta dentro do botão CTA (modelo tende a distorcer)
- QR code
- Logo real da marca (se o rendering soltar versão imprecisa)
- Termos legais minúsculos
- URL / short link
- Selos ANVISA / ABNT

## Erros Comuns

1. **Encher o espaço:** tentação de adicionar "só mais uma informação" quebra totalmente a fluência — se tem mais de 3 blocos de texto, não é mais este formato.
2. **Fonte decorativa:** serif ornada ou script destrói a fluência. Usar apenas sans-serif geométrica de alta legibilidade.
3. **Contraste baixo:** pastel sobre pastel parece "suave" mas mata a leitura em mobile — garantir contraste 7:1 mínimo no texto principal.
