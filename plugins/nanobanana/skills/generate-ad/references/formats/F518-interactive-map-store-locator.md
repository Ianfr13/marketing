---
id: F518
template_version: 2.0
name: Interactive Map / Store Locator
category: Lead Generation & Interactive
subcategory: Geolocated Discovery
industry: multi
ad_type: static
angles:
- proximidade-fisica
- conveniencia
- cobertura
- ancoragem-local
- prova-de-escala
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
- retail-local
- multilocation
- health-clinic-network
- franchise-discovery
- event-wayfinding
avoid_for:
- d2c-online-only
- audiencia-global
- saas-remoto
event_tags:
- launch-local
- franchise-expansion
- store-opening
- grand-opening-week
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
  - id: gdn_billboard
    name: GDN Billboard
    aspect: '16:9'
    pixels: 970x250
  unsupported:
  - id: taboola_midarticle
    reason: Native — mapa pode parecer ad confuso sem contexto geo
  - id: yt_masthead
    reason: Wide 16:9 perde densidade de pins
  - id: gdn_leaderboard
    reason: 728x90 — mapa + pins + CTA não cabe
  - id: gdn_mobile_banner
    reason: 320x50 inviável
  - id: fb_right_column
    reason: Low-res desktop quebra detalhe dos pins
template_color_defaults:
  BG_PRIMARY: '#DDE6ED'
  BG_SECONDARY: '#E4EFE1'
  BG_SECONDARY_2: '#9CA3AF'
  ACCENT: '#EF4444'
  ACCENT_2: '#C9A961'
  TEXT_PRIMARY: '#111827'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
---

# Interactive Map / Store Locator

Anúncio estático que mostra um mapa estilizado com pins de localizações (lojas/unidades/eventos) + contador "X unidades em Y cidades" + localização central destacada + CTA "encontrar a mais próxima". Usar para marcas com presença física, redes de franquia, eventos, distribuição local.

## Psicologia

- **Proximidade física:** ver um pin próximo ao próprio bairro/cidade reduz fricção — "tem aqui, posso ir" — e aumenta intenção de conversão para produtos com componente presencial.
- **Prova de escala:** muitos pins distribuídos em um mapa valem mais que "40 unidades" como número abstrato — visual comprime a prova de credibilidade.

## Visual DNA

**Paleta (uso exato):**
- Fundo/mapa: estilo ilustrado flat — tons suaves azul-acinzentado #DDE6ED (água), verde claro #E4EFE1 (terra), cinza #E5E7EB (ruas)
- Pins principais: vermelho vibrante #EF4444 ou laranja #F97316
- Pin destacado/usuário: cor primária da marca (ex: dourado #C9A961) com pulso animado (visual de glow)
- Linhas/ruas: cinza médio #9CA3AF
- Overlay UI: branco #FFFFFF com sombra sutil
- CTA: preto #000000 com texto branco ou cor marca

**Tipografia:**
- Contador/headline: sans-serif bold (Inter Bold, Manrope Bold)
- Label de cidade: Inter Medium
- Números de pins: tabular
- CTA: Inter Bold caixa alta

**Iluminação:** estética flat mapa-ilustrado; sem fotografia. Pins podem ter leve drop shadow (4px blur, 20% opacidade) para parecer "em cima" do mapa.

**Fundo:** mapa estilizado (Mapbox-like ou Google Maps simplificado). Nunca foto aérea real — sempre ilustração.

**Saturação:** mapa em tons baixa saturação pastel; pins em alta saturação vermelho/laranja para contraste.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Mapa ocupa 70% do frame (Brasil, região metropolitana ou cidade zoomed)
2. Múltiplos pins espalhados (8-15 pins) em cores secundárias
3. 1 pin grande destacado (cor marca) com círculo pulsante ("você está aqui" ou "loja mais próxima")
4. Card flutuante sobre o mapa (canto ou bottom): "47 unidades em 12 cidades" + nome da cidade-destaque
5. Headline acima do mapa (1 linha)
6. CTA no rodapé: "ENCONTRAR UNIDADE PRÓXIMA"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 8-15%: logo + headline
- 15-75%: mapa ocupando maior parte, com pins e pin-destaque centralizado
- 75-85%: card flutuante "X unidades em Y cidades"
- 85-92%: CTA full-width
- 92-100%: micro-copy

**16:9 (Taboola / GDN Billboard — wide):** suportado. Layout: mapa wide ocupando 70% (esquerda), card com info + pin destaque à direita (30%), headline+CTA em overlay.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a stylized interactive map store-locator static ad in {ASPECT_RATIO} aspect ratio for "{BRAND_OR_NETWORK_NAME}".

COMPOSITION (horizontal layout):
- Background: flat illustrated map of {MAP_REGION} (e.g. "greater Sao Paulo" or "Brazilian southeast region") in Mapbox-style soft palette — pale blue-gray water {BG_PRIMARY}, light green land {BG_SECONDARY}, mid gray streets {BG_SECONDARY_2}, thin hairlines, no photographic satellite textures
- Scattered across the map: {NUM_GENERIC_PINS} generic location pins in vibrant {ACCENT}, teardrop shape, small size, with tiny white numbers or dots inside
- One highlighted featured pin: larger pin in "{BRAND_ACCENT_COLOR}" (e.g. {ACCENT_2}) with concentric pulse glow around it (3 expanding circles at decreasing opacity 40%, 25%, 10%) suggesting active location, labeled "{FEATURED_PIN_LABEL}" on a small white callout card with soft shadow
- Top (5-15%): headline "{HEADLINE}" in {TEXT_PRIMARY} bold sans-serif, 1 to 2 lines
- Floating info card (bottom-left or bottom-right, 30% width): white rectangle with 12px rounded corners and soft shadow, containing "{STORE_COUNT}" in large bold (e.g. "47") + label "{COUNT_LABEL}" (e.g. "unidades em 12 cidades")
- Bottom (82-92%): rectangular CTA button {CTA_BG} with white bold uppercase text "{CTA_TEXT}"
- Top-right: small brand logo

STYLE:
- Flat illustrated cartography aesthetic, modern clean map design
- Pins have subtle drop shadow suggesting elevation above map
- All UI cards are flat white with soft shadow
- All text is solid flat colors with correct spelling mandatory
- Map is illustrative, not a real screenshot of Google Maps
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Featured highlighted pin with pulse
2. Map with generic pins
3. Floating info card
4. Headline
5. CTA button
6. Brand logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (8-15%): brand logo + 1-line headline "{HEADLINE}"
- Middle (15-75%): vertical illustrated map centered, with scattered red pins and one larger featured pin with pulsing glow in brand color
- Middle-lower (75-85%): floating white info card with "{STORE_COUNT}" and label "{COUNT_LABEL}"
- Bottom (85-92%): full-width black CTA button with white bold uppercase text "{CTA_TEXT}"
- Bottom (92-100%): micro-copy "{MICROCOPY}"

Everything else (palette, map style, pin treatment) identical to base.
```

### Override 16:9 (Taboola / GDN Billboard wide)

```
Replace COMPOSITION with horizontal layout:
- Left 70%: wide illustrated map with scattered red pins and highlighted brand-color featured pin with pulse
- Right 30%: stacked vertical column containing headline, info card with "{STORE_COUNT}" + "{COUNT_LABEL}", and black CTA button
- Top strip or overlay: brand logo

Everything else identical to base. Ensure pin visibility at 628px height.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_OR_NETWORK_NAME` | sim | — | `"Rede Douravita Longevidade"` |
| `MAP_REGION` | sim | — | `"greater Sao Paulo metropolitan area"` |
| `NUM_GENERIC_PINS` | sim | — | `12` (entre 8 e 15) |
| `FEATURED_PIN_LABEL` | sim | — | `"Pinheiros"` |
| `BRAND_ACCENT_COLOR` | sim | `"#C9A961"` | `"#C9A961"` / `"#2563EB"` |
| `HEADLINE` | sim | — | `"47 unidades perto de voce."` |
| `STORE_COUNT` | sim | — | `"47"` |
| `COUNT_LABEL` | sim | — | `"unidades em 12 cidades"` |
| `CTA_TEXT` | sim | `"ENCONTRAR UNIDADE PROXIMA"` | `"VER NO MAPA"` |
| `MICROCOPY` | não | — | `"*mapa ilustrativo, veja cobertura real no site"` |
| `TONE` | sim | `"confident-local"` | `"confident-local"` / `"playful-guide"` |
| `PRODUCT_CATEGORY` | sim | `"store-locator"` | `"store-locator"` / `"event-map"` |
| `PRODUCT_STYLE` | sim | `"flat-cartography"` | `"flat-cartography"` / `"illustrated-modern"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (proximidade):**
```
A Douravita agora está em 47 farmácias parceiras em 12 cidades de SP.

Tem uma perto do seu CEP — e o link te mostra qual. Em 5 segundos, sem cadastro.

Pra quem prefere retirar ao invés de esperar entrega.
```

**Primary Text — Variação B (prova de escala):**
```
Em 2024 eram 8 farmácias.
Hoje são 47.

Nossa missão de levar creatina premium pra 55+ virou rede. Veja se tem uma na sua rua.
```

**Primary Text — Variação C (direto):**
```
Farmácia Douravita perto de você?
Link abre o mapa. Clica e confere.
```

**Título do anúncio (headline):**
- A: `47 farmácias em 12 cidades`
- B: `Farmácia Douravita perto de você`
- C: `Encontre a unidade mais próxima`

## Variações A/B do Formato

1. **V1 — Dark Premium Map:** troca paleta light por dark (fundo navy, ruas claras, pins fluorescentes). Tom "Uber-tech", melhor em audiência urbana jovem.
2. **V2 — Zoom em Bairro:** mapa muito zoomed (uma rua), com pin da loja e pinos de concorrentes ao redor. Comunica "nós estamos ALI". Funciona para novo-ponto.
3. **V3 — Lista ao Lado do Mapa:** metade mapa, metade lista de 3-5 endereços com bairros. Combina visual + leitura, melhor em feed pequeno.

## Compliance (BR)

- **Meta Ads — Claims Geográficos:** número de unidades deve ser real/atualizado. "47 lojas" quando são 38 = reprovação por publicidade enganosa.
- **CDC + Cobertura:** se o ad promete "próximo de você", landing deve efetivamente detectar geolocalização e mostrar resultado coerente. Fine print "*mapa ilustrativo" recomendado.
- **LGPD + Geolocalização:** solicitação de geo-permission deve ser explícita com texto claro. Dado não pode ser armazenado sem opt-in.

## Export Specs

- Formato: PNG (preservar bordas crispy de pins e ruas) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F518-{rede-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay (Figma/Canva):
- Seta/ícone dentro do CTA (location-pin)
- Logo da marca em miniatura
- Fine print ("*mapa ilustrativo, cobertura real no site")
- URL curto do locator
- Selos (LGPD)

## Erros Comuns

1. **Muitos pins sem destaque:** 20+ pins sem 1 pin destacado vira mapa confuso. SEMPRE 1 pin central com pulso (âncora visual).
2. **Mapa fotográfico (satellite):** quebra estética moderna e pesa no arquivo. Usar ilustração flat estilo Mapbox/Figma, nunca foto aérea.
3. **Contador genérico ("várias unidades"):** número específico performa 50% melhor. "47 em 12 cidades" > "presente em todo Brasil".
