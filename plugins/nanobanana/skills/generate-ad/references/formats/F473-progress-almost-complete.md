---
id: F473
template_version: 2.0
name: Progress / Almost Complete
category: Retargeting & Remarketing
subcategory: Goal Gradient Nudge
industry: multi
ad_type: static
angles:
- progresso
- quase-la
- completude
- fechamento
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
- recuperacao-carrinho
- onboarding-incompleto
- cadastro-pendente
- engajamento
avoid_for:
- cold-audience
- brand-awareness
- premium-luxo
- b2b-enterprise
event_tags:
- retargeting
- onboarding
- cart-abandonment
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
    reason: Native — barra de progresso explícita vira call-to-action agressivo
  - id: taboola_feed_square
    reason: Native — CTA de botão no criativo é reprovado
  - id: taboola_midarticle
    reason: Native — progresso personalizado quebra leitura editorial
  - id: yt_masthead
    reason: 16:9 desbalanceia hierarquia vertical barra-acima-de-CTA
  - id: gdn_leaderboard
    reason: 728x90 — sem altura para barra de progresso + headline + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — nenhum espaço vertical
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: yt_shorts_cover
    reason: Barra de progresso conflita com progress bar nativo do Shorts
  - id: fb_right_column
    reason: Low-res desktop — perde detalhe da barra de progresso
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  BG_SECONDARY: '#1A1A2E'
  BG_PRIMARY_2: '#E5E7EB'
  BG_SECONDARY_2: '#22C55E'
  CTA_TEXT: '#FFFFFF'
---

# Progress / Almost Complete

Anúncio estático que mostra ao usuário que ele está a um passo de completar uma ação — checkout, cadastro, meta de frete grátis, assinatura. Explora o goal-gradient effect: quanto mais perto do objetivo, maior a motivação de fechar.

## Psicologia

- **Goal-gradient effect:** quanto mais próximo de uma meta visualizada, maior o esforço investido para completá-la (Hull, 1932) — barra em 80% converte 2x mais que em 20%.
- **Efeito Zeigarnik:** tarefas incompletas ocupam memória de trabalho até serem fechadas — o ad alivia a tensão ao oferecer o passo final.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco off-white #F8F9FA ou azul profundo #1A1A2E (duas variantes)
- Barra de progresso preenchida: verde #22C55E (completude) ou azul elétrico #3B82F6
- Barra vazia (track): cinza claro #E5E7EB
- Texto principal: #111827 (sobre claro) ou #FFFFFF (sobre escuro)
- CTA: #E94560 ou #22C55E para "fechar a meta"

**Tipografia:**
- Headline: Montserrat Bold 36-48pt
- Percentual na barra: Montserrat Black monoespaçada 42-56pt
- Body: Open Sans Regular 18-22pt
- CTA: Montserrat Bold 20-24pt

**Iluminação do produto:** key light 45° topo-esquerda, soft lighting para sentimento amigável e não agressivo. Drop shadow ângulo 45°, blur 16px, preto 25% opacidade. Produto opcional — muitos usos deste formato são service/SaaS sem hero físico.

**Fundo:** cor sólida com 3% noise. Se usar a variante escura, radial gradient 8% mais claro no centro para focar atenção.

**Saturação:** barra cheia com cor saturada (verde/azul forte); track em cinza neutro. Contraste mínimo 4.5:1 para WCAG AA.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Topo: pequeno label "SEU PROGRESSO" em tracking alto (12% altura)
2. Centro-superior: barra de progresso horizontal larga (85% da largura), preenchida em {PROGRESS_PERCENT}%, com texto do percentual dentro ou logo acima
3. Headline abaixo da barra em 1-2 linhas ("Você está a um passo")
4. Bloco à direita-centro: mini-produto ou ícone do benefício pendente
5. Subheadline com o que falta ("Faltam R$ 12 para frete grátis")
6. CTA retangular na base com "{CTA_TEXT}"

**9:16 (vertical — ig_stories, fb_stories, ig_reels_cover):**
- Safe zones: top 250px, bottom 250px
- 15-25%: Label "SEU PROGRESSO" centralizado
- 25-45%: Barra de progresso + percentual BEM GRANDE centralizado
- 45-65%: Headline grande centralizada
- 65-80%: Produto/ícone + subheadline do que falta
- 80-90%: CTA full-width

**16:9:** NÃO SUPORTADO. Barra de progresso precisa de altura para respirar entre label-barra-headline-CTA. Usar variação horizontal F126 (Milestone Banner) para wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Progress / Almost Complete retargeting ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: solid {BACKGROUND_COLOR} ({BG_PRIMARY} or {BG_SECONDARY}) with subtle 3% film grain overlay, no banding
- Top area (8-15%): small uppercase label "{PROGRESS_LABEL}" in Montserrat SemiBold with wide letter tracking, medium gray or white
- Upper-center (20-40%): horizontal progress bar occupying 85% of image width, rounded ends, light gray track {BG_PRIMARY_2}, filled portion in {BG_SECONDARY_2} covering {PROGRESS_PERCENT}% from left, with "{PROGRESS_PERCENT}%" displayed in ultra-bold Montserrat Black monospace font either inside the filled portion or directly above the bar
- Middle (45-60%): headline "{HEADLINE}" in 1-2 lines, bold Montserrat, dark text on light background or white text on dark background
- Right-center or inline: photorealistic shot of {PRODUCT_HERO_VISUAL} with soft key light from top-left 45 degrees and drop shadow 16px blur 25% opacity, friendly and approachable mood
- Subheadline (65-78%): "{SUBHEADLINE}" in Open Sans Regular describing what is left to complete
- Bottom center: full-width rectangular CTA button in {CTA_COLOR} with white Montserrat Bold text "{CTA_TEXT}", flat solid color, no icons inside button

STYLE:
- Clean encouraging modern commercial design, mobile-first legibility
- All text elements use solid flat colors with correct spelling mandatory
- Only the hero product has photographic lighting — all UI elements are flat
- Friendly-motivating tone, not aggressive — this is a nudge, not a threat
- Scroll-stopping: readable at Instagram thumbnail size (~200px tall)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Progress bar with percentage
2. Headline
3. CTA
4. Subheadline
5. Product hero
6. Top label (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- 15-25%: Label "{PROGRESS_LABEL}" centered uppercase
- 25-45%: Progress bar full-width centered with "{PROGRESS_PERCENT}%" in very large Montserrat Black above bar
- 45-65%: Headline "{HEADLINE}" large centered in 1-2 lines
- 65-80%: Product or icon centered + "{SUBHEADLINE}" describing the remaining step
- 80-90%: Full-width CTA button "{CTA_TEXT}"

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with gold label, premium supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` / `"playful"` |
| `PROGRESS_LABEL` | sim | `"SEU PROGRESSO"` | `"QUASE LÁ"` / `"SEU CARRINHO"` |
| `PROGRESS_PERCENT` | sim | — | `"82"` (mínimo 50, máximo 95) |
| `HEADLINE` | sim | — | `"VOCÊ ESTÁ A UM PASSO\nDA SUA CREATINA"` |
| `SUBHEADLINE` | sim | — | `"Faltam R$ 12 para frete grátis"` |
| `BACKGROUND_COLOR` | sim | `"#F8F9FA"` | `"#F8F9FA"` / `"#1A1A2E"` |
| `CTA_COLOR` | sim | `"#22C55E"` | `"#22C55E"` / `"#E94560"` / `"#3B82F6"` |
| `TONE` | sim | `"encouraging"` | `"encouraging"` / `"urgent"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"COMPLETAR AGORA"` | `"FINALIZAR COMPRA"` / `"FECHAR PEDIDO"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (progresso explícito):**
```
Você está 82% do caminho. 🎯

Falta só uma creatina no carrinho pra liberar frete grátis + garantir o desconto.

1 clique e tá resolvido.
```

**Primary Text — Variação B (alívio da incompletude):**
```
Sabe aquela compra que você começou ontem?

Tá quase — só faltam R$ 12 pro frete sair de graça. Literalmente um pote a mais.

Dá pra fechar agora em 30 segundos.
```

**Primary Text — Variação C (motivacional):**
```
Não para no 80%. Fecha o pedido.

Sua creatina + frete grátis a um clique de distância.
```

**Título do anúncio (headline):**
- A: `Você está a um passo`
- B: `82% do caminho — falta só fechar`
- C: `Complete seu pedido`

## Variações A/B do Formato

1. **V1 — Tema escuro premium:** fundo #1A1A2E, barra azul elétrico #3B82F6, CTA verde. Melhor para marcas fitness/tech.
2. **V2 — Checklist em vez de barra:** substitui barra por 4 itens com 3 marcados (verde) e 1 pendente (cinza). Mais concreto, funciona bem em onboarding SaaS.
3. **V3 — Meta gamificada:** adiciona ícone de troféu/medalha ao lado da barra com "Faltam R$ 12" — apela a audiência 18-35.

## Compliance (BR)

- **CDC:** "progresso" mostrado deve ser real. Mostrar 82% se o usuário só visitou a home é manipulação — propaganda enganosa.
- **Meta Ads:** não usar percentual falso nem barra animada no criativo estático (barra precisa ser fixa no PNG).
- **Produto saúde (Douravita):** progresso da compra sim; nunca usar barra para representar "progresso fisiológico" (cura, emagrecimento) — ANVISA veta.

## Export Specs

- Formato: PNG (preserva nitidez da barra) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F473-{produto-slug}-{percent}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Ícone/seta dentro do botão CTA
- QR code
- Logo da marca em miniatura
- Termos legais em fonte pequena
- URL / short link
- Selos regulatórios (ANVISA, ABNT)
- Barra animada (só em vídeo/HTML, não em imagem estática)

## Erros Comuns

1. **Percentual baixo (<50%):** goal-gradient só ativa forte acima de 60-70%. Abaixo disso, o ad demotiva em vez de motivar.
2. **Barra genérica sem contexto:** "82%" sem dizer de quê confunde. Sempre acompanhar com subheadline clara ("Faltam R$ 12 para X").
3. **CTA não fechador:** "Saiba mais" quebra a lógica da completude. Usar verbos de fechamento: "Completar", "Finalizar", "Fechar".
