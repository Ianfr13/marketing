---
id: F344
template_version: 2.0
name: Price vs. Value Comparison
category: Educação
subcategory: EdTech, Courses & Coaching
industry: education
ad_type: static
angles:
- ancoragem
- roi
- comparison
- valor-percebido
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- objection-handling
- retargeting
- high-ticket
avoid_for:
- impulse-buy
- cold-audience-ampla
- b2c-baixo-ticket
event_tags:
- launch
- evergreen
- cohort-open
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
  - id: taboola_feed_square
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: 16:9 — split vertical não acomoda em wide
  - id: taboola_midarticle
    reason: 16:9 — perde comparação lado-a-lado
  - id: yt_masthead
    reason: 16:9 — two-column price layout perde hierarquia
  - id: gdn_leaderboard
    reason: 728x90 — preços lado-a-lado ilegíveis
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — comparação perde leitura
template_color_defaults:
  BG_PRIMARY: '#0F172A'
  BORDER: '#D4AF37'
  BG_PRIMARY_2: '#1E293B'
  BG_PRIMARY_3: '#059669'
  BG_SECONDARY: '#10B981'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
---

# Price vs. Value Comparison

Anúncio estático com layout dividido em duas colunas: de um lado o PREÇO do curso (baixo, destacado), do outro o VALOR potencial do resultado (alto — ganho de tempo, de saúde, de renda). Usar em BOFU para destravar objeção de preço: o prospect vê que paga X mas leva 10X em retorno, reenquadrando a compra como investimento.

## Psicologia

- **Ancoragem de valor alto, preço relativamente pequeno:** apresentar o retorno antes do preço força comparação favorável — o número do curso parece pequeno comparado ao que ele representa.
- **ROI visível:** transformar conhecimento em números concretos (meses de vida extra, reais economizados, clientes ganhos) ativa raciocínio racional + afeta prospect cético.

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul-marinho profundo #0F172A com divisória vertical sutil no centro
- Coluna esquerda (PREÇO): fundo cinza-grafite #1E293B + texto branco
- Coluna direita (VALOR): fundo verde-esmeralda gradient (#059669 → #10B981) + texto branco
- Divisória central: barra vertical dourada #D4AF37 fina com ícone "vs" ou "=" central
- Preço: Montserrat Black 100-140pt branco
- Valor (número): Montserrat Black 100-140pt branco (maior ou igual ao preço)
- CTA: coral #E94560 ou amarelo #FFD60A

**Tipografia:**
- Labels de coluna ("VOCÊ INVESTE" / "VOCÊ GANHA"): Inter SemiBold caixa alta 22-28pt
- Números: Montserrat Black condensed 100-140pt
- Descrição do valor ("em renda extra / em anos de autonomia"): Inter Medium 20-26pt
- Headline: Montserrat Bold caixa alta 44-56pt
- CTA: Montserrat Bold caixa alta 28pt

**Iluminação:** sem produto físico — formato tipográfico + geométrico. Divisória central com leve brilho dourado. Blocos laterais podem ter micro-gradient interno para suavizar.

**Fundo:** azul-marinho sólido com **4% noise**. Opcional: ícones sutis ao fundo de cada coluna (esquerda: moeda/nota; direita: gráfico subindo, relógio, coração — relacionados ao tipo de retorno).

**Saturação:** verde saturado no lado valor (aspiração); cinza dessaturado no lado preço (neutralidade); amarelo/coral no CTA para chamar ação.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline centralizada no topo em 2 linhas ("O CURSO CUSTA X / O RESULTADO VALE Y")
2. Layout de duas colunas 50/50:
   - Esquerda (cinza): label "VOCÊ INVESTE" no topo, preço R$ 297 dominante, sub "parcelado em 12x sem juros"
   - Direita (verde): label "VOCÊ GANHA" no topo, valor R$ 12.000 dominante, sub "em economia com suplemento errado"
3. Divisória vertical dourada central com ícone "→" ou "=" pequeno
4. Micro-prova abaixo das colunas: "baseado em estudo com 8.000 alunos"
5. CTA full-width na base
6. Logo bottom-left 8%

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: headline centralizada
- 12-50%: bloco superior (cinza) "VOCÊ INVESTE" + preço
- 50-60%: divisória com seta → indicando
- 60-85%: bloco inferior (verde) "VOCÊ GANHA" + valor + descrição
- 85-95%: CTA full-width

**16:9:** NÃO SUPORTADO. Split lado-a-lado perde hierarquia em wide sem o preço dominar. Para 16:9 usar F132 (Feature Comparison Bar horizontal) adaptado.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium Price vs. Value Comparison ad in {ASPECT_RATIO} aspect ratio for {COURSE_NAME}.

COMPOSITION (horizontal split layout):
- Background: {BG_PRIMARY} with 4% grain, no banding
- Top center: headline "{AD_HEADLINE}" in white bold uppercase Montserrat Bold, 2 lines max
- Main area split into two equal-width vertical columns separated by a thin {BORDER} vertical divider with a small gold "=" or "→" icon at the center
- Left column background: dark graphite {BG_PRIMARY_2} with subtle internal gradient, content: small uppercase label "{LEFT_LABEL}" like "VOCÊ INVESTE" in white Inter SemiBold 22-28pt, large price "{PRICE_VALUE}" in white Montserrat Black condensed 100-140pt dominating, below it small sub-line "{PRICE_SUBTEXT}" like "ou 12x sem juros", optional faint coin/banknote icon in the background at 10% opacity
- Right column background: emerald gradient from {BG_PRIMARY_3} to {BG_SECONDARY} with subtle internal texture, content: small uppercase label "{RIGHT_LABEL}" like "VOCÊ GANHA" in white Inter SemiBold 22-28pt, large value "{VALUE_AMOUNT}" in white Montserrat Black condensed 100-140pt, below it description "{VALUE_DESCRIPTION}" like "em autonomia aos 65+" in Inter Medium 20-26pt, optional faint chart/heart/clock icon in background at 10% opacity
- Below both columns: small micro-proof line "{PROOF_LINE}" in gray Inter Regular
- Bottom strip: full-width {CTA_BG} rectangular CTA button with white bold uppercase text "{CTA_TEXT}"
- Bottom-left: small course logo at 8% width

STYLE:
- Premium financial/editorial aesthetic, ROI-forward, analytical but aspirational
- All text solid flat colors with correct spelling mandatory
- Columns have subtle depth gradient but UI is flat vector
- Green saturated on the value side, gray neutral on the price side
- Scroll-stopping at 200px thumbnail height
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Value amount (right column)
2. Price value (left column)
3. Headline
4. Column labels
5. CTA
6. Proof line

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout (2 stacked blocks instead of side-by-side columns):
- Safe zones: avoid top 250px and bottom 250px
- Top 12%: headline "{AD_HEADLINE}" centered white uppercase
- Middle-upper block (12-50%): dark graphite panel with "{LEFT_LABEL}" + "{PRICE_VALUE}" + "{PRICE_SUBTEXT}"
- Center divider (50-60%): gold arrow pointing down
- Middle-lower block (60-85%): emerald gradient panel with "{RIGHT_LABEL}" + "{VALUE_AMOUNT}" + "{VALUE_DESCRIPTION}"
- Bottom (85-95%): full-width coral CTA button

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `COURSE_NAME` | sim | — | `"Protocolo 55+ Douravita"` |
| `AD_HEADLINE` | sim | — | `"O CURSO CUSTA R$ 297\nO RESULTADO VALE R$ 12.000"` |
| `LEFT_LABEL` | sim | `"VOCÊ INVESTE"` | `"INVESTIMENTO"` / `"VOCÊ PAGA"` |
| `PRICE_VALUE` | sim | — | `"R$ 297"` |
| `PRICE_SUBTEXT` | sim | — | `"12x R$ 24,75 sem juros"` |
| `RIGHT_LABEL` | sim | `"VOCÊ GANHA"` | `"VOCÊ RECEBE"` / `"RETORNO"` |
| `VALUE_AMOUNT` | sim | — | `"R$ 12.000"` |
| `VALUE_DESCRIPTION` | sim | — | `"economizados em suplemento certo ao longo de 5 anos"` |
| `PROOF_LINE` | sim | — | `"baseado em média de gasto evitado pelos alunos da Turma 10"` |
| `CTA_TEXT` | sim | `"FAZER ESSE INVESTIMENTO"` | `"QUERO O RETORNO"` / `"INVESTIR AGORA"` |
| `TONE` | sim | `"analytical-aspirational"` | `"analytical-aspirational"` / `"financial"` / `"health-roi"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_CATEGORY` | sim | `"online-course"` | `"online-course"` / `"coaching"` / `"mentorship"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"financial"` / `"editorial"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (ROI explícito):**
```
R$ 297 hoje.

R$ 12 mil que você NÃO vai gastar nos próximos 5 anos em suplemento errado, fisio repetida, consulta extra.

Essa é a conta que fizemos com 800 alunos. A diferença compensa.

👆 Entender a conta
```

**Primary Text — Variação B (quebra de objeção "caro"):**
```
"R$ 297 tá caro."

Entendi. Mas cada pote errado custa em média R$ 120. Você provavelmente vai comprar 4 antes de acertar o certo.

O curso te poupa essa volta.

Faz as contas 👆
```

**Primary Text — Variação C (aspiracional + prático):**
```
A cada R$ 1 que você investe no Protocolo, os alunos poupam em média R$ 40 em 5 anos.

Não em hipótese — em gasto real com suplemento, fisio e consulta.

Esse é o ROI de fazer certo da primeira vez.
```

**Título do anúncio (headline):**
- A: `R$ 297 que poupam R$ 12.000`
- B: `ROI de 40x em 5 anos`
- C: `O curso mais barato que o erro`

## Variações A/B do Formato

1. **V1 — Valor em Tempo, Não em Dinheiro:** substitua "R$ 12.000" por "5 ANOS DE AUTONOMIA" em hero. Bom para público 55+ onde tempo de vida útil vale mais que dinheiro.
2. **V2 — Split Horizontal (Topo + Base):** inverta o split vertical; bloco superior azul-escuro com preço, bloco inferior verde com valor. Alguns públicos leem top-down melhor que left-right.
3. **V3 — Cinza Neutro + Verde Intenso:** troque azul por um cinza limpo #F8F9FA no fundo geral, mantendo só o bloco verde vibrante e o grafite do lado preço. Visual "relatório financeiro sóbrio" — para audiência executiva/concursos/finanças.

## Compliance (BR)

- **CDC + Art. 37:** números de ROI precisam ser verificáveis, com método declarado (micro-prova obrigatória). "Você vai economizar R$ 12k" sem base = propaganda enganosa.
- **Meta Ads:** promessa financeira explícita em saúde é zona cinza. Usar "economia estimada a partir de pesquisa com alunos" em vez de "você vai economizar".
- **Saúde 55+ (Douravita):** nunca atrelar o valor ao resultado clínico ("você vai evitar X doença e economizar hospital"). Focar em gasto com produto (suplemento errado, teste extra), não em hospitalização.

## Export Specs

- Formato: PNG (preferido para números grandes nítidos) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F344-{oferta-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- Disclaimer "*valores médios, resultado individual pode variar" em 10pt
- Link para metodologia (página de pesquisa com os 800 alunos)
- Logo alta-resolução
- URL / short link
- QR code

## Erros Comuns

1. **Valor de retorno óbvio inflado:** se o número do valor parece mágico (ex: "R$ 1 milhão em 30 dias") queima credibilidade. Manter retorno realista com micro-prova.
2. **Sem unidade clara no retorno:** "+5000" sozinho não diz nada. SEMPRE incluir unidade + período ("R$ 5.000 por ano", "5 anos de autonomia").
3. **Colunas com mesma saturação:** se os dois blocos têm a mesma cor/intensidade, o cérebro não diferencia "preço" de "ganho". Cinza neutro no preço, verde saturado no ganho é o código visual obrigatório.
