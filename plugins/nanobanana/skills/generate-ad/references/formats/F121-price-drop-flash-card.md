---
id: F121
template_version: 2.0
name: Price-Drop Flash Card
category: E-Commerce & DTC
subcategory: Promo & Liquidation
industry: multi
ad_type: static
angles:
- urgencia
- conversao
- ancoragem-preco
- liquidacao
funnel_stages:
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
- liquidacao
- match-concorrente
- retargeting
- flash-sale
avoid_for:
- premium-luxo
- b2b-enterprise
- cold-audience
- brand-awareness
event_tags:
- black-friday
- cyber-monday
- flash-sale
- liquidation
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
    reason: Native — visual agressivo viola diretrizes editoriais
  - id: taboola_feed_square
    reason: Native — CTA de botão na imagem é reprovado
  - id: taboola_midarticle
    reason: Native — preço riscado parece retail, não native content
  - id: yt_masthead
    reason: Formato 16:9 — preço não ancora em wide, usar F125
  - id: gdn_leaderboard
    reason: 728x90 — estreito demais para hierarquia do formato
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para preço+produto+CTA
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop — perde impacto dos pixels do preço
template_color_defaults:
  BG_PRIMARY: '#E63946'
  BG_SECONDARY: '#FF6B35'
  HIGHLIGHT_BURST: '#FFD60A'
  TEXT_MUTED: '#9CA3AF'
  BADGE_TEXT: '#FFFFFF'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, studio lighting with
  hard key light from top-left at 45 degrees, subtle specular highlights on surface,
  drop shadow beneath at 45 degrees with 30% opacity soft blur, product rotated 15
  degrees on Y-axis for dynamism
---

# Price-Drop Flash Card

Anúncio estático de redução de preço — preço antigo riscado, preço novo em destaque sobre fundo saturado de urgência. Usar para liquidação rápida, match de concorrente, pico de conversão em data comemorativa ou reaquecimento de retargeting.

## Psicologia

- **Ancoragem + Urgência:** o preço riscado cria referência mental; a escassez temporal trava a decisão.
- **Prova de desconto visível:** selo percentual (%) é processado pré-atenção — aumenta clique mesmo sem ler o copy.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente vermelho→laranja saturado (#E63946 → #FF6B35)
- Texto principal: branco puro (#FFFFFF)
- Preço antigo: cinza médio riscado (#9CA3AF)
- Preço novo: amarelo impacto (#FFD60A) sobre branco, ou branco sobre faixa amarela
- CTA: preto sólido (#000000) com texto branco

**Tipografia:**
- Preço novo: sans-serif ultra-bold condensada (Impact, Anton, Montserrat Black) — maior elemento da imagem
- Headline: Montserrat Bold caixa alta
- Body/CTA: Inter SemiBold

**Iluminação do produto:** key light a 45° vinda do topo-esquerda, luz **hard** para bordas definidas. Specular highlight sutil na embalagem (evita aparência plástica barata). Drop shadow sob o produto: ângulo 45°, blur 20px, preto 30% opacidade.

**Fundo:** gradiente solid-color com **5% noise/grain** adicionado — evita banding em compressão JPEG do Meta.

**Saturação:** cores de fundo alta saturação; produto mantém tom natural (sem aberração cromática nas embalagens claras).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Produto hero à esquerda-centro (40% da largura), levemente inclinado 15° no eixo Y
2. Preço novo GIGANTE à direita-centro (ocupa 35% da altura)
3. Preço antigo riscado acima do preço novo, ~40% menor
4. Selo circular "-X%" top-right com rotação -8°
5. Headline em 1-2 linhas top-left (max 6 palavras)
6. CTA retangular na base
7. SCARCITY_TAG opcional em faixa preta inferior

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Stack vertical com safe zones: evitar top 250px (profile bar) e bottom 250px (nav/swipe)
- Top 15%: Headline
- 15-60%: Produto hero centralizado, maior que em 4:5
- 60-80%: Preço novo dominante (centro absoluto), preço antigo riscado logo acima, selo circular à direita
- 80-90%: CTA
- 90-100%: SCARCITY_TAG (fora da safe zone, ok se perder)

**16:9:** NÃO SUPORTADO. Formato horizontal wide quebra a hierarquia do preço dominante. Usar F125 (Price-Drop Banner Horizontal) para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-impact Price-Drop Flash Card ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: saturated gradient from {BG_PRIMARY} to {BG_SECONDARY}, with subtle 5% film grain texture overlay, no banding
- Left-center (40% width): {HERO_SCENE}
- Right-center: massive new price "{CURRENCY_SYMBOL}{NEW_PRICE}" in white ultra-bold condensed sans-serif (Impact / Anton style), occupying 35% of image height, solid flat color typography, zero shadow on the text itself, {HIGHLIGHT_BURST} rectangular burst behind the price with 20px margin from edges
- Just above new price: old price "{CURRENCY_SYMBOL}{OLD_PRICE}" in {TEXT_MUTED}, 40% smaller than new price, single diagonal strike-through line
- Top-right corner: circular red badge with {BADGE_TEXT} bold text "-{DISCOUNT_PERCENT}% OFF", rotated -8 degrees for energy, fully contained within safe area
- Top-left: headline "{HEADLINE}" in white bold uppercase, max 2 lines, Montserrat Bold style, solid flat white
- Bottom center: {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}", clean typography only, no icon inside button
- Optional bottom strip: thin black bar with bright yellow text "{SCARCITY_TAG}"

STYLE:
- Clean minimalist commercial design, high contrast, mobile-first legibility
- All text elements use solid flat colors with correct spelling mandatory
- Only the hero product has photographic lighting — all UI elements are flat
- Custom photography style, editorial polish, no stock-photo feel
- Product must look premium despite aggressive discount framing
- Scroll-stopping: readable at Instagram thumbnail size (~200px tall)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. New price with yellow burst
3. Discount badge
4. Headline
5. CTA
6. Scarcity tag (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-25%): Headline "{HEADLINE}" centered, white bold uppercase
- Middle-upper (25-55%): Product hero centered and enlarged, same lighting specs
- Middle-lower (55-80%): New price "{CURRENCY_SYMBOL}{NEW_PRICE}" in ultra-bold white with yellow rectangular burst, old price struck-through above, circular discount badge "-{DISCOUNT_PERCENT}%" to the right of the price
- Lower (80-90%): CTA button full-width black with white text
- Bottom strip (if present): scarcity tag bar

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label reading DOURAVITA CREATINA 300g, screw-top lid, premium supplement aesthetic"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/beauty/tech/fashion/food/home) |
| `PRODUCT_STYLE` | sim | — | `"premium"` (minimalist/retro/premium/luxury/playful) |
| `OLD_PRICE` | sim | — | `"149"` |
| `NEW_PRICE` | sim | — | `"89"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` / `"€"` |
| `DISCOUNT_PERCENT` | sim | — | `"40"` (mínimo 15) |
| `HEADLINE` | sim | — | `"CREATINA PREMIUM\nPELA METADE DO PREÇO"` |
| `TONE` | sim | `"urgent"` | `"urgent"` / `"playful"` / `"aggressive"` / `"premium-discount"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `SCARCITY_TAG` | sim | `"OFERTA POR TEMPO LIMITADO"` | `"SÓ HOJE"` / `"ÚLTIMAS 48H"` |
| `CTA_TEXT` | não | `"COMPRAR AGORA"` | `"GARANTIR OFERTA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#1E3A8A"` (substitui o fundo vermelho) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (urgência pura):**
```
Última chance de garantir sua creatina premium pela metade do preço. 🔥

✅ 300g — rende até 90 dias
✅ Pureza laboratorial testada
✅ Frete grátis acima de R$ 99

Oferta acaba em 48h ou enquanto durar o estoque.
```

**Primary Text — Variação B (ancoragem + prova):**
```
R$ 149 por R$ 89. Não é erro de preço.

É o mesmo pote de creatina que + de 12 mil atletas já compraram — só que por 40% menos até domingo.

Pega antes de acabar.
```

**Primary Text — Variação C (direta / playful):**
```
Passa o cartão agora ou chora depois.

Creatina Douravita 300g por R$ 89 (de R$ 149).
Só até sexta.
```

**Título do anúncio (headline):**
- A: `Creatina 300g por R$ 89`
- B: `40% OFF — Só esta semana`
- C: `R$ 60 de desconto`

## Variações A/B do Formato

1. **V1 — Fundo Preto:** substitua fundo vermelho/laranja por preto (#0A0A0A) + preço novo em amarelo #FFD60A. Percebido como "premium discount" (Apple/Nike). Use quando `PRODUCT_STYLE: premium` ou `luxury`.
2. **V2 — Sem Selo Circular:** remova badge "-X%" e aumente o preço novo em +20%. Mais clean, menos "retail". CTR geralmente menor mas CPA melhor para audiência quente.
3. **V3 — Split Vertical:** metade esquerda = preço antigo sobre cinza; metade direita = preço novo sobre amarelo. Comparação lado-a-lado mais explícita.

## Compliance (BR)

- **CDC + Art. 37:** preço riscado deve corresponder a preço efetivamente praticado nos últimos 30 dias (evitar "desconto maquiado"). Se fictício → propaganda enganosa.
- **Meta Ads:** ad pode ser reprovado se `DISCOUNT_PERCENT >= 70` sem justificativa (parece scam). Manter ≤ 60% para aprovação estável.
- **Produto saúde (Douravita):** suplementos não podem prometer cura/emagrecimento na imagem — manter headlines focados em preço, não em efeito.

## Export Specs

- Formato: PNG (preferido, sem compressão em texto) ou JPG 90% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB para carregamento rápido no feed
- DPI: 72 (web), não precisa mais
- Nome do arquivo: `F121-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA (modelo gera torto 50% das vezes)
- QR code
- Logo da marca em miniatura (rodapé)
- Termos legais em fonte pequena ("*consulte condições")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Preço novo pequeno:** se não ocupa ≥30% da altura do frame, o cérebro não ancora. Aumente tipograficamente.
2. **Desconto <15%:** abaixo disso não justifica a estética agressiva — usar formato F131 (Bundle Value Stack).
3. **CTA genérico ("Saiba mais"):** formato é BOFU, CTA precisa ser transacional ("Comprar Agora", "Garantir Oferta").
