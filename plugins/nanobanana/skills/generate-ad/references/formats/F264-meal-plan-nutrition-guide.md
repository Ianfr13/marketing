---
id: F264
template_version: 2.0
name: Meal Plan / Nutrition Guide
category: Saúde
subcategory: Nutrition & Meal Planning
industry: health
ad_type: static
angles: [lead-magnet, educacao, utilidade, autoridade-nutricional]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [lead-gen, list-building, autoridade, retargeting-warm]
avoid_for: [bofu-direct-sale, audiência-ja-cliente, premium-b2b]
event_tags: [new-year, summer-body, back-to-gym, detox-janeiro]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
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
    - { id: taboola_feed_square,  name: "Taboola Feed Square",   aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "16:9 — layout vertical do plano alimentar quebra em wide" }
    - { id: taboola_midarticle,     reason: "16:9 — idem, densidade de conteúdo não cabe" }
    - { id: yt_masthead,            reason: "16:9 — mockup vertical de guia não se adapta" }
    - { id: gdn_leaderboard,        reason: "728x90 — impossível ler títulos do plano" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para texto educacional" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res desktop — thumbnail do PDF perde detalhe" }
---

# Meal Plan / Nutrition Guide

Anúncio estático que oferece um plano alimentar ou guia nutricional como lead magnet — o hero visual é um mockup 3D do PDF/ebook + headline com promessa específica ("Cardápio de 7 dias para +55 com creatina"). Usar em topo-de-funil para construir lista de e-mail e qualificar intenção. O PDF é a "moeda de troca" pelo contato.

## Psicologia

- **Reciprocidade (Cialdini):** conteúdo gratuito de alto valor percebido gera obrigação de retribuir — prospecto sente que "deve" dar o e-mail ou clicar no próximo passo.
- **Prova de autoridade via documento:** PDF/guia formatado sinaliza curadoria e método, reduzindo ceticismo — "se alguém escreveu um guia inteiro, entende do assunto".

## Visual DNA

**Paleta (uso exato):**
- Fundo: creme quente (#FEF7ED) ou verde-sálvia claro (#ECFDF5)
- Mockup do guia: capa em verde profundo (#065F46) ou terracota (#9A3412)
- Accent CTA: laranja suave (#EA580C)
- Texto principal: grafite (#1F2937)
- Texto secundário: cinza-verde (#4B5563)
- Elementos de comida: cores naturais saturadas (tomate, folhas verdes, laranja)

**Tipografia:**
- Headline: serif editorial (Playfair Display Bold, Libre Caslon) 40-48pt — sinaliza "livro/conteúdo", não "promo"
- Subheadline: Inter Medium 20pt
- Título na capa do guia: Playfair Bold 36pt (dentro do mockup)
- CTA: Inter Bold 22pt caixa alta tracking amplo

**Iluminação do mockup:** key light 45° topo-esquerda, luz soft box. Mockup de PDF ou caderno espiral flutua levemente com drop shadow: ângulo 45°, blur 30px, preto 20% opacidade. Leve curvatura nas bordas da página (page-flip sutil). Specular highlight mínimo para manter aspecto "editorial premium".

**Fundo:** sólido ou leve textura de papel (#FEF7ED com 3% grain). Pode incluir elementos decorativos esparsos (folhas de manjericão, grão de aveia) em composição flat-lay minimal.

**Saturação:** paleta quente dessaturada (aspecto "livro de receitas artesanal"), com comida real em saturação natural para estimular apetite.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 20%: Headline serif em 2 linhas caixa baixa ("Cardápio de 7 dias para mais energia depois dos 55")
2. Centro-esquerda (45% largura): mockup 3D do PDF/guia aberto em página dupla mostrando título + índice + foto de prato saudável
3. Centro-direita (40% largura): 3 bullets de benefício com ícones simples (calorias calculadas, ingredientes acessíveis, adaptável) + foto pequena de alimento
4. Badge circular topo-direita: "GRÁTIS" ou "E-BOOK GRATUITO" rotação -6°
5. Base 15%: CTA laranja "BAIXAR GRÁTIS" + micro-copy "Envio imediato no WhatsApp"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: Headline serif centralizado
- 25-70%: Mockup do guia em formato retrato, capa dominante com título visível, sombra projetada
- 70-85%: 2-3 bullets curtos de benefício em lista vertical + emoji de comida
- 85-95%: CTA laranja full-width "BAIXAR MEU CARDÁPIO"
- 95-100%: micro-copy "100% grátis"

**16:9:** NÃO SUPORTADO. Formato editorial vertical. Para 16:9 usar F122 (Review-First) com layout horizontal adaptado.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial-style meal plan lead magnet ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: warm cream #FEF7ED with very subtle paper grain texture at 3% opacity, no banding
- Top area (20% height): headline "{HEADLINE}" in Playfair Display serif Bold lowercase, dark charcoal #1F2937, two lines maximum
- Left-center (45% width): photorealistic 3D mockup of a nutrition guide book or PDF opened to a two-page spread, cover and spine visible, hero title "{GUIDE_TITLE}" in Playfair Bold on the cover, page spread showing a clean table-of-contents list and one small appetizing food photo of {FOOD_HERO}
- Book mockup has key light from top-left at 45 degrees, soft-box lighting, drop shadow at 45 degrees with 20% opacity 30px blur, subtle page-curl on the right edge
- Right-center (40% width): vertical stack of 3 short benefit bullets each with a simple minimalist line icon — "{BENEFIT_1}", "{BENEFIT_2}", "{BENEFIT_3}" in Inter Medium 20pt dark gray
- Top-right corner: small circular terracotta badge rotated -6 degrees with bold white text "{FREE_LABEL}"
- Bottom area (15%): full-width rounded-corner CTA button in warm orange #EA580C with white Inter Bold uppercase text "{CTA_TEXT}", micro-copy line beneath in small gray "{DELIVERY_MICRO}"
- Optional decorative flat-lay element: a single fresh basil leaf or oat grain in the background corner, low opacity

STYLE:
- Editorial cookbook aesthetic, warm inviting artisanal feel
- All typography solid flat colors with correct spelling mandatory
- Only the book mockup and any food photo have photographic lighting — all UI is flat
- Premium lead-magnet positioning, not retail promo
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Book/PDF mockup with readable title
2. Headline
3. CTA button
4. Free badge
5. Benefit bullets
6. Decorative food element

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Headline "{HEADLINE}" centered, Playfair Display Bold, serif lowercase
- Middle (25-70%): Book mockup centered in portrait orientation, cover dominant with "{GUIDE_TITLE}" readable, same lighting specs as base, slight rotation 4 degrees for dynamism
- Lower-mid (70-85%): 2 benefit bullets with emoji markers (fork, leaf) stacked vertically
- Lower (85-95%): Full-width orange CTA button "{CTA_TEXT}"
- Bottom strip (95-100%): small "100% grátis — envio no WhatsApp" in gray

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `GUIDE_TITLE` | sim | — | `"Cardápio 7 dias +55"` |
| `PRODUCT_CATEGORY` | sim | `"lead-magnet"` | `"meal-plan"` / `"nutrition-guide"` / `"recipe-book"` |
| `PRODUCT_STYLE` | sim | `"editorial-cookbook"` | `"editorial-cookbook"` / `"minimal-modern"` / `"rustic"` |
| `HEADLINE` | sim | — | `"Cardápio de 7 dias para mais energia depois dos 55"` |
| `BENEFIT_1` | sim | — | `"Calorias ajustadas para 55+"` |
| `BENEFIT_2` | sim | — | `"Ingredientes do mercado do bairro"` |
| `BENEFIT_3` | sim | — | `"Receitas em 20 minutos"` |
| `FOOD_HERO` | sim | — | `"overhead shot of a colorful salad bowl with avocado, salmon and greens"` |
| `TONE` | sim | `"educacional-autoridade"` | `"educacional-autoridade"` / `"acolhedor"` / `"cientifico"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `FREE_LABEL` | sim | `"GRÁTIS"` | `"E-BOOK GRATUITO"` / `"100% GRÁTIS"` |
| `CTA_TEXT` | sim | `"BAIXAR GRÁTIS"` | `"QUERO MEU CARDÁPIO"` |
| `DELIVERY_MICRO` | não | `"Envio imediato no WhatsApp"` | `"Recebe em 30 segundos"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (educacional):**
```
Depois dos 55, o corpo perde cerca de 1% de massa muscular por ano se você não come certo.

Por isso montamos (com uma nutricionista parceira) um cardápio de 7 dias adaptado pra quem quer ganhar energia, força e disposição — sem dieta maluca.

✅ Café, almoço, lanche e jantar pra cada dia
✅ Lista de compras pronta pro mercado
✅ Versão com creatina + versão sem

Baixa grátis no link e recebe no WhatsApp.
```

**Primary Text — Variação B (direta):**
```
O que comer nos 7 dias da semana pra ter mais energia depois dos 55.

Feito pra quem já passou dos 50 e sente que uma xícara de café não resolve mais. Sem caloria mega-restrita. Sem receita impossível.

Só clica, manda o WhatsApp e recebe em 30 segundos.
```

**Primary Text — Variação C (curiosidade):**
```
Por que o almoço que você comia aos 30 cansa você aos 55?

A resposta tá nos macros — e num cardápio que já resolvi pra você.

7 dias, 4 refeições por dia, lista de compras. Grátis.
```

**Título do anúncio (headline):**
- A: `Cardápio 7 dias grátis`
- B: `Energia depois dos 55`
- C: `Plano alimentar +55`

## Variações A/B do Formato

1. **V1 — Verde-sálvia minimal:** fundo #ECFDF5, mockup do guia em verde escuro #065F46, aspecto "spa/wellness". Use quando audiência é mulheres 50+ interessadas em saúde holística.
2. **V2 — Flat-lay topdown:** remova mockup 3D e mostre foto overhead de mesa de madeira com 3 pratos coloridos + livro aberto ao lado. Mais apetitoso, menos "infoproduto".
3. **V3 — PDF horizontal:** guia em formato paisagem (tablet/iPad mockup). Percebido como "digital premium" vs livro físico — performa melhor em audiências tech-savvy 40-55.

## Compliance (BR)

- **CDC Art. 37:** promessas de "+energia em 7 dias" devem ter base em evidência — evitar números específicos no headline ("emagreça 3kg") sem respaldo.
- **Meta Ads:** políticas de saúde proíbem promessa explícita de emagrecimento. Usar "energia", "disposição", "rotina saudável".
- **ANVISA / CFN:** se o cardápio é feito por nutricionista, mencionar o CRN no PDF. Não substitui consulta individual — incluir disclaimer.
- **Lead Magnet + WhatsApp:** coleta de número precisa de consentimento LGPD explícito no checkbox da landing, não só no ad.

## Export Specs

- Formato: PNG (preferido, preserva nitidez do mockup e texto serif) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F264-{brand-slug}-{guide-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Logo da marca em miniatura no rodapé
- QR code para landing page
- Selo CRN (nutricionista) ou ANVISA
- Termos legais fine print ("resultados variam")
- URL curta / bit.ly
- Ícones de redes sociais

## Erros Comuns

1. **Capa do guia sem título legível:** mockup lindo mas título ilegível no feed desperdiça o gancho. Título tem que ler a 200px de altura.
2. **Headline vago ("Guia de Nutrição"):** sem especificidade de público/tempo, CTR cai 40%. Sempre incluir número (7 dias, 21 refeições) e recorte de público (55+, iniciantes, mulheres).
3. **Sem micro-copy de entrega:** lead magnet sem "recebe em 30s / no WhatsApp / grátis" gera fricção psicológica. A entrega precisa ser óbvia e imediata.
