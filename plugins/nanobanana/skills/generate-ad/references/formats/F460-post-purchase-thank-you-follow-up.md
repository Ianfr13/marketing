---
id: F460
template_version: 2.0
name: Post-Purchase / Thank You Follow-Up
category: E-Commerce & DTC
subcategory: Retargeting & Lifecycle
industry: multi
ad_type: static
angles:
- post-purchase
- retention
- review-request
- loyalty
funnel_stages:
- bofu
funnel_stage_primary: bofu
audience_temp:
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- retention
- review-generation
- cross-sell
- loyalty-building
avoid_for:
- cold-audience
- prospecting
- premium-luxo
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
  - id: ig_stories
    name: Instagram Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
  - id: fb_messenger_inbox
    name: Messenger Inbox
    aspect: 1.91:1
    pixels: 1200x628
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native editorial — post-purchase card parece brand push, nao native content
  - id: taboola_midarticle
    reason: Idem — violates native editorial
  - id: yt_masthead
    reason: Formato 16:9 wide nao acomoda hierarquia vertical do card
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaco para copy de agradecimento
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — perde o tom warm do formato
template_color_defaults:
  BG_PRIMARY: '#FAF5EB'
  TEXT_PRIMARY: '#1A1A2E'
  BADGE_BG: '#C9A961'
  CTA_TEXT: '#FFFFFF'
  BADGE_TEXT: '#000000'
---

# Post-Purchase / Thank You Follow-Up

Anuncio estatico de agradecimento pos-compra que aparece no feed do cliente 1-7 dias apos a primeira entrega. O card combina tom caloroso ("Obrigado, Maria!"), um dica rapida de uso do produto e um CTA secundario (review, recompra, cross-sell). Usar para maximizar LTV do cliente mais quente da base.

## Psicologia

- **Momento de pico de satisfacao:** logo apos o unboxing, o cerebro associa a marca a dopamina da entrega — pedir review/upsell aqui converte 3x mais.
- **Reciprocidade:** o tom "obrigado" ativa norma social de retribuicao; o cliente fica predisposto a ajudar (review, indicacao, recompra).

## Visual DNA

**Paleta (uso exato):**
- Fundo: creme quente (#FAF5EB) ou verde-salvia suave (#D4E2D4)
- Headline/agradecimento: navy profundo (#1A1A2E)
- Detalhe/selo: dourado (#C9A961) ou coral (#E94560)
- CTA: navy solido (#1A1A2E) com texto branco, ou coral (#E94560)

**Tipografia:**
- Headline "Obrigado": serif editorial ou script elegante (Playfair Display, Cormorant) — tom humano
- Corpo/dica: Inter Regular 18pt
- CTA: Montserrat Bold caixa alta

**Iluminacao do produto:** soft light frontal 30 graus, sombra suave tipo "desk" (blur 30px, 15% opacidade). Estetica de cafe da manha, aconchegante — nada agressivo.

**Fundo:** cor chapada + leve textura de papel reciclado (grain 3%). Opcionalmente: um ramo verde minimalista ou elemento decorativo em linha fina na quina.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Topo (15%): headline manuscrita "Obrigado, {NOME}!" em serif
2. Centro-esquerda (40%): foto do produto comprado, angulo 3/4, sombra suave
3. Centro-direita: bloco de texto com dica de uso em 2-3 linhas ("Dica: tome 1 dose pela manha com agua")
4. Baixo-esquerda: selo circular "Cliente VIP" ou "Compra #{ORDER_NUMBER}"
5. Baixo-direita: CTA "AVALIAR PRODUTO" ou "COMPRAR NOVAMENTE"
6. Detalhe decorativo (ramo, linha, ponto) na quina superior-direita

**9:16 (vertical — ig_stories, fb_stories):**
- Top 20%: "Obrigado, {NOME}!" centralizado
- 20-55%: produto hero centralizado maior
- 55-75%: dica de uso em card com borda suave
- 75-88%: CTA full-width
- Safe zones: respeitar top 250px e bottom 250px

**16:9:** NAO SUPORTADO. Formato foi desenhado vertical — em wide perde o tom intimo. Usar F463 (Referral Reminder) para placements horizontais.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a warm, elegant Post-Purchase Thank You follow-up ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal card layout):
- Background: {BG_PRIMARY} with subtle recycled-paper grain at 3% opacity, editorial calm mood
- Top area (15% height): handwritten-style serif headline "{GREETING_HEADLINE}" in {TEXT_PRIMARY}, Playfair Display or Cormorant italic
- Center-left (40% width): photorealistic product shot of {PRODUCT_HERO_VISUAL}, three-quarter angle, soft frontal light at 30 degrees, gentle drop shadow beneath at 15% opacity 30px blur, desk-lifestyle mood
- Center-right: text block with usage tip "{TIP_COPY}" in Inter Regular 18pt, 2-3 short lines, navy text
- Lower-left: circular badge in {BADGE_BG} with white bold text "{BADGE_TEXT}" (e.g., "VIP CLIENT" or "ORDER #{ORDER_NUMBER}")
- Lower-right: solid navy rectangular CTA button with white uppercase Montserrat Bold text "{CTA_TEXT}"
- Upper-right corner: thin decorative botanical line element or small olive branch in sage green, editorial flourish

STYLE:
- Warm, editorial, customer-love aesthetic — not aggressive retail
- All text uses solid flat colors with correct spelling mandatory
- Only the hero product has photographic lighting — UI and typography are flat
- Feels like a handwritten thank-you note reimagined as social ad
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Greeting headline with name
2. Product hero
3. Usage tip copy
4. CTA button
5. VIP badge
6. Decorative flourish

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Greeting "{GREETING_HEADLINE}" centered in serif italic navy
- Middle-upper (25-55%): Product hero centered and enlarged, same soft lighting
- Middle-lower (55-78%): Usage tip in rounded card with thin gold border
- Lower (78-90%): Full-width CTA button, navy with white text
- Tiny gold badge in lower-right corner above CTA

Everything else (palette, typography, lighting, warm tone) identical to base.
```

## Variáveis

| Variavel | Obrigatoria | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, 300g supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"natural"` / `"minimalist"` |
| `GREETING_HEADLINE` | sim | — | `"Obrigado, Maria!"` |
| `TIP_COPY` | sim | — | `"Dica: 1 dose pela manha com agua e leve refeicao — absorve melhor."` |
| `BADGE_TEXT` | nao | `"CLIENTE VIP"` | `"PEDIDO #12847"` |
| `ORDER_NUMBER` | nao | — | `"12847"` |
| `CTA_TEXT` | sim | `"AVALIAR PRODUTO"` | `"AVALIAR"` / `"RECOMPRAR"` / `"INDICAR AMIGO"` |
| `TONE` | sim | `"warm"` | `"warm"` / `"celebratory"` / `"intimate"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_ACCENT_COLOR` | nao | `"#C9A961"` | `"#E94560"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variacao A (gratidao + CTA review):**
```
Maria, seu pedido chegou faz uma semana — e a gente queria so agradecer. 💛

Voce escolheu a Douravita entre mil outras marcas, e isso significa muito.

Se a creatina esta funcionando pra voce, uma avaliacao honesta no site nos ajuda DEMAIS a continuar melhorando. Leva 30 segundos.

Obrigado por fazer parte.
```

**Primary Text — Variacao B (dica de uso + recompra):**
```
Ja passou 7 dias desde que voce recebeu sua creatina?

Dica importante: o efeito completo aparece entre 21-28 dias de uso continuo. Nao para agora. 💪

E se estiver no fim do pote, a gente separou um cupom de 15% pra sua proxima compra. Ta no link.
```

**Primary Text — Variacao C (programa de indicacao):**
```
Voce virou cliente Douravita — e pode virar embaixador.

Indique um amigo, ele ganha 20% OFF e voce ganha R$ 30 de credito na proxima compra. Simples assim.
```

**Titulo do anuncio (headline):**
- A: `Obrigado pela confianca`
- B: `Sua opiniao vale ouro`
- C: `15% OFF na recompra`

## Variações A/B do Formato

1. **V1 — Dark Cozy:** substitua fundo creme por navy escuro (#1A1A2E) + detalhes em dourado (#C9A961) + foto com golden hour lighting. Sofistica e transmite "clube exclusivo".
2. **V2 — Handwritten Note:** todo o bloco central vira uma nota manuscrita em papel vintage fotografado sobre mesa de madeira. Personalissimo. CTR mais baixo mas LTV maior.
3. **V3 — Horizontal Split:** divide em duas colunas: esquerda = produto + "Obrigado"; direita = reviews de outros clientes + CTA "DEIXE O SEU". Converte mais reviews.

## Compliance (BR)

- **CDC:** se oferecer desconto de recompra, preco-base deve corresponder a preco praticado nos 30 dias anteriores.
- **LGPD:** uso do primeiro nome do cliente requer base legal (execucao de contrato OK para pos-compra). Nao incluir sobrenome nem dados sensiveis na imagem.
- **Meta Ads:** retargeting pos-compra exige custom audience com opt-in; nao mencionar dados especificos do pedido alem de numero generico.
- **Produto saude (Douravita):** nao prometer efeitos clinicos na imagem — dica de uso deve ser modo-de-uso, nao beneficio terapeutico.

## Export Specs

- Formato: PNG (texto nitido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso max: 1 MB
- DPI: 72
- Nome do arquivo: `F460-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo nao deve gerar, adicione em overlay:
- Icone de seta do CTA
- Logo Douravita em miniatura (rodape)
- URL personalizada do programa de indicacao
- QR code para review
- Texto legal "*cupom valido ate DD/MM"
- Selos regulatorios (ANVISA)

## Erros Comuns

1. **Tom agressivo de vendas:** o formato falha se parecer "compre mais"; headline deve liderar com gratidao, CTA fica secundario.
2. **Faltou personalizar o nome:** sem `{NOME}`, o card vira generico e performa como retargeting cru — perde 60% do CTR.
3. **Dica de uso generica:** "use conforme orientacao" nao gera valor; tem que ser acionavel ("1 dose com cafe") pra justificar o espaco.
