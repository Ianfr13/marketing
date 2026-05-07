---
id: F441
template_version: 2.0
name: Collaboration / Co-Create
category: Launches & Crowdfunding
subcategory: Brand Collab & Co-Creation
industry: multi
ad_type: static
angles: [colab, co-branding, transferencia-autoridade, edicao-especial]
funnel_stages: [tofu, mofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [launch, brand-awareness, cross-audience, collector-edition]
avoid_for: [flash-sale, cold-impulse-puro, commodity]
event_tags: [launch, collab, co-branding, special-edition]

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
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — colab com co-branding viola diretriz editorial" }
    - { id: taboola_feed_square,    reason: "Native — logos duplos parecem promoção comercial" }
    - { id: taboola_midarticle,     reason: "Native — colab fora de contexto editorial" }
    - { id: gdn_leaderboard,        reason: "728x90 — dois logos + produto + tag não lêem" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res perde os dois logos em clareza" }
---

# Collaboration / Co-Create

Anúncio estático apresentando colaboração entre a marca principal e um parceiro (outra marca, criador, artista, atleta) com produto exclusivo da colab em destaque. Ambos os logos coexistem com símbolo "×" no meio, produto com branding híbrido. Usar para transferência de autoridade entre audiências, launch de edição colaborativa e eventos culturais.

## Psicologia

- **Transferência de autoridade cruzada:** audiência do parceiro importa credibilidade para sua marca e vice-versa — colab é endorsement formalizado.
- **Exclusividade + colecionável cultural:** produto de colab tem valor simbólico além do funcional — fã do parceiro compra mesmo sem precisar do produto.

## Visual DNA

**Paleta (uso exato):**
- Fundo: deve ser uma fusão das duas identidades OU neutro (off-white #F5F5F0 / preto #0D0D0D) para não competir
- Cada marca mantém sua cor principal em área balanceada (50/50 ou simétrica)
- Texto "×" ou "COLLAB": preto ou dourado (#C9A15C), grande e central
- Produto com label híbrido visível
- Acento de exclusividade: dourado foil ou cromado

**Tipografia:**
- "COLLAB" ou "COLABORAÇÃO": DM Mono Bold uppercase letter-spacing +300
- Símbolo "×" (vezes) entre logos: serif italic grande (Didot / Playfair Italic)
- Nome dos parceiros: respeitar tipografia oficial de cada marca
- Nome da edição: Inter Black uppercase
- CTA: Inter SemiBold uppercase

**Iluminação do produto:** luz editorial premium, key light a 30° de cima-esquerda, iluminação equilibrada (sem favorecer visualmente uma marca). Shadow suave: ângulo 30°, blur 40px, opacidade 20%.

**Fundo:** neutro ou com sutil gradient combinando as duas paletas. Noise 3%. Opcional: linha vertical fina central simbólica separando e unindo as duas identidades.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Topo: "COLLAB" ou "COLABORAÇÃO" em faixa fina centralizada
2. Linha de logos no terço superior: logo da marca A à esquerda, símbolo "×" grande no centro, logo do parceiro B à direita — todos alinhados horizontalmente
3. Produto hero no centro (40% da largura), com label híbrido mostrando os dois nomes/logos
4. Nome da edição especial abaixo do produto ("ED. ESPECIAL LONGEVIDADE × CASA SANTA LUZIA")
5. Micro-info de exclusividade: "apenas nas duas marcas · outubro 2026"
6. CTA retangular discreto ("VER A COLAB")
7. Bottom strip: "disponível em douravita.com.br + casasantaluzia.com.br"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-10%: tag COLLAB
- 10-25%: logos empilhados (marca A topo, × meio, marca B abaixo) OU linha horizontal com ambos
- 25-70%: produto hero vertical com label híbrido
- 70-78%: nome da edição
- 78-88%: micro-info de exclusividade
- 88-95%: CTA
- 95-100%: canais de venda

**16:9 (wide — yt_masthead):** SUPORTADO. Layout wide clássico de colab — produto centralizado, logo A à esquerda, × e logo B à direita, nome da edição abaixo em caixa única centralizada.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium Collaboration / Co-Create launch ad in {ASPECT_RATIO} aspect ratio for the special edition "{COLLAB_EDITION_NAME}" — a collaboration between {BRAND_A_NAME} and {BRAND_B_NAME}.

COMPOSITION (horizontal layout):
- Background: {BACKGROUND_TONE} (neutral off-white #F5F5F0 OR elegant black #0D0D0D OR subtle vertical gradient blending the two brand palettes) with 3% grain, optional thin vertical center line suggesting symbolic union
- Top 8%: thin centered bar with "COLLAB" in DM Mono Bold uppercase letter-spacing +300, color based on background contrast
- Upper 10-25%: horizontal line of logos — {BRAND_A_LOGO_DESC} on the left, large serif italic "×" in the center (Didot or Playfair Italic style, occupying ~8% of image width), {BRAND_B_LOGO_DESC} on the right. Logos balanced in visual weight, neither dominates.
- Center 28-70%: photorealistic hero of {COLLAB_PRODUCT_VISUAL} with hybrid branding visible on label, editorial lighting 30 degrees upper-left, balanced illumination not favoring either brand, drop shadow at 30 degrees 20% opacity 40px blur
- Middle-lower 72-82%: edition name "{COLLAB_EDITION_NAME}" in Inter Black uppercase, centered, color based on background contrast
- Lower 82-90%: small micro-info line "{EXCLUSIVITY_INFO}" (e.g. "apenas nas duas marcas · outubro 2026") in DM Mono Medium gray
- Bottom 8%: rectangular CTA button "{CTA_TEXT}" — can be thin outline only for elegance
- Very bottom strip: tiny text showing both sales channels "{SALES_CHANNELS}" (e.g. "douravita.com.br · casasantaluzia.com.br")

STYLE:
- Premium collaboration aesthetic — respect both brands equally, treat as cultural event
- "×" symbol must feel intentional and iconic, not like a typo
- Product label should clearly show BOTH brand names in hybrid lock-up
- All text in solid flat colors, correct spelling mandatory
- Hierarchy: × with logos > product > edition name > CTA
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Logos line with × symbol
2. Product hero with hybrid label
3. Edition name
4. COLLAB tag
5. CTA button
6. Exclusivity info
7. Sales channels (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 0-10%: COLLAB tag
- 10-25%: logos — either stacked vertically (brand A top, × center, brand B bottom) OR horizontal row
- Middle 25-70%: product hero centered, hybrid label clearly visible
- 70-78%: edition name
- 78-88%: exclusivity info
- 88-95%: CTA button
- 95-100%: sales channels line

Everything else (palette, lighting, typography) identical to base.
```

### Override 16:9 (yt_masthead)

```
Replace COMPOSITION with wide collab-campaign layout:
- Left 25%: brand A logo centered vertically
- Center 25-50%: × symbol large
- Center 50-75%: brand B logo centered vertically
- Center hero 30-70% height behind/between logos: product with hybrid label
- Below (75-90%): edition name + exclusivity info + CTA

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_A_NAME` | sim | — | `"DOURAVITA"` |
| `BRAND_B_NAME` | sim | — | `"CASA SANTA LUZIA"` |
| `BRAND_A_LOGO_DESC` | sim | — | `"DOURAVITA wordmark in bold serif, black"` |
| `BRAND_B_LOGO_DESC` | sim | — | `"CASA SANTA LUZIA wordmark in elegant script, black"` |
| `COLLAB_EDITION_NAME` | sim | — | `"ED. LONGEVIDADE GOURMET"` |
| `COLLAB_PRODUCT_VISUAL` | sim | — | `"matte-black creatine jar with DOURAVITA × CASA SANTA LUZIA lock-up on gold foil label, both brands visible"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium-collab"` | `"premium-collab"` / `"editorial-cultural"` |
| `BACKGROUND_TONE` | sim | `"neutral-off-white"` | `"neutral-off-white"` / `"elegant-black"` |
| `EXCLUSIVITY_INFO` | sim | — | `"apenas nas duas marcas · outubro 2026"` |
| `SALES_CHANNELS` | sim | — | `"douravita.com.br · casasantaluzia.com.br"` |
| `CTA_TEXT` | sim | `"VER A COLAB"` | `"QUERO A EDIÇÃO"` |
| `TONE` | sim | `"cultural-collab"` | `"cultural-collab"` / `"premium-limited"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (cultural / colab):**
```
DOURAVITA × CASA SANTA LUZIA — ED. LONGEVIDADE GOURMET

Duas marcas paulistanas. Uma edição.

Creatina premium com assinatura dupla, só 500 potes, vendidos apenas nos dois endereços.

Quem entende de rotina e de boa mesa, já sabe o que fazer.
```

**Primary Text — Variação B (convite refinado):**
```
Quando uma marca de suplemento premium encontra uma casa gourmet tradicional, o que nasce?

Uma edição limitada de creatina com embalagem co-assinada, 500 potes numerados, distribuída apenas nos dois pontos de venda.

Outubro 2026. Até acabar.
```

**Primary Text — Variação C (direta):**
```
Douravita × Casa Santa Luzia.

500 potes. Ed. Longevidade Gourmet. Outubro.

Só nas duas marcas. Frete grátis pra quem é cliente de qualquer uma das duas.
```

**Título do anúncio (headline):**
- A: `Douravita × Casa Santa Luzia`
- B: `Ed. Longevidade Gourmet — 500 potes`
- C: `Duas marcas. Uma creatina.`

## Variações A/B do Formato

1. **V1 — Split Duplo Visual:** metade esquerda com ambiente/estética da marca A, metade direita com ambiente/estética da marca B, produto no centro como ponto de união. Mais narrativo.
2. **V2 — Tag de Carimbo "× COLLAB":** produto com selo/carimbo visível grande "×" sobre a embalagem simulando colab autenticada. Estética streetwear (Nike × Off-White).
3. **V3 — Triplo Parceiro:** extensão para 3 marcas em linha ("A × B × C"). Mais complexo mas viral para colabs culturais grandes. Produto com três assinaturas no label.

## Compliance (BR)

- **CDC + Art. 37:** ambas as marcas devem ter acordo formal de co-branding; uso de logo de terceiros sem autorização = infração de marca.
- **Meta Ads:** ads mencionando parceiros precisam ter tags ou menção do handle da outra marca quando cabível. Não ocultar que é colab paga.
- **ANVISA (suplemento Douravita):** colab em produto sanitário precisa de registro do SKU colaborativo na ANVISA, com ambos os responsáveis declarados. Produto-colab é outro SKU.

## Export Specs

- Formato: PNG (preserva fidelidade dos dois logos) ou JPG 94% (arquivos <1MB)
- Color space: sRGB (com perfil embedded para cores corretas de ambas as marcas)
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F441-{brand-a-slug}-x-{brand-b-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code
- Logos oficiais em vetor das duas marcas (AI deve ser aproximação, o final usa SVG)
- Legal fine print ("*edição limitada em parceria entre as marcas")
- URL / short link
- Selos regulatórios (ANVISA) com dois responsáveis se aplicável
- Crédito de fotografia / créditos da colab

## Erros Comuns

1. **Dominância visual de uma marca:** se uma marca ocupa mais espaço ou atenção, o co-branding vira endorsement unilateral — ofende o parceiro e quebra a simetria colab.
2. **Logos imprecisos ou descaracterizados:** AI frequentemente deforma logos. Logos finais devem vir em SVG aprovado por ambas as marcas em pós-produção.
3. **Ausência de produto híbrido visível:** se o produto não mostra claramente os dois nomes/logos no label, a colab parece só um endosso, não uma edição real.
