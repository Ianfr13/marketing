---
id: F521
template_version: 2.0
name: Swipe File / Template Gallery
category: Info Product
subcategory: Lead Magnet & Resource Library
industry: multi
ad_type: static
angles: [resource-offer, lead-magnet, curiosity, authority]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [lead-gen, newsletter-growth, list-building, community-building]
avoid_for: [premium-luxo, direct-sale-bofu, cold-bofu]
event_tags: []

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
    - { id: taboola_feed_thumbnail, reason: "Native — mosaico de templates parece UI de app, viola padrão editorial" }
    - { id: taboola_midarticle,     reason: "Native — grid denso não encaixa no fluxo de artigo" }
    - { id: yt_masthead,            reason: "16:9 — grid vertical perde hierarquia em wide" }
    - { id: gdn_mobile_banner,      reason: "320x50 — miniaturas ilegíveis" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: gdn_leaderboard,        reason: "728x90 — grid não renderiza em banner horizontal" }
    - { id: fb_right_column,        reason: "Low-res desktop — perde detalhe das thumbnails" }
---

# Swipe File / Template Gallery

Anúncio estático que exibe uma "prateleira visual" de templates, swipe files ou ativos prontos como lead magnet. Mosaico de 6 a 12 miniaturas sobre fundo neutro, CTA "Baixar grátis". Usar para captura de e-mail, crescimento de lista e aquecimento de tráfego frio com oferta de valor prático.

## Psicologia

- **Valor tangível visual:** o usuário vê o que vai receber antes de dar o e-mail — reduz fricção de lead gen em 30-50%.
- **Escassez de ativo pronto:** "X templates já prontos" apela ao viés do menor esforço (dar o trabalho feito > ensinar a fazer).

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white quase cinza (#F8F9FA) ou azul-noite premium (#1A1A2E)
- Texto primário sobre fundo claro: navy (#1A1A2E)
- Destaque/CTA: magenta elétrico (#E94560) ou amarelo mostarda (#FFC93C)
- Borda das miniaturas: cinza claro (#E5E7EB) 1px + drop shadow suave

**Tipografia:**
- Headline: Montserrat Bold 42pt, caixa alta
- Subheadline: Open Sans Regular 22pt
- Contador de templates ("27 TEMPLATES"): Anton ou Bebas Neue 56pt
- CTA: Montserrat Bold 24pt

**Iluminação das miniaturas:** as thumbnails são mock-ups 2D planos, sem luz real. Aplique drop shadow em cada card: ângulo 90°, blur 16px, preto 12% opacidade — para dar sensação de "stack" físico.

**Fundo:** solid-color com 3% noise/grain sutil. Se fundo escuro, adicionar gradiente radial suave do centro para as bordas.

**Mosaico:** grid 3x3 ou 4x3, miniaturas com rotação alternada (-3°, 0°, +3°) para sensação de "swipe file espalhado sobre a mesa".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 15%: headline centralizada + contador grande à direita ("27 TEMPLATES")
2. 15-75%: grid 3x3 ou 4x3 de miniaturas com leve rotação alternada
3. 75-90%: subheadline de benefício em 1 linha
4. 90-100%: CTA retangular full-width colorido

**9:16 (vertical — ig_stories, fb_stories, ig_reels_cover, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-25%): headline stack vertical + contador
- 25-75%: grid 2x4 vertical de miniaturas (8 cards), cada card 40% largura
- 75-88%: CTA
- 88-100%: micro-copy "Grátis, sem cadastro oculto"

**16:9:** NÃO SUPORTADO. Grid vertical quebra — usar F527 (Evergreen) ou um formato banner dedicado para wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean "Swipe File Gallery" lead-magnet ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: solid {BG_COLOR} with subtle 3% film grain texture, no banding
- Top 15%: centered headline "{HEADLINE}" in Montserrat Bold uppercase, dark navy #1A1A2E on light background or white on dark background, max 2 lines
- Top-right corner of the headline row: large numeric count "{TEMPLATE_COUNT}" in ultra-bold condensed sans (Anton/Bebas Neue style) in accent color #E94560, followed by small label "{TEMPLATE_LABEL}"
- Middle area (15% to 75% of the canvas): mosaic grid of {TEMPLATE_COUNT_VISUAL} mock template thumbnails arranged as a 4-column x 3-row matrix (or 3x3 if fewer), each thumbnail is a flat 2D mockup card with rounded 12px corners, soft drop shadow at 90 degrees 16px blur 12% black opacity
- Each thumbnail slightly rotated between -3 and +3 degrees for a casually-scattered "swipe file" feel
- Thumbnails depict diverse {TEMPLATE_CATEGORY} layouts: covers with headlines, charts, typographic posters, product cards — all in coherent brand palette
- Below grid (75-90%): subheadline "{SUBHEADLINE}" in Open Sans Regular, max 1 line
- Bottom 10%: full-width CTA button in accent color with white bold text "{CTA_TEXT}"

STYLE:
- Editorial design-library aesthetic, premium but approachable
- All text uses solid flat color with correct spelling mandatory
- Thumbnails are flat 2D mockups, not photographed objects
- High contrast, mobile-first legibility at thumbnail scroll size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline + template count
2. Thumbnail grid
3. CTA
4. Subheadline

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-25%): headline stacked over template count, centered
- Middle (25-75%): 2-column x 4-row vertical grid of 8 thumbnails, each card 40% of canvas width, alternating micro-rotation
- Lower (75-88%): CTA full-width button
- Bottom strip (88-100%): micro-copy line "{SUBHEADLINE}"

Everything else (palette, typography, lighting, thumbnail style) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Biblioteca Douravita de Receitas Proteicas"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/info/tech/food) |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"minimal"` / `"playful"` |
| `HEADLINE` | sim | — | `"27 RECEITAS\nCOM CREATINA"` |
| `SUBHEADLINE` | sim | — | `"Grátis. PDF + vídeos curtos."` |
| `TEMPLATE_COUNT` | sim | — | `"27"` |
| `TEMPLATE_COUNT_VISUAL` | sim | `"12"` | `"9"` / `"12"` (número de thumbnails renderizadas) |
| `TEMPLATE_LABEL` | sim | `"TEMPLATES"` | `"RECEITAS"` / `"SWIPES"` / `"MODELOS"` |
| `TEMPLATE_CATEGORY` | sim | — | `"recipe cards with protein values"` |
| `BG_COLOR` | sim | `"#F8F9FA"` | `"#F8F9FA"` / `"#1A1A2E"` |
| `CTA_TEXT` | sim | `"BAIXAR GRÁTIS"` | `"QUERO A LISTA"` |
| `TONE` | sim | `"helpful-expert"` | `"helpful-expert"` / `"playful"` / `"authoritative"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (foco em utilidade imediata):**
```
Creatina é ótima, mas tomar só no shake cansa.

Montei 27 receitas para variar — panqueca, iogurte, mingau, café da tarde proteico.
Todas com dose certa de creatina + proteína.

PDF grátis, sem cadastro oculto. Link no botão.
```

**Primary Text — Variação B (foco em autoridade):**
```
A nutricionista Dra. Larissa testou 27 formas de tomar creatina sem enjoar.

Transformei tudo em um PDF: receita, tempo de preparo, proteína por porção.

Download grátis abaixo.
```

**Primary Text — Variação C (foco em curiosidade):**
```
Tem uma receita aí que rende pra 3 dias e cabe na marmita.

Está entre as 27 que separei no PDF gratuito — você vê todas quando clica.
```

**Título do anúncio (headline):**
- A: `27 Receitas com Creatina`
- B: `PDF Grátis: Creatina na Cozinha`
- C: `Biblioteca de Receitas Proteicas`

## Variações A/B do Formato

1. **V1 — Dark Mode Premium:** fundo #1A1A2E, thumbnails com borda dourada #D4AF37, headline em branco. Percepção "biblioteca curada/exclusiva". Use com `TONE: authoritative`.
2. **V2 — Stack em Leque:** em vez de grid, 6 cards empilhados em leque (fan-out) no centro, cada um com rotação maior (-15° a +15°). Mais físico, menos digital. Melhor para audiência 45+ que associa "livros" com valor.
3. **V3 — Before/After Split:** metade esquerda = "sem receita" (jar de creatina solitário); metade direita = grid colorido de pratos prontos. Mais narrativo, CTR levemente menor mas CPL melhor.

## Compliance (BR)

- **CDC + Art. 37:** se a headline promete número de recursos ("27 RECEITAS"), o PDF entregue deve ter pelo menos esse número — caso contrário, propaganda enganosa.
- **Meta Ads:** lead magnet "grátis" é aceito, mas o form de captura não pode pedir dados sensíveis antes de entregar o valor prometido. LGPD exige consentimento explícito para e-mail marketing posterior.
- **Produto saúde (Douravita):** receitas envolvendo suplemento não podem prometer cura, emagrecimento ou ganho de massa específico. Manter linguagem "sabor e variedade".

## Export Specs

- Formato: PNG (miniaturas com texto ganham em PNG) ou JPG 90% se fundo simples
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F521-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar:
- QR code para download
- Logo da marca em rodapé
- URL curta do landing
- Selos regulatórios (ANVISA) na arte — adicionar via overlay
- Ícone seta no botão CTA
- Small print de LGPD ("ao baixar você concorda...")

## Erros Comuns

1. **Thumbnails ilegíveis:** cards menores que 200px de lado viram manchas. Limite a 12 thumbs max, mesmo que o PDF real tenha 27.
2. **Contador de templates diferente do entregue:** prometer 27 e entregar 12 destrói confiança — conferir antes de publicar.
3. **Headline genérica ("BAIXE GRÁTIS"):** sem o número específico, o ad perde o gatilho de valor tangível. Sempre incluir a contagem.
