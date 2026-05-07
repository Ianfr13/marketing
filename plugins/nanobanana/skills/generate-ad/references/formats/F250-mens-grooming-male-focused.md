---
id: F250
template_version: 2.0
name: Men's Grooming / Male-Focused
category: E-Commerce & DTC
subcategory: Beauty & Wellness — Male Market
industry: health
ad_type: static
angles: [masculinidade, performance, simplicidade, grooming-ritual]
funnel_stages: [tofu, mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [conversao-direta, audiencia-masculina-nova, segmentacao-45-plus, brand-building]
avoid_for: [audiencia-exclusivamente-feminina, estetica-flower-rosa]
event_tags: [dia-dos-pais, movember, black-friday, new-year-habits]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: product-or-portrait }
  "4:5":  { pixels: "1080x1350", layout: product-or-portrait, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical-portrait }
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
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Wide 16:9 — corta portrait vertical masculino" }
    - { id: yt_masthead,            reason: "Wide 16:9 — corta composição vertical" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para portrait" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: gdn_leaderboard,        reason: "728x90 — idem" }
    - { id: fb_right_column,        reason: "Low-res — perde detalhe de barba/pele" }
---

# Men's Grooming / Male-Focused

Anúncio estático focado em audiência masculina 35-65 — portrait editorial, paleta escura/neutra, linguagem direta. Posiciona o produto como ferramenta de performance (não vaidade) para acessar público masculino que historicamente resiste a categorias de beleza/saúde. Usar para Dia dos Pais, lançamento de linha masculina e segmentação específica.

## Psicologia

- **Permissão masculina para se cuidar:** paleta escura + linguagem funcional ("resultado", "protocolo") remove estigma de "vaidade" que trava o homem brasileiro 50+.
- **Performance > vaidade:** enquadrar saúde/beleza como ferramenta de desempenho (clareza mental, energia, força) ativa motivação intrínseca, não extrínseca.

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto charcoal (#1A1A1A) ou verde-militar escuro (#2D3A30)
- Acento: cobre/terra (#B87333) ou branco off (#EDE8E1)
- Texto principal: branco off (#F5F2EC)
- Texto secundário: cinza frio (#8A8F9C)
- Produto: tons preservados, preferência por embalagens escuras/mate

**Tipografia:**
- Headline: sans-serif industrial (Neue Haas Grotesk, Inter, Space Grotesk) Bold caixa alta
- Sub / labels: mesma família Regular tracking amplo
- Números/métricas (ex.: dose, % de ativo): monoespaçada (JetBrains Mono) para aura técnica

**Iluminação:** hard key light lateral (Rembrandt side-light a 70°) criando sombra profunda no outro lado do rosto ou produto. Alto contraste. Sem fill suave. Drop shadow marcado: ângulo 30°, blur 15px, preto 50% opacidade.

**Fundo:** sólido escuro com gradiente sutil (10% darker nas bordas) + grão fino 4% — look de filme P3200 pushed.

**Saturação:** baixa, grade cinemática "teal and orange" reduzida. Pele preservada com tom matte, não brilhoso.

## Layout por Aspect Ratio

**1:1 / 4:5 (product-or-portrait — ig_feed, fb_feed):**
Opção A (produto hero):
1. Fundo preto com grão
2. Produto centralizado iluminado com side-light dura
3. Headline top em caixa alta ("O PROTOCOLO DELE")
4. Lista de 3 specs técnicos na lateral (ex.: "3g creatina · 0 açúcar · 30 dias")
5. CTA retangular escuro com borda cobre

Opção B (portrait):
1. Retrato 3/4 de homem 50-60 à esquerda, iluminação lateral dura
2. Headline à direita em 2 linhas caixa alta
3. Produto pequeno em cima ou base à direita
4. Quote curta do sujeito em itálico ("Depois dos 55, eu não negocio.")
5. Logo no rodapé

**9:16 (vertical-portrait — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-15%: tag "PROTOCOLO MASCULINO"
- 15-65%: portrait vertical 3/4, rosto em terço superior, produto na mão ou peito
- 65-80%: headline caixa alta em 2-3 linhas
- 80-90%: CTA
- 90-100%: logo

**16:9:** NÃO SUPORTADO. Portrait vertical masculino perde força em wide. Para banner wide, F137 (Lifestyle Banner) com versão horizontal da cena.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Men's Grooming / Male-Focused static ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (portrait-or-product layout):
- Background: deep charcoal {BACKGROUND_COLOR} with subtle 10% darker radial gradient at edges, 4% film grain texture overlay
- {COMPOSITION_MODE_DESCRIPTION}
  • if portrait mode: photorealistic three-quarter portrait of {MODEL_DESCRIPTION}, positioned in left third, Rembrandt side-lighting from right at 70 degrees with no fill, preserved matte skin texture, visible grain and pores, serious confident expression
  • if product-hero mode: photorealistic {PRODUCT_HERO_VISUAL} centered, hard side-lighting from left at 70 degrees, deep shadow on right side of product, specular edge highlight
- Text layout: headline "{HEADLINE}" in uppercase industrial sans-serif bold (Neue Haas Grotesk style), off-white #F5F2EC, positioned opposite to the subject
- Supporting specs: three short lines "{SPEC_1} · {SPEC_2} · {SPEC_3}" in monospace font with dot separators, cool gray #8A8F9C
- Optional quote (portrait mode): italic "{QUOTE}" in small light serif, positioned near the model
- Bottom: rectangular CTA button "{CTA_TEXT}" with charcoal fill and copper #B87333 border, white uppercase text
- Bottom corner: discreet brand wordmark

STYLE:
- Masculine editorial aesthetic, cinematic grade, reduced teal-orange palette
- Hard lighting, deep shadows, high contrast — no soft beauty lighting
- No pink, no florals, no discount banners
- Typography industrial and functional, not decorative
- All text elements flat solid colors with correct spelling mandatory
- Feels like GQ / Esquire editorial photography, not drugstore catalog
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Subject (portrait face or product hero)
2. Headline
3. Spec line
4. CTA
5. Quote (if present)
6. Brand wordmark

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical portrait layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-15%): small uppercase tag "PROTOCOLO MASCULINO" or "{CATEGORY_TAG}" centered
- Middle (15-65%): full vertical portrait of model, face in upper third, product held at chest or hand, same hard side-lighting
- Lower-middle (65-80%): headline "{HEADLINE}" in 2-3 lines uppercase bold
- Lower (80-90%): CTA button full-width charcoal with copper border
- Bottom (90-100%): brand wordmark

Everything else (lighting, grade, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte black jar, copper foil wordmark, 300g supplement"` |
| `COMPOSITION_MODE_DESCRIPTION` | sim | — | `"portrait mode"` / `"product-hero mode"` |
| `MODEL_DESCRIPTION` | depende | — | `"Brazilian man age 55, gray short beard, close-cropped gray hair, athletic build, wearing a dark fitted tee"` |
| `HEADLINE` | sim | — | `"O PROTOCOLO\nDELE"` |
| `SPEC_1` | sim | — | `"3G CREATINA"` |
| `SPEC_2` | sim | — | `"0 AÇÚCAR"` |
| `SPEC_3` | sim | — | `"30 DIAS"` |
| `QUOTE` | não | — | `"Depois dos 55, eu não negocio."` |
| `CATEGORY_TAG` | não | `"PROTOCOLO MASCULINO"` | `"LINHA MASCULINA"` |
| `BACKGROUND_COLOR` | sim | `"#1A1A1A"` | `"#1A1A1A"` / `"#2D3A30"` (verde-militar) |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` / `"grooming"` |
| `PRODUCT_STYLE` | sim | `"masculine-editorial"` | `"masculine-editorial"` / `"industrial"` |
| `TONE` | sim | `"direct-performance"` | `"direct-performance"` / `"stoic"` / `"confident"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"COMPRAR AGORA"` | `"QUERO COMEÇAR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (direta / performance):**
```
Aos 55, você não treina pra aparecer — você treina pra não parar.

Creatina Douravita 300g. 3g por dose, 30 dias de protocolo.
Sem açúcar. Sem enrolação.

Só resultado que aparece na próxima série.
```

**Primary Text — Variação B (objeção + prova):**
```
"Creatina é coisa de jovem?" Era.

Hoje, gerontologistas receitam creatina pra homens 50+ pra manter massa muscular, memória e energia. É literalmente a molécula mais estudada do mercado.

Douravita 300g — purity laboratory tested.
```

**Primary Text — Variação C (ritual simples):**
```
Uma colher. Um copo. Todo dia.
Nada de ciclos, nada de "timing mágico".

Creatina Douravita: o suplemento que mais tem evidência científica do planeta, feito pra quem já entendeu que consistência vale mais que novidade.
```

**Título do anúncio (headline):**
- A: `O protocolo dele`
- B: `Creatina aos 55 — por que agora`
- C: `3g por dia. 30 dias. Fim.`

## Variações A/B do Formato

1. **V1 — Wordmark Centro:** sem portrait, só produto + headline gigante ocupando 50% do frame. Mais direto, usa em retargeting frio. Paleta idêntica.
2. **V2 — Verde-Militar + Fotografia de Rua:** fundo #2D3A30, sujeito fotografado em rua/oficina/academia real (não studio), luz dura natural. Mais "obra" menos "fashion".
3. **V3 — Dupla Geracional:** pai (60+) e filho (30+) lado a lado, ambos com o produto. Funciona para Dia dos Pais e posicionamento "não é só para jovens".

## Compliance (BR)

- **CDC:** specs numéricos mostrados (3g, 30 dias) devem refletir a rotulagem real. Dose e duração informadas = fonte rotulagem ANVISA.
- **Meta Ads:** evitar estereótipos agressivos ("homem de verdade usa X") — reprovam por "divisive content". Usar "para quem quer manter performance aos 55" em vez de "para homem de verdade".
- **Produto saúde (Douravita — ANVISA):** creatina é suplemento alimentar; claim permitido: "auxilia no desempenho físico em exercícios sucessivos de alta intensidade de curta duração". Evitar "aumenta massa muscular" sem qualificador.

## Export Specs

- Formato: PNG (recomendado pelo grão de filme) ou JPG 93% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F250-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em wordmark compacto (rodapé)
- URL / short link
- Selo "ANVISA Registro N°"
- QR code
- Ícones técnicos ao lado dos specs (molécula, relógio, raio)
- Barra de desconto cruzada

## Erros Comuns

1. **Estereótipo "homem malhando sem camisa":** reduz à categoria fitness-bro, alinhação CPM mais cara e audiência errada. Use homem 50+ em cenário real (trabalho, casa, rua) com postura calma.
2. **Paleta pastel/floral:** qualquer rosa, verde-água, azul bebê destrói o posicionamento masculino. Fique em charcoal, militar, cobre, off-white.
3. **Copy excessivamente técnica sem benefício claro:** "5g de mono-hidrato micronizado" sem traduzir "= força, memória e energia diária" perde o cliente 50+ que não quer decifrar ficha técnica.
