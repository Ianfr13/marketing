---
id: F137
template_version: 2.0
name: Unboxing Experience Preview
category: E-Commerce & DTC
subcategory: Experiencia de Entrega
industry: multi
ad_type: static
angles: [antecipacao, experiencia, premium, social-proof]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [conversao-direta, retargeting, premium-positioning, gift-giving, brand-awareness]
avoid_for: [cold-audience-commodity, b2b-enterprise, formatos-urgencia-pura]
event_tags: [holiday-season, gift-seasons, launch]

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
    - { id: taboola_feed_square,    name: "Taboola Feed Square",   aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_midarticle,     name: "Taboola Midarticle",    aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: yt_masthead,            reason: "16:9 wide distorce caixa aberta em primeiro plano" }
    - { id: gdn_leaderboard,        reason: "728x90 — detalhes da embalagem perdem legibilidade" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaco para cena de unboxing" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res desktop — perde textura e brilho premium" }
funnel_stage_primary: bofu
---

# Unboxing Experience Preview

Anuncio estatico que simula o momento de abertura da embalagem — caixa aberta, paper filler premium, produto emergindo, brindes visiveis. Vende a experiencia de receber, nao so o produto. Usar para reforcar posicionamento premium, justificar preco ou criar antecipacao em temporada de presentes.

## Psicologia

- **Recompensa antecipada:** o cerebro libera dopamina so de ver a caixa aberta — antecipa o "momento meu" e transfere sensacao positiva para a marca.
- **Percepcao de valor premium:** cuidado na embalagem sinaliza cuidado no produto — o olho capta papel crepe, selo de cera, kraft texturizado como "esta marca se importa".

## Visual DNA

**Paleta (uso exato):**
- Fundo: textura madeira clara (#E8DFD3) ou marmore branco (#F5F5F0) ou tecido linho cru (#EDE6DA)
- Caixa externa: kraft natural (#C19A6B) ou preto mate premium (#1C1C1C)
- Paper filler: papel crepe bege-claro (#F4ECD8) ou verde-sage (#B5C7A3)
- Selo/fita: dourado metalico (#D4AF37) ou vermelho borgonha (#722F37)
- Produto hero: cor natural sem ajuste
- Microcopy: branco quente (#FAF7F0) ou preto suave (#2C2C2C)

**Tipografia:**
- Headline (opcional): Playfair Display Bold 32pt ou Montserrat Light 36pt (elegancia, nao impacto)
- Microcopy: Inter Regular 16pt
- Usar pouco texto — deixar a imagem contar

**Iluminacao:** key light overhead a 70° (top-down cenografico) light **soft** difusa, simulando luz natural de janela pela manha. Rim light sutil nas bordas da caixa (contra-luz quente 3200K). Drop shadow da caixa: angulo 90° abaixo, blur 35px, opacidade 25%.

**Fundo:** textura real com 8-12% grain fotografico (nao digital). Foco seletivo — caixa e produto nitidos, fundo com leve bokeh 15%.

**Camera:** angulo 3/4 alto (top-down 45°), lente 50mm equivalente, depth of field moderado.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Caixa aberta ocupa 60-70% do frame, angulo 3/4 alto
2. Produto hero emergindo do interior, envolto em paper filler
3. Tampa da caixa visivel ao fundo ou lateral com logo/selo
4. Acessorios/brindes espalhados ao redor: cartao de agradecimento, sachet, amostra, adesivo da marca
5. Headline opcional no canto superior (max 5 palavras): "{HEADLINE_EXPERIENCE}"
6. Microcopy no rodape (max 8 palavras): "{SUB_COPY}"
7. Sem CTA visual forte — a legenda leva o clique

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 20%: Headline opcional
- 20-80%: Caixa aberta centralizada, camera levemente mais top-down, produto emergindo vertical
- 80-90%: Microcopy + call suave "{CTA_TEXT_SUAVE}"

**16:9:** NAO SUPORTADO. Wide achata a profundidade da caixa. Usar F139 (Flat Lay Product Banner) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium Unboxing Experience Preview ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, shot in editorial lifestyle photography style.

COMPOSITION (three-quarter high angle):
- Background: {BACKGROUND_SURFACE} natural texture (light wood, marble, or linen) with soft photographic film grain, subtle vignette at corners
- Main element (60-70% of frame): open {BOX_STYLE} cardboard box, viewed from three-quarter high angle, lid tilted open at 120 degrees and visible in background showing embossed brand logo
- Inside the box: {FILLER_VISUAL} (crinkle paper, tissue paper, or sage wood shavings) cradling the hero product
- Hero product: {PRODUCT_HERO_VISUAL}, partially lifted/emerging from the filler, photorealistic natural lighting, no floating
- Around the box on the surface: {ACCESSORY_ITEMS} (thank-you card, branded sticker, sample sachet, ribbon piece) arranged organically
- Optional wax seal or gold foil ribbon detail on the flap
- Lighting: overhead soft diffused key light at 70 degrees simulating morning window light, subtle warm rim light (3200K) along box edges, drop shadow beneath box at 90 degrees with 25% opacity and 35px blur, selective focus with light bokeh on background
- Optional top-left corner: headline "{HEADLINE_EXPERIENCE}" in elegant serif or light sans, maximum 5 words, small scale
- Optional bottom: microcopy "{SUB_COPY}" in Inter Regular 16pt, max 8 words

STYLE:
- Editorial lifestyle photography, Kinfolk magazine aesthetic, premium DTC brand feel
- Natural warm tones, no oversaturation, film-like color grading
- Texture-forward: visible paper crinkle, wood grain, fabric weave
- No UI overlays, no price tags, no discount badges — this is brand experience, not promo
- All text with correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Open box with product emerging
2. Paper filler and interior visible
3. Hero product
4. Brand detail on lid
5. Accessory items
6. Headline and microcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical top-down tilted layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 20%: small elegant headline "{HEADLINE_EXPERIENCE}" in serif light
- 20-80%: open box centered, camera angled more top-down (60 degrees), product emerging vertically from filler
- 80-90%: microcopy and subtle CTA "{CTA_TEXT_SUAVE}"

Everything else (style, palette, lighting, editorial grade) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Kit Creatina Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with gold foil label, 300g creatine"` |
| `BOX_STYLE` | sim | `"kraft natural"` | `"kraft natural"` / `"matte black"` / `"forest green"` |
| `BACKGROUND_SURFACE` | sim | `"light oak wood"` | `"light oak wood"` / `"white marble"` / `"linen fabric"` |
| `FILLER_VISUAL` | sim | `"beige crinkle paper"` | `"beige crinkle paper"` / `"sage green tissue"` / `"kraft shreds"` |
| `ACCESSORY_ITEMS` | sim | — | `"thank-you card, branded sticker, small sample sachet"` |
| `HEADLINE_EXPERIENCE` | nao | — | `"BEM-VINDO A DOURAVITA"` |
| `SUB_COPY` | nao | — | `"cada detalhe pensado pra voce"` |
| `CTA_TEXT_SUAVE` | nao | `"CONHECER"` | `"SABER MAIS"` |
| `TONE` | sim | `"premium-warm"` | `"premium-warm"` / `"minimal-clean"` / `"luxury-cold"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"luxury"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (sensorial):**
```
Nosso pacote nao chega dentro de um saco plastico.

Chega numa caixa preta, papel crepe verde-sage, cartao escrito a mao e o pote envolto como presente.

Porque suplemento bom merece recebimento bom.
```

**Primary Text — Variação B (emocional premium):**
```
A gente embala como voce merece.

Caixa preta fosca, detalhes em dourado, papel crepe macio, cartao de agradecimento. Detalhe por detalhe.

Suplemento premium comeca na entrega.
```

**Primary Text — Variação C (storytelling):**
```
Vai chegar assim.

Caixa preta, abertura no capricho, pote envolto em papel crepe. Cartao com seu nome escrito a mao.

Faz sentido cuidar do que cuida de voce.
```

**Título do anuncio (headline):**
- A: `Experiencia premium completa`
- B: `Mais que um produto`
- C: `Receba como presente`

## Variações A/B do Formato

1. **V1 — Flat Lay Overhead:** camera 100% top-down, caixa aberta vista de cima, produto + acessorios arranjados geometricamente. Mais estilizado, funciona bem para moda e beleza.
2. **V2 — Hand Holding:** adicionar maos femininas/masculinas tocando a caixa em uma das bordas — humaniza, aumenta conversao com publico emocional.
3. **V3 — Dark Moody:** substituir fundo claro por madeira escura + iluminacao chiaroscuro lateral. Percepcao luxury masculino, premium cold.

## Compliance (BR)

- **CDC Art. 31 (informacao de produto):** o conteudo mostrado (brindes, acessorios) deve corresponder ao que o cliente recebe. Se cartao a mao e simulacao, indicar "imagem ilustrativa" na legenda.
- **Meta Ads:** formato neutro, alta taxa de aprovacao. Evitar selos de "oferta" na imagem — quebra a estetica e pode disparar revisao.
- **Produto saude (Douravita):** embalagem nao pode sugerir efeito terapeutico. Manter visual como branding/experiencia, sem promessa de resultado.

## Export Specs

- Formato: JPG 92% (qualidade fotografica, ainda <1MB) ou PNG para nitidez de texto
- Color space: sRGB
- Peso max: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F137-{produto-slug}-unboxing-{variante}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo nao deve tentar gerar estes elementos — adicionar em overlay via Figma:
- Logo oficial vetorizado no cartao (modelo gera distorcido)
- Nome escrito a mao (usar fonte handwritten real)
- URL / handle Instagram no rodape
- Selos regulatorios ANVISA
- Seta/icone se CTA for necessario

## Erros Comuns

1. **Embalagem generica:** caixa marrom sem detalhe de marca nao diferencia — o formato so funciona se a embalagem em si for premium. Se a marca nao tem embalagem premium, usar F139 ou F140.
2. **Muito texto na imagem:** o formato vende sensacao, nao informacao. Mais que 1 headline + 1 microcopy destroi a estetica editorial.
3. **Iluminacao dura:** flash direto ou key light a 0° destruir a sensacao de "manha no balcao da cozinha". Sempre luz difusa de janela.
