---
id: F390
template_version: 2.0
name: Story-Driven / Narrative Arc
category: Lifestyle
subcategory: Brand & Storytelling
industry: multi
ad_type: static
angles: [narrativa, historia, transformacao, conexao]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [brand-awareness, storytelling, connection, founder-led]
avoid_for: [bofu-direto, flash-sale, b2b-tech]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,               name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,            name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,        name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,            name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,               name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,            name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: meta_audience_network, name: "Meta Audience Network",  aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_feed_square,   name: "Taboola Square",         aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_midarticle,    name: "Taboola Midarticle",     aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: yt_masthead,           reason: "Wide pode ser usado, mas formato é portrait-first" }
    - { id: gdn_leaderboard,       reason: "728x90 — narrativa não cabe" }
    - { id: gdn_mobile_banner,     reason: "320x50 — idem" }
    - { id: gdn_large_mobile,      reason: "320x100 — idem" }
    - { id: fb_right_column,       reason: "Thumbnail mata a leitura" }
---

# Story-Driven / Narrative Arc

Anúncio estático que apresenta um mini-arco narrativo numa única imagem: personagem + problema + transformação + produto como agente. Funciona por empatia e identificação — ideal para marcas com origem/fundador com história relevante.

## Psicologia

- **Transporte narrativo (Green & Brock):** histórias reduzem resistência crítica e criam identificação emocional com o protagonista.
- **Ponte de empatia:** reconhecer-se no personagem transfere as emoções da história para a marca.

## Visual DNA

**Paleta:** Tom editorial magazine (#F5F1E8 creme, #2C2620 marrom, #8B7355 terroso). Acento discreto da marca. Texto preto ou creme.

**Tipografia:** Serif editorial para headline/story (Canela, Playfair Display); Inter para body e crédito. Headline 36-44pt.

**Iluminação:** Natural janela / golden hour, soft shadows blur 25px 25% opacidade. Catchlight nos olhos do protagonista.

**Fundo:** cena real ou estúdio com dressing natural. 4% grain editorial.

**Saturação:** média-baixa, Kodak Portra palette.

## Layout por Aspect Ratio

**1:1 / 4:5:**
1. 60% esquerda: retrato/cena do protagonista em momento significativo
2. 40% direita: texto editorial em 3-5 linhas — setup + transformação + resolução curta
3. Headline serif no topo da coluna de texto
4. Crédito/nome do protagonista em itálico pequeno
5. Logo bottom-right

**9:16:**
- Safe zones: topo 250px, base 250px
- 15-55%: retrato/cena vertical
- 55-85%: texto editorial centralizado
- 85-92%: crédito + logo

**16:9:** NÃO SUPORTADO para feed estático (formato é vertical-first); suportado em Taboola midarticle como editorial-native, requer reformatar texto.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial story-driven ad in {ASPECT_RATIO} aspect ratio featuring {PROTAGONIST_DESCRIPTION} whose story connects to {PRODUCT_NAME}.

COMPOSITION (portrait + narrative column):
- Left 60% width: photorealistic portrait of {PROTAGONIST_DESCRIPTION} in {STORY_SETTING} — natural window light or golden hour, catchlight in eyes, soft diffused shadows blur 25px 25% opacity, Kodak Portra 400 color palette, documentary editorial
- Right 40% width: text column on clean cream background #F5F1E8
  - Top: serif headline "{STORY_HEADLINE}" in Canela/Playfair 40pt, dark brown #2C2620, max 2 lines
  - Middle: body story "{STORY_BODY}" in Inter Regular 22pt brown #40342B, 4-5 lines, generous line-height
  - Bottom: credit line "— {PROTAGONIST_CREDIT}" in italic 18pt gray
- Bottom-right corner: brand mark "{BRAND_NAME}" 5% width, muted tone
- Optional: {PRODUCT_HERO_VISUAL} as subtle incidental element in protagonist's hand or scene, never hero

STYLE:
- Editorial magazine photography, NYT Magazine / Time profile reference
- Low-medium saturation, natural warmth, zero advertising polish
- Protagonist is the hero; product is contextual detail
- All text elements use solid flat colors with correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Protagonist portrait (face, eyes)
2. Story headline
3. Story body
4. Credit line
5. Brand mark

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-55%: vertical portrait
- 55-85%: text column centered (headline + body + credit)
- 85-92%: brand mark centered
Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Multivitamínico Douravita"` |
| `PRODUCT_HERO_VISUAL` | não | — | `"amber jar on kitchen counter"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"documentary"` |
| `PROTAGONIST_DESCRIPTION` | sim | — | `"Brazilian woman 63 in kitchen, morning light"` |
| `STORY_SETTING` | sim | — | `"her Niterói apartment kitchen, 7am"` |
| `STORY_HEADLINE` | sim | — | `"Lúcia voltou a cozinhar cedo."` |
| `STORY_BODY` | sim | — | `"Depois de dois anos tomando 5 remédios, ela simplificou. Hoje é café, ovo e Douravita."` |
| `PROTAGONIST_CREDIT` | sim | — | `"Lúcia F., 63, Niterói"` |
| `BRAND_NAME` | sim | `"Douravita"` | `"Douravita"` |
| `TONE` | sim | `"documentary"` | `"documentary"` / `"editorial"` / `"intimate"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A:**
```
"Não é que eu estava doente. Só cansada demais pra fazer as coisas que gosto."

Lúcia tem 63 anos, mora em Niterói e voltou a acordar 6h pra fazer pão.

O multivitamínico não fez o pão. Mas deu energia pra ela fazer.

Douravita.
```

**Primary Text — Variação B:**
```
A gente entrevistou 40 clientes nesse ano.

90% disseram a mesma coisa: "não é que eu quero emagrecer ou ficar forte. É que eu quero VOLTAR."

Voltar a cozinhar. A caminhar. A ter paciência com neto.

É pra esse voltar que a Douravita existe.
```

**Primary Text — Variação C:**
```
Cada pote é um nome.

Lúcia, 63. Voltou a fazer pão.
Carlos, 58. Voltou a correr no parque.
Dona Ivete, 71. Voltou a plantar.

Douravita — histórias reais, compridas.
```

**Título do anúncio (headline):**
- A: `Lúcia voltou a fazer pão`
- B: `Histórias reais, 55+`
- C: `Voltar é possível`

## Variações A/B do Formato

1. **V1 — Full-bleed sem coluna:** foto ocupa 100% do frame, texto flutua em overlay com plate semitransparente. Mais cinematográfico, menos editorial.
2. **V2 — Tríptico vertical:** 3 fotos da vida da protagonista empilhadas + texto ao lado. Narrativa espacial.
3. **V3 — Só texto:** remove a foto, deixa typewriter-style story + nome/cidade. Funciona como respeito (anonimato) para temas sensíveis.

## Compliance (BR)

- **CDC Art. 37:** história de cliente real exige consentimento escrito + direito de imagem. Se protagonista é ficcional, indicar "representação"; se é real, creditar.
- **Meta Ads:** testemunhos de saúde exigem disclaimer "resultados variam".
- **ANVISA:** suplemento — história não pode implicar cura ("curou depressão"). Focar em estado (energia, disposição, qualidade de vida).

## Export Specs

- Formato: JPG 90% ou PNG
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F390-{protagonista-slug}-{variante}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo refinado final
- URL / short link
- Selos regulatórios (ANVISA)
- Disclaimer "Resultados variam"
- QR code
- Botão CTA com seta

## Erros Comuns

1. **Texto pequeno demais:** se body copy não é legível em mobile, é desperdício. Mínimo 22pt.
2. **Protagonista stock:** se a foto parece agência, todo o storytelling rui. Casting real ou IA com textura imperfeita.
3. **Produto no centro:** se o pote vira hero, formato vira F121. Produto é mencionado, não exibido.
