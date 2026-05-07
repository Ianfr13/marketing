---
id: F238
template_version: 2.0
name: Tutorial / How-to-Apply
category: Beauty & Personal Care
subcategory: Education & Onboarding
industry: multi
ad_type: static
angles: [education, clarity, usability, authority]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [education, new-product-launch, onboarding, reduces-returns, repeat-purchase]
avoid_for: [pure-discount, performance-urgency, emotional-brand]
event_tags: [launch, onboarding, post-purchase-retention]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: grid }
  "4:5":  { pixels: "1080x1350", layout: grid, recommended: true }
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
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumbnail", aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: yt_masthead,            reason: "Tutorial precisa verticalidade pra steps" }
    - { id: fb_marketplace,         reason: "Marketplace desaprova instruções longas" }
    - { id: fb_right_column,        reason: "Low-res — steps ilegíveis" }
    - { id: gdn_leaderboard,        reason: "728x90 — não cabe 3+ passos" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
---

# Tutorial / How-to-Apply

Anúncio estático que ensina o espectador a **usar o produto em 3-5 passos numerados**, cada um com imagem + legenda curta. Reduz fricção pré-compra ("parece fácil de usar") e pós-compra ("sei o que fazer"). Funciona para skincare, suplementos, eletrônicos simples, tinturas, peças de moda com instrução de styling.

## Psicologia

- **Redução de esforço cognitivo:** passo-a-passo numerado transforma "complexo" em "simples" — baixa a barreira de uso, eleva a percepção de valor.
- **Autoridade pedagógica:** quem ensina parece expert; a marca é vista como especialista, não como vendedor.

## Visual DNA

**Paleta (uso exato):**
- Fundo: neutro claro (#FAF3E0 creme / #F4F4F2 off-white) ou escuro monocromático (#1A1A1A)
- Números dos steps: círculos com cor de marca (#D4A574 dourado / #2B4C7E azul) + texto branco dentro
- Texto de instrução: grafite (#2A2A2A) sobre claro, creme (#FAF3E0) sobre escuro
- Highlight de step ativo/destaque: amarelo (#FFD60A) ou verde-ação (#6B9E6E)
- Seta/linha conectora: cinza médio (#B0B0B0) sutil tracejada

**Tipografia:**
- Headline principal: sans-serif bold (Inter Bold, Montserrat Bold) caixa alta
- Números dos steps: numérica display bold (Playfair Black, Anton) grande
- Texto de cada passo: sans-serif medium (Inter Medium) 18-22pt, 2-3 linhas max
- Tag de tempo ("30s" / "1 min"): mono pequeno (Plex Mono)

**Iluminação:** cada step-image usa luz natural suave frontal. Consistência crítica — os 3-5 frames devem parecer da mesma sessão fotográfica (mesma temperatura, mesma distância da luz). Sombras leves 45°, blur 20px, opacidade 25%.

**Fundo:** superfície única coerente (mármore, linho, madeira clara) repete nos 3-5 frames. Pode ter variação sutil de ângulo mas não de material.

**Saturação:** baixa-média, produto e mão/gesto em cor natural; fundo dessaturado.

## Layout por Aspect Ratio

**1:1 / 4:5 (grid — ig_feed, fb_feed, ig_explore):**
1. Headline no topo ("COMO USAR EM 3 PASSOS" / "TUTORIAL RÁPIDO")
2. Grid de 3 colunas × 1 linha (ou 2×2 se 4 passos): cada célula tem imagem de ação no topo, número circular, texto curto abaixo
3. Setas finas tracejadas conectam step 1 → 2 → 3 (opcional, minimalista)
4. Texto de cada passo em 2-3 linhas max ("1. Agite o pote. 2 segundos basta.")
5. Tag de tempo total no canto ("Leva 30 segundos")
6. CTA + wordmark inferiores

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-15%: Headline
- 15-85%: Stack vertical de 3-5 steps, cada um ocupando ~22-28% da altura:
  - Imagem circular/quadrada à esquerda (40% largura)
  - Número grande + texto à direita (60% largura)
- 85-95%: CTA final + wordmark
- Setas verticais conectam steps

**16:9:** NÃO SUPORTADO. Tutorial demanda altura pra sequência. Wide força steps minúsculos. Usar F245 (Try-On/Virtual Try) ou C55 (carousel) para wide horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean step-by-step tutorial static ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, showing how to use the product in {STEP_COUNT} steps.

COMPOSITION (horizontal tutorial grid):
- Background: {BACKGROUND_COLOR_HEX} flat surface with subtle 3% paper-grain noise overlay, same across all step frames
- Top area (10-15%): headline "{HEADLINE}" in Montserrat Bold caps, {HEADLINE_COLOR}, centered, max 5 words
- Main area: horizontal grid of {STEP_COUNT} equal cells (3 or 4 columns), each cell contains:
  - Top portion: square photorealistic step image showing {STEP_1_VISUAL} / {STEP_2_VISUAL} / {STEP_3_VISUAL} / {STEP_4_VISUAL}, each with gesture-focused composition (hand holding product, pouring, applying, rubbing), same soft natural light from 45 degrees, same neutral background within each cell
  - Middle: circular step number "1" / "2" / "3" / "4" in {ACCENT_COLOR_HEX} filled circle with white bold number inside, diameter ~60px
  - Bottom portion: instruction text "{STEP_1_TEXT}" / "{STEP_2_TEXT}" / "{STEP_3_TEXT}" / "{STEP_4_TEXT}" in Inter Medium 20pt, {TEXT_COLOR}, max 3 lines per step
- Between cells: thin dashed connector arrow in gray #B0B0B0, subtle, horizontal
- Bottom-right: total-time tag "{TOTAL_TIME}" in mono small "takes X seconds/minutes"
- Bottom-center: {BRAND_NAME} wordmark in refined typography, {ACCENT_COLOR_HEX}

STYLE:
- Editorial pedagogical aesthetic, magazine how-to feel
- Step images share SAME surface, SAME lighting, SAME color temperature — visual continuity is critical
- Hand/gesture is the protagonist — product visible but not dominating each frame
- Numbers are clean, flat, consistent size across steps
- All text solid flat color, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Step images (all equal priority)
2. Step numbers (circular)
3. Headline
4. Step instruction text
5. Brand wordmark
6. Total-time tag (can be cropped)
7. Connector arrows (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical step stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-15%): Headline "{HEADLINE}" centered
- Middle (15-85%): Vertical stack of {STEP_COUNT} steps, each ~22-28% height:
  - Left 40% of row: square step image (same visuals)
  - Right 60%: large step number + instruction text side-by-side
- Vertical dashed connector line between steps on the left side, runs through number circles
- Bottom (85-95%): Total-time tag + brand wordmark centered

Same lighting continuity and typography rules as base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial-clean"` | `"editorial-clean"` / `"minimal"` / `"warm-lifestyle"` |
| `HEADLINE` | sim | — | `"COMO TOMAR EM 3 PASSOS"` |
| `HEADLINE_COLOR` | sim | `"#2A2A2A"` | `"#2A2A2A"` / `"#FAF3E0"` |
| `STEP_COUNT` | sim | `"3"` | `"3"` / `"4"` / `"5"` |
| `STEP_1_VISUAL` | sim | — | `"hand scooping 3g of white creatine powder from a matte-black jar with a clear plastic scoop"` |
| `STEP_1_TEXT` | sim | — | `"Pegue 1 colher (3g) da creatina."` |
| `STEP_2_VISUAL` | sim | — | `"pouring the scoop into a glass of water on a wooden surface"` |
| `STEP_2_TEXT` | sim | — | `"Misture em 200ml de água ou suco."` |
| `STEP_3_VISUAL` | sim | — | `"hand holding the mixed glass, ready to drink, morning light"` |
| `STEP_3_TEXT` | sim | — | `"Tome todo dia, em qualquer horário."` |
| `STEP_4_VISUAL` | não | — | `"calendar with consistent daily checkmarks"` |
| `STEP_4_TEXT` | não | — | `"Mantenha por 30 dias e sinta."` |
| `BACKGROUND_COLOR_HEX` | sim | `"#FAF3E0"` | `"#FAF3E0"` / `"#1A1A1A"` |
| `ACCENT_COLOR_HEX` | sim | `"#D4A574"` | `"#2B4C7E"` / `"#6B9E6E"` |
| `TEXT_COLOR` | sim | `"#2A2A2A"` | `"#2A2A2A"` / `"#FAF3E0"` |
| `TOTAL_TIME` | sim | — | `"leva 30 segundos"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `TONE` | sim | `"pedagogical-warm"` | `"clinical"` / `"warm-lifestyle"` / `"minimal"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (simplicidade):**
```
Começar com creatina é mais fácil do que parece.

3 passos. 30 segundos. Uma rotina que cabe em qualquer manhã.

O pote dura 90 dias. O hábito, uma vida. Link na bio.
```

**Primary Text — Variação B (educação):**
```
Dúvida mais comum dos nossos clientes: "Tomo antes ou depois do treino?"

Resposta: tanto faz. O que importa é tomar TODOS os dias — é por saturação, não por timing.

3g. Qualquer horário. 30 dias pra sentir.
```

**Primary Text — Variação C (direta):**
```
Como tomar Creatina Douravita:

1) 1 colher (3g)
2) Mistura em 200ml de líquido
3) Toma. Todo dia.

Não tem ciência oculta. Tem constância.
```

**Título do anúncio (headline):**
- A: `Como tomar em 3 passos`
- B: `Rotina simples — creatina`
- C: `Tutorial rápido Douravita`

## Variações A/B do Formato

1. **V1 — Stacked Vertical com Mãos Reais:** 3 steps empilhados verticalmente em fotos mais amplas (cada uma ocupa 30% da altura), cada uma com close de mão em ação. Mais cinematográfico, melhor pra 9:16.
2. **V2 — Isometric/Flat Illustration:** substituir fotografia por ilustração flat/isométrica dos steps. Mais universal (sem modelo = sem viés), ótimo pra categoria tech/app/SaaS.
3. **V3 — Split Split:** 2 colunas × 2 linhas (4 passos), com uma célula destacada em cor de marca (ex: step 3 mais colorido = "momento chave"). Hierarquiza o passo crítico.

## Compliance (BR)

- **CDC Art. 37:** instrução de uso no ad deve coincidir com bula/rótulo. Divergência = propaganda enganosa.
- **Meta Ads:** tutoriais claros são bem recebidos; evitar mostrar uso incorreto do produto (mistura de suplementos proibida sem prescrição).
- **ANVISA (produto saúde Douravita):** dose no tutorial deve bater com dose recomendada oficial. "1 colher (3g)" tem que ser o dosificador que acompanha o produto.
- **Segurança:** se categoria tem contraindicação (ex: "não usar em pele lesionada"), incluir micro-disclaimer no canto.

## Export Specs

- Formato: PNG (step images + text ficam crisp) ou JPG 92% mínimo
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F238-{produto-slug}-tutorial-{step-count}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos:
- Ícones de emoji/seta precisos (modelo distorce)
- Disclaimer legal ("*consulte profissional", "contraindicações no rótulo")
- Logo vetorial da marca
- URL / QR code
- Selo ANVISA/registro
- Links clicáveis

## Erros Comuns

1. **Passos desconectados visualmente:** se os 3 frames parecem 3 fotos de bancos de imagem diferentes (luz/fundo/cor inconsistentes), o cérebro não liga a sequência. Continuidade é a regra-ouro.
2. **Texto longo:** mais de 3 linhas por step quebra a premissa "rápido/simples". Cortar sem dó.
3. **Sem imagem de resultado:** muitos tutoriais terminam no "aplique" sem mostrar o "pronto". Se couber, adicionar um 4º frame com resultado — ou tag de tempo claro ("30s").
