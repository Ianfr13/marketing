---
id: F221
template_version: 2.0
name: Diet / Restriction Friendly
category: Food & Beverage
subcategory: Inclusivity & Dietary Positioning
industry: food
ad_type: static
angles:
- inclusao
- seguranca
- lifestyle
- diferenciacao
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
- brand-awareness
- nicho-dietetico
- lead-gen
- social-proof
avoid_for:
- premium-luxo-geral
- b2b-enterprise
- bofu-urgente
event_tags:
- launch
- seasonal
- health-month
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — badges dietéticos parecem promocionais
  - id: taboola_feed_square
    reason: Native — visual agressivo viola diretriz
  - id: taboola_midarticle
    reason: Native — selos de dieta parecem retail packaging
  - id: yt_masthead
    reason: 16:9 não comporta stack vertical de 4+ badges
  - id: gdn_leaderboard
    reason: 728x90 — selos ficam ilegíveis
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — lista de restrições fica pixelada
template_color_defaults:
  BG_PRIMARY: '#87A96B'
  BADGE_BG: '#FFFFFF'
  BADGE_TEXT: '#10B981'
  BADGE_TEXT_2: '#064E3B'
  TEXT_PRIMARY: '#064E3B'
  CTA_BG: '#10B981'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, resting on a rustic
  plate or natural wooden surface, natural daylight 5500K key light from top-left
  at 45 degrees with large soft diffuser, bright fill eliminating shadows for clean
  wellness look, contact shadow at 50 degrees with 20% opacity soft blur, colors natural
  and unsaturated
---

# Diet / Restriction Friendly

Anúncio estático que posiciona o produto como compatível com restrições alimentares populares (vegano, sem glúten, low-carb, keto, sem lactose) usando badges verticais ao lado do prato hero. Usar para capturar nichos dietéticos específicos que pesquisam ativamente "produtos [restrição] friendly" e para remover barreiras de audiência morna com alergias.

## Psicologia

- **Redução de fricção:** público com restrição alimentar carrega ansiedade por ingredientes ocultos; badges visíveis em checklist resolvem objeção antes do clique.
- **Identidade de grupo:** "vegano", "sem glúten", "keto" são identidades auto-atribuídas — ver a marca "se declarar" aliada gera afinidade instantânea.

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde-oliva suave (#87A96B) ou bege natural (#E8DFCA) — tom "wellness"
- Produto hero: cores naturais, iluminação fresca
- Badges: círculos brancos (#FFFFFF) com borda verde (#10B981) 3px
- Ícones de badge: verde escuro (#064E3B)
- Texto principal: verde escuro (#064E3B) ou preto soft (#1A1A2E)
- Accent: amarelo mostarda (#D4A017) para CTA secundário

**Tipografia:**
- Headline: Poppins SemiBold, 42pt
- Nome dos badges: Inter Bold, 16pt uppercase letter-spacing 0.08em
- Nome do produto: Playfair Display Regular, 36pt
- CTA: Poppins Bold, 22pt

**Iluminação do produto:** key light natural "daylight" 5500K a 45° top-left, muito **soft light** com difusor grande (estilo "food magazine saudável"). Fill luminoso cobre sombras para visual limpo. Contact shadow: ângulo 50°, blur 40px, preto 20%. Evitar contraste alto — estética wellness pede luz plana.

**Fundo:** cor sólida com leve variação orgânica (textura de papel reciclado 3-5%). Opcional: folhas/ervas discretas nos cantos.

**Saturação:** produto e fundo em saturação natural; badges verde-branco se destacam por contraste de hue, não de saturação.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Produto hero à esquerda-centro (50% largura), sobre prato rústico ou superfície natural
2. Coluna vertical de 4 badges circulares à direita (cada ~120px diâmetro) com ícone + label
3. Top: headline curta em 2 linhas centralizada sobre toda largura
4. Nome do produto em serif abaixo dos badges ou sobreposto ao produto
5. Base: CTA retangular verde #10B981 com texto branco
6. Opcional: micro-badge ANVISA/selo certificador no rodapé

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: Headline "SEM GLÚTEN. SEM LACTOSE. SEM COMPROMISSO."
- 15-55%: Produto hero centralizado
- 55-75%: Row horizontal de 4 badges alinhados (ou grid 2x2)
- 75-88%: Nome do produto em serif
- 88-96%: CTA verde full-width

**16:9:** NÃO SUPORTADO. Stack vertical de 4 badges + produto hero colapsa em formato wide. Usar F220 (Menu Showcase) se precisar horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean wellness-focused Diet / Restriction Friendly ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout with badges):
- Background: soft olive {BG_PRIMARY} (or natural beige {BG_COLOR}) with subtle 3-5% recycled paper texture, no banding
- Center-left (50% width): {HERO_SCENE}
- Right column: vertical stack of 4 circular {BADGE_BG} badges with 3px {BADGE_TEXT} borders, diameter ~120px, each badge contains a minimalist {BADGE_TEXT_2} icon at center and a small label beneath — badges represent: {BADGE_1}, {BADGE_2}, {BADGE_3}, {BADGE_4}
- Top-center: headline "{HEADLINE}" in Poppins SemiBold, {TEXT_PRIMARY}, max 2 lines, lowercase-friendly
- Beneath the product: product name "{PRODUCT_NAME}" in Playfair Display serif, dark green
- Bottom: rectangular CTA button in {CTA_BG} with white bold text "{CTA_TEXT}", rounded corners 12px, clean typography only
- Optional herb/leaf decoration elements in the corners, tiny and subtle

STYLE:
- Wellness / organic food magazine aesthetic, fresh and trustworthy
- All text elements use solid flat colors with correct spelling mandatory
- Badges look like certification seals, NOT promotional stickers
- Product looks natural, not overproduced
- Scroll-stopping: green + white badge pattern is readable at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Four badges column
3. Headline
4. Product name
5. CTA button
6. Corner decorations

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): Headline "{HEADLINE}" centered, dark green Poppins SemiBold
- Upper-middle (20-55%): Product hero centered and enlarged, same lighting specs, resting on rustic surface
- Middle (55-75%): Horizontal row of 4 circular badges {BADGE_1}, {BADGE_2}, {BADGE_3}, {BADGE_4} evenly spaced (OR 2x2 grid if text too long)
- Lower-middle (75-86%): Product name "{PRODUCT_NAME}" in Playfair serif centered
- Bottom (86-94%): CTA full-width green button with white text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with gold label on wooden board, creatine scoop beside it with fresh leaves"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (food/supplement/beverage) |
| `PRODUCT_STYLE` | sim | `"natural"` | `"natural"` / `"minimalist"` / `"premium"` |
| `HEADLINE` | sim | — | `"SEM GLÚTEN. SEM LACTOSE. SEM COMPROMISSO."` |
| `BADGE_1` | sim | — | `"SEM GLÚTEN"` (com ícone "gluten-free") |
| `BADGE_2` | sim | — | `"VEGANO"` (com ícone de folha) |
| `BADGE_3` | sim | — | `"SEM LACTOSE"` (com ícone de gota riscada) |
| `BADGE_4` | sim | — | `"LOW CARB"` (com ícone fitness) |
| `BG_COLOR` | sim | `"#87A96B"` | `"#E8DFCA"` (bege natural) |
| `TONE` | sim | `"wellness"` | `"wellness"` / `"scientific"` / `"friendly"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | não | `"CONHEÇA"` | `"QUERO EXPERIMENTAR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (inclusão / segurança):**
```
Creatina pura, sem atalhos. Sem glúten, sem lactose, sem açúcar, sem aditivos.

Pra quem tem restrição alimentar (ou só é cuidadoso com o que entra no corpo), a Creatina Douravita 300g foi feita com rótulo limpo e pureza laboratorial.

Leia a lista e veja.
```

**Primary Text — Variação B (transparência):**
```
O que tem na Creatina Douravita 300g?

✅ Creatina monohidratada 99,9% pura
✅ Zero glúten, zero lactose, zero açúcar
✅ Vegana e sem aditivos artificiais

É isso. Só isso.
```

**Primary Text — Variação C (identidade dietética):**
```
Você é vegano, intolerante ao glúten, low-carb ou só cuidadoso com rótulos?

A Creatina Douravita foi formulada pra caber em qualquer dieta sem abrir mão da eficácia. Pura e certificada.

Entra aí e confere a ficha técnica.
```

**Título do anúncio (headline):**
- A: `Creatina sem glúten, vegana, zero açúcar`
- B: `Rótulo limpo que você consegue ler`
- C: `Compatível com sua dieta`

## Variações A/B do Formato

1. **V1 — Fundo Bege Neutro:** troque #87A96B por #E8DFCA (bege natural). Visual mais "artisanal"/"caseiro", menos clínico. Use para marcas artesanais.
2. **V2 — Grid 2x2 de Badges:** em vez de coluna vertical de 4, usar grid 2x2 abaixo do produto. Funciona melhor em 1:1 e aumenta peso visual dos badges.
3. **V3 — Badge Único Gigante:** apenas 1 badge circular dominante (ex: "100% VEGANO") em vez de 4. Para marcas com 1 diferencial dietético principal. Leitura mais rápida.

## Compliance (BR)

- **ANVISA RDC 26/2015:** claims "sem glúten" e "sem lactose" exigem atendimento a limites legais (≤20ppm glúten; ≤100mg/kg lactose). Uso indevido é infração sanitária.
- **CDC + Art. 37:** badge "VEGANO" só pode ser usado se produto e processo inteiros são 100% livres de origem animal (incluindo filtros e cápsulas).
- **Meta Ads:** claims dietéticos não violam política, mas alegações terapêuticas ("cura celíaca", "trata intolerância") são reprovadas.

## Export Specs

- Formato: PNG para nitidez dos badges circulares (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F221-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Ícones oficiais dos selos regulatórios (SBCV vegano, SIG sem glúten, ANVISA)
- Logo da marca em miniatura (rodapé)
- Disclaimer "*consulte tabela nutricional"
- URL / short link
- Ícones vetoriais dentro dos badges (gerar badge com texto, mas ícone específico via overlay é mais limpo)
- QR code para tabela nutricional

## Erros Comuns

1. **Badges genéricos "saudável" "natural":** sem especificidade, o cérebro ignora. Usar termos concretos: "sem glúten", "vegano", "low carb".
2. **Fundo neon/colorido:** estética wellness pede paleta orgânica. Verde-oliva, bege, terracota — nunca magenta ou azul elétrico.
3. **Produto com aparência "industrial":** embalagem brilhante, plástico reflexivo destrói o posicionamento. Manter luz plana e superfície natural (madeira, linho).
