---
id: F173
template_version: 2.0
name: Template Gallery Card
category: SaaS & Lead Gen
subcategory: Asset Library & Content Marketing
industry: tech
ad_type: static
angles: [atalho, ready-made, curiosidade, produtividade]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [lead-gen, trial-signup, content-discovery, top-funnel]
avoid_for: [bottom-funnel-retargeting, premium-luxo, hot-audience-hard-sell]
event_tags: [template-release, content-drop, seasonal-bundle]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — grid de thumbnails parece promo, não editorial" }
    - { id: taboola_feed_square,    reason: "Native — CTA de botão na imagem é reprovado" }
    - { id: taboola_midarticle,     reason: "Native — grid visual é ad-like demais" }
    - { id: yt_masthead,            reason: "Formato 16:9 — grid vertical 3x2 não adapta" }
    - { id: gdn_leaderboard,        reason: "728x90 — thumbnails ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para grid" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res — thumbnails perdem legibilidade" }
---

# Template Gallery Card

Anúncio estático que mostra uma grade de templates/ativos prontos — geralmente 6 a 9 thumbnails estilo "catálogo" — sugerindo biblioteca vasta pronta para usar. Usar para captar atenção de criadores, marketers, devs que buscam atalho: "entra e usa".

## Psicologia

- **Atalho cognitivo:** múltiplos itens visíveis = "tem pra tudo" — libera a audiência da pressão de criar do zero.
- **Efeito IKEA invertido:** mostrar o trabalho pronto desloca o esforço do usuário para "só personalizar", reduzindo resistência de adesão.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white (#F8F9FA) ou cinza ultra-claro (#F3F4F6)
- Chrome de grid (moldura de cards): branco puro (#FFFFFF) com sombra soft
- Acentos e chips de categoria: colorpop variado (#6366F1 roxo, #EC4899 rosa, #10B981 verde, #F59E0B âmbar)
- Headline: azul escuro (#1A1A2E)
- CTA: preto (#0A0A0A) ou accent brand

**Tipografia:**
- Headline: Inter Bold 40-52pt
- Chips/tags: Inter Medium 11pt caixa alta
- Nome de template dentro do thumb: Inter Semibold 14pt
- CTA: Inter Semibold 20pt caixa alta

**Iluminação dos thumbnails:** soft floating, drop shadow sob cada card: ângulo 90°, blur 16px, preto 8% opacidade. Sensação de "cards destacáveis do papel".

**Fundo:** solid off-white com 2% grain ou gradient radial muito sutil (do centro para as bordas). Evitar texturas complexas — o grid já é denso.

**Tratamento dos thumbs:** cada mini-thumbnail é uma preview legível de um template real (landing, post, email, dashboard). Usar cores e estilos distintos em cada thumb para gerar variedade visual.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Topo (0-18%): Headline em 2 linhas + chip categoria
2. Meio (18-75%): Grid 3x2 (6 thumbs) ou 3x3 (9 thumbs), com leve rotação -2° no conjunto para dar "dinamismo de gallery"
3. 75-85%: Contador ("+120 templates no acervo") em pill
4. 85-95%: CTA botão "EXPLORAR ACERVO"
5. 95-100%: Brand lockup

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 15-25%: Headline
- 25-85%: Grid 2x3 (2 colunas, 3 linhas — 6 thumbs maiores)
- 85-92%: Contador
- 92-100%: CTA pill full-width

**16:9:** NÃO SUPORTADO. Grid otimiza para vertical/quadrado. Em wide fica espalhado demais, thumbnails ficam microscópicos. Usar F175 ou formato single-hero para wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean Template Gallery Card ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, showcasing a library of {TEMPLATE_TYPE} templates.

COMPOSITION (grid-dominant layout):
- Background: off-white #F8F9FA with 2% film grain, soft radial gradient lighter at center
- Top (8-16%): headline "{HEADLINE}" in Inter Bold #1A1A2E, max 8 words, left-aligned with a small colored pill "{CATEGORY_CHIP}" next to it in {ACCENT_COLOR}
- Middle band (18-75%): 3x2 grid of 6 template thumbnails, each card is a white #FFFFFF rounded rectangle (20px radius) with soft floating drop shadow at 90 degrees, 16% opacity, 16px blur. Each thumbnail shows a distinct mini-preview:
  - Thumb 1: {THUMB_1_DESC}
  - Thumb 2: {THUMB_2_DESC}
  - Thumb 3: {THUMB_3_DESC}
  - Thumb 4: {THUMB_4_DESC}
  - Thumb 5: {THUMB_5_DESC}
  - Thumb 6: {THUMB_6_DESC}
- Entire grid slightly rotated -2 degrees as a unit for dynamic feel, but individual cards straight
- Each thumb has a tiny label in Inter Semibold 14pt below the preview area
- 76-84%: counter pill "{COUNTER_TEXT}" centered, solid {ACCENT_COLOR} fill, white bold text
- 86-94%: black pill CTA button "{CTA_TEXT}", white bold text
- 94-100%: brand wordmark discreetly at bottom

STYLE:
- Editorial gallery aesthetic — think Notion template store, Figma Community
- Each thumbnail must look like a real template preview, not a placeholder
- Use varied colors across thumbs to signal library breadth
- All typography with correct spelling mandatory
- Cards feel lifted off the page with subtle shadow
- Mobile-first legibility: headline readable at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Template thumbnail grid
3. Counter pill
4. CTA button
5. Brand wordmark

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical layout:
- Safe zones: avoid top 250px and bottom 250px
- 15-25%: Headline + category chip
- 25-85%: 2x3 grid (2 columns, 3 rows, 6 thumbs larger than horizontal version), same card style and -2° rotation as unit
- 85-92%: Counter pill full-width
- 92-100%: CTA button full-width

Keep palette, typography, shadows identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita Receitas"` |
| `PRODUCT_CATEGORY` | sim | — | `"content-library"` (SaaS / content-library / design-asset) |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"playful"` / `"premium"` |
| `TEMPLATE_TYPE` | sim | — | `"shakes e smoothies pós-treino"` |
| `HEADLINE` | sim | — | `"Receitas prontas com creatina"` |
| `CATEGORY_CHIP` | sim | — | `"NOVO"` / `"GRÁTIS"` |
| `THUMB_1_DESC` | sim | — | `"vitamin smoothie recipe card with banana illustration"` |
| `THUMB_2_DESC` | sim | — | `"pre-workout shake card with chocolate drop"` |
| `THUMB_3_DESC` | sim | — | `"post-workout recovery card with red berries"` |
| `THUMB_4_DESC` | sim | — | `"breakfast bowl card with oats"` |
| `THUMB_5_DESC` | sim | — | `"energy snack card with nuts"` |
| `THUMB_6_DESC` | sim | — | `"hydration card with lemon water"` |
| `COUNTER_TEXT` | sim | — | `"+30 receitas no acervo"` |
| `CTA_TEXT` | sim | `"EXPLORAR ACERVO"` | `"BAIXAR GRÁTIS"` |
| `ACCENT_COLOR` | não | `"#6366F1"` | `"#EC4899"` / `"#10B981"` |
| `TONE` | sim | `"inviting"` | `"inviting"` / `"playful"` / `"confident"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (praticidade):**
```
Tem gente que não toma creatina porque acha chato o sabor. A gente resolveu isso com 30 receitas prontas.

Shake de banana, café pré-treino, overnight oats, suco cítrico pós-treino. Tem pra todo jeito.

Baixa o acervo grátis — é PDF, fica no celular.
```

**Primary Text — Variação B (autoridade soft):**
```
A nutricionista da Douravita montou 30 formas de você tomar creatina sem enjoar.

Cada receita tem a dose certa (5g) e ingredientes que você já tem em casa.

PDF grátis, chega no seu email em 1 minuto.
```

**Primary Text — Variação C (curiosidade):**
```
Você sabia que dá pra pôr creatina no café?

No suco de uva? No bowl de aveia? Na água de coco?

A gente testou tudo e montou um caderno com as 30 combinações que mais funcionam. Link pra pegar.
```

**Título do anúncio (headline):**
- A: `30 receitas com creatina`
- B: `Acervo grátis pra baixar`
- C: `Jeitos de tomar creatina`

## Variações A/B do Formato

1. **V1 — Dark Gallery:** fundo #111827, cards com borda luminosa sutil. Estética premium "design system dark". Use para SaaS B2B sério.
2. **V2 — Tilted Stack:** em vez de grid plano, thumbnails levemente sobrepostos e rotacionados em stack diagonal. Mais editorial, menos "loja de apps". CTR às vezes maior.
3. **V3 — Mix Grid + Hero:** um thumbnail ocupando 50% à esquerda (hero template) + 4 thumbs menores à direita. Usar quando 1 template é a estrela real.

## Compliance (BR)

- **CDC Art. 37:** se anunciar "30 templates" e o acervo tiver 25, é propaganda enganosa. Conferir contador antes de subir.
- **Meta Ads:** se for lead magnet (baixar PDF), registrar consentimento de email conforme LGPD — linkar na landing.
- **Saúde (Douravita):** receitas não podem prometer efeito terapêutico ("cura dor"). Posicionar como "ideias de consumo" ou "sugestões de uso".

## Export Specs

- Formato: PNG (crisp para texto dentro de thumbs) preferível; JPG 90% se arquivo ficar pesado (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F173-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo da marca em rodapé (alta-fidelidade)
- QR code
- Termos legais ("*receitas sugestivas, consulte nutricionista")
- URL / short link
- Selos ANVISA / ABNT
- Ícones exatos de categoria (pill icons) — modelo aproxima mas pixel-art fica torta

## Erros Comuns

1. **Thumbs iguais:** se os 6 thumbnails parecem variações da mesma coisa, o efeito "biblioteca vasta" desaparece. Forçar variedade de cor e layout.
2. **Headline sobre o grid:** tentar colocar headline grande dentro do grid rouba espaço dos thumbs. Manter headline ACIMA do grid.
3. **Contador inflado:** anunciar "+1000 templates" quando o acervo tem 40 queima confiança no clique seguinte. Ser honesto acima de impressionar.
