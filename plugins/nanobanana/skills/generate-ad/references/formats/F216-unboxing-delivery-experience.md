---
id: F216
template_version: 2.0
name: Unboxing / Delivery Experience
category: E-Commerce & DTC
subcategory: Unboxing & Post-Purchase
industry: multi
ad_type: static
angles: [experiencia-sensorial, premium-feel, surprise-delight, social-proof]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [premium-conversion, gift-positioning, retargeting, brand-story]
avoid_for: [commodity-low-margin, flash-sale-pura, b2b-enterprise]
event_tags: [natal, dia-dos-namorados, dia-das-maes, black-friday-premium, holiday-gifting]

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
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumb",  aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: taboola_midarticle,  reason: "Native — estética de unboxing é muito promocional para mid-article" }
    - { id: gdn_leaderboard,     reason: "728x90 — cena de unboxing não cabe em altura baixa" }
    - { id: gdn_mobile_banner,   reason: "320x50 — sem espaço" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem" }
    - { id: gdn_medium_rectangle, reason: "300x250 — detalhes da experiência se perdem" }
    - { id: fb_right_column,     reason: "Low-res — texturas da embalagem ilegíveis" }
---

# Unboxing / Delivery Experience

Anúncio estático que captura o momento da experiência de abrir a embalagem — caixa parcialmente aberta, papel de seda revelando produto, cartão escrito à mão, kit completo distribuído em flat-lay. O foco é vender a experiência sensorial, não só o produto. Usar para justificar preço premium, posicionar para gifting, e fazer retargeting com promessa experiencial.

## Psicologia

- **Antecipação + revelação:** cérebro processa "coisa parcialmente revelada" como promessa — dopamina é liberada pela antecipação mais do que pela posse. Foto no momento da abertura ativa esse circuito.
- **Sinal de cuidado como valor:** embalagem caprichada + papel de seda + cartão manuscrito sinaliza "a marca se importa" — transferido para percepção de qualidade do produto dentro.

## Visual DNA

**Paleta (uso exato):**
- Tons aspiracionais, editoriais — inspiração revista lifestyle
- Fundo: mármore branco #F5F5F4, madeira clara #E7D9C4, linho cru #D6CFC4, ou escuro sofisticado #1A1410
- Embalagem da marca: cores autênticas da marca, frequentemente em tons neutros premium (kraft + acento colorido)
- Papel de seda: branco, rosa-pó #FCE7E7, verde-sálvia #D1DBC9, ou cor da marca
- Texto overlay: branco sobre fundo escuro, navy #1A1A2E sobre fundo claro
- Dourado #D4A574 ou preto como accent

**Tipografia:**
- Headline curto (se houver): Serif elegante (Didot, Playfair) ou sans-serif fino (Inter Light) 36-48pt
- Sub-copy: Serif Regular ou Sans-serif Medium 18-22pt
- Nome da marca: Small caps 14-18pt
- Muito pouco texto — a imagem fala

**Iluminação:** luz natural overhead (top-down flat-lay) ou lateral soft (70°). Key light + fill, sem sombra dura. Inspiração foto editorial de revista (Vogue, Monocle, Kinfolk).

**Shadow:** sombras naturais suaves dos elementos (caixa, produto, papel) — ângulo conforme a luz, blur 16-24px, 20% opacidade. Sombra realista, não artificial.

**Fundo:** superfície real texturizada (mármore, madeira, tecido de linho). Evitar fundo "limpo infinito" de produto — o ambiente é parte da estética.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Flat-lay top-down ou 3/4 angle com composição "cena aberta":
   - Caixa da marca em diagonal, tampa levantada ou ao lado
   - Papel de seda visível em protrusion
   - Produto principal parcialmente revelado
   - Acessórios: cartão manuscrito, selo de cera, laço de fita, brinde complementar
   - Elementos de ambiente: xícara de café, flor, planta
2. Overlay de texto MÍNIMO — se houver, em canto: headline serif + marca
3. CTA mínimo ou ausente — o ad é branding/experiencial

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Composição vertical — mão aparecendo de baixo segurando o produto que acabou de tirar da caixa; caixa e papel na parte inferior
- Headline top 15% em gradient translúcido para legibilidade
- Mínimo CTA bottom

**16:9 (wide — yt_masthead, taboola):**
- Flat-lay horizontal wide com elementos dispostos em linha — caixa esquerda, papel de seda centro, produto direita
- Texto em faixa lateral ou sobreposto em área neutra

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial Unboxing / Delivery Experience ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

SCENE:
- Composition: {COMPOSITION_TYPE} — either "top-down flat-lay" OR "3/4 angle opening moment"
- Main elements arranged organically (not symmetrical, not cluttered):
  - Opened branded box: {BOX_DESCRIPTION} — e.g., matte black box with gold foil logo, kraft paper box with minimal label, cream box with embossed wordmark; lid visible tilted open or set aside
  - Tissue paper: {TISSUE_COLOR} soft tissue paper emerging from box, crinkles natural
  - Product(s) partially revealed: {PRODUCT_DESCRIPTION} — product hero positioned so it's clearly the star but still feels like a "moment of opening"
  - Handwritten thank-you card: small cream card with real handwriting ink saying "{CARD_MESSAGE}"
  - Accessories: {ACCESSORIES} — e.g., wax seal, fabric ribbon, small extra gift, botanical sprig, branded sticker
- Environmental props (subtle, not dominating): coffee cup, single flower stem, potted plant, open magazine, linen napkin

ENVIRONMENT:
- Surface: {SURFACE} — white marble / light wood / raw linen cloth / dark textured stone
- Background completely out of frame (flat-lay) or softly blurred (3/4 angle)

LIGHTING:
- Soft natural light from 70 to 90 degree angle
- Key + fill, no hard shadows, editorial magazine feel
- Warm temperature (3800K-4200K)
- Real natural shadows on surface, blur 20px, 20% opacity

PALETTE:
- Editorial neutrals with one brand accent color
- No saturated or neon colors unless brand-authentic

TEXT OVERLAY (minimal):
- Optional headline "{HEADLINE}" in serif or elegant sans-serif 40pt, small placement corner, high contrast over its local area
- Brand signature "{BRAND_NAME}" in small caps 16pt subtle corner
- Optional micro-CTA "{CTA_TEXT}" small text 16pt bottom-corner

STYLE:
- Editorial lifestyle photography — think Aesop, Glossier, Apothéke unboxing shots
- Authentic imperfection: crinkle on tissue, slight off-center product, natural hand-shadows
- Absolutely photographic, no illustrations or graphics
- Correct spelling mandatory on card and overlay text
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product partially revealed
2. Opened box + tissue paper
3. Handwritten card
4. Accessories
5. Headline overlay
6. Brand signature

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical reveal moment:
- Safe zones: avoid top 250px and bottom 250px
- Upper 60%: hand emerging from bottom-frame holding product just lifted from box, product dominant
- Lower 60-85%: opened box with tissue paper visible, card beside box
- Headline 10-20% in top gradient area
- Minimal CTA 85-92%

Lighting, palette, photographic style identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola)

```
Replace COMPOSITION with horizontal flat-lay wide:
- Elements distributed left to right:
  - Left 30%: opened box with tissue visible
  - Center 30%: product(s) laid out
  - Right 40%: card, accessories, environmental props
- Headline in upper-left negative space in serif
- Brand signature bottom-right

Lighting, palette, shadow specifications identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"supplement"` (supplement/cosmetic/apparel/home-goods/coffee) |
| `PRODUCT_STYLE` | sim | `"premium-minimalist"` | `"premium-minimalist"` / `"artisan-warm"` / `"luxury-bold"` |
| `COMPOSITION_TYPE` | sim | `"top-down flat-lay"` | `"top-down flat-lay"` / `"3/4 angle opening moment"` |
| `BOX_DESCRIPTION` | sim | — | `"matte black cardboard box with gold foil DOURAVITA logo on lid, lid tilted open at 45 degrees"` |
| `TISSUE_COLOR` | sim | — | `"cream-colored soft tissue paper"` |
| `PRODUCT_DESCRIPTION` | sim | — | `"300g matte-black creatine jar partially emerged from tissue, gold foil label visible"` |
| `ACCESSORIES` | sim | — | `"cream handwritten thank-you card, small wax seal with DV monogram, natural twine bow"` |
| `CARD_MESSAGE` | sim | — | `"Obrigado por confiar na sua saúde — Equipe Douravita"` |
| `SURFACE` | sim | — | `"warm-toned light marble"` |
| `HEADLINE` | não | — | `"Cada detalhe, pensado"` |
| `CTA_TEXT` | não | — | `"Descobrir a linha"` |
| `TONE` | sim | `"premium-warm"` | `"premium-warm"` / `"clean-minimalist"` / `"celebratory"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (experiencial):**
```
A caixa chega até você. Você abre.

Papel de seda. Cartão escrito à mão. Pote de creatina pesando o exato 300g.

É assim que a gente entrega na Douravita — porque o seu cuidado com a saúde começa antes do primeiro scoop.

Frete grátis acima de R$ 99.
```

**Primary Text — Variação B (posicionamento premium):**
```
A Douravita é suplemento. Mas a gente entrega como se fosse presente.

Porque, em última instância, é mesmo: um presente pra você mesmo, pra sua saúde, pra sua rotina.

Pote de creatina + multivit em caixa preta com selo de cera. R$ 159 o kit, frete grátis.
```

**Primary Text — Variação C (gifting):**
```
Presente prático pra quem ama: kit Douravita — creatina + multivit, entregue em embalagem que vale a foto.

Ideal pra pai, mãe, parceiro(a) que começou a cuidar da saúde nesse ano.
```

**Título do anúncio (headline):**
- A: `Cada detalhe, pensado`
- B: `Kit Douravita — entregue como presente`
- C: `Suplemento que chega especial`

## Variações A/B do Formato

1. **V1 — Mão em Cena:** mão humana aparecendo em canto segurando o cartão ou tocando o produto. Mais humano, menos still-life. Gera mais identificação (até 30% mais CTR em retargeting).
2. **V2 — Minimalista Extremo:** apenas caixa + produto + um único acessório (ex: selo de cera). Muito menos elementos, estética tipo Aesop/Muji. Para marcas de luxo ou beleza premium.
3. **V3 — Gift Bundle:** multiple produtos da marca visíveis formando kit (3+ itens). Ideal para campanha de gifting (Natal, Dia das Mães). Mostra valor agregado.

## Compliance (BR)

- **CDC + Art. 37:** embalagem mostrada no ad deve corresponder à embalagem real que o cliente receberá. Se o ad mostra caixa com papel de seda mas cliente recebe embrulho simples, gera reclamação/devolução.
- **Meta Ads:** ok. Frases de "frete grátis" precisam ser verdadeiras — se há condição mínima (ex: R$ 99+), deve estar no ad ou landing.
- **Produto saúde (Douravita):** embalagem não pode conter claim médico não-aprovado. Se no ad o cartão manuscrito diz "cura cansaço", viola — manter linguagem de "confiança", "bem-estar", "rotina".

## Export Specs

- Formato: JPG 92% (fotos unboxing comprimem bem) ou PNG se detalhes tipográficos críticos
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F216-{marca-slug}-{kit-slug}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo oficial da marca (modelo erra frequentemente em foil/metallic)
- Fotografia real do produto se disponível (unboxing real > mockup IA para performance)
- QR code para landing de compra
- URL / short link
- Mensagem manuscrita autêntica (substituir a "handwriting" do modelo por scan de handwriting real)
- Selo de frete grátis / prazo de entrega

## Erros Comuns

1. **Cena over-composta:** 10+ elementos empilhados vira clichê Pinterest. Manter 5-6 elementos máximo, com respiração visual.
2. **Texto grande sobre imagem editorial:** headline gigante mata a atmosfera. Se houver texto, mínimo, discreto, canto.
3. **Embalagem que não existe:** se o ad mostra caixa custom + papel de seda + cartão, mas a marca entrega em embrulho plástico simples, cria expectativa quebrada. Produzir ad só após a experiência de unboxing real estar alinhada.
