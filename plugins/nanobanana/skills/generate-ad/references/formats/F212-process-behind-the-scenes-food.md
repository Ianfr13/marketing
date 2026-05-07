---
id: F212
template_version: 2.0
name: Process / Behind-the-Scenes Food
category: Food & Beverage
subcategory: Craftsmanship & Transparency
industry: food
ad_type: static
angles: [autoridade-oficio, transparencia, craftsmanship, storytelling, autenticidade]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, storytelling, trust-building, premium-positioning]
avoid_for: [flash-sale, bofu-urgencia, industrial-mass-market]
event_tags: [semana-gastronomica, mes-do-cafe, dia-do-padeiro, slow-food-movement]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumb",  aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_midarticle,  name: "Taboola Mid-Article",    aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: meta_audience_network, reason: "Low-res — detalhes do processo se perdem" }
    - { id: gdn_leaderboard,     reason: "728x90 — foto cinematográfica não cabe" }
    - { id: gdn_mobile_banner,   reason: "320x50 — sem espaço para atmosfera" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem" }
    - { id: fb_right_column,     reason: "Low-res — nuances de textura perdidas" }
    - { id: ig_reels_cover,      reason: "Reels cover requer simplicidade extrema — foto processual fica confusa" }
---

# Process / Behind-the-Scenes Food

Anúncio estático de fotografia cinematográfica mostrando o processo artesanal por trás do alimento/bebida — mãos sovando pão, grão de café sendo torrado, chef cortando legume, farinha caindo, vapor subindo. Tom editorial, não comercial. Usar para posicionar marca como artesanal/premium e construir confiança por transparência.

## Psicologia

- **Efeito IKEA + transparência:** ver o trabalho humano por trás aumenta a percepção de valor e justifica preço premium. Dissolve a suspeita de "industrial / fábrica".
- **Autoridade por ofício:** mostrar mão calejada, ingredientes em estado natural, ferramentas tradicionais ativa heurística de competência artesanal — "quem faz assim sabe o que faz".

## Visual DNA

**Paleta (uso exato):**
- Tons cinematográficos quentes: marrom café #3E2723, creme #EFE5D1, âmbar dourado #D4A574, bege natural #C8B091
- Sombras profundas, ricas: preto-carvão #1A1410 (não preto puro)
- Destaques brilhantes em alimentos: brancos cremosos #F8F3E7
- Nenhuma cor saturada moderna — tudo em paleta "slow food / natural"

**Tipografia:**
- Headline (overlay mínimo): Serif editorial (Playfair Display, Canela, EB Garamond) 36-48pt em itálico ou roman
- Sub-descrição: Serif Regular 20-24pt
- Nome da marca (canto): Small caps 14-18pt
- CTA: Sans-serif fino (Inter Regular ou Light) 18-22pt

**Iluminação:** luz natural dramática — window light lateral a 80°, soft + contraste alto. Rim light no ingrediente/produto. Muita atmosfera (farinha no ar, vapor, poeira de café). Inspiração: fotografia de Peter Lik, David Loftus, Gentl & Hyers.

**Shadow:** sombras naturais profundas (preto 60-70% opacidade) dando volume 3D aos ingredientes. Sem drop shadow tipográfico — texto se integra à cena.

**Fundo:** sempre ambiente real contextual — bancada de madeira, mármore, avental, panos de linho. Nunca fundo artificial/colorido.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Imagem ocupa 100% do frame (sem faixa de texto dedicada)
2. Cena principal: mãos + produto em ação, composição em regra de terços
3. Headline em overlay sutil — top-left ou bottom-left — serif branco/creme sobre área escura natural da imagem
4. Sub-headline 1 linha abaixo do headline
5. Logo da marca em discrete bottom-right
6. CTA mínimo (opcional) ou apenas @handle da marca

**9:16 (vertical — ig_stories, fb_stories):**
- Composição vertical: vista de cima (top-down) das mãos trabalhando, ou ângulo inclinado 30°
- Headline top 15-20% em área superior escura
- Espaço para "swipe up" no bottom 15%
- Menos texto no overlay — imagem fala

**16:9 (wide — yt_masthead, taboola):**
- Composição cinematográfica horizontal — chef cortando da esquerda, ingrediente à direita
- Headline lateral (esquerda ou direita) em faixa escura translúcida 30% da largura
- Ideal para Taboola porque o tom editorial combina com native advertising

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cinematic behind-the-scenes food craftsmanship photograph in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

SCENE:
- Subject: {PROCESS_ACTION} — for example, hands kneading dough, pouring aged balsamic, slicing artisan bread, roasting coffee beans, swirling chocolate, folding pasta
- Environment: {ENVIRONMENT_DESCRIPTION} — rustic wooden bench, marble counter, linen apron, vintage kitchen, sun-filled bakery
- Hands visible: weathered craftsman hands or professional chef hands, flour dust / crumbs / droplets naturally present
- Atmosphere: steam rising / flour particles suspended in light / wisps of smoke / droplets mid-fall

LIGHTING:
- Primary: natural window light from 80-degree side angle, soft diffused but with defined shadow falloff
- Rim light on the product/ingredient for 3D depth
- Deep rich shadows at 60-70% black opacity, no crushed blacks
- Overall warm color temperature (3200K-4000K)

PALETTE:
- Warm cinematic tones: coffee brown #3E2723, cream #EFE5D1, amber gold #D4A574, natural beige #C8B091
- Deep rich shadows in charcoal #1A1410 (not pure black)
- No saturated modern colors — slow-food aesthetic only

COMPOSITION:
- Rule of thirds, hands/product in lower-third or center
- Shallow depth of field (f/2.8-f/4), focus precisely on product/hands, background softly blurred
- Editorial magazine feel, Kinfolk / Cereal magazine aesthetic

OVERLAY TEXT (minimal, integrated):
- Headline "{HEADLINE}" in cream serif (Playfair Display style) 44pt, italic or roman, positioned top-left over darker area of image, no background box
- Sub-headline "{SUBHEADLINE}" one line below headline, smaller serif
- Brand logo "{BRAND_NAME}" small caps 16pt, bottom-right corner, subtle

STYLE:
- Cinematographic, documentary realism, no stock-photo feel
- Emphasize texture (flour grain, wood grain, fabric weave)
- Authentic imperfection — flour dust on apron, splatter on counter — not sterile commercial
- Absolutely no modern UI elements, no stickers, no emojis on image
- Correct spelling mandatory on all overlay text
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Hands + product action (core scene)
2. Atmosphere particles (steam, dust, droplets)
3. Environmental context (counter, apron)
4. Headline overlay
5. Brand logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical-optimized framing:
- Top-down or high-angle 30-degree shot to fill vertical frame naturally
- Safe zones: avoid top 250px (headline there) and bottom 250px (CTA/swipe area)
- Headline "{HEADLINE}" top 15-20% over darker gradient overlay for legibility
- Main scene 20-85% showing the process action cleanly
- Brand logo and minimal CTA 85-95% bottom

Lighting, palette, cinematographic style identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola)

```
Replace COMPOSITION with horizontal cinematographic framing:
- Chef/hands on left third, product/ingredient on right third, negative space middle-top
- Text overlay in left 30% vertical band with translucent black gradient 40% opacity for legibility
- Headline + subheadline stacked vertically in that left band

Same lighting, palette, depth of field specifications.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Pão Sourdough Padaria São Jorge"` |
| `PRODUCT_CATEGORY` | sim | — | `"food-artisan"` (bakery/coffee/chocolate/restaurant/supplement) |
| `PRODUCT_STYLE` | sim | `"artisan-rustic"` | `"artisan-rustic"` / `"minimalist-elevated"` / `"old-world-european"` |
| `PROCESS_ACTION` | sim | — | `"weathered hands slowly kneading sourdough on flour-dusted wooden bench"` |
| `ENVIRONMENT_DESCRIPTION` | sim | — | `"sun-filled artisan bakery with marble counter and hanging copper utensils"` |
| `HEADLINE` | sim | — | `"Massa Mãe,\n48 Horas de Fermentação"` |
| `SUBHEADLINE` | sim | — | `"Sem pressa, sem atalho"` |
| `BRAND_NAME` | sim | — | `"PADARIA SÃO JORGE"` |
| `TONE` | sim | `"editorial"` | `"editorial"` / `"documentary"` / `"poetic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (storytelling do ofício):**
```
Cada lote da Creatina Douravita passa por 3 testes de pureza antes de entrar no pote.

Não é obrigatório. A ANVISA não pede. A maioria das marcas também não faz.

A gente faz porque 300g de creatina dura 3 meses — e o seu corpo merece esses 3 meses sem dúvida.

Pureza > preço.
```

**Primary Text — Variação B (educativa):**
```
Creatina boa é creatina pura.

Pura de verdade é aquela que passou por:
• Espectrometria (detecta contaminantes)
• Análise cromatográfica (confirma 99,9%+)
• Teste sensorial cego (descarta lote com odor/sabor suspeito)

É o processo que a gente faz em Fortaleza, em laboratório próprio.
```

**Primary Text — Variação C (confiança artesanal):**
```
Do grão à embalagem: 8 dias.
Do lote à sua mão: mais 5.

Sem pressa com sua saúde.
```

**Título do anúncio (headline):**
- A: `Pureza testada, lote a lote`
- B: `Creatina com processo transparente`
- C: `A Creatina que você vê sendo feita`

## Variações A/B do Formato

1. **V1 — Ingrediente Bruto:** foco na matéria-prima em estado natural (grão de café cru, trigo em espiga, pote de mel de favo) antes da transformação. Storytelling de origem.
2. **V2 — Pessoa do Ofício:** retrato em meio-busto da pessoa trabalhando — chef, padeiro, chocolatier — fundo de seu ambiente. Mais humano, menos produto. Prova de autoria.
3. **V3 — Sequência Tríptico:** 3 micro-cenas lado a lado (ingrediente cru → processo → produto final) em composição única. Conta a história em 1 imagem.

## Compliance (BR)

- **CDC + Art. 37:** mostrar "processo artesanal" obriga o produto a ser realmente artesanal — se a fábrica é industrial, é propaganda enganosa. Proporção de trabalho manual deve ser verdadeira.
- **Meta Ads:** ok para uso padrão. Se mostrar manuseio de alimento sem luvas/toucas em ambiente comercial, pode gerar denúncia sanitária (aplicar quando apropriado — chef pode; auxiliar de produção industrial precisa EPI).
- **Produto saúde (Douravita):** suplementos podem mostrar "processo laboratorial" mas não podem implicar que o produto cura algo. Foco em pureza/qualidade, não em eficácia clínica na imagem.

## Export Specs

- Formato: JPG 92% (foto cinematográfica comprime melhor em JPG) ou PNG se texto overlay proeminente
- Color space: sRGB
- Peso máx: 1 MB (otimização importante para qualidade de imagem)
- DPI: 72 (web)
- Nome do arquivo: `F212-{produto-slug}-{processo}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo oficial da marca (modelo gera logo inventado)
- URL / @handle de Instagram
- Selo de certificação se relevante (Orgânico, Direct Trade, etc.) — usar logo oficial
- Legendas de depoimento (se variação V2 com pessoa do ofício)
- Frame de borda editorial (opcional, estilo Kinfolk)

## Erros Comuns

1. **Over-styling comercial:** luz muito "comercial de TV", sem imperfeição, sem poeira de farinha — vira estoque genérico e perde autenticidade. Pedir imperfeição proposital no prompt.
2. **Texto grande no meio da imagem:** headline gigante estraga a fotografia editorial. Manter pequeno, canto, integrado — a foto é o herói.
3. **Mãos jovens/perfeitas:** hands do modelo IA frequentemente saem "hand model". Especificar "weathered", "experienced", "craftsman hands" para autenticidade.
