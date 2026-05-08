---
id: F218
template_version: 2.0
name: Taste Test / Comparison
category: Food & Beverage
subcategory: Comparative Proof
industry: food
ad_type: static
angles:
- comparison
- social-proof
- taste-proof
- curiosity
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- social-proof
- diferenciacao
- engajamento
avoid_for:
- premium-luxo
- b2b-enterprise
- cold-audience
- brand-awareness
event_tags:
- launch
- seasonal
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
    reason: Native — visual comparativo agressivo viola diretriz editorial
  - id: taboola_feed_square
    reason: Native — brand-vs-brand é promocional, não native content
  - id: taboola_midarticle
    reason: Native — comparação visual direta parece retail
  - id: yt_masthead
    reason: 16:9 quebra o split lado-a-lado que é o DNA do formato
  - id: gdn_leaderboard
    reason: 728x90 — estreito demais para dois lados + legendas
  - id: gdn_mobile_banner
    reason: 320x50 — impossível ler labels A/B
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop — perde percepção do contraste de sabor
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  ACCENT: '#9CA3AF'
  BG_PRIMARY_2: '#1A1A2E'
  BG_SECONDARY: '#E94560'
  BADGE_BG: '#10B981'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
---

# Taste Test / Comparison

Anúncio estático que coloca o produto em teste cego ou comparativo lado-a-lado com alternativa genérica ou concorrente. Usar quando a diferenciação sensorial (sabor, textura, aroma) é a principal vantagem competitiva e quando a marca precisa converter audiência morna cética.

## Psicologia

- **Prova por comparação direta:** o cérebro prefere escolher entre duas opções explícitas a avaliar algo isolado — split A/B força a conclusão visual.
- **Viés de vitória pública:** ver "o vencedor" declarado com selo ou checkmark ativa conformidade social antes da leitura do copy.

## Visual DNA

**Paleta (uso exato):**
- Fundo base: branco off-white (#F8F9FA) com leve textura de papel
- Lado A (concorrente/genérico): cinza frio (#9CA3AF) dessaturado
- Lado B (produto vencedor): azul-escuro confiança (#1A1A2E) + accent rosa coral (#E94560)
- Checkmark/selo vencedor: verde vivo (#10B981)
- Tipografia principal: branco puro (#FFFFFF) sobre lado B; preto (#0A0A0A) sobre lado A

**Tipografia:**
- Labels A/B: Montserrat Black caixa alta, 120pt
- Headline: Montserrat Bold, 48pt
- Resultado/percentual: Anton ou Oswald condensado, 200pt
- Legenda de produto: Inter Medium, 22pt

**Iluminação do produto:** key light suave a 45° top-right, **soft light** com difusor para alimentos (evita specular agressivo que parece plástico). Shadow contato: ângulo 60°, blur 30px, preto 25%. Alimentos exigem luz mais quente (3200-4000K) para apetite; embalagens em luz neutra.

**Fundo:** split 50/50 com linha divisória vertical branca de 6px. Lado A tem 10% de grão adicional (aparência "ruim"); lado B é clean.

**Saturação:** lado A dessaturado -30%; lado B saturado natural. Produto vencedor sempre em foco mais nítido.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Split vertical 50/50 do canvas; linha divisória branca central
2. Topo (15%): headline "TESTE DE SABOR" ou "QUAL VOCÊ PREFERE?" centralizada atravessando a linha
3. Lado A esquerda: label "A" circular preto, produto/copo genérico, legenda cinza
4. Lado B direita: label "B" circular em coral, produto hero Douravita, legenda branca
5. Centro-inferior: selo circular verde com checkmark apontando para B + texto "87% PREFEREM"
6. CTA retangular coral na base (100% largura) com texto branco

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: Headline "TESTE CEGO"
- 15-45%: Lado A na metade superior com produto genérico, label "A" circular
- 45-75%: Lado B na metade inferior com produto Douravita, label "B" em coral, selo vencedor sobreposto
- 75-90%: Resultado percentual gigante "87% ESCOLHEM B"
- 90-100%: CTA coral

**16:9:** NÃO SUPORTADO. Formato depende de split balanceado 50/50 que só respira em quadrado ou vertical. Para horizontal wide, usar F223 (Review Quote Card) como alternativa.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-impact Taste Test / Comparison ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal split layout):
- Background: {BG_PRIMARY} with subtle paper texture, split vertically 50/50 with a clean white divider line 6px wide
- Top-center banner: headline "{HEADLINE}" in Montserrat Bold uppercase, black text, spanning across the divider
- Left side (Product A / generic competitor): desaturated {ACCENT} wash, photorealistic shot of {COMPETITOR_VISUAL}, soft studio lighting with 45 degree key light, slight film grain texture, large circular label "A" in solid black with white text top-left of this side, small gray legend beneath reading "{COMPETITOR_LABEL}"
- Right side (Product B / hero): {BG_PRIMARY_2} background block with {BG_SECONDARY} accent corner triangle, photorealistic hero shot of {PRODUCT_HERO_VISUAL}, warm 3800K studio light with soft diffusion, contact shadow beneath product at 60 degrees 25% opacity, large circular label "B" in {BG_SECONDARY} with white text top-right of this side, white legend beneath reading "{PRODUCT_LABEL}"
- Center-bottom: circular green badge {BADGE_BG} with white checkmark icon and bold text "{WINNER_PERCENT}% PREFEREM" rotated slightly, overlapping onto the B side
- Bottom strip: full-width {CTA_BG} rectangular CTA button with bold white text "{CTA_TEXT}", clean typography only, no arrow icon inside

STYLE:
- Clean editorial food-photography aesthetic, high contrast between the two sides
- Product B is visibly sharper, more saturated, better lit than Product A
- All text elements use solid flat colors with correct spelling mandatory
- Food items look fresh and appetizing (warm light), packaging looks premium
- Scroll-stopping: A/B labels readable at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product B hero with B label
2. Winner badge with percent
3. Product A with A label
4. Headline
5. CTA
6. Legends beneath products

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): Headline "{HEADLINE}" centered, black bold uppercase on off-white
- Upper half (20-50%): Product A area with desaturated gray wash background, hero of {COMPETITOR_VISUAL} centered, A label circular black top-left, gray legend beneath
- Lower half (50-80%): Product B area with navy background and coral accent, hero of {PRODUCT_HERO_VISUAL} centered and slightly larger, B label circular coral top-left, white legend beneath, winner badge green with "{WINNER_PERCENT}%" overlapping from the divider
- Bottom (80-92%): CTA full-width coral button with white text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with gold foil label, creatine powder in a clear glass next to it with bright particles"` |
| `COMPETITOR_VISUAL` | sim | — | `"generic white plastic supplement jar with blank label, dull powder in a plastic cup"` |
| `PRODUCT_LABEL` | sim | — | `"Creatina Douravita"` |
| `COMPETITOR_LABEL` | sim | `"Marca genérica"` | `"Genérico de farmácia"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (food/beverage/health/beauty) |
| `PRODUCT_STYLE` | sim | — | `"premium"` (minimalist/retro/premium/luxury/playful) |
| `HEADLINE` | sim | `"TESTE CEGO"` | `"QUAL VOCÊ PREFERIRIA?"` |
| `WINNER_PERCENT` | sim | `"87"` | `"9 EM 10"` (aceita texto curto) |
| `TONE` | sim | `"confident"` | `"confident"` / `"playful"` / `"scientific"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | não | `"EXPERIMENTE AGORA"` | `"QUERO A OPÇÃO B"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_ACCENT_OVERRIDE` | não | `"#E94560"` | `"#F59E0B"` (substitui o coral) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (prova direta):**
```
87% escolheram o lado B.

O que diferencia? Creatina Douravita 300g passa por triplo teste de pureza em laboratório — você sente na dissolução e no resultado.

Faz o teste em casa. Se não sentir diferença em 30 dias, devolvemos seu dinheiro.
```

**Primary Text — Variação B (curiosidade / desafio):**
```
Qual você escolheria: A ou B?

A maioria acha que são iguais. Até fazer o teste.

Creatina Douravita 300g — 99,9% pura, sem aditivos. Compara lado a lado com qualquer genérica e vê a diferença.
```

**Primary Text — Variação C (social proof):**
```
Atletas que treinam sério não arriscam. 9 em cada 10 preferiram a nossa.

Creatina premium 300g — o que está no pote é o que entrega no treino.

Pega o seu e sente a diferença já na primeira semana.
```

**Título do anúncio (headline):**
- A: `Teste cego: qual você escolhe?`
- B: `87% preferiram a Douravita`
- C: `A vs B — descubra o vencedor`

## Variações A/B do Formato

1. **V1 — Horizontal Top/Bottom:** inverte a divisão para horizontal (A em cima, B embaixo). Melhor para mostrar "antes/depois" temporal em vez de escolha simultânea. Use quando `TONE: scientific`.
2. **V2 — Sem Rótulos A/B:** substitui labels por nomes reais das marcas ("Genérica" vs "Douravita"). Mais agressivo, arrisca disputa publicitária — manter só se o "concorrente" for categoria anônima.
3. **V3 — 3-way Comparison:** três colunas (Barata / Média / Douravita) com Douravita como vencedora. Mais denso, funciona melhor em 1:1 e em audiências que já conhecem a categoria.

## Compliance (BR)

- **CDC + Art. 37:** comparação não pode denegrir concorrente identificado. Usar rótulos genéricos ("marca X", "genérico") ou dados verificáveis.
- **Meta Ads:** percentual de preferência (`WINNER_PERCENT`) deve ter base real (pesquisa, teste cego documentado). Número fabricado é reprovado ou vira anúncio enganoso.
- **ANVISA (suplementos Douravita):** teste de sabor/pureza não pode alegar eficácia terapêutica na imagem — manter foco em "sabor", "pureza", "preferência" e nunca em "cura" ou "tratamento".

## Export Specs

- Formato: PNG (preferido para texto nítido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F218-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Setas ou ícones vetoriais dentro do CTA
- QR code
- Logo da marca em miniatura (rodapé)
- Asterisco + disclaimer de metodologia do teste ("*pesquisa X com N=120")
- URL / short link
- Selos regulatórios (ANVISA, Selo Pureza)

## Erros Comuns

1. **Lados visualmente idênticos:** se A e B não diferem em saturação/nitidez/iluminação, o cérebro não consegue escolher rápido. Lado perdedor deve ser óbvio.
2. **Percentual sem fonte:** colocar "87% preferem" sem estudo real gera denúncia e queda de entregabilidade no Meta.
3. **Headline longa:** acima de 6 palavras no topo do split some no thumbnail. Manter "TESTE CEGO" ou "QUAL VOCÊ PREFERE?".
