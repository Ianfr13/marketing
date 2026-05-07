---
id: F249
template_version: 2.0
name: At-Home Treatment / DIY
category: E-Commerce & DTC
subcategory: Beauty & Wellness — At-Home Ritual
industry: health
ad_type: static
angles: [convenience, economia, ritual, self-care-at-home]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [conversao-direta, retention, cross-sell, ritual-building, subscription]
avoid_for: [cold-audience-premium, b2b-enterprise, clinical-only-product]
event_tags: [inverno, self-care-sunday, spa-day, holiday-stress]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: flat-lay-or-hand }
  "4:5":  { pixels: "1080x1350", layout: flat-lay-or-hand, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical-ritual }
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
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Wide 16:9 — composição vertical de ritual não traduz" }
    - { id: yt_masthead,            reason: "Wide — perde densidade do ritual em mãos" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para objetos" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: gdn_leaderboard,        reason: "728x90 — idem" }
    - { id: fb_right_column,        reason: "Low-res — perde textura de tecido e produto" }
---

# At-Home Treatment / DIY

Anúncio estático que retrata o ritual em casa — produto em uso nas próprias mãos, flat lay sobre bancada de mármore, ou cena de aplicação em ambiente aconchegante. Substitui a percepção de spa caro por "cuidado diário acessível". Usar para ativar recorrência, vender kit de ritual e empurrar assinaturas.

## Psicologia

- **Conveniência + economia:** o cérebro calcula "1 ida ao spa = R$ 250 vs 1 pote que rende 60 dias = R$ 89" — decisão racional fica trivial.
- **Ritual = identidade:** o ato reiterado em casa vira "quem eu sou" (não só "o que eu compro"), aumenta LTV e recompra.

## Visual DNA

**Paleta (uso exato):**
- Fundo: bege natural (#E8DDD0), mármore travertino fotografado, ou madeira clara natural (#D4BFA2)
- Toalha/têxtil: off-white (#F5F2EC) ou musgo (#8FA68E)
- Produto: tons naturais da embalagem
- Acento vegetal: verde fosco (#4A5D3A) em folhagem (eucalipto, oliveira)
- Texto: grafite suave (#2B2B2B)

**Tipografia:**
- Título do ritual: serif clássico (Cormorant Garamond, Fraunces) Regular — nada bold
- Passos "1 · 2 · 3": Inter Regular com separadores
- Micro-copy: Inter Light caixa alta tracking 150

**Iluminação:** luz natural de janela a 30° vinda da esquerda, soft (cortina difusora), tipo "morning window". Sombras longas e suaves. Drop shadow dos objetos: ângulo 30° direita-baixo, blur 50px, preto 20% opacidade.

**Fundo:** textura natural real (mármore, linho, madeira) com detalhe preservado. Grão suave 2%.

**Saturação:** baixa-média, paleta earth tones. Nada saturado — sensação "editorial spa at home".

## Layout por Aspect Ratio

**1:1 / 4:5 (flat-lay ou hand-held — ig_feed, fb_feed, ig_explore):**
1. Cena centralizada: produto principal no centro ou ligeiramente descentralizado
2. Objetos de ritual ao redor: toalha dobrada, ramo de eucalipto, xícara de chá, pedras, vela, colher de bambu
3. Título em serif no topo ("RITUAL DE 10 MIN" / "SEU SPA EM CASA")
4. Legenda de passos na lateral ou base: "1 · PREPARE  2 · APLIQUE  3 · RELAXE"
5. Micro-comparação canto inferior: "Spa dia: R$ 250 · Em casa: R$ 5/uso"
6. Logo ou nome do produto discreto no rodapé

**9:16 (vertical ritual — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-15%: serif title "RITUAL DE 10 MIN"
- 15-75%: cena do ritual em 2-3 planos empilhados — mão aplicando produto (topo), produto sobre mármore (meio), elementos secundários (base)
- 75-85%: passos em linha vertical "1 · PREPARE / 2 · APLIQUE / 3 · RELAXE"
- 85-95%: micro-comparação custo
- 95-100%: nome do produto

**16:9:** NÃO SUPORTADO. Flat lay tende a vertical/quadrado. Para wide, usar F137 (Lifestyle Banner) com cena única de mão aplicando produto.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an At-Home Treatment / DIY ritual ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (flat-lay or hand-held layout):
- Setting: {SURFACE_DESCRIPTION} photographed from 75 degrees above (three-quarter top-down) or direct hand-held closeup
- Central hero: photorealistic {PRODUCT_HERO_VISUAL} placed center with natural staging
- Surrounding ritual objects: {RITUAL_OBJECTS} arranged with intentional negative space, not cluttered
- Lighting: natural window light from left at 30 degrees, soft diffused, warm morning quality, long gentle shadows trailing to the right
- Top area: serif title "{RITUAL_TITLE}" in elegant Cormorant Garamond style, charcoal #2B2B2B
- Side or bottom: steps line "1 · {STEP_1}    2 · {STEP_2}    3 · {STEP_3}" in Inter Regular with dot separators, tracking wide
- Optional bottom-right micro-copy: "{COST_COMPARISON}" in small uppercase
- Bottom-center discreet: product or brand name in light serif

STYLE:
- Editorial at-home spa aesthetic, earth tones, morning light
- Authentic natural textures (marble, linen, wood, fresh eucalyptus) — no plastic-looking props
- Muted saturation, preserved natural material tones
- All text elements flat solid colors with correct spelling mandatory
- No harsh shadows, no stock-photo plastic feel
- Feels like a Kinfolk / Cereal magazine page
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Ritual objects surrounding
3. Serif title
4. Steps sequence
5. Cost comparison
6. Brand name

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stacked ritual layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-15%): serif title "{RITUAL_TITLE}" centered
- Upper-middle (15-45%): closeup shot of hands applying or holding {PRODUCT_HERO_VISUAL}
- Middle (45-70%): product on marble surface with eucalyptus sprig and folded linen towel
- Lower-middle (70-85%): vertical steps list "1 · {STEP_1}", "2 · {STEP_2}", "3 · {STEP_3}"
- Lower (85-95%): cost comparison micro-copy "{COST_COMPARISON}"
- Bottom (95-100%): brand/product name

Everything else (lighting, grade, textures, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Colágeno + Vitamina C Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"elegant brown glass jar with gold cap, Douravita minimalist label, matte finish"` |
| `RITUAL_OBJECTS` | sim | — | `"folded linen towel in off-white, a sprig of fresh eucalyptus, a small ceramic cup of warm water, a bamboo measuring spoon, one smooth river stone"` |
| `SURFACE_DESCRIPTION` | sim | — | `"warm travertine marble countertop with soft vein texture"` |
| `RITUAL_TITLE` | sim | — | `"Seu ritual de 5 minutos"` |
| `STEP_1` | sim | — | `"MEDIR"` |
| `STEP_2` | sim | — | `"DISSOLVER"` |
| `STEP_3` | sim | — | `"TOMAR"` |
| `COST_COMPARISON` | não | — | `"Consulta estética: R$ 350 · Seu ritual: R$ 4/dia"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` / `"beauty-skincare"` |
| `PRODUCT_STYLE` | sim | `"minimalist-warm"` | `"minimalist-warm"` / `"spa-premium"` |
| `TONE` | sim | `"calm-ritual"` | `"calm-ritual"` / `"morning-bright"` / `"evening-cozy"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_WORDMARK` | não | `"Douravita"` | texto ou desligado |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (economia + ritual):**
```
Uma consulta de dermatologista estética: R$ 350.
Seu colágeno diário em casa: R$ 4/dia.

Mesmo princípio ativo. Zero agenda. Nenhum deslocamento.

Colágeno + Vitamina C Douravita — feito para virar rotina, não ocasião.
```

**Primary Text — Variação B (instrução direta):**
```
5 minutos, 3 passos, 1 copo de água:

1. Medir a colher
2. Dissolver no copo
3. Tomar antes do café

É só isso. E é todo dia.
```

**Primary Text — Variação C (convite calmo):**
```
Alguns rituais a gente faz pelo corpo.
Outros, a gente faz pela cabeça — sabendo que só o fato de manter a consistência já vale.

Colágeno Douravita: o seu ritual de 5 minutos.
```

**Título do anúncio (headline):**
- A: `Seu spa em 5 minutos`
- B: `R$ 4/dia — consistência importa`
- C: `Colágeno + Vitamina C em casa`

## Variações A/B do Formato

1. **V1 — Mão em Ação:** closeup cinematográfico das mãos medindo o pó, poucas palavras, alta emoção. Melhor em Stories e Reels Cover. Remove o flat-lay completo.
2. **V2 — Dark Evening:** substitua paleta earth clara por evening (marrom escuro #3B2F2A + vela acesa + lighting laranja). Posiciona o ritual para fim do dia, audiência hot.
3. **V3 — Split Antes/Depois Conceitual:** metade da imagem = cena "sem ritual" (sabonete + café de padaria), outra metade = ritual Douravita. Comparação de dia caótico vs cuidado. Funciona em cold audience.

## Compliance (BR)

- **CDC:** comparação "spa R$ 350 vs ritual R$ 4" precisa ter base real (preço médio verificável de consulta estética, e preço real por dose do produto). Sem manipulação numérica.
- **Meta Ads:** não afirmar que substitui tratamento médico — posicionar como "complemento" ou "ritual diário". Evitar "igual ao que o dermatologista faz".
- **Produto saúde (Douravita — ANVISA):** colágeno e vitamina C são suplementos; podem ser vendidos com alegação nutricional. Evitar claim terapêutico no card ("trata rugas") — usar "contribui com a síntese normal de colágeno" conforme regulamento.

## Export Specs

- Formato: PNG (recomendado para textura de mármore) ou JPG 93% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F249-{produto-slug}-{ritual}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em wordmark fino (rodapé)
- QR code ou URL
- Selo "Envio recorrente" ou "Assine e economize"
- Micro-ícones ao lado dos passos (relógio, gota, xícara)
- Termos legais ("*consulte um profissional de saúde")
- Registro ANVISA (se exibido)

## Erros Comuns

1. **Cena saturada/artificial:** spa ad com cores pastel saturadas (rosa chiclete, azul Tiffany) quebra a credibilidade de "ritual real em casa". Earth tones ou nada.
2. **Produtos demais:** flat lay com 8+ objetos vira catálogo. Limite em 4-5 objetos + produto = 5-6 elementos no total.
3. **Passos confusos ou >3:** a promessa é "fácil/rápido". Se a instrução tiver 5+ passos, o formato errado — use F113 (Carousel Tutorial).
