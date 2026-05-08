---
id: M10
template_version: 2.0
name: Galaxy Brain (Cartoon)
category: Meme & Native Social
subcategory: Aspirational In-Group Meme
industry: multi
ad_type: meme-static
angles:
- in-group-aspirational
- hierarchy
- elite
- humor
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- warm
- cold
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- engagement
- positioning
- educational
- elite-framing
avoid_for:
- premium-luxo
- b2b-enterprise-formal
- audiencias-cientificas
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: horizontal
    recommended: true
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
    recommended: true
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — meme viola editorial
  - id: taboola_feed_square
    reason: Native
  - id: taboola_midarticle
    reason: Native
  - id: fb_right_column
    reason: Low-res — tiers ilegíveis
  - id: gdn_leaderboard
    reason: 728x90 — não cabem 5 tiers
  - id: gdn_mobile_banner
    reason: 320x50 — impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: yt_masthead
    reason: 16:9 — formato é vertical empilhado
template_color_defaults:
  BG_PRIMARY: '#0A0A0A'
  ACCENT: '#F8C4C4'
  TEXT_PRIMARY: '#FFFFFF'
  ACCENT_2: '#E88C8C'
  ACCENT_3: '#D63384'
  ACCENT_4: '#FFD60A'
  ACCENT_5: '#E0E0FF'
  ACCENT_6: '#7B2CBF'
  ACCENT_7: '#FF006E'
  ACCENT_8: '#3A86FF'
---

# Galaxy Brain (Cartoon)

Meme estático em 5 painéis empilhados verticalmente, formato Galaxy Brain ilustrado — variação mais extrema e psicodélica do Expanding Brain. Cada tier progride de cérebro normal até cérebro galáctico com nebulosas e portais dimensionais. Use para estabelecer o produto como escolha "de outro nível" frente às alternativas convencionais.

## Psicologia

- **Hierarquia extrema / elite framing:** 5 tiers (um a mais que Expanding Brain) amplifica a sensação de "só os verdadeiramente evoluídos usam isso".
- **Humor cósmico:** a escalada absurda até galáxia faz o leitor rir do próprio tribalismo e compartilhar.

## Visual DNA

**Paleta:**
- Fundo: preto profundo (#0A0A0A) com estrelas sutis em todos os tiers (tier 1 pouca, tier 5 muita)
- Cérebro tier 1: rosa pálido (#F8C4C4), pequeno, sem brilho
- Cérebro tier 2: rosa médio (#E88C8C), leve brilho branco
- Cérebro tier 3: rosa saturado com aura dourada (#D63384 + #FFD60A)
- Cérebro tier 4: cérebro platina com raios cósmicos (#E0E0FF + #FFFFFF)
- Cérebro tier 5: cérebro NEBULOSA com galáxia dentro, roxo-rosa-azul (#7B2CBF + #FF006E + #3A86FF), buraco negro e portais ao redor
- Labels: branco (#FFFFFF)

**Tipografia:**
- Labels: sans-serif humanist bold caixa alta (Helvetica Bold)

**Iluminação:** progressivamente mais cósmica. Tier 5 com lens flare, rays, chromatic aberration.

**Sombra:** glow crescente a partir do tier 2.

**Fundo:** preto com starfield. Tier 5 tem nebulosa ao fundo.

**Saturação:** do tier 1 (dessaturado) até o tier 5 (cores vibrantes saturadíssimas).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. 5 painéis horizontais empilhados com alturas iguais
2. Cada painel: cérebro à esquerda (~35% largura) + label à direita (~65%)
3. Divisórias brancas 2px (ou linhas finas brancas que "dissolvem" nos tiers superiores)
4. Tier 5 (base) levemente maior que os outros (~22% vs 19.5% cada)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top/bottom 250px
- 5 painéis empilhados, cada um ~15% da altura útil
- Tier 5 expandido (~20%) para clímax

**16:9:** NÃO SUPORTADO. Formato vertical é essencial. Usar M02 Virgin vs Chad em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cartoon Galaxy Brain 5-tier meme in {ASPECT_RATIO} aspect ratio. 5 horizontally stacked panels of equal height on a flat {BG_PRIMARY} background with subtle starfield. Panels separated by thin white 2px dividers that fade to transparent in upper tiers.

PANEL 1 (TOP - TIER 1):
- Left 35%: small pale pink cartoon brain {ACCENT}, basic and unlit.
- Right 65%: uppercase bold humanist sans-serif text "{TIER_1_LABEL}" in {TEXT_PRIMARY}, max 7 words.

PANEL 2 (TIER 2):
- Left 35%: medium pink cartoon brain {ACCENT_2} with subtle white glow.
- Right 65%: uppercase label "{TIER_2_LABEL}" in white.

PANEL 3 (TIER 3):
- Left 35%: saturated pink-magenta brain {ACCENT_3} with golden {ACCENT_4} radiating aura/halo.
- Right 65%: uppercase label "{TIER_3_LABEL}" in white.

PANEL 4 (TIER 4):
- Left 35%: platinum-white brain {ACCENT_5} with bright cosmic white rays shooting out, small stars twinkling around it, slight chromatic aberration on the edges.
- Right 65%: uppercase label "{TIER_4_LABEL}" in white.

PANEL 5 (BOTTOM - TIER 5, GALAXY BRAIN):
- Left 35%: MASSIVE nebula-brain rendered as a cosmic galaxy shape — swirls of {ACCENT_6}, {ACCENT_7}, and electric {ACCENT_8}, with a small black hole at the center and smaller dimensional portals floating around it, lens flare, stars and cosmic dust surrounding. This is peak enlightenment.
- Right 65%: uppercase bold label "{TIER_5_LABEL}" in white, slightly larger font weight than other tiers, max 8 words. Include product name "{PRODUCT_NAME}" naturally here.

STYLE:
- Pure cartoon illustration, NOT photorealistic. Bold outlines on tiers 1-3, progressively more cosmic/painted on tiers 4-5.
- Progressive cosmic intensity: tier 1 flat/plain, tier 5 full nebula explosion.
- The meme IS the ad: no logo bar, no footer, no watermark, no CTA button.
- All text uses solid flat white with correct spelling mandatory.
- Output text in {LANGUAGE}.

LAYER PRIORITY (if model must crop, keep in this order):
1. All 5 brains (especially tier 5)
2. Tier 5 label (contains product)
3. Tier 1-4 labels
4. Cosmic background in tier 5

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace panel heights for 9:16:
- Safe zones: avoid top 250px and bottom 250px
- 5 panels each ~15% of frame height (tiers 1-4); tier 5 expanded to ~20%
- Keep brain-left / label-right within each panel
- Scale brains up ~15% for vertical legibility

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"playful"` |
| `TIER_1_LABEL` | sim | — | `"NÃO TOMAR CREATINA"` |
| `TIER_2_LABEL` | sim | — | `"TOMAR CREATINA GENÉRICA"` |
| `TIER_3_LABEL` | sim | — | `"PAGAR CARO EM MARCA GRINGA"` |
| `TIER_4_LABEL` | sim | — | `"VERIFICAR LAUDO DE CADA LOTE"` |
| `TIER_5_LABEL` | sim | — | `"DOURAVITA: LAUDO + R$ 89"` |
| `TONE` | sim | `"aspirational"` | `"aspirational"` / `"playful-cosmic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `GALAXY_PALETTE` | não | `"purple-magenta-blue"` | `"purple-magenta-blue"` / `"gold-cyan"` |
| `BACKGROUND_COLOR` | não | `"#0A0A0A"` | `"#0A0A0A"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (aspirational educativa):**
```
Existem 5 níveis de quem pensa em saúde cardíaca 55+. Tier 5 é quem pesquisa laudo E paga preço justo.

Coenzima Q10 Douravita. Laudo em cada lote. Sem markup de importadora.
```

**Primary Text — Variação B (humor cósmico):**
```
Se você ainda tá no tier 1 ou 2, tudo bem. Mas o tier 5 já tá aqui há muito tempo.

Douravita.
```

**Primary Text — Variação C (call-out direto):**
```
Tier 5 não é vaidade. É leitura de laudo + preço que respeita o bolso.

Essa é a Douravita.
```

**Título do anúncio (headline):**
- A: `Tier 5 chegou`
- B: `O nível galáctico da creatina`
- C: `Laudo + preço justo`

## Variações A/B do Formato

1. **V1 — Paleta Dourado-Cyan:** trocar roxo-magenta por dourado (#FFD60A) e ciano (#00D9FF) — mais "premium tech", boa para público tech/fitness high-end.
2. **V2 — 3 Tiers Comprimidos:** reduzir para 3 tiers (básico → consciente → galáctico) — versão rápida para audiência que não vai ler 5 labels.
3. **V3 — Final com Produto Embalagem:** tier 5 mostra o pote real do produto no lugar do cérebro galáctico, com aura cósmica ao redor — mescla meme + product shot.

## Compliance (BR)

- **Direito de imagem:** Galaxy Brain é domínio cultural (2017+). Sem problema.
- **CDC + comparação:** tiers 2/3 podem citar categorias ("vitamina genérica", "importada") mas não marcas específicas.
- **Meta Ads:** ok. Tom elitista pode alienar — usar humor para suavizar.
- **ANVISA:** se o produto for saúde, labels devem falar de pureza/laudo/preço, não de efeito corporal ou cura.

## Export Specs

- Formato: PNG (preferido — preserva galáxia e glow) ou JPG 95%
- Color space: sRGB
- Peso máx: 1.2 MB (5 tiers + cosmic effects)
- DPI: 72 (web)
- Nome do arquivo: `M10-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo footer — NÃO
- CTA button — NÃO
- URL / short link — legenda
- Selos ANVISA
- QR code
- Legal fine print

## Erros Comuns

1. **Tier 5 sem diferenciação visual cósmica:** se todos os 5 cérebros parecem similares, o meme perde a escalada. Forçar "MASSIVE nebula-brain, peak enlightenment" no tier 5.
2. **Labels de tamanho similar:** o tier 5 precisa parecer "solene". Aumentar font weight e considerar +1 tamanho.
3. **Paleta galáctica saindo dos outros painéis:** tier 5 deve ter o monopólio do efeito nebulosa. Os outros devem estar em starfield neutro.
