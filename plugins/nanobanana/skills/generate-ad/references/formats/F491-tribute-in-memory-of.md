---
id: F491
template_version: 2.0
name: Tribute / In Memory Of
category: Nonprofit & Causes
subcategory: Memorial & Tribute Giving
industry: multi
ad_type: static
angles:
- emotion
- memoria
- tribute
- connection
funnel_stages:
- mofu
- bofu
funnel_stage_primary: tofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- donor-retention
- brand-awareness
- emotional-connection
- lead-gen
avoid_for:
- cold-audience
- premium-luxo
- flash-sale
- impulse-buy
event_tags:
- day-of-remembrance
- world-cancer-day
- mission-anniversary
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
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_feed_square
    name: Taboola Square Native
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: yt_masthead
    reason: 16:9 quebra o recolhimento visual deste formato
  - id: gdn_leaderboard
    reason: 728x90 — não há espaço para retrato + mensagem de memória
  - id: gdn_mobile_banner
    reason: 320x50 — formato exige contemplação
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop destrói o tom emocional
template_color_defaults:
  BG_PRIMARY: '#F5F1E8'
  ACCENT: '#7A8B5C'
  TEXT_PRIMARY: '#2D2D2D'
  ACCENT_2: '#C9A961'
  CTA_BG: '#2D2D2D'
  CTA_TEXT: '#FFFFFF'
---

# Tribute / In Memory Of

Anúncio estático que convida doadores a homenagear alguém querido — viva ou falecida — através de uma doação em nome da pessoa. Tom delicado, visual memorial-garden, com espaço para gravar o nome do homenageado. Usar em datas comemorativas (Dia de Finados, aniversários de causa, Outubro Rosa/Novembro Azul) e campanhas de retenção de doadores engajados.

## Psicologia

- **Grief-to-action:** o luto ativa necessidade de dar sentido à perda; a doação em memória transforma dor em continuidade, reduzindo guilt e gerando closure.
- **Identidade vinculada:** homenagear uma pessoa específica faz o doador anexar a causa à memória afetiva — doadores tribute retornam 3x mais em campanhas futuras.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white quente #F5F1E8 ou rosé dessaturado #E8D8D0
- Texto primário: grafite #2D2D2D
- Destaque: dourado fosco #C9A961 no nome do homenageado
- Acento botânico: verde-oliva dessaturado #7A8B5C
- CTA: grafite sólido com texto creme

**Tipografia:**
- Headline: serifa suave (Cormorant, Lora, Playfair Display)
- Nome do homenageado: script handwritten (Great Vibes, Allura) ou serifa itálica grande
- Body/CTA: sans-serif humanista (Inter, Source Sans Pro)

**Iluminação:** soft diffused ambient, sem sombras duras — como janela em tarde nublada. Se houver elemento botânico (folha, flor), iluminado de cima por luz difusa.

**Fundo:** textura de papel algodonado com 6% grain. Opcional: aquarela botânica suave no canto inferior-esquerdo (folhagem verde-oliva desbotada).

**Saturação:** dessaturada -20% global. Aquarela botânica ainda mais dessaturada.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Aquarela botânica suave canto superior-esquerdo (folha/ramo, 20% da altura)
2. Headline curta serifa no topo-centro: "Em memória de" ou "Em homenagem a"
3. Nome do homenageado script grande, centralizado, dourado — elemento dominante (35% da altura)
4. Subheadline explicativa abaixo em serifa regular (1 linha)
5. CTA retangular grafite base-centro
6. Logo da causa canto inferior-direito pequeno

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: headline serifa pequena ("Em memória de")
- 15-55%: nome do homenageado script grande, centralizado em dourado
- 55-70%: ilustração botânica aquarela centralizada
- 70-85%: subheadline + linha de impacto (ex: "Sua doação em nome dele...")
- 85-93%: CTA full-width
- 97%: logo pequeno

**16:9:** NÃO SUPORTADO. Formato memorial precisa de espaço vertical para o nome respirar. Para 16:9 institucional, usar F490 (Legacy).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a tender memorial tribute nonprofit ad in {ASPECT_RATIO} aspect ratio for {CAUSE_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with subtle 6% cotton-paper grain, matte finish, no gradient
- Top-left corner (20% of height): soft watercolor botanical illustration of a delicate olive-green leaf cluster {ACCENT}, painterly washes, desaturated, hand-painted feel
- Top-center: small serif headline "{TRIBUTE_INTRO}" in graphite {TEXT_PRIMARY}, classical serif regular (Cormorant style), uppercase small-caps
- Center (dominant, 35% of height): honoree name "{HONOREE_NAME}" in elegant handwritten script (Allura / Great Vibes style) in {ACCENT_2}, perfectly centered, generous letter spacing
- Below name: short italic subheadline "{SUBHEADLINE}" in serif italic graphite, single line, centered
- Bottom-center: rectangular CTA button solid graphite {CTA_BG} with creme text "{CTA_TEXT}"
- Bottom-right corner: small cause logo wordmark "{CAUSE_NAME}" in understated scale

STYLE:
- Memorial garden aesthetic, sympathy-card polish, contemplative pacing
- Desaturated palette by 20 percent globally, only the gold script name maintains its warmth
- All text elements use solid flat colors with correct spelling mandatory
- Only the watercolor botanical has painterly texture; all typographic UI stays flat
- Feels like a tasteful greeting card, not a fundraising pitch
- Evokes respect and continuity, never exploitation of grief
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Honoree name in gold script
2. Tribute intro headline
3. Subheadline
4. CTA button
5. Watercolor botanical (can crop)
6. Cause logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (12-20%): small serif tribute intro "{TRIBUTE_INTRO}" centered, graphite
- Middle (20-55%): honoree name "{HONOREE_NAME}" centered in gold handwritten script, dominant
- 55-70%: watercolor botanical illustration centered
- 70-85%: italic subheadline "{SUBHEADLINE}" centered
- 85-93%: full-width graphite CTA button with creme text
- Bottom (97%): small cause logo wordmark

Everything else (palette, grain, painterly botanical, tone) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CAUSE_NAME` | sim | — | `"Instituto Douravita"` |
| `TRIBUTE_INTRO` | sim | `"EM MEMÓRIA DE"` | `"EM HOMENAGEM A"` / `"CELEBRANDO A VIDA DE"` |
| `HONOREE_NAME` | sim | — | `"Seu Antônio"` |
| `SUBHEADLINE` | sim | — | `"Sua doação mantém viva a missão que ele amava."` |
| `CTA_TEXT` | sim | `"Doar em Homenagem"` | `"Criar Minha Homenagem"` |
| `TONE` | sim | `"tender"` | `"tender"` / `"celebratory"` / `"reflective"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-tribute"` | `"nonprofit-tribute"` |
| `PRODUCT_STYLE` | sim | `"memorial"` | `"memorial"` / `"garden"` / `"classic"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BOTANICAL_ELEMENT` | não | `"olive leaf cluster"` | `"rosemary sprig"` / `"eucalyptus"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#5A7A5A"` (substitui verde-oliva) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (memória ativa):**
```
Tem gente que a gente perde. E tem gente que a gente continua.

Doar em memória de quem amamos é uma forma silenciosa — e poderosa — de manter viva a missão que essa pessoa acreditava.

Crie uma homenagem hoje. Você escolhe o nome, a mensagem, e nós cuidamos do resto.
```

**Primary Text — Variação B (celebração da vida):**
```
Ela ensinou você a cuidar da saúde. 
Ele nunca perdeu a curiosidade, mesmo aos 80.

Agora é sua vez de honrar o legado deles financiando a ciência que prolonga vidas como as deles.

Doação em homenagem — simples, eterna, dedutível.
```

**Primary Text — Variação C (curto e direto):**
```
Em vez de flores, plante pesquisa.

Homenageie quem você ama com uma doação em nome dele ou dela.
```

**Título do anúncio (headline):**
- A: `Doe em Memória de Alguém Especial`
- B: `Homenageie uma Vida que Marcou a Sua`
- C: `Uma Doação Que Dura para Sempre`

## Variações A/B do Formato

1. **V1 — Fundo Rosé:** substitua off-white por rosé dessaturado #E8D8D0. Remete a cartão de condolências — apropriado para causas de saúde feminina (câncer de mama).
2. **V2 — Foto do Homenageado:** adicione moldura circular com foto do ente querido acima do nome script. Mais pessoal, funciona em retargeting para doadores que já iniciaram cadastro.
3. **V3 — Jardim Memorial:** substitua folha isolada por aquarela mais ampla de canteiro florido ao fundo (opacidade 25%). Remete a jardim memorial — usar em campanhas de parques, florestas, plantio em homenagem.

## Compliance (BR)

- **CDC Art. 37:** não induzir a erro sobre impacto — "sua doação planta X árvores em nome dele" só se o programa realmente plantar.
- **Meta Ads:** "Social Issues" exige declaração de patrocinador. Conteúdo memorial NÃO pode usar foto real de pessoa falecida sem autorização familiar (direito de imagem post-mortem).
- **LGPD:** nome do homenageado inserido pelo doador é dado pessoal; tratar com base legal de "execução de contrato de doação" e descrever uso (placa memorial, carta, etc.).

## Export Specs

- Formato: PNG (preserva aquarela e script) ou JPG 92% (se <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F491-{causa-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve gerar estes elementos — adicione em overlay:
- Foto real do homenageado (se usada) em alta resolução
- Logo oficial da causa em vetor
- Selos regulatórios (OSCIP, Doação Dedutível)
- QR code para landing de tribute giving
- Fine print sobre comunicação com a família
- URL curta do programa

## Erros Comuns

1. **Tom fundraising-agressivo:** "DOE AGORA!" caps-lock quebra o recolhimento. Mantenha CTAs em Title Case suave.
2. **Visual colorido/saturado:** verde-limão, rosa-pink ou azul-neon matam a reverência. Fique no off-white + dourado + botânico dessaturado.
3. **Nome do homenageado em fonte bold moderna:** perde a intimidade do handwritten. Sempre script manuscrita ou serifa itálica fluida.
