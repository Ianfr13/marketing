---
id: F223
template_version: 2.0
name: Review / Food Critic Quote
category: Food & Beverage
subcategory: Social Proof & Authority
industry: food
ad_type: static
angles:
- social-proof
- autoridade
- testemunho
- credibilidade
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- social-proof
- posicionamento-premium
- trust-building
avoid_for:
- cold-audience
- liquidacao
- b2b-enterprise
event_tags:
- launch
- post-PR
- review-cycle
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
    name: Taboola Feed
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_midarticle
    name: Taboola Mid-article
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: yt_masthead
    reason: Texto de citação longo ilegível em video masthead
  - id: gdn_leaderboard
    reason: 728x90 — quote + atribuição não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — tipografia de citação perde peso
template_color_defaults:
  BG_PRIMARY: '#F5F1EA'
  ACCENT: '#F5A623'
  TEXT_PRIMARY: '#D4CFC4'
  ACCENT_2: '#1A1A1A'
  TEXT_MUTED: '#6B6B6B'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic small product shot "{PRODUCT_HERO_VISUAL}" on the left
  at 25% width with soft 45-degree key light and 20% opacity contact shadow, product
  name "{PRODUCT_NAME}" in Inter SemiBold on the right aligned left
template_text_defaults:
  CRITIC_NAME: Editorial Veja Saúde
  PUBLICATION_NAME: VEJA SAÚDE
  QUOTE_TEXT: O ômega-3 que definiu a nova geração de suplementos brasileiros.
---

# Review / Food Critic Quote

Anúncio estático com tipografia dominante de uma citação ("pull quote" estilo editorial) atribuída a crítico, veículo de imprensa ou cliente relevante, acompanhada de estrelas e foto do produto/prato menor. Usar para alavancar PR/review positivo em campanha de conversão, quebrar ceticismo de audiência morna e pedir venda com autoridade externa.

## Psicologia

- **Transferência de autoridade:** cérebro aceita afirmação da marca como verdade quando vem enquadrada por fonte externa respeitada (jornalista, crítico, veículo).
- **Pull quote em tipografia grande:** formato editorial sinaliza "isso é sério, não é propaganda comum" — aumenta tempo de atenção em 2-3x.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white jornal (#F5F1EA) ou preto editorial (#1A1A1A) para premium
- Aspas gigantes decorativas: cinza muito claro (#D4CFC4) 20% opacidade
- Texto principal da citação: preto carvão (#1A1A1A) sobre claro, OU branco quebrado (#F5F1EA) sobre preto
- Estrelas: amarelo ouro (#F5A623) — exatamente 5 estrelas preenchidas
- Atribuição/fonte: cinza médio (#6B6B6B)
- Accent: vermelho vinho (#8B1E3F) para nome do crítico ou veículo

**Tipografia:**
- Citação: Playfair Display ou Merriweather serif, 54pt itálico, line-height 1.2
- Atribuição (crítico + veículo): Inter Medium letter-spacing 0.1em uppercase, 20pt
- Nome do produto: Inter SemiBold, 22pt
- Estrelas: vetoriais sólidas, 40pt

**Iluminação do produto:** key light 45° top-left **soft**, ratio 2:1. Produto/prato foto é secundário ao texto, então iluminação limpa sem drama. Contact shadow: 50°, blur 30px, preto 20%.

**Fundo:** sólido com leve textura papel-jornal (3% grão). Opcional: faint horizontal rule line acima da citação para "autoridade editorial".

**Saturação:** tudo natural; citação em preto puro tem peso máximo. Estrelas dourado vivo contrasta.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 15%: 5 estrelas douradas preenchidas centralizadas
2. Centro-topo: aspas gigantes decorativas (" abertas) em cinza claro 200pt
3. Centro (40%): citação em serif itálico grande, 3-5 linhas, centralizada
4. Centro-base: aspas fechadas decorativas
5. Abaixo: atribuição em caps "— NOME DO CRÍTICO, VEÍCULO"
6. Base 20%: foto pequena do produto/prato à esquerda (25% largura) + nome do produto à direita em bold
7. Rodapé: linha fina horizontal + CTA texto underline

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: 5 estrelas douradas centralizadas
- 10-60%: Citação serif grande com aspas decorativas envelopando (mais vertical)
- 60-72%: Atribuição em caps
- 72-88%: Foto do produto centralizada + nome
- 88-95%: CTA underline

**16:9 (SUPORTADO — taboola_feed_thumbnail, taboola_midarticle):**
- Layout horizontal: estrelas + citação + atribuição à esquerda (60%) em coluna; produto/prato hero à direita (35%) com pouco espaço negativo
- Aspas decorativas ficam só na citação, menores

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial Review / Food Critic Quote ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (quote-dominant layout):
- Background: {BG_PRIMARY} with subtle 3% newsprint grain texture, no banding
- Top area (8-18%): five {ACCENT} stars centered, each star ~60px, evenly spaced
- Upper-center: giant decorative opening quotation mark in {TEXT_PRIMARY} at 20% opacity, approx 200pt, positioned above the quote text
- Center (25-55%): main quote "{QUOTE_TEXT}" in Playfair Display italic serif, dark charcoal {ACCENT_2}, 54pt, line-height 1.2, centered, max 4 lines
- Below quote: closing decorative quotation mark mirroring the opening, same light gray and opacity
- Below quotation: attribution "— {CRITIC_NAME}, {PUBLICATION_NAME}" in Inter Medium uppercase with 0.1em letter-spacing, {TEXT_MUTED}, smaller size
- Below attribution: thin horizontal rule line in medium gray
- Bottom area (75-92%): {HERO_SCENE}
- Bottom strip (92-98%): CTA "{CTA_TEXT}" in Inter SemiBold uppercase, underlined, charcoal color, NOT a button

STYLE:
- Editorial newspaper / food magazine pull-quote aesthetic
- Typography is HERO — product photo is secondary visual proof
- All text elements use solid flat colors with correct spelling mandatory
- Restrained, prestigious, NOT promotional
- Quote reads like a genuine review excerpt, not marketing copy
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Quote text
2. Five stars
3. Attribution
4. Product hero photo
5. Product name
6. CTA link

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (8-15%): Five gold stars centered
- Upper-middle (15-60%): Decorative quotation marks wrapping the quote "{QUOTE_TEXT}" in Playfair italic, slightly smaller to fit vertical
- Middle (60-72%): Attribution "— {CRITIC_NAME}, {PUBLICATION_NAME}" uppercase letter-spaced
- Lower-middle (72-88%): Small product hero centered, product name beneath
- Bottom (88-94%): CTA underline

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (Taboola)

```
Replace COMPOSITION with horizontal two-column layout:
- Left column (60% width): Five gold stars, quote text, attribution, horizontal rule, CTA link all stacked left-aligned
- Right column (35% width): Product hero photo larger, centered vertically, with soft shadow beneath
- Decorative quotation marks only subtle, small size

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with gold label, studio lit on off-white surface"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` |
| `QUOTE_TEXT` | sim | — | `"Dissolve como nenhuma outra. Prova de que pureza e sabor podem andar juntas."` |
| `CRITIC_NAME` | sim | — | `"Bia Motta"` |
| `PUBLICATION_NAME` | sim | — | `"Revista Nutri Performance"` |
| `STARS` | sim | `5` | `5` (sempre 5 cheias; se <5 usar F131) |
| `TONE` | sim | `"editorial"` | `"editorial"` / `"premium-black"` / `"minimalist"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `BG_COLOR` | sim | `"#F5F1EA"` | `"#1A1A1A"` (premium escuro) |
| `TEXT_COLOR` | sim | `"#1A1A1A"` | `"#F5F1EA"` (para fundo preto) |
| `CTA_TEXT` | não | `"LEIA A MATÉRIA"` | `"VER TODAS AS REVIEWS"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoridade):**
```
"Pureza laboratorial rara no mercado brasileiro."

Quem disse foi a Dra. Bianca Motta, nutricionista esportiva e colunista da Revista Nutri Performance, após testar 11 marcas em lote cego.

A Creatina Douravita foi a única a tirar 5/5 em pureza, dissolução e pós-consumo.

Link da matéria completa nas stories.
```

**Primary Text — Variação B (social proof):**
```
⭐⭐⭐⭐⭐ — Revista Nutri Performance

"Virou referência nos vestiários profissionais."

É o que o time da Bianca Motta concluiu depois de testar as principais marcas do mercado.

Creatina Douravita. Pureza laboratorial, preço justo.
```

**Primary Text — Variação C (curta):**
```
5 estrelas. Revista Nutri Performance.

"A creatina que virou referência."

Tá ali se você quiser.
```

**Título do anúncio (headline):**
- A: `⭐⭐⭐⭐⭐ Revista Nutri Performance`
- B: `"Virou referência" — Dra. Bianca Motta`
- C: `Review 5/5 — leia agora`

## Variações A/B do Formato

1. **V1 — Fundo Preto Editorial:** troque off-white por #1A1A1A + texto branco quebrado. Visual "magazine noturna" premium. Use quando marca tem posicionamento fine/boutique.
2. **V2 — Sem Foto de Produto:** remove foto na base, deixa quote totalmente dominante full-height. Mais editorial, menos commerce. Para reputation building.
3. **V3 — Logo do Veículo em Vez de Nome:** substitui texto "— REVISTA X" por logo do veículo pequeno no topo (se autorizado). Mais autoridade visual, precisa licença de uso.

## Compliance (BR)

- **CDC + Art. 37:** citação deve ser real e verificável. Fabricar review é propaganda enganosa com agravante (identidade falsa).
- **Direito de imagem:** nome de crítico/veículo exige autorização por escrito. Revistas geralmente cobram licença de uso.
- **Meta Ads:** reviews citados passam se identificáveis (nome completo + veículo). Quotes anônimos ("um cliente disse") são suspeitos de fraude.
- **ANVISA (suplementos):** citações não podem alegar eficácia terapêutica ("curou minha fadiga", "tratou minha anemia") — apenas qualidade do produto.

## Export Specs

- Formato: PNG (tipografia serif exige nitidez máxima)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F223-{produto-slug}-{critico-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo oficial do veículo (se licenciado)
- Foto real do crítico (pequena, circular, junto à atribuição)
- Logo da marca em miniatura (rodapé)
- URL/short link para matéria original
- Selo "⭐ verified review"
- Asterisco + disclaimer "*review orgânico, leia em [link]"

## Erros Comuns

1. **Quote genérica "excelente":** sem especificidade, parece inventada. Pegar virada de frase concreta ("dissolve como nenhuma outra") que fabricante não escreveria.
2. **Estrelas vazias misturadas:** 4/5 ou 3/5 no quote-card mata conversão. Formato só funciona com 5/5 cheias; se review é <5, usar F224 (Review Quote Honesto).
3. **Logo de veículo não licenciado:** risco jurídico alto. Só usar nome textual se licença não está confirmada.
