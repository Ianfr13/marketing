---
id: F392
template_version: 2.0
name: Mercado Livre / Marketplace Integration
category: Brasil & LATAM
subcategory: Marketplace / Retail Integration
industry: multi
ad_type: static
angles:
- trust-marketplace
- conveniencia
- prova-social
- brasilidade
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
- audiencia-marketplace
- trust-lowering
- frete-rapido
avoid_for:
- marca-premium-dtc-exclusiva
- b2b-enterprise
- assinatura-recorrente
event_tags:
- mercado-livre-full
- cyber-monday-ml
- dia-do-consumidor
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
    reason: Native — logo de marketplace de terceiro quebra editorial
  - id: taboola_midarticle
    reason: Native — ad parece retail puro
  - id: yt_masthead
    reason: 16:9 — layout não mantém hierarquia marketplace
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para logo ML + produto + trust
  - id: gdn_mobile_banner
    reason: 320x50 — não comporta logo do ML
  - id: fb_right_column
    reason: Low-res — selo Mercado Líder ilegível
template_color_defaults:
  BG_PRIMARY: '#FFE600'
  BADGE_BG: '#FF7733'
  ACCENT: '#3483FA'
  BADGE_BG_2: '#00A650'
  BADGE_TEXT: '#FFFFFF'
  CTA_BG: '#3483FA'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, soft studio lighting
  from top-left at 45 degrees, minimal specular highlights, soft drop shadow beneath
  at 45 degrees with 15% opacity blur, product straight on
---

# Mercado Livre / Marketplace Integration

Anúncio estático que promove a disponibilidade do produto no Mercado Livre, destacando selos de confiança (Mercado Líder, Full, Compra Garantida) e rapidez de entrega. Usar para capturar audiência que prefere comprar dentro do marketplace do que no site próprio, e para reforçar trust com prova social de reviews.

## Psicologia

- **Trust transferido do marketplace:** o Mercado Livre é a infraestrutura de confiança — comprar pelo ML parece mais seguro que em site desconhecido, reduzindo risco percebido.
- **Prova social quantificada:** rating em estrelas + número de vendas/reviews é um sinal de validação social processado em milissegundos.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: amarelo Mercado Livre (#FFE600) ou gradiente amarelo→branco
- Texto principal: azul Mercado Livre (#3483FA) ou preto antracite (#111111)
- Selo Mercado Líder: laranja/vermelho oficial (#FF7733)
- Selo Full (entrega rápida): verde (#00A650) com texto branco
- CTA: azul Mercado Livre (#3483FA) com texto branco, ou preto sólido

**Tipografia:**
- Headline: Proxima Nova Bold (fonte oficial ML) / Inter Bold caixa alta
- Preço: sans-serif ultra-bold (Inter Black, Anton)
- Body/CTA: Inter SemiBold
- Rating "5.0 (2.348 avaliações)": Inter Regular

**Iluminação do produto:** key light soft a 45° vinda do topo-esquerda, luz difusa marketplace-style. Produto chapado sem cast shadow complexo. Drop shadow sutil: ângulo 45°, blur 20px, preto 15% opacidade.

**Fundo:** amarelo ML flat ou gradiente suave amarelo→branco, com 3% noise para evitar banding. Evitar texturas — marketplace é percebido como neutro-funcional.

**Saturação:** média — amarelo do ML é saturado, então produto mantém tom natural para não competir.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top (10%): tarja com logo Mercado Livre oficial à esquerda + badge "MERCADO LÍDER" à direita
2. Produto hero centro-esquerda (40% da largura)
3. Centro-direita: preço grande + "12x R$ X,XX sem juros" abaixo
4. Stars rating + número de reviews ("★★★★★ 5.0 · 2.348 vendidos") acima do preço
5. Badge "FRETE FULL" verde no canto superior direito
6. CTA azul ML base: "COMPRAR NO MERCADO LIVRE"
7. Micro-texto base: "Compra Garantida • Chega em 24h"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px / bottom 250px
- Top (10-20%): Logo ML + badge Mercado Líder
- 20-55%: Produto hero centralizado
- 55-70%: Stars + reviews + preço
- 70-85%: CTA full-width azul
- 85-100%: Micro-texto compra garantida + FRETE FULL badge

**16:9:** NÃO SUPORTADO. Logo ML + produto + reviews + preço precisam de verticalidade. Usar F127 (Compare Price Anchor) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Mercado Livre marketplace ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: solid Mercado Livre {BG_PRIMARY} with 3% film grain for texture, no banding
- Top strip (10% of image height): white horizontal banner containing the Mercado Livre logo on the left (stylized handshake icon in yellow and navy) and an orange/red badge "MERCADO LÍDER" {BADGE_BG} on the right, clean Inter Bold typography
- Center-left (40% width): {HERO_SCENE}
- Upper-right (above price): gold star rating "★★★★★ {RATING}" in orange/gold color followed by gray text "({REVIEW_COUNT} avaliações)", Inter Regular
- Center-right: massive price "{CURRENCY_SYMBOL}{PRICE}" in ultra-bold condensed sans-serif (Anton / Inter Black), {ACCENT}, occupying 28% of image height
- Below price: smaller text "{INSTALLMENT_TEXT}" (e.g. "em 12x R$ 10,58 sem juros") in dark navy Inter SemiBold
- Top-right corner: {BADGE_BG} rectangular badge "FRETE FULL" {BADGE_BG_2} with {BADGE_TEXT} bold text, angled slightly, signifying fast shipping
- Top-left: headline "{HEADLINE}" in bold navy uppercase, Proxima Nova Bold style, max 2 lines, solid flat color
- Bottom center: blue rectangular CTA button {CTA_BG} with white bold text "{CTA_TEXT}" (e.g. COMPRAR NO MERCADO LIVRE)
- Thin bottom strip: small dark navy text "Compra Garantida • Chega em {SHIPPING_DAYS}"

STYLE:
- Marketplace-trust aesthetic, high contrast, mobile-first legibility
- All text elements use solid flat colors with correct spelling mandatory
- Only the product has photographic lighting — all UI elements are flat
- Mercado Livre logo must be rendered in official proportions
- Feels fast, safe, and retail-familiar
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Price + installments
3. Mercado Livre top strip
4. Stars + reviews
5. CTA
6. FRETE FULL badge
7. Microtext (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): white strip with ML logo + MERCADO LÍDER badge
- Middle-upper (20-55%): product hero centered, same soft lighting, FRETE FULL badge floating top-right
- Middle-lower (55-80%): stars + reviews + large price + installment text, centered
- Lower (80-90%): blue CTA button full-width
- Bottom strip: compra garantida microtext

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"everyday"` |
| `PRICE` | sim | — | `"127"` |
| `INSTALLMENT_TEXT` | sim | — | `"em 12x R$ 10,58 sem juros"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` |
| `RATING` | sim | — | `"5.0"` |
| `REVIEW_COUNT` | sim | — | `"2.348"` |
| `SHIPPING_DAYS` | sim | `"24h"` | `"24h"` / `"1-2 dias"` |
| `HEADLINE` | sim | — | `"COMPRE NO\nMERCADO LIVRE"` |
| `TONE` | sim | `"trust"` | `"trust"` / `"fast"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"COMPRAR NO MERCADO LIVRE"` | `"VER NO ML"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (trust marketplace):**
```
Agora você pode comprar a Creatina Douravita direto no Mercado Livre.

★★★★★ 5.0 (2.348 avaliações)
🚚 FRETE FULL — chega em 24h
🛡️ Compra Garantida ML

Em 12x de R$ 10,58 sem juros, ou R$ 127 à vista.

Link do anúncio no ML na bio.
```

**Primary Text — Variação B (prova social):**
```
2.348 avaliações no Mercado Livre. Nota 5.0.

Não precisa acreditar em mim — lê o que a galera falou.

Creatina Douravita 300g • R$ 127 • Chega em 24h com FRETE FULL.
```

**Primary Text — Variação C (direta):**
```
Quem prefere fechar tudo no Mercado Livre: já tá lá.

12x de R$ 10,58. FRETE FULL. Compra Garantida.

Link no ML direto na bio.
```

**Título do anúncio (headline):**
- A: `Creatina Douravita no Mercado Livre`
- B: `★5.0 com 2.348 avaliações`
- C: `FRETE FULL • Chega em 24h`

## Variações A/B do Formato

1. **V1 — Reviews em Destaque:** substitua o produto grande por 2-3 reviews reais renderizados em cards (foto do user, nota, texto curto). Prova social dominante — útil para cold audience.
2. **V2 — Comparação ML vs Site:** split vertical: esquerda "Site R$ 149", direita "ML R$ 127 com FRETE FULL". Mostra vantagem explícita do marketplace.
3. **V3 — Full Cinza (Official Look):** substitua amarelo por cinza claro #F5F5F5 com ML logo em destaque. Percebido como "listing oficial ML" — menos marketing, mais "página de produto".

## Compliance (BR)

- **Meli / política de marca:** o logotipo do Mercado Livre e selos (Mercado Líder, Full, Compra Garantida) exigem contrato de parceria ou aparência idêntica ao manual oficial. Não inventar selos.
- **CDC Art. 37:** reviews/estrelas devem ser reais e correspondentes ao listing. Reviews inventados = propaganda enganosa.
- **Meta Ads:** ads mencionando marketplaces de terceiros são aprovados desde que o link leve para a listing real.
- **Produto saúde (Douravita):** claim no preço/frete/reviews, nunca em efeito terapêutico.

## Export Specs

- Formato: PNG (preferido) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F392-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Logo Mercado Livre vetorial oficial (modelos erram o handshake stylized)
- Selos Mercado Líder / Full / Compra Garantida (SVGs oficiais)
- Ícone/seta dentro do botão CTA
- QR code da listing ML (opcional)
- Logo da marca em miniatura
- Termos legais ("*sujeito a disponibilidade no ML")
- Selos ANVISA / ABNT
- URL curta / short link

## Erros Comuns

1. **Logos ML falsos:** IA tende a gerar logotipo parecido mas incorreto. Sempre substituir por SVG oficial da Meli no pós-produção.
2. **FRETE FULL sem contrato:** só usar o selo "FULL" se o produto está efetivamente no programa — uso indevido pode resultar em denúncia e remoção da listing.
3. **Número de reviews desatualizado:** criar ad com "2.348 reviews" e deixar rodar 3 meses sem atualizar quebra credibilidade — revisar mensalmente.
