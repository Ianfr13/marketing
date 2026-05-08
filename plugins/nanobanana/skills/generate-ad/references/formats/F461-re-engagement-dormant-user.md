---
id: F461
template_version: 2.0
name: Re-Engagement / Dormant User
category: E-Commerce & DTC
subcategory: Retargeting & Remarketing
industry: multi
ad_type: static
angles:
- reengajamento
- saudade
- reativacao
- incentivo-volta
funnel_stages:
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- reativacao-clientes
- win-back
- retargeting-90-dias
- cupom-personalizado
avoid_for:
- aquisicao-cold
- b2b-enterprise
- brand-awareness
event_tags:
- win-back
- aniversario-loja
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
    reason: Native — tom pessoal de win-back não traduz em native content
  - id: taboola_midarticle
    reason: Native — parece e-mail, não artigo
  - id: yt_masthead
    reason: 16:9 — formato é portrait-first por causa do texto emocional
  - id: gdn_leaderboard
    reason: 728x90 — headline emocional exige espaço vertical
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para mensagem + cupom
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res — cupom fica ilegível
template_color_defaults:
  BG_PRIMARY: '#FAF6F0'
  TEXT_PRIMARY: '#1A1A2E'
  TEXT_MUTED: '#4B5563'
  BORDER: '#E94560'
  CTA_BG: '#1A1A2E'
  CTA_TEXT: '#FFFFFF'
---

# Re-Engagement / Dormant User

Anúncio estático de win-back para usuários que não abrem, não clicam ou não compram há 60-180 dias. Combina tom pessoal ("Sentimos sua falta") com incentivo tangível (cupom nominal + código visível) para quebrar a inércia. Usar em lookalike reverso de compradores antigos.

## Psicologia

- **Loss aversion reativado:** o cliente já pagou o custo psicológico de virar cliente; lembrá-lo reduz fricção vs. conquistar um novo lead.
- **Reciprocidade com nome:** cupom "especial pra você" ativa obrigação social de retribuir, mesmo sendo mensagem automatizada.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white quente (#FAF6F0) ou creme levemente texturizado
- Headings: azul escuro meia-noite (#1A1A2E)
- Texto de apoio: cinza chumbo (#4B5563)
- Cupom/destaque: rosa accent (#E94560) com texto branco
- Detalhe "coração" ou ilustração: vermelho suave (#DC2626)

**Tipografia:**
- Headline ("Sentimos sua falta"): serifa warm, itálica — Playfair Display Italic 48pt
- Subheadline: Inter Regular 22pt
- Código de cupom: Monospace Bold (JetBrains Mono) 36pt — parece "código real"
- CTA: Montserrat Bold 22pt caixa alta

**Iluminação do produto:** soft daylight simulado, luz difusa frontal-esquerda, sem specular agressivo (tom é intimista, não promocional). Shadow suave sob o produto: ângulo 45°, blur 30px, preto 15%.

**Fundo:** papel envelhecido com 3% grain. Opcional: envelope ou carta ilustrada esmaecida no fundo (10% opacidade).

**Saturação:** baixa-média no fundo; cupom rosa é o único ponto quente da composição.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10-30%: headline em serifa itálica ("Sentimos sua falta, {FIRST_NAME}")
2. 30-50%: subheadline curta explicando o gesto
3. 50-70%: cupom visual — retângulo rosa com código em monospace + valor do desconto
4. 70-85%: produto de recompra sugerido (thumbnail menor, canto direito ou centro)
5. 85-95%: CTA retangular
6. Base 95-100%: validade do cupom em texto pequeno

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-30%: headline emocional centralizada
- 30-45%: subheadline
- 45-70%: cupom dominante
- 70-85%: produto sugerido centralizado
- 85-92%: CTA full-width
- 92-100%: validade pequena

**16:9:** NÃO SUPORTADO. Formato precisa de verticalidade para o cupom ganhar hierarquia. Usar F463 (Referral Reminder) que tolera wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a warm win-back re-engagement ad in {ASPECT_RATIO} aspect ratio.

COMPOSITION (horizontal layout, emotional tone):
- Background: {BG_PRIMARY} with 3% paper grain texture, optional faint envelope or letter illustration at 10% opacity in bottom corner
- Top 10-30%: headline "{HEADLINE}" in italic warm serif (Playfair Display Italic), {TEXT_PRIMARY}, left-aligned, large elegant type
- 30-50%: subheadline "{SUBHEADLINE}" in Inter Regular, {TEXT_MUTED}, relaxed line-height
- 50-70%: coupon block — rectangular {BORDER} panel with dashed white border reading "{COUPON_CODE}" in monospace bold white large text, accompanied by discount value "{DISCOUNT_LABEL}" in smaller white bold
- 70-85%: small photorealistic shot of {PRODUCT_HERO_VISUAL} to the right of the coupon, soft diffused daylight from front-left at 45 degrees, subtle drop shadow beneath at 45 degrees 15% opacity 30px blur
- 85-95%: rectangular CTA button in {CTA_BG} with white bold text "{CTA_TEXT}"
- Bottom 95-100%: tiny gray text "{VALIDITY_NOTE}"

STYLE:
- Intimate personal letter aesthetic, not aggressive retail
- Soft lighting, muted saturation, pink coupon is the only warm accent
- Typography mixes elegant italic serif (headline) with utilitarian monospace (coupon)
- Correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline with first name
2. Coupon code block
3. Product hero
4. CTA
5. Validity note

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-30%): headline in italic serif, centered
- Middle-upper (30-45%): subheadline centered, relaxed
- Middle (45-70%): coupon block large and centered
- Middle-lower (70-85%): product hero centered below coupon
- Lower (85-92%): CTA full-width navy button
- Bottom (92-100%): validity note tiny

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `HEADLINE` | sim | `"Sentimos sua falta"` | `"Faz tempo, hein?"` / `"Voltar nunca é tarde"` |
| `SUBHEADLINE` | sim | — | `"Preparamos um mimo pra marcar seu retorno."` |
| `FIRST_NAME` | não | — | `"Maria"` (se dinâmico via catalog) |
| `COUPON_CODE` | sim | — | `"VOLTASABERBEM"` / `"SEMPRESEUCLIENTE"` |
| `DISCOUNT_LABEL` | sim | — | `"20% OFF"` / `"R$ 30 de volta"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black supplement jar with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium"` |
| `CTA_TEXT` | sim | `"RESGATAR AGORA"` | `"USAR MEU CUPOM"` |
| `VALIDITY_NOTE` | sim | `"Válido por 7 dias"` | `"Até 30/04 ou enquanto durar"` |
| `TONE` | sim | `"warm"` | `"warm"` / `"playful"` / `"formal"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_ACCENT_OVERRIDE` | não | `"#E94560"` | `"#16A34A"` (verde win-back) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (saudade honesta):**
```
Oi, sumido. Faz 3 meses que a gente não se fala. 💛

A creatina que você comprou em janeiro já deve ter acabado. Pra facilitar sua volta, guardamos R$ 30 no seu nome — é só usar o código VOLTAPRACREATINA no checkout.

Válido até 30/04.
```

**Primary Text — Variação B (personalização curadora):**
```
A gente não manda cupom pra todo mundo. Mas pra quem comprou Creatina Douravita e sumiu, sim.

R$ 30 de desconto no mesmo pote, na mesma qualidade. Código na imagem. Sem pegadinha, sem letra miúda.
```

**Primary Text — Variação C (playful direta):**
```
Alô? Você aí?

Passou o verão inteiro sem creatina. Volta de boa — R$ 30 OFF esperando.
Código: VOLTAPRACREATINA
```

**Título do anúncio (headline):**
- A: `Sentimos sua falta`
- B: `Um mimo pra sua volta`
- C: `R$ 30 OFF guardados pra você`

## Variações A/B do Formato

1. **V1 — Envelope Aberto:** fundo com ilustração de envelope aberto e carta saindo; cupom aparece "dentro" da carta. Sensação de correspondência pessoal.
2. **V2 — Timeline Visual:** linha do tempo sutil no topo mostrando "Sua última compra: Jan/2026 → Hoje" com marcador. Explicita o hiato e justifica a mensagem.
3. **V3 — Polaroid do Produto Antigo:** thumb em estilo polaroid do exato produto que o cliente comprou ("foi este o seu"), mais a oferta de recompra. Altamente personalizado via catalog sales.

## Compliance (BR)

- **LGPD:** só use `FIRST_NAME` dinâmico se houver consentimento explícito para personalização de anúncio. Caso contrário, use saudação genérica.
- **Meta Ads:** evitar palavras "você" com imagem que dê sensação de identificação pessoal invasiva (Meta penaliza "attributes implying personal characteristics"). Manter "sentimos sua falta" como gesto de marca, não como acusação.
- **CDC Art. 37:** cupom anunciado precisa ser honrado conforme descrito — validade, valor mínimo de carrinho e restrições devem estar visíveis ou em landing acessível.

## Export Specs

- Formato: PNG (preferido para manter nitidez do código monospace) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F461-{cupom-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- QR code do cupom
- Logo da marca em miniatura
- Termos legais ("*válido uma vez, não acumulativo")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Cupom sem validade visível:** sem deadline o cliente arquiva mentalmente. Validade em 7-14 dias é o sweet spot.
2. **Headline genérica ("Aproveite!"):** win-back exige reconhecimento do hiato. Usar "Sentimos sua falta", "Faz tempo", "Bom te ver de volta".
3. **Oferta igual à de aquisição:** se o cupom de win-back é o mesmo que todo cold lead recebe, perde o caráter de retribuição. Sempre 10-20% mais generoso que a oferta de público frio.
