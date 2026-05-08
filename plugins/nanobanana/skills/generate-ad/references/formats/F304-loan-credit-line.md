---
id: F304
template_version: 2.0
name: Loan / Credit Line
category: Finance
subcategory: Credit & Loans
industry: finance
ad_type: static
angles:
- acessibilidade
- rapidez
- conveniencia
- taxa-baixa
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
- lead-gen
- retargeting
avoid_for:
- premium-luxo
- conservative-audience
event_tags:
- tax-season
- end-of-month
- holiday-season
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
    reason: Native — empréstimo com taxa chamativa viola diretriz
  - id: taboola_midarticle
    reason: Native — similar
  - id: yt_masthead
    reason: Crédito em 16:9 exige fine print que Masthead não comporta
  - id: gdn_mobile_banner
    reason: 320x50 sem espaço para CET obrigatório
template_color_defaults:
  BG_PRIMARY: '#6D28D9'
  BG_SECONDARY: '#8B5CF6'
  ACCENT: '#FFD60A'
  BG_PRIMARY_2: '#E94560'
  CTA_TEXT: '#FFFFFF'
---

# Loan / Credit Line

Anúncio estático de empréstimo ou linha de crédito com valor e taxa destacados. Usar para BOFU de fintech de crédito ou MOFU de bancos digitais — sempre com CET visível por compliance.

## Psicologia

- **Ancoragem de taxa:** ver "1,99% a.m." ao lado de "cheque especial 8%" cria contraste emocional imediato.
- **Conveniência:** "dinheiro em 5 minutos" reduz fricção percebida vs banco tradicional.

## Visual DNA

**Paleta:** Fundo roxo-fintech (#8B5CF6) ou gradiente (#6D28D9 → #8B5CF6); taxa em amarelo (#FFD60A); texto branco (#FFFFFF); CTA preto (#0A0A0A) ou rosa-coral (#E94560).

**Tipografia:** Headline Montserrat Bold 40pt caps; Taxa Anton Black numérico gigante; Body Inter Regular 18pt; CTA Montserrat SemiBold 22pt.

**Iluminação:** nota de dinheiro ou stack de cédulas com leve specular dourado; glow sutil verde-neon sob o valor liberado. Flat-UI icons para prazo/parcelas.

**Fundo:** gradiente + 3% noise; pattern sutil de símbolos monetários 4% opacity.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal):**
1. Top-left: headline "{HEADLINE}" 2 linhas
2. Centro-esquerda: valor liberado "{CURRENCY}{LOAN_AMOUNT}" em branco/amarelo gigante
3. Centro-direita: taxa "{INTEREST_RATE}% a.m." em amarelo destacado
4. Meio: ícones de parcelamento "{INSTALLMENTS}x" + prazo
5. Rodapé: CTA full-width + linha CET "CET: {CET_VALUE}% a.a."

**9:16 (vertical):**
- Top 15%: headline
- 15-45%: valor liberado dominante
- 45-70%: taxa + parcelas
- 70-85%: CTA
- 85-100%: CET obrigatório + tag BACEN

**16:9:** NÃO SUPORTADO. CET obrigatório + valor + parcelas não cabem em 628px de altura sem parecer SPAM; usar F303 (institucional) em masthead.

## Prompt Template Nano Banana Pro

### Base (1:1 e 4:5)

```nano-banana-template
Create a personal loan / credit line ad in {ASPECT_RATIO} aspect ratio for {LENDER_NAME}.

COMPOSITION (horizontal layout):
- Background: vibrant fintech purple gradient from {BG_PRIMARY} to {BG_SECONDARY}, subtle monetary symbol pattern at 4% opacity, 3% film grain
- Top-left: headline "{HEADLINE}" in white Montserrat Bold uppercase, 2 lines
- Center-left: massive loan amount "ATÉ {CURRENCY_SYMBOL}{LOAN_AMOUNT}" in white Anton-style bold, occupies 35% height
- Center-right: interest rate "{INTEREST_RATE}% a.m." in {ACCENT} highlighted rectangle, bold numerals
- Middle horizontal band: 3 flat icons (calendar for prazo, stack of bills for parcelas, lightning for speed) with labels: "{INSTALLMENTS}x", "{LOAN_TERM} meses", "em {APPROVAL_TIME}"
- Bottom strip: CTA full-width {BG_PRIMARY_2} button with white bold text "{CTA_TEXT}"
- Just under CTA: small white line "CET: {CET_VALUE}% a.a. - {LENDER_NAME} - BACEN autorizado"

STYLE:
- Fintech promotional aesthetic, bright and accessible, flat-design icons only
- Loan amount and rate are heroes
- All text solid flat, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Loan amount
2. Interest rate
3. Headline
4. Installment info
5. CTA
6. CET compliance line

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 15%: Headline centered
- 15-45%: Loan amount dominant centered
- 45-70%: Interest rate + installment icons stacked
- 70-85%: Coral CTA full-width
- 85-100%: CET line + BACEN tag

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `LENDER_NAME` | sim | — | `"Creditas"` / `"Nubank"` |
| `PRODUCT_STYLE` | sim | `"fintech-bright"` | `"fintech-bright"` |
| `PRODUCT_CATEGORY` | sim | `"loan"` | `"loan"` / `"credit-line"` |
| `HEADLINE` | sim | — | `"CRÉDITO NA HORA\nSEM BUROCRACIA"` |
| `LOAN_AMOUNT` | sim | — | `"30.000"` |
| `INTEREST_RATE` | sim | — | `"1,99"` |
| `INSTALLMENTS` | sim | — | `"48"` |
| `LOAN_TERM` | não | — | `"48"` |
| `APPROVAL_TIME` | não | `"5 minutos"` | `"1 minuto"` |
| `CET_VALUE` | sim | — | `"26,8"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` |
| `CTA_TEXT` | não | `"SIMULAR AGORA"` | `"PEGAR MEU LIMITE"` |
| `TONE` | sim | `"accessible"` | `"accessible"` / `"urgent"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (rapidez):**
```
Até R$ 30.000 em 5 minutos no seu CPF.

Sem fila, sem analista, sem "precisa levar documento".

Taxa a partir de 1,99% ao mês. Simula em 60 segundos.
```

**Primary Text — Variação B (comparação):**
```
No banco: 3 semanas, 4 ligações, taxa que ninguém explica.
Aqui: 5 minutos, taxa clara, dinheiro na conta hoje.

Simula sem afetar score.
```

**Primary Text — Variação C (direta):**
```
Limite pré-aprovado. Sem fiador. Sem garantia.

Se você tem CPF limpo, tem crédito aqui.
```

**Título do anúncio (headline):**
- A: `R$ 30k em 5 minutos`
- B: `Taxa a partir de 1,99% a.m.`
- C: `Crédito sem análise humana`

## Variações A/B do Formato

1. **V1 — Verde-Aprovado:** fundo verde (#10B981) sugerindo "pré-aprovado". Funciona para retargeting de quem já simulou.
2. **V2 — Split Comparação:** lado esquerdo "No banco: 20 dias" / lado direito "Aqui: 5 min". Ancoragem explícita.
3. **V3 — Slider de valor:** ilustração de slider de valor + taxa recalculando. Mais interativo visualmente mas complexidade +1.

## Compliance (BR)

- **BACEN Res. 4.881:** obrigatório exibir CET (Custo Efetivo Total) em toda peça de crédito — percentual anual, não mensal isolado.
- **Meta Ads:** categoria "Serviços financeiros — Crédito" exige domínio verificado + endereço comercial.
- **Lei 14.181 (superendividamento):** evitar linguagem que incite crédito impulsivo ("use como quiser"); substituir por "para seu projeto".

## Export Specs

- Formato: PNG (preferido) ou JPG 90%, <1MB
- Color space: sRGB
- DPI: 72
- Nome do arquivo: `F304-{lender-slug}-{amount}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- CET completo em fine print legal
- Logo BACEN (institucional)
- Número de processo SEP
- Disclaimer "Sujeito a análise de crédito"
- CNPJ do lender

## Erros Comuns

1. **Taxa mensal em destaque sem CET anual:** reprova no BACEN + Meta; sempre exibir CET anual mesmo que menor.
2. **Valor liberado sem "até":** promessa de X pra todo mundo reprova; sempre "ATÉ R$ 30.000".
3. **CTA tipo "Pegue o dinheiro agora":** incentiva crédito impulsivo — usar "Simular", "Calcular", "Ver meu limite".
