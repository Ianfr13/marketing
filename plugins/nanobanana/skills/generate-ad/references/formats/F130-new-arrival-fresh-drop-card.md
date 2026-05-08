---
id: F130
template_version: 2.0
name: New Arrival / Fresh Drop Card
category: E-Commerce & DTC
subcategory: Launch & Newness
industry: multi
ad_type: static
angles:
- novidade
- launch
- exclusividade
- fomo
- curiosity
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
- hot
complexity: 2
text_heavy: false
generation_steps: 1
best_for:
- brand-awareness
- launch
- retargeting-existing-customers
- early-adopter
avoid_for:
- b2b-enterprise
- commodity-product
- cold-audience-unknown-brand
event_tags:
- launch
- new-drop
- seasonal
- collection-debut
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
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — selo NOVIDADE agressivo não se enquadra em editorial
  - id: taboola_feed_square
    reason: Native — tom de lançamento parece promocional
  - id: taboola_midarticle
    reason: Native — hierarquia de drop fora do contexto editorial
  - id: yt_masthead
    reason: 16:9 — composição vertical do drop card não traduz para wide
  - id: gdn_leaderboard
    reason: 728x90 — selo e produto ilegíveis
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para hierarquia de novo lançamento
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop — selo NOVO perde impacto
template_color_defaults:
  BG_PRIMARY: '#0A0A0A'
  BG_SECONDARY: '#2E1065'
  BADGE_BG: '#FACC15'
  BADGE_TEXT: '#000000'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, editorial lighting
  with hard key light from top at 30 degrees creating strong silhouette, subtle rim
  light on the opposite side, vivid specular highlights on packaging, premium drop
  shadow beneath at 45 degrees 50% opacity 30px blur for drama
---

# New Arrival / Fresh Drop Card

Anúncio estático que anuncia lançamento de produto novo com hierarquia visual clara: selo "NOVO" ou "JUST DROPPED" em destaque, produto hero com luz dramática/editorial, headline curta e data ou contador ("Lançamento hoje"). Funciona para primeira exposição em cold audience e para aquecer base existente antes do drop.

## Psicologia

- **Novidade aciona dopamina:** o cérebro responde a estímulos novos com surto de atenção — "NOVO" é uma das palavras mais clicadas em ads.
- **Exclusividade temporal:** ser dos primeiros a ter gera sensação de pertencimento ao círculo interno da marca (early adopter bias).

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente dramático (preto #0A0A0A → roxo profundo #2E1065) ou fundo chapado claro (creme #FAF3E8) com um único acento cromático vivo
- Selo "NOVO": amarelo impacto (#FACC15) ou neon (#10FFCB) sobre fundo preto, OU vermelho vivo (#EF4444) com texto branco
- Texto destaque: branco (#FFFFFF) sobre dark / preto sobre claro
- Acentos: dourado metálico (#D4AF37) para tom premium ou neon para tom hype
- CTA: preto sólido com texto branco, ou branco com texto preto

**Tipografia:**
- Selo "NOVO" / "JUST DROPPED": Montserrat Black condensado caixa alta, 36-48pt
- Nome do produto (headline): Playfair Display Bold ou Montserrat Bold, 40-56pt
- Sub-texto ("Disponível agora" / "Lançamento hoje"): Inter Medium, 18-22pt
- Data/timestamp: Inter Regular
- CTA: Montserrat Bold caixa alta, 22pt

**Iluminação do produto:** key light editorial/dramática a 30° do topo, luz **hard** para definir silhueta, rim light sutil para destacar contornos. Specular highlight forte no produto. Drop shadow: ângulo 45°, blur 30px, preto 50% opacidade — mais dramática que o padrão.

**Fundo:** gradiente com **5% noise** ou pano de fundo liso com vignette. Pode incluir leve halo/glow cromático atrás do produto (especialmente em versão dark) para reforçar o momento "spotlight".

**Saturação:** produto em tom natural com +10% clareza; fundo e selo em alta saturação para destacar a novidade.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Selo "NOVO" ou "JUST DROPPED" top-left, inclinado -8°, em destaque com cor vibrante
2. Produto hero centralizado-direita (ocupando 45-50% da largura), em iluminação editorial dramática
3. Glow/halo atrás do produto (circular radial) em cor complementar
4. Nome do produto (headline) top-right ou center-bottom, em serifada ou Montserrat Bold
5. Sub-texto: "Disponível agora" ou "Lançamento: 15 Maio"
6. CTA retangular na base: "CONHECER PRIMEIRO"
7. Data/timestamp opcional no canto inferior

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-15%: Selo "NOVO" centralizado ou no canto
- 15-30%: Nome do produto em bold
- 30-75%: Produto hero centralizado e gigante, com halo/glow atrás
- 75-85%: Sub-texto ("Disponível agora")
- 85-92%: CTA full-width
- 92-100%: Data/timestamp (ok perder)

**16:9:** NÃO SUPORTADO. Formato de "drop" depende de composição vertical que dê drama ao produto. Layout wide achata o impacto do lançamento. Usar anúncios de vídeo ou formato F131 (Best Seller) para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium New Arrival Drop Card ad in {ASPECT_RATIO} aspect ratio for the new {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: dramatic vertical gradient from {BG_PRIMARY} at top to {BG_SECONDARY} at bottom, with 5% film grain, soft radial halo glow behind the product in accent color ({ACCENT_COLOR})
- Top-left corner: prominent badge "{DROP_LABEL}" (e.g., "NOVO", "JUST DROPPED", "LANÇAMENTO") in Montserrat Black condensed uppercase, colored background ({BADGE_COLOR}, default {BADGE_BG}) with {BADGE_TEXT} text, rotated -8 degrees, tangible card-like appearance with subtle shadow
- Center-right (45-50% width): {HERO_SCENE}
- Upper-right or lower-center: product name headline "{PRODUCT_NAME}" in Playfair Display Bold serif or Montserrat Bold (choose by {STYLE_VARIANT}), large, white text with refined letter-spacing, 1-2 lines maximum
- Just below product name: supporting text "{SUB_TEXT}" in Inter Medium light gray or white at 70% opacity
- Bottom center: solid black (or transparent with border) rectangular CTA button with white uppercase bold text "{CTA_TEXT}", clean typography only
- Optional bottom-right corner: timestamp or date "{LAUNCH_DATE}" in small Inter Regular white text

STYLE:
- Premium editorial drop aesthetic, like a luxury or sneaker brand launch
- High contrast, dramatic lighting, single product hero moment
- All typography uses solid flat colors with correct spelling mandatory
- Only the hero product has photographic lighting — badge and UI elements stay flat
- The product must feel spotlighted, almost sculptural
- Scroll-stopping: readable at Instagram thumbnail size (~200px tall)
- Clear visual hierarchy: badge → product hero → product name → CTA
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero with halo
2. New/Drop badge
3. Product name headline
4. CTA
5. Sub-text
6. Timestamp (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-15%): "NOVO" badge centered, bold colored background
- Upper (15-30%): Product name "{PRODUCT_NAME}" in large bold typography, white
- Middle (30-75%): Product hero centered and enlarged with strong radial halo glow behind
- Middle-lower (75-85%): Sub-text "{SUB_TEXT}" centered below product
- Lower (85-92%): CTA full-width solid black with white bold text
- Bottom (92-100%): Launch date or timestamp small

Everything else (style, lighting, palette, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita Advanced"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"sleek matte-black jar with gold and purple label reading DOURAVITA ADVANCED, new premium creatina formulation, 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium-drop"` (premium-drop/minimalist-drop/hype) |
| `STYLE_VARIANT` | sim | `"serif"` | `"serif"` (Playfair) / `"sans"` (Montserrat) |
| `DROP_LABEL` | sim | `"NOVO"` | `"NOVO"` / `"JUST DROPPED"` / `"LANÇAMENTO"` |
| `BADGE_COLOR` | sim | `"#FACC15"` | `"#FACC15"` (amarelo) / `"#EF4444"` (vermelho) / `"#10FFCB"` (neon) |
| `ACCENT_COLOR` | sim | `"#FACC15"` | cor do halo atrás do produto |
| `SUB_TEXT` | sim | — | `"Disponível agora no site"` |
| `CTA_TEXT` | não | `"CONHECER PRIMEIRO"` | `"VER LANÇAMENTO"` / `"GARANTIR"` |
| `LAUNCH_DATE` | não | `"Lançamento hoje"` | `"15 Maio 2025"` / `"Ao vivo agora"` |
| `TONE` | sim | `"premium-hype"` | `"premium-hype"` / `"editorial"` / `"minimalist"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (hype drop):**
```
Chegou. 🖤✨

Creatina Douravita Advanced — nova formulação com matriz de absorção 2.0, sabor neutro reformulado e embalagem premium.

Estoque do primeiro lote é limitado. Quem tá na nossa base recebe acesso primeiro.

Link do drop no perfil.
```

**Primary Text — Variação B (exclusividade):**
```
6 meses de desenvolvimento. 3 lotes de teste. 127 reviews internos.

Hoje lançamos a Creatina Douravita Advanced — nosso produto mais avançado desde a fundação da marca.

Early access pra clientes: disponível agora.
```

**Primary Text — Variação C (direto):**
```
Novo produto. Disponível agora.

Creatina Douravita Advanced — conheça.
```

**Título do anúncio (headline):**
- A: `Novo: Creatina Advanced`
- B: `Acabou de chegar`
- C: `Lançamento Douravita 2025`

## Variações A/B do Formato

1. **V1 — Fundo Creme + Dourado:** substitua fundo preto por creme #FAF3E8 com selo dourado e tipografia serifada. Percebido como "luxo editorial" — use para produtos premium/beleza.
2. **V2 — Selo Neon em Fundo Preto:** selo "JUST DROPPED" em neon verde #10FFCB sobre fundo preto absoluto. Tom streetwear/sneaker drop — use para audiência jovem.
3. **V3 — Produto em Caixa Aberta:** substitua produto hero solo por produto parcialmente dentro da embalagem/caixa de lançamento (com papel seda, unboxing moment). Mais tangível e físico.

## Compliance (BR)

- **CDC + Art. 37:** "NOVO" só deve ser usado em produtos efetivamente lançados no máximo nos últimos 90 dias. Manter um SKU como "Novo" por 6 meses = propaganda enganosa.
- **Meta Ads:** "JUST DROPPED" em inglês pode ser aceito, mas prefira versão em português para anúncios BR. Formato funciona bem em ambas.
- **Produto saúde (Douravita):** "Advanced", "Premium", "Novo" são aceitos — mas não prometer novas propriedades terapêuticas não comprovadas (ex.: "fórmula que cura" reprovaria).

## Export Specs

- Formato: PNG (preferido, qualidade de halo/glow) ou JPG 90% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F130-{produto-slug}-drop-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- QR code
- Logo da marca em miniatura (rodapé)
- Termos legais em fonte pequena ("*sujeito a disponibilidade")
- URL / short link
- Contador regressivo ao vivo (via integração — não na imagem)
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Selo "NOVO" pequeno demais:** se o selo não compete visualmente com o produto, perde a aposta toda — o formato existe por causa do selo. Manter selo em 15-20% do frame.
2. **Iluminação plana:** drop card com luz soft vira packshot genérico. Exige luz editorial dramática (hard key, rim light, halo) para criar a sensação de "momento especial".
3. **Excesso de informação no lançamento:** muitas pessoas colocam benefícios + preço + lista de ingredientes na primeira exposição. Errado. O drop card é puro: NOVO + produto + CTA. Detalhes vão na landing.
