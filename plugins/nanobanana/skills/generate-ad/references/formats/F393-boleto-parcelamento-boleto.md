---
id: F393
template_version: 2.0
name: Boleto / Parcelamento Boleto
category: Brasil & LATAM
subcategory: Payment / Accessibility
industry: multi
ad_type: static
angles:
- acessibilidade
- inclusao-financeira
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
- audiencia-unbanked
- audiencia-55-plus
- ticket-medio-alto
- baixa-aprovacao-cartao
avoid_for:
- produto-impulso
- checkout-instantaneo
- digital-only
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
    reason: Native — ícone de boleto com código de barras quebra editorial
  - id: taboola_midarticle
    reason: Native — parece retail
  - id: yt_masthead
    reason: 16:9 wide — código de barras + produto não equilibram
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para boleto + produto + parcelas
  - id: gdn_mobile_banner
    reason: 320x50 — não cabem os elementos essenciais
  - id: fb_right_column
    reason: Low-res — código de barras ilegível
template_color_defaults:
  BG_PRIMARY: '#FAFAFA'
  TEXT_PRIMARY: '#1E40AF'
  CTA_BG: '#1E40AF'
  BG_PRIMARY_2: '#059669'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, soft studio lighting
  from top-left at 45 degrees, minimal specular highlights, soft drop shadow beneath
  at 45 degrees with 18% opacity blur, product straight on
---

# Boleto / Parcelamento Boleto

Anúncio estático que destaca pagamento via boleto bancário, com foco em parcelamento no boleto (3x, 6x, 12x) para ticket médio-alto. Usar para audiência unbanked, público 55+ que prefere boleto, e produtos de ticket acima de R$ 300 que se beneficiam de parcelamento acessível.

## Psicologia

- **Acessibilidade sem cartão:** 30% dos brasileiros não têm cartão de crédito — o boleto abre o funil pra esse público inteiro.
- **Percepção de parcelamento suave:** boleto parcelado é mentalmente processado como "pagar aos poucos sem dever banco" — menos ansiedade que cartão rotativo.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco off-white (#FAFAFA) ou azul bancário claro (#EFF6FF)
- Texto principal: preto antracite (#111111)
- Destaque parcelamento: azul bancário (#1E40AF)
- Ícone boleto (código de barras): preto sobre branco
- Acento confiança: verde sucesso (#059669) para selos
- CTA: azul bancário (#1E40AF) com texto branco

**Tipografia:**
- Headline: Inter Bold / Montserrat Bold caixa alta
- Parcelas "3x R$ 49,90": sans-serif ultra-bold condensada (Anton)
- Body/CTA: Inter SemiBold
- Código de barras: monospace / system

**Iluminação do produto:** key light soft a 45° vinda do topo-esquerda, difusa, aparência "confiável-bancária". Specular discreto. Drop shadow: ângulo 45°, blur 25px, preto 18% opacidade.

**Fundo:** cor sólida bank-clean sem textura, ou com leve textura papel (0.5% noise) sugerindo nota fiscal/boleto impresso.

**Saturação:** baixa — paleta bancária/papel, cores calmas que passam formalidade.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top (10%): tarja cinza claro com texto "BOLETO BANCÁRIO" + ícone pequeno de boleto à esquerda
2. Produto hero centro-esquerda (35% da largura)
3. Centro-direita: parcelamento gigante "3x R$ 49,90" em azul bancário
4. Subtexto "ou R$ 149 à vista no boleto" abaixo
5. Ilustração estilizada de um código de barras horizontal abaixo do preço (flat, sem detalhes)
6. Headline top-left bold
7. CTA base azul: "GERAR BOLETO AGORA"
8. Micro-texto: "Sem cartão • Sem juros • Aprovação em até 2 dias úteis"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px / bottom 250px
- Top (10-20%): Headline + ícone boleto
- 20-50%: Produto hero centralizado
- 50-75%: Parcelamento dominante + código de barras ilustrativo abaixo
- 75-88%: CTA full-width azul
- 88-100%: Trust microtexto

**16:9:** NÃO SUPORTADO. Produto + ícone boleto + parcelas não se distribuem bem em wide. Usar F391 (PIX) ou F126 (Payment Trust Card) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Boleto Payment ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with very subtle paper texture (0.5% noise), zero banding, banking-document aesthetic
- Top strip (10% of image height): light gray horizontal banner with a small flat icon of a boleto document (rectangular paper with barcode lines) on the left and bold dark navy text "BOLETO BANCÁRIO" on the right, Inter Bold style
- Center-left (35% width): {HERO_SCENE}
- Center-right: massive parcelamento text "{INSTALLMENT_COUNT}x {CURRENCY_SYMBOL}{INSTALLMENT_VALUE}" in {TEXT_PRIMARY} ultra-bold condensed sans-serif (Anton style), occupying 28% of image height
- Just below: smaller text "ou {CURRENCY_SYMBOL}{FULL_PRICE} à vista no boleto" in medium gray
- Below that: a stylized flat horizontal barcode illustration (black vertical lines on white), about 50% of width, abstract and simple, not trying to be a real barcode
- Top-left: headline "{HEADLINE}" in bold dark navy uppercase, Inter Bold, max 2 lines
- Bottom center: deep navy blue rectangular CTA button {CTA_BG} with bold white text "{CTA_TEXT}" (e.g. GERAR BOLETO AGORA)
- Thin bottom strip: small {BG_PRIMARY_2} text "Sem cartão • Sem juros • Aprovação em 2 dias úteis"

STYLE:
- Bank-formal, trust-first aesthetic, high contrast, clean
- All text elements use solid flat colors with correct spelling mandatory
- Only the product has photographic lighting — all UI elements are flat
- Barcode illustration is stylized and flat, not photorealistic
- Feels official, accessible, unintimidating
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Parcelamento headline
3. Full price line
4. Boleto top strip
5. CTA
6. Barcode illustration
7. Trust microtext (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): headline + small boleto icon
- Middle-upper (20-50%): product hero centered, enlarged, soft lighting
- Middle-lower (50-75%): parcelamento dominant center, full-price line below, stylized barcode illustration under
- Lower (75-88%): CTA button full-width deep navy
- Bottom strip: green trust microtext

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Multivitamínico Douravita 60 cápsulas"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"clean white bottle with gold accents, 60 capsules"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"everyday"` |
| `INSTALLMENT_COUNT` | sim | — | `"3"` (número de parcelas no boleto) |
| `INSTALLMENT_VALUE` | sim | — | `"49,90"` |
| `FULL_PRICE` | sim | — | `"149"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` |
| `HEADLINE` | sim | — | `"AGORA TAMBÉM\nNO BOLETO"` |
| `TONE` | sim | `"trust"` | `"trust"` / `"accessible"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"GERAR BOLETO AGORA"` | `"COMPRAR NO BOLETO"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (acessibilidade):**
```
Sem cartão? Sem problema.

Agora você parcela o Multivitamínico Douravita em até 3x no boleto, sem juros.

✅ 3x de R$ 49,90 (ou R$ 149 à vista)
✅ Sem cartão, sem Serasa, sem análise de crédito
✅ Aprovação em até 2 dias úteis

Compra segura, no seu ritmo.
```

**Primary Text — Variação B (público 55+):**
```
Muita gente prefere boleto. A gente entende.

Por isso, liberamos parcelamento em boleto pro Multivitamínico Douravita — 3x de R$ 49,90 sem juros.

Você gera o boleto no site, paga no banco ou no app, e o produto sai pra entrega assim que compensar.
```

**Primary Text — Variação C (direta):**
```
3x de R$ 49,90 no boleto. Sem juros. Sem cartão.

Multivitamínico Douravita 60 cápsulas.

Link na bio pra gerar o boleto.
```

**Título do anúncio (headline):**
- A: `3x R$ 49,90 no boleto sem juros`
- B: `Sem cartão? Parcele no boleto`
- C: `Agora também no boleto`

## Variações A/B do Formato

1. **V1 — Estilo Nota Fiscal:** fundo bege papel + tipografia com aparência datilografada no topo ("COMPROVANTE DE OFERTA"). Percebido como "oficial/bancário" — ideal para público 55+.
2. **V2 — Selo "Sem Análise de Crédito":** adicione badge verde grande "APROVAÇÃO SEM ANÁLISE DE CRÉDITO" no canto superior direito. Funciona como forte hook para unbanked.
3. **V3 — Comparação 3 Formas de Pagamento:** mini-ícones PIX + Cartão + Boleto alinhados, cada um com preço/parcelas. Boleto em destaque. Útil para público que compara antes de decidir.

## Compliance (BR)

- **CDC Art. 31:** as condições de parcelamento (juros, taxas, prazos, valor total a prazo) precisam estar claramente apresentadas. Se houver juros no boleto parcelado, informar taxa efetiva.
- **Bacen Circular 3.598:** boleto gerado precisa seguir padrão FEBRABAN — mas isso é backend; o ad só faz a promessa.
- **Meta Ads:** aprovação estável. Evitar claims como "aprovação garantida" se houver qualquer análise.
- **Produto saúde (Douravita):** claim no pagamento/parcelamento, nunca em efeito.

## Export Specs

- Formato: PNG (preferido) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F393-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Ícone de seta dentro do CTA
- QR code (se aplicar)
- Logo da marca em miniatura
- Termos legais ("*sujeito a compensação bancária em 1-2 dias úteis")
- URL / short link
- Selos ANVISA / ABNT / FEBRABAN
- Banner real de código de barras (se quiser substituir a versão stylized)

## Erros Comuns

1. **Parcelamento com juros escondidos:** se o "3x sem juros" depende de ticket mínimo ou tem taxa de boleto embutida, revele — reclamação no PROCON é frequente.
2. **Claim "aprovação instantânea":** boleto NUNCA é instantâneo (precisa compensar). Usar sempre "aprovação em 2 dias úteis" para evitar quebra de expectativa e ticket de SAC.
3. **Código de barras realista:** IA tende a gerar um barcode que parece real mas não é. Manter stylized e flat no ad; o boleto real vem no email.
