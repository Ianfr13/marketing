---
id: F474
template_version: 2.0
name: New Arrival / Since You Last Visited
category: Retargeting & Remarketing
subcategory: Catalog Freshness Nudge
industry: multi
ad_type: static
angles: [novidade, personalizacao, curiosidade, catalogo-atualizado]
funnel_stages: [mofu, bofu]
audience_temp: [warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [retargeting-site, reativacao-cliente, cross-sell, catalogo-refresh]
avoid_for: [cold-audience, premium-luxo-intocavel, b2b-enterprise]
event_tags: [retargeting, new-launch, seasonal-drop]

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
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — selo NOVO é permitido mas CTA agressivo no criativo é reprovado" }
    - { id: taboola_feed_square,    reason: "Native — visual de retargeting não combina com editorial" }
    - { id: taboola_midarticle,     reason: "Native — personalização explícita quebra leitura" }
    - { id: yt_masthead,            reason: "16:9 perde verticalidade do grid de produto novo" }
    - { id: gdn_leaderboard,        reason: "728x90 — não cabe hero + selo + CTA" }
    - { id: gdn_mobile_banner,      reason: "320x50 — estreito demais" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res desktop — selo NOVO some" }
---

# New Arrival / Since You Last Visited

Anúncio estático que recupera visitantes antigos do site mostrando o que chegou de novo no catálogo desde a última visita. Combina selo "NOVIDADE" + hero do produto fresh + referência ao retorno ("desde que você esteve aqui"). Ótimo para reativação warm e lifecycle de e-commerce com catálogo ativo.

## Psicologia

- **Curiosidade + novelty bias:** o cérebro dopaminiza estímulos novos — "novidade" em catálogo familiar é irresistível para visitante já engajado.
- **Personalização percebida:** "desde sua última visita" ativa sentimento de tratamento individual, reduz a sensação de anúncio em massa.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white #F8F9FA ou gradiente suave pastel (#FFF7ED → #FEF3C7)
- Selo "NOVO": amarelo-mostarda #F59E0B ou verde-limão #84CC16
- Texto principal: #111827
- Texto secundário/micro: #6B7280
- CTA: preto sólido #000000 ou azul da marca

**Tipografia:**
- Selo "NOVO": Montserrat Black caixa alta condensada
- Headline: Montserrat Bold 32-44pt
- Body: Inter Regular 16-20pt
- CTA: Inter SemiBold 18-22pt

**Iluminação do produto:** key light 45° topo-esquerda, soft lighting editorial, specular highlight suave. Drop shadow ângulo 45°, blur 18px, opacidade 22%. Fundo pode ter leve spotlight atrás do produto.

**Fundo:** cor sólida ou gradiente com 3% noise. Editorial-clean, sem elementos agressivos. Opcional: grid sutil 2% white para sensação de "loja curada".

**Saturação:** fundo desaturado para o selo pop. Produto em tons naturais.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top-left: micro-label "DESDE SUA ÚLTIMA VISITA" em tracking alto, caixa alta, pequeno
2. Selo "NOVO" circular ou retangular no canto superior direito, rotação -6°
3. Produto hero centro-esquerda (45% da largura)
4. Bloco direita: headline 1-2 linhas ("Chegou a nova creatina") + subheadline curta
5. CTA retangular na base
6. Micro-info opcional: "R$ 89" em tag à direita do CTA

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px, bottom 250px
- 12-22%: Micro-label "DESDE SUA ÚLTIMA VISITA"
- 22-28%: Selo "NOVO" centralizado
- 28-65%: Produto hero grande centralizado
- 65-80%: Headline + subheadline
- 80-92%: CTA full-width + tag de preço opcional

**16:9:** NÃO SUPORTADO. Formato depende de hero vertical-centric. Usar F126 (Catalog Horizontal Strip) para wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a New Arrival / Since You Last Visited retargeting ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: soft off-white #F8F9FA with subtle 3% film grain and gentle spotlight glow behind product center, no banding
- Top-left corner: small uppercase micro-label "{RETURN_LABEL}" in Montserrat SemiBold wide tracking, medium gray #6B7280
- Top-right corner: bold "NOVO" badge in circular or rectangular shape, solid saturated yellow-mustard #F59E0B with white or black bold text, rotated -6 degrees for visual energy
- Left-center (45% width): photorealistic editorial shot of {PRODUCT_HERO_VISUAL}, soft key light from top-left 45 degrees, subtle specular highlights, drop shadow at 45 degrees 18px blur 22% opacity
- Right-center: headline "{HEADLINE}" in bold Montserrat 1-2 lines, dark #111827, plus subheadline "{SUBHEADLINE}" in Inter Regular medium gray
- Bottom center: rectangular CTA button in solid black #000000 with white Inter SemiBold text "{CTA_TEXT}", clean typography only, no icons inside button
- Optional: small price tag "{PRICE_TAG}" adjacent to CTA in bold dark text

STYLE:
- Clean editorial boutique commercial design, premium catalog feel
- All text elements use solid flat colors with correct spelling mandatory
- Only the hero product has photographic lighting — all UI elements are flat
- Warm and inviting, feels like a personal catalog drop
- Scroll-stopping: readable at Instagram thumbnail size (~200px tall)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. NOVO badge
2. Product hero
3. Headline
4. CTA
5. Subheadline
6. Return label and price tag (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- 12-22%: Micro-label "{RETURN_LABEL}" centered uppercase
- 22-28%: "NOVO" badge centered, rotated -6 degrees
- 28-65%: Product hero large and centered with soft editorial lighting
- 65-80%: Headline centered in 1-2 lines + subheadline below
- 80-92%: Full-width CTA button "{CTA_TEXT}" with optional price tag adjacent

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Turbo Douravita 450g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with gold foil, new 450g size, premium supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` / `"boutique"` |
| `RETURN_LABEL` | sim | `"DESDE SUA ÚLTIMA VISITA"` | `"NOVO NO CATÁLOGO"` / `"PRA VOCÊ VER PRIMEIRO"` |
| `BADGE_TEXT` | não | `"NOVO"` | `"NOVO"` / `"LANÇAMENTO"` / `"FRESCO"` |
| `HEADLINE` | sim | — | `"CHEGOU A CREATINA\nEM TAMANHO FAMÍLIA"` |
| `SUBHEADLINE` | sim | — | `"450g — rende 50% mais que a versão anterior"` |
| `PRICE_TAG` | não | — | `"R$ 129"` |
| `TONE` | sim | `"curatorial"` | `"curatorial"` / `"excited"` / `"minimal"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"VER NOVIDADE"` | `"CONHECER AGORA"` / `"COMPRAR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (pessoal/curatorial):**
```
Você passou por aqui semana passada. Desde então, chegou isso:

Creatina Turbo 450g — o pote que rende 50% mais.

Mesma pureza testada, tamanho família, preço proporcional.
```

**Primary Text — Variação B (novidade pura):**
```
NOVO: Creatina 450g.

Pra quem já fazia conta no fim do mês pra não deixar a creatina acabar.

Agora dura 4 meses.
```

**Primary Text — Variação C (curiosidade):**
```
Novidade fresca no estoque da Douravita.

Só passa pra ver — não precisa levar.

(mas você vai querer)
```

**Título do anúncio (headline):**
- A: `Novo — Creatina 450g`
- B: `Chegou desde sua última visita`
- C: `Lançamento Douravita`

## Variações A/B do Formato

1. **V1 — Selo verde-limão:** trocar #F59E0B por #84CC16 para vibe "fresh/natural" — ótimo para nichos saúde/orgânico.
2. **V2 — Grid de 3 novidades:** em vez de 1 hero, mostrar 3 mini-produtos novos lado-a-lado. Mais catálogo, menos foco. Bom para reativação de lista quente.
3. **V3 — Fundo dark premium:** fundo #0F172A, selo amarelo, produto com rim light. Percebido como "drop boutique" — use em marcas premium.

## Compliance (BR)

- **CDC:** "novo" só pode ser usado por até 180 dias após lançamento. Passado isso, substituir por "mais vendido" ou remover selo.
- **Meta Ads:** "desde sua última visita" exige audiência de retargeting real (pixel); usar em cold gera quebra de expectativa e aumenta mute rate.
- **Produto saúde (Douravita):** destacar tamanho/formato novo ok; nunca destacar "nova fórmula com efeito X" — ANVISA exige aprovação prévia de claims.

## Export Specs

- Formato: PNG (preferido) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F474-{produto-slug}-novo-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Ícone/seta dentro do botão CTA
- QR code
- Logo da marca em miniatura
- Termos legais em fonte pequena
- URL / short link
- Selos regulatórios (ANVISA, ABNT)
- Data precisa do lançamento (render dinâmico)

## Erros Comuns

1. **"Novo" em produto antigo:** usuário avançado percebe e marca como enganoso — reporta anúncio. Só usar se produto < 6 meses de catálogo.
2. **Selo + desconto juntos:** mistura de gatilhos (novidade + urgência) reduz força dos dois. Escolher um.
3. **CTA "Saiba mais":** formato aceita curiosidade como entrada, mas fechamento pede verbo específico: "Conhecer", "Ver novidade", "Comprar".
