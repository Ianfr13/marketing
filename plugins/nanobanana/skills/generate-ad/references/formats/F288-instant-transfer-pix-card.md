---
id: F288
template_version: 2.0
name: Instant Transfer / PIX Card
category: Finance
subcategory: Fintech — Pagamentos Instantâneos
industry: finance
ad_type: static
angles:
- velocidade
- conveniencia
- acessibilidade
- nacional-pix
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: false
generation_steps: 1
best_for:
- brand-awareness
- app-install
- lead-gen
- migracao-conta
avoid_for:
- luxo-premium
- b2b-enterprise
- cold-audience-idosa-sem-smartphone
event_tags:
- aniversario-pix
- lancamento-funcionalidade
- migracao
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
    name: Taboola Feed
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 — QR + mockup não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para mockup PIX
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — QR ilegível
template_color_defaults:
  BG_PRIMARY: '#00C27A'
  BG_SECONDARY: '#00A865'
  BG_SECONDARY_2: '#00D9FF'
  CTA_TEXT: '#FFFFFF'
---

# Instant Transfer / PIX Card

Anúncio estático que comunica velocidade — mockup do celular mostrando tela de confirmação PIX (check verde + "enviado em 3 segundos"), com aura/halo de movimento ao redor. Usar para lançamento de feature, reforço de brand awareness em público novo no PIX ou migração de conta com foco em agilidade.

## Psicologia

- **Velocidade visível:** o check verde + timer "3s" comprova o diferencial do PIX em 1 olhada — ativa gratificação imediata.
- **Conveniência normalizada:** mostrar a UI familiar de confirmação PIX cria identificação imediata com qualquer brasileiro bancarizado (96% do mercado).

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde-confirmação (#00C27A → #00A865) com gradiente radial, OU branco institucional (#FFFFFF) para tom premium
- Check principal: círculo verde (#00C27A) com ✓ branco
- Tipografia: preto grafite (#1A1A1A) sobre claro; branco (#FFFFFF) sobre verde
- Destaque "3 segundos" ou "instantâneo": verde-lucro escuro (#006A44) ou branco
- Elementos dinâmicos: linhas de movimento em ciano (#00D9FF) com opacidade 30%
- CTA: preto sólido (#000000) ou branco com texto verde

**Tipografia:**
- Headline: sans-serif bold (Inter Bold) — 34-44pt
- Tempo / "3 segundos": mono bold (JetBrains Mono Bold, Söhne Mono) — 36-44pt
- UI do mockup: geométrica (SF Pro, Inter Medium)
- CTA: Inter Bold caixa alta

**Iluminação:** mockup com soft shadow ambiente, sem hard shadow. Halo/glow verde ao redor do celular simulando "transação passando em tempo real".

**Sombra:** drop shadow do celular, 90° blur 40px 20% opacidade. Glow verde adicional ao redor (emissive).

**Fundo:** gradiente radial suave + linhas diagonais sutis de movimento (3-5 linhas ciano em opacity 20%). Noise 2%.

**Saturação:** verde saturado como anchor; resto dessaturado para não competir.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Centro-esquerda (45% largura): mockup de smartphone mostrando tela de confirmação PIX ("PIX enviado", check verde gigante, valor "R$ 150,00", nome do destinatário, "3 segundos" como badge de tempo)
2. Lado direito: headline em 2 linhas top, depois destaque numérico "3 SEGUNDOS" bold
3. Sub-benefício abaixo: "24/7 — até no feriado"
4. Bottom-right: CTA pílula
5. Linhas de movimento diagonais atrás do celular (3-5 linhas em cyan 20%)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 18%: headline + badge "3 SEGUNDOS"
- 18-65%: mockup do celular centralizado com tela de confirmação PIX, halo verde ao redor
- 65-78%: 2 linhas de benefício ("PIX ilimitado gratuito", "24/7")
- 78-90%: CTA pílula full-width
- 90-100%: micro-compliance (BACEN)

**16:9 (wide — yt_masthead, taboola):** SUPORTADO. Layout horizontal: celular à esquerda (30%), centro com headline + "3s" destacado + 3 benefícios, CTA à direita.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a dynamic Instant Transfer / PIX ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: saturated green gradient from {BG_PRIMARY} to deeper {BG_SECONDARY} (radial, slightly brighter behind the phone), with thin diagonal motion lines in {BG_SECONDARY_2} at 20% opacity suggesting speed, 2% film grain
- Center-left (45% width): photorealistic smartphone mockup (modern phone, rounded corners, no visible brand) held vertically at a slight 5-degree tilt, displaying a PIX confirmation screen — large green checkmark inside a green circle at the top, text "PIX enviado" in bold below, amount "R$ {AMOUNT}" prominent, recipient name "{RECIPIENT_NAME}" smaller, timestamp badge "{TRANSFER_TIME}" highlighted
- Subtle green glow halo around the phone suggesting instant transaction
- Right 45% of frame: headline "{HEADLINE}" in Inter Bold, white, 2 lines, top-right
- Below headline: massive number callout "{TRANSFER_TIME}" in mono bold typography (JetBrains Mono Bold), white, accompanied by label "INSTANTÂNEO" or "24/7" in smaller uppercase
- Middle-right: 2 short benefit lines "{BENEFIT_1}", "{BENEFIT_2}" with tiny checkmark icons
- Bottom-right: rounded pill CTA button in black with white bold text "{CTA_TEXT}"
- Bottom-left: micro-compliance line "{COMPLIANCE_LINE}" in white 60% opacity

STYLE:
- Dynamic movement feel — speed is the emotion
- Phone is the hero with emissive glow; all text is flat vector
- Confirmation UI on the phone screen is legible, currency formatting correct "R$ 150,00"
- All text uses solid flat colors, correct spelling mandatory
- PIX brand visual cue (diamond icon or PIX text) visible on phone UI but never the official PIX/BACEN logo
- Scroll-stopping at Instagram thumbnail — the green check + number are anchors
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Smartphone with PIX confirmation screen
2. Headline
3. Big time callout "3 segundos"
4. CTA button
5. Benefit lines
6. Compliance line (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (12-22%): Headline "{HEADLINE}" centered + small "3 SEGUNDOS" badge below
- Middle (22-65%): Smartphone mockup centered, vertical, showing PIX confirmation, green halo
- Lower-middle (65-78%): 2 benefit lines with checkmark icons
- Lower (78-90%): Full-width black rounded pill CTA with white text
- Bottom (90-98%): Micro-compliance line

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola)

```
Replace COMPOSITION with wide horizontal layout:
- Left 30%: smartphone mockup with PIX confirmation, tilted slightly
- Center 40%: headline (top), massive "3 SEGUNDOS" callout (middle), 3 benefits (bottom)
- Right 25%: CTA pill + micro-compliance at very bottom
- Background: green gradient widened

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Conta PicPay"` |
| `PRODUCT_STYLE` | sim | `"fintech-vibrante"` | `"fintech-vibrante"` / `"institucional"` / `"premium-white"` |
| `PRODUCT_CATEGORY` | sim | `"conta-digital-pix"` | `"conta-digital-pix"` / `"carteira-digital"` |
| `HEADLINE` | sim | — | `"PIX em 3 segundos.\nSem taxa. Sem limite."` |
| `TRANSFER_TIME` | sim | `"3 segundos"` | `"3 segundos"` / `"instantâneo"` / `"< 5s"` |
| `AMOUNT` | sim | `"150,00"` | `"150,00"` / `"1.200,00"` |
| `RECIPIENT_NAME` | sim | `"Maria S."` | `"Maria S."` / `"Seu mercado"` |
| `BENEFIT_1` | sim | `"Ilimitado, 24/7"` | `"Ilimitado, 24/7"` / `"Até no feriado"` |
| `BENEFIT_2` | sim | `"Grátis sempre"` | `"Grátis sempre"` / `"Sem tarifa"` |
| `TONE` | sim | `"velocidade-confianca"` | `"velocidade-confianca"` / `"playful"` / `"institucional"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"Abrir Conta"` | `"Começar"` / `"Baixar App"` |
| `COMPLIANCE_LINE` | sim | `"PIX pelo BACEN. Disponível 24/7."` | `"Sujeito a aprovação"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#6B3FA0"` (fundo roxo) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (velocidade):**
```
3 segundos. É o tempo que leva pra mandar um PIX pela Douracard.

Sem taxa. Sem limite diário. 24 horas, 7 dias.
Até no feriado, até às 3 da manhã.

Abre a conta em 5 minutos pelo celular.
```

**Primary Text — Variação B (comparação / normalização):**
```
Lembra da última TED que você fez? 2 dias úteis, taxa de R$ 8,50.

PIX pela Douracard: 3 segundos, R$ 0.

A diferença é gritante. Abre a conta.
```

**Primary Text — Variação C (direta):**
```
PIX grátis. 3 segundos. Ilimitado.

Baixa o app e começa.
```

**Título do anúncio (headline):**
- A: `PIX em 3 segundos — sem taxa`
- B: `PIX ilimitado 24/7`
- C: `R$ 0 em PIX, para sempre`

## Variações A/B do Formato

1. **V1 — Fundo branco premium:** substitua verde vibrante por branco (#FFFFFF) com detalhes em verde suave. Percebido como "institucional sério"; bom para segmento 35+.
2. **V2 — Dois celulares (emissor + receptor):** mostre 2 celulares lado a lado com seta curva entre eles e o "3s" no meio. Comunica conexão social (P2P) além de velocidade.
3. **V3 — Foco no QR code:** remova confirmação, mostre celular escaneando QR code em caixa/comerciante. Foca em PIX-pagamento presencial, não P2P.

## Compliance (BR)

- **BACEN — Resolução 1/2020 (PIX):** PIX é produto regulado. Não usar o logo oficial do PIX sem autorização. Não afirmar "mais rápido que o PIX" — é o próprio PIX. Se o ad for do banco, citar que é "via PIX do BACEN".
- **CDC Art. 37:** claim "grátis" para PIX PF é correto (BACEN obriga gratuidade PF); para PJ pode ser cobrado — se for PJ, não usar "grátis" sem qualificar.
- **Meta Ads — política financeira:** produtos bancários requerem autorização de "anunciante financeiro". Verificar status antes de escalar.
- **LGPD:** não usar nome/dados reais de terceiros no mockup — gerar recipient fictício.

## Export Specs

- Formato: PNG (preferido para nitidez do UI) ou JPG 92% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F288-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo oficial da instituição
- Logo oficial PIX/BACEN (apenas se autorizado)
- QR code funcional para download do app
- Seta do CTA
- Selo BACEN, CMN, autorização de funcionamento
- URL / short link
- Termos legais em fonte pequena

## Erros Comuns

1. **Logo PIX oficial no prompt:** modelo pode tentar gerar o logo do PIX/BACEN, que é marca registrada. Manter prompt em linguagem descritiva ("diamond icon resembling PIX brand") e inserir logo oficial em pós-processamento.
2. **Tempo irreal:** usar "1 segundo" ou "instantâneo absoluto" é exagero — a média real é 3-5s. Cliente esperto percebe e perde confiança.
3. **Dados reais de pessoa:** usar nome real ou CPF no mockup viola LGPD. Sempre fictício ("Maria S.", "João P.", valores redondos R$ 100 ou R$ 150).
