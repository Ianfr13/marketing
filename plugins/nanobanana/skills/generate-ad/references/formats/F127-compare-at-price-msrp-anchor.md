---
id: F127
template_version: 2.0
name: Compare-at-Price / MSRP Anchor
category: E-Commerce & DTC
subcategory: Pricing & Anchor
industry: multi
ad_type: static
angles:
- ancoragem-preco
- comparison
- value-framing
- conversao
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
- price-comparison
- retargeting
- match-concorrente
avoid_for:
- premium-luxo
- cold-audience
- brand-awareness
event_tags:
- black-friday
- cyber-monday
- match-price
- annual-sale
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
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1920x1080
  - id: gdn_billboard
    name: GDN Billboard
    aspect: 970x250
    pixels: 970x250
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — comparação de preços viola editorial
  - id: taboola_feed_square
    reason: Native — visual de competição de preço parece retail
  - id: taboola_midarticle
    reason: Native — hierarquia de preço riscado fora do contexto
  - id: gdn_leaderboard
    reason: 728x90 — sem altura para 2 preços comparados + produto
  - id: gdn_mobile_banner
    reason: 320x50 — comparação de preço ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop — preços pequenos perdem legibilidade
template_color_defaults:
  BG_PRIMARY: '#E5E7EB'
  BG_SECONDARY: '#FACC15'
  TEXT_PRIMARY: '#0A0A0A'
  ACCENT: '#6B7280'
  TEXT_MUTED: '#6B7280'
  ACCENT_2: '#0A0A0A'
  BADGE_BG: '#10B981'
  BADGE_TEXT: '#FFFFFF'
  CTA_BG: '#2563EB'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL} positioned to slightly
  overlap both columns (product crosses the divider), studio lighting with soft key
  light from top-left at 45 degrees, subtle drop shadow beneath at 45 degrees 22%
  opacity 16px blur
template_text_defaults:
  ACCENT: '#F59E0B'
  ACCENT_2: '#FACC15'
  BADGE_BG: '#F59E0B'
  BADGE_TEXT: '#1E3A8A'
  MSRP_PRICE: '129'
  OUR_PRICE: '79'
  SAVINGS: '50'
  STORE_LABEL: Loja Oficial Douravita
  TEXT_MUTED: '#94A3B8'
  TEXT_PRIMARY: '#FFFFFF'
  TRUST_MICRO: Frete grátis acima de R$ 99
---

# Compare-at-Price / MSRP Anchor

Anúncio estático que compara explicitamente o preço "no mercado" (MSRP, concorrente ou preço original do fabricante) com o preço na loja — usando ancoragem visual lado a lado ou em stack vertical. Diferente do F121 (Price-Drop), aqui o foco é prova de que você oferece o melhor valor vs. o mercado, não uma promoção temporária.

## Psicologia

- **Ancoragem por contraste:** colocar "MSRP R$ 249" imediatamente ao lado de "Aqui R$ 149" cria um ponto de referência que inflaciona a percepção de valor do preço menor.
- **Redução de pesquisa:** mostrar a comparação no anúncio elimina a necessidade do cliente "conferir em outros sites" — o cérebro processa o diferencial e decide mais rápido.

## Visual DNA

**Paleta (uso exato):**
- Fundo: split duplo (metade cinza neutro #E5E7EB para coluna MSRP, metade amarelo impacto #FACC15 ou verde sucesso #10B981 para coluna "Nosso preço"); ou fundo único claro com colunas separadas por divisor
- Preço MSRP/concorrente: cinza médio (#6B7280) com strike line
- Preço "nosso": verde #10B981 ou preto ultra-bold (#0A0A0A)
- Diferença/economia: badge amarelo (#FACC15) com borda preta
- CTA: azul confiança (#2563EB) ou preto (#0A0A0A)
- Texto headline: preto sobre claro

**Tipografia:**
- Preço "nosso" (destaque): Montserrat Black ultra-bold, 56-72pt
- Preço MSRP (riscado): Montserrat Bold com strike, 40-48pt
- Labels ("MSRP" / "AQUI"): Inter SemiBold caixa alta, 16-18pt
- Headline: Montserrat Bold caixa alta
- CTA: Montserrat Bold caixa alta

**Iluminação do produto:** key light a 45° do topo, luz **soft** para produto limpo. Specular discreto. Drop shadow: ângulo 45°, blur 16px, preto 22% opacidade.

**Fundo:** cores chapadas com **3% noise**. Divisor entre as duas colunas em linha sólida 2px ou sombra suave para separar visualmente MSRP vs Nosso.

**Saturação:** produto em tom natural; cores das colunas em alta saturação para criar contraste visceral entre "caro" (cinza morto) e "nosso" (vivo).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline top-center (max 6 palavras): "NÃO PAGUE MAIS CARO"
2. Divisão vertical da imagem em 2 colunas:
   - Esquerda (cinza): label "MSRP / MERCADO" + preço riscado gigante
   - Direita (amarelo/verde): label "AQUI NA DOURAVITA" + preço em destaque
3. Produto hero posicionado no centro exato, sobrepondo as duas colunas (cria visual "atravessa o divisor")
4. Badge circular "ECONOMIZE R$ X" flutuando top-right
5. CTA retangular na base full-width

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-20%: Headline centralizada
- 20-50%: Produto hero centralizado
- 50-65%: Split horizontal em 2 blocos — bloco superior cinza "MSRP R$ 249" riscado, bloco inferior amarelo "AQUI R$ 149" em ultra-bold
- 65-78%: Badge "ECONOMIZE R$ 100" em faixa verde
- 78-92%: CTA full-width
- 92-100%: Micro-selo de garantia (ok perder)

**16:9 (yt_masthead, gdn_billboard):** SUPORTADO. Layout wide coloca produto à esquerda, split de 2 preços em colunas ao centro-direita, CTA na extrema direita. Hierarquia horizontal funciona bem em banners largos porque o olho lê esquerda-direita naturalmente a comparação.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean Compare-at-Price anchor ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: vertical split in two equal columns. Left column {BG_PRIMARY}, right column {BG_SECONDARY}. Subtle 2px vertical divider between them, or soft gradient shadow to separate visually. Add 3% noise overlay to prevent banding
- Top center (spanning both columns): bold uppercase headline "{HEADLINE}" in {TEXT_PRIMARY}, Montserrat Bold style, 2 lines maximum
- Left column (gray side, labeled MSRP):
 - Small uppercase label "MSRP / MERCADO" at top in Inter SemiBold {ACCENT}
 - Large strikethrough price "{CURRENCY_SYMBOL}{MSRP_PRICE}" in Montserrat Bold {TEXT_MUTED} with bold diagonal strike line
- Right column (yellow side, labeled here):
 - Small uppercase label "{STORE_LABEL}" at top in Inter SemiBold {ACCENT_2}
 - Massive "{CURRENCY_SYMBOL}{OUR_PRICE}" in Montserrat Black ultra-bold {TEXT_PRIMARY}, occupying 30% of column height
- Center of image: {HERO_SCENE}
- Top-right floating badge: circular {BADGE_BG} badge with {BADGE_TEXT} bold text "ECONOMIZE {CURRENCY_SYMBOL}{SAVINGS}", rotated -8 degrees
- Bottom center: rectangular CTA button in {CTA_BG} (or black) with white uppercase bold text "{CTA_TEXT}", clean typography
- Optional micro-badge bottom corner: "{TRUST_MICRO}" in tiny gray text

STYLE:
- Clean e-commerce design with strong price-anchor contrast
- All typography uses solid flat colors with correct spelling mandatory
- Only the hero product has photographic lighting — columns and UI elements stay flat
- Product must visually "bridge" both columns to show "same product, different price"
- Commercial photography polish, no stock-photo feel
- Scroll-stopping: readable at Instagram thumbnail size (~200px tall)
- Clear visual hierarchy: headline → product → price comparison → CTA
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero (centered, bridges columns)
2. Our price (massive right side)
3. MSRP price (strikethrough left)
4. Savings badge
5. Headline
6. CTA
7. Trust micro-badge (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): Headline "{HEADLINE}" centered, bold uppercase dark
- Middle-upper (20-50%): Product hero centered and enlarged
- Middle (50-65%): Horizontal split — top half gray block with "MSRP" label and strikethrough price "{CURRENCY_SYMBOL}{MSRP_PRICE}", bottom half yellow block with "AQUI" label and ultra-bold "{CURRENCY_SYMBOL}{OUR_PRICE}"
- Middle-lower (65-78%): Green banner "ECONOMIZE {CURRENCY_SYMBOL}{SAVINGS}" full-width
- Lower (78-92%): CTA full-width blue/black with white bold text
- Bottom (92-100%): Trust micro-badge

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (Masthead/Billboard)

```
Replace COMPOSITION with wide horizontal layout:
- Left third (0-33%): Product hero large, key light from top-right at 45 degrees
- Center third (33-66%): Split vertical in two stacked rows — top row gray "MSRP {CURRENCY_SYMBOL}{MSRP_PRICE}" strikethrough, bottom row yellow "AQUI {CURRENCY_SYMBOL}{OUR_PRICE}" ultra-bold
- Right third (66-100%): Headline "{HEADLINE}" top, savings badge below, CTA button bottom
- Full width: subtle yellow accent strip at the bottom edge

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, premium supplement, 300g size"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"clean-commerce"` |
| `MSRP_PRICE` | sim | — | `"249"` |
| `OUR_PRICE` | sim | — | `"149"` |
| `SAVINGS` | sim | — | `"100"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `STORE_LABEL` | sim | `"AQUI NA DOURAVITA"` | `"DOURAVITA DIRECT"` / `"PREÇO DO SITE"` |
| `HEADLINE` | sim | — | `"NÃO PAGUE\nMAIS CARO"` |
| `CTA_TEXT` | não | `"COMPRAR MELHOR PREÇO"` | `"GARANTIR"` / `"APROVEITAR"` |
| `TONE` | sim | `"confident"` | `"confident"` / `"institutional"` / `"aggressive"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TRUST_MICRO` | não | `"Entrega em 48h"` | `"Garantia 7 dias"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (ancoragem direta):**
```
No mercado: R$ 249.
Na Douravita: R$ 149.

Mesma creatina premium, mesma pureza laboratorial, mesma embalagem 300g. 

R$ 100 de diferença, só porque a gente não revende — vende direto ao consumidor.

Confere.
```

**Primary Text — Variação B (educativa):**
```
Por que creatina importada custa R$ 249 nas lojas?

Porque tem 4 intermediários no caminho: importador → distribuidor → atacado → loja.

A Douravita vende direto da fábrica. Você paga R$ 149.
```

**Primary Text — Variação C (confrontativa):**
```
Continua comprando creatina a R$ 249?

A nossa é igual (ou melhor), custa R$ 149 e chega em 48h. Clica e compara tu mesmo.
```

**Título do anúncio (headline):**
- A: `De R$ 249 por R$ 149`
- B: `Não pague mais caro`
- C: `Economize R$ 100`

## Variações A/B do Formato

1. **V1 — Versus Concorrente Nomeado:** substitua label "MSRP" por nome do concorrente específico (se legalmente permitido) — ex.: "Outras lojas" → "Douravita". CTR maior, risco jurídico maior.
2. **V2 — Cortado em Diagonal:** em vez de split vertical, use corte diagonal 45° separando os dois lados com efeito "rasgo de papel". Visual mais energético, performa melhor em audiência jovem.
3. **V3 — Vertical Stack com Selo "Menor Preço do Brasil":** sem split de cores, stack vertical simples MSRP→Nosso + selo central "MENOR PREÇO DO BRASIL". Mais institucional, menos agressivo.

## Compliance (BR)

- **CDC + Art. 37:** o MSRP mencionado deve ser preço real praticado em algum lugar do mercado (fabricante, marketplace, concorrente). Inventar MSRP inflado = propaganda enganosa.
- **Meta Ads:** comparar com concorrente nomeado está na zona cinzenta — se fizer, ter prints/prova de que o preço do concorrente está correto na data do anúncio.
- **Conar:** comparativos de preço são permitidos, desde que verificáveis e não denigrem concorrente.
- **Produto saúde (Douravita):** sem promessas terapêuticas na imagem — foco 100% no preço.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F127-{produto-slug}-{msrp}-vs-{nosso}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- QR code
- Logo da marca em miniatura (rodapé)
- Termos legais em fonte pequena ("*MSRP conforme fabricante em DD/MM/AAAA")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **MSRP pouco maior que o nosso preço:** diferencial abaixo de 20% não justifica a estética de comparação — fica fraco. Abaixo disso, usar F121 (Price-Drop) ou F123 (Free Shipping).
2. **Produto só em uma coluna:** se o produto hero está todo dentro da coluna amarela (sem atravessar o divisor), o cérebro lê as duas colunas como "produtos diferentes", não mesmo produto. Sempre fazer o produto atravessar visualmente.
3. **Cor das colunas invertida:** se a coluna MSRP for a amarela vibrante e a nossa for cinza, o cérebro âncora no MSRP como "melhor". Sempre dar destaque cromático ao preço que você quer vender.
