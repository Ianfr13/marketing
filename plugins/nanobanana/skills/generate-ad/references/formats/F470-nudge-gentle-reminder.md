---
id: F470
template_version: 2.0
name: Nudge / Gentle Reminder
category: E-Commerce & DTC
subcategory: Retargeting & Remarketing
industry: multi
ad_type: static
angles:
- lembrete-sutil
- baixa-pressao
- marca-presente
- top-of-mind
funnel_stages:
- mofu
funnel_stage_primary: bofu
audience_temp:
- warm
complexity: 1
text_heavy: false
generation_steps: 1
best_for:
- carrinho-abandonado-early
- audiencia-hesitante
- brand-presence
- consideracao
avoid_for:
- conversao-agressiva
- flash-sale
- cold-audience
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
    name: Taboola Feed Thumbnail
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_midarticle
    name: Taboola Mid-article
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: yt_masthead
    reason: 16:9 de alto impacto é caro para formato low-pressure
  - id: gdn_leaderboard
    reason: 728x90 — tom gentil exige espaço para respirar
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para produto + frase curta
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — tom clean pixeliza no tamanho pequeno
template_color_defaults:
  BG_PRIMARY: '#FAFAF5'
  BG_SECONDARY: '#E8EFE3'
  TEXT_PRIMARY: '#374151'
  TEXT_MUTED: '#9CA3AF'
  CTA_TEXT: '#FFFFFF'
---

# Nudge / Gentle Reminder

Anúncio estático minimalista que apenas lembra da existência do produto, sem preço, sem urgência, sem CTA agressivo. Composição com muito espaço em branco, produto centralizado, frase curta conversacional ("Ainda pensando na creatina?"). Usar em carrinho abandonado fresco (0-24h) ou awareness extend.

## Psicologia

- **Mere exposure effect:** repetição de baixa pressão aumenta familiaridade e predispõe à compra futura, sem custo de fadiga publicitária.
- **Reduzir resistência:** sem CTA agressivo, o usuário não sente que está sendo "empurrado"; o próximo ad na sequência converte com menor CPC.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white quente (#FAFAF5) ou verde sálvia claro (#E8EFE3)
- Headings: cinza grafite (#374151)
- Texto de apoio: cinza claro (#9CA3AF)
- Único accent: cor da marca em dosagem mínima (linha ou ponto pequeno)
- CTA secundário: contorno preto ou simplesmente link sublinhado

**Tipografia:**
- Frase principal: serifa humanista — Inter Display ou Charter 32pt (tom conversacional)
- Texto de apoio: Inter Regular 16pt
- CTA discreto: Inter Medium 18pt, com sublinhado ou borda fina

**Iluminação do produto:** luz natural difusa, tipo janela, sem direcionamento forte. Soft shadow embaixo: ângulo 90°, blur 30px, preto 10%. Produto parece "descansando" na cena.

**Fundo:** plano com 2% grain orgânico. Opcional: pequeno elemento botânico (ramo, folha) ou geométrico leve (círculo pastel) em canto, 30% opacidade.

**Saturação:** muito baixa em tudo — composição de print editorial, não de retail.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 15-35%: frase principal curta à esquerda ("Ainda pensando?") ou centralizada
2. 35-75%: produto hero centralizado com generoso whitespace, luz natural
3. 75-85%: subtexto opcional de 1 linha ("Está te esperando no carrinho")
4. 85-95%: CTA discreto (link ou botão outline fino)
5. 95-100%: marca pequena em serifa

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-30%: frase centralizada
- 30-70%: produto hero centralizado
- 70-82%: subtexto
- 82-92%: CTA discreto
- 92-100%: marca

**16:9 (wide — taboola_feed_thumbnail, taboola_midarticle):** SUPORTADO. Produto à esquerda, frase + CTA à direita. Ideal para Taboola nativo por ser low-pressure (fits editorial).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a low-pressure gentle reminder ad in {ASPECT_RATIO} aspect ratio.

COMPOSITION (horizontal layout, editorial minimalism):
- Background: {BG_PRIMARY} or soft sage {BG_SECONDARY} with 2% organic grain texture, optional subtle botanical element (leaf, branch) or pastel circle at 30% opacity in one corner
- Top 15-35%: conversational headline "{HEADLINE}" in humanist serif (Charter / Inter Display), graphite {TEXT_PRIMARY}, left-aligned or centered, relaxed line-height, max 5 words
- Middle 35-75%: photorealistic hero of {PRODUCT_HERO_VISUAL} centered with generous whitespace around it, natural diffused window light from left, no hard specular, soft shadow beneath at 90 degrees 10% opacity 30px blur, subtle and organic
- Lower 75-85%: short support line "{SUPPORT_LINE}" in Inter Regular {TEXT_MUTED}, single line
- Lower 85-95%: discreet CTA "{CTA_TEXT}" as small underlined text link or thin outlined button
- Bottom 95-100%: small brand serif "{BRAND_NAME}"

STYLE:
- Editorial print-magazine aesthetic, Kinfolk / Cereal / The Gentlewoman vibe
- Whitespace is the hero, not the product
- Low saturation, natural lighting, no drop shadow drama
- No urgency, no prices, no discount badges
- Reads as gentle friend-nudge, not salesperson
- Correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Headline
3. Support line
4. CTA
5. Brand mark

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-30%): headline centered in humanist serif
- Middle (30-70%): product hero centered with generous whitespace
- Lower-middle (70-82%): support line
- Lower (82-92%): discreet CTA
- Bottom (92-100%): brand mark

Everything else (palette, lighting, typography) identical to base.
```

### Override 16:9 (Taboola)

```
Replace COMPOSITION with wide layout:
- Left 45%: product hero with natural lighting
- Right 50%: headline top + support line middle + CTA link bottom, all left-aligned
- Bottom-right 5%: brand mark

Everything else identical. Extra muted saturation for Taboola editorial fit.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `HEADLINE` | sim | `"Ainda pensando?"` | `"Só um lembrete."` / `"Isto aqui é seu?"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black supplement jar with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium"` |
| `SUPPORT_LINE` | não | `"Está esperando no seu carrinho"` | `"Sem pressa. Quando for a hora."` |
| `CTA_TEXT` | sim | `"Ver novamente"` | `"Voltar ao carrinho"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `BACKGROUND_MOOD` | sim | `"warm-neutral"` | `"warm-neutral"` / `"sage-green"` / `"soft-blue"` |
| `TONE` | sim | `"gentle"` | `"gentle"` / `"friendly"` / `"neutral"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BOTANICAL_ELEMENT` | não | `"none"` | `"single leaf top-right"` / `"soft circle bottom-left"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (lembrete leve):**
```
Sem chamadinha agressiva. Sem cupom.

Só um lembrete de que a Creatina Douravita ainda está te esperando no carrinho — quando for o momento, ela tá lá.

Sem pressão. 🌿
```

**Primary Text — Variação B (honestidade calma):**
```
A gente sabe que nem toda compra precisa ser hoje.

Se quiser ver de novo, o link tá aqui. Se quiser esperar, tudo bem também — a gente fica.
```

**Primary Text — Variação C (direta gentil):**
```
Isto aqui ficou esperando você. 🫖
Voltar pro carrinho? Link embaixo.
```

**Título do anúncio (headline):**
- A: `Ainda pensando?`
- B: `Só um lembrete calmo`
- C: `Ficou te esperando`

## Variações A/B do Formato

1. **V1 — Nota Manuscrita:** headline em fonte manuscrita (Caveat, Kalam) em vez de serifa, como recadinho pessoal. Aumenta sensação de mensagem humana.
2. **V2 — Produto em Contexto Cotidiano:** produto não sobre fundo neutro, mas em cena (sobre mesa com café da manhã, ao lado de tênis de treino). Maior empatia, menos comercial.
3. **V3 — Só Texto:** zero produto visível, apenas frase em serifa dominante ("Ainda pensando na sua creatina?"). Funciona em Stories quando usuário já conhece bem o produto.

## Compliance (BR)

- **Meta Ads:** low-pressure é normalmente aprovado fácil. Cuidado apenas com frases que impliquem rastreamento ("sabemos que você viu") — usar linguagem suave ("ficou no carrinho", "para quando você voltar").
- **CDC:** sem preço, sem desconto — pouca superfície de compliance. Ainda assim, se mencionar o produto, usar nome oficial conforme rótulo.
- **Produto saúde (Douravita):** tom editorial casa bem com categoria de longevidade/wellness. Evitar apenas referências a estado emocional do consumidor ("sabemos que você está cansado") — LGPD + Meta risco.

## Export Specs

- Formato: JPG 92% (suficiente — não tem elementos de alto contraste) ou PNG (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F470-nudge-{produto-slug}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta ou ícone no CTA (tom gentil dispensa, manter só texto sublinhado)
- QR code
- Logo da marca em miniatura (mas aqui a marca pode ser gerada no prompt, opcional)
- Termos legais
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Quebra do tom low-pressure:** adicionar preço, desconto ou "COMPRAR AGORA" destrói o formato. Se o objetivo é conversão imediata, usar F469 (low-stock) — F470 não é pra isso.
2. **Produto deslocado na cena:** sem centralização e whitespace adequado, vira "ad genérico". Regra: produto ocupa 40% do espaço, whitespace o resto.
3. **Headline longa ou imperativa:** "Volte agora e não perca!" quebra o nudge. Manter ≤5 palavras, tom de pergunta ou observação — nunca ordem.
