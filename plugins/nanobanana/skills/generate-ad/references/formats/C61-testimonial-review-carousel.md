---
id: C61
template_version: 2.0
name: Testimonial / Review Carousel
category: E-Commerce & DTC
subcategory: Social Proof Carousel
industry: multi
ad_type: carousel
angles:
- social-proof
- testimonial
- review
- transformation
- confianca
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
- retargeting
- social-proof
- remarketing
- consideracao
avoid_for:
- cold-audience-puro
- premium-luxo
- b2b-enterprise-formal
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
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  unsupported:
  - id: ig_stories
    reason: Carousel nativo não existe em Stories
  - id: ig_reels_cover
    reason: Reels é vídeo
  - id: fb_stories
    reason: Idem IG Stories
  - id: ig_explore
    reason: Explore prioriza imagem única e Reels
  - id: fb_marketplace
    reason: Marketplace aceita apenas imagem única
  - id: yt_shorts_cover
    reason: Shorts é vídeo vertical
  - id: yt_masthead
    reason: Formato 16:9 wide não comporta sequência
  - id: taboola_feed_thumbnail
    reason: Native single-image, não aceita carousel
  - id: gdn_leaderboard
    reason: Banners estáticos, não suportam swipe
  - id: gdn_mobile_banner
    reason: Idem GDN
template_color_defaults:
  BG_PRIMARY: '#1A1A2E'
  ACCENT: '#F59E0B'
  TEXT_PRIMARY: '#F59E0B'
---

# Testimonial / Review Carousel

Carrossel de prova social empilhada — cada slide exibe um depoimento real (ou review) de cliente diferente, com rosto, nome, idade/localização e citação direta. Transforma reviews espalhados em Trustpilot/Shopee/Google em uma parede de prova impossível de ignorar. Conversor mais forte em MOFU→BOFU para público que já conhece a marca mas hesita.

## Psicologia

- **Prova social em escala (bandwagon effect):** um review sozinho é anedota; sete em sequência é evidência. O cérebro interpreta volume de depoimentos similares como consenso — reduz o medo social de comprar "sozinho".
- **Identificação demográfica:** ver uma pessoa parecida com você (idade, sexo, cidade) aumenta confiança em 2-3x. Por isso cada slide precisa de avatar real e dados demográficos visíveis.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: off-white quente (#FAFAF5) ou creme claro (#F5F0E6) — evoca "caderno de cliente feliz"
- Card do depoimento: branco puro (#FFFFFF) com sombra suave
- Headings/nome do cliente: navy profundo (#1A1A2E)
- Texto da citação: grafite (#374151)
- Accent estrelas/destaque: dourado (#F59E0B)
- CTA: coral-vermelho (#E94560)
- Slide capa/CTA: fundo navy #1A1A2E, texto branco

**Tipografia:**
- Citação principal: Playfair Display SemiBold Italic 36-44pt (serifa clássica — evoca "quote authoritative")
- Nome do depoente: Montserrat Bold 24pt
- Dados demográficos (idade, cidade): Inter Regular 18pt cinza médio
- Headline de capa: Montserrat Bold uppercase 48pt
- CTA: Montserrat Bold uppercase 24pt

**Iluminação do avatar/foto:** fotografia candid natural, luz de janela suave (soft light 60° diagonal), sem flash, expressão genuína (sorriso real, não posado). Foto de rosto em round mask 160px diâmetro.

**Sombra do card:** card branco flutuante com drop-shadow ângulo 90° (embaixo), blur 40px, opacidade 8% (soft lift, parece "print do review").

**Fundo:** flat color quente com 4% grain + 1% texture tipo "papel aged". Nos slides de capa, gradiente radial + navy dark.

**Elemento visual repetido (5 estrelas):** renderizar 5 estrelas cheias douradas (#F59E0B) em cada slide, alinhadas horizontal 160px acima da citação.

## Sequência de Slides

**Total: 7 slides (flexível 5-8).** Estrutura padrão Review Carousel:

- **Slide 1 — Capa/Promessa:** headline "O QUE DIZEM +12 MIL CLIENTES" + número grande "4.8/5 ⭐" + subtítulo "deslize e veja os depoimentos" + setinha swipe.
- **Slide 2 — Review #1:** avatar de cliente 1 + nome + idade/cidade + 5 estrelas + citação curta (20-35 palavras) sobre resultado específico.
- **Slide 3 — Review #2:** mesma estrutura, cliente diferente. Idealmente perfil demográfico distinto (sexo, idade).
- **Slide 4 — Review #3:** idem.
- **Slide 5 — Review #4:** idem — incluir pelo menos 1 review "longo" (50-80 palavras) com história de transformação concreta.
- **Slide 6 — Review #5 / "Dados":** slide mais "dado agregado" — "4.8/5 em 2.340 avaliações" + 3-4 micro-depoimentos em caixas pequenas (menor, mais volume).
- **Slide 7 — CTA Final:** headline "JUNTE-SE A ELES" + CTA + social proof final + estrelinhas douradas.

Cada review precisa ter: foto (ou ilustração estilizada se review anônimo), nome (pode ser "Maria S." se pediu privacidade), idade + cidade, 5 estrelas douradas, citação destacada em itálico.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de review (2-5):
1. Header superior (8% altura): "DEPOIMENTO #{N}" à esquerda uppercase small, slide counter à direita
2. Card branco flutuante ocupando 85% largura, 75% altura (vertical center), bordas arredondadas 24px, soft shadow
3. Dentro do card (top 20%): avatar circular cliente (foto ou ilustração), 160px diâmetro, à esquerda
4. À direita do avatar: nome (Montserrat Bold 24pt) + linha "{IDADE}, {CIDADE}" (Inter Regular 18pt cinza)
5. Abaixo (centro do card): 5 estrelas douradas alinhadas horizontal
6. Centro do card: citação em itálico Playfair Display 36-40pt, entre aspas tipográficas "" grandes dourado, max 5-6 linhas
7. Base do card: selo "COMPRA VERIFICADA" em verde pequeno + data da compra
8. Rodapé (8%): marca discreta + indicador de progresso •••••

Slide capa (1): fundo navy, headline + "4.8/5" gigante + estrelas + sub + seta.
Slide dados (6): fundo creme com 4 mini-cards de reviews curtos em grid 2x2.
Slide CTA (final): headline + CTA + "+12 mil avaliações" + estrelas.

**9:16:** NÃO SUPORTADO — carousel nativo só em Feed.

**16:9:** NÃO SUPORTADO.

## Prompt Template Nano Banana Pro

**Contexto geral para TODOS os slides:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Consistent card design with soft shadow, warm off-white background, Playfair Display italic quotes
- Style: editorial social-proof, warm and human, correct spelling mandatory

### Slide 1 (Capa)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a Testimonial/Review carousel about {PRODUCT_NAME} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: {BG_PRIMARY} with subtle radial gradient, 4% film grain
- Top-center small label "AVALIAÇÕES REAIS" Inter Bold uppercase 20pt {ACCENT} letter-spacing +3
- Center headline "{COVER_HEADLINE}" white Montserrat Bold uppercase 52pt, max 3 lines
- Below headline: huge rating "{AGGREGATE_RATING}" in Playfair Display Bold 140pt {TEXT_PRIMARY}, with 5 large gold stars beneath
- Subtitle below stars: "{TOTAL_REVIEWS_LINE}" white 80% Inter SemiBold 22pt
- Bottom-center: coral arrow "<—" with "deslize e veja" Inter Medium 18pt white
- Top-right slide counter "1/{TOTAL_SLIDES}" white 60%
- Bottom-left "{BRAND_NAME}" Inter Regular 14pt white 60%

STYLE: editorial social-proof cover, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Aggregate rating + stars
2. Headline
3. Subtitle
4. Swipe indicator
```

### Slide 2-N (Review individual)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for a Testimonial/Review carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: warm off-white #FAFAF5 with 4% grain and subtle paper texture
- Top header strip (8% height): "DEPOIMENTO #{REVIEW_NUMBER}" Inter Bold uppercase 18pt navy #1A1A2E letter-spacing +2, slide counter "{SLIDE_NUMBER}/{TOTAL_SLIDES}" right navy 60%
- Centered floating white #FFFFFF card, 85% width, 75% height, 24px rounded corners, soft drop-shadow 0px 20px 40px rgba(0,0,0,0.08)
- Inside card top-left: circular avatar photo or illustration of {REVIEWER_APPEARANCE}, 160px diameter, natural candid soft lighting, warm tones
- To the right of avatar: name "{REVIEWER_NAME}" Montserrat Bold 26pt navy, then line "{REVIEWER_AGE}, {REVIEWER_CITY}" Inter Regular 18pt gray #6B7280
- Below name area: row of 5 filled gold #F59E0B stars, 32px each, horizontal centered
- Main quote (center of card): "{REVIEW_QUOTE}" in Playfair Display SemiBold Italic 38pt dark-gray #374151, max 6 lines, with large gold decorative quotation marks " " flanking the text
- Card bottom: small green #10B981 pill "COMPRA VERIFICADA" Inter SemiBold 14pt white, next to it date "{PURCHASE_DATE}" Inter Regular 14pt gray
- Footer (8%): "{BRAND_NAME}" Inter Regular 14pt bottom-left, progress dots •••••  bottom-right with {SLIDE_NUMBER} dot filled coral

STYLE: warm editorial testimonial, human and credible, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Review quote
2. Avatar + name
3. 5 gold stars
4. Verified purchase pill
5. Card shadow/frame
6. Header/footer
```

### Slide "Dados" (aggregated — optional slide 6)

```
Create aggregated data slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Testimonial carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: off-white #FAFAF5 with 4% grain
- Top-center huge number "{AGGREGATE_RATING}" Playfair Display Bold 160pt navy with 5 gold stars beneath
- Subtitle "em {TOTAL_REVIEWS} avaliações" Inter SemiBold 22pt gray
- Below: 2x2 grid of 4 mini review cards, each with tiny avatar, name, and 2-line micro-quote "{MICRO_QUOTE_N}"
- Bottom: pill "Todos depoimentos são reais e verificáveis"
- Header + footer same as other slides

STYLE: summary/aggregate slide, data-driven but warm, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Aggregate rating + stars
2. 2x2 mini review grid
3. Verification pill
```

### Slide Final (CTA)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for Testimonial/Review carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: deep navy #1A1A2E with 4% grain, matches slide 1
- Top-center headline "{CTA_HEADLINE}" Montserrat Bold uppercase 50pt white, max 2 lines
- Middle: 5 large gold #F59E0B stars horizontal
- Below stars: social proof line "{AGGREGATE_RATING} em {TOTAL_REVIEWS} avaliações" Inter SemiBold 26pt white
- Below: rectangular coral #E94560 CTA button with white bold text "{CTA_TEXT}", 40% width, 8px rounded
- Bottom-left: "{BRAND_NAME}" Inter Regular 16pt white 70%
- Top-right: counter "{TOTAL_SLIDES}/{TOTAL_SLIDES}" white 60%

STYLE: bookend with cover slide, high-conversion, Output text in {LANGUAGE}

LAYER PRIORITY:
1. CTA button
2. Headline
3. Stars + social proof
4. Brand mark
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `COVER_HEADLINE` | sim | — | `"O QUE DIZEM +12 MIL CLIENTES"` |
| `AGGREGATE_RATING` | sim | — | `"4.8"` / `"4.9"` |
| `TOTAL_REVIEWS` | sim | — | `"2.340"` / `"12.000"` |
| `TOTAL_REVIEWS_LINE` | sim | — | `"em 2.340 avaliações verificadas"` |
| `TOTAL_SLIDES` | sim | `"7"` | `"5"` / `"7"` / `"8"` |
| `SLIDE_NUMBER` | sim | — | `"3"` |
| `REVIEW_NUMBER` | sim | — | `"2"` (iteração por review) |
| `REVIEWER_NAME` | sim | — | `"Dona Helena"` / `"Carlos A."` |
| `REVIEWER_AGE` | sim | — | `"62 anos"` |
| `REVIEWER_CITY` | sim | — | `"Curitiba, PR"` |
| `REVIEWER_APPEARANCE` | sim | — | `"smiling Brazilian woman in her 60s with silver hair, warm natural expression"` |
| `REVIEW_QUOTE` | sim | — | `"Tomei por 90 dias e senti mais disposição pra caminhar com meus netos."` |
| `PURCHASE_DATE` | não | — | `"Compra em mar/2026"` |
| `MICRO_QUOTE_N` | não | — | `"'Chegou rapidinho'"` (para o slide aggregate) |
| `CTA_HEADLINE` | sim | — | `"JUNTE-SE A ELES"` |
| `CTA_TEXT` | sim | `"COMPRAR AGORA"` | `"QUERO COMEÇAR"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"humano-autentico"` | `"humano-autentico"` / `"emotivo"` / `"direto"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"acessivel"` / `"warm"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (prova agregada):**
```
4.8/5 em 2.340 avaliações. Mas número não conta história.

Quem conta são os 12 mil brasileiros 55+ que já incluíram a Creatina Douravita na rotina — e voltaram pra contar.

👉 Deslize e leia 5 depoimentos reais
⭐ Todos verificados pela compra
```

**Primary Text — Variação B (identificação):**
```
Dona Helena tem 62 anos. Seu Antônio, 68. Marta, 57.

Todos pensaram "será que funciona comigo?" antes de começar.

Hoje são 3 dos +12 mil clientes que continuam pedindo.

Os depoimentos, slide a slide. 👆
```

**Primary Text — Variação C (desafio):**
```
Não precisa acreditar em mim. Acredita neles.

5 depoimentos reais, nomes reais, compras verificadas.
👉 Deslize
```

**Título do anúncio (headline):**
- A: `4.8/5 em +2 mil avaliações`
- B: `Depoimentos reais, 55+`
- C: `O que +12 mil brasileiros dizem`

## Variações A/B do Formato

1. **V1 — Print de Conversa Real:** cada slide é um print estilizado de mensagem de WhatsApp/DM real do cliente (com borrões em dados sensíveis). Mais "raw/authêntico", alto impacto em públicos céticos. Evitar em nichos premium.
2. **V2 — Before/After + Review:** em cada review, incluir mini foto before/after do cliente ao lado da citação. Mais conversivo em beleza/saúde visual, mas ANVISA é rigoroso com before/after em suplementos — usar com cuidado.
3. **V3 — Vídeo Reviews em Slides Estáticos:** cada slide é um "screenshot" de vídeo review real com play button icon sobre a thumbnail. Sugere que existem mais vídeos (desejo de ir ao site). Alto CTR.

## Compliance (BR)

- **CDC + Art. 37:** TODOS os depoimentos precisam ser de clientes reais. Inventar Dona Helena = propaganda enganosa. Se o review foi resumido/editado, pedir autorização escrita antes. Manter arquivo de compra + autorização.
- **Meta Ads:** reviews de saúde não podem fazer claims médicos ("curou minha dor", "substituiu remédio"). Reviews sobre sensação ("mais disposição", "dormir melhor") são aceitos. Meta tem detector ativo para testimonial de saúde agressivo.
- **LGPD:** usar nome completo + foto + cidade requer consentimento explícito. Padrão seguro: nome + inicial ("Maria S."), foto com autorização, cidade sem rua.
- **ANVISA:** reviews não podem prometer cura/prevenção de doença. "Me senti melhor" é livre; "aliviou minha dor nas articulações" é claim médico proibido.

## Export Specs

- Formato: PNG (texto de citação preciso) ou JPG 90%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo aspect ratio em todos slides do set
- Nome do arquivo: `C61-{produto-slug}-review-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Avatares reais de clientes (substituir ilustrações geradas quando houver foto autorizada)
- Selo "COMPRA VERIFICADA" com design da marca (vetor)
- Estrelas douradas em SVG (renderização mais limpa que gerado)
- Logo Douravita (rodapé de cada slide)
- QR code / short link no slide CTA
- Fine print LGPD ("*depoimentos autorizados, nomes preservados conforme política de privacidade")

## Erros Comuns

1. **Reviews todos parecidos (mesmo tom, mesma estrutura):** soa fake. Misturar review longo e curto, formal e casual, genérico e específico. Diversidade demográfica é ESSENCIAL.
2. **Sem foto nem nome:** review anônimo ("cliente satisfeito") converte 60% menos. Se o cliente não autorizou foto, usar ilustração + inicial do sobrenome.
3. **Citação com claim médico:** "me curou da X" reprova no Meta e viola ANVISA. Sempre revisar depoimento antes de publicar para retirar claims proibidos.
