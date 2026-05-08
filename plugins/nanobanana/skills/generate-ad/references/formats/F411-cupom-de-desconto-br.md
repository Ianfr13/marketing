---
id: F411
template_version: 2.0
name: Cupom de Desconto BR
category: Brasil & LATAM
subcategory: Promo & Cupons
industry: multi
ad_type: static
angles:
- cupom-desconto
- exclusividade
- urgencia
- economia-ativada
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
- retargeting
- primeira-compra
- recuperacao-carrinho
avoid_for:
- premium-luxo
- b2b-enterprise
- cold-audience-sem-contexto
event_tags:
- primeira-compra
- black-friday
- dia-do-consumidor
- email-recovery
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
    reason: Native — cupom agressivo viola diretriz editorial
  - id: taboola_feed_square
    reason: Native — código visível reprovado
  - id: taboola_midarticle
    reason: Native feel incompatível
  - id: yt_masthead
    reason: 16:9 — cupom perde impacto em wide
  - id: gdn_leaderboard
    reason: 728x90 — código + produto + CTA não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — insuficiente
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — código ilegível
template_color_defaults:
  BG_PRIMARY: '#FFE5EC'
  BG_SECONDARY: '#FFF5BE'
  BG_PRIMARY_2: '#FFD60A'
  TEXT_MUTED: '#D93A3A'
  CTA_BG: '#E63946'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, resting naturally
  on the coupon surface as if it came out of the packaging, soft key light from top-left
  at 45 degrees, medium specular, drop shadow at 45 degrees angle 16px soft blur 28%
  opacity
---

# Cupom de Desconto BR

Estático que exibe cupom de desconto com código visível e borda tracejada (formato de ticket/cupom rasgável). Ativa cultura brasileira de busca por cupom (Cuponomia, Méliuz, Ne10). Usar em retargeting de carrinho abandonado, primeira compra e campanhas de recuperação de email.

## Psicologia

- **Código = ação ativável:** exibir o código (ex: "PRIMEIRA10") transforma o ad de observação em ação imediata — o cérebro já planeja o próximo passo.
- **Exclusividade percebida:** cupom cria sensação "é só pra quem achou isso aqui" mesmo sendo público. Reduz fricção de decisão em retargeting.

## Visual DNA

**Paleta (uso exato):**
- Fundo: rosa-cupom (#FFE5EC) ou amarelo-cupom (#FFF5BE) com textura de papel
- Texto principal: preto (#0A0A0A) ou vermelho-cupom (#D93A3A)
- Código do cupom: preto sobre faixa amarela #FFD60A
- Borda tracejada: preto ou vermelho
- CTA: vermelho sólido (#E63946) com texto branco

**Tipografia:**
- Percentual/valor: sans-serif ultra-bold condensada (Impact, Anton) — gigante
- Código: monospace alta-legibilidade (JetBrains Mono, Courier) caixa alta
- Headline: Montserrat Bold
- Body/CTA: Inter SemiBold

**Iluminação do produto:** key light 45° top-left, luz soft, specular médio. Drop shadow 45°, blur 16px, preto 28%. Produto sobre o cupom (parece ter vindo dentro do pacote).

**Fundo:** papel textura leve (4% noise tipo papel de carta). Borda tracejada preta estilizada nas bordas do card inteiro sugerindo ticket rasgável. Ícones de tesoura pequenos nos cantos, sugerindo "recorte aqui".

**Saturação:** média, tom de "ticket de sorteio" / "vale-compra antigo".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Moldura tracejada preta contornando todo o frame com ícone de tesoura no canto superior esquerdo
2. Produto hero à esquerda (30%)
3. Percentual GIGANTE centro-direita ("10% OFF" ou "R$ 20 OFF")
4. Código do cupom em faixa amarela destacada abaixo: "USE O CÓDIGO: PRIMEIRA10"
5. Headline top-center: "CUPOM EXCLUSIVO"
6. Data/prazo pequeno na lateral ("Válido até 30/06")
7. CTA vermelho retangular na base: "RESGATAR"
8. Microcopy ("*válido na primeira compra")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-20%: headline "CUPOM EXCLUSIVO" + ícone tesoura
- 20-45%: Produto hero centralizado
- 45-68%: Percentual gigante + código em faixa amarela
- 68-82%: Prazo de validade
- 82-92%: CTA full-width vermelho "RESGATAR"
- 92-100%: microcopy

**16:9:** NÃO SUPORTADO. Ticket rasgável precisa formato quadrado/vertical. Redirecionar para F121.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Brazilian discount-coupon ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: soft warm paper-textured coupon color (e.g. {BG_PRIMARY} or {BG_SECONDARY}) with 4% natural paper grain, entire frame bordered by a dashed black line simulating a tear-off coupon ticket, small scissor icons in upper corners suggesting "cut here"
- Left (30% width): {HERO_SCENE}
- Center-right: massive discount value "{DISCOUNT_VALUE}" (e.g. "10% OFF" or "R$ 20 OFF") in black ultra-bold condensed sans-serif (Impact / Anton style), occupying 30% of image height
- Below the discount value: highlighted coupon code strip in {BG_PRIMARY_2} background with black monospace uppercase bold text "USE O CÓDIGO: {COUPON_CODE}" (e.g. "PRIMEIRA10"), like a real coupon code bar
- Top-center: headline "{HEADLINE}" (e.g. "CUPOM EXCLUSIVO") in black Montserrat Bold uppercase
- Right side small text: "Válido até {VALIDITY_DATE}" in {TEXT_MUTED} Inter SemiBold
- Bottom center: {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}"
- Bottom micro-text: "*{RULES_TEXT}" (e.g. "válido na primeira compra") in dark gray Inter Regular

STYLE:
- Vintage coupon / tear-off ticket aesthetic, warm paper feel, playful but actionable
- Coupon code strip must be the action anchor — must be readable at thumbnail size
- Dashed border completes the ticket illusion
- All text solid flat colors with correct spelling mandatory
- Only hero product has photographic lighting — coupon elements flat and graphic
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Discount value
2. Coupon code strip
3. Product hero
4. Headline
5. Dashed border
6. Validity date
7. CTA
8. Rules micro-text

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-20%): headline + scissors icon
- Middle-upper (20-45%): product hero centered on coupon surface
- Middle-lower (45-68%): giant discount value + coupon code strip
- Below (68-82%): validity date line
- Lower (82-92%): full-width red CTA button "RESGATAR"
- Bottom (92-100%): rules micro-text
- Dashed border still traces the full frame

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, 300g supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"playful-coupon"` (playful-coupon/vintage/clean) |
| `DISCOUNT_VALUE` | sim | — | `"10% OFF"` / `"R$ 20 OFF"` |
| `COUPON_CODE` | sim | — | `"PRIMEIRA10"` |
| `HEADLINE` | sim | `"CUPOM EXCLUSIVO"` | `"CUPOM EXCLUSIVO"` / `"SÓ PRA VOCÊ"` |
| `VALIDITY_DATE` | sim | — | `"30/06"` |
| `RULES_TEXT` | sim | `"válido na primeira compra"` | `"válido na primeira compra"` |
| `TONE` | sim | `"playful-exclusivo"` | `"playful-exclusivo"` / `"direto"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"RESGATAR"` | `"USAR CUPOM"` / `"COMPRAR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BG_COLOR_OVERRIDE` | não | `"#FFE5EC"` | `"#FFF5BE"` (amarelo-cupom) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (cupom direto):**
```
R$ 20 de desconto na sua primeira compra.

Use o código PRIMEIRA20 no checkout e leve Creatina Douravita 300g com abatimento direto.
Válido até 30/06 ou enquanto durar o estoque.
```

**Primary Text — Variação B (exclusividade):**
```
Cupom exclusivo pra quem chegou até aqui.

Creatina Douravita 300g — use PRIMEIRA20 e pague R$ 69 (de R$ 89).
Pureza testada, pote de 90 dias.
```

**Primary Text — Variação C (curta):**
```
Cupom pronto. Cola aí: PRIMEIRA20.

R$ 20 OFF na Creatina Douravita 300g. Até 30/06.
```

**Título do anúncio (headline):**
- A: `R$ 20 OFF · PRIMEIRA20`
- B: `Cupom de boas-vindas`
- C: `Seu cupom tá aqui`

## Variações A/B do Formato

1. **V1 — Cupom Digital/Pix:** substitui estética papel por estética digital (QR code em vez de código tipado), fundo escuro com glow neon. Alvo: audiência mais jovem/mobile-first.
2. **V2 — Scratch & Win:** visual de cupom raspadinha com parte obscurecida ("raspa e descobre seu desconto") — ativa gamificação. Conversão pede landing page que anima a raspagem.
3. **V3 — Cupom Físico Vintage:** estética papel amarelado de talão anos 80-90, tipografia serif. Alvo: audiência 45+ com nostalgia de cupons impressos.

## Compliance (BR)

- **CDC Art. 37:** prazo de validade e regras do cupom (valor mínimo, primeira compra, produto específico) devem estar legíveis. Esconder regras = propaganda enganosa.
- **Meta Ads:** código do cupom na imagem é ok; evitar frases "só hoje" se prazo real é maior (urgência falsa é reprovada).
- **Produto saúde (Douravita):** ANVISA neutro — formato financeiro. Cupom não pode mascarar claim de eficácia.
- **Procon:** cupom de primeira compra com regras (valor mínimo, produto específico) deve deixar claro no próprio ad/caption.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F411-{produto-slug}-{codigo-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo da marca Douravita
- Selos regulatórios (ANVISA, ABNT)
- QR code (opcional, para cupom scan)
- URL/short link
- Seta/ícone de CTA
- Termos legais completos do cupom

## Erros Comuns

1. **Código difícil de ler:** fontes decorativas no código diminuem uso. Usar monospace clean (Courier, JetBrains Mono).
2. **Cupom "exclusivo" genérico demais:** se código é o mesmo do site, percepção de exclusividade cai. Gerar códigos variados por canal (META20, EMAIL20).
3. **Regras invisíveis:** "válido em produtos selecionados" sem listar gera cancelamentos em pós-venda. Colocar regra-chave legível no ad.
