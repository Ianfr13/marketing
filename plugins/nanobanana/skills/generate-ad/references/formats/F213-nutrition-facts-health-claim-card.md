---
id: F213
template_version: 2.0
name: Nutrition Facts / Health Claim Card
category: Food & Beverage
subcategory: Health & Functional
industry: food
ad_type: static
angles:
- prova-nutricional
- autoridade-cientifica
- comparacao
- feature-spotlight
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
- functional-food-conversion
- supplement-sale
- health-positioning
- comparison-ads
avoid_for:
- indulgence-food
- impulso-emocional
- cold-audience-brandin
event_tags:
- verao-corpo
- janeiro-saudavel
- mes-do-coracao
- outubro-rosa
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
    supported: true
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
  - id: taboola_feed_thumbnail
    name: Taboola Feed Thumb
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  - id: gdn_medium_rectangle
    name: GDN Medium Rectangle
    aspect: 300x250
    pixels: 300x250
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 — tabela nutricional ilegível em altura baixa
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para dados nutricionais
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — números da tabela granulados
  - id: taboola_midarticle
    reason: Native — claim nutricional específico viola diretrizes editoriais
template_color_defaults:
  BG_PRIMARY: '#FAFAF6'
  TEXT_PRIMARY: '#1A1A2E'
  BG_PRIMARY_2: '#10B981'
  TEXT_PRIMARY_2: '#10B981'
  CTA_TEXT: '#FFFFFF'
---

# Nutrition Facts / Health Claim Card

Anúncio estático com tabela nutricional destacada ou claim de saúde baseado em número ("30g de proteína", "0 açúcar", "100% VD de B12"). Combina produto hero + 2-4 métricas em destaque + claim validado. Usar para funcional-food, suplementos, bebidas proteicas, e qualquer produto onde o número é o diferencial competitivo.

## Psicologia

- **Autoridade por número:** estatísticas específicas ("27g de proteína" vs "alta em proteína") aumentam credibilidade percebida em ~40% (Cialdini). Cérebro trata precisão como prova.
- **Comparação implícita:** um claim numérico isolado ("12g de fibra") ativa comparação mental automática com concorrentes. O consumidor faz a conta sozinho.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco creme (#FAFAF6) ou verde muito claro (#F0FDF4) — associação com saúde/natural
- Alternativa mais moderna: navy profundo #0F172A com destaque verde #10B981
- Destaques numéricos: verde vibrante #10B981 ou laranja-vital #F97316
- Texto principal: navy #1A1A2E ou preto quase-puro #0F172A
- Produto: cores originais da embalagem
- CTA: verde #10B981 com texto branco OU branco com texto navy

**Tipografia:**
- Números destacados: Inter Black / Neue Haas Grotesk 88-120pt — hero do formato
- Unidade (g, %, mg): Inter Bold 36-44pt logo abaixo ou ao lado
- Label do nutriente: Inter SemiBold 22-28pt caixa alta
- Headline (opcional): Inter Bold 32-42pt
- Claim de saúde: Inter Medium 18-22pt
- CTA: Inter Bold 22-26pt

**Iluminação do produto:** foto de produto em estilo e-commerce — key light frontal 0-15°, soft, sem sombra dura. Produto ocupa 30-40% da área; o resto é dado nutricional.

**Shadow:** produto com drop shadow vertical suave (blur 24px, 15% opacidade). Cards de dado com shadow sutil ou apenas border fina.

**Fundo:** sólido + textura orgânica muito sutil (grão de papel, fibras 0.06 opacidade) para tom natural. Ou grid de dashboard para tom techy-science.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 10-18%: Headline opcional ("A proteína que você procura")
2. 18-50%: Produto hero centralizado ou à esquerda, foto clean fundo neutro
3. 50-75%: Grid de 3-4 métricas em destaque:
   - Número GIGANTE (ex: "27g")
   - Unidade pequena ao lado
   - Label em caixa alta abaixo ("PROTEÍNA", "FIBRA", "AÇÚCAR", "CALORIAS")
   - Indicador visual (ícone verde de check, barra de %VD)
4. 75-85%: Claim de saúde validado ("% Valor Diário baseado em dieta de 2000 kcal") — fine print
5. 85-92%: CTA full-width
6. 92-100%: Disclaimer fine print (ANVISA quando aplicável)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12-20%: Headline ou nome do produto
- 20-45%: Produto hero centralizado grande
- 45-80%: Stack vertical de 3-4 métricas (uma por linha, número dominante)
- 80-88%: CTA full-width
- 88-92%: Fine print

**16:9 (wide — yt_masthead, taboola, gdn):**
- Split: esquerda 35% = produto hero; direita 65% = grid 2x2 de métricas ou 4 colunas horizontais
- Headline no topo horizontal
- CTA à direita ou rodapé

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean Nutrition Facts / Health Claim ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: creamy {BG_PRIMARY} with ultra-subtle paper-fiber texture at 6% opacity
- Top 10-18%: optional headline "{HEADLINE}" in {TEXT_PRIMARY}, Inter Bold 38pt, max 2 lines
- 18-50%: Product hero image — photorealistic {PRODUCT_HERO_VISUAL}, centered or slightly left-biased, clean neutral background, front-lit at 0-15 degrees with soft light, vertical drop shadow beneath at 24px blur 15% opacity
- Main metrics grid 50-75%: {METRIC_COUNT} metric cards in row or 2x2:
  - Each card: massive number "{METRIC_N_VALUE}" in emerald {BG_PRIMARY_2} Inter Black 96pt
  - Unit suffix (g, %, mg, kcal) in Inter Bold 38pt right-adjacent
  - Small label below "{METRIC_N_LABEL}" in navy Inter SemiBold 22pt uppercase letterspaced
  - Tiny icon accent (check, leaf, flame) above or beside label in emerald
- 75-85%: validated health claim "{HEALTH_CLAIM}" in Inter Medium 18pt navy, with ANVISA-compliant language
- CTA 85-92%: full-width button "{CTA_TEXT}" — solid emerald {TEXT_PRIMARY_2} pill with white bold text
- Bottom 92-100%: compliance fine-print "{DISCLAIMER}" in 12pt medium gray

STYLE:
- Modern functional-food packaging aesthetic — think RXBAR, Huel, Yopro, Vitafor premium line
- Numbers dominate visually, product is secondary context
- Flat UI for metrics, photographic for product only
- All typography solid flat colors, correct spelling mandatory
- Sharp clean layout, generous white space, feels scientific not clinical
- Mobile-first legibility
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Metrics grid (hero numbers)
2. Product hero
3. Headline
4. CTA button
5. Health claim
6. Disclaimer

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 12-20%: Headline or product name
- 20-45%: Product hero enlarged and centered
- 45-80%: Metrics stacked vertically (one per row), number dominant with unit and label beside
- 80-88%: Full-width CTA button
- 88-92%: Disclaimer fine-print

Everything else (palette, typography scale, shadow) identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola)

```
Replace COMPOSITION with horizontal split:
- Top 12%: headline single-line
- Left 35%: Product hero centered
- Right 65%: Metrics in 2x2 grid or 4 horizontal columns, numbers maintained at hero size
- Bottom-right: CTA button compact
- Bottom-left: disclaimer fine-print

Same palette, typography, photographic style.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Whey Protein Yopro 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"2kg protein powder tub, white label with green accents, premium supplement packaging"` |
| `PRODUCT_CATEGORY` | sim | — | `"functional-food"` (supplement/protein-bar/drink/functional-food) |
| `PRODUCT_STYLE` | sim | `"clinical-premium"` | `"clinical-premium"` / `"natural-organic"` / `"sports-performance"` |
| `HEADLINE` | não | — | `"A PROTEÍNA QUE\nVOCÊ PROCURA"` |
| `METRIC_COUNT` | sim | `"4"` | `"3"` / `"4"` (máx 4 para legibilidade) |
| `METRIC_1_VALUE` | sim | — | `"27"` |
| `METRIC_1_UNIT` | sim | — | `"g"` |
| `METRIC_1_LABEL` | sim | — | `"PROTEÍNA"` |
| `METRIC_2_VALUE` | sim | — | `"0"` |
| `METRIC_2_UNIT` | sim | — | `"g"` |
| `METRIC_2_LABEL` | sim | — | `"AÇÚCAR"` |
| `METRIC_3_VALUE` | sim | — | `"120"` |
| `METRIC_3_UNIT` | sim | — | `"kcal"` |
| `METRIC_3_LABEL` | sim | — | `"CALORIAS"` |
| `METRIC_4_VALUE` | não | — | `"100"` |
| `METRIC_4_UNIT` | não | — | `"%VD"` |
| `METRIC_4_LABEL` | não | — | `"B12"` |
| `HEALTH_CLAIM` | sim | — | `"Fonte de 12 vitaminas e minerais"` |
| `DISCLAIMER` | não | — | `"% Valor Diário baseado em dieta de 2000 kcal"` |
| `CTA_TEXT` | sim | `"COMPRAR AGORA"` | `"EXPERIMENTAR"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (data-driven):**
```
99,9% de pureza. 5g por dose. 60 doses por pote.

Não precisamos inventar claim — os números falam sozinhos.

Creatina Douravita 300g. Laboratório próprio. Pureza testada lote a lote.
```

**Primary Text — Variação B (comparação):**
```
Antes de comprar creatina, pergunta 3 coisas:

1. Qual o % de pureza? (deve ser 99%+)
2. Tem açúcar adicionado? (a melhor não tem)
3. Onde é feita? (laboratório próprio > terceirizado)

Douravita responde 99,9% | zero | Fortaleza.

O resto você decide.
```

**Primary Text — Variação C (direta):**
```
5g/dia. 60 dias. 99,9% pura.

R$ 89 o pote. Frete grátis acima de R$ 99.
```

**Título do anúncio (headline):**
- A: `99,9% pura. Zero mistério.`
- B: `Creatina com laudo lote a lote`
- C: `60 doses de creatina premium`

## Variações A/B do Formato

1. **V1 — Comparação com Concorrente:** substitui 1 dos cards por comparação "Douravita: 99,9% | Média do mercado: 92%". Poderoso mas exige dado público ou fonte verificável.
2. **V2 — Ingrediente em Destaque:** amplia 1 número (ex: "27g de PROTEÍNA") para ocupar 60% do card; outros nutrientes minimizam em lista. Usar quando um nutriente é o vendedor único.
3. **V3 — Antes/Depois (cientifico):** formato em duas colunas mostrando o perfil nutricional vs "alimento equivalente" (ex: whey vs 4 ovos). Contextualiza o valor.

## Compliance (BR)

- **ANVISA RDC 27/2010 e 54/2012:** claims nutricionais são regulamentados. "Fonte de" requer 15% VD por porção; "Rico em" requer 30%; "Light" requer 25% menos de nutriente específico. Nunca inventar claim — usar só o que a tabela nutricional registrada autoriza.
- **CDC + Art. 37:** número exagerado (ex: "99.99% pureza" quando lote é 98%) é propaganda enganosa sujeita a multa. Manter dados do laudo vigente.
- **Meta Ads:** claims de saúde são categoria sensível. Evitar linguagem de cura ("cura cansaço", "elimina dor"). Usar linguagem ANVISA-compliant ("ajuda a", "contribui para", "fonte de").
- **Produto saúde (Douravita):** obrigatório disclaimer "Consumir este produto conforme recomendação de profissional de nutrição ou saúde" se alegação for específica. Fine-print é obrigatório.

## Export Specs

- Formato: PNG (preferido pela nitidez dos números) ou JPG 92%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F213-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Selos oficiais (Orgânico, Vegan, Gluten-Free, ANVISA) — usar logo real
- Seta do CTA
- Logo da marca em miniatura
- QR code para landing com tabela nutricional completa
- Tabela nutricional oficial (PDF link)
- URL / short link

## Erros Comuns

1. **Claim sem prova:** afirmar "% pureza" ou "mg/dose" sem ter laudo que sustente = risco regulatório alto. Só exibir dados do registro vigente.
2. **Hierarquia invertida:** produto dominando 70% do frame e números pequenos — o formato é sobre números. Inverter proporção.
3. **Linguagem de cura:** "emagrece", "cura", "elimina" são proibidas em suplementos. Sempre "ajuda a", "auxilia no", "contribui para".
