---
id: F405
template_version: 2.0
name: Classe C / Aspiracional
category: Brasil & LATAM
subcategory: Segmentação Socioeconômica
industry: multi
ad_type: static
angles:
- aspiracao
- acessibilidade
- mobilidade-social
- orgulho-conquista
funnel_stages:
- tofu
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- parcelamento
- classe-c
- volume-nacional
avoid_for:
- premium-luxo
- b2b-enterprise
- tom-sofisticado-demais
event_tags:
- dia-das-maes
- natal
- dia-dos-pais
- 13o-salario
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
    reason: Native — parcelamento/ancoragem de preço viola editorial
  - id: taboola_feed_square
    reason: Native — CTA forte é reprovado
  - id: taboola_midarticle
    reason: Native feel incompatível com R$ + parcelas grandes
  - id: yt_masthead
    reason: 16:9 — parcelamento gigante não ancora em wide
  - id: gdn_leaderboard
    reason: 728x90 — parcelas + produto + CTA não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — insuficiente
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — pixels do preço perdem impacto
template_color_defaults:
  BG_PRIMARY: '#005DAB'
  BG_SECONDARY: '#FFC700'
  HIGHLIGHT_BURST: '#FFD60A'
  BADGE_BG: '#E63946'
  CTA_TEXT: '#FFFFFF'
  BADGE_TEXT: '#000000'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, resting on a believable
  everyday surface (kitchen counter, wooden bench), warm soft key light from top-left
  at 45 degrees (3500K warm), medium specular highlight, drop shadow at 45 degrees
  angle 16px soft blur 28% opacity
---

# Classe C / Aspiracional

Estático com apelo aspiracional para a classe média brasileira (classe C, renda R$ 2.000-6.000). Foco em acessibilidade via parcelamento, cotidiano real e orgulho de conquista pessoal. Cenário doméstico reconhecível (cozinha, quintal, academia de bairro) combinado com destaque de "R$ X,XX em até 10x". Este é o maior mercado consumidor do Brasil.

## Psicologia

- **Acessibilidade como gatilho-mestre:** "10x de R$ 8,90" ativa diferente área cerebral que "R$ 89" — a parcela pequena reduz dor monetária percebida e dispara compra por impulso no público classe C.
- **Orgulho de conquista:** cenário de vida real (família, casa simples, academia de bairro) + copy de afirmação ("Você merece") gera identificação em vez de aspiração distante.

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul-confiança Magazine (#005DAB) ou amarelo-otimismo (#FFC700)
- Texto principal: branco (#FFFFFF) sobre azul, preto (#0A0A0A) sobre amarelo
- Preço parcelado: amarelo impacto (#FFD60A) sobre azul, ou vermelho (#E63946)
- CTA: vermelho sólido (#E63946) ou verde-sim (#27AE60)
- Destaque de parcelamento: amarelo sobre preto

**Tipografia:**
- "Xx de R$ YY": sans-serif ultra-bold condensada (Anton, Impact, Montserrat Black) — maior elemento da imagem
- Headline: Montserrat Bold caixa alta
- Body/CTA: Inter SemiBold
- Asterisco/condições: Inter Regular 10pt

**Iluminação do produto:** key light 45° top-left, luz warm soft (3500K) tipo sala de estar, specular médio. Drop shadow 45°, blur 16px, preto 28%. Produto em ambiente real — sobre mesa de cozinha, bancada doméstica, banco de academia de bairro.

**Fundo:** cenário doméstico levemente desfocado (bokeh leve) com cores reais do Brasil (parede bege, azulejo pequeno, tapete felpudo, cortina estampada). Ou flat color saturado alegre. 8% noise.

**Saturação:** alta, tom popular, "sensação de feira/propaganda de TV aberta".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Produto hero à esquerda (35%) em cenário doméstico desfocado
2. Bloco de parcelamento GIGANTE à direita-centro: "10x de R$ 8,90" com destaque amarelo
3. Preço à vista riscado abaixo: "ou R$ 89 à vista"
4. Headline top-left em 1-2 linhas ("VOCÊ MERECE", "TÁ NA HORA")
5. Selo circular top-right com "SEM JUROS" ou "FRETE GRÁTIS"
6. CTA vermelho retangular na base
7. Micro-asterisco com condições ("*no cartão de crédito")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-20%: Headline aspiracional
- 20-55%: Produto hero em cenário real, centralizado
- 55-78%: Bloco de parcelamento dominante + selo "SEM JUROS"
- 78-90%: CTA full-width vermelho
- 90-100%: microcopy de condições

**16:9:** NÃO SUPORTADO. Hierarquia do preço parcelado quebra em wide. Redirecionar para F121 (Price-Drop Flash Card) ou F406 (Boleto Facilitado) em placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an aspirational "Classe C" Brazilian ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} with installment-payment focus.

COMPOSITION (horizontal layout):
- Background: vibrant flat {BG_PRIMARY} (or {BG_SECONDARY} alternative) with subtle 8% noise, optional soft-focus domestic Brazilian scene (tiled kitchen, small gym, warm living room) blurred bokeh
- Left (35% width): {HERO_SCENE}
- Right-center: massive installment price block "{INSTALLMENTS}x de {CURRENCY_SYMBOL}{INSTALLMENT_VALUE}" in white ultra-bold condensed sans-serif (Impact / Anton style), occupying 35% of image height, with {HIGHLIGHT_BURST} rectangular burst behind it
- Just below installment block: smaller cash price "ou {CURRENCY_SYMBOL}{CASH_PRICE} à vista" in lighter weight, with thin diagonal strike if there's a discount
- Top-left: aspirational headline "{HEADLINE}" in white bold uppercase (e.g. "VOCÊ MERECE", "TÁ NA HORA"), Montserrat Bold style, max 2 lines
- Top-right corner: circular red badge {BADGE_BG} with white bold text "{BADGE_TEXT}" (e.g. "SEM JUROS" / "FRETE GRÁTIS"), rotated -8 degrees
- Bottom center: solid red rectangular CTA button with white bold text "{CTA_TEXT}"
- Bottom-right tiny asterisk: "*{CONDITION_TEXT}" (e.g. "no cartão de crédito") in white Inter Regular

STYLE:
- Vibrant optimistic Brazilian retail energy — recognizable, warm, accessible
- Installment typography must dominate — that is the decision-making element
- All text solid flat colors with correct spelling mandatory
- Only hero product has photographic warm lighting — UI elements flat
- Real-life domestic setting, not stock-photo feel — editorial but familiar
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Installment price block with yellow burst
2. Product hero
3. Cash price reference
4. Headline
5. Badge
6. CTA
7. Condition asterisk

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-20%): aspirational headline
- Middle-upper (20-55%): product hero centered in domestic setting
- Middle-lower (55-78%): dominant installment block with yellow burst, smaller cash price below, "SEM JUROS" badge to the right
- Lower (78-90%): full-width red CTA button
- Bottom (90-100%): condition asterisk

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, 300g supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"accessible-premium"` (accessible-premium/popular/familiar) |
| `INSTALLMENTS` | sim | — | `"10"` |
| `INSTALLMENT_VALUE` | sim | — | `"8,90"` |
| `CASH_PRICE` | sim | — | `"89"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` |
| `HEADLINE` | sim | — | `"VOCÊ MERECE"` / `"CABE NO SEU BOLSO"` |
| `BADGE_TEXT` | sim | `"SEM JUROS"` | `"SEM JUROS"` / `"FRETE GRÁTIS"` |
| `CONDITION_TEXT` | sim | `"no cartão de crédito"` | `"no cartão de crédito"` |
| `TONE` | sim | `"aspiracional-popular"` | `"aspiracional-popular"` / `"direto"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"QUERO AGORA"` | `"COMPRAR"` / `"GARANTIR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BG_COLOR_OVERRIDE` | não | `"#005DAB"` | `"#FFC700"` (amarelo) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (acessibilidade):**
```
10x de R$ 8,90 no cartão, sem juros. Cabe no seu bolso.

Creatina Douravita 300g — a mesma creatina dos atletas, parcelada pra você.
Frete grátis acima de R$ 99.
```

**Primary Text — Variação B (orgulho):**
```
Você treina duro. Você merece creatina de verdade.

Creatina Douravita 300g por R$ 89 à vista ou 10x de R$ 8,90 sem juros.
Pureza testada. Pote de 90 dias.
```

**Primary Text — Variação C (direta):**
```
Chega de comprar creatina fraca porque "não cabe no salário".

Creatina Douravita 300g em 10x de R$ 8,90. Sem juros. Sem enrolação.
```

**Título do anúncio (headline):**
- A: `10x de R$ 8,90 sem juros`
- B: `Cabe no seu bolso`
- C: `Creatina parcelada`

## Variações A/B do Formato

1. **V1 — Amarelo-otimismo:** troca fundo azul por amarelo #FFC700 com preço em vermelho. Mais "propaganda de TV aberta", ativa familiaridade com Magazine Luiza/Casas Bahia.
2. **V2 — Foto Família/Cenário Real:** substitui fundo chapado por cenário doméstico real (cozinha simples com produto sobre mesa); copy vira "Pra toda a família". CTR menor, conversão maior em audiência retargeting.
3. **V3 — Pix à Vista:** remove parcelamento gigante, coloca destaque em "PIX R$ 79" com 11% off. Alvo: classe C com dinheiro em mão, fuga do cartão.

## Compliance (BR)

- **CDC Art. 52:** parcelamento "sem juros" só pode ser chamado assim se CET = 0; caso contrário, informar "parcelamento com juros".
- **Meta Ads:** valor de parcela gigante com preço à vista minúsculo pode ser flagged como "misleading price" — manter preço à vista visível (40% do tamanho da parcela, no mínimo).
- **Produto saúde (Douravita):** ANVISA — não prometer resultado na imagem; manter foco financeiro. Copy "você merece creatina boa" é ok, "você merece ficar forte" pode ser reprovado.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F405-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo da marca em alta fidelidade
- Selos regulatórios (ANVISA, ABNT)
- QR code / Pix
- URL/short link
- Bandeiras de cartão (Visa, Master, Elo)
- Seta/ícone de CTA (modelo distorce)
- Termos legais completos sobre CET e parcelamento

## Erros Comuns

1. **Parcela "sem juros" com juros ocultos:** se loja absorve juros no preço à vista, é legal; se preço à vista é o mesmo e loja cobra juros de cartão, CDC e Procon flagram.
2. **Imagem "aspiracional demais":** usar mansão/carro de luxo ou modelo fitness irreal distancia classe C em vez de aproximar. Usar cenários reais (academia de bairro, cozinha simples).
3. **Headline elitista:** "Você merece o melhor" soa distante; "Cabe no seu bolso" e "Você merece treinar bem" convertem mais em classe C.
