---
id: M05
template_version: 2.0
name: Gru's Plan (Cartoon)
category: Meme & Native Social
subcategory: Pain-Avoidance Meme
industry: multi
ad_type: meme-static
angles: [pain-avoidance, setup-reveal, humor]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [engagement, story-hook, call-out, brand-awareness]
avoid_for: [premium-luxo, b2b-enterprise, 16:9-media-buys]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: horizontal }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,        name: "Instagram Feed",       aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,     name: "Instagram Stories",    aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover, name: "Instagram Reels Cover",aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,     name: "Instagram Explore",    aspect: "1:1",  pixels: "1080x1080", recommended: true }
    - { id: fb_feed,        name: "Facebook Feed",        aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,     name: "Facebook Stories",     aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — meme viola editorial" }
    - { id: taboola_feed_square,    reason: "Native" }
    - { id: taboola_midarticle,     reason: "Native" }
    - { id: fb_right_column,        reason: "Low-res — 4 painéis ilegíveis" }
    - { id: gdn_leaderboard,        reason: "728x90 — não cabem 4 painéis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: yt_masthead,            reason: "16:9 — 4 painéis quadrados não adaptam" }
---

# Gru's Plan (Cartoon)

Meme estático em 4 painéis, formato Gru's Plan ilustrado. Gru apresenta plano com 3 passos crescentes + 1 painel final com a "descoberta" (repete o painel 3 com zoom no rosto surpreso). Use para construir setup narrativo curto que termina no produto resolvendo o impasse.

## Psicologia

- **Setup-payoff em 4 tempos:** a estrutura narrativa de planos-que-viram-revelação ativa processamento sequencial — o cérebro "lê" os 4 painéis como micro-história.
- **Quebra de expectativa:** o 4º painel inverte a lógica dos 3 primeiros, gerando prazer cognitivo (compartilhamento).

## Visual DNA

**Paleta:**
- Fundo escuro: marinho escuro (#1E2347) — tom noturno de apresentação
- Gru: cabeça calva tom pele (#D8A586), casaco preto (#0A0A0A), cachecol cinza (#4A5568)
- Quadro branco/flip chart: branco (#F7F7F7) com texto preto
- Texto dos planos: preto (#000000) em caixa alta

**Tipografia:**
- Texto do plano (no quadro): caps lock, sans-serif humanist ou cursiva marcador (Marker Felt, Caveat Bold) em preto
- Labels de legenda (opcional): Impact

**Iluminação:** cartoon flat. Gru iluminado por cima, sombra suave no chão.

**Sombra:** contorno 3-4px. Drop shadow no quadro (15px blur).

**Fundo:** cor sólida marinho. Opcional: textura sutil de palco.

**Saturação:** média — paleta limitada (4 cores principais).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Grid 2x2 de 4 painéis iguais (margem 4px preta entre eles)
2. Cada painel: Gru à esquerda (busto, ~35% do painel) + quadro branco à direita com texto do step
3. Painel 1 (top-esquerda): Gru apresentando step 1 com entusiasmo
4. Painel 2 (top-direita): Gru apresentando step 2 idem
5. Painel 3 (bottom-esquerda): Gru apresentando step 3 — momento de dúvida
6. Painel 4 (bottom-direita): Gru olhando para o MESMO texto do step 3 no quadro, com rosto chocado/resignado — é a "realização" (texto idêntico ao painel 3)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top/bottom 250px
- 4 painéis empilhados verticalmente (em coluna única)
- 15-30%: painel 1
- 30-50%: painel 2
- 50-70%: painel 3
- 70-90%: painel 4 (rosto zoom)

**16:9:** NÃO SUPORTADO. Grid 2x2 perde ritmo em wide. Para wide, usar M01 Drake.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cartoon Gru's Plan 4-panel meme in {ASPECT_RATIO} aspect ratio. 2x2 grid of equal-sized panels separated by 4px black borders. Each panel on a flat dark navy #1E2347 stage background.

PANEL 1 (TOP-LEFT): Cartoon bald man with long narrow head (Gru-style generic villain-in-suit character), wearing a black coat and grey scarf, standing on the left 35% of panel, presenting with confident gesture. On the right 65%: white whiteboard/flipchart with bold uppercase black marker-style text "{STEP_1_TEXT}" (max 7 words). Warm expression on character.

PANEL 2 (TOP-RIGHT): Same character, now gesturing more emphatically with both hands, still confident. Whiteboard text changes to "{STEP_2_TEXT}" (max 7 words). Same composition as panel 1.

PANEL 3 (BOTTOM-LEFT): Same character, eyebrows slightly raised, a moment of uncertainty starting to creep in. Whiteboard text: "{STEP_3_TEXT}" (max 8 words — this is the twist/problem). Include product reference or the core resolution hint here.

PANEL 4 (BOTTOM-RIGHT): Same character and SAME whiteboard text as Panel 3 ("{STEP_3_TEXT}"), but the camera pushes in on the character's face which now shows shocked/deflated/realization expression — mouth slightly open, eyes wide. The text is identical to panel 3 — the joke is the re-reading.

STYLE:
- Pure cartoon illustration, NOT photorealistic. Bold outlines, flat cartoon colors, high contrast.
- Character is a stylized generic villain-in-suit (NOT a trademarked likeness) with bald elongated head, black coat, grey scarf.
- Whiteboard text always uppercase, marker-style black hand-lettered sans-serif.
- The meme IS the ad: no logo bar, no footer, no watermark, no CTA button.
- All text uses solid flat colors with correct spelling mandatory.
- Output text in {LANGUAGE}.
- STEP_3 text must be identical in panels 3 and 4 — that's the format's punchline mechanic.

LAYER PRIORITY (if model must crop, keep in this order):
1. All 4 panels (don't crop any)
2. Whiteboard text in each panel
3. Character faces
4. Background

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace 2x2 grid with single-column 4-panel vertical stack for 9:16:
- Safe zones: avoid top 250px and bottom 250px
- Panel 1: 15-32% of frame
- Panel 2: 32-50%
- Panel 3: 50-70%
- Panel 4: 70-90%
- Each panel is wider than tall; character left, whiteboard right within each
- 3px black horizontal divider between panels

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"direct"` |
| `STEP_1_TEXT` | sim | — | `"COMPRAR CREATINA MAIS BARATA"` |
| `STEP_2_TEXT` | sim | — | `"ECONOMIZAR R$ 100 POR MÊS"` |
| `STEP_3_TEXT` | sim | — | `"ACABA EM 15 DIAS E RECOMPRAR"` |
| `TONE` | sim | `"playful"` | `"playful"` / `"sarcastic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `STAGE_COLOR` | não | `"#1E2347"` | `"#1E2347"` / `"#2D1B4E"` |
| `CHARACTER_COAT_COLOR` | não | `"#0A0A0A"` | `"#0A0A0A"` / `"#2C3E50"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (história curta):**
```
Plano perfeito pra economizar: comprar a creatina mais barata do mercado.
Passo 2: salvar R$ 100/mês.
Passo 3... o pote acaba em 15 dias e você recompra toda semana.

Creatina Douravita 300g → R$ 89, 90 dias de uso. Plano de vez.
```

**Primary Text — Variação B (humor direto):**
```
Isso é você todo mês?

Douravita 300g custa R$ 89 e rende 90 dias. Um pote. Três meses. Fim do plano furado.
```

**Primary Text — Variação C (call-out):**
```
Economia mentirosa tem 3 passos e sempre termina no mesmo lugar.

Douravita resolve no 1º.
```

**Título do anúncio (headline):**
- A: `O plano sempre falha no passo 3`
- B: `R$ 89 que duram 90 dias`
- C: `Economia de verdade`

## Variações A/B do Formato

1. **V1 — Fundo Roxo Palco:** trocar marinho por roxo escuro #2D1B4E — mais dramático, estilo "apresentação de vilão" canônico.
2. **V2 — Legendas Acima dos Painéis:** adicionar texto narrativo branco acima de cada painel ("Passo 1:", "Passo 2:"...) — versão mais explícita para audiência que não conhece o meme.
3. **V3 — Formato 3 Painéis:** remover o painel 4 (zoom shocked) e manter só 3 steps com whiteboard — versão minimalista, funciona quando STEP_3_TEXT é auto-suficiente como reveal.

## Compliance (BR)

- **Direito de imagem:** Gru/Despicable Me é Universal Pictures. Usar "stylized generic villain-in-suit character" — evitar a semelhança exata do personagem. Reforçar "generic" no prompt.
- **CDC:** ok — humor narrativo, sem claim.
- **Meta Ads:** ok.
- **ANVISA:** foco no texto dos steps em preço/rendimento, não em efeito corporal.

## Export Specs

- Formato: PNG (preferido — preserva linework) ou JPG 95%
- Color space: sRGB
- Peso máx: 1 MB (4 painéis = mais dado)
- DPI: 72 (web)
- Nome do arquivo: `M05-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo footer — NÃO
- CTA button — NÃO
- URL / short link — legenda
- Selos ANVISA — fora da arte
- QR code
- Legal fine print

## Erros Comuns

1. **STEP_3 diferente nos painéis 3 e 4:** o meme SÓ funciona se os painéis 3 e 4 têm o MESMO texto — é o mecanismo da piada. Reforçar "identical text" no prompt.
2. **Personagem com semelhança exata a Gru:** copyright. Sempre "stylized generic" no prompt.
3. **Texto dos steps longo demais:** >8 palavras em qualquer step quebra a leitura rápida dos 4 painéis. Cortar para frases nominais curtas.
