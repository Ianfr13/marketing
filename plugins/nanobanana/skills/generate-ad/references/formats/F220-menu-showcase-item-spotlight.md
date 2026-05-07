---
id: F220
template_version: 2.0
name: Menu Showcase / Item Spotlight
category: Food & Beverage
subcategory: Product Feature
industry: food
ad_type: static
angles: [feature, novidade, curiosidade, desejo]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, novo-lancamento, discovery, engajamento]
avoid_for: [bofu-urgente, b2b-enterprise, liquidacao]
event_tags: [launch, seasonal, new-menu]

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
    - { id: taboola_feed_thumbnail, name: "Taboola Feed",         aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_midarticle,     name: "Taboola Mid-article",   aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,            name: "YouTube Masthead",      aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: gdn_leaderboard,        reason: "728x90 — estreito demais para prato hero" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para legenda de item" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res desktop — textura do prato some" }
---

# Menu Showcase / Item Spotlight

Anúncio estático editorial que destaca um item específico do cardápio como protagonista solitário — fundo limpo, tipografia elegante de revista gastronômica, foco em detalhes texturais. Usar para lançar item novo, reativar awareness de signature dish ou posicionamento premium que evita tom promocional.

## Psicologia

- **Efeito holofote:** único objeto no frame + espaço negativo amplo = cérebro registra como "escolha editorial", equivalente a recomendação confiável.
- **Desejo por detalhe:** textura em close (crocância, brilho, vapor) ativa memória sensorial antes da leitura do nome do prato.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white quente (#F5F0E8) ou preto rico (#0A0A0A) premium — escolha por tom da marca
- Texto principal: preto suave (#1A1A2E) sobre fundo claro OU branco quebrado (#F5F0E8) sobre preto
- Accent: dourado champanhe (#C9A961) para linhas decorativas e preço
- Badge "NOVO": vermelho burgundy (#8B1E3F)

**Tipografia:**
- Nome do item: Playfair Display ou Cormorant Garamond (serif elegante), 72pt
- Descrição curta: Inter Light itálico, 22pt, line-height 1.6
- Preço: Didot ou Bodoni (serif moderna), 48pt
- Badge "NEW": Montserrat Bold, 18pt uppercase letter-spacing 0.2em

**Iluminação do produto:** key light rembrandt (45° top-side) com quality soft, criando sombra triangular sob o produto para drama. Fill muito sutil (8:1 ratio) preserva contrastes profundos. Contact shadow: ângulo 55°, blur 40px, preto 40%. Spot de rim light no topo traseiro para separar do fundo escuro.

**Fundo:** cor sólida com leve vignette radial (-15% nos cantos). Opcional: prato sobre linho bege rústico para tom caseiro. Nenhuma textura competindo.

**Saturação:** prato em saturação natural (sem boost); fundo neutro permite que comida respire.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Prato hero centralizado ocupando 60% do frame (close cinematic), ângulo 30-45°
2. Espaço negativo em volta (mínimo 15% em cada lado)
3. Top-center: linha decorativa dourada fina + badge "NOVO" circular burgundy
4. Base (15%): nome do item em serif grande 2 linhas centralizado
5. Abaixo do nome: descrição em 1 linha itálico pequena
6. Preço em serif médio centralizado no rodapé com linha dourada acima

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: badge "NOVO" + linha decorativa dourada
- 15-60%: Prato hero centralizado e maior (close vertical)
- 60-80%: Nome do item centralizado em serif, descrição abaixo
- 80-92%: Preço + linha dourada
- 92-100%: Opcional tag "Disponível agora" em fonte pequena

**16:9 (SUPORTADO — taboola_feed_thumbnail, yt_masthead):**
- Layout horizontal: prato hero à esquerda (45% largura) em close, texto à direita (40%) com espaço negativo de 15%
- Nome em serif grande alinhado à esquerda, descrição abaixo, preço + linha dourada no canto inferior direito
- Versão reduzida de elementos; badge "NOVO" no top-right

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial Menu Showcase / Item Spotlight ad in {ASPECT_RATIO} aspect ratio for {RESTAURANT_NAME}.

COMPOSITION (centered hero layout):
- Background: solid {BG_COLOR} with subtle radial vignette darkening edges by 15%, no patterns, no distracting textures
- Center (60% of frame): photorealistic hero shot of {DISH_HERO_VISUAL} at a 30-45 degree angle, Rembrandt lighting from top-side creating dramatic triangular shadow, soft rim light from upper-rear separating the dish from background, gentle glisten on textured surfaces, contact shadow beneath at 55 degrees with 40% opacity soft blur, natural color saturation
- Top-center: thin champagne gold #C9A961 decorative horizontal line, beneath it a circular burgundy #8B1E3F badge with white text "{NEW_BADGE}" in letter-spaced uppercase
- Bottom-center block: dish name "{DISH_NAME}" in Playfair Display or Cormorant Garamond serif, color {TEXT_COLOR}, large size occupying 2 lines if needed
- Beneath the name: dish description "{DISH_DESCRIPTION}" in Inter Light italic, single line, smaller and muted
- Bottom: thin champagne gold line with price "{CURRENCY_SYMBOL}{PRICE}" in Didot serif centered below

STYLE:
- Editorial food-magazine aesthetic, restrained and premium
- Ample negative space, NOTHING touches the frame edges
- Hero dish is the single focal point; text is secondary and elegant
- All text elements use solid flat colors with correct spelling mandatory
- Typography is NEVER bold caps stacked; all serif, refined, letter-spaced where appropriate
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Dish hero
2. Dish name
3. Price with gold line
4. New badge
5. Description
6. Decorative gold accents

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (8-18%): Gold decorative line + burgundy "{NEW_BADGE}" circular badge centered
- Middle (18-62%): Dish hero centered and enlarged, same Rembrandt lighting and rim light
- Lower (62-82%): Dish name "{DISH_NAME}" centered in serif, description "{DISH_DESCRIPTION}" italic beneath
- Bottom (82-92%): Gold line + "{CURRENCY_SYMBOL}{PRICE}" in serif

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (Taboola / YT Masthead)

```
Replace COMPOSITION with horizontal two-column layout:
- Left column (45% width): Dish hero close-up at 30 degrees with full Rembrandt lighting
- Right column (40% width, 15% negative space margin): Dish name in serif aligned left at top, description italic beneath, gold line + price "{CURRENCY_SYMBOL}{PRICE}" at bottom aligned left
- Top-right: small "{NEW_BADGE}" circular burgundy badge

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `RESTAURANT_NAME` | sim | — | `"Douravita Café Saudável"` |
| `DISH_NAME` | sim | — | `"Bowl Creatina + Açaí"` |
| `DISH_HERO_VISUAL` | sim | — | `"dark wooden bowl filled with thick açaí topped with banana slices, granola, chia seeds, and a swirl of creatine-enriched honey"` |
| `DISH_DESCRIPTION` | sim | — | `"Açaí orgânico, banana, granola artesanal, creatina Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"food"` (food/beverage/dessert) |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` / `"rustic"` |
| `PRICE` | sim | — | `"32,00"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `NEW_BADGE` | sim | `"NOVO"` | `"NEW"` / `"LIMITED"` |
| `BG_COLOR` | sim | `"#F5F0E8"` | `"#0A0A0A"` (premium escuro) |
| `TEXT_COLOR` | sim | `"#1A1A2E"` | `"#F5F0E8"` (para fundo escuro) |
| `TONE` | sim | `"editorial"` | `"editorial"` / `"minimalist"` / `"rustic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (lançamento editorial):**
```
Acabou de entrar no cardápio: Bowl Creatina + Açaí.

Açaí orgânico da Amazônia, banana caramelizada, granola artesanal e a nossa creatina Douravita misturada no mel. Simples e completo — o melhor pós-treino da casa.

Disponível a partir de hoje.
```

**Primary Text — Variação B (desejo sensorial):**
```
Imagina: açaí gelado, granola crocante, creatina na dose certa. Tudo em uma tigela.

Bowl Creatina + Açaí — o novo protagonista do cardápio.

Vem experimentar.
```

**Primary Text — Variação C (minimalista):**
```
Novo no cardápio.

Bowl Creatina + Açaí · R$ 32

Ingredientes que importam, nada que não importe.
```

**Título do anúncio (headline):**
- A: `Novo: Bowl Creatina + Açaí`
- B: `Destaque do mês`
- C: `Acaba de chegar ao cardápio`

## Variações A/B do Formato

1. **V1 — Fundo Preto:** troque off-white por #0A0A0A + texto branco-quebrado + dourado. Instant upgrade para percepção "fine dining". Use em marca premium.
2. **V2 — Dupla Moldura:** adicione moldura fina dourada interna (2px) em retângulo que respira 40px de cada borda. Visual "convite impresso". Menos produto, mais design.
3. **V3 — Foto Top-Down (Flat Lay):** ângulo 90° com bowls ou pratos que se beneficiam de vista superior (açaí, poke, salada). Abandona Rembrandt, usa flat light uniforme.

## Compliance (BR)

- **CDC + Art. 37:** descrição dos ingredientes na imagem deve bater com a ficha técnica. "Orgânico" só se houver certificação; caso contrário usar "natural".
- **Meta Ads:** formato editorial raramente é reprovado. Se for suplemento mencionado (creatina), não alegar benefício clínico.
- **ANVISA (alimentação):** se prato contém creatina ou suplemento, tratar como alimento funcional e evitar claims terapêuticos ("cura", "tratamento").

## Export Specs

- Formato: PNG para preservar nitidez de serif + texturas (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F220-{prato-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Ícones vetoriais (folha orgânica, selo artesanal)
- Logo da marca em miniatura (rodapé centralizado)
- Asterisco + disclaimer "*disponível até o fim do estoque"
- URL / short link
- QR code do cardápio digital
- Selos regulatórios (ANVISA, selo orgânico)

## Erros Comuns

1. **Fundo texturizado competindo:** madeira, mármore ou estampa rouba atenção do prato. Manter sólido ou linho neutro.
2. **Preço em sans-serif bold:** destrói a estética editorial. Sempre serif (Didot, Bodoni, Playfair) para item spotlight.
3. **Prato cortado pela borda:** o formato pede respiro mínimo de 15% em cada lado. Corte sugere aglomerado, não editorial.
