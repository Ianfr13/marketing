---
id: G09
template_version: 2.0
name: Color-Drenched Aspiration
category: DTC Creative
subcategory: Visual World
industry: multi
ad_type: dtc-creative
angles: [aspirational-emotion, lifestyle-premium, identity-positioning, scroll-stop]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 4
text_heavy: false
generation_steps: 1
best_for: [brand-building, premium-positioning, identity-aspiration, ig_feed, ig_explore]
avoid_for: [price-driven, bofu-urgency, b2b-enterprise, generic-commodity]
event_tags: [brand-launch, seasonal-campaign, lifestyle-push]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: centered, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: vertical, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical-full-body }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: yt_masthead,            reason: "16:9 — aspiracional vertical amplifica intimidade, wide dilui" }
    - { id: gdn_leaderboard,        reason: "728x90 — lifestyle full-body não cabe" }
    - { id: gdn_mobile_banner,      reason: "320x50 — modelo + cor + produto impossível em banner" }
    - { id: taboola_feed_thumbnail, reason: "Native — aspiracional tem feel de ad pago, viola tom editorial" }
    - { id: fb_right_column,        reason: "Low-res — nuance de cor e modelo perde totalmente" }
---

# Color-Drenched Aspiration

Cena de lifestyle totalmente art-directed em que um modelo encarna a identidade aspiracional do consumidor, imerso no universo cromático do produto. Figurino, cenário e iluminação TODOS na cor dominante da marca — cada pixel é intencional. NÃO é stock photo de pessoa feliz com produto. É ad editorial em que a modelo "existe no mesmo mundo" do produto. Inspiração: OLLY mulher rosa no banheiro rosa com Beauty rosa, Glossier modelo pink no fundo pink.

## Psicologia

- **Identity-based purchasing:** consumidor compra para SER (não para TER). Modelo aspiracional = espelho do "eu ideal" futuro. Produto vira instrumento dessa identidade.
- **Aspirational transfer:** emoção e energia transmitidas pelo modelo (confiança, alegria genuína, calma) são projetadas sobre o produto. Estado mental do modelo = estado mental prometido pelo produto.
- **Color-identity anchoring:** cor dominante unifica modelo + produto + marca em uma estética única → memorabilidade de marca e distinção competitiva.

## Visual DNA

**Paleta:**
- UMA cor dominante saturada derivada da marca/produto (ex.: ouro #D4A017, lavanda #B8A8E0, coral #FF6B8A, oliva #8B9D7D)
- Figurino do modelo 100% na cor dominante (blouse, pants, shoes, acessórios — tudo)
- Cenário (paredes, móveis, objetos) na mesma cor
- Luz com gel/filtro na cor dominante casting sobre tudo
- Pele do modelo: tom natural mas levemente wash pela luz colorida
- Produto: cores reais da embalagem (único contraste visual permitido)

**Tipografia:**
- Headline: sans-serif medium a bold (Futura Medium, Avenir Book Bold, Inter Medium)
- Tamanho: 6-8% da altura — a modelo é o herói, texto é apoio
- Cor: branco #FFFFFF ou preto #0A0A0A dependendo do fundo
- Posição: top-center ou bottom-center, não competindo com a modelo

**Iluminação:**
- Key light soft-box grande com gel colorido leve na cor dominante (15-20% de gel para unificar shadows sem alterar carnação exageradamente)
- Fill light também gelado
- Rim light opcional (leve backlight colorido para destacar silhueta)
- Color temp base 5400K com o gel dando cast
- Ratio 2:1 (lighting flattering, não dramático — aspiracional ≠ noir)

**Modelo:**
- Casting específico para ICP: para Douravita 55+, modelos REAIS 50-65 anos, cabelo grisalho natural, linhas de expressão preservadas, diversidade racial
- Pose natural, relaxada, NÃO pose de catálogo
- Expressão: soft smile genuíno, olhar calmo, eyes crinkled — confiança sem arrogância
- Produto segurado com naturalidade (não pose "olha o produto")

**Set / ambiente:**
- Construído integralmente na cor (banheiro pintado, quarto, terraço, estúdio com paredes coloridas)
- Móveis/objetos também na cor (cadeira, planta com vaso da cor, toalha, cortina)
- Poucos elementos — respiro visual para a cor "bater"

## Layout por Aspect Ratio

**1:1 (ig_explore — recomendado):**
- Modelo centralizada em 3/4 corpo, produto nas mãos ou ao lado
- Cenário colorido ocupando toda margem
- Headline top-center mínimo OU ausente (deixar cor + modelo falarem)

**4:5 (ig_feed, fb_feed — recomendado):**
- Modelo em corpo inteiro OU 3/4 corpo, centralizada-direita ou centralizada
- Produto nas mãos em posição natural (não "apresentando")
- Headline top-center 3-5 palavras, tom identitário
- Bottom 8%: CTA discreto

**9:16 (stories/reels/shorts):**
- Modelo corpo inteiro em pé ou sentada em pedestal colorido
- Dominância vertical do set
- Headline top safe zone, CTA bottom safe zone

**16:9:** NÃO SUPORTADO. Formato aspiracional precisa verticalidade para criar intimidade "modelo olhando para você". Wide impessoalizia.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
You are a world-class advertising art director and commercial photographer creating a bold, conceptual Color-Drenched Aspiration advertisement for {BRAND_NAME}. This is a high-budget editorial lifestyle shoot — think OLLY's pink-on-pink bathroom ad, Glossier's all-pink studio campaigns, Liquid Death's golden-hour-beach desert scenes.

THE CONCEPT: we have built an entire lifestyle scene drenched in saturated {DOMINANT_COLOR_NAME} ({DOMINANT_HEX}). The model, the wardrobe, the set, the walls, the props, the lighting gel — everything exists within this single {DOMINANT_COLOR_NAME} world. The model embodies the aspirational identity of the target customer — not posed, not stock-photo-smiling, but genuinely at ease in her/his world. The product sits naturally in their hands or beside them, the only element that retains its true packaging colors.

COMPOSITION ({ASPECT_RATIO}):
- Background/set: {SET_DESCRIPTION} — walls, furniture, decor, all saturated in {DOMINANT_COLOR_NAME}
- Model (dominant subject): {MODEL_DESCRIPTION} — {MODEL_POSE}, wearing {WARDROBE_DESCRIPTION}
- Lighting gel washes the entire scene in a subtle {DOMINANT_COLOR_NAME} cast, unifying shadows and skin tones into the color world (but skin still reads as natural — 15-20% gel influence, not full cyan cast)
- Product: {PRODUCT_HERO_VISUAL}, held naturally in the model's hands at chest height OR placed on a colored surface beside the model — product is the ONLY element retaining its true packaging colors
- Headline top area (10-15% from top): "{HEADLINE}" in {HEADLINE_FONT}, {HEADLINE_COLOR}, 6-7% image height, centered, tight tracking, zero shadow
- Bottom 6-8%: small CTA "{CTA_TEXT}" in same text color, 2-3% image height, minimal

LIGHTING:
- Primary key: large soft-box (150cm+) at 45 degrees upper-front, diffused
- Gel: subtle {DOMINANT_COLOR_NAME} filter over key light (15-20% influence) — unifies the color world without making skin look alien
- Fill: bounce card at 30 degrees on opposite side, 2:1 ratio (flattering, aspirational)
- Rim: optional subtle backlight to separate model from background
- Color temp: 5400K base
- Feel: editorial lifestyle — warm, inviting, "golden hour inside a colored room"

MODEL DIRECTION (like a casting director):
- Casting: {MODEL_CASTING_DIRECTION}
- Expression: genuine soft smile, eyes calm and present, slight crinkles — NOT posed-stock-photo grin, NOT blank-stare model pose. This person is genuinely at ease in their world
- Body: relaxed shoulders, natural hand position, not stiff
- Wardrobe movement: soft drape, natural fabric fold

HYPERREAL TEXTURES:
- Visible weave on fabric of wardrobe
- Natural skin texture preserved — individual pores, eye crinkles, natural blemishes (not airbrushed plastic)
- Hair detail: realistic strands, natural movement
- Product label typography crisp and fully legible
- Set details: realistic paint texture on walls, fabric weaves on furniture, plant leaf detail if present

REFERENCE IMAGE 1 (must follow if provided): This is the ACTUAL product. Reproduce the packaging with photographic accuracy in the model's hands.

COLOR DISCIPLINE:
- 90% of frame in {DOMINANT_COLOR_NAME} at various saturations (muted to highly saturated)
- Model's skin: natural tone with subtle {DOMINANT_COLOR_NAME} cast from gel (not oversaturated into the color)
- Product: TRUE packaging colors (only contrast element)
- Text: {HEADLINE_COLOR} (single contrast color)
- NO unrelated colors — no random green plant that's actually green, no blue jeans, no orange accent

ANTI-GENERIC DIRECTIVE:
This should NOT look like a stock-photo "happy woman holding supplement". It should look like an editorial campaign shot for a premium brand where every pixel is intentional. If the model's pose looks like she's "presenting the product", push her to a more natural hold (at her side, between her hands at chest, thumb idly touching the label). If the scene looks like it was shot in a normal room with one colored wall, rebuild it — every visible surface should be in the dominant color.

Text crisp, legible, correctly spelled in {LANGUAGE}.

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical full-body orientation respecting Meta safe zones (avoid top 250px and bottom 250px):
- Model in full body standing or seated on colored pedestal, dominant in the 25-85% vertical range
- Set walls extend to top and bottom of frame in dominant color
- Product in model's hands at chest/waist height, clearly visible
- Headline in top safe zone (15-22% from top)
- CTA in bottom safe zone (85-92% from top)
- Everything else (lighting, gel, color discipline, model direction, anti-generic) identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil DOURAVITA CREATINA label, 300g"` |
| `DOMINANT_COLOR_NAME` | sim | — | `"warm golden amber"` / `"soft sage green"` / `"deep wine burgundy"` |
| `DOMINANT_HEX` | sim | — | `"#D4A017"` / `"#8B9D7D"` / `"#722F37"` |
| `SET_DESCRIPTION` | sim | — | `"a sun-drenched living room with soft golden amber painted walls, a matching velvet armchair, a round side table in the same tone, sheer gold curtains filtering afternoon sunlight, a potted plant with golden leaves in the corner"` |
| `MODEL_DESCRIPTION` | sim | — | `"a 60-year-old Brazilian woman with natural silver hair flowing past her shoulders, soft natural makeup, relaxed"` |
| `MODEL_POSE` | sim | — | `"seated in the velvet armchair with one leg tucked under, leaning slightly forward, holding the creatina jar loosely in both hands resting in her lap, looking softly toward the camera with a natural warm expression"` |
| `MODEL_CASTING_DIRECTION` | sim | — | `"Brazilian woman, late 50s to early 60s, natural grey hair preserved (not dyed), expression lines visible around eyes and mouth, warm genuine smile, no heavy cosmetic surgery look, diverse ethnicity representation welcomed"` |
| `WARDROBE_DESCRIPTION` | sim | — | `"an oversized golden amber silk blouse, matching wide-leg trousers in the same tone, bare feet or simple tan sandals — all in the {DOMINANT_COLOR_NAME} palette"` |
| `HEADLINE` | sim | — | `"FORTE AOS 60."` (max 6 words) |
| `HEADLINE_FONT` | sim | — | `"Futura Medium"` / `"Avenir Book"` |
| `HEADLINE_COLOR` | sim | — | `"pure white #FFFFFF"` ou `"solid dark brown #2C1810"` |
| `CTA_TEXT` | não | `"DESCOBRIR"` | `"CONHECER"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (identity + benefit):**
```
Aos 60, dona Cláudia faz yoga às 7h, cuida do jardim às 11h e joga com os netos à tarde.

Segredo? Pureza laboratorial, uma dose por dia, 100 dias por pote.
Creatina Douravita 300g — pensada pra quem já chegou aos 60 e quer continuar chegando.
```

**Primary Text — Variação B (aspirational direct):**
```
Forte aos 60. Brilhante aos 70. 🌅

Creatina Douravita 300g — a dose dourada pra quem vive bem mais que sobrevive.
Pureza laboratorial. Preço honesto. Feito no Brasil.
```

**Primary Text — Variação C (lifestyle story):**
```
A melhor versão dos 60 não é voltar a ser 30.
É ser 60 com energia, com vontade, com dias inteiros pra aproveitar.

Creatina Douravita 300g. Pega o teu.
```

**Título do anúncio (headline):**
- A: `Forte aos 60`
- B: `A dose dourada dos 60+`
- C: `Energia que combina com você`

## Variações A/B do Formato

1. **V1 — Ambiente Externo:** modelo em jardim/varanda/beira-mar integralmente na cor dominante (flores amarelas, mar turquesa saturado). Abre o universo para além do interior.
2. **V2 — Close Editorial:** crop em rosto + mão segurando produto, lighting dramatic-soft, cor dominante nas paredes desfocadas ao fundo. Mais íntimo.
3. **V3 — Duo (2 modelos):** casal 60+ ou 2 amigas na mesma paleta, interagindo (conversando, rindo juntos). Connection amplified.
4. **V4 — Cozinha Colorida:** modelo cozinhando/fazendo smoothie com produto, tudo em cor dominante (utensílios coloridos, frutas da cor). Context of use.
5. **V5 — Ritual Matinal:** modelo na cama/penteadeira/banheiro pela manhã com produto como parte da rotina, lighting warm-glow.
6. **V6 — Activity Specific:** modelo 60+ praticando pilates/yoga/caminhada em roupa da cor dominante, produto ao lado — active aspirational.

## Compliance (BR)

- **Saúde/Suplementos (ANVISA):** modelo não pode alegar cura ou "mudança corporal" no headline/imagem. Pode mostrar energia, vitalidade, rotina saudável. "Forte aos 60" = abstrato, OK.
- **Meta Ads:** aspiracional 55+ é MUITO bem rankeado (audiência underserved). Raramente reprovado se modelo é 55+ real, não modelo jovem "simulando idade".
- **Douravita 55+:** CRÍTICO — usar modelo REAL 55-65 anos, sem dye de cabelo, sem botox óbvio, sem retouching excessivo. Audiência detecta e rejeita "fake grandma" imediatamente.
- **Ageism check:** cenário não pode ser "casa de descanso triste" nem "mansão aristocrática inatingível". Casa/ambiente aspiracional mas CRÍVEL para renda média-alta brasileira.

## Export Specs

- Formato: PNG (preservar cor saturada sem banding) ou JPG 94%
- Color space: sRGB (não P3 — Meta converte e cor shifta)
- Peso máx: 1.5 MB
- DPI: 72
- Nome do arquivo: `G09-{produto-slug}-{cor-dominante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Ajuste de cor de pele em Capture One/Photoshop (gel às vezes distorce tom natural, precisa correção seletiva)
- Logo em rodapé
- Disclaimer ANVISA
- Refinamento de textura de tecido (Nano Banana às vezes chapa)
- Dodge & burn sutil em rosto/mãos do modelo para editorial polish

## Erros Comuns

1. **Modelo jovem demais:** ICP é 55+, modelo tem que ser 55+. Modelo 30 com "cabelo pintado de grisalho" não engana ninguém.
2. **Pose rígida "apresentando produto":** destrói autenticidade. Produto tem que estar nas mãos de forma NATURAL (segurando casual, colocando na mesa, abrindo o pote).
3. **Cor dominante não comprometida:** uma almofada verde num set dourado quebra o encanto. Absoluta disciplina cromática.
4. **Pele supersaturada pelo gel:** gel forte demais (50%+) faz modelo parecer Shrek dourado. 15-20% é o limite.
5. **Expressão de catálogo:** sorriso forçado, olhar vazio = falha total. Expressão genuína é 50% do impacto.
6. **Set muito vazio:** parece estúdio sem orçamento. Adicionar 2-3 objetos tonais (vaso, quadro, almofada, livro) na cor da paleta para dar textura.
7. **Headline vendedor:** "COMPRE AGORA 20% OFF" quebra o aspiracional. Formato é identidade, não promo — deixar promo para F121-family.
