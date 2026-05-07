---
id: F513
template_version: 2.0
name: Configurator / Custom Builder
category: Lead Generation & Interactive
subcategory: Product Customization
industry: multi
ad_type: static
angles: [personalizacao, controle, efeito-ikea, fit-perfeito, descoberta]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [product-customization, high-ticket-lead, saas-plan-builder, ecom-premium, abandonment-reduction]
avoid_for: [produto-commodity, audiencia-impaciente, low-ticket-impulso]
event_tags: [launch, new-product-line, customization-campaign]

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
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — UI de configurador não performa em leitor editorial" }
    - { id: taboola_midarticle,     reason: "Native — complexidade do configurador não cabe" }
    - { id: yt_masthead,            reason: "Formato 16:9 não acomoda produto 3D + controles laterais" }
    - { id: gdn_leaderboard,        reason: "728x90 — inviável para cena de configurador" }
    - { id: gdn_mobile_banner,      reason: "320x50 — inviável" }
    - { id: fb_right_column,        reason: "Low-res desktop compromete detalhe do produto 3D" }
---

# Configurator / Custom Builder

Anúncio estático que mostra interface de configurador — produto renderizado em 3D/foto + painel lateral com opções (cor, tamanho, ingredientes, nível) + preço dinâmico + CTA "configurar agora". Usar para produtos customizáveis, assinaturas modulares, e alta aversão ao commit sem personalização.

## Psicologia

- **Efeito IKEA:** o usuário valoriza mais aquilo que ele "montou" — configurar antes de comprar aumenta a percepção de valor e reduz devolução.
- **Redução da incerteza por controle:** ver os toggles e possibilidades transmite "caberá em mim", reduzindo fricção de "e se não servir".

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white elegante #FAFAF7 ou cinza escuro #111827 (premium tech)
- Painel do configurador: branco #FFFFFF com borda #E5E7EB 1px
- Toggles/chips ativos: preto #000000 ou cor primária da marca
- Toggles inativos: cinza claro #F3F4F6
- Preço dinâmico: negrito escuro #111827, atualizando em tempo real (visual)
- CTA: preto sólido #000000 com texto branco ou cor da marca

**Tipografia:**
- Nome do produto/headline: sans-serif premium (Inter Bold, Neue Haas Grotesk Bold)
- Labels do painel: Inter Medium caixa alta small caps
- Preço: tabular bold
- CTA: Inter Bold caixa alta

**Iluminação do produto (3D/foto):** studio softbox 45°, fundo de estúdio gradiente neutro, soft shadow under product. Produto deve parecer real e "girar" (mesmo que seja imagem estática).

**Fundo:** solid ou gradient radial muito sutil. Sem textura orgânica — estética premium tech/e-commerce.

**Saturação:** baixa saturação geral, produto em cores naturais. Toggle ativo como único ponto de cor vibrante (opcional).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Produto em renderização 3D ou foto limpa à esquerda (55% largura), centralizado verticalmente
2. Painel configurador à direita (40% largura): header "Personalize" + 3-4 grupos de opções
3. Cada grupo: label small caps + chips/toggles horizontais (cor selecionada, tamanho selecionado, ingredientes selecionados)
4. Preço dinâmico grande no topo do painel, com "atualizando" visual
5. CTA embaixo do painel: "CONFIGURAR AGORA"
6. Logo marca no topo esquerdo

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 8-15%: logo + label "PERSONALIZE"
- 15-55%: produto grande centralizado (render 3D/foto)
- 55-80%: painel empilhado full-width com 3 grupos de toggles (cor, tamanho/sabor, extras)
- 80-88%: preço dinâmico grande + small caps "a partir de" acima
- 88-95%: CTA full-width preto

**16:9:** NÃO SUPORTADO. Configurador exige painel lateral próximo ao produto — wide rompe a ergonomia. Para 16:9, redirecionar a F512 (Calculator / ROI Tool) ou formato editorial horizontal dedicado.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium product configurator UI mockup static ad in {ASPECT_RATIO} aspect ratio for "{PRODUCT_NAME}".

COMPOSITION (horizontal layout):
- Background: very light off-white #FAFAF7 with subtle radial gradient or solid, no organic texture
- Left 55% of frame: photorealistic or 3D-render product shot of "{PRODUCT_HERO_VISUAL}" centered vertically, soft studio lighting with key light at 45 degrees, neutral gradient backdrop, subtle ground shadow beneath product (20% opacity, soft blur)
- Right 40% of frame: white #FFFFFF configurator panel with thin 1px light gray border #E5E7EB, 16px rounded corners, containing stacked sections:
  - Top of panel: label "{PANEL_HEADER}" in small caps uppercase medium weight
  - Dynamic price "{CURRENT_PRICE}" in large tabular bold dark gray #111827 with small label "a partir de" above
  - Section 1: label "{OPTION_GROUP_1_LABEL}" + horizontal row of 3 circular color chips, one selected with solid black ring
  - Section 2: label "{OPTION_GROUP_2_LABEL}" + 3 pill-shaped toggles in a row, one active with solid black background and white text
  - Section 3: label "{OPTION_GROUP_3_LABEL}" + 3 pill-shaped toggles, mix of active/inactive
- Bottom of panel: rectangular CTA button solid black #000000 with white bold uppercase text "{CTA_TEXT}"
- Top-left: small brand logo/wordmark in dark gray

STYLE:
- Premium e-commerce configurator aesthetic, clean flat UI with 3D product
- Product has photographic lighting; all UI elements are flat
- All text is solid flat colors with correct spelling mandatory
- Toggle states clearly differentiated (active = solid, inactive = light gray)
- Feels like an Apple/Away/Warby Parker customization page
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero (3D render/photo)
2. Dynamic price
3. Option toggles
4. CTA button
5. Panel header label
6. Brand logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (8-15%): brand logo + "PERSONALIZE" label in small caps
- Middle-upper (15-55%): large centered product render/photo with same studio lighting
- Middle (55-80%): 3 stacked option groups full-width:
  - Group 1: "{OPTION_GROUP_1_LABEL}" with 3 color chips
  - Group 2: "{OPTION_GROUP_2_LABEL}" with 3 pill toggles
  - Group 3: "{OPTION_GROUP_3_LABEL}" with 3 pill toggles
- Middle-lower (80-88%): "a partir de" label above large tabular bold price "{CURRENT_PRICE}"
- Bottom (88-95%): full-width black CTA button with white bold uppercase text "{CTA_TEXT}"

Everything else (palette, product lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Kit Longevidade Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"premium matte black supplement jar, gold foil label DOURAVITA, floating centered against gradient backdrop"` |
| `PANEL_HEADER` | sim | `"PERSONALIZE"` | `"PERSONALIZE"` / `"MONTE SEU KIT"` |
| `OPTION_GROUP_1_LABEL` | sim | — | `"Base"` (cor/sabor) |
| `OPTION_GROUP_2_LABEL` | sim | — | `"Tamanho"` |
| `OPTION_GROUP_3_LABEL` | sim | — | `"Extras"` |
| `CURRENT_PRICE` | sim | — | `"R$ 179"` |
| `CTA_TEXT` | sim | `"CONFIGURAR AGORA"` | `"MONTAR MEU KIT"` |
| `TONE` | sim | `"premium-clean"` | `"premium-clean"` / `"tech-minimalist"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` / `"saas-plan"` / `"apparel"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` / `"tech"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `PALETTE_VARIANT` | não | `"off-white"` | `"off-white"` / `"dark-premium"` |
| `BRAND_ACCENT_COLOR` | não | `"#000000"` | `"#C9A961"` (dourado) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (personalização):**
```
Kit de suplementação pronto não existe — porque você não é igual a ninguém.

Monta o SEU em 3 passos:
1. Objetivo (energia? músculo? sono?)
2. Duração (mensal ou trimestral)
3. Extras (colágeno, vit D3, ômega 3)

Em menos de 1 minuto você tem um kit que faz sentido. Link na bio.
```

**Primary Text — Variação B (efeito IKEA):**
```
Quem monta o próprio kit toma 2x mais consistente. Fato (dado interno Douravita).

Por quê? Porque você escolheu cada item com intenção. Não é caixa aleatória.

Vem montar o seu.
```

**Primary Text — Variação C (direta):**
```
3 cliques. 1 kit sob medida. Chega em 48h.
Monta aqui → [link]
```

**Título do anúncio (headline):**
- A: `Monte seu kit em 3 passos`
- B: `Kit que faz sentido pro seu corpo`
- C: `Personalizar agora`

## Variações A/B do Formato

1. **V1 — Dark Premium:** troca fundo off-white por #111827 escuro + painel preto elevado + acento dourado. Tom mais "Apple/Tesla". Melhor em alto ticket, pior em audiência popular.
2. **V2 — Com Preview "Antes/Depois":** metade do frame mostra kit atual do cliente, metade mostra o kit configurado. Torna o benefício visual. Funciona em retargeting.
3. **V3 — Com Barra de Progresso:** adicionar "Passo 2 de 3" no topo do painel + barra. Aumenta afordância de interação, melhor para public primeiro-contato.

## Compliance (BR)

- **Meta Ads — Landing Match:** se o ad promete "configurar", a landing DEVE ter configurador funcional. Imagem de configurador com redirect a checkout fixo = reprovação por disparity.
- **CDC + Preço Dinâmico:** preço "a partir de" deve ser alcançável com a configuração mínima exibida. Se o menor preço possível é R$ 249 mas o ad mostra R$ 179, = publicidade enganosa.
- **ANVISA + Personalização de Suplemento:** customização de dose/ingredientes em suplementos exige manter dentro de doses regulares aprovadas. Nada de "dobre a creatina" como opção visível.

## Export Specs

- Formato: PNG (preservar UI flat + bordas) ou JPG 95% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F513-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay (Figma/Canva):
- Seta/ícone dentro do CTA
- Cursor/dedo apontando para toggle ativo
- Logo da marca em miniatura
- Fine print legal ("*preço final depende da configuração escolhida")
- URL curto do configurador
- Selos (SSL, garantia)

## Erros Comuns

1. **Toggles todos iguais:** se não há distinção visual entre ativo/inativo, o anúncio não comunica interatividade. Ativo deve ser SÓLIDO, inativo cinza claro.
2. **Produto sem lighting:** produto chapado quebra percepção de qualidade premium. Investir em render 3D ou foto com studio light — formato não tolera produto em fundo branco sem sombra.
3. **Painel com 6+ opções:** sobrecarrega visualmente, quebra ergonomia. Máximo 3-4 grupos de opções visíveis no anúncio (mesmo se o configurador real tiver mais).
