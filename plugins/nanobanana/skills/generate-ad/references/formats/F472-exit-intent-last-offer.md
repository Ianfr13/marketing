---
id: F472
template_version: 2.0
name: Exit Intent / Last Offer
category: Retargeting & Remarketing
subcategory: Exit Intent Recovery
industry: multi
ad_type: static
angles: [urgencia, ultima-chance, recuperacao, fomo]
funnel_stages: [bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [recuperacao-carrinho, retargeting-site, conversao-direta, ultima-chamada]
avoid_for: [cold-audience, premium-luxo, brand-awareness, b2b-enterprise]
event_tags: [retargeting, cart-abandonment, last-chance]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — tom de urgência/ultimato viola diretrizes editoriais" }
    - { id: taboola_feed_square,    reason: "Native — CTA agressivo e escassez são reprovados" }
    - { id: taboola_midarticle,     reason: "Native — ultimato não combina com leitura passiva" }
    - { id: yt_masthead,            reason: "16:9 não comporta hierarquia vertical do ultimato" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para headline + produto + CTA" }
    - { id: gdn_mobile_banner,      reason: "320x50 — estreito demais para selo de urgência" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res desktop — perde impacto da cor vermelha saturada" }
---

# Exit Intent / Last Offer

Anúncio estático de última chance para visitantes que abandonaram o site/carrinho sem converter. Combina gatilho de urgência extrema ("última oferta") com prova visual do produto + CTA transacional. Usar em audiências de retargeting de 3-14 dias que não compraram.

## Psicologia

- **Aversão à perda + ultimato:** "última chance" ativa loss aversion — o cérebro processa perder a oferta como dor maior que o ganho de guardar o dinheiro.
- **Fechamento de loop aberto:** quem visitou o produto mantém o item na memória de trabalho; o ad reaparece como fechamento pendente, reduzindo atrito de decisão.

## Visual DNA

**Paleta (uso exato):**
- Fundo primário: #1A1A2E (azul escuro quase preto) para gravidade
- Destaque/urgência: #E94560 (vermelho-rosa vivo) para selo e CTA
- Fundo alternativo claro: #F8F9FA
- Texto sobre escuro: #FFFFFF puro
- Texto secundário: #16213E

**Tipografia:**
- Headline: Montserrat Bold caixa alta, 36-48pt, tracking levemente negativo
- Selo "ÚLTIMA CHANCE": Montserrat Black condensada
- Body: Open Sans Regular 18-24pt
- CTA: Montserrat Bold 20-24pt

**Iluminação do produto:** key light 45° topo-esquerda, hard shadow para separar do fundo escuro. Rim light sutil na borda oposta (2px) para destacar silhueta. Drop shadow ângulo 45°, blur 24px, preto 40% opacidade.

**Fundo:** cor sólida #1A1A2E com 4% noise/grain. Viés de vinheta leve (radial gradient 10% mais escuro nas bordas) para direcionar olhar ao centro.

**Saturação:** fundo desaturado, selo/CTA altíssima saturação. Contraste WCAG AAA obrigatório entre texto e fundo.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Faixa superior escura com selo "ÚLTIMA CHANCE" em retângulo vermelho #E94560 (top-center, 12% da altura)
2. Headline em 1-2 linhas abaixo do selo, branco bold uppercase
3. Produto hero à esquerda-centro (38% da largura), iluminado e destacado contra fundo escuro
4. Bloco à direita: subheadline + benefício (máx 3 linhas) em branco
5. CTA retangular vermelho #E94560 na base com texto branco "COMPRAR AGORA"
6. Micro-copy abaixo do CTA: "Garantia 7 dias" em cinza claro

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px, bottom 250px
- Top 15-25%: Selo "ÚLTIMA CHANCE" centralizado
- 25-40%: Headline grande centralizada
- 40-70%: Produto hero maior, centralizado
- 70-85%: Subheadline + benefício em lista curta
- 85-95%: CTA full-width vermelho

**16:9:** NÃO SUPORTADO. O ultimato visual depende de verticalidade do selo sobre headline sobre produto — 16:9 dilui hierarquia. Usar F125 para wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-impact Exit Intent / Last Offer retargeting ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: solid deep navy #1A1A2E with subtle 4% film grain overlay and light radial vignette 10% darker at edges, no banding
- Top-center (12% height): rectangular badge in saturated red-pink #E94560 containing "{URGENCY_LABEL}" text in white Montserrat Black uppercase condensed, slight -2 degree rotation for energy
- Just below badge: headline "{HEADLINE}" in white bold uppercase Montserrat, max 2 lines, solid flat white, tight tracking
- Left-center (38% width): photorealistic hero shot of {PRODUCT_HERO_VISUAL}, key light from top-left at 45 degrees hard lighting, subtle 2px white rim light on opposite edge to separate from dark background, drop shadow at 45 degrees 24px blur 40% opacity black
- Right-center: short subheadline "{SUBHEADLINE}" in white Open Sans, max 3 lines, plus a compact benefit list with simple checkmark bullets in white
- Bottom: full-width rectangular CTA button in red-pink #E94560 with white Montserrat Bold text "{CTA_TEXT}", clean flat color, no icons inside button
- Just below CTA: tiny reassurance line "{REASSURANCE_TEXT}" in light gray Open Sans

STYLE:
- Dark cinematic commercial look, high contrast, mobile-first legibility
- All text elements use solid flat colors with correct spelling mandatory
- Only the hero product has photographic lighting — all UI elements are flat
- Urgent but premium — dark navy prevents "trashy sale" look
- Scroll-stopping: readable at Instagram thumbnail size (~200px tall)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Urgency badge
2. Headline
3. Product hero
4. CTA
5. Subheadline and benefits
6. Reassurance line (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-25%): Urgency badge "{URGENCY_LABEL}" centered in red-pink rectangle
- 25-40%: Headline "{HEADLINE}" large, centered, white bold uppercase, max 2 lines
- 40-70%: Product hero centered and enlarged, same lighting specs on dark navy background
- 70-85%: Subheadline "{SUBHEADLINE}" centered with short 3-line benefit list
- 85-95%: Full-width CTA button "{CTA_TEXT}" in red-pink with white text
- Micro reassurance "{REASSURANCE_TEXT}" below CTA in small light gray text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label reading DOURAVITA CREATINA 300g, premium supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` / `"playful"` |
| `URGENCY_LABEL` | sim | `"ÚLTIMA CHANCE"` | `"SÓ HOJE"` / `"OFERTA EXPIRA EM BREVE"` |
| `HEADLINE` | sim | — | `"VOCÊ QUASE LEVOU\nNÃO DEIXA PRA DEPOIS"` |
| `SUBHEADLINE` | sim | — | `"A oferta que você viu volta ao preço normal em 24h"` |
| `TONE` | sim | `"urgent"` | `"urgent"` / `"aggressive"` / `"polite-push"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"COMPRAR AGORA"` | `"GARANTIR OFERTA"` / `"FINALIZAR COMPRA"` |
| `REASSURANCE_TEXT` | não | `"Garantia 7 dias + frete grátis"` | `"Pagamento em até 12x"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#0F172A"` (substitui fundo navy) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (ultimato direto):**
```
Você chegou até o carrinho. E aí travou.

Tudo bem — mas a oferta da sua creatina expira em 24h e volta ao preço cheio.

✅ 300g — 90 dias de uso
✅ Pureza testada em lab
✅ Garantia 7 dias

Finaliza agora antes de sair da sua mão.
```

**Primary Text — Variação B (recuperação gentil):**
```
A gente viu que você olhou a creatina e saiu sem levar.

Guardamos o desconto por mais algumas horas — depois some.

Se ainda quer, é só clicar.
```

**Primary Text — Variação C (curiosidade + fechamento):**
```
Última vez que esse preço aparece pra você.

A creatina que você viu ontem volta ao normal amanhã. Pega agora ou passa.
```

**Título do anúncio (headline):**
- A: `Oferta expira em 24h`
- B: `Você quase levou — finalize agora`
- C: `Última chance do desconto`

## Variações A/B do Formato

1. **V1 — Contador regressivo visual:** substitui o selo por faixa superior com "EXPIRA EM 23:47:12" em monoespaçada branca sobre vermelho. Aumenta CTR em audiências quentes mas proíbe em Meta se timer for falso.
2. **V2 — Fundo claro:** troca #1A1A2E por #F8F9FA, texto escuro, selo vermelho mantido. Menos agressivo, melhor para marcas premium-saúde.
3. **V3 — Foto do carrinho abandonado:** hero mostra mockup do carrinho com o produto + contador. Mais literal, converte melhor em remarketing 1-3 dias.

## Compliance (BR)

- **CDC Art. 37:** "última chance" só pode ser usada se de fato é — oferta não pode reaparecer com mesma condição em 24-72h. Se reaparecer, configura propaganda enganosa.
- **Meta Ads:** timer de contagem regressiva falso é reprovado. Usar timer real via URL param ou remover.
- **Produto saúde (Douravita):** suplementos não podem prometer resultado na imagem — headline deve falar de oferta/preço, não de efeito fisiológico.

## Export Specs

- Formato: PNG (preferido em texto-heavy) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F472-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve gerar estes elementos — adicione via Figma/Canva:
- Ícone/seta dentro do botão CTA
- QR code
- Logo da marca em miniatura
- Termos legais em fonte pequena
- URL / short link
- Selos regulatórios (ANVISA, ABNT)
- Contador regressivo dinâmico (render via JS na LP, não na imagem)

## Erros Comuns

1. **"Última chance" repetida:** rodar o mesmo ad "ultimato" 3 semanas seguidas queima o gatilho — CTR cai 60% na 3ª semana.
2. **Fundo claro com vermelho saturado:** sem contraste suficiente, o selo some no feed claro. Manter fundo escuro #1A1A2E ou forte vinheta.
3. **CTA genérico ("Saiba mais"):** ultimato pede fechamento. Usar "Finalizar compra", "Garantir agora", "Pegar último".
