---
id: F230
template_version: 2.0
name: Food Pairing / Serving Suggestion
category: E-Commerce & DTC
subcategory: Food & Beverage
industry: food
ad_type: static
angles: [serving-suggestion, lifestyle, desire, ticket-uplift]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [desire-build, cross-sell, ticket-uplift, cafe-bar-restaurant, dtc-food]
avoid_for: [b2b-enterprise, saas, premium-luxo-sem-contexto]
event_tags: [seasonal, holiday-meal, summer-drinks, winter-warm]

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
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: yt_masthead,            reason: "16:9 quebra composição vertical de mesa posta" }
    - { id: gdn_leaderboard,        reason: "728x90 — pairing precisa de profundidade vertical" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para 2 elementos alimentares" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res destrói textura apetitosa" }
---

# Food Pairing / Serving Suggestion

Anúncio estático que apresenta o produto **combinado com um acompanhamento** que sugere consumo ideal — vinho+queijo, whey+banana, chá+bolo, creatina+shake pós-treino. Expande o ticket médio e desbloqueia ocasião de uso. Usar para DTC de alimentos/bebidas/suplementos quando o objetivo é educar o consumo e subir AOV.

## Psicologia

- **Contextualização de consumo:** mostrar o produto **em uso** (com pairing) reduz fricção cognitiva — o cérebro já vê como encaixar na rotina.
- **Efeito Gestalt de completude:** o par visual sugere que um item sozinho está "incompleto", ativando compra do segundo.

## Visual DNA

**Paleta (uso exato):**
- Fundo: tonalidade quente neutra (#F4E8D4 creme ou #2C1810 madeira escura) — escolher por contraste com o produto
- Accent natural: verde-oliva (#6B7F3F) ou dourado (#D4A574) de props gastronômicos
- Destaque: amarelo mostarda (#E8B84C) para o símbolo "+"
- Texto: preto profundo (#1A1A1A) ou branco (#FFFFFF) conforme fundo
- Tag de ocasião: vermelho vinho (#6B2132) ou verde jade (#1F5F4A)

**Tipografia:**
- Headline: serif editorial (Playfair Display Bold, Lora Bold) — evoca gastronomia
- Pairing label: sans-serif leve (Inter Regular) em minúsculas
- Símbolo "+": ultra-bold (Anton, Bebas Neue) em 180pt+

**Iluminação:** luz natural lateral vinda de janela a 45° da esquerda, **soft diffused** (como food-photography editorial). Specular highlights controlados em vidros/líquidos. Sombra natural abaixo dos itens: ângulo 60°, blur 30px, opacidade 25%.

**Fundo:** superfície tátil real — tábua de madeira, linho amarrotado, mármore carrara, papel kraft. Micro-noise e crumbs/sprinkles espalhados reforçam autenticidade.

**Saturação:** cores naturais, levemente quentes (+5 temperatura), saturação +10 apenas nos alimentos, nunca no fundo.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Produto principal à esquerda (35% largura), levemente elevado sobre prato/pedestal
2. Símbolo "+" gigante no centro (15% largura, cor de destaque)
3. Pairing item à direita (35% largura), altura similar ao produto
4. Headline curta no topo ("PERFEITO COM" / "COMBINA COM")
5. Tag de ocasião inferior esquerda ("happy hour" / "pós-treino" / "café da tarde")
6. Logo/marca discreto inferior direita

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-20%: Headline
- 20-45%: Produto principal centralizado
- 45-55%: Símbolo "+" dominante
- 55-80%: Pairing item centralizado
- 80-90%: Tag de ocasião em pill horizontal
- Fundo: textura contínua (tábua vertical ou linho) conecta os dois itens

**16:9:** NÃO SUPORTADO. Wide quebra a força simétrica do pairing lado-a-lado e faz o "+" parecer separador fraco. Usar F225 (Lifestyle Horizontal) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial food-pairing static ad in {ASPECT_RATIO} aspect ratio showing {PRODUCT_NAME} paired with {PAIRING_ITEM}.

COMPOSITION (horizontal symmetric layout):
- Background: {SURFACE_TEXTURE} surface (warm wooden board / natural linen tablecloth / carrara marble), soft natural side light from 45 degrees, subtle scattered crumbs or micro-props for authenticity
- Left third (35% width): photorealistic {PRODUCT_HERO_VISUAL}, slightly elevated on a small stage or natural plate, soft diffused light, natural shadow at 60 degrees with 25% opacity 30px blur
- Center (15% width): oversized bold "+" symbol in {ACCENT_COLOR} ({ACCENT_HEX}), ultra-bold condensed sans-serif (Anton/Bebas style), flat solid color, vertically centered
- Right third (35% width): photorealistic {PAIRING_HERO_VISUAL}, matched visual weight and height to the product, same light direction
- Top area: headline "{HEADLINE}" in editorial serif (Playfair Display Bold), {HEADLINE_COLOR}, max 4 words, centered or left-aligned
- Bottom-left: small occasion pill tag "{OCCASION_TAG}" in {TAG_COLOR} rounded rectangle with white text, Inter SemiBold
- Bottom-right: subtle brand wordmark, small, same color as headline

STYLE:
- Editorial food photography aesthetic, magazine-grade, warm natural palette
- Hero items photographed for real (not CGI plastic look), visible texture (grain, condensation, crumb)
- Both items equal visual weight — neither dominates
- Surface has tactile grain, not flat color
- All text solid flat color, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero (left)
2. Pairing item (right)
3. Plus symbol
4. Headline
5. Occasion tag
6. Wordmark

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): Headline "{HEADLINE}" centered serif
- Upper-middle (20-45%): Product hero centered, larger, same lighting
- Center (45-55%): Giant "+" symbol in {ACCENT_COLOR}, dominant, centered
- Lower-middle (55-80%): Pairing item centered, same visual weight as product
- Lower (80-90%): Occasion pill tag centered, brand wordmark below
- Background: continuous vertical surface texture (vertical wood plank grain or linen) that unifies both items

Everything else (palette, lighting, typography, style) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, clear scoop beside with white powder"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"natural"` | `"natural"` / `"editorial"` / `"rustic"` / `"minimal"` |
| `PAIRING_ITEM` | sim | — | `"banana + whey shake"` |
| `PAIRING_HERO_VISUAL` | sim | — | `"tall glass of creamy vanilla shake with a sliced banana beside it, frothy top"` |
| `HEADLINE` | sim | — | `"COMBINA COM"` / `"PERFEITO COM"` |
| `HEADLINE_COLOR` | sim | `"#1A1A1A"` | `"#1A1A1A"` / `"#FFFFFF"` |
| `SURFACE_TEXTURE` | sim | `"warm wooden board"` | `"linen tablecloth"` / `"carrara marble"` |
| `ACCENT_COLOR` | sim | `"mustard yellow"` | `"olive green"` / `"gold"` |
| `ACCENT_HEX` | sim | `"#E8B84C"` | `"#6B7F3F"` / `"#D4A574"` |
| `OCCASION_TAG` | sim | — | `"pós-treino"` / `"café da tarde"` / `"happy hour"` |
| `TAG_COLOR` | sim | `"#6B2132"` | `"#1F5F4A"` / `"#6B2132"` |
| `TONE` | sim | `"natural-editorial"` | `"premium"` / `"playful"` / `"rustic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (ocasião):**
```
Pós-treino pede recuperação de verdade.

Creatina Douravita + shake de banana = o combo que seu músculo aprendeu a esperar.

Simples, natural, funcional. Toma todo dia e o resultado aparece.

Link na bio.
```

**Primary Text — Variação B (educativa):**
```
Creatina absorve melhor com carboidrato.

Por isso sugerimos tomar com shake de banana, mingau de aveia ou suco natural — e não com água pura.

3g por dia, direto após o treino. Seu corpo agradece.
```

**Primary Text — Variação C (sensorial):**
```
A dupla que a academia nunca te contou.

Creatina 300g + shake de banana no pós-treino.
Recupera, fortalece, dá energia pro dia seguinte.

Começa hoje.
```

**Título do anúncio (headline):**
- A: `A dupla do pós-treino`
- B: `Creatina + shake — combo diário`
- C: `Como tomar creatina: com banana`

## Variações A/B do Formato

1. **V1 — Fundo Escuro Premium:** substituir tábua de madeira por mármore preto (#0A0A0A) + iluminação chiaroscuro lateral. Produto e pairing ganham contorno dramático. Usar quando `PRODUCT_STYLE: premium`.
2. **V2 — Flat Lay Top-Down:** câmera a 90° de cima, produtos deitados sobre linho + props (folhas, grãos, colher). Mais editorial/magazine. Melhor para feed orgânico + paid.
3. **V3 — Split com Seta:** substituir "+" por seta curva estilizada indicando fluxo (Produto → Pairing → Consumo). Funciona para bebidas com ritual ("chá + biscoito + momento").

## Compliance (BR)

- **CDC Art. 37:** se o pairing sugere efeito combinado (ex: "creatina + banana = mais energia"), a afirmação deve ser verificável. Evitar claims funcionais na headline da imagem.
- **Meta Ads:** imagem de alimento/suplemento precisa mostrar produto real, não prop CGI extremo. Reprovações ocorrem quando o food styling exagera textura (gotas de óleo sintético, espuma falsa).
- **ANVISA (produto saúde Douravita):** suplementos não podem sugerir substituição de refeição. "Combina com" é seguro; "substitui café da manhã" não é.

## Export Specs

- Formato: JPG 90% (food photography comprime bem) ou PNG para headline forte
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F230-{produto-slug}-{pairing-slug}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicione em Figma/Canva:
- Logo completo da marca (modelo distorce wordmarks longos)
- URL / short link
- Selos regulatórios (ANVISA, ABNT, orgânico)
- Preço / valor promocional
- QR code para link do combo
- Fine print nutricional ("*consulte tabela no rótulo")

## Erros Comuns

1. **Peso visual desequilibrado:** se o produto é muito maior que o pairing, vira ad de produto puro com prop — perde o efeito de combinação. Manter ambos em altura/volume similares.
2. **Pairing irrelevante:** colocar qualquer acompanhamento bonito (ex: creatina + vinho) quebra lógica de consumo. O pairing deve ser culturalmente plausível e funcionalmente coerente.
3. **Fundo competindo:** textura de fundo com muitos props (talheres, velas, flores) divide atenção. Manter o surface simples e deixar os dois heroes falarem.
