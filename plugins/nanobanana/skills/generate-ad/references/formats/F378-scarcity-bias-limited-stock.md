---
id: F378
template_version: 2.0
name: Scarcity Bias / Limited Stock
category: Psychology, Viral & Trends
subcategory: Cognitive Bias / Scarcity
industry: multi
ad_type: static
angles:
- escassez
- urgencia
- fomo
- conversao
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
- conversao-direta
- flash-sale
- retargeting
- edicao-limitada
avoid_for:
- premium-luxo
- b2b-enterprise
- cold-audience
- brand-awareness
event_tags:
- flash-sale
- limited-edition
- black-friday
- stock-out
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
    reason: Native — linguagem de escassez agressiva viola diretrizes editoriais
  - id: taboola_midarticle
    reason: Native — contador de unidades parece retail, não native
  - id: yt_masthead
    reason: 16:9 wide — counter + contador escassez perdem impacto
  - id: gdn_leaderboard
    reason: 728x90 — estreito demais para stack escassez + produto
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para contador + CTA
  - id: fb_right_column
    reason: Low-res desktop — contador ilegível em miniatura
template_color_defaults:
  BG_PRIMARY: '#B91C1C'
  BG_PRIMARY_2: '#FACC15'
  BADGE_BG: '#EF4444'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, studio lighting with
  hard key light from top-right at 45 degrees, subtle red rim light on opposite side
  for alert mood, soft specular highlights, drop shadow beneath at 45 degrees with
  35% opacity blur, product rotated -8 degrees on Y-axis
template_text_defaults:
  BADGE_BG: '#DC2626'
  BG_PRIMARY_2: '#1E3A8A'
  STOCK_COUNT: '12'
  URGENCY_MICROCOPY: últimas unidades — restoque em 30 dias
---

# Scarcity Bias / Limited Stock

Anúncio estático que comunica escassez real ou percebida: contador de unidades restantes, carimbo de edição limitada, texto de exclusividade. Usar para acelerar conversão em BOFU, liquidar SKU com estoque baixo e reativar warm audience com senso de perda iminente.

## Psicologia

- **Aversão à perda:** o cérebro humano dá peso 2x maior à perda de algo disponível do que ao ganho equivalente (Kahneman) — "restam 7 unidades" ativa resposta de ação imediata.
- **Prova social implícita:** baixo estoque sinaliza que outros já compraram — o item é desejável.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: vermelho profundo (#B91C1C) ou preto (#0A0A0A)
- Faixa de alerta: amarelo sinalizador (#FACC15) com texto preto
- Texto headline: branco puro (#FFFFFF)
- Contador de estoque: vermelho vivo (#EF4444) pulsante, ou caixa destacada branco sobre preto
- CTA: preto sólido (#000000) com texto branco, ou amarelo (#FACC15) com texto preto

**Tipografia:**
- Headline: Montserrat Black / Anton caixa alta
- Contador numérico: sans-serif ultra-bold condensada (Impact, Bebas Neue)
- Body/CTA: Inter SemiBold

**Iluminação do produto:** key light hard a 45° vinda do topo-direita, com leve rim light vermelho simulando "alerta". Specular highlights discretos. Drop shadow ângulo 45°, blur 25px, preto 35% opacidade.

**Fundo:** cor sólida com 8% noise granulado para evitar banding; opcionalmente uma tarja diagonal vermelha/preta no canto superior simulando etiqueta de alerta.

**Saturação:** fundo em alta saturação; produto em tom natural com leve desaturação para dar destaque ao contador.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Faixa superior (top 10%): tarja amarela com texto preto "EDIÇÃO LIMITADA" ou "ESTOQUE BAIXO"
2. Produto hero centro-esquerda (ocupa 40% da largura), rotação -8° no eixo Y
3. Contador gigante centro-direita: "APENAS {STOCK_COUNT}" ou "RESTAM {STOCK_COUNT}" em tipografia condensada
4. Headline branco caixa alta top-left (2 linhas max)
5. CTA retangular base (largura total, 15% da altura)
6. Selo circular "ÚLTIMAS UNIDADES" rotação -10° no canto superior direito

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px (profile bar) e bottom 250px (nav/swipe)
- Top 15%: Headline + tarja amarela
- 15-55%: Produto hero centralizado, enlarged
- 55-80%: Contador dominante centro absoluto com número gigante
- 80-90%: CTA full-width
- 90-100%: Scarcity footer (ok se cortar)

**16:9:** NÃO SUPORTADO. Formato wide quebra a hierarquia vertical de escassez + produto. Usar F122 (Urgency Countdown Banner) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-impact Scarcity / Limited Stock ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} solid color with 8% film grain texture overlay, no banding, with a subtle diagonal warning stripe pattern in the top-right corner
- Top strip (10% of image height): {BG_PRIMARY_2} horizontal banner with bold black uppercase text "{SCARCITY_TAG}" (e.g. EDIÇÃO LIMITADA / ESTOQUE BAIXO), clean Anton typography
- Center-left (40% width): {HERO_SCENE}
- Center-right: massive stock counter "APENAS {STOCK_COUNT}" in white ultra-bold condensed sans-serif (Anton / Bebas Neue style), the number "{STOCK_COUNT}" occupies 30% of image height, solid flat white
- Just below counter: smaller white text "UNIDADES RESTANTES" in semibold
- Top-right corner: circular red badge {BADGE_BG} with bold white text "ÚLTIMAS UNIDADES", rotated -10 degrees, fully contained within safe area
- Top-left: headline "{HEADLINE}" in bold white uppercase, max 2 lines, Montserrat Black style, solid flat white
- Bottom strip (full width): {CTA_BG} rectangular CTA button with bold white text "{CTA_TEXT}", clean typography, no icon
- Optional micro-text above CTA: "{URGENCY_MICROCOPY}" in yellow small caps

STYLE:
- Clean high-contrast commercial design, alert and urgent mood, mobile-first legibility
- All text elements use solid flat colors with correct spelling mandatory
- Only the product has photographic lighting — all UI elements are flat
- Editorial polish, no stock-photo feel
- Scroll-stopping: stock counter readable at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Stock counter
3. Scarcity top strip
4. Headline
5. CTA
6. Circular badge (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): yellow banner + headline white bold uppercase
- Middle-upper (20-55%): product hero centered and enlarged, same lighting specs
- Middle-lower (55-80%): stock counter dominant center, "APENAS {STOCK_COUNT}" in ultra-bold white, circular red badge "ÚLTIMAS UNIDADES" to the right of the counter
- Lower (80-90%): CTA button full-width black with white text
- Bottom strip: urgency microcopy

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label reading DOURAVITA CREATINA 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium"` |
| `STOCK_COUNT` | sim | — | `"37"` (número de unidades restantes) |
| `SCARCITY_TAG` | sim | `"ESTOQUE BAIXO"` | `"EDIÇÃO LIMITADA"` / `"ÚLTIMO LOTE"` |
| `HEADLINE` | sim | — | `"ACABANDO NO\nESTOQUE"` |
| `TONE` | sim | `"urgent"` | `"urgent"` / `"alarming"` / `"exclusive"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `URGENCY_MICROCOPY` | não | `"Enquanto durar o estoque"` | `"Reposição só em 60 dias"` |
| `CTA_TEXT` | não | `"GARANTIR O MEU"` | `"COMPRAR AGORA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BACKGROUND_COLOR` | não | `"#B91C1C"` | `"#0A0A0A"` (variação preta) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (escassez direta):**
```
Restam apenas 37 unidades da Creatina Douravita 300g no nosso estoque.

A próxima reposição chega só daqui 60 dias — e o preço vai subir.

✅ Pureza laboratorial testada
✅ Rende até 90 dias de uso
✅ Frete grátis acima de R$ 99

Pega o seu antes que acabe.
```

**Primary Text — Variação B (aversão à perda):**
```
Não estou te apressando à toa.

Hoje de manhã tinham 62 potes. Agora tem 37.

É a mesma creatina que + de 12 mil atletas compraram — e só produzimos 1 lote por trimestre.

Quando zerar, zerou.
```

**Primary Text — Variação C (exclusividade):**
```
Edição limitada da Creatina Douravita — último lote do trimestre.

37 potes. É o que tem. Não vai ter mais até julho.

Se você vinha adiando, esse é o sinal.
```

**Título do anúncio (headline):**
- A: `Restam 37 potes no estoque`
- B: `Último lote — reposição só em 60 dias`
- C: `Edição limitada acabando`

## Variações A/B do Formato

1. **V1 — Fundo Preto Premium:** substitua fundo vermelho por preto profundo (#0A0A0A) + detalhe dourado (#D4AF37) no contador. Percebido como "scarcity premium" — usar para `PRODUCT_STYLE: luxury`.
2. **V2 — Barra de Progresso:** adicione barra horizontal mostrando "82% VENDIDO" com preenchimento vermelho. Apela para o viés de bandwagon além da escassez.
3. **V3 — Countdown Visual:** substitua contador de unidades por ícones visuais (pictograma de pote) com 7/10 preenchidos e 3/10 vazios — mais intuitivo para audiência 55+.

## Compliance (BR)

- **CDC Art. 37:** "estoque baixo" deve ser verídico. Se for artificial/perene, caracteriza propaganda enganosa e rende autuação do PROCON.
- **Meta Ads:** claim de "últimas unidades" sem contador real pode levar à reprovação se repetido em múltiplos anúncios ao longo de semanas.
- **Produto saúde (Douravita):** suplementos não podem prometer efeito terapêutico na imagem — manter o claim em quantidade/escassez, não em resultado.

## Export Specs

- Formato: PNG (preferido) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F378-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Ícone de chama/alerta perto do contador (modelo gera torto)
- QR code do checkout
- Logo da marca em miniatura (rodapé)
- Termos legais ("*enquanto durar o estoque")
- URL / short link
- Selos ANVISA / ABNT

## Erros Comuns

1. **Contador que nunca muda:** se o número "restam X" está no ad por 3 semanas sem cair, perde credibilidade e a audiência aprende a ignorar.
2. **Escassez sem razão:** "estoque baixo" precisa ter uma causa crível (lote pequeno, descontinuado, edição especial) — sem narrativa, soa como truque.
3. **Produto genérico com escassez:** formato não funciona com produtos sem diferenciação — se o concorrente tem estoque infinito do mesmo item, a aversão à perda não dispara.
