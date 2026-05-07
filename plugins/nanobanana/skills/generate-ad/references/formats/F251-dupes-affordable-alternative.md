---
id: F251
template_version: 2.0
name: Dupes / Affordable Alternative
category: E-Commerce & DTC
subcategory: Beauty & Wellness — Comparative Value
industry: multi
ad_type: static
angles: [comparacao, valor-racional, dupe-culture, smart-shopper]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, comparacao-preco, tiktok-trend, aquecimento-cold]
avoid_for: [premium-luxo-exclusivo, b2b-enterprise, marca-defensiva-legal]
event_tags: [tiktok-dupes, black-friday, viral-comparison]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: split }
  "4:5":  { pixels: "1080x1350", layout: split, recommended: true }
  "9:16": { pixels: "1080x1920", layout: stacked-compare }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — comparação de preço viola diretriz editorial" }
    - { id: taboola_feed_square,    reason: "Native — formato comparative comercial demais" }
    - { id: taboola_midarticle,     reason: "Native — não casa com conteúdo editorial" }
    - { id: yt_masthead,            reason: "16:9 wide — split esquerda/direita perde impacto" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para 2 produtos + preços" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — texto comparativo ilegível" }
---

# Dupes / Affordable Alternative

Anúncio estático com comparação lado-a-lado entre "produto premium de referência" (estilizado, sem nome direto da marca concorrente) e a alternativa acessível da marca, com preços explícitos. Aproveita o movimento cultural de dupes (TikTok/Reels). Usar para conquistar audiência price-conscious, ativar conversão e reaquecer quem já olhou preço alto em outro lugar.

## Psicologia

- **Ancoragem invertida:** o preço alto à esquerda ancora percepção de qualidade; o preço baixo à direita parece "roubo" por comparação imediata.
- **Smart shopper identity:** quem compra dupe se sente "esperto", não "pobre". Ativa ego positivo, não desconto.

## Visual DNA

**Paleta (uso exato):**
- Fundo: dividido 50/50 — lado "original" em fundo luxo (preto mate #0F0F0F ou bege champagne #D9CDB8) e lado "dupe" em fundo pop (amarelo impacto #FFD60A ou azul elétrico #2563EB)
- Divisor: linha vertical branca de 6px (#FFFFFF)
- Texto preços: preto (#0F0F0F) sobre claro, branco (#FFFFFF) sobre escuro
- Selo "DUPE" ou "TEM NA Douravita": vermelho sinal (#E63946) com texto branco

**Tipografia:**
- Labels "ORIGINAL" / "DUPE" / "MESMO EFEITO": sans-serif condensada Ultra Bold (Anton, Oswald)
- Preços: Inter Black / Montserrat Black
- Specs comparativos: Inter Regular monoespaçado

**Iluminação:** ambos os produtos fotografados com a mesma luz (key light 45° superior-esquerda, soft para o luxo, hard para o dupe, mas a mesma direção para não parecer manipulação). Drop shadow igual para os dois.

**Fundo:** sólido com 3% grão. Sem gradient complexo.

**Saturação:** alta no lado dupe (pop), baixa no lado original (sofisticado) — reforça narrativa visualmente.

## Layout por Aspect Ratio

**1:1 / 4:5 (split — ig_feed, fb_feed, ig_explore):**
1. Divisão vertical 50/50 do canvas
2. Lado esquerdo — ORIGINAL: fundo escuro/luxo, produto premium estilizado (sem logo de marca específica para evitar problema legal), label "ORIGINAL — R$ XXX"
3. Lado direito — DUPE: fundo amarelo/azul pop, produto Douravita com label "DUPE — R$ YY"
4. Ponte visual central: seta curva + texto "MESMO EFEITO" ou "-73% NO PREÇO"
5. Topo: headline "SUA PELE NÃO PRECISA DISSO.\nPRECISA DISSO."
6. Base: CTA retangular ("QUERO O DUPE") ocupando largura total

**9:16 (stacked-compare — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: headline "A DIFERENÇA DE R$ 460"
- 10-45%: bloco "ORIGINAL" — produto premium sobre fundo escuro, preço alto
- 45-55%: divisor horizontal com seta "↓" e texto "MESMO ATIVO"
- 55-85%: bloco "DUPE" — produto Douravita sobre amarelo, preço baixo em destaque GIGANTE
- 85-95%: CTA
- 95-100%: micro-disclaimer

**16:9:** NÃO SUPORTADO. Split 50/50 vertical perde sentido em wide horizontal. Para 16:9, usar F125 (Price-Drop Banner).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Dupes / Affordable Alternative split-comparison ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (vertical split 50/50):
- Canvas divided vertically 50/50 by a white 6px solid line
- LEFT side ({ORIGINAL_BG_COLOR} background with 3% grain):
  • Label at top: "ORIGINAL" in uppercase condensed ultra-bold white typography with wide tracking
  • Center: photorealistic {ORIGINAL_PRODUCT_VISUAL} styled as premium luxury product (no brand logo visible — use generic luxury packaging: heavy glass jar, debossed typography, ornate cap), lit with soft key light from top-left at 45 degrees
  • Below product: original price "{CURRENCY_SYMBOL}{ORIGINAL_PRICE}" in Montserrat Black typography
- RIGHT side ({DUPE_BG_COLOR} background, saturated pop color, 3% grain):
  • Label at top: "DUPE" in uppercase condensed ultra-bold black typography
  • Center: photorealistic {DUPE_PRODUCT_VISUAL} ({PRODUCT_NAME}), lit with hard key light from top-left at 45 degrees (same direction as left side)
  • Below product: dupe price "{CURRENCY_SYMBOL}{DUPE_PRICE}" in Montserrat Black typography GIGANTIC
- Center overlap (on top of the dividing line): red circular badge "{SAVINGS_BADGE}" (example: "-73% OFF" or "ECONOMIA R$ 460") in white bold text, rotated -8 degrees
- Top of canvas: headline "{HEADLINE}" in 2 lines across both sides in white/black depending on side background
- Bottom of canvas: rectangular CTA "{CTA_TEXT}" in solid black with white uppercase text, spanning full width

STYLE:
- Smart-shopper aesthetic, TikTok dupe-culture visual codes
- Identical lighting direction on both products (honest comparison, not manipulated)
- Desaturated luxurious left side vs saturated pop right side — narrative reinforced through palette
- All text elements flat solid colors with correct spelling mandatory
- No fake brand logos on the "original" product side — use generic luxury packaging
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Two products side-by-side with price tags
2. Savings badge center
3. Headline
4. ORIGINAL / DUPE labels
5. CTA
6. Dividing line

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stacked comparison:
- Safe zones: avoid top 250px and bottom 250px
- Top (10%): headline "{HEADLINE}" centered
- Upper half (10-45%): ORIGINAL block — dark luxury background {ORIGINAL_BG_COLOR}, generic premium product centered, "ORIGINAL {CURRENCY_SYMBOL}{ORIGINAL_PRICE}" label
- Divider (45-55%): horizontal line with down arrow and caption "MESMO ATIVO" in black on white
- Lower half (55-85%): DUPE block — pop color background {DUPE_BG_COLOR}, {DUPE_PRODUCT_VISUAL} centered, "DUPE {CURRENCY_SYMBOL}{DUPE_PRICE}" label GIGANTIC
- Lower (85-95%): full-width CTA button
- Bottom (95-100%): micro-disclaimer "Imagem ilustrativa / comparação de categoria"

Everything else (lighting parity, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Colágeno + Vitamina C Douravita"` |
| `ORIGINAL_PRODUCT_VISUAL` | sim | — | `"generic ornate luxury skincare jar, heavy glass, gold ornate debossed cap, no brand logo visible, apothecary aesthetic"` |
| `DUPE_PRODUCT_VISUAL` | sim | — | `"matte amber glass jar Douravita minimalist wordmark, 300g supplement"` |
| `ORIGINAL_PRICE` | sim | — | `"629"` |
| `DUPE_PRICE` | sim | — | `"169"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` |
| `SAVINGS_BADGE` | sim | — | `"ECONOMIA R$ 460"` / `"-73% OFF"` |
| `HEADLINE` | sim | — | `"SUA PELE NÃO PRECISA\nDESSA ETIQUETA."` |
| `ORIGINAL_BG_COLOR` | sim | `"#0F0F0F"` | `"#0F0F0F"` / `"#D9CDB8"` |
| `DUPE_BG_COLOR` | sim | `"#FFD60A"` | `"#FFD60A"` / `"#2563EB"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` / `"beauty-skincare"` |
| `PRODUCT_STYLE` | sim | `"smart-shopper"` | `"smart-shopper"` / `"tiktok-trend"` |
| `TONE` | sim | `"confident-value"` | `"confident-value"` / `"playful-shade"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"QUERO O DUPE"` | `"COMPRAR A ALTERNATIVA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (valor racional):**
```
R$ 629 x R$ 169.

Mesmo ativo principal (colágeno hidrolisado + vitamina C), mesmo efeito comprovado, diferença só na etiqueta e no espaço que ocupa no armário.

Você decide em que vale pagar mais.
```

**Primary Text — Variação B (TikTok dupe vibe):**
```
O TikTok inteiro já descobriu que colágeno importado sai pela metade na versão nacional — a gente só fez o produto que sua prima do Dermazone ia te indicar.

Douravita Colágeno + Vitamina C · R$ 169.
```

**Primary Text — Variação C (sarcasmo leve):**
```
Dá pra pagar R$ 629 no frasco bonito. Também dá pra pagar R$ 169 e colocar o restante no iFood do fim de semana.

Mesmo colágeno. Sua escolha.
```

**Título do anúncio (headline):**
- A: `R$ 460 a menos, mesmo efeito`
- B: `O dupe que todo mundo queria`
- C: `Colágeno premium por R$ 169`

## Variações A/B do Formato

1. **V1 — Tabela de Specs:** em vez de só preço, coluna de specs lado a lado (mg/dose, % pureza, origem). Mais racional, menos emoção. Para audiência técnica.
2. **V2 — Horizontal Top/Bottom:** split horizontal em vez de vertical. Produto caro em cima, dupe embaixo com seta descendente. Funciona melhor em Stories.
3. **V3 — Close-up 1:1 do Produto:** apenas o dupe no centro, com pequeno selo "R$ 460 mais barato que o concorrente" no topo. Sem mostrar o "original". Evita risco legal.

## Compliance (BR)

- **CDC + Concorrência Desleal:** NUNCA mostrar logo/marca específica do concorrente na imagem "ORIGINAL". Use embalagem genérica premium. Mostrar marca concorrente para comparação preço pode gerar ação por denegrição de marca.
- **Meta Ads:** ad pode ser reprovado se for percebido como "attacking another brand" — manter framing em "categoria" e não em "marca X específica".
- **Produto saúde (Douravita — ANVISA):** claim "mesmo ativo" é permitido se a formulação de fato contém o ativo declarado. Dose e concentração precisam ser equivalentes ou declarar diferença ("mesmo princípio ativo, concentração 2g/dose").

## Export Specs

- Formato: PNG (para preservar divisor nítido) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F251-{produto-slug}-{vs-categoria}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo Douravita pequeno (rodapé direito)
- Micro-disclaimer "Imagem meramente ilustrativa / comparação de categoria, não de marca"
- URL / short link
- Selo "Frete grátis" ou garantia
- Ícones ao lado dos preços (tag de preço, check)
- QR code

## Erros Comuns

1. **Mostrar logo/marca real do concorrente:** risco jurídico direto e reprovação Meta. Sempre use "luxury generic" na embalagem do lado "ORIGINAL".
2. **Iluminação diferente dos dois lados:** se o original está em penumbra dramática e o dupe em luz chapada, o comparativo parece manipulado. Mesma direção, intensidades próximas.
3. **Desconto > 80%:** "De R$ 999 por R$ 49" parece golpe, não dupe. Dupes reais variam 60-75%. Se for maior, reforçar prova ("mesmo fabricante white-label").
