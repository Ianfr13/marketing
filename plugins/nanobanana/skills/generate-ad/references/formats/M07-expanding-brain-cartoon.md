---
id: M07
template_version: 2.0
name: Expanding Brain (Cartoon)
category: Meme & Native Social
subcategory: FOMO-Aspirational Meme
industry: multi
ad_type: meme-static
angles:
- fomo
- aspirational
- hierarchy
- humor
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- engagement
- escalation-pitch
- educational
- brand-awareness
avoid_for:
- premium-luxo
- b2b-enterprise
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
    reason: Low-res — 4 tiers ilegíveis
  - id: gdn_leaderboard
    reason: 728x90 — empilhamento vertical não cabe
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
  BORDER: '#E88C8C'
  ACCENT_2: '#D63384'
  ACCENT_3: '#FFD60A'
  BG_PRIMARY_2: '#FFF5C4'
  BG_SECONDARY: '#FFD60A'
---

# Expanding Brain (Cartoon)

Meme estático em 4 painéis empilhados verticalmente, formato Expanding Brain ilustrado. Cada painel mostra um cérebro progressivamente maior/mais iluminado + label correspondente. A cada tier o nível de "consciência" sobe, terminando no produto como escolha iluminada. Use para reposicionar sua marca acima das alternativas.

## Psicologia

- **Hierarquia aspiracional:** o cérebro humano responde a escalas — ver a progressão de "básico" até "iluminado" ativa desejo de pertencer ao topo.
- **Pseudo-educação:** cada tier parece "ensinar" algo, baixando a resistência ao pitch final.

## Visual DNA

**Paleta:**
- Fundo: preto profundo (#0A0A0A) ou marinho (#1E2347)
- Cérebro tier 1: rosa pálido (#F8C4C4), pequeno
- Cérebro tier 2: rosa médio (#E88C8C), levemente maior + pequeno brilho
- Cérebro tier 3: rosa saturado (#D63384) com aura dourada (#FFD60A), maior
- Cérebro tier 4: cérebro iluminado branco-dourado com raios cósmicos (#FFF5C4 + #FFD60A), MUITO maior, explosão de luz ao fundo
- Labels texto: branco (#FFFFFF) sobre fundo preto
- Divisórias entre tiers: linha branca 2px

**Tipografia:**
- Labels: sans-serif humanist bold (Helvetica, Arial Bold) em caixa alta moderada, branco

**Iluminação:** progressivamente mais brilhante tier a tier — o último com rays/lens flare.

**Sombra:** glow externo em torno dos cérebros a partir do tier 2.

**Fundo:** preto flat. No tier 4 adicionar explosão de galáxia ao fundo.

**Saturação:** cresce linearmente do tier 1 (dessaturado) ao tier 4 (saturadíssimo).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. 4 painéis horizontais empilhados, alturas iguais
2. Cada painel: cérebro à esquerda (~35% da largura) + label à direita (~65%)
3. Divisórias brancas 2px entre painéis
4. Tier 1 (topo): cérebro pequeno e pálido, label 1
5. Tier 2: cérebro médio com leve brilho, label 2
6. Tier 3: cérebro grande com aura dourada, label 3
7. Tier 4 (base): cérebro gigante iluminado com galáxia ao fundo, label 4 — contém o produto

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top/bottom 250px
- 4 painéis verticais, cada um ~18% da altura total (excluindo safe zones)
- Mesma composição cérebro-esquerda / label-direita
- Tier 4 expandido (~22%) para enfatizar o clímax

**16:9:** NÃO SUPORTADO. Formato é inerentemente vertical empilhado. Usar M10 Galaxy Brain em 16:9 horizontal (mesma família).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cartoon Expanding Brain meme in {ASPECT_RATIO} aspect ratio. 4 horizontally stacked panels of equal height on a flat {BG_PRIMARY} background, separated by 2px white divider lines.

PANEL 1 (TOP - TIER 1):
- Left 35%: small pale pink cartoon brain {ACCENT}, plain and simple, no effects, drawn with bold black outlines, flat shading.
- Right 65%: uppercase bold humanist sans-serif text "{TIER_1_LABEL}" in {TEXT_PRIMARY}, max 8 words, centered vertically, 30px inner margin.

PANEL 2 (TIER 2):
- Left 35%: medium pink cartoon brain {BORDER}, slightly larger than panel 1, with subtle white glow outline.
- Right 65%: uppercase label "{TIER_2_LABEL}" in white, same typography.

PANEL 3 (TIER 3):
- Left 35%: saturated pink cartoon brain {ACCENT_2}, bigger still, with a golden {ACCENT_3} aura/halo radiating around it.
- Right 65%: uppercase label "{TIER_3_LABEL}" in white, same typography.

PANEL 4 (BOTTOM - TIER 4, THE APEX):
- Left 35%: massive fully illuminated cartoon brain in {BG_PRIMARY_2} with bright golden {BG_SECONDARY} lightning rays exploding outward, cosmic starfield galaxy visible in the background of this panel only, lens flare effect. This is the "enlightened" choice.
- Right 65%: uppercase bold label "{TIER_4_LABEL}" in white, slightly larger font weight than other tiers, max 8 words. Include product name "{PRODUCT_NAME}" naturally here.

STYLE:
- Pure cartoon illustration, NOT photorealistic. Bold black outlines around brains, flat cartoon colors with glow/aura effects for tiers 2-4.
- Progressive brightness: tier 1 dim, tier 4 blindingly bright with cosmic background.
- The meme IS the ad: no logo bar, no footer, no watermark, no CTA button.
- All text uses solid flat white with correct spelling mandatory.
- Output text in {LANGUAGE}.

LAYER PRIORITY (if model must crop, keep in this order):
1. All 4 brains
2. Tier 4 label (contains product)
3. Tier 1-3 labels
4. Cosmic background in tier 4

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace panel heights for 9:16:
- Safe zones: avoid top 250px and bottom 250px
- Each panel ~18% of frame height (tiers 1, 2, 3) and tier 4 ~22% (emphasized apex)
- Keep brain-left / label-right horizontal composition within each panel
- Scale brains up ~15% for vertical legibility

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"playful"` |
| `TIER_1_LABEL` | sim | — | `"SEM TOMAR CREATINA"` |
| `TIER_2_LABEL` | sim | — | `"CREATINA DE FARMÁCIA"` |
| `TIER_3_LABEL` | sim | — | `"CREATINA IMPORTADA CARA"` |
| `TIER_4_LABEL` | sim | — | `"CREATINA DOURAVITA, MESMO LAUDO PELO PREÇO JUSTO"` |
| `TONE` | sim | `"aspirational"` | `"aspirational"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BACKGROUND_COLOR` | não | `"#0A0A0A"` | `"#0A0A0A"` / `"#1E2347"` |
| `APEX_BRAIN_COLOR` | não | `"#FFF5C4"` | `"#FFF5C4"` / `"#E0F7FA"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (educacional):**
```
Níveis de consciência sobre creatina:
1. Não tomar
2. Comprar de farmácia por R$ 120
3. Importar por R$ 250
4. Douravita: mesma pureza laboratorial, R$ 89

Onde você está?
```

**Primary Text — Variação B (aspiracional):**
```
Todo mundo começa no tier 2 ou 3. Só os que realmente pesquisam chegam no 4.

Douravita 300g → R$ 89. Laudo por lote. Frete em 48h.
```

**Primary Text — Variação C (call-out curto):**
```
Tier 4 ou continua pagando markup de importadora?

Creatina Douravita. Link na bio.
```

**Título do anúncio (headline):**
- A: `Qual o seu tier?`
- B: `O nível iluminado custa R$ 89`
- C: `Upgrade de decisão`

## Variações A/B do Formato

1. **V1 — Fundo Marinho Cósmico:** trocar preto por #1E2347 com estrelas sutis em todos os tiers — estética "premium educativa", menos meme e mais "infográfico cool".
2. **V2 — Cérebros com Emojis de Lâmpada:** adicionar pequena lâmpada progressivamente mais acesa ao lado de cada brain — redundância visual útil para audiência mais velha.
3. **V3 — 3 Tiers em vez de 4:** remover tier 2 e manter 3 níveis (simples → intermediário → iluminado) — versão mais rápida de ler, CTR geralmente +10%.

## Compliance (BR)

- **Direito de imagem:** Expanding Brain é meme de domínio cultural (2017, origem Reddit). Sem problema de copyright.
- **CDC + comparação:** tier 2/3 podem mencionar categorias ("farmácia", "importada") mas evitar marcas específicas. Truthfulness: se TIER_4 usa "mesmo laudo", precisa ter laudo comparativo real.
- **Meta Ads:** ok.
- **ANVISA:** labels devem focar em pureza/preço/origem. Evitar claims de resultado corporal.

## Export Specs

- Formato: PNG (preferido — preserva glow e cores saturadas) ou JPG 95%
- Color space: sRGB
- Peso máx: 1 MB (4 painéis + efeitos)
- DPI: 72 (web)
- Nome do arquivo: `M07-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo footer — NÃO
- CTA button — NÃO
- URL / short link — legenda
- Selos ANVISA
- QR code
- Legal fine print

## Erros Comuns

1. **Progressão de brilho não evidente:** se os 4 cérebros parecem do mesmo tamanho/brilho, o meme falha. Reforçar "progressive brightness, tier 4 MUCH larger and brighter".
2. **Labels todos do mesmo tamanho de texto:** o tier 4 precisa parecer mais "solene" — font weight +1 e 5-10% maior.
3. **Tier 4 sem o produto:** se o apex não contém o nome da marca, perde o anúncio. Force PRODUCT_NAME no TIER_4_LABEL.
