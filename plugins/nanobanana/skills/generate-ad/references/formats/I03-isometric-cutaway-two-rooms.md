---
id: I03
template_version: 2.0
name: Isometric Cutaway (Two Rooms)
category: E-Commerce & DTC
subcategory: Illustrated Scene
industry: multi
ad_type: illustrated-scene
angles:
- comparison
- aspirational
- automation
- transformation
funnel_stages:
- tofu
- mofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: false
generation_steps: 1
best_for:
- brand-awareness
- comparison
- lifestyle-upgrade
- productivity
avoid_for:
- flash-sale
- impulse-buy
- single-ingredient-focus
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: horizontal
    recommended: true
  '4:5':
    pixels: 1080x1350
    layout: horizontal
  '9:16':
    pixels: 1080x1920
    layout: vertical
  '16:9':
    pixels: 1200x628
    layout: wide
    supported: true
placements:
  supported:
  - id: ig_feed
    name: Instagram Feed
    aspect: '4:5'
    pixels: 1080x1350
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
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1920x1080
  - id: gdn_billboard
    name: GDN Billboard
    aspect: '16:9'
    pixels: 970x250
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — ilustração isométrica é claramente publicitária
  - id: taboola_feed_square
    reason: Native — viola editorial
  - id: taboola_midarticle
    reason: Native — formato ad, não content
  - id: gdn_leaderboard
    reason: 728x90 — duas casas ficam minúsculas
  - id: gdn_mobile_banner
    reason: 320x50 — detalhamento impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — perde detalhamento isométrico
template_color_defaults:
  TEXT_MUTED: '#3D4651'
  TEXT_MUTED_2: '#7B1818'
  ACCENT: '#2DD4FF'
  ACCENT_2: '#8B6F4E'
  ACCENT_3: '#C9A84C'
  BG_PRIMARY: '#0A0A0A'
---

# Isometric Cutaway (Two Rooms)

Cena ilustrada em projeção isométrica 3D mostrando um corte de casa/apartamento como uma dollhouse: cômodo esquerdo caótico e escuro (sem o produto), cômodo direito organizado e iluminado (com o produto). Ambos visíveis simultaneamente — o contraste é inegável e premium-visual.

## Psicologia

- **Percepção simultânea:** mostrar os dois estados lado a lado obriga o cérebro a comparar, aumentando o tempo de atenção no anúncio.
- **Aspiração concreta:** o cômodo "certo" não é abstrato — é uma casa ilustrada com detalhes de vida real (luz quente, objetos arrumados), o que faz o sonho parecer alcançável.

## Visual DNA

**Paleta:**
- Base/fundo: near-black (#0A0A0A) com gradient sutil #1A1A1A
- Cômodo errado (esquerdo): paleta cinza-fria (#3D4651), sombras profundas, acento vermelho-sangue (#7B1818) em detalhes desordenados
- Cômodo certo (direito): madeira quente (#8B6F4E), luz âmbar (#C9A84C), acento azul-calmo (#2DD4FF) em telas/dashboards
- Texto: branco puro (#FFFFFF), labels em gold
- Divisor: fina linha vertical preta com glow sutil

**Tipografia:**
- Headline: Montserrat Black caixa alta, 4-6 palavras
- Labels "SEM {PRODUCT}" / "COM {PRODUCT}": sans-serif bold, 50% menor que headline
- Supporting: Inter SemiBold

**Iluminação:** cômodo esquerdo com única lâmpada fluorescente fria (5500K) top-down dura, pingando. Cômodo direito com 3 fontes de luz (lâmpada ambiente quente + tela de monitor + janela com luz natural) — simula "tudo funcionando". Volumetric light sutil.

**Estilo de projeção:** isometria clássica (30°/30°), linhas limpas, sombras hard por objeto com ângulo consistente.

**Textura:** leve grão pintado digital, wood grain visível, sem foto-realismo.

## Layout por Aspect Ratio

**1:1 (horizontal — ig_explore, fb_marketplace — PREFERIDO):**
1. Top 12%: Headline com gradient fade atrás
2. Centro 76% altura: cutaway isométrico com 2 cômodos lado a lado (esquerdo = caos, direito = ordem), personagem em cada um
3. Bottom 12%: labels "SEM" / "COM" + supporting text

**4:5 (ig_feed, fb_feed):**
- Mesma composição, cômodos esticados verticalmente

**9:16 (ig_stories, fb_stories):**
- Cômodos empilhados verticalmente: topo = caos, base = ordem
- Divisor horizontal glowing

**16:9 (yt_masthead, gdn_billboard):** SUPORTADO. Cômodos lado a lado com espaço lateral amplo, personagem maior.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an isometric cutaway ad creative in {ASPECT_RATIO} aspect ratio, bold illustrated style, 30-degree isometric projection (like a dollhouse cross-section), painterly shading, premium commercial quality.

SCENE: Two adjacent rooms seen from the outside wall removed — a vertical cross-section of a home at night.

LEFT ROOM — "Without {PRODUCT_NAME}":
- Cluttered cold-lit room, cool fluorescent 5500K lighting flickering from a single ceiling bulb
- Desaturated gray-blue palette {TEXT_MUTED} with red-blood accents {TEXT_MUTED_2} on a cluttered desk
- A single figure ({CHARACTER_DESCRIPTION}) hunched over a desk, surrounded by {PAIN_STATE_PROPS} (piles of paperwork, dirty coffee cups, glowing red notification icons, tangled cables, messy bed)
- Visual chaos: clothes on floor, curtains half-drawn, clock showing late hour
- Hard shadows pointing bottom-right, 60 percent opacity

RIGHT ROOM — "With {PRODUCT_NAME}":
- Same floor plan, but organized and warmly lit, ambient lighting 3000K from multiple sources (lamp, window, monitor glow {ACCENT})
- Warm wood floor {ACCENT_2}, {ACCENT_3} ambient glow
- Same figure as left, now relaxed — sitting on couch reading / sleeping peacefully / stretching / practicing hobby — depending on {RIGHT_ACTIVITY}
- {AUTOMATION_PROPS} visible: glowing product {PRODUCT_HERO_VISUAL} on shelf or table as hero element, subtle work-icons floating above the desk being handled automatically, plants alive, bed made
- Warm ambient lighting, soft shadows, inviting atmosphere

DIVIDER:
- Thin vertical black line with subtle glow between the two rooms, almost like a blueprint cross-section edge

TEXT OVERLAY:
- Top (12 percent): headline "{HEADLINE}" in white bold uppercase condensed sans-serif, with black gradient fade behind
- Bottom strip (12 percent): left label "{LEFT_LABEL}" in desaturated white, right label "{RIGHT_LABEL}" in {ACCENT_3}. Center below: "{SUPPORTING_TEXT}" in smaller Inter SemiBold

STYLE:
- Isometric 30-degree projection, clean linework, painterly shading with visible brushwork
- High contrast between the two rooms — left must feel genuinely stressful, right must feel genuinely restful
- Near-black exterior background {BG_PRIMARY}, NEVER light or white
- 3 percent film grain overlay
- Output text in {LANGUAGE}, correct spelling mandatory
- Do not add extra unspecified characters, extra text, logos or watermarks
- Do not make it photorealistic

LAYER PRIORITY (if model must crop, keep in this order):
1. Both rooms with their lighting contrast
2. Figure in each room (same character)
3. Product hero in the right room
4. Headline
5. Labels
6. Supporting text

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Stack rooms vertically:
- Top half (15-55 percent): "Without" room — cluttered, cold, exhausted figure at desk
- Bottom half (55-90 percent): "With {PRODUCT_NAME}" room — warm, organized, relaxed figure
- Horizontal glowing divider line at 55 percent
- Headline top (above top room in safe zone), labels at bottom

All style, palette, lighting, typography identical to base.
```

### Override 16:9 (YouTube Masthead / GDN Billboard)

```
Wide horizontal cutaway:
- Both rooms large and lateral, same structure but with more interior detail visible (full rooms, multiple floors optional)
- Headline occupies right-top 20 percent
- Labels at bottom
- Character in each room slightly larger for legibility at distance
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Magnésio + Zinco Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"white plastic bottle with gold cap on nightstand"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` |
| `CHARACTER_DESCRIPTION` | sim | — | `"woman late 50s, casual clothes"` |
| `PAIN_STATE_PROPS` | sim | — | `"piles of bills, dirty mugs, tangled wires, messy bed"` |
| `RIGHT_ACTIVITY` | sim | — | `"reading peacefully on couch"` |
| `AUTOMATION_PROPS` | sim | — | `"organized shelf, plant thriving, morning light through clean window"` |
| `HEADLINE` | sim | — | `"ISSO É UMA SEGUNDA-FEIRA DE MANHÃ"` |
| `LEFT_LABEL` | sim | `"ANTES"` | `"SEM SUPORTE"` |
| `RIGHT_LABEL` | sim | — | `"COM DOURAVITA"` |
| `SUPPORTING_TEXT` | sim | — | `"O REPOUSO QUE VOCÊ MERECE AOS 55+"` |
| `TONE` | sim | `"aspirational-calm"` | `"aspirational-calm"` / `"bold"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (comparação suave):**
```
Mesmo apartamento. Mesma pessoa. Dois mundos.

A diferença? 21 dias de Magnésio + Zinco Douravita.

O corpo aos 55+ pede minerais que param de ser produzidos. Quando você repõe, tudo que era caos vira rotina.
```

**Primary Text — Variação B (direta):**
```
Tem gente dormindo assim hoje à noite 👉

Gente que parou de brigar com insônia, câimbra e cansaço crônico. Magnésio + Zinco Douravita, 1 cápsula antes de dormir.

Você merece a segunda versão desse quarto.
```

**Primary Text — Variação C (curiosidade):**
```
Qual dos dois quartos é o seu?

Magnésio + Zinco Douravita — 2 minerais, 1 cápsula, noites inteiras de sono.
```

**Título do anúncio (headline):**
- A: `Uma casa, duas realidades`
- B: `Seu quarto em 21 dias`
- C: `Antes e depois do Magnésio`

## Variações A/B do Formato

1. **V1 — Casa inteira 2 andares:** cutaway de casa completa (cozinha + quarto + home office), cada cômodo com seu "antes/depois". Mais premium, melhor para produtos que afetam múltiplas áreas da vida.
2. **V2 — Cômodo único dividido:** em vez de 2 cômodos, 1 cômodo dividido ao meio com gradiente. Mais minimalista e direto, melhor para anúncios 1:1.
3. **V3 — Tempo do dia:** cômodo esquerdo de noite (escuro, caos), cômodo direito de manhã (luz solar, organizado). Reforça "transformação ao longo de uma noite com o produto".

## Compliance (BR)

- **CDC Art. 37:** comparação é genérica ("sem suporte" vs "com produto"), não nomeia concorrente.
- **Meta Ads:** cômodo "errado" não pode mostrar pessoa claramente doente (risco de violar policy de saúde). Manter em "cansaço/desorganização", não patologia.
- **ANVISA (suplemento Douravita):** não prometer "tratamento para insônia" ou "cura". Manter "apoio ao sono", "relaxamento muscular" como benefícios funcionais permitidos.

## Export Specs

- Formato: PNG (detalhes crispos) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `I03-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo da marca em miniatura (canto inferior)
- URL / short link
- Termos legais ("*consulte médico")
- Selos regulatórios (ANVISA)
- QR code
- Ícone/seta do CTA

## Erros Comuns

1. **Projeção inconsistente:** modelo às vezes mistura isométrico com perspectiva 1-ponto. Reforçar "30-degree isometric projection" duas vezes no prompt.
2. **Cômodos muito parecidos:** se a iluminação e organização não divergem dramaticamente, o contraste morre. Temperature delta (5500K vs 3000K) é non-negotiable.
3. **Personagem em escalas diferentes:** o personagem deve aparecer do mesmo tamanho nos dois cômodos — caso contrário parece cena de outra pessoa, não mesma vida transformada.
