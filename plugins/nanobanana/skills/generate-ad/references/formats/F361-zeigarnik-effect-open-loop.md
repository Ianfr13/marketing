---
id: F361
template_version: 2.0
name: Zeigarnik Effect / Open Loop
category: Cognitive Triggers & Psychology
subcategory: Curiosity & Incompletion
industry: multi
ad_type: static
angles:
- curiosidade
- open-loop
- cliffhanger
- engajamento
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
- engajamento
- lead-gen
- cold-audience
- story-hook
avoid_for:
- conversao-direta-bofu
- urgencia-pura
- premium-luxo
event_tags:
- launch
- story-campaign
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
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_feed_thumbnail
    name: Taboola Feed Thumbnail
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_midarticle
    name: Taboola Mid-Article
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: yt_masthead
    reason: 16:9 wide — cliffhanger vertical não aproveita
  - id: gdn_leaderboard
    reason: 728x90 — frase interrompida ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — texto longo embaralha
  - id: fb_marketplace
    reason: Marketplace é retail, cliffhanger soa fora de lugar
template_color_defaults:
  BG_PRIMARY: '#0A0A0A'
  BG_SECONDARY: '#DC2626'
  ACCENT: '#FACC15'
  TEXT_PRIMARY: '#FFFFFF'
  TEXT_MUTED: '#9CA3AF'
  CTA_BG: '#10B981'
  CTA_TEXT: '#FFFFFF'
---

# Zeigarnik Effect / Open Loop

Anúncio estático que apresenta uma frase, pergunta ou história propositalmente INCOMPLETA — interrompida com "..." ou cortada antes da revelação. O cérebro odeia buracos cognitivos e força o clique pra completar. Usar para ads de curiosidade em topo de funil, captar atenção antes de qualificar.

## Psicologia

- **Efeito Zeigarnik:** o cérebro retém tarefas incompletas com mais força que completas — uma frase cortada ocupa espaço mental até ser resolvida, o que força o clique.
- **Fricção de tensão cognitiva:** o desconforto leve da lacuna é resolvido só ao clicar — transforma passividade de scroll em ação quase reflexa.

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto carvão (#0A0A0A) ou vermelho saturado (#DC2626) — cores que sinalizam "atenção, algo importante"
- Texto principal: branco puro (#FFFFFF) — contraste máximo
- Parte interrompida (reticências, texto cortado): amarelo destaque (#FACC15) ou simplesmente desvanece em gradiente
- Ícone/indicador de "continua...": cursor piscando simulado, seta sugerida, ou puro "..."
- CTA: verde vivo (#10B981) ou branco com texto preto — promessa de resolução

**Tipografia:**
- Frase interrompida: serif editorial grande (Playfair Display Bold, Libre Caslon) OU sans-serif ultra-bold (Montserrat Black) — depende do tom
- Tamanho da frase: deve ocupar 50-60% da altura do frame
- Indicador de continuação (...): mesma fonte, mas em amarelo ou cinza 50% opacidade
- CTA: Inter Bold uppercase

**Iluminação:** mínima — formato é puramente tipográfico. Se houver elemento visual (pessoa de costas, objeto cortado), usar luz dramática (50/50 luz e sombra) para reforçar tensão.

**Fundo:** sólido com 3% noise. Opcional: vinheta sutil nas bordas (darkening 15%) para focar o olhar no centro.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 10%: label pequeno "LEIA ISSO:" ou "VERDADE INCONVENIENTE:" em amarelo uppercase
2. Frase interrompida ocupando 55% da altura centro: "A maioria das pessoas aos 55 perde energia porque..." (termina em "...")
3. As reticências em amarelo destacado
4. Subheadline pequena: "(o que acontece nos próximos 30 dias surpreende)"
5. Bottom 15%: CTA "DESCOBRIR AGORA" + micro-cta "leva 2 min"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: avoid top 250px and bottom 250px
- Top 8%: label pequeno
- 8-85%: frase interrompida dominante vertical (pode quebrar em 4-6 linhas)
- 85-95%: CTA + micro-cta

**16:9:** NÃO SUPORTADO. Frase longa cortada em wide fica deformada. Preferir F363 ou F131 para wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a curiosity-gap Open Loop ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal typography-dominant layout):
- Background: solid {BACKGROUND_COLOR} ({BG_PRIMARY} charcoal black OR {BG_SECONDARY} saturated red), with 3% fine noise texture and subtle 15% vignette darkening on edges
- Top 8-12% area: small uppercase label "{LABEL_TEXT}" (ex: "LEIA ISSO:", "VERDADE INCONVENIENTE:", "NINGUÉM FALA:") in {ACCENT} Inter Bold, letter-spacing wide
- Center 55-65% image height: large interrupted sentence "{OPEN_LOOP_TEXT}" in {TEXT_PRIMARY}, serif editorial bold (Playfair Display Bold) OR Montserrat Black depending on {TYPOGRAPHY_STYLE}, text left-aligned, breaks across 3-5 lines
- The very ending of the sentence cuts off mid-thought with "..." in {ACCENT}, same typography as the sentence
- Below the main text: small subheadline "{SUBHEADLINE}" in {TEXT_MUTED} Inter Medium italic, single line
- Bottom 12-15%: CTA button "{CTA_TEXT}" in {CTA_BG} or {CTA_TEXT} with black text, bold uppercase, rectangular rounded corners
- Directly below CTA: micro-text "{MICRO_CTA}" (ex: "leva 2 min") in 60% opacity white

STYLE:
- Editorial-provocative feel, newspaper-headline tension
- All text elements solid flat colors, correct spelling mandatory
- High contrast black/white/yellow; no soft gradients
- The interrupted ending "..." must feel intentional, not a typo
- Scroll-stopping: sentence readable at Instagram thumbnail
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Main interrupted sentence
2. Yellow "..." ending
3. CTA
4. Label
5. Subheadline
6. Micro-CTA (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical typography stack:
- Safe zones: avoid top 250px and bottom 250px
- Top 8-14%: Small label centered in yellow uppercase
- 14-82%: Main interrupted sentence occupies large vertical block, stacked in 5-7 short lines, ends with yellow "..."
- 82-90%: CTA full-width button
- 90-95%: Micro-CTA centered small

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Bootcamp Longevidade Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"digital-course"` / `"health-supplement"` / `"coaching"` |
| `PRODUCT_STYLE` | sim | `"editorial-bold"` | `"editorial-bold"` / `"tabloid"` / `"minimal"` |
| `LABEL_TEXT` | sim | — | `"VERDADE INCONVENIENTE:"` |
| `OPEN_LOOP_TEXT` | sim | — | `"A maioria das pessoas aos 55 perde energia porque..."` |
| `SUBHEADLINE` | sim | — | `"(o que acontece nos próximos 30 dias vai te surpreender)"` |
| `TYPOGRAPHY_STYLE` | sim | `"serif-editorial"` | `"serif-editorial"` / `"sans-ultra-bold"` |
| `BACKGROUND_COLOR` | sim | `"#0A0A0A"` | `"#0A0A0A"` / `"#DC2626"` |
| `CTA_TEXT` | não | `"DESCOBRIR AGORA"` | `"VER O FIM DA FRASE"` |
| `MICRO_CTA` | não | `"leva 2 min"` | — |
| `TONE` | sim | `"provocative"` | `"provocative"` / `"conspiratorial"` / `"mysterious"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (provocação):**
```
A frase no anúncio termina assim:
"...e nem percebe que está fazendo."

Clica pra ver qual é essa coisa que 82% das pessoas 55+ fazem todo dia.
```

**Primary Text — Variação B (história):**
```
Eu descobri essa coisa aos 58. Foi o que mudou minha energia nos últimos 6 meses.

Minha mãe, 71, ainda faz.
Meu pai, 76, parou e está 10 anos mais novo.

O que é?
Link na bio.
```

**Primary Text — Variação C (direta curiosa):**
```
1 coisa. Faz todo dia. Rouba sua energia.
Não é açúcar. Não é dormir pouco. Não é cafeína.

Clica e descobre.
```

**Título do anúncio (headline):**
- A: `O que 82% faz errado aos 55...`
- B: `A verdade sobre energia após 50`
- C: `Isso rouba sua energia todo dia`

## Variações A/B do Formato

1. **V1 — Fundo Vermelho Tabloide:** substitua preto por vermelho saturado #DC2626. Mais "clickbait editorial" — funciona melhor para audiência fria que consome conteúdo jornalístico.
2. **V2 — Pergunta Aberta:** substitua frase cortada por pergunta sem resposta. Ex.: "POR QUE SUA ENERGIA CAI APÓS OS 55?". Menos provocativo, mais curador.
3. **V3 — Com Imagem Cortada:** adicione imagem à direita literalmente "cortada" na borda do frame (ex.: metade de um rosto, metade de um pote de suplemento). Visual reforça a incompletude textual.

## Compliance (BR)

- **CDC Art. 37:** open loop não pode prometer informação que não será entregue. Se o ad diz "1 coisa rouba sua energia", a landing/post tem que entregar isso.
- **Meta Ads:** clickbait é tolerado se a entrega faz sentido; ads que prometem "você não vai acreditar" e entregam conteúdo genérico são reprovados. Mantenha honesto.
- **ANVISA (se produto saúde):** cuidado com "verdade chocante sobre sua saúde" — pode disparar review manual por parecer fake news médica. Preferir linguagem de "rotina/hábito".

## Export Specs

- Formato: PNG (preferido — nitidez tipográfica) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F361-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Cursor piscando animado (formato estático)
- QR code
- Logo da marca em miniatura
- Seta dentro do CTA
- URL
- Símbolos tipográficos exóticos

## Erros Comuns

1. **Frase interrompida banal:** "descubra como..." não gera tensão — o cérebro já ouviu. Precisa ser uma afirmação específica com lacuna factual ("a maioria faz X errado...").
2. **Entrega fraca na landing:** se o prospect clica e não acha a resposta, bounce explode. Open loop precisa de payoff IMEDIATO no destino.
3. **CTA genérico:** "Saiba mais" mata a tensão. CTA precisa prometer a resolução do loop ("Ver o fim da frase", "Descobrir agora").
