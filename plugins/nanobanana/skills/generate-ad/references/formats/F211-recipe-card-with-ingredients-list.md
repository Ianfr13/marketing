---
id: F211
template_version: 2.0
name: Recipe Card with Ingredients List
category: Food & Beverage
subcategory: Content-Driven Product Ads
industry: food
ad_type: static
angles:
- utilidade
- curiosidade
- engajamento
- save-bait
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- engajamento
- save-bait
- brand-awareness
- follower-growth
avoid_for:
- premium-luxo
- b2b-enterprise
- flash-sale
event_tags:
- seasonal
- holiday-cooking
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: horizontal
  '4:5':
    pixels: 1080x1350
    layout: horizontal
    recommended: true
  '9:16':
    pixels: 1080x1920
    layout: vertical
  '16:9':
    pixels: 1200x628
    layout: wide
    supported: false
placements:
  supported:
  - id: ig_feed
    name: Instagram Feed
    aspect: '4:5'
    pixels: 1080x1350
    recommended: true
  - id: ig_stories
    name: Instagram Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_reels_cover
    name: Instagram Reels Cover
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Texto denso de ingredientes ilegível em thumb native
  - id: yt_masthead
    reason: Card vertical não ancora em 16:9
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para lista de ingredientes
  - id: gdn_mobile_banner
    reason: 320x50 — texto ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — texto de receita vira poeira
template_color_defaults:
  BG_PRIMARY: '#FAF3E0'
  TEXT_PRIMARY: '#3E2723'
  ACCENT: '#2B2B2B'
  ACCENT_2: '#6B8E23'
  CTA_TEXT: '#FFFFFF'
---

# Recipe Card with Ingredients List

Anúncio estático que apresenta uma receita completa: foto apetitosa do prato finalizado ao lado (ou sobre) uma lista clara de ingredientes. Formato save-bait por natureza — transforma o anúncio em conteúdo útil que usuários salvam e compartilham, mesmo sem intenção imediata de compra.

## Psicologia

- **Utilidade percebida (reciprocidade):** o usuário recebe valor antes de comprar — cérebro baixa defesa publicitária e sobe taxa de save.
- **Curiosidade específica:** ver ingredientes listados ativa imaginação do sabor ("dá pra fazer em casa?") e prolonga fixação visual por 2-4s a mais que foto padrão.

## Visual DNA

**Paleta (uso exato):**
- Fundo: creme quente off-white (#FAF3E0) ou kraft texturizado (#D9C9A3)
- Título da receita: marrom-café profundo (#3E2723)
- Lista de ingredientes: cinza-carvão (#2B2B2B) sobre creme
- Acentos/ícones: verde-oliva (#6B8E23) ou terracota (#C75B39)
- Produto marca/destaque: cor natural (sem filtro)

**Tipografia:**
- Título receita: serif editorial (Playfair Display, Lora) Bold 60-80pt
- Lista ingredientes: sans-serif humanista (Inter, Nunito) Regular 22-26pt
- Quantidades: tabular numerals, SemiBold
- CTA: Montserrat Bold, caixa alta

**Iluminação do produto:** top-down food photography, luz natural de janela às 45° à esquerda, soft diffuser, sombras longas e suaves (blur 40px, opacidade 15%). Specular sutil em superfícies úmidas (molhos, vegetais frescos). Zero flash duro.

**Fundo:** papel kraft ou madeira clara com grain visível (8%) — apela ao "home-cooked authentic".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Hero top-down da receita finalizada ocupando 55% superior do frame, rotação suave 3-5°
2. Título da receita sobreposto em faixa creme semitransparente no topo (2 linhas max)
3. Lista de ingredientes em coluna à direita-inferior com bullets oliva (5-7 itens)
4. Produto-marca posicionado como "ingrediente hero" em 40-50% do tamanho do prato, na coluna da lista
5. Micro-tag "Rende X porções · Y min" na base
6. CTA discreto em faixa inferior creme escura

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Top 20%: título + "Rende X porções"
- 20-55%: foto top-down do prato finalizado, centralizada
- 55-85%: lista de ingredientes em coluna única centralizada, bullet oliva
- 85-95%: CTA "Receita completa no link"
- Safe zones: evitar top 250px e bottom 250px

**16:9:** NÃO SUPORTADO. Card de receita exige hierarquia vertical (prato acima, ingredientes abaixo). Redirecionar para F212 ou layout horizontal custom.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial Recipe Card ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: warm cream off-white paper texture {BG_PRIMARY} with subtle 8% grain, light kraft fibers visible
- Top 55% of frame: appetizing top-down food photography of the finished dish {RECIPE_VISUAL}, natural window light from 45 degrees left, soft diffused shadows at 15% opacity, authentic home-cooking aesthetic, slight 4 degree rotation
- Overlaid ribbon at very top: recipe title "{RECIPE_NAME}" in deep coffee-brown {TEXT_PRIMARY} editorial serif font (Playfair Display Bold), maximum 2 lines, 60pt
- Right-lower column: ingredients list in dark charcoal {ACCENT}, Inter Regular 24pt, each line starts with a small olive-green bullet {ACCENT_2}, showing 5 to 7 ingredients with tabular quantities
- Ingredients list headline "INGREDIENTES" in uppercase small caps olive-green
- Hero product placement: {PRODUCT_HERO_VISUAL} shown as "hero ingredient" at the top of the ingredient list, natural lighting, no filter
- Bottom strip: small tag "Rende {SERVINGS} porções · {TIME} min" in olive-green
- CTA "{CTA_TEXT}" on darker cream band at the very bottom in Montserrat Bold uppercase

STYLE:
- Editorial cookbook aesthetic, warm and inviting
- All text in solid flat colors with correct spelling mandatory
- Only food and product use photographic lighting — typography is flat
- Authentic, hand-styled, not stock-looking
- Legible at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Finished dish hero photo
2. Recipe title
3. Hero product in ingredient list
4. Ingredients list
5. Servings/time tag
6. CTA

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top 15-25%: Recipe title centered, servings/time tag below
- 25-55%: Finished dish top-down photo centered, enlarged
- 55-85%: Ingredients list in single centered column, olive bullets, hero product at top
- 85-92%: CTA "{CTA_TEXT}"
Style, palette, lighting identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with gold label, powder scooped into glass"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"artisanal"` | `"artisanal"` / `"rustic"` / `"modern-clean"` |
| `RECIPE_NAME` | sim | — | `"Shake Pós-Treino de Banana e Creatina"` |
| `RECIPE_VISUAL` | sim | — | `"creamy banana smoothie in tall glass with oats on top"` |
| `INGREDIENTS_LIST` | sim | — | `["1 banana", "300ml leite", "1 scoop creatina", "1 colher aveia"]` |
| `SERVINGS` | sim | `"1"` | `"2"` |
| `TIME` | sim | `"5"` | `"10"` |
| `TONE` | sim | `"warm-inviting"` | `"warm-inviting"` / `"rustic"` / `"clean-minimal"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"RECEITA COMPLETA"` | `"SALVAR RECEITA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (utilidade direta):**
```
Shake pós-treino com creatina que rende músculo em 3 minutos.

1 banana · 300ml leite · 1 scoop Creatina Douravita · aveia

Bate, bebe, treina. Salva aí pra lembrar.
```

**Primary Text — Variação B (autoridade + save-bait):**
```
A receita que 14 mil atletas já salvaram nessa semana:

Shake banana + creatina. 3 minutos. R$ 2,90 por porção.

Salva no post — receita completa + tabela nutricional no link.
```

**Primary Text — Variação C (playful):**
```
Creatina sozinha é remédio. Creatina com banana é café da manhã. 🍌

Guarda a receita no save e me manda um "pronto" quando tomar.
```

**Título do anúncio (headline):**
- A: `Shake Pós-Treino em 3 min`
- B: `Salva essa receita`
- C: `Creatina + Banana = Ganho`

## Variações A/B do Formato

1. **V1 — Fundo Kraft Escuro:** troque creme por kraft escuro (#5D4E37) + texto creme. Percebido como "recipe zine" rústico; funciona para público 25-40.
2. **V2 — Sem Foto Top-Down:** substitua foto por ilustração line-art bege do prato + ingredientes. Mais "caderno de receitas"; aumenta saves em -15 anos.
3. **V3 — Lista Horizontal com Ícones:** ingredientes em linha no rodapé com ícones redondos em vez de coluna. Melhor para 1:1 e quando produto hero precisa dominar.

## Compliance (BR)

- **CDC:** não atribuir propriedades medicinais à receita ou ingredientes — manter neutro ("pós-treino", não "cura fadiga").
- **Meta Ads:** receitas com suplementos não violam se não prometerem resultado. Evitar antes/depois corporal no mesmo frame.
- **ANVISA (suplementos Douravita):** não sugerir dose/frequência terapêutica na imagem; remeter ao rótulo.

## Export Specs

- Formato: PNG (texto nítido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F211-{receita-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em miniatura (rodapé)
- Ícone de "salvar" (modelo distorce UI)
- QR code para receita completa
- Selos regulatórios (ANVISA, SELO KOSHER, orgânico)
- URL / short link
- Legal fine print ("*valores nutricionais aproximados")

## Erros Comuns

1. **Lista com +8 ingredientes:** passa de "receita simples" para "complexa demais" — save cai pela metade. Máximo 7 itens.
2. **Foto do prato sem top-down:** food photography em 3/4 perspectiva fica amadora neste formato — sempre top-down ou frontal estilo flat-lay.
3. **Produto-marca escondido:** se o produto aparece só como ingrediente em letra pequena, não há branding. Destacar como "hero ingredient" no topo da lista ou ao lado do prato.
