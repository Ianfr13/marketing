---
id: F387
template_version: 2.0
name: Sensory Appeal / Multi-Sensory
category: Lifestyle
subcategory: Brand & Sensory
industry: food
ad_type: static
angles: [sensorial, desejo, apelo-gustativo, craving]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, desire-building, food-beverage, lifestyle]
avoid_for: [b2b-enterprise, tech-saas, austere-minimal]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,               name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,            name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,        name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,            name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,               name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,            name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,        name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network",  aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_feed_square,   name: "Taboola Square",         aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: yt_masthead,           reason: "Wide dilui close-up sensorial" }
    - { id: gdn_leaderboard,       reason: "728x90 — textura/splash ilegíveis" }
    - { id: gdn_mobile_banner,     reason: "320x50 — idem" }
    - { id: gdn_large_mobile,      reason: "320x100 — idem" }
    - { id: fb_right_column,       reason: "Thumbnail mata o detalhe sensorial" }
funnel_stage_primary: tofu
---

# Sensory Appeal / Multi-Sensory

Anúncio estático hyper-close em um momento sensorial do produto: gotas, vapor, textura, corte, splash, brilho. Ativa craving visual antes de qualquer argumento racional. Food & beverage usa muito, mas funciona para qualquer produto com textura palpável (cremes, cápsulas, tecidos).

## Psicologia

- **Imagery gustativa/tátil:** imagens hiper-detalhadas ativam córtex sensorial (neurologia do craving) — viewer "sente" antes de decidir.
- **Escassez de atenção:** detalhe macro é raríssimo no feed — cérebro registra como novidade, pausa o scroll.

## Visual DNA

**Paleta (uso exato):**
- Fundo: tom orgânico sutil (#E8DDD0 bege, #2C1810 chocolate, #FFF9E6 creme) contrastando com produto
- Destaque: gotas/reflexos em branco puro #FFFFFF ou dourado #E8B923
- Produto: cores saturadas +15% do natural
- Texto: mínimo, branco ou preto contrastado

**Tipografia:**
- Headline: Serif suave (Cormorant, EB Garamond) — sensorial, não promocional
- Body: Inter Light
- Tamanhos: headline 36-44pt (texto é secundário ao visual)

**Iluminação:** hard sidelight 60°, especular forte nas gotas/reflexos, rim light para separar produto do fundo. Sombras blur 12px 35% opacidade.

**Fundo:** raso, bokeh suave. 3% grain para foto food-editorial.

**Saturação:** alta no produto (apetite), baixa no entorno.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**
1. Close-up macro do produto (80% do frame) com detalhe sensorial dominante (gota, corte, textura)
2. Headline curto num canto discreto (4-6 palavras)
3. Logo micro no outro canto
4. Sem CTA (formato desperta desejo, não vende)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: topo 250px, base 250px
- 15-85%: macro vertical do produto, detalhe dominante
- 85-90%: headline centralizado
- 90-92%: logo

**16:9:** NÃO SUPORTADO. Wide perde a intimidade sensorial. Para 16:9 use formato tabletop dedicado.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a hyper-sensory macro product ad in {ASPECT_RATIO} aspect ratio showcasing {SENSORY_DETAIL} of {PRODUCT_NAME}.

COMPOSITION (macro close-up layout):
- Subject: extreme close-up photorealistic shot of {PRODUCT_HERO_VISUAL} occupying 80% of frame, {SENSORY_DETAIL} dominant — water droplets beading on surface, steam rising, honey drizzle flowing, capsule gel texture, coffee crema forming, powder puff in motion
- Lighting: hard sidelight at 60 degrees creating strong specular highlights on droplets/reflections, rim light separating product from background, shadows blur 12px 35% opacity
- Background: shallow depth of field, soft organic tone {BG_COLOR}, 3% film grain, bokeh gradient
- One corner: short serif headline "{HEADLINE}" in Cormorant 36pt, max 4 words
- Opposite corner: micro brand mark "{BRAND_NAME}" 4% width

STYLE:
- Food-editorial photography, Bon Appétit / Kinfolk reference
- Macro lens feel (100mm, f/2.8), sharp focus on sensory detail
- Saturation boost +15% on product, desaturated background
- Evokes tactile/gustatory response within 0.5 seconds
- All text elements use solid flat colors with correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Sensory detail (droplet, texture, motion)
2. Product surface
3. Headline
4. Brand mark

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical macro:
- Safe zones: avoid top 250px and bottom 250px
- 15-85%: vertical macro close-up with sensory detail dominant
- 85-90%: serif headline centered, max 5 words
- 90-92%: brand mark centered
Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Colágeno Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"golden powder scoop mid-pour"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"organic"` / `"editorial"` |
| `SENSORY_DETAIL` | sim | — | `"cascading powder catching side-light"` |
| `BG_COLOR` | sim | — | `"warm beige #E8DDD0"` |
| `HEADLINE` | sim | — | `"Sentir antes de tomar."` |
| `BRAND_NAME` | sim | `"Douravita"` | `"Douravita"` |
| `TONE` | sim | `"sensory"` | `"sensory"` / `"quiet"` / `"luxurious"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#0F766E"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (sensorial):**
```
Algumas coisas a gente sente antes de saber.

Colágeno Douravita — sabor neutro, textura sedosa, dissolve em qualquer bebida sem grumos.

Pra quem não aguenta mais suplemento que parece castigo.
```

**Primary Text — Variação B (comparativo):**
```
Colágeno que empedra é o padrão do mercado.

O nosso dissolve em 3 segundos — testado em água gelada, morna e suco.

Douravita. Experiência primeiro.
```

**Primary Text — Variação C (curta):**
```
Fecha o olho. Imagina colágeno que dissolve liso e não tem gosto.

Abre o olho. É esse.
```

**Título do anúncio (headline):**
- A: `Dissolve em 3 segundos`
- B: `Sem grumo, sem gosto`
- C: `Sensorial primeiro`

## Variações A/B do Formato

1. **V1 — Steam/vapor:** substitua gotas por vapor subindo (café, infusão). Evoca warmth, bom para produtos quentes.
2. **V2 — Splash dinâmico:** líquido em movimento de colisão (alta velocidade shutter). Mais energético, menos contemplativo.
3. **V3 — Freeze frame:** produto suspenso em queda com partículas congeladas no ar. Cinema commercial feel, alto impacto.

## Compliance (BR)

- **CDC Art. 37:** imagem sensorial não pode induzir a crer em sabor/efeito que não corresponda ao produto real.
- **Meta Ads:** geralmente aprovado; se for alimento/suplemento, evitar gotas que sugiram leite/medicamento líquido se não for.
- **ANVISA:** suplemento — evitar imagem que confunda com alimento ou medicamento.

## Export Specs

- Formato: JPG 90% (food-photography ideal) ou PNG
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F387-{produto-slug}-{variante}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo refinado final
- URL / short link
- Selos regulatórios (ANVISA)
- Informação nutricional
- QR code
- Botão CTA com seta

## Erros Comuns

1. **Macro sem detalhe:** close-up liso e chapado não ativa sensorial. Precisa de gota, textura, movimento — algo que prometa toque/gosto.
2. **Saturação excessiva:** ultra-saturado parece falso/edit. Natural +15% preserva credibilidade.
3. **Texto grande:** se a headline é grande, mata o macro. Texto é legenda de museu — pequeno, elegante, silencioso.
