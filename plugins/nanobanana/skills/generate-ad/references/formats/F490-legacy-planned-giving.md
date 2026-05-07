---
id: F490
template_version: 2.0
name: Legacy / Planned Giving
category: Nonprofit & Causes
subcategory: Legacy & Estate Giving
industry: multi
ad_type: static
angles: [legado, meaning, long-term-impact, authority]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [lead-gen, brand-awareness, trust-building, donor-retention]
avoid_for: [cold-audience, flash-sale, impulse-buy, premium-luxo]
event_tags: [year-end-giving, estate-planning-week, mission-anniversary]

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
    - { id: taboola_feed_square, name: "Taboola Square Native",  aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: yt_masthead,            reason: "16:9 não suporta stack vertical reflexivo deste formato" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para retrato + headline reflexiva" }
    - { id: gdn_mobile_banner,      reason: "320x50 — formato exige contemplação" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res desktop destrói tom emocional" }
---

# Legacy / Planned Giving

Anúncio estático que convida doadores maduros a incluir a causa em testamento ou doação planejada. Funciona em tom reflexivo e sóbrio, valorizando o legado além da vida — usar em campanhas de year-end giving, semanas de planejamento sucessório e comunicação para base fidelizada de doadores recorrentes.

## Psicologia

- **Significado transcendente:** o apelo ao legado ativa o sistema de meaning-making (Erikson stage 8) — a doação deixa de ser custo e vira construção de identidade pós-morte.
- **Autoridade institucional:** a estética sóbria (retrato + serifa clássica) sinaliza que a causa tem infraestrutura de décadas — reduz o medo de "essa ONG pode nem existir quando eu morrer".

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white quente (#F5F1E8) ou navy profundo (#1A1A2E)
- Texto primário: navy tinta #1A1A2E (em fundo claro) ou creme #F5F1E8 (em fundo escuro)
- Destaque: dourado fosco #C9A961 em palavras-chave (legacy, amanhã, futuro)
- CTA: navy sólido #1A1A2E com texto creme

**Tipografia:**
- Headline: serifa editorial (Playfair Display Bold, Lora, Cormorant) — transmite continuidade histórica
- Subheadline: serifa regular itálica
- Body/CTA: sans-serif humanista (Inter, Source Sans Pro)

**Iluminação do retrato:** luz lateral soft a 30°, vindo da esquerda-alta, tipo janela de igreja. Sombra longa suave ao lado oposto (blur 40px, opacidade 25%). Tons quentes, pele natural, sem filtro beauty.

**Fundo:** textura de papel algodonado com 8% grain sutil. Evitar gradientes brilhantes — o formato é **matte** por definição.

**Saturação:** dessaturada -15% global. O único toque saturado é o dourado do destaque.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Retrato de pessoa madura (55+) à esquerda, 40% da largura, olhar contemplativo fora do frame
2. À direita: headline em serifa bold (3-4 linhas) com uma palavra-chave em dourado
3. Abaixo da headline: subheadline curta em itálico (1 linha) sobre impacto multi-geracional
4. CTA retangular outline creme com texto navy, base-direita
5. Logo/selo da causa rodapé centro em escala pequena

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: subheadline itálico com contexto ("Seu legado continua")
- 15-60%: retrato vertical centralizado, ocupando 45% da altura
- 60-80%: headline serifa bold em 3 linhas, palavra-chave em dourado
- 80-90%: CTA full-width outline
- 95%: logo da causa (pequeno, centralizado)

**16:9:** NÃO SUPORTADO. Formato reflexivo depende de stack vertical e hierarquia editorial — wide quebra a leitura. Para placements 16:9, usar F492 (Corporate Partnership) com adaptação.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial legacy-giving nonprofit ad in {ASPECT_RATIO} aspect ratio for {CAUSE_NAME}.

COMPOSITION (horizontal layout):
- Background: warm off-white #F5F1E8 with subtle 8% cotton-paper grain texture overlay, matte finish, no gradient
- Left 40%: photographic portrait of {PORTRAIT_SUBJECT}, three-quarter framing from shoulders up, gaze directed slightly off-frame (contemplative, not smiling at camera), soft side light from top-left at 30 degrees like cathedral window light, natural skin tones with no beauty filter, long soft shadow to the right at 40px blur 25 percent opacity
- Right 55%: headline "{HEADLINE}" in classical editorial serif (Playfair Display Bold style) navy tint #1A1A2E, 3 to 4 lines, left-aligned, with the keyword "{HIGHLIGHT_WORD}" rendered in muted gold #C9A961
- Just below headline: short italic subheadline "{SUBHEADLINE}" in serif regular italic, same navy color, one line max
- Bottom-right: rectangular outline CTA button with navy border and text "{CTA_TEXT}", creme fill, clean sans-serif typography inside
- Bottom-center: small organization logo wordmark for "{CAUSE_NAME}" in understated scale

STYLE:
- Editorial, sober, museum-catalog polish, slow-read composition
- Desaturated palette by 15 percent globally, only the gold highlight stays saturated
- All text elements use solid flat colors with correct spelling mandatory
- The portrait is the only photographic element; all typographic UI stays flat
- Feels like a full-page New York Times nonprofit spread, not a direct-response ad
- Scroll-stopping through reverence, not urgency
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Portrait subject
2. Headline with gold highlight word
3. Italic subheadline
4. CTA button
5. Cause logo wordmark

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (12-22%): italic subheadline "{SUBHEADLINE}" centered, navy serif italic on warm off-white
- Middle (22-62%): vertical portrait centered, same soft cathedral lighting and desaturation
- Lower-middle (62-82%): headline "{HEADLINE}" centered, serif bold navy, 3 lines, keyword "{HIGHLIGHT_WORD}" in muted gold
- Lower (82-92%): full-width outline CTA button with navy border and text
- Bottom (95%): small cause logo wordmark centered

Everything else (palette, grain texture, portrait lighting, tone) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CAUSE_NAME` | sim | — | `"Instituto Longevidade Brasil"` |
| `PORTRAIT_SUBJECT` | sim | — | `"a 62-year-old Brazilian woman in a linen shirt, warm silver hair, contemplative expression"` |
| `HEADLINE` | sim | — | `"Seu amanhã pode cuidar de quem vier depois."` |
| `HIGHLIGHT_WORD` | sim | — | `"amanhã"` |
| `SUBHEADLINE` | sim | — | `"Inclua nossa missão no seu planejamento sucessório."` |
| `CTA_TEXT` | sim | `"Quero Deixar Meu Legado"` | `"Falar com um Consultor"` |
| `TONE` | sim | `"reverent"` | `"reverent"` / `"hopeful"` / `"reflective"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-legacy"` | `"nonprofit-legacy"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"classic"` / `"institutional"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#0B3D2E"` (substitui navy) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (legado multi-geracional):**
```
O que você construiu em décadas pode continuar construindo por gerações.

A doação testamentária é uma forma discreta e poderosa de garantir que a pesquisa em longevidade saudável siga evoluindo — muito depois da sua travessia.

Converse com nossa equipe de planejamento sucessório. Sem compromisso, sem pressa.
```

**Primary Text — Variação B (autoridade + convite):**
```
Há 60 anos, alguém escolheu apoiar a ciência que hoje te mantém ativo aos 60+.

Agora é sua vez de ser essa pessoa, para alguém que ainda nem nasceu.

Conheça o programa de legacy giving do Instituto Douravita.
```

**Primary Text — Variação C (reflexivo):**
```
A gente deixa muita coisa para trás.

Que tal deixar algo que continue curando?
```

**Título do anúncio (headline):**
- A: `Seu Legado, Longevidade de Todos`
- B: `Planejamento Sucessório com Propósito`
- C: `Deixe Mais do que Memórias`

## Variações A/B do Formato

1. **V1 — Fundo Navy:** inverta para fundo #1A1A2E com texto creme e headline em dourado. Sensação de "grande biblioteca histórica", ideal para causas culturais e universidades.
2. **V2 — Duas Gerações:** substitua retrato solo por avô+neto lado a lado, mesma iluminação soft. Amplifica o apelo multi-geracional diretamente no visual.
3. **V3 — Paisagem ao Fundo:** substitua retrato por foto de mãos enrugadas segurando muda de árvore, com campo desfocado ao fundo. Menos literal, mais simbólico — bom para causas ambientais.

## Compliance (BR)

- **CDC Art. 37:** não prometer benefícios fiscais específicos sem ressalva — "pode ter dedução de IR" (não "terá").
- **Meta Ads:** categoria "Social Issues" exige declaração de patrocinador e identidade verificada da causa. Rodar autorização antes de publicar.
- **LGPD:** não coletar dados sensíveis (religião, estado civil) na landing sem base legal declarada. CTA deve levar a página com política de privacidade visível.

## Export Specs

- Formato: PNG (preservar tipografia serifa) ou JPG 92% (se <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F490-{causa-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo oficial da causa em alta resolução (rodapé)
- Selos regulatórios (OSCIP, CEBAS, Doação Dedutível)
- QR code para landing de planejamento sucessório
- Fine print legal sobre dedutibilidade de IR
- URL curta do programa de legacy
- Ícone/flecha do botão CTA

## Erros Comuns

1. **Retrato sorrindo para câmera:** quebra o tom reflexivo e vira testemunho. O olhar precisa ser contemplativo, fora do frame.
2. **Cores saturadas no fundo:** vermelho/laranja tiram a autoridade institucional. Manter matte off-white ou navy.
3. **CTA transacional ("Doe Agora"):** legacy giving é conversa longa, não compra por impulso. Use "Falar com Consultor" ou "Conhecer o Programa".
