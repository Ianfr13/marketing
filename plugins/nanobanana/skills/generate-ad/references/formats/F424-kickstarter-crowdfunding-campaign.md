---
id: F424
template_version: 2.0
name: Kickstarter / Crowdfunding Campaign
category: Product Launch
subcategory: Crowdfunding
industry: multi
ad_type: static
angles:
- validacao
- comunidade
- early-backer
- recompensa
funnel_stages:
- mofu
- bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- pre-venda
- community-building
- validacao-mercado
avoid_for:
- bofu-commoditizado
- audiencia-cold
- produto-regulado-pesado
event_tags:
- crowdfunding-launch
- kickstarter-live
- pre-order-day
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
    reason: Native — progress bar parece promoção, reprovado
  - id: taboola_midarticle
    reason: Native — hierarquia crowdfunding quebra editorial
  - id: yt_masthead
    reason: 16:9 não acomoda bar + tiers + backers
  - id: gdn_leaderboard
    reason: 728x90 não comporta progress bar legível
  - id: gdn_mobile_banner
    reason: 320x50 sem espaço para recompensa + meta
  - id: fb_right_column
    reason: Low-res apaga a barra de progresso
template_color_defaults:
  BG_PRIMARY: '#05CE78'
  BG_SECONDARY: '#0A0A0A'
  BG_PRIMARY_2: '#374151'
  BG_SECONDARY_2: '#10B981'
  BADGE_BG: '#0A0A0A'
  CTA_BG: '#0A0A0A'
  CTA_TEXT: '#10B981'
---

# Kickstarter / Crowdfunding Campaign

Anúncio estático que comunica campanha de financiamento coletivo — barra de progresso da meta, número de backers, dias restantes e recompensa em destaque. Usar durante janela ativa do crowdfunding para converter tráfego pago em backers.

## Psicologia

- **Prova social quantificada:** "1.247 backers já apoiaram R$ 83.500 (167% da meta)" ativa efeito bandwagon — quem já está na fila viu valor, eu também vou.
- **Recompensa tangível vs doação:** formato dá claramente o que se ganha (tier/recompensa), não é caridade — desloca da categoria "ajudar" para "comprar em pré-venda com benefício".

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde-crowdfunding #05CE78 (Kickstarter-style) OU preto elegante #0A0A0A com accent verde/roxo
- Progress bar: verde-sucesso #10B981 preenchendo sobre trilho cinza #374151
- Números/metrics: branco #FFFFFF ou preto #0A0A0A alta hierarquia
- Recompensa: caixa destacada com badge "VOCÊ RECEBE"
- CTA: fill sólido contrastante (preto sobre verde, ou verde sobre preto)

**Tipografia:**
- Percentual da meta: Montserrat Black, 96-120pt
- Números secundários (backers, dias): Montserrat Bold 48pt
- Headline do projeto: Montserrat Bold 32pt
- Descrição recompensa: Inter Regular 18pt
- CTA: Montserrat Bold 22pt caixa alta

**Iluminação:** se houver produto, studio lighting polido (3-ponto) para parecer hero de campanha. Sombras definidas mas não dramáticas. Brilho suave nas embalagens.

**Sombras:** cards e badges com drop shadow (angle 90°, blur 20px, opacity 20%). Progress bar com leve elevação interna.

**Fundo:** cor chapada com 3% grain OU pattern sutil de grid/dots para aparência "tech-campaign". Evitar degradês dramáticos.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 12%: nome/headline do projeto ("PROJETO LONGEVITY BY DOURAVITA")
2. Upper-center 25%: percentual massivo ("167%") com "DA META" pequeno ao lado
3. Progress bar horizontal 80% da largura, preenchida em proporção ao percentual
4. Abaixo da bar: linha horizontal com 3 metrics (BACKERS | ARRECADADO | DIAS RESTANTES)
5. Middle 30%: card de recompensa principal com thumbnail do produto + "Você recebe" + descrição
6. Bottom: CTA grande em fill contrastante
7. Logo da plataforma (Kickstarter/Catarse/próprio) no canto

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-22%: nome do projeto
- 22-40%: percentual grande + progress bar
- 40-55%: metrics row (empilhadas se necessário)
- 55-78%: card de recompensa com produto
- 78-90%: CTA
- 90-100%: logo plataforma (pode ser cortado)

**16:9:** NÃO SUPORTADO. Formato exige stack vertical para hierarquia (meta → barra → metrics → recompensa). Wide comprime a narrativa. Usar F422 (Waitlist) em wide se precisar horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a crowdfunding campaign ad in {ASPECT_RATIO} aspect ratio for {PROJECT_NAME} by {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: vibrant crowdfunding {BG_PRIMARY} with 3% grain texture (or {BG_SECONDARY} if {BG_MODE} is "dark"), subtle dot pattern at 2% opacity
- Top 12%: project name "{PROJECT_NAME}" in pure white Montserrat Bold uppercase, centered, small scale
- Upper-center (20-40%): MASSIVE percentage "{GOAL_PERCENT}%" in white Montserrat Black, occupies 20% of image height, with small label "DA META ATINGIDA" in Inter SemiBold to the right
- Just below percentage: horizontal progress bar 80% wide, track in {BG_PRIMARY_2}, fill in success {BG_SECONDARY_2} filling to {GOAL_PERCENT}%, rounded ends, subtle inner shadow
- Below progress bar (42-55%): three metric columns separated by thin white dividers: "{BACKERS_COUNT} BACKERS" | "{CURRENCY_SYMBOL}{AMOUNT_RAISED} ARRECADADO" | "{DAYS_LEFT} DIAS RESTANTES", all in white Montserrat Bold with small Inter label beneath
- Middle-lower (60-80%): rewarded tier card with white background and soft shadow, containing: small thumbnail of {PRODUCT_HERO_VISUAL} on left, "VOCÊ RECEBE" badge top, tier description "{REWARD_DESCRIPTION}" in {BADGE_BG} Inter SemiBold on right
- Bottom 12%: solid rectangular CTA button filled with {CTA_BG} (if green background) or {CTA_TEXT} (if dark background), white bold text "{CTA_TEXT}" Montserrat Bold uppercase
- Top-right corner: small {PLATFORM_LOGO_TEXT} (e.g., "KICKSTARTER" or "CATARSE") logo text in white

STYLE:
- Crowdfunding campaign page aesthetic (Kickstarter / Indiegogo hero card)
- All text elements use solid flat colors with correct spelling mandatory
- Progress bar must visually match the percentage (if 167%, show bar fully filled + small "overflow" indicator)
- Clean, trust-inducing, not aggressive retail
- Product photo looks like pre-production hero shot (studio lighting, clean background)
- Mobile-first readability
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Goal percentage + progress bar
2. Metrics row
3. Reward card with product
4. CTA button
5. Project name
6. Platform logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-22%): project name "{PROJECT_NAME}"
- Upper-middle (22-40%): massive "{GOAL_PERCENT}%" + progress bar full-width
- Middle (42-55%): three metrics stacked vertically if needed, centered
- Middle-lower (58-78%): reward card with product thumbnail on top, description below
- Lower (80-90%): CTA button full-width
- Bottom: platform logo (can be cropped)

Everything else (palette, typography, trust aesthetic) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PROJECT_NAME` | sim | — | `"LONGEVITY COMPLEX"` |
| `GOAL_PERCENT` | sim | — | `"167"` (percentual inteiro) |
| `BACKERS_COUNT` | sim | — | `"1.247"` |
| `AMOUNT_RAISED` | sim | — | `"83.500"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `DAYS_LEFT` | sim | — | `"12"` |
| `REWARD_DESCRIPTION` | sim | — | `"Kit Early Backer — 3x Longevity + pôster numerado"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black supplement jar with gold embossed logo, front-facing, studio lit"` |
| `PLATFORM_LOGO_TEXT` | sim | `"CATARSE"` | `"KICKSTARTER"` / `"CATARSE"` / `"DOURAVITA.COM"` |
| `BG_MODE` | sim | `"green"` | `"green"` / `"dark"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"campaign-launch"` (campaign-launch/indie-tech/artisan) |
| `TONE` | sim | `"campaign-excitement"` | `"campaign-excitement"` / `"indie-confident"` / `"artisan-grateful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"APOIAR PROJETO"` | `"GARANTIR MEU KIT"` / `"VIRAR BACKER"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (prova social):**
```
1.247 pessoas já viraram backers do Longevity Complex Douravita.

167% da meta batida — e ainda faltam 12 dias.

Virar backer garante:
✅ 3 potes pelo preço de 2
✅ Pôster numerado (só primeiros 500)
✅ Seu nome nos agradecimentos

Link na bio → Catarse.
```

**Primary Text — Variação B (indie confident):**
```
A gente desenvolveu o Longevity Complex por 3 anos. Agora tá lançando no Catarse.

Quem virar backer antes do fim do mês leva kit com 3 potes + pôster numerado + preço que não volta mais.

Meta batida em 167% — o projeto VAI sair. Agora é pegar o kit no precinho de fundador.
```

**Primary Text — Variação C (gratidão + urgência):**
```
Obrigado. 🙏

Em 2 semanas vocês bateram 167% da nossa meta.

Ainda dá tempo de virar backer e garantir o kit early bird — mas são só 12 dias e o pôster numerado acaba nas primeiras 500 pessoas.

Entra no link pra ver seu tier.
```

**Título do anúncio (headline):**
- A: `167% da meta — vira backer`
- B: `1.247 já apoiaram`
- C: `12 dias pra virar backer`

## Variações A/B do Formato

1. **V1 — Fundo preto elegante:** substitua verde #05CE78 por preto #0A0A0A + accents em verde/dourado. Percepção "indie premium", melhor para produtos de beleza/saúde/tech-product.
2. **V2 — Foto da equipe como fundo:** metade superior foto real da equipe da Douravita segurando o produto (humanização), metade inferior com bar + metrics + CTA. Melhor para audiência cold que precisa de confiança.
3. **V3 — Tier comparison:** em vez de 1 recompensa, mostra 3 tiers lado a lado (básico, médio, premium) com preços e o que inclui. Converte melhor quando tem diferencial forte por tier.

## Compliance (BR)

- **CDC + CVM:** crowdfunding no Brasil tem regulação específica (CVM 588/2017 para investimento; recompensa pura é mais livre mas precisa entregar). Se há recompensa prometida, entregar no prazo declarado.
- **Meta Ads:** campanhas de crowdfunding são permitidas mas a landing deve ser a plataforma oficial (Catarse, Kickstarter) — redirect para loja do fabricante é reprovado.
- **Produto saúde (Douravita):** se o produto é suplemento, não pode prometer efeito terapêutico na descrição da recompensa. "Apoie o lançamento de um suplemento premium" = ok. "Apoie a cura da fadiga" = reprovado.

## Export Specs

- Formato: PNG (texto nítido) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F424-{projeto-slug}-crowdfunding-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Logo oficial da plataforma (Kickstarter verde / Catarse) — usar SVG oficial
- Ícones dos bullets dentro do card de recompensa
- QR code para página da campanha
- URL / short link
- Selos regulatórios (ANVISA se aplicável)
- Disclaimer legal "*recompensas sujeitas ao cumprimento da meta"

## Erros Comuns

1. **Barra de progresso desalinhada com o número:** se diz "167%" mas a barra mostra 50% preenchida, quebra credibilidade. Programar a barra proporcional ao percentual declarado.
2. **Métrics vagos ("muitos backers"):** números específicos (1.247 backers) convertem 3x mais que adjetivos ("milhares de apoiadores"). Sempre usar contagem real atualizada.
3. **CTA de compra tradicional ("Comprar agora"):** crowdfunding tem vocabulário próprio — "Apoiar projeto", "Virar backer", "Garantir meu kit" geram mais confiança que "Comprar".
