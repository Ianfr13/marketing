---
id: F152
template_version: 2.0
name: ROI Calculator Card
category: SaaS & B2B
subcategory: Prova de Valor Quantitativa
industry: multi
ad_type: static
angles:
- roi
- economia
- autoridade
- racional
- prova-quantitativa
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
- b2b
- saas
- lead-gen
- decisao-racional
- executivos
avoid_for:
- impulso-compra
- emocional-puro
- audiencia-jovem-casual
event_tags:
- fiscal-year-end
- budget-planning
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
  - id: taboola_feed_square
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_midarticle
    name: Taboola Midarticle
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: ig_reels_cover
    reason: Formato racional nao combina com logica de Reels
  - id: yt_masthead
    reason: 16:9 wide distorce layout de calculadora
  - id: gdn_leaderboard
    reason: 728x90 — sem espaco para valores e formula
  - id: gdn_mobile_banner
    reason: 320x50 — impossivel
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — numeros ficam ilegiveis
template_color_defaults:
  BG_PRIMARY: '#FAFAFA'
  BG_SECONDARY: '#EFF6FF'
  TEXT_PRIMARY: '#1E3A8A'
  BORDER: '#FFFFFF'
  BORDER_2: '#E5E7EB'
  ACCENT: '#6B7280'
  ACCENT_2: '#1E3A8A'
  ACCENT_3: '#F97316'
  BG_PRIMARY_2: '#D1FAE5'
  BG_SECONDARY_2: '#065F46'
  CTA_BG: '#1E3A8A'
  CTA_TEXT: '#FFFFFF'
---

# ROI Calculator Card

Anuncio estatico que simula uma mini-calculadora de retorno: input (custo atual/tempo gasto) + operador + output (economia ou retorno com a solucao). Usar para B2B, SaaS, servicos de alto ticket ou categorias de consumo onde o valor so se revela via conta na ponta do lapis.

## Psicologia

- **Provar com numero, nao com promessa:** um numero concreto ("R$12.400/ano") e 3x mais convincente que um adjetivo ("muita economia"). O cerebro processa valor numerico como quase-fato.
- **Efeito dotacao por antecipacao:** quando a calculadora mostra "voce perde X", o usuario ja sente como se tivesse perdido — criar senso de urgencia para parar o sangramento.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco off (#FAFAFA) ou azul-pastel claro (#EFF6FF)
- Painel calculadora: branco puro (#FFFFFF) com borda 1px (#E5E7EB)
- Labels de input: cinza medio (#6B7280)
- Numeros input: azul dark (#1E3A8A) bold
- Operador (sinal matematico): laranja (#F97316) ou vermelho (#EF4444)
- Resultado final: verde (#10B981) em bloco destacado com fundo menta (#D1FAE5)
- CTA: azul (#1E3A8A) com texto branco, ou verde se contexto positivo

**Tipografia:**
- Headline: Montserrat Bold 36pt caixa alta
- Labels: Inter Medium 18pt
- Numeros input: Roboto Mono Bold 48pt (mono para alinhar)
- Operador: Montserrat Black 72pt
- Resultado: Montserrat Black 64pt (maior elemento)
- Unidade ("/mes", "/ano"): Inter Regular 20pt
- CTA: Montserrat Bold 22pt

**Iluminacao:** formato e flat/UI, nao fotografico. Nenhuma luz dura. Drop shadow sutil no painel: angulo 90°, blur 20px, opacidade 15%.

**Fundo:** cor solida com 3% noise. Painel calculadora com bordas arredondadas 16px, sombra externa suave para flutuar.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline topo (max 7 palavras): "{HEADLINE_ROI}"
2. Painel central branco flutuante (85% largura) com:
   - Linha 1: label "{LABEL_A}" + numero "{VALUE_A}"
   - Linha 2: operador (sinal X ou -) + label "{LABEL_B}" + numero "{VALUE_B}"
   - Linha divisoria horizontal
   - Linha 3: resultado em bloco menta destacado: label "{RESULT_LABEL}" + numero "{RESULT_VALUE}" gigante
3. Subcopy abaixo do painel (max 10 palavras): "{SUB_COPY}"
4. CTA retangular base: "{CTA_TEXT}"

**9:16 (vertical — ig_stories, fb_stories):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: Headline
- 12-85%: Painel calculadora full-width, cada linha com altura maior para mobile, resultado ainda dominante no bottom
- 85-92%: Subcopy
- 92-100%: CTA full-width

**16:9:** NAO SUPORTADO. Calculadora empilhada verticalmente nao traduz pra wide. Para wide, usar F153 (ROI Horizontal Infographic).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean ROI Calculator Card ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, financial infographic style.

COMPOSITION (centered floating calculator panel):
- Background: {BG_PRIMARY} or {BG_SECONDARY} with subtle 3% grain, no banding
- Top 12%: Headline "{HEADLINE_ROI}" centered in Montserrat Bold uppercase {TEXT_PRIMARY}, max 7 words
- Central 65% height: floating white card {BORDER} with 16px rounded corners, 1px {BORDER_2} border, soft drop shadow at 90 degrees with 15% opacity 20px blur
- Inside panel row 1: label "{LABEL_A}" on left in Inter Medium 18pt {ACCENT}, value "{VALUE_A}" on right in Roboto Mono Bold 48pt {ACCENT_2}
- Inside panel row 2: operator symbol ("X" or "-" or "/") in Montserrat Black 72pt {ACCENT_3} on left, label "{LABEL_B}" and value "{VALUE_B}" following
- Horizontal divider 1px gray below row 2
- Inside panel bottom row (highlighted): mint green background {BG_PRIMARY_2} strip, label "{RESULT_LABEL}" in Inter Medium 18pt {BG_SECONDARY_2}, result "{CURRENCY_SYMBOL}{RESULT_VALUE}" in Montserrat Black 64pt {BG_SECONDARY_2}, with unit suffix "{UNIT}" in Inter Regular 20pt next to it
- Below panel: subcopy "{SUB_COPY}" in Inter Regular 16pt medium gray, centered, max 10 words
- Bottom 8%: {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}"

STYLE:
- Clean SaaS / fintech calculator aesthetic, numerical and trustworthy
- Flat UI throughout, no photographic elements (this is pure infographic)
- Monospace for numbers ensures visual alignment and credibility
- All text with correct spelling mandatory, numbers properly formatted
- Mobile-first legibility at thumbnail scale
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Result row with mint highlight and big number
2. Operator and input rows
3. Headline
4. CTA
5. Subcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical expanded panel:
- Safe zones: avoid top 250px and bottom 250px
- Top 12%: Headline centered
- 12-85%: calculator panel full-width with taller rows, operator row visually dominant, result row at bottom with mint highlight and extra-large number
- 85-92%: subcopy centered
- 92-100%: full-width CTA

Everything else (style, palette, typography, numeric alignment rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Plano Douravita Prime"` |
| `HEADLINE_ROI` | sim | — | `"QUANTO VOCE ECONOMIZA EM 12 MESES"` |
| `LABEL_A` | sim | — | `"Gasto avulso mensal"` |
| `VALUE_A` | sim | — | `"R$89"` |
| `LABEL_B` | sim | — | `"Plano mensal"` |
| `VALUE_B` | sim | — | `"R$79"` |
| `RESULT_LABEL` | sim | — | `"VOCE ECONOMIZA EM 1 ANO"` |
| `RESULT_VALUE` | sim | — | `"120"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `UNIT` | nao | `"/ano"` | `"/ano"` / `"/mes"` / `"em horas"` |
| `SUB_COPY` | nao | `"*baseado em compra recorrente 12 meses"` | `"*valores sem frete"` |
| `CTA_TEXT` | sim | `"ASSINAR AGORA"` | `"CALCULAR MEU CASO"` |
| `TONE` | sim | `"rational-trustworthy"` | `"rational-trustworthy"` / `"urgent-savings"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"premium"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` / `"saas"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (racional direta):**
```
R$99 x 12 = R$1.188 (compra avulsa)
R$79 x 12 = R$948 (Plano Prime)

Diferenca: R$240 no ano. Mais frete gratis todo mes.

Assinar e voltar pra vida e mais barato que lembrar de comprar.
```

**Primary Text — Variação B (provocativa):**
```
Se voce ja compra a mesma creatina 3 meses seguidos, voce ja e assinante — so que pagando mais.

Plano Prime: R$79/mes + frete gratis + brinde trimestral. Economia de R$240 por ano.

Cancele quando quiser.
```

**Primary Text — Variação C (focada em beneficio):**
```
R$240 por ano + frete gratis + um brinde a cada 3 meses + nunca mais ficar sem pote.

E R$79/mes no Prime. Cancele quando quiser.

A matematica ta ai no card.
```

**Título do anuncio (headline):**
- A: `R$240/ano de economia`
- B: `A conta do Plano Prime`
- C: `Assinar paga mais barato`

## Variações A/B do Formato

1. **V1 — Hours Saved (B2B):** substituir "R$" por "horas" — calcular quantas horas/mes a solucao economiza. Ideal para SaaS de produtividade.
2. **V2 — Before/After Pie Chart:** adicionar mini-grafico de pizza ao lado do resultado mostrando "gasto antigo" vs "gasto novo". Mais visual, CTR maior.
3. **V3 — Comparacao 3 Opcoes:** tres linhas (pior, medio, melhor caminho) com tres resultados. Forca decisao visual entre opcoes.

## Compliance (BR)

- **CDC Art. 37:** os numeros da calculadora devem refletir situacoes reais praticadas. Numeros inflados sao propaganda enganosa. Incluir disclaimer "*baseado em..." e obrigatorio quando ha premissas.
- **Meta Ads:** formato racional com numero grande tem aprovacao facil. Evitar "GARANTIA DE RESULTADO" — Meta bloqueia promessa absoluta.
- **Produto saude (Douravita):** calculadora de economia financeira e ok; calculadora de resultado corporal ("voce perde X kg") e bloqueada por ANVISA. Limitar a dinheiro/tempo.

## Export Specs

- Formato: PNG (preferido, numeros nitidos) — JPG compressa demais em digitais
- Color space: sRGB
- Peso max: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F152-{produto-slug}-roi-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo nao deve tentar gerar estes elementos — adicionar em overlay via Figma:
- Seta/icone do botao CTA
- Logo da marca em miniatura
- Disclaimer de premissas em fonte pequena
- URL para calculadora interativa
- QR code
- Selos de auditoria / certificacao

## Erros Comuns

1. **Numeros redondos suspeitos:** R$1.000 ou R$500 redondo demais soam inventados. Preferir R$1.247 ou R$489 — precisao passa credibilidade.
2. **Formula incompleta:** se o usuario nao consegue reconstruir a conta (A - B = C), a calculadora perde autoridade. Sempre deixar operador visivel.
3. **Resultado sem unidade:** "240" sem "R$/ano" cria duvida. Unidade e obrigatoria em todo numero.
