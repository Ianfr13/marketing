---
id: F512
template_version: 2.0
name: Calculator / ROI Tool
category: Lead Generation & Interactive
subcategory: Personalized Value Calculation
industry: multi
ad_type: static
angles:
- personalizacao
- prova-numerica
- economia-potencial
- racional
- qualificacao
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
- lead-gen-qualificado
- saas-demo
- b2b-mid-funnel
- value-justification
- retargeting
avoid_for:
- audiencia-emocional-pura
- produto-baixo-ticket
- impulso-tofu
event_tags:
- fim-de-trimestre
- planejamento-fiscal
- launch-saas
- pricing-page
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
    name: Taboola Feed Thumbnail
    aspect: '16:9'
    pixels: 1200x628
  - id: gdn_billboard
    name: GDN Billboard
    aspect: '16:9'
    pixels: 970x250
  - id: gdn_half_page
    name: GDN Half Page
    aspect: '1:2'
    pixels: 300x600
  unsupported:
  - id: taboola_midarticle
    reason: Native — UI de calculadora não convence como editorial
  - id: gdn_leaderboard
    reason: 728x90 — UI de inputs não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — inviável
  - id: fb_right_column
    reason: Low-res desktop compromete leitura dos números
template_color_defaults:
  BG_PRIMARY: '#F3F4F6'
  TEXT_PRIMARY: '#111827'
  BORDER: '#E5E7EB'
  ACCENT: '#10B981'
  BADGE_TEXT: '#FFFFFF'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
---

# Calculator / ROI Tool

Anúncio estático que simula uma calculadora/planilha interativa — inputs preenchidos + resultado numérico em destaque + selo "você economiza/ganha X" + CTA "ver cálculo completo". Usar em mofu/bofu para leads qualificados que precisam justificar decisão com número.

## Psicologia

- **Racionalização numérica:** número específico ancora a decisão (ex: "R$ 2.847/ano") — o cérebro prefere precisão a estimativa vaga.
- **Endowment antecipado:** ver a economia já calculada gera sensação de "isso já é meu" — a perda de não adquirir se torna tangível.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cinza claro #F3F4F6 ou branco puro #FFFFFF (estética planilha/SaaS)
- Cards/inputs: branco com borda #E5E7EB 1px
- Resultado em destaque: verde #10B981 (ganho) ou azul #2563EB (economia neutra)
- Texto principal: cinza-escuro #111827
- Acento de destaque: verde #10B981 para número grande
- CTA: preto sólido #000000 com texto branco, OU azul #2563EB

**Tipografia:**
- Número-resultado: sans-serif monoespaçada ou tabular (JetBrains Mono Bold, Inter Tabular Bold), 72-96pt
- Rótulos de input: Inter Medium
- Headline/CTA: Inter Bold
- Micro-copy: Inter Regular 12pt

**Iluminação:** nenhuma — estética UI flat SaaS. Drop shadow sutil (2px blur, 8% opacidade) em cards ativos. Sem texturas ou granulação.

**Fundo:** solid ou subtle dotted grid (2% opacidade) — evoca planilha Excel/Sheets.

**Saturação:** paleta baixa saturação exceto pela cor do resultado (verde/azul vibrante).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline top (1-2 linhas): "Quanto você economiza com [produto]?"
2. Mini-form de 2-3 campos à esquerda (30% largura) com valores preenchidos exemplo
3. Seta ou símbolo "=" ligando form ao resultado
4. Grande número-resultado à direita-centro (55% largura, ocupa 40% altura): "R$ 2.847/ano"
5. Selo verde abaixo do número: "Economia estimada"
6. CTA retangular na base: "VER MEU CÁLCULO"
7. Logo + micro-copy no rodapé

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 8-18%: logo + headline 1 linha
- 18-45%: mini-form (3 campos empilhados, cada um com valor exemplo preenchido)
- 45-75%: número-resultado GIGANTE centralizado (verde vibrante) + rótulo "economia anual"
- 75-88%: selo "Economia estimada" + pequeno disclaimer
- 88-95%: CTA full-width

**16:9 (Taboola/GDN — wide):** suportado. Layout horizontal planilha-like: headline top-full-width, form à esquerda (30%), resultado grande ao centro (50%), CTA à direita (20%).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean SaaS-style ROI calculator mockup static ad in {ASPECT_RATIO} aspect ratio for "{PRODUCT_OR_SERVICE}".

COMPOSITION (horizontal layout):
- Background: very {BG_PRIMARY} with optional subtle 2% dotted grid pattern (spreadsheet aesthetic)
- Top (5-15%): headline "{HEADLINE}" in {TEXT_PRIMARY} bold sans-serif (Inter Bold), 1 to 2 lines, left-aligned
- Left column (20-70% height, 30% width): mini form with 3 stacked input cards, each a white rectangle with 1px light gray border {BORDER}, 8px rounded corners, containing:
  - Label in small gray text "{INPUT_LABEL_1}" / "{INPUT_LABEL_2}" / "{INPUT_LABEL_3}"
  - Pre-filled value in dark bold text "{INPUT_VALUE_1}" / "{INPUT_VALUE_2}" / "{INPUT_VALUE_3}"
- Middle divider: thin arrow or equals sign "=" in mid gray connecting form to result
- Right column (20-70% height, 55% width): gigantic result number "{RESULT_VALUE}" in vibrant {ACCENT}, tabular sans-serif bold (Inter Tabular Bold or JetBrains Mono Bold style), occupying 40 percent of image height
- Below result: solid green rounded pill badge with {BADGE_TEXT} bold text "{RESULT_LABEL}" (e.g. "Economia estimada / ano")
- Bottom (80-92%): rectangular CTA button {CTA_BG} with white bold uppercase text "{CTA_TEXT}"
- Bottom-left: small logo and micro-copy "{MICROCOPY}" in regular 12pt gray

STYLE:
- Clean SaaS product UI aesthetic, flat design, spreadsheet/dashboard feel
- Subtle drop shadow on cards only (2px blur, 8% opacity), no photographic lighting
- All text is solid flat colors with correct spelling mandatory
- Numbers are tabular-aligned, no commas misplaced
- Feels like a real interactive calculator the user could click
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Result number
2. Result label badge
3. Headline
4. Input form cards
5. CTA button
6. Logo and micro-copy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (8-18%): brand logo + 1-line headline "{HEADLINE}"
- Middle-upper (18-45%): 3 input cards stacked full-width, each with label and pre-filled value
- Middle (45-75%): gigantic centered result number "{RESULT_VALUE}" in vibrant green, with label "{RESULT_LABEL}" beneath in green pill badge
- Middle-lower (75-88%): small disclaimer micro-copy "{MICROCOPY}"
- Bottom (88-95%): full-width solid black CTA button with white bold uppercase text "{CTA_TEXT}"

Everything else (palette, card borders, typography rules) identical to base.
```

### Override 16:9 (Taboola / GDN Billboard)

```
Replace COMPOSITION with horizontal dashboard layout:
- Top (10-25%): headline "{HEADLINE}" full-width, left-aligned
- Left column (30%, 30-85% height): 3 stacked input cards
- Middle column (50%): gigantic result number "{RESULT_VALUE}" centered with green badge "{RESULT_LABEL}" below
- Right column (20%): vertically centered black CTA button with white bold text "{CTA_TEXT}"

Everything else identical to base. Ensure legibility at 628px height.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_OR_SERVICE` | sim | — | `"Creatina Douravita 300g"` |
| `HEADLINE` | sim | — | `"Quanto voce economiza com a assinatura trimestral?"` |
| `INPUT_LABEL_1` | sim | — | `"Dose diaria (g)"` |
| `INPUT_VALUE_1` | sim | — | `"5 g"` |
| `INPUT_LABEL_2` | sim | — | `"Meses de uso continuo"` |
| `INPUT_VALUE_2` | sim | — | `"12 meses"` |
| `INPUT_LABEL_3` | sim | — | `"Plano atual"` |
| `INPUT_VALUE_3` | sim | — | `"Avulso"` |
| `RESULT_VALUE` | sim | — | `"R$ 2.847"` |
| `RESULT_LABEL` | sim | `"Economia estimada / ano"` | `"Economia estimada / ano"` |
| `CTA_TEXT` | sim | `"VER MEU CALCULO"` | `"CALCULAR MINHA ECONOMIA"` |
| `MICROCOPY` | sim | `"*baseado em preço medio avulso 2026"` | `"*baseado em preço medio avulso 2026"` |
| `TONE` | sim | `"rational-clear"` | `"rational-clear"` / `"saas-minimalist"` |
| `PRODUCT_CATEGORY` | sim | `"roi-calculator"` | `"roi-calculator"` / `"savings-tool"` |
| `PRODUCT_STYLE` | sim | `"saas-dashboard"` | `"saas-dashboard"` / `"spreadsheet-flat"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `PALETTE_VARIANT` | não | `"green-gain"` | `"green-gain"` / `"blue-neutral"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (racional):**
```
Calculamos: quem compra avulso gasta R$ 2.847 a mais por ano do que quem assina trimestralmente.

Não é promoção. É matemática de volume.

Faz o cálculo com os SEUS números no link. Se valer a pena, você muda. Se não, você ficou sabendo.
```

**Primary Text — Variação B (urgência numérica):**
```
R$ 2.847.

É quanto um cliente médio da Douravita deixa na mesa por ano quando compra avulso.

A calculadora leva 20 segundos e te mostra o número SEU. Link na bio.
```

**Primary Text — Variação C (direta):**
```
Assinatura trimestral = mesma creatina, mesmo multi, 28% mais barato. Simples.
Calculadora no link pra ver o número com seus dados.
```

**Título do anúncio (headline):**
- A: `Calcule sua economia em 20s`
- B: `Você perde R$ 2.847/ano?`
- C: `Calculadora de economia`

## Variações A/B do Formato

1. **V1 — Azul Neutro:** trocar verde #10B981 por azul #2563EB para resultado. Tom mais "saas-corporativo", melhor em B2B ou finance. Preserva racionalidade sem parecer vendido.
2. **V2 — Comparativo Lado a Lado:** duas colunas de resultado — "Plano Atual" vs "Com Douravita". Mais visual, performa melhor em audiência que precisa de contraste explícito.
3. **V3 — Calculadora Tipo Planilha Completa:** mostrar mini-planilha com 5-7 linhas detalhadas + total no fundo. Performa em audiência B2B/analítica; pior em cold audience.

## Compliance (BR)

- **Meta Ads — Dados Verificáveis:** se o ad promete número específico ("economize R$ 2.847"), Meta pode exigir prova de que a landing efetivamente calcula esse valor. Landing deve ter calculadora funcional, senão = anúncio enganoso.
- **CDC + Propaganda:** valores exibidos devem ser atingíveis no cenário declarado nos inputs. Incluir disclaimer "*estimativa baseada em X hipóteses" no fine print.
- **LGPD:** se a calculadora coleta e-mail antes do resultado, opt-in explícito. Se coleta depois, CTA deve ser claro que há captura de lead.

## Export Specs

- Formato: PNG (preservar nitidez de números e bordas) ou JPG 95% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F512-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay (Figma/Canva):
- Seta/ícone dentro do CTA
- Cursor/dedo apontando para campo ou resultado
- Logo da marca em miniatura
- Fine print jurídico ("*estimativa, resultado pode variar")
- URL curto
- Selos (LGPD-compliant, SSL seal)

## Erros Comuns

1. **Número genérico/aproximado:** "economize centenas de reais" performa 50% pior que "economize R$ 2.847". Precisão aumenta conversão — usar valor final específico, não faixa.
2. **Inputs em branco:** se os campos aparecem vazios no anúncio, o usuário não entende o que a calculadora faz. SEMPRE mostrar valores exemplo pré-preenchidos.
3. **CTA "comprar":** CTA deve ser sobre o cálculo ("calcular", "ver meu resultado"), não sobre a compra. Se CTA promete cálculo mas leva direto ao checkout = reprovação + CPA alto.
