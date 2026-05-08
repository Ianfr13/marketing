---
id: F297
template_version: 2.0
name: Bill Pay / Utility Reminder
category: Finance
subcategory: Fintech & Bill Pay
industry: finance
ad_type: static
angles:
- utilidade
- conveniencia
- cashback
- economia
funnel_stages:
- tofu
- mofu
funnel_stage_primary: bofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- app-install
- conversao-direta
avoid_for:
- premium-luxo
- b2b-enterprise
- brand-awareness
event_tags:
- monthly-bills
- tax-season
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
    reason: Native — aparência de promo viola diretriz editorial
  - id: taboola_midarticle
    reason: Native — CTA de botão reprova no formato
  - id: yt_masthead
    reason: 16:9 quebra hierarquia vertical do ícone-de-conta
  - id: gdn_leaderboard
    reason: 728x90 estreito para ícone+valor+CTA
  - id: gdn_mobile_banner
    reason: 320x50 sem espaço para hierarquia de valor
template_color_defaults:
  BG_PRIMARY: '#1A1A2E'
  BG_SECONDARY: '#0F3460'
  ACCENT: '#22C55E'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
---

# Bill Pay / Utility Reminder

Anúncio estático que lembra o usuário de pagar contas recorrentes (luz, água, internet) via app fintech com cashback ou desconto. Usar para TOFU/MOFU de fintech, pay-app ou carteira digital com funcionalidade de bill pay.

## Psicologia

- **Utilidade tangível:** boleto virando desconto converte sem storytelling — o valor é explícito.
- **Ancoragem de economia:** ver o valor do cashback em destaque cria referência mental "toda conta gera retorno".

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul-profundo (#1A1A2E) ou gradiente #16213E → #0F3460
- Destaque/CTA: rosa-coral (#E94560)
- Texto principal: branco puro (#FFFFFF)
- Verde-cashback: #22C55E (valor da economia)
- Cinza-subtexto: #A0AEC0

**Tipografia:**
- Headline: Montserrat Bold 42pt caixa alta
- Valor cashback: Anton/Montserrat Black, numérico gigante
- Body: Inter Regular 18pt
- CTA: Montserrat SemiBold 22pt

**Iluminação:** ícones flat-design sem sombra fotográfica. Leve glow (15px, 20% opacity) sob o valor de cashback em verde — sugere "dinheiro voltando".

**Fundo:** cor sólida com 3% noise para evitar banding + textura sutil de grid (1px linhas, 5% opacity) evocando interface digital.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top-left: headline 2-linhas "PAGOU A CONTA / GANHOU {CASHBACK_PERCENT}%"
2. Centro-esquerda: ícones flat de contas (luz, água, internet, telefone) em fileira 4-up
3. Centro-direita: valor "{CURRENCY}{CASHBACK_VALUE}" em verde gigante com ícone de seta-curva apontando pra cima
4. Rodapé: CTA rosa-coral "{CTA_TEXT}" full-width
5. Sub-CTA textual: "{APP_NAME} — disponível na {STORE_TAG}"

**9:16 (vertical — ig_stories, fb_stories):**
- Safe zones: top 250px + bottom 250px
- Top 15-25%: Headline centralizada
- 25-50%: Ícones de contas em coluna vertical
- 50-75%: Valor cashback dominante, verde, centralizado
- 75-90%: CTA full-width rosa-coral
- 90-100%: tag "Disponível Android + iOS"

**16:9:** NÃO SUPORTADO. Hierarquia vertical do valor-cashback quebra em wide; usar banner horizontal dedicado.

## Prompt Template Nano Banana Pro

### Base (1:1 e 4:5)

```nano-banana-template
Create a fintech bill-pay reminder ad in {ASPECT_RATIO} aspect ratio for {APP_NAME}.

COMPOSITION (horizontal layout):
- Background: deep navy blue gradient from {BG_PRIMARY} to {BG_SECONDARY}, subtle 1px grid line texture at 5% opacity, 3% film grain
- Top-left quadrant: headline "{HEADLINE}" in white Montserrat Bold uppercase, 2 lines max, aligned left
- Center-left band: row of 4 flat-design bill icons (lightbulb, water drop, wifi symbol, phone), white line-art on navy, evenly spaced, 80px each
- Center-right: massive cashback value "{CURRENCY_SYMBOL}{CASHBACK_VALUE}" in {ACCENT} ultra-bold Anton style, with subtle green glow, small curved arrow icon pointing upward beside the number
- Sub-label under value: "de volta" or "{CASHBACK_LABEL}" in white semi-bold smaller text
- Bottom strip (20% height): full-width {CTA_BG} CTA button with white bold text "{CTA_TEXT}", clean typography, no icon inside
- Below CTA in small grey text: "{APP_NAME} - {STORE_TAG}"

STYLE:
- Clean fintech UI aesthetic, flat-design icons only, no photographic elements
- All text solid flat colors, correct spelling mandatory
- High contrast for mobile thumbnail legibility
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Cashback value
2. Headline
3. Bill icons
4. CTA button
5. App name tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 15-25%: Headline centered, white bold uppercase
- 25-50%: Bill icons in vertical column, 4 icons stacked, white flat
- 50-75%: Cashback value dominant, centered, green glow
- 75-90%: Full-width coral pink CTA button
- 90-100%: App name + store tag

Everything else (style, palette, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Nubank"` / `"PicPay"` |
| `PRODUCT_STYLE` | sim | `"fintech-modern"` | `"fintech-modern"` / `"playful-fintech"` |
| `PRODUCT_CATEGORY` | sim | `"fintech"` | `"fintech"` |
| `HEADLINE` | sim | — | `"PAGOU A CONTA\nGANHOU 5% DE VOLTA"` |
| `CASHBACK_VALUE` | sim | — | `"30"` |
| `CASHBACK_PERCENT` | não | — | `"5"` |
| `CASHBACK_LABEL` | não | `"de volta"` | `"de cashback"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` |
| `CTA_TEXT` | não | `"BAIXAR O APP"` | `"QUERO MEU CASHBACK"` |
| `STORE_TAG` | não | `"Android + iOS"` | `"App Store"` |
| `TONE` | sim | `"utility"` | `"utility"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (utilidade):**
```
Sua conta de luz virou desconto. 💡

No Nubank Ultravioleta você paga água, luz, internet e ainda recebe 5% de volta — todo mês, sem asterisco.

Baixa o app e ativa em 2 minutos.
```

**Primary Text — Variação B (economia anual):**
```
R$ 30 por mês em cashback nas contas da casa.

São R$ 360 por ano que saíam do seu bolso e agora voltam. Sem pegadinha, sem ponto extra — só cashback puro.
```

**Primary Text — Variação C (conveniência):**
```
Pagar conta é chato. Cashback na conta não é.

Agende todas as suas contas no app e receba de volta todo mês.
```

**Título do anúncio (headline):**
- A: `5% de cashback em contas`
- B: `Pague contas, receba de volta`
- C: `Seu boleto virou desconto`

## Variações A/B do Formato

1. **V1 — Verde-primário:** troca azul-navy por verde-dinheiro (#0B6E4F) + destaque em amarelo #FFD60A. Usar para apps focados em economia pessoal (PicPay, Inter).
2. **V2 — Ícones em cards:** cada ícone de conta dentro de um card arredondado com percentual de cashback individual (Luz 3%, Água 5%, Internet 7%). Mais informativo, menor visual impact.
3. **V3 — Photo + ícones:** mão segurando celular com tela do app em foco; ícones flutuando ao redor. Mais humano, mais difícil de aprovar em Taboola.

## Compliance (BR)

- **CDC:** percentual de cashback mostrado deve corresponder ao valor efetivamente creditado (sem letras miúdas escondendo teto mensal). Disclaimer "válido para planos elegíveis" em pós-processamento.
- **Meta Ads:** fintech exige domínio verificado e disclosure "Instituição de pagamento" no Ad Account.
- **BACEN:** não usar "conta bancária" se for apenas carteira digital — distinção regulatória importante.

## Export Specs

- Formato: PNG (preferido) ou JPG 90%, arquivos <1MB
- Color space: sRGB
- DPI: 72
- Nome do arquivo: `F297-{app-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicionar em overlay via Figma/Canva:
- Ícones das lojas (Google Play + App Store badges oficiais)
- Logo da marca em alta resolução
- QR code do app
- Termos legais "*Consulte condições no app"
- Selos regulatórios (BACEN, PIX)

## Erros Comuns

1. **Cashback value pequeno:** se o número não ocupa ≥30% da área central, o cérebro não ancora o valor. Aumentar tipograficamente.
2. **Ícones fotorreais:** mistura flat-UI com photo polui a hierarquia; manter tudo flat-design.
3. **CTA genérico ("Saiba mais"):** formato é lead-gen de app, CTA precisa ser transacional ("Baixar o App", "Ativar Cashback").
