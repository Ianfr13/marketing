---
id: F469
template_version: 2.0
name: Urgency / Low Stock Alert
category: E-Commerce & DTC
subcategory: Retargeting & Remarketing
industry: multi
ad_type: static
angles:
- escassez
- urgencia
- ultimas-unidades
- fomo-estoque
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
- conversao-carrinho-abandonado
- flash-conversion
- retargeting-hot
- breakpoint-ceticismo
avoid_for:
- cold-audience
- premium-luxo
- brand-awareness
event_tags:
- estoque-limitado
- ultima-chamada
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
  - id: gdn_medium_rectangle
    name: GDN Medium Rectangle
    aspect: '1:1'
    pixels: 300x250
  - id: gdn_half_page
    name: GDN Half Page
    aspect: '1:2'
    pixels: 300x600
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — estoque baixo é agressivo, viola editorial
  - id: taboola_midarticle
    reason: Native — contador de estoque lê como spam urgente
  - id: yt_masthead
    reason: 16:9 disponível apenas em banner menor
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para contador + produto
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — barra de progresso fica ilegível
template_color_defaults:
  BG_PRIMARY: '#991B1B'
  BG_SECONDARY: '#0F0F0F'
  TEXT_PRIMARY: '#FFFFFF'
  TEXT_PRIMARY_2: '#FBBF24'
  ACCENT: '#FBBF24'
  CTA_BG: '#FBBF24'
  CTA_TEXT: '#FFFFFF'
---

# Urgency / Low Stock Alert

Anúncio estático de alerta de estoque baixo — produto que o usuário viu está acabando. Combinação de contador numérico ("restam 7 unidades"), barra de progresso visual e tipografia agressiva. Usar em retargeting de carrinho abandonado 24-72h, quando o usuário já viu o produto e pode ser empurrado pela escassez.

## Psicologia

- **Escassez tangível:** número baixo e visível ("restam 7") é processado como ameaça de perda — ativa FOMO mais forte que desconto genérico.
- **Efeito corrida:** barra de progresso quase-esgotada visualiza o risco; o cérebro age pra não ser "o último a saber".

## Visual DNA

**Paleta (uso exato):**
- Fundo: vermelho profundo (#991B1B) ou preto com accent vermelho (#0F0F0F + #EF4444)
- Headings: branco puro (#FFFFFF)
- Contador de estoque: amarelo alerta (#FBBF24) com glow sutil
- Barra de progresso: gradient vermelho → amarelo
- CTA: amarelo sólido (#FBBF24) com texto preto

**Tipografia:**
- Headline ("ESTOQUE BAIXO"): Impact / Anton 44pt caixa alta
- Contador numérico: Inter Black 88pt (dominante)
- Label ("RESTAM"): Inter Medium 18pt tracked
- CTA: Montserrat Black 24pt caixa alta

**Iluminação do produto:** key light vermelho saturado topo-esquerda, rim light frio para dar drama. Specular intenso no produto. Drop shadow preta pesada: ângulo 90°, blur 40px, preto 60%.

**Fundo:** vermelho com 5% grain + leves listras diagonais 5% opacidade sugerindo "warning tape". Opcional: barras de aviso amarelo-preto (hazard stripes) no topo/rodapé (5px).

**Saturação:** máxima no vermelho de fundo, contador e CTA. Produto mantém saturação natural com tint vermelho sutil.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 8-18%: headline "ESTOQUE BAIXO" em caixa alta com ícone de alerta
2. 18-35%: contador GIGANTE ("7") + label "UNIDADES RESTANTES"
3. 35-45%: barra de progresso (gradient verde→amarelo→vermelho) ~85% preenchida em vermelho
4. 45-75%: produto hero à esquerda, nome + preço à direita
5. 75-88%: CTA amarelo
6. 88-100%: taxa de reposição ("Próxima remessa: 14 dias")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-22%: headline
- 22-40%: contador gigante centralizado
- 40-52%: barra de progresso full-width
- 52-78%: produto hero centralizado + preço
- 78-90%: CTA full-width amarelo
- 90-100%: taxa de reposição

**16:9 (wide — gdn_medium_rectangle, gdn_half_page):** SUPORTADO. Produto à esquerda, contador + barra à direita, CTA embaixo. Comprime mas funciona por ter hierarquia de 3 elementos.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-urgency low-stock alert ad in {ASPECT_RATIO} aspect ratio.

COMPOSITION (horizontal layout, aggressive urgency aesthetic):
- Background: {BG_PRIMARY} or {BG_SECONDARY} with red accent, with 5% film grain and subtle diagonal hazard stripes at 5% opacity
- Optional top and bottom thin yellow-black hazard tape stripes at 5px thickness
- Top 8-18%: headline "{HEADLINE}" in Impact/Anton heavy uppercase, {TEXT_PRIMARY}, with small triangle warning icon in {TEXT_PRIMARY_2}
- Middle-upper 18-35%: massive stock counter "{STOCK_COUNT}" in Inter {ACCENT} occupying 20% of image height with subtle glow, label "{COUNTER_LABEL}" below in Inter Medium white uppercase tracked
- Middle 35-45%: horizontal progress bar full-width (rounded corners) filled gradient green to yellow to red, approximately 85% filled in red, with small percentage label
- Lower-middle 45-75%: photorealistic hero of {PRODUCT_HERO_VISUAL} on the left side, lit with dramatic red-tinted key light from top-left at 45 degrees, cool rim light, intense specular, heavy drop shadow 90 degrees 60% opacity 40px blur; product name "{PRODUCT_NAME}" and price "{CURRENCY_SYMBOL}{PRICE}" on the right in white bold
- Lower 75-88%: rectangular {CTA_BG} CTA button with solid black bold text "{CTA_TEXT}"
- Bottom 88-100%: small white text "{RESTOCK_NOTE}"

STYLE:
- Hazard / alert aesthetic, scrolling-stop visual aggression
- Yellow and red are the only colors — product retains natural tone with slight red tint
- Typography is chunky, industrial, loud
- Must read as "URGENT" at thumbnail size
- Correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Stock counter
2. Product hero
3. CTA
4. Progress bar
5. Headline
6. Restock note

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-22%): headline with warning icon
- Middle-upper (22-40%): stock counter massive centered
- Middle (40-52%): progress bar full-width
- Middle-lower (52-78%): product hero centered + name + price
- Lower (78-90%): CTA full-width yellow
- Bottom (90-100%): restock note

Everything else (palette, lighting, typography) identical to base.
```

### Override 16:9 (GDN banners)

```
Replace COMPOSITION with wide two-column layout:
- Left 40%: product hero with red dramatic lighting
- Right 45%: headline + counter + progress bar stacked vertically
- Bottom 15%: CTA full-width yellow + restock note

Typography scales down ~20% to fit smaller canvas.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `HEADLINE` | sim | `"ESTOQUE BAIXO"` | `"ÚLTIMAS UNIDADES"` / `"ACABANDO AGORA"` |
| `STOCK_COUNT` | sim | — | `"7"` / `"12"` |
| `COUNTER_LABEL` | sim | `"UNIDADES RESTANTES"` | `"POTES EM ESTOQUE"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black supplement jar with gold foil label"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `PRICE` | sim | — | `"89"` |
| `CTA_TEXT` | sim | `"GARANTIR AGORA"` | `"COMPRAR ANTES QUE ACABE"` |
| `RESTOCK_NOTE` | sim | `"Próxima remessa: 14 dias"` | `"Sem previsão de reposição"` |
| `TONE` | sim | `"urgent"` | `"urgent"` / `"aggressive"` / `"matter-of-fact"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (fato seco):**
```
Restam 7 potes de Creatina Douravita deste lote. 📦

Próxima remessa só daqui 14 dias — se terminar antes, você fica sem durante 2 semanas de treino.

Se o pote já estava no seu carrinho, é agora.
```

**Primary Text — Variação B (transparência):**
```
A gente não fabrica pra ter estoque infinito — lote pequeno, pureza alta, esgota rápido.

Este lote: 7 potes ainda no estoque. Fila de reposição: 14 dias.
```

**Primary Text — Variação C (direta):**
```
7 potes. 14 dias pro próximo lote.
Se já era seu, garante agora.
```

**Título do anúncio (headline):**
- A: `Restam 7 potes`
- B: `Estoque acabando — 14 dias sem reposição`
- C: `Últimas unidades do lote`

## Variações A/B do Formato

1. **V1 — Barra sem Número:** apenas barra de progresso visual (sem contador numérico), headline "QUASE ACABANDO". Funciona quando o número real não é tão baixo mas você quer o visual.
2. **V2 — Countdown de Tempo:** em vez de unidades, contador de tempo ("Acaba em 3h 47min"). Para flash sales com deadline.
3. **V3 — Avatar de Compradores:** pequenos avatares dos últimos compradores ao lado do contador ("7 restam — 3 comprados nos últimos 10 min"). Funde escassez + prova social (F468).

## Compliance (BR)

- **CDC Art. 37:** estoque anunciado precisa ser real. Inventar escassez é propaganda enganosa e gera multa + class action. Conectar o creative a feed de estoque real.
- **Meta Ads:** "últimas unidades" repetido sem atualização dinâmica pode levar a reprovação por "false urgency". Usar Dynamic Creative + stock feed ou rotacionar variações.
- **Produto saúde (Douravita):** escassez não pode implicar urgência clínica ("compra antes de ficar sem energia"). Manter escassez logística/comercial.

## Export Specs

- Formato: PNG (preferido — glow do contador e barra de gradiente degradam em JPG) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F469-low-stock-{produto-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone no CTA
- QR code
- Logo da marca em miniatura
- Termos legais ("*estoque atualizado em tempo real")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Número de estoque alto demais:** "restam 47 unidades" não cria urgência. Funciona bem com 3-12. Acima, usar "enquanto durar".
2. **CTA passivo ("Saiba mais"):** formato é hot, CTA precisa ser transacional direto ("GARANTIR AGORA", "COMPRAR ANTES QUE ACABE").
3. **Contador estático:** se o número "7" aparece o mês inteiro nos ads, a audiência descobre e perde confiança. Atualizar via dynamic creative ou rotacionar lotes reais.
