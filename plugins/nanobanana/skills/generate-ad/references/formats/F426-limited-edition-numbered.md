---
id: F426
template_version: 2.0
name: Limited Edition / Numbered
category: E-Commerce & DTC
subcategory: Collectible & Scarcity
industry: multi
ad_type: static
angles:
- escassez
- exclusividade
- colecionavel
- status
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
- brand-love
- premium-conversion
- colecionador
- drop-launch
avoid_for:
- commodity-bofu
- cold-audience-barata
- produto-generico
event_tags:
- limited-drop
- collector-edition
- anniversary-edition
- special-release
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
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1920x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — luxo/edição limitada quebra editorial
  - id: taboola_midarticle
    reason: Native — numeração premium reprovada
  - id: gdn_leaderboard
    reason: 728x90 corta número de edição
  - id: gdn_mobile_banner
    reason: 320x50 sem espaço para selo + produto
  - id: fb_right_column
    reason: Low-res apaga detalhe do numerador
template_color_defaults:
  BG_PRIMARY: '#0A0A0A'
  BG_SECONDARY: '#F7F3EA'
  BORDER: '#C9A86C'
  ACCENT: '#C9A86C'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL} with editorial lighting
  (soft key light from upper-left at 45 degrees + gentle rim light from behind), subtle
  drop shadow beneath at 135 degree angle 40px blur 25% opacity, product elevated
  slightly on an invisible pedestal
template_text_defaults:
  ACCENT: '#D4AF37'
  ARTIST_NAME: Edição Aniversário Douravita
  BG_MODE: dark
  BORDER: 'thin gold #D4AF37'
  BRAND_NAME: Douravita
  CONTEXT_LINE: Edição Numerada · Lote único 2026
  EDITION_NUMBER: '123'
  EDITION_TOTAL: '500'
---

# Limited Edition / Numbered

Anúncio estático para edição limitada numerada — produto em close premium com selo "Edição Limitada X/500" visível, estética editorial de luxo. Usar em drops sazonais, aniversário da marca, colaborações especiais ou releases colecionáveis.

## Psicologia

- **Escassez finita absoluta:** "500 peças. Nunca mais." remove loop de procrastinação — ou compra agora ou perde pra sempre. Não é urgência temporal (prazo), é finita total.
- **Status por pertencimento:** número individual impresso (#0127/500) cria vínculo único — o item não é genérico, é SEU exemplar, compartilhável em redes como flex.

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto profundo #0A0A0A ou creme editorial #F7F3EA (escolha binária — ou preto/ouro, ou creme/preto)
- Accent metálico: dourado #C9A86C (ouro velho) ou prata #C0C0C0
- Selo "Edição Limitada": borda metálica com número destacado
- Tipografia serifa ou sans premium: sem cores saturadas
- Produto com luz editorial

**Tipografia:**
- "EDIÇÃO LIMITADA" / "LIMITED EDITION": serif refinada (Playfair Display, EB Garamond) 32-40pt letter-spacing amplo
- Número X/Y: numeral grande (Didot, Bodoni) 64-80pt
- Nome do produto: Playfair Display Bold 40pt
- Corpo: Inter Regular 18pt
- CTA: Montserrat Bold 22pt caixa alta (único elemento sans)

**Iluminação do produto:** key light suave 45° superior esquerda + rim light de trás para destacar contornos. Luz de museu / loja de luxo. Specular highlights controlados.

**Sombras:** drop shadow sofisticada (angle 135°, blur 40px, opacity 25%). Produto com leve elevação sobre a superfície. Pedestal discreto em creme.

**Fundo:** cor chapada com 5% grain fino (papel fotográfico), ou gradiente radial sutil centrado no produto. Opcional: textura de veludo/mármore muito leve em 6% opacidade.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Centro: produto em close hero (60% altura), foto editorial, única peça do frame
2. Canto superior esquerdo: selo circular ou retangular com borda metálica "EDIÇÃO LIMITADA / X/Y"
3. Abaixo do produto: nome do produto em serifa
4. Linha de contexto: "Aniversário de 10 anos" ou "Colaboração exclusiva"
5. Bottom: CTA single line "RESERVAR MEU NÚMERO" em sans bold
6. Logo da marca top-right em metálico

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: selo "EDIÇÃO LIMITADA X/Y"
- 25-65%: produto hero em escala maior
- 65-78%: nome + contexto
- 78-90%: CTA full-width
- 90-100%: logo (pode ser cortado)

**16:9 (wide — yt_masthead):** SUPORTADO. Layout editorial: produto à esquerda em foto grande (45%), bloco de texto à direita (45%) com selo acima + nome + contexto + CTA, 10% espaço negativo no centro. Aproveita estética de catálogo de luxo.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium limited-edition numbered ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} by {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} (or {BG_SECONDARY} if {BG_MODE} is "light") with 5% fine grain texture, subtle radial glow behind the product, optional faint velvet texture at 6% opacity
- Center of frame (30-75% vertical): {HERO_SCENE}
- Top-left corner: elegant rectangular seal with metallic {BORDER} 1px border, containing "EDIÇÃO LIMITADA" label in serif (Playfair Display uppercase) and numerals "{EDITION_NUMBER}/{EDITION_TOTAL}" in Didot large scale, thin metallic divider between them
- Below the product (78-85%): product name "{PRODUCT_NAME}" in white Playfair Display Bold (or dark navy if light bg) 40pt, centered
- Below product name (86-90%): context line "{CONTEXT_LINE}" (e.g., "Aniversário de 10 anos" / "Colaboração com {ARTIST_NAME}") in Inter Regular 18pt, gold accent color, centered
- Bottom (92-97%): minimalist CTA — single line text "{CTA_TEXT}" in Montserrat Bold uppercase with gold underline, centered, no button box
- Top-right corner: small {BRAND_NAME} logo in metallic {ACCENT}

STYLE:
- Editorial luxury aesthetic (Hermès catalogue / A24 limited vinyl release / collector's edition)
- All text elements use solid flat colors with correct spelling mandatory
- Serif typography dominates (premium signal), sans only for CTA
- Product is the hero, everything else restrained and elegant
- Gold or silver metallic accents only — no saturated primary colors
- Mobile-first but signals craftsmanship at any size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Edition number seal
3. Product name
4. Context line
5. CTA
6. Brand logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): "EDIÇÃO LIMITADA {EDITION_NUMBER}/{EDITION_TOTAL}" seal centered
- Middle (25-65%): product hero enlarged, centered, same editorial lighting
- Middle-lower (65-78%): product name + context line stacked
- Lower (80-90%): CTA single line with gold underline
- Bottom: brand logo in gold (can be cropped)

Everything else (palette, typography, luxury aesthetic) identical to base.
```

### Override 16:9 (Masthead)

```
Replace COMPOSITION with editorial horizontal layout:
- Left 45%: product hero large, same editorial lighting, centered vertically
- Right 45%: text block with seal on top, product name in middle, context line below, CTA at bottom, left-aligned
- Center 10%: negative space
- Brand logo top-right in gold

Everything else (palette, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita — Edição Fundador"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with hand-engraved gold label and wax seal on cap, collector edition"` |
| `EDITION_NUMBER` | sim | — | `"0127"` (sempre com zeros à esquerda) |
| `EDITION_TOTAL` | sim | — | `"500"` |
| `CONTEXT_LINE` | sim | — | `"Aniversário de 10 anos da Douravita"` |
| `ARTIST_NAME` | não | — | `"Estudio Cacau"` (se colaboração) |
| `BG_MODE` | sim | `"dark"` | `"dark"` / `"light"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"luxury-collector"` (luxury-collector/editorial-premium/artisan) |
| `TONE` | sim | `"editorial-luxury"` | `"editorial-luxury"` / `"collector-reverent"` / `"craft-heritage"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"RESERVAR MEU NÚMERO"` | `"GARANTIR EXEMPLAR"` / `"COMPRAR EDIÇÃO"` |
| `ACCENT_METAL` | sim | `"gold"` | `"gold"` / `"silver"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (editorial):**
```
10 anos Douravita.

500 exemplares, numerados à mão, com selo de cera — nunca mais repetidos.

Cada pote leva o número que você escolhe. Depois do 500º, só entra no mercado de colecionador.

Reserve o seu antes que o resto vá embora.
```

**Primary Text — Variação B (reverente + escassez):**
```
A gente só faz edição limitada quando há motivo.

Esse pote é o 10º aniversário em forma de produto. Fórmula clássica, embalagem especial, número único.

500 exemplares. Depois acabou.
```

**Primary Text — Variação C (collector direto):**
```
Edição Fundador — 500 unidades numeradas, 10 anos de Douravita.

Selo de cera. Serigrafia única. Pote que vira peça de coleção.

Seu número: depende da velocidade.
```

**Título do anúncio (headline):**
- A: `Edição limitada 500 unidades`
- B: `Douravita 10 anos — numerada`
- C: `Reserve seu exemplar`

## Variações A/B do Formato

1. **V1 — Creme editorial claro:** substitui fundo preto por creme #F7F3EA com accents preto/ouro. Mais "catálogo de moda", melhor para audiência feminina / beleza-longevidade.
2. **V2 — Número em destaque massivo:** troca o layout — número "0127/500" ocupa 40% do frame em Didot 160pt, produto fica menor ao lado. Formato mais conceitual, melhor para brand-building.
3. **V3 — Collab artist feature:** adiciona foto pequena do artista/colaborador acima do selo com assinatura. Estética de release de vinil / zine colecionável.

## Compliance (BR)

- **CDC:** se anuncia "500 unidades", só pode vender 500. Após esgotar, remover o ad. Se numerar "0127/500" na peça, entregar pote com esse número ao comprador (ou sistema visível de atribuição).
- **Meta Ads:** "edição limitada" é permitido mas deve ser verdadeiro — se rodar "limitada" em loop eterno, trigger de moderação. Janela de venda definida.
- **Produto saúde (Douravita):** edição limitada em embalagem = ok. Edição limitada em "fórmula turbo" = pode esbarrar se sugerir efeito superior comprovado sem registro específico. Manter diferencial na embalagem, não no produto.

## Export Specs

- Formato: PNG (preferido — preserva metálicos) ou JPG 94% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F426-{produto}-ed-limitada-{numero}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Carimbo/serigrafia texturizada (se quiser acabamento artesanal)
- QR code sofisticado (com branding no centro)
- URL / short link
- Logo grande da marca (manter pequeno no template)
- Disclaimer "*numeração por ordem de compra. exclusivo"
- Selos regulatórios (ANVISA, ABNT) em rodapé minimalista

## Erros Comuns

1. **Tipografia sans em tudo:** sans-serif em edição limitada transmite "e-commerce barato". Serif é o código visual de luxo/colecionável — reservar sans só pro CTA.
2. **Número pouco visível:** se "X/Y" não ocupa ≥12% da altura do frame, cérebro não registra o diferencial. Selo com borda metálica resolve.
3. **Cores saturadas:** vermelho/amarelo/verde matam a aura premium. Manter paleta em preto/creme + 1 metálico. Qualquer desvio dilui o código "luxo".
