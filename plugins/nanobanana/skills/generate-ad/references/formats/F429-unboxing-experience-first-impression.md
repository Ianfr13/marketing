---
id: F429
template_version: 2.0
name: Unboxing Experience / First Impression
category: E-Commerce & DTC
subcategory: Post-Purchase Delight
industry: multi
ad_type: static
angles: [experiencia, premium, desejo-tactil, prova-de-qualidade]
funnel_stages: [tofu, mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-building, desire-creation, reativacao, ugc-bait]
avoid_for: [commodity-pricing-war, b2b-funcional, produto-digital-puro]
event_tags: [drop-day, relancamento-embalagem, gifting-season]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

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
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Feed",        aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: taboola_midarticle,     reason: "Native — hero shot de produto quebra editorial" }
    - { id: gdn_leaderboard,        reason: "728x90 não comporta cena de unboxing" }
    - { id: gdn_mobile_banner,      reason: "320x50 mata toda a cena" }
    - { id: fb_right_column,        reason: "Low-res apaga detalhe dos materiais" }
---

# Unboxing Experience / First Impression

Anúncio estático que mostra o produto no momento do unboxing — caixa aberta, papel de seda, cartão escrito à mão, produto parcialmente revelado. Usar para brand-building, vender experiência premium e funcionar como bait para UGC de clientes reais.

## Psicologia

- **Desejo tátil antecipado:** visual de "prestes a ser aberto" ativa imaginação sensorial — o cérebro completa a experiência e a desejo de possuir aumenta.
- **Sinal de cuidado = qualidade:** embalagem cuidada comunica "a marca se importa com você" — inferência inconsciente de que o produto dentro também será bem-feito.

## Visual DNA

**Paleta (uso exato):**
- Fundo: superfície de madeira natural, mármore claro #F5F5F4 ou linho bege #E7E5E4
- Caixa: cor brand (preto fosco, creme, nude) com detalhe metálico sutil
- Papel de seda: branco #FFFFFF ou tom pastel complementar
- Accent: fita de cetim ou selo em cor de destaque (coral, dourado, verde sage)
- Texto (se houver): navy #0A0A0A ou dourado #C9A86C

**Tipografia (mínima):**
- Headline curto (se houver): Playfair Display Bold ou serif refinada, 36pt
- Tagline: Inter Regular 18pt
- Logo da marca: conforme identidade
- CTA: Montserrat Bold 22pt caixa alta (se houver)

**Iluminação:** luz natural difusa vinda da janela à 45° esquerda, soft overhead, sem sombras duras. Golden hour ou daylight quente. Foco suave no produto principal, bokeh leve nos elementos ao redor.

**Sombras:** naturais da cena. Sombras suaves da caixa sobre a superfície (angle 135°, blur 30px, opacity 20%). Papel de seda com sombras internas sutis para volume.

**Fundo:** cena real estilizada (flat lay ou leve 3/4), não fundo chapado. Textura de madeira/mármore/linho visível. 3% grain fino pra parecer fotografia de revista de estilo de vida.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Cena em 3/4 top-down (não estritamente flat): caixa aberta no centro com tampa encostada à esquerda
2. Produto parcialmente envolvido em papel de seda — espiando a embalagem
3. Cartão à mão com mensagem visível (escrita cursiva real) ao lado
4. Fita/laço de cetim descansando ao redor
5. Props secundários: folha seca, pétala, pequeno item de marca
6. Opcional: headline curto em canto top-left em serifa
7. Logo da marca discreto no rodapé ou no cartão

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: headline ou espaço respirável
- 25-75%: cena central em enquadramento mais fechado (caixa + produto + cartão visíveis)
- 75-88%: tagline curta + CTA opcional
- 88-100%: logo (pode ser cortado)

**16:9 (wide — yt_masthead, taboola):** SUPORTADO. Cena horizontal com caixa à esquerda (40%), produto/papel de seda no centro (30%), cartão manuscrito à direita (30%). Permite leitura narrativa left-to-right do momento do unboxing.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium unboxing / first-impression ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} by {BRAND_NAME}.

COMPOSITION (3/4 top-down styled scene):
- Background surface: {SURFACE_MATERIAL} (e.g., natural oak wood with subtle grain, or off-white marble slab, or linen fabric in beige #E7E5E4), filling the full frame, texture visible but restrained
- Center of frame: opened {BOX_COLOR} {BOX_STYLE} box with lid resting to the left, soft natural shadow beneath at 135 degrees, 30px blur, 20% opacity
- Inside the box: {PRODUCT_HERO_VISUAL} nestled into white tissue paper that has been folded open, the product is partially revealed (70% visible), tissue paper creates soft wrinkles and volume
- To the right of the box: handwritten thank-you card in natural cursive script, legible text "{CARD_MESSAGE_PT}" written in navy pen ink on warm cream paper, slight curl on one corner
- Draped around or beside: {ACCENT_DETAIL} (e.g., satin ribbon in coral color, small dried flower sprig, brass seal stamp)
- Optional top-left: short serif headline "{HEADLINE_PT}" in navy blue #0A0A0A Playfair Display Bold, subtle placement
- Bottom-right: small {BRAND_NAME} logo in gold foil effect
- Lighting: soft natural daylight from upper-left window at 45 degrees, warm golden tone in highlights, no hard shadows, dreamy editorial quality

STYLE:
- Kinfolk magazine / Cereal magazine editorial aesthetic (slow lifestyle, sensory, uncluttered)
- All text elements (card + headline) use natural handwriting for the card and elegant serif for headline with correct spelling mandatory
- Product feels cared for, ceremony of opening, not commerce
- Warm neutral palette, one soft accent color max
- No visible price, no CTA button, no aggressive promotional elements
- Photographic realism with food photography depth of field (f/2.8 feel)
- Mobile-first: the moment must be readable at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Opened box with product peeking through tissue paper
2. Handwritten card with readable message
3. Surface/background texture
4. Accent detail (ribbon/flower)
5. Optional headline
6. Brand logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical-friendly scene:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-25%): breathable empty surface with optional headline
- Middle-main (25-75%): tighter framing of box + product + card, scene compressed vertically but retaining all elements, camera angle more top-down
- Lower (75-88%): tagline "{TAGLINE_PT}" in serif centered + optional minimal CTA
- Bottom: logo (can be cropped)

Everything else (surface, lighting, props, editorial aesthetic) identical to base.
```

### Override 16:9 (Masthead/Taboola Wide)

```
Replace COMPOSITION with horizontal narrative layout:
- Left 40%: opened box with tissue paper revealing product
- Center 30%: product closer up or accent detail (ribbon, card edge)
- Right 30%: full handwritten card, readable message, with small brand seal beneath
- Connective soft shadows flow between elements
- Optional serif headline in upper-left

Everything else (surface, lighting, editorial aesthetic) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black supplement jar with gold embossed logo, partially wrapped in white tissue paper"` |
| `SURFACE_MATERIAL` | sim | — | `"natural oak wood surface with subtle grain"` |
| `BOX_COLOR` | sim | — | `"matte black with gold embossed logo"` |
| `BOX_STYLE` | sim | — | `"rigid luxury packaging box with magnetic closure"` |
| `CARD_MESSAGE_PT` | sim | — | `"Obrigada por fazer parte dessa jornada. — Equipe Douravita"` |
| `ACCENT_DETAIL` | sim | — | `"coral satin ribbon draped around the box corner, small sprig of dried lavender"` |
| `HEADLINE_PT` | não | — | `"A experiência começa aqui"` |
| `TAGLINE_PT` | não | — | `"Longevidade cuidada em cada detalhe"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium-ceremonial"` (premium-ceremonial/artisan/lifestyle) |
| `TONE` | sim | `"editorial-warm"` | `"editorial-warm"` / `"quiet-luxury"` / `"artisan-handmade"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (brand-building warm):**
```
Cada pote de Douravita chega assim: caixa fechada com imã, papel de seda, cartão escrito à mão.

Não é frescura. É o mínimo quando a gente tá pedindo pra você investir na sua longevidade.

Pedir agora → link na bio.
```

**Primary Text — Variação B (UGC bait):**
```
"Cheguei em casa achando que era só pote. Tava um ritual dentro da caixa." — Mariana, 52, SP.

Todo Douravita vai assim. Cada um. Porque a experiência importa desde antes do primeiro scoop.

Marca @douravita quando receber o seu 💛
```

**Primary Text — Variação C (quiet luxury):**
```
O primeiro contato com o produto conta.

É por isso que cada Douravita chega em caixa rígida com papel de seda e cartão escrito — não um encaixotado qualquer do Correios.

Detalhes que você só descobre depois que confiou.
```

**Título do anúncio (headline):**
- A: `Cada Douravita chega assim`
- B: `A experiência começa aqui`
- C: `Longevidade no detalhe`

## Variações A/B do Formato

1. **V1 — Flat lay top-down puro:** câmera 90° acima, todos os elementos organizados simétricos em composição flat lay clássica. Mais editorial revista, menos "momento capturado" — bom para hero imagem de site.
2. **V2 — Mão segurando produto:** adiciona mão humana (bem manicured, anel discreto) retirando o produto da caixa. Humaniza a cena, adiciona escala — melhor para audiência feminina / beauty.
3. **V3 — Stills múltiplos (tríptico):** divide o frame em 3 painéis — caixa fechada | caixa abrindo | cartão na mão. Narrativa sequencial em uma única imagem, funciona bem em feed.

## Compliance (BR)

- **CDC:** a experiência mostrada no ad deve ser a experiência real. Se a embalagem real é genérica, não criar ad com caixa premium — cliente-frustração vira propaganda enganosa.
- **Meta Ads:** formato lifestyle tem baixíssimo risco de policy — um dos mais aprovados. Cuidar apenas se o cartão manuscrito contiver claim terapêutico ("vai curar sua dor") — aí bloqueia.
- **Produto saúde (Douravita):** tom emocional é ok ("confiança na sua longevidade") mas evitar promessa médica ("vai acabar com sua fadiga"). Card de agradecimento é espaço seguro se fala de jornada/cuidado, não de cura.

## Export Specs

- Formato: JPG 94% (preferido — arquivos naturais com muito detalhe fotográfico comprimem bem) ou PNG se precisar transparência (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F429-{produto}-unboxing-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Logo grande da marca em vetor (manter pequeno/foil no template)
- QR code
- URL / short link em tipografia sutil
- Selos regulatórios (ANVISA) — se necessário, em rodapé minimalista
- Micro-copy legal se o post incluir claim específico
- Watermark "feito à mão" se for série limitada

## Erros Comuns

1. **Cena poluída de produtos:** mais de 2-3 itens no frame mata a atenção do hero. Manter simplicidade — caixa, produto, cartão, 1 accent. Sinal de pensamento curatorial.
2. **Cartão com texto ilegível:** caligrafia bonita mas impossível de ler ≠ experiência. Modelo pode gerar caligrafia fictícia — revisar e refazer se texto não estiver legível em thumbnail.
3. **Headline comercial ("50% OFF"):** formato é brand-building, não conversão direta. Incluir preço ou desconto grande quebra o código visual de "experiência" e vira anúncio promo genérico.
