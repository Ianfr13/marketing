---
id: F391
template_version: 2.0
name: PIX Pagamento Instantâneo
category: Brasil & LATAM
subcategory: Payment / Conversion Trust
industry: multi
ad_type: static
angles:
- conveniencia
- conversao
- trust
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
- checkout-optimization
- ticket-baixo-medio
- mobile-first
avoid_for:
- audiencia-nao-brasileira
- produtos-acima-de-5k
- assinatura-recorrente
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
    reason: Native — logo do PIX em destaque viola look editorial
  - id: taboola_midarticle
    reason: Native — parece retail, não content
  - id: yt_masthead
    reason: 16:9 wide — PIX + produto não ocupam bem o formato largo
  - id: gdn_leaderboard
    reason: 728x90 — logo PIX + CTA + produto não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço mesmo que para desconto
  - id: fb_right_column
    reason: Low-res — logo PIX ilegível em miniatura
template_color_defaults:
  BG_PRIMARY: '#00C4B4'
  BG_SECONDARY: '#32BCAD'
  BG_SECONDARY_2: '#FFFFFF'
  BG_PRIMARY_2: '#32BCAD'
  BG_SECONDARY_3: '#0F172A'
  TEXT_MUTED: '#9CA3AF'
  HIGHLIGHT_BURST: '#111111'
  HIGHLIGHT_BURST_2: '#FFD60A'
  CTA_BG: '#000000'
  TEXT_MUTED_2: '#32BCAD'
  ACCENT: '#32BCAD'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, soft studio lighting
  from top-left at 45 degrees, clean specular highlights, drop shadow beneath at 45
  degrees with 20% opacity blur, product straight on
---

# PIX Pagamento Instantâneo

Anúncio estático que destaca o pagamento via PIX como principal conveniência: instantâneo, gratuito, sem cartão de crédito. Usar para reduzir fricção de checkout, atrair audiência unbanked/sem-cartão, e oferecer desconto exclusivo PIX para aumentar margem.

## Psicologia

- **Familiaridade cultural:** 76% dos brasileiros usam PIX — a mera presença do logotipo sinaliza "sou brasileiro, sou confiável, você já sabe como funciona".
- **Ausência de fricção:** sem cartão, sem CVV, sem parcela — o cérebro elimina mentalmente várias etapas e o checkout parece instantâneo.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente suave ciano→verde (#00C4B4 → #32BCAD) ou branco puro (#FFFFFF)
- Logo PIX: usar cor oficial ciano #32BCAD sobre fundo branco, ou branco invertido sobre fundo colorido
- Texto principal: preto antracite (#111111) ou branco puro (#FFFFFF)
- Destaque de desconto PIX: amarelo (#FFD60A) com texto preto
- CTA: preto sólido (#000000) com texto branco

**Tipografia:**
- Headline: Montserrat Bold / Inter Bold caixa alta
- Preço PIX: sans-serif ultra-bold condensada (Anton, Impact)
- Body/CTA: Inter SemiBold

**Iluminação do produto:** key light soft a 45° vinda do topo-esquerda, luz difusa para aparência "confiável e limpa". Specular discreto. Drop shadow ângulo 45°, blur 25px, preto 20% opacidade.

**Fundo:** gradiente ciano-verde suave com 4% noise, ou branco completamente flat para variação "clean" bank-style. Evitar cores agressivas — PIX é percebido como "confiança neutra".

**Saturação:** média-baixa — PIX tem estética bancária, cores devem passar confiança, não agitação.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top strip (12%): faixa branca com logo PIX oficial à esquerda + texto "PAGUE COM PIX" à direita
2. Produto hero centro-esquerda (40% da largura)
3. Centro-direita: preço PIX gigante com sufixo "NO PIX" em destaque amarelo
4. Preço regular riscado acima (menor)
5. Headline top-left bold
6. CTA retangular base com texto "COPIAR CÓDIGO PIX" ou "COMPRAR COM PIX"
7. Micro-texto base: "Aprovação em segundos • Sem taxas"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px / bottom 250px
- Top (10-20%): Logo PIX + headline
- 20-55%: Produto hero centralizado
- 55-80%: Preço PIX dominante + preço regular riscado
- 80-90%: CTA full-width
- 90-100%: Micro-texto de confiança

**16:9:** NÃO SUPORTADO. Produto + logo PIX + preço não equilibram em wide. Usar F123 (Payment Badge Card) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a PIX Payment ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: soft cyan-to-teal gradient from {BG_PRIMARY} to {BG_SECONDARY} with subtle 4% film grain, or flat {BG_SECONDARY_2} (depending on BACKGROUND_STYLE), banking-app aesthetic
- Top strip (12% of image height): clean white horizontal banner containing the official PIX logo on the left ({BG_PRIMARY_2} square with stylized white arrows forming the PIX mark) and bold text "PAGUE COM PIX" in {BG_SECONDARY_3} on the right, Inter Bold style
- Center-left (40% width): {HERO_SCENE}
- Center-right: large regular price "{CURRENCY_SYMBOL}{REGULAR_PRICE}" in {TEXT_MUTED} with diagonal strike-through, smaller size
- Right below: massive PIX price "{CURRENCY_SYMBOL}{PIX_PRICE}" in ultra-bold condensed sans-serif (Anton style), {HIGHLIGHT_BURST}, occupying 28% of image height, with {HIGHLIGHT_BURST_2} small rectangular burst behind containing the word "NO PIX" in black bold
- Top-left: headline "{HEADLINE}" in bold dark navy uppercase, Montserrat Bold, max 2 lines
- Bottom center: {CTA_BG} rectangular CTA button with bold white text "{CTA_TEXT}" (e.g. COMPRAR COM PIX)
- Thin bottom strip with {TEXT_MUTED_2} small text: "Aprovação em segundos • Sem taxas • Sem cartão"

STYLE:
- Clean banking-trust aesthetic, high contrast, mobile-first legibility
- All text elements use solid flat colors with correct spelling mandatory
- Only the product has photographic lighting — all UI elements are flat
- PIX logotype must be rendered in its official proportions and cyan color {ACCENT}
- Premium but approachable, feels safe and fast
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. PIX logo + top strip
2. PIX price with yellow burst
3. Product hero
4. Headline
5. CTA
6. Trust microtext (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): white strip with PIX logo + "PAGUE COM PIX" headline
- Middle-upper (20-55%): product hero centered, same soft lighting
- Middle-lower (55-80%): PIX price dominant center, regular price struck-through above, yellow "NO PIX" burst
- Lower (80-90%): CTA full-width black with white text
- Bottom strip: trust microtext in cyan

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` |
| `REGULAR_PRICE` | sim | — | `"149"` |
| `PIX_PRICE` | sim | — | `"127"` (desconto de 10-15%) |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` |
| `HEADLINE` | sim | — | `"10% OFF\nPAGANDO NO PIX"` |
| `TONE` | sim | `"trust"` | `"trust"` / `"fast"` / `"friendly"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `BACKGROUND_STYLE` | não | `"gradient-cyan"` | `"gradient-cyan"` / `"flat-white"` |
| `CTA_TEXT` | não | `"COMPRAR COM PIX"` | `"COPIAR CÓDIGO PIX"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (desconto PIX):**
```
R$ 149 no cartão. R$ 127 no PIX.

Mesma creatina premium, 22 reais a menos se você pagar à vista no PIX.

✅ Aprovação em segundos
✅ Sem taxas, sem parcelamento
✅ Chega em 3-5 dias úteis

Checkout direto via PIX no site.
```

**Primary Text — Variação B (conveniência):**
```
Sem cartão? Sem problema.

Pagou no PIX, pronto. O pedido cai aqui em segundos e já sai pra entrega.

Creatina Douravita 300g por R$ 127 no PIX (R$ 149 no cartão).

Menos fricção, mais resultado.
```

**Primary Text — Variação C (direta):**
```
Paga no PIX e economiza R$ 22.

É só isso. Sem letrinhas, sem pegadinha.

Creatina Douravita — preço PIX: R$ 127. Pode conferir.
```

**Título do anúncio (headline):**
- A: `10% OFF pagando no PIX`
- B: `R$ 127 no PIX • Creatina 300g`
- C: `Desconto exclusivo PIX`

## Variações A/B do Formato

1. **V1 — Fundo Branco Bank-Clean:** troque gradiente ciano por branco puro + acentos ciano no logo e microtexto. Percebido como "site de banco" — mais trust, menos marketing.
2. **V2 — QR Code em Destaque:** adicione um QR Code PIX grande no canto direito com o label "Aponte a câmera pra pagar". Reduz ainda mais a fricção mental.
3. **V3 — Carrossel Comparativo:** versão split cartão vs PIX lado a lado, mostrando a economia explícita — funciona como ad ou como primeiro slide de carrossel.

## Compliance (BR)

- **Bacen / Resolução BCB 1:** o uso do logotipo PIX oficial precisa seguir o manual de identidade visual do Banco Central. Não distorcer, não recolorir, não combinar com outras marcas de forma a sugerir endosso.
- **CDC Art. 39 V:** diferença de preço cartão vs PIX é legal desde que claramente sinalizada — nada escondido em letra miúda.
- **Meta Ads:** formato aprovado estavelmente. Claims de desconto PIX não entram no radar de policy desde que o preço cartão seja real.
- **Produto saúde (Douravita):** manter claim no preço/pagamento, nunca em efeito terapêutico.

## Export Specs

- Formato: PNG (preferido, logo PIX precisa de transparência limpa) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F391-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Logo PIX oficial vetorial (o modelo tende a distorcer o símbolo)
- QR code PIX real do checkout (nunca gerar falso)
- Ícone de seta/ícone do botão CTA
- Logo da marca em miniatura
- Termos legais ("*desconto válido para pagamento à vista via PIX")
- URL / short link
- Selos ANVISA / ABNT

## Erros Comuns

1. **Logo PIX distorcido:** modelos de IA frequentemente erram o símbolo do PIX (arrows stylized). Sempre substituir por SVG oficial no pós-produção.
2. **Desconto PIX < 3%:** se o diferencial é menos que isso, não justifica a campanha dedicada — melhor usar formato genérico de preço (F121).
3. **Claim "sem taxas pra você":** tecnicamente verdade, mas pode gerar confusão com tarifa bancária — preferir "sem parcelamento" ou "aprovação instantânea".
