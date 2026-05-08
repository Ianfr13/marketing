---
id: F408
template_version: 2.0
name: Entrega Expressa / Loggi
category: Brasil & LATAM
subcategory: Logística & Delivery
industry: multi
ad_type: static
angles:
- entrega-rapida
- urgencia
- prova-operacional
- diferencial-competitivo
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
- capital-metropolitan
- remarketing-carrinho
- bofu
avoid_for:
- interior-remoto
- cold-audience-nacional
- entrega-lenta-real
event_tags:
- natal
- dia-das-maes
- black-friday
- ultima-hora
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
    reason: Native — relógio de urgência e CTA agressivo reprovados
  - id: taboola_feed_square
    reason: Native — timer viola editorial
  - id: taboola_midarticle
    reason: Native feel incompatível
  - id: yt_masthead
    reason: 16:9 — elemento de velocidade/movimento se perde
  - id: gdn_leaderboard
    reason: 728x90 — produto + timer + CTA não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — insuficiente
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — motion lines ilegíveis
template_color_defaults:
  BG_PRIMARY: '#FEDE00'
  BG_SECONDARY: '#FF6B35'
  BADGE_BG: '#E63946'
  BADGE_TEXT: '#FFFFFF'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, tilted 15 degrees
  on Y-axis suggesting forward motion, hard key light from top-left at 45 degrees,
  polished specular highlight, drop shadow at 45 degrees angle 14px soft blur 30%
  opacity, 5-7 horizontal curved motion lines trailing behind the product in slightly
  darker yellow
---

# Entrega Expressa / Loggi

Estático que destaca entrega rapidíssima via parceiros logísticos brasileiros (Loggi, Uber Direct, Rappi, moto-boy). Visual de movimento — motion blur, motoboy estilizado, relógio de contagem regressiva. Usar para converter carrinho abandonado por prazo e capturar compra por urgência real ("peço agora, chega hoje").

## Psicologia

- **Urgência operacional real:** "entrega em 2h" é percepção-física (o cérebro já imagina o produto chegando) e reduz fricção de espera — converte carrinho abandonado em até 40%.
- **Diferencial competitivo:** entrega rápida é um dos fatores TOP 3 de decisão em e-commerce BR. Comunicação visual explícita da velocidade vira argumento de venda.

## Visual DNA

**Paleta (uso exato):**
- Fundo: amarelo-Loggi (#FEDE00) ou laranja-movimento (#FF6B35) ou azul-Uber (#000000 com acentos azul/verde)
- Texto principal: preto (#0A0A0A) sobre amarelo
- Destaque de tempo: vermelho (#E63946) para urgência
- CTA: preto sólido com texto branco/amarelo

**Tipografia:**
- "X HORAS" ou "HOJE": sans-serif ultra-bold condensada (Anton, Impact) em caixa alta — elemento gigante
- Headline: Montserrat Bold
- Body/CTA: Inter SemiBold

**Iluminação do produto:** key light 45° top-left, luz hard para bordas afiadas, specular polido. Drop shadow 45°, blur 14px, preto 30%. Motion lines atrás do produto (5-7 linhas horizontais levemente curvas em mesma direção). Produto inclinado 15° sugerindo movimento para frente.

**Fundo:** amarelo chapado com 10% noise + motion blur horizontal ao redor do produto. Opcional: ícone estilizado de moto/motoboy ou silhueta de entregador ao fundo (baixa opacidade). Linhas de velocidade partindo da direita.

**Saturação:** alta, tom de "anúncio de app de delivery".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Produto hero à direita-centro (40%), inclinado 15°, com motion lines atrás
2. Bloco GIGANTE à esquerda: "EM 2 HORAS" ou "HOJE MESMO" em tipografia preta maciça
3. Selo circular top-right em vermelho: "ENTREGA EXPRESSA" ou "LOGGI"
4. Headline secundário top-left: "PEÇA ATÉ 16h"
5. Ícone de moto/motoboy estilizado baixa opacidade ao fundo
6. CTA preto retangular na base com texto amarelo
7. Microcopy de regras ("*CEPs capital SP/RJ/BH")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-20%: selo expressa + headline "PEÇA ATÉ 16h"
- 20-50%: Produto hero centralizado com motion lines horizontais
- 50-78%: Bloco gigante de tempo "EM 2 HORAS" em centro
- 78-90%: CTA full-width preto com texto amarelo
- 90-100%: regras de CEP

**16:9:** NÃO SUPORTADO. Elemento de velocidade depende de vertical/quadrado. Redirecionar para F121 em placements wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an express-delivery ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} featuring rapid Brazilian delivery.

COMPOSITION (horizontal layout):
- Background: bright flat {BG_PRIMARY} (or {BG_SECONDARY} alternative) with subtle 10% noise and horizontal motion blur streaks emanating from the right side, faint stylized motorcycle courier icon silhouette in low opacity 15% at the lower-background
- Right-center (40% width): {HERO_SCENE}
- Left-center: massive text "{DELIVERY_TIME}" (e.g. "EM 2 HORAS" or "HOJE MESMO") in black ultra-bold condensed uppercase sans-serif (Anton / Impact style), solid flat black, occupying 40% of image height
- Top-right corner: circular red badge {BADGE_BG} with {BADGE_TEXT} bold text "{DELIVERY_BADGE}" (e.g. "EXPRESSA" / "LOGGI"), rotated -8 degrees
- Top-left: secondary headline "{SECONDARY_HEADLINE}" (e.g. "PEÇA ATÉ 16h") in black Montserrat Bold uppercase, max 2 lines
- Bottom center: solid {CTA_BG} rectangular CTA button with yellow bold text "{CTA_TEXT}"
- Bottom micro-text: "*{REGION_RULES}" (e.g. "CEPs capital SP/RJ/BH") in black Inter Regular

STYLE:
- High-energy, motion-centric, delivery-app aesthetic
- Sense of speed must be visible (motion lines, tilt, courier silhouette)
- All text solid flat colors with correct spelling mandatory
- Only hero product has photographic lighting — everything else flat
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Delivery time text
2. Product hero with motion lines
3. Express badge
4. Secondary headline
5. CTA
6. Courier silhouette (can be cropped)
7. Region rules

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-20%): express badge + secondary headline
- Middle-upper (20-50%): product hero centered with horizontal motion lines behind
- Middle-lower (50-78%): giant delivery time text "{DELIVERY_TIME}" centered
- Lower (78-90%): full-width black CTA button with yellow text
- Bottom (90-100%): region rules micro-text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, 300g supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"urgent-modern"` (urgent-modern/premium/playful) |
| `DELIVERY_TIME` | sim | — | `"EM 2 HORAS"` / `"HOJE MESMO"` / `"EM 24H"` |
| `DELIVERY_BADGE` | sim | — | `"EXPRESSA"` / `"LOGGI"` / `"HOJE"` |
| `SECONDARY_HEADLINE` | sim | — | `"PEÇA ATÉ 16h\nRECEBE HOJE"` |
| `REGION_RULES` | sim | — | `"CEPs capital SP/RJ/BH"` |
| `TONE` | sim | `"urgente-direto"` | `"urgente-direto"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"PEDIR AGORA"` | `"QUERO HOJE"` / `"COMPRAR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BG_COLOR_OVERRIDE` | não | `"#FEDE00"` | `"#FF6B35"` (laranja) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (urgência operacional):**
```
Pediu até 16h, treinou hoje.

Creatina Douravita 300g com entrega expressa Loggi em SP, RJ e BH — chega em 2 horas.
Pote de 90 dias, pureza testada.
```

**Primary Text — Variação B (problema/solução):**
```
Acabou a creatina na sexta de noite? Relaxa.

Creatina Douravita 300g com entrega em 2h pela Loggi. Pedido até 16h, recebe no mesmo dia.
```

**Primary Text — Variação C (direta):**
```
Entrega em 2 horas em SP, RJ e BH.

Creatina Douravita 300g, R$ 89, pureza testada. Treino de hoje salvo.
```

**Título do anúncio (headline):**
- A: `Entrega em 2h`
- B: `Pediu, recebe hoje`
- C: `Loggi Expresso`

## Variações A/B do Formato

1. **V1 — Timer Countdown:** adicionar relógio de contagem regressiva grande ("Faltam 02:47 para pedir com entrega hoje") em vez do bloco "EM 2 HORAS". Mais urgência, menor fidelidade operacional.
2. **V2 — Mapa com Região:** fundo vira mapa estilizado do Brasil com pontos destacando cidades com entrega expressa. Menos urgência, mais cobertura percebida.
3. **V3 — Courier Protagonista:** moto-boy estilizado entra em primeiro plano (ilustração vetorial) ao lado do produto. Humaniza a entrega, bom para classe C.

## Compliance (BR)

- **CDC Art. 37:** prazo de entrega prometido é obrigação vinculante; se não entregar em 2h, cliente pode pedir restituição + indenização. Só anunciar se SLA real da Loggi/parceiro existir.
- **Meta Ads:** urgência "HOJE" é ok se operacionalmente verdadeiro. Falso timer (contagem que reinicia) é reprovado.
- **Produto saúde (Douravita):** ANVISA neutro — formato foca logística. Evitar combinar "entrega rápida" com claim de eficácia ("receba hoje e sinta amanhã").

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F408-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo oficial Loggi/Uber Direct/Rappi (SVG)
- Logo da marca Douravita
- Selos regulatórios
- QR code / mapa de cobertura real
- URL/short link
- Seta/ícone de CTA
- Termos legais com SLA real e CEPs elegíveis

## Erros Comuns

1. **Prometer prazo que não é cumprido:** SLA anunciado vira obrigação contratual. Procon e Meta flagram se reclamações aumentam.
2. **Motion lines excessivos:** mais de 10 linhas atrás do produto criam ruído visual que derrota a clareza. 5-7 linhas, sutis.
3. **Sem recorte de região:** "entrega em 2h" genérico em campanha nacional frustra audiência do interior. Sempre especificar CEPs elegíveis.
