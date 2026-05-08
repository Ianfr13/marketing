---
id: G13
template_version: 2.0
name: Social Proof Wall
category: E-Commerce & DTC
subcategory: Trust & Conversion
industry: multi
ad_type: dtc-creative
angles:
- social-proof
- trust-fomo
- conversion
- crowd-effect
funnel_stages:
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 4
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- retargeting
- objecao-de-confianca
- bofu
avoid_for:
- cold-audience
- brand-awareness
- premium-ultra-luxo
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: grid
  '4:5':
    pixels: 1080x1350
    layout: grid
    recommended: true
  '9:16':
    pixels: 1080x1920
    layout: stacked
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
    reason: Native — ad format com reviews agregadas parece retail
  - id: taboola_feed_square
    reason: Native — estrelas + CTA reprovado em placements editoriais
  - id: taboola_midarticle
    reason: Native — densidade de texto quebra mimetismo editorial
  - id: yt_masthead
    reason: 16:9 — grid de reviews não ancora em wide, usar G14
  - id: gdn_leaderboard
    reason: 728x90 — texto de review ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para múltiplos cards
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res — cards de review ficam borrados
template_color_defaults:
  BG_PRIMARY: '#F7F5F1'
  TEXT_PRIMARY: '#1A1A1A'
  ACCENT: '#FFFFFF'
  BG_PRIMARY_2: '#FFB800'
  CTA_BG: '#0A0A0A'
  CTA_TEXT: '#FFFFFF'
---

# Social Proof Wall

Anúncio estático BOFU que apresenta uma parede de reviews, estrelas e quotes reais de clientes sobre o produto. Usar para derrubar objeção de confiança em retargeting quente, campanhas pós-lançamento e criativos de "fechamento" do funil onde a audiência já viu o produto mas ainda hesita.

## Psicologia

- **Prova de manada:** o cérebro interpreta "muitas pessoas já compraram e aprovaram" como atalho de decisão — reduz risco percebido sem precisar de argumento racional.
- **FOMO de pertencimento:** "junte-se a 12 mil clientes" ativa medo de ficar de fora + identidade social (pessoas como eu já compraram).

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white papel (#F7F5F1) ou cinza neutro claro (#EFEFEF)
- Cards: branco puro (#FFFFFF) com sombra suave
- Estrelas: amarelo ouro saturado (#FFB800)
- Texto principal: carvão (#1A1A1A)
- Destaques/citações: brand color do produto (ex: roxo #6B3FA0 ou verde #2F855A)
- CTA: preto (#0A0A0A) com texto branco

**Tipografia:**
- Quote copy: serif humanista (Lora, Source Serif, Canela) — passa autenticidade
- Nome do cliente: Inter Medium
- Headline principal: Montserrat Black ou Neue Haas Grotesk Bold
- Números (contagem de reviews): sans-serif condensada grossa (Anton)

**Iluminação:** cards são flat design — sem iluminação fotográfica, apenas drop shadow sutil (ângulo 90°/top-down, blur 16px, preto 8% opacidade) para hierarquia. Se houver produto hero, key light a 45° top-left, hard light, specular discreto.

**Fundo:** textura papel com 3% grain muito suave. Sem gradientes saturados — o formato precisa parecer curadoria editorial, não promo.

**Saturação:** cores sóbrias, as estrelas douradas são o único acento forte. Evitar arco-íris de cores.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — grid):**
1. Top 15%: Headline punchy "Mais de 12.000 pessoas já aprovaram" em caixa alta, 2 linhas max
2. 15-75%: Grid 2x2 ou 2x3 de cards de review. Cada card com: 5 estrelas douradas no topo, quote em 2-3 linhas, nome do cliente + avatar circular, badge "Cliente verificado"
3. Quote central (maior) pode ocupar um card duplo — a review hero
4. 75-85%: Linha de números agregados "4.9★ | +12mil compras | 98% recomendam"
5. 85-100%: CTA retangular preto + logo discreto rodapé

**9:16 (vertical — stacked):**
- Safe zones: top 250px / bottom 250px
- Top 15%: Headline centralizada
- 15-75%: Stack vertical de 3-4 cards de review (1 por linha), cada um ocupando ~18% da altura
- 75-85%: Linha de métricas
- 85-95%: CTA full-width

**16:9:** NÃO SUPORTADO. O grid quebra em wide e a leitura dos quotes fica inviável. Redirecionar para G14 (Authority Play) que tem layout horizontal nativo.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium editorial-style Social Proof Wall ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (grid layout):
- Background: off-white paper texture {BG_PRIMARY} with subtle 3% film grain, editorial magazine feel, no gradient
- Top 15% area: bold uppercase headline "{HEADLINE}" in Montserrat Black style, solid flat charcoal {TEXT_PRIMARY}, max 2 lines, left-aligned with generous margin
- Middle 60% area: grid of {REVIEW_COUNT} review cards (2x2 or 2x3 arrangement), each card is:
  * White rounded rectangle {ACCENT} with soft drop shadow from top (90 degrees, 16px blur, 8% black opacity)
  * Top of card: row of 5 golden stars {BG_PRIMARY_2}, hard-edged flat icons, consistent size
  * Middle of card: review quote in serif humanist font (Lora Medium style), charcoal text, 2-3 short lines, real-customer voice
  * Bottom-left of card: 40px circular avatar photo of a diverse customer {CUSTOMER_PERSONA}, bright natural studio portrait
  * Bottom-right of card: customer first name + last initial in Inter Medium, small "verified customer" badge with subtle green checkmark
- One of the cards is a HERO card (double-width), featuring a longer quote with the {HERO_QUOTE} in larger serif text, plus a real photo of the product {PRODUCT_HERO_VISUAL} subtly placed in the corner of that card
- Bottom 10-15% area: aggregate metrics row in one line: "{RATING}★ · {TOTAL_REVIEWS} {REVIEW_LABEL} · {RECOMMEND_PERCENT}% {RECOMMEND_LABEL}" in Inter SemiBold, charcoal, centered
- Bottom edge: black rectangular CTA button {CTA_BG} with white bold uppercase text "{CTA_TEXT}", no icon inside, clean corners

STYLE:
- Editorial polish, like a curated testimonial page from a premium brand website
- All text solid flat colors with correct spelling mandatory, no gradients on text
- Cards have a physical tactile feel — subtle shadow, paper warmth
- Customer photos look authentic and diverse (different ages, ethnicities, genders), not stock photography
- The gold of the stars is the only saturated accent — everything else is sober
- High signal density but visually breathable with generous whitespace between cards
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Hero review card with main quote
3. Aggregate metrics row
4. Secondary review cards
5. CTA button
6. Verification badges

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with a vertical stacked layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): Headline "{HEADLINE}" centered, charcoal bold uppercase, 2 lines max
- Middle area (20-75%): stack 3-4 full-width review cards vertically, each ~18% of frame height, same card anatomy (stars top, quote middle, avatar+name bottom)
- The HERO card is the middle one, slightly larger with a product thumbnail {PRODUCT_HERO_VISUAL} included
- Lower area (75-85%): aggregate metrics row "{RATING}★ · {TOTAL_REVIEWS} · {RECOMMEND_PERCENT}%" centered
- Bottom area (85-92%): full-width black CTA button with white text

Everything else (palette, typography, shadow, paper texture) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black creatine jar with gold label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` / `"playful"` |
| `HEADLINE` | sim | — | `"MAIS DE 12 MIL PESSOAS\nJÁ APROVARAM"` |
| `REVIEW_COUNT` | sim | `"4"` | `"4"` / `"6"` |
| `HERO_QUOTE` | sim | — | `"Voltei a treinar pesado depois dos 60"` |
| `CUSTOMER_PERSONA` | sim | — | `"Brazilian adults 45-65, diverse, natural lighting"` |
| `RATING` | sim | — | `"4.9"` |
| `TOTAL_REVIEWS` | sim | — | `"12.478"` |
| `REVIEW_LABEL` | sim | `"compras"` | `"compras"` / `"avaliações"` |
| `RECOMMEND_PERCENT` | sim | — | `"98"` |
| `RECOMMEND_LABEL` | sim | `"recomendam"` | `"recomendam"` |
| `TONE` | sim | `"editorial-trust"` | `"editorial-trust"` / `"warm-community"` / `"clinical-authoritative"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"QUERO EXPERIMENTAR"` | `"COMPRAR AGORA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (prova numérica):**
```
12.478 pessoas acima dos 50 anos já experimentaram a Creatina Douravita.

98% disseram que voltariam a comprar.
4.9 estrelas em avaliações verificadas.

Se quase todo mundo recomenda, talvez você também queira testar.
```

**Primary Text — Variação B (quote-driven):**
```
"Aos 62 anos, voltei a levantar peso sem dor."
— Carlos M., cliente Douravita

Mais de 12 mil pessoas relataram voltar a treinar depois de começar com a Creatina Douravita.

Leia os depoimentos e veja se ressoa com você.
```

**Primary Text — Variação C (objeção direta):**
```
Ainda em dúvida se creatina é pra você depois dos 55?

Pergunta pra quem já tomou: 12 mil clientes, 4.9 estrelas, 98% recomendam.

Os depoimentos falam mais alto que qualquer argumento.
```

**Título do anúncio (headline):**
- A: `+12 mil clientes aprovaram`
- B: `4.9 estrelas de 12 mil pessoas`
- C: `98% recomendariam — entenda`

## Variações A/B do Formato

1. **V1 — Dark Mode Premium:** fundo carvão (#1A1A1A), cards pretos com bordas douradas, texto branco, estrelas douradas. Sensação "review de revista premium" (Esquire, Monocle). Usar quando `PRODUCT_STYLE: luxury`.
2. **V2 — Single Hero Quote:** remova o grid e use UM único depoimento gigante ocupando 70% da imagem, com foto grande do cliente à esquerda e quote em serif à direita. Métricas agregadas pequenas no rodapé. Funciona melhor em retargeting quando a audiência já conhece o produto.
3. **V3 — Mosaic com Capturas:** em vez de cards estilizados, mostre screenshots reais de reviews do Instagram/Google/Shopee em grid irregular tipo mosaic. Estética "prova bruta", menos editorial, mais autêntica. Ideal para audiência desconfiada.

## Compliance (BR)

- **CDC + Código de Defesa do Consumidor:** depoimentos devem ser reais e verificáveis — nunca usar stock photos como "clientes reais". Manter arquivo de autorização de uso de imagem.
- **Meta Ads:** políticas proíbem testimonials que prometam resultados específicos não alcançáveis pela maioria. Quotes podem falar de experiência subjetiva, não de garantia de resultado.
- **ANVISA (suplementos Douravita):** depoimentos sobre produtos de saúde não podem atribuir cura, tratamento ou prevenção de doenças. Quotes devem focar em qualidade de vida, bem-estar, rotina — nunca em diagnóstico.

## Export Specs

- Formato: PNG (preferido para preservar nitidez de texto em reviews) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `G13-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Ícone de seta no botão CTA
- QR code
- Logo da marca em miniatura no rodapé
- Termos legais em fonte pequena ("*depoimentos reais autorizados")
- URL / short link
- Selo ANVISA ou certificações
- Ícones de redes sociais onde as reviews foram coletadas (Google, Instagram)

## Erros Comuns

1. **Quotes genéricos demais:** "Produto ótimo!" não vende. Reviews precisam nomear o benefício específico + situação de uso — quanto mais concreta a fala, mais crível.
2. **Avatares claramente de stock:** o cérebro detecta em 0.5s. Usar fotos diversas com iluminação natural e imperfeições — ou screenshots reais de Instagram/Google.
3. **Métricas redondas demais:** "10.000 clientes" soa inventado. Use números específicos ("12.478") — autenticidade percebida sobe muito.
