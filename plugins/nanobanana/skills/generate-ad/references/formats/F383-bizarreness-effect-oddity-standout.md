---
id: F383
template_version: 2.0
name: Bizarreness Effect / Oddity Standout
category: Lifestyle
subcategory: Attention & Scroll-Stopping
industry: multi
ad_type: static
angles:
- curiosidade
- estranhamento
- memoria
- viral
funnel_stages:
- tofu
funnel_stage_primary: tofu
audience_temp:
- cold
complexity: 3
text_heavy: false
generation_steps: 1
best_for:
- brand-awareness
- scroll-stopping
- viral
- cold-audience
avoid_for:
- bofu-direto
- luxo-premium
- b2b-conservador
event_tags: []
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
    reason: Native — imagem bizarra quebra tom editorial
  - id: taboola_feed_square
    reason: Native — estranhamento viola diretrizes
  - id: taboola_midarticle
    reason: Native — idem
  - id: yt_masthead
    reason: Wide dilui surpresa visual
  - id: gdn_leaderboard
    reason: 728x90 — detalhe bizarro ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — idem
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Thumbnail mata a oddity
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, crisp studio lighting
  with hard specular highlights and short drop shadow blur 12px 40% opacity
template_text_defaults:
  BG_COLOR: 'hot pink #FF4D6D'
  BRAND_NAME: Douravita
  ODDITY_DESCRIPTION: a single goldfish swimming impossibly through the air around
    the bottle
---

# Bizarreness Effect / Oddity Standout

Anúncio que intencionalmente coloca um elemento estranho, improvável ou surreal para quebrar o padrão de feed. O cérebro humano grava melhor o que foge do esperado — este formato explora isso para brand awareness em audiência fria.

## Psicologia

- **Efeito bizarreness:** elementos incongruentes recebem processamento de memória extra (McDaniel & Einstein) — o feed-scroll para involuntariamente.
- **Curiosity gap:** oddity cria pergunta implícita ("por quê?") que força o viewer a ler o copy.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cor chapada saturada (#FF4D6D rosa-choque, #00C896 verde-gritante, #FFCE00 amarelo-alerta)
- Oddity element: contrasta com fundo (ex: pote flutuando em laranja num fundo rosa)
- Texto: branco #FFFFFF ou preto #0A0A0A caixa alta
- Produto: cor natural, preservada

**Tipografia:**
- Headline: sans-serif impactante (Druk, Archivo Black, Impact)
- Body: Inter Bold
- Tamanho headline: 52-72pt caixa alta

**Iluminação do produto/elemento:** luz studio hard, specular forte, sombra curta abaixo blur 12px 50% opacidade. Iluminação do ambiente bizarro: impossível/contraditória (luz vinda de ângulos ilógicos, sombras que não combinam).

**Fundo:** sólido chapado ou gradiente de 2 cores impossíveis. Sem textura (a oddity é o detalhe).

**Saturação:** máxima. Rivalizando com o feed saturado, precisa competir.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Produto hero no centro em posição improvável (flutuando, rodeado por objetos incongruentes, num cenário surreal)
2. Elemento bizarro claramente visível (peixe dentro do pote, mão gigante segurando, nuvem saindo da embalagem)
3. Headline pequeno curto no rodapé: cria contraste entre imagem louca e texto sóbrio
4. Logo canto inferior
5. Sem CTA visual (formato é TOFU, curiosidade leva ao perfil)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: topo 250px, base 250px
- 15-80%: cena bizarra dominante, vertical
- 80-90%: headline curto centralizado
- 90-95%: logo

**16:9:** NÃO SUPORTADO. Wide dilui o estranhamento — formato depende de frame fechado para impacto. Use formato específico de awareness wide (F400 ou dedicated).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a surreal scroll-stopping ad in {ASPECT_RATIO} aspect ratio featuring {PRODUCT_NAME} in a bizarre and unexpected scene.

COMPOSITION (horizontal layout):
- Background: solid flat saturated color {BG_COLOR} or impossible two-color gradient, zero texture
- Center: {HERO_SCENE}
- Bizarre element: {ODDITY_DESCRIPTION} — floating jar, oversized hand holding product, product surrounded by incongruent objects (fish, clouds, antique clock, dripping honey), impossible physics
- Lighting contradiction: product lit conventionally while oddity element lit from illogical angle — intentional break of physics
- Bottom-center or bottom-left: short sober headline "{HEADLINE}" in heavy sans-serif (Druk/Archivo Black style), max 4 words, solid flat color contrasting background
- Bottom-right: brand mark "{BRAND_NAME}" small 6% width

STYLE:
- Surreal editorial photography, Maurizio Cattelan / Magritte / MSCHF reference
- Maximum color saturation, hyper-clean, zero photorealistic noise in background
- The oddity must be visually clear within 0.3 seconds of scroll
- Tone is deadpan — image is weird but text is dry/quiet, contrast creates tension
- All text elements use solid flat colors with correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Oddity element
3. Headline
4. Brand mark

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-80% of frame: vertical surreal composition with product and {ODDITY_DESCRIPTION}, background color full-bleed
- 80-88%: short headline centered
- 88-92%: brand mark centered
Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with gold label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"surreal"` / `"deadpan"` |
| `BG_COLOR` | sim | — | `"hot pink #FF4D6D"` / `"alert yellow #FFCE00"` |
| `ODDITY_DESCRIPTION` | sim | — | `"product floating with a single goldfish swimming around it"` |
| `HEADLINE` | sim | — | `"Funciona. (Sério.)"` |
| `BRAND_NAME` | sim | `"Douravita"` | `"Douravita"` |
| `TONE` | sim | `"deadpan"` | `"deadpan"` / `"absurd"` / `"surreal"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#0F766E"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (absurda direta):**
```
A gente ia fazer um anúncio sério.

Mas aí pensamos: ninguém olha mesmo.

Então: creatina Douravita. 300g. Pura. Testada em laboratório. R$ 89.

Obrigado pela atenção (e pelo peixinho).
```

**Primary Text — Variação B (curiosidade):**
```
Não, o peixe não é grátis.

Mas a creatina Douravita sim — no primeiro pedido, com cupom PEIXINHO.

(É promo de verdade. A gente só é meio estranho mesmo.)
```

**Primary Text — Variação C (curta):**
```
Se você leu até aqui, a gente venceu o algoritmo.

Douravita. Creatina premium. Sem frescura (exceto esse peixe).
```

**Título do anúncio (headline):**
- A: `Funciona. (Sério.)`
- B: `O peixe é opcional`
- C: `Creatina premium. E um peixe.`

## Variações A/B do Formato

1. **V1 — Fundo amarelo + mão gigante:** substitua o peixe por mão humana gigante segurando o pote em escala errada. Mesma mecânica de oddity.
2. **V2 — Body horror leve:** produto "crescendo" raízes ou folhas de vegetal. Cria sensação orgânica-bizarra — ótimo para nicho saúde natural.
3. **V3 — Produto no lugar errado:** pote num prato de comida, dentro de uma mala, no assento de carro. Oddity sutil, humor seco.

## Compliance (BR)

- **CDC Art. 37:** surrealismo não pode induzir propriedade irreal ao produto ("voa sozinho" não implica que o suplemento voe).
- **Meta Ads:** imagens muito surreais podem ser reprovadas se confundirem viewer sobre o que é real/produto. Manter produto clearly identifiable.
- **ANVISA:** evitar oddity que implique efeito milagroso (pessoa flutuando após tomar o suplemento = reprovação).

## Export Specs

- Formato: PNG (preferido, cores chapadas) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F383-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo refinado final
- URL / short link
- Selos regulatórios (ANVISA)
- Termos legais
- QR code
- Botão CTA com seta

## Erros Comuns

1. **Oddity fraca:** se a estranheza precisa ser explicada, não funciona. Teste: mostre a imagem 0.3s a um estranho — ele deve rir, arregalar o olho ou franzir a testa.
2. **Muitos elementos bizarros:** empilhar 5 oddities gera ruído, não curiosidade. Uma oddity clara + produto sóbrio = recall.
3. **Tom publicitário no copy:** se a imagem é absurda e o copy é "descubra os benefícios incríveis", mata o humor. Copy deadpan amplifica.
