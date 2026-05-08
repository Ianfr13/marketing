---
id: F389
template_version: 2.0
name: Surprise / Unexpected Delight
category: Lifestyle
subcategory: Brand & Emotion
industry: multi
ad_type: static
angles:
- surpresa
- delight
- curiosidade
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
- viral
- scroll-stopping
- cold-audience
avoid_for:
- bofu-direto
- b2b-enterprise
- premium-serio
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
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_feed_square
    name: Taboola Square
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: yt_masthead
    reason: Wide dilui a surpresa comprimida
  - id: gdn_leaderboard
    reason: 728x90 — momento surpresa ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — idem
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Thumbnail mata o golpe visual
template_color_defaults:
  ACCENT: '#FF6B35'
  ACCENT_2: '#FFD60A'
  ACCENT_3: '#6B8E23'
  TEXT_PRIMARY: '#0A0A0A'
default_hero: photorealistic product hero {PRODUCT_HERO_VISUAL} in the act of {DELIGHT_MOMENT}
  — jar bursting with gold confetti, capsule half-open revealing sparkling interior,
  gift box mid-reveal
template_text_defaults:
  BG_COLOR: '#FFD7BA'
  BRAND_NAME: Douravita
  DELIGHT_MOMENT: abrir o pote e ver o brilho dourado das cápsulas premium
---

# Surprise / Unexpected Delight

Anúncio que monta uma expectativa visual nos primeiros milissegundos e quebra com algo delicioso/inesperado — um pote que abre como presente, uma cápsula que revela brilho colorido dentro, um produto num contexto encantador impossível.

## Psicologia

- **Dopamina por surpresa positiva (Schultz):** surpresa boa libera mais dopamina que recompensa esperada — cria memória alta e desejo de compartilhamento.
- **Gap de expectativa:** cérebro preenche rapidamente "o que devo ver" — quando você entrega algo diferente e bom, ativa atenção prolongada.

## Visual DNA

**Paleta:** Fundo cor pastel inesperada (#FFD7BA pêssego, #C8E6C9 verde menta, #B5D4FF azul-bebê); produto central natural; confetes/elementos de delight em cores primárias (#FF6B35, #FFD60A, #6B8E23).

**Tipografia:** Headline sans-serif rounded (Nunito, DM Sans) — suaviza impacto. Headline 40-52pt. Body Inter.

**Iluminação:** Soft 3-point studio, luz difusa, sombras leves blur 18px 25%. Produto em tom natural, elementos de delight com highlight especular.

**Fundo:** pastel com 3% grain sutil. Confete/partículas suspensas em 3D.

**Saturação:** média-alta — delight demanda vibração sem agressividade.

## Layout por Aspect Ratio

**1:1 / 4:5:**
1. Produto central hero em posição "revelada" (pote aberto derramando confete, cápsula partida com brilho saindo, caixa meio-aberta com surpresa)
2. Elementos delight ao redor: confetes, estrelas, partículas
3. Headline no rodapé em 1 linha curta surpreendida ("Espera aí.")
4. Logo canto inferior

**9:16:**
- Safe zones: topo 250px, base 250px
- 15-80%: momento delight vertical com produto + partículas
- 80-88%: headline
- 88-92%: logo

**16:9:** NÃO SUPORTADO. Wide reduz momentum visual. Use formato dedicado.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a surprise-delight commercial ad in {ASPECT_RATIO} aspect ratio featuring {PRODUCT_NAME} in a {DELIGHT_MOMENT}.

COMPOSITION (centered delight reveal):
- Background: pastel flat color {BG_COLOR} (soft peach / mint / baby blue), 3% grain overlay
- Center 60%: {HERO_SCENE}
- Surrounding: suspended particles / confetti / stars in primary colors {ACCENT} {ACCENT_2} {ACCENT_3}, mid-motion freeze
- Soft 3-point studio light, diffused shadows blur 18px 25% opacity, specular highlights on particles
- Bottom 15%: short surprised headline "{HEADLINE}" in rounded sans-serif (Nunito Bold) 44pt, centered, solid dark color {TEXT_PRIMARY}
- Bottom-right corner: brand mark "{BRAND_NAME}" 5% width

STYLE:
- Commercial delight photography, Mailchimp / Poppi / Liquid Death visual language
- Pastel-first palette with primary accents, mid-motion freeze feel (1/4000s)
- Playful but premium, never cheap
- All text elements use solid flat colors with correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero in delight moment
2. Surrounding particles/confetti
3. Headline
4. Brand mark

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical center-stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-80%: vertical delight moment with product + suspended particles
- 80-88%: headline centered
- 88-92%: brand mark centered
Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"jar with lid popping, golden confetti erupting"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"premium-fun"` |
| `DELIGHT_MOMENT` | sim | — | `"lid popping with confetti burst"` |
| `BG_COLOR` | sim | — | `"soft peach #FFD7BA"` |
| `HEADLINE` | sim | — | `"Espera, o que é isso?"` |
| `BRAND_NAME` | sim | `"Douravita"` | `"Douravita"` |
| `TONE` | sim | `"delighted"` | `"delighted"` / `"playful"` / `"curious"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A:**
```
Abriu o pote. Dentro veio um bilhete: "obrigado por começar."

É isso. Sem estratégia, sem campanha. Só a gente ficando feliz quando alguém nos experimenta.

Douravita.
```

**Primary Text — Variação B:**
```
Todo primeiro pedido nosso tem uma surpresinha dentro.

Não é amostra de outro produto. É um bilhete escrito à mão.

(Sim, a gente assina um por um.)
```

**Primary Text — Variação C:**
```
Suplemento chegando em casa com sorriso embutido.

Douravita — a única que embrulha como presente.
```

**Título do anúncio (headline):**
- A: `Tem brinde dentro`
- B: `Surpresa no primeiro pote`
- C: `Presente embrulhado`

## Variações A/B do Formato

1. **V1 — Reveal sequencial:** sequência de 3 frames (fechado → meio-aberto → bursting). Narrativa mini, mais hipnótica.
2. **V2 — Escala gigante:** produto em escala enorme com pessoa minúscula ao lado olhando pra cima. Surpresa por tamanho.
3. **V3 — Oposto (calmo):** produto em cena contemplativa, surpresa leve (brilho inesperado, reflexo curioso). Premium delight.

## Compliance (BR)

- **CDC:** surpresas que insinuam brinde devem ser reais (brinde de fato entregue) — senão propaganda enganosa.
- **Meta:** delight ads aprovados rotineiramente.
- **ANVISA:** suplemento — evitar delight que implique efeito imediato miraculoso (confetes = "transformação instantânea" pode ser flagged).

## Export Specs

- Formato: PNG (cores chapadas) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F389-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo refinado final
- URL / short link
- Selos regulatórios (ANVISA)
- QR code
- Botão CTA com seta
- Termos legais

## Erros Comuns

1. **Delight confuso:** se a "surpresa" é ambígua (sujeira? explosão? erro?), vira susto. Deve ser inequivocamente positiva — confete, brilho dourado, estrelas.
2. **Produto escondido:** partículas demais sem produto visível matam reconhecimento.
3. **Copy sério:** delight visual + copy corporativo é dissonância. Copy deve ser leve e carinhoso.
