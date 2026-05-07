---
id: C72
template_version: 2.0
name: Quiz / Assessment Carousel
category: E-Commerce & DTC
subcategory: Interactive Carousel
industry: multi
ad_type: carousel
angles: [diagnostico, engajamento, personalizacao, curiosidade, lead-gen]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [lead-gen, engajamento, segmentacao, save-share, personalizacao]
avoid_for: [flash-sale, bofu-duro-puro, premium-luxo-minimalista]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed, name: "Instagram Feed", aspect: "4:5", pixels: "1080x1350", recommended: true }
    - { id: fb_feed, name: "Facebook Feed", aspect: "4:5", pixels: "1080x1350" }
  unsupported:
    - { id: ig_stories,         reason: "Carousel nativo não existe em Stories" }
    - { id: ig_reels_cover,     reason: "Reels é vídeo" }
    - { id: fb_stories,         reason: "Idem IG Stories" }
    - { id: ig_explore,         reason: "Explore prioriza imagem única" }
    - { id: fb_marketplace,     reason: "Marketplace aceita apenas imagem única" }
    - { id: yt_shorts_cover,    reason: "Shorts é vídeo vertical" }
    - { id: yt_masthead,        reason: "Formato 16:9 não comporta sequência" }
    - { id: taboola_feed_thumbnail, reason: "Native single-image" }
    - { id: gdn_leaderboard,    reason: "Banners estáticos" }
    - { id: gdn_mobile_banner,  reason: "Idem GDN" }
---

# Quiz / Assessment Carousel

Carrossel de autodiagnóstico — usuário conta mentalmente pontos conforme responde cada slide e chega num "perfil/diagnóstico" no final que conecta com o produto. Exemplo: "em quais desses 5 sintomas você se encaixa? 0-1 = ótimo, 2-3 = atenção, 4-5 = hora de agir". Altíssimo engagement rate (comentários/saves) e qualifica leads.

## Psicologia

- **Auto-diagnóstico gera investimento cognitivo:** o leitor que já "contou seus pontos" está 4-5x mais propenso a ir atrás da solução. O quiz é a auto-venda.
- **Categorização personalizada:** "você é tipo X" ativa identidade (IKEA effect aplicado à identificação). A oferta posterior parece feita pra ele.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: off-white #FAFAF5 ou paleta test-card clara (#F5F7FA)
- Headings: navy #1A1A2E
- Accent question: roxo-avaliativo (#7C3AED) ou azul #3B82F6
- Accent marcador atual: verde #10B981
- Texto body: grafite #374151
- Checkbox selo: outline navy 2px + fill quando marcado
- Gauge/termômetro no final: gradient verde→amarelo→coral
- Slide capa e CTA: fundo navy com accent roxo

**Tipografia:**
- Pergunta do slide: Montserrat Bold 42pt navy
- Número da pergunta (grande): Montserrat Black 160pt roxo
- Label "PERGUNTA {N} DE {N}": Inter Bold uppercase 18pt letter-spacing +3 roxo
- Opções de resposta: Inter SemiBold 24pt navy (com checkbox)
- Body/instrução: Inter Regular 20pt grafite
- Resultado final (gauge): Playfair Display Italic 48pt
- CTA: Montserrat Bold uppercase 26pt

**Iluminação:** elementos gráficos flat. Checkboxes em outline navy com fill animado (modelo gera estado selecionado em alguns slides para efeito visual). Gauge/termômetro no final é vetor flat com marcador posicionado conforme "score".

**Fundo:** flat color + 3% grain + linha horizontal navy 1px no topo e base da área de pergunta. Cada slide tem micro-gráfico de progresso visual ("3/5 perguntas").

**Consistência:** header "AUTODIAGNÓSTICO | {THEME}" top-left, counter top-right, footer com instrução persistente "conte seus pontos mentalmente".

## Sequência de Slides

**Total: 8 slides (flexível 6-9).** Estrutura padrão Quiz:

- **Slide 1 — Capa com convite:** "VOCÊ É TIPO X?" + subtítulo + explicação rápida ("são 5 perguntas, conta os pontos mentalmente").
- **Slide 2 — Instrução:** como funciona (1 ponto por "SIM", etc.) — formato da regra.
- **Slides 3-6 — Uma pergunta por slide:** número + pergunta + 2-3 opções de resposta com checkbox.
- **Slide 7 — Revelação de resultado:** gauge com 3 faixas (verde/amarelo/coral) + descrição de cada perfil + call para "veja seu perfil no próximo".
- **Slide 8 — CTA por perfil + Produto:** o que fazer em cada faixa + CTA pro produto/guia correspondente.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de pergunta (3-6):
1. Header (8%): "AUTODIAGNÓSTICO | {THEME}" navy esquerda, counter direita
2. Número gigante à esquerda ("01", "02"...) em roxo accent
3. Label "PERGUNTA {N} DE {N}" roxo uppercase topo-direita
4. Pergunta (40pt navy bold) abaixo do label, 2-3 linhas
5. Opções de resposta listadas verticalmente, cada uma com checkbox outline navy + texto
6. Footer (10%): "Conte 1 ponto pra cada SIM" persistente + progress + brand + counter

Slide capa (1): headline grande + visual gauge preview.
Slide instrução (2): regra grande centralizada + ícone.
Slide revelação (7): gauge horizontal com 3 faixas + 3 blocos de texto por faixa.
Slide CTA (8): perfil detalhado + produto + CTA.

**9:16 (vertical):** NÃO SUPORTADO — carousel nativo Meta apenas em Feed.

**16:9:** NÃO SUPORTADO. Perguntas precisam da verticalidade de leitura.

## Prompt Template Nano Banana Pro

**Contexto geral:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Header "AUTODIAGNÓSTICO | {THEME}" top-left, counter top-right
- Style: editorial self-assessment, clean typographic clarity, correct spelling mandatory, no shadows behind text

### Slide 1 (Capa)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a Quiz/Assessment carousel about {THEME} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: deep navy #1A1A2E with 4% grain and subtle radial gradient from center
- Top label "AUTODIAGNÓSTICO" in purple #7C3AED Inter Bold uppercase 24pt letter-spacing +3
- Below label: headline "{COVER_HEADLINE}" in white Montserrat Bold 54pt max 3 lines
- Below headline: subtitle "{COVER_SUBTITLE}" in white Inter Regular 24pt 80% opacity max 2 lines
- Center: horizontal gauge preview graphic, white 3px line with 3 colored segments (green, yellow, coral) and a navy diamond marker in the middle position, labeled "VOCÊ ESTÁ AQUI?" in purple 20pt
- Below gauge: instruction line "{TOTAL_QUESTIONS} perguntas — 1 minuto — resultado no final" in white Inter SemiBold 22pt letter-spacing +1
- Bottom-center: purple arrow ">" with caption "vamos" Inter Medium 18pt white 80%
- Top-right: counter "1/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 14pt white 60%

STYLE: editorial assessment cover, curious inviting, Output text in {LANGUAGE}, correct spelling mandatory

LAYER PRIORITY:
1. Cover headline
2. Gauge preview
3. AUTODIAGNÓSTICO label
4. Subtitle
5. Instruction line
6. Swipe indicator
7. Brand/counter
```

### Slide 2 (Regras)

```
Create slide 2 of {TOTAL_SLIDES} for Quiz/Assessment carousel, RULES slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: off-white #FAFAF5 with 3% grain
- Top header (8%): "AUTODIAGNÓSTICO | {THEME}" navy
- Below header: label "COMO FUNCIONA" in purple #7C3AED Inter Bold uppercase 20pt letter-spacing +3
- Below label: heading "{RULES_HEADING}" in Montserrat Bold 40pt navy max 2 lines
- Center: numbered rules list of 3 items, each with purple circular badge with white numeral + rule text in Inter SemiBold 22pt navy max 2 lines
- Below rules: callout box with light purple background, text "{RULE_EXAMPLE}" in Inter Italic 20pt graphite
- Footer (10%): instruction "Conte seus pontos mentalmente" in Inter SemiBold 18pt navy 80% + progress showing 0 of {TOTAL_QUESTIONS} + brand + counter

STYLE: editorial rules explainer, clear instructive, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Rules list
2. Rules heading
3. Example callout
4. COMO FUNCIONA label
5. Footer instruction
6. Header + counter
```

### Slide 3-6 (Pergunta)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Quiz/Assessment carousel, QUESTION slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: off-white #FAFAF5 with 3% grain and 1% subtle grid
- Top header (8%): "AUTODIAGNÓSTICO | {THEME}" navy letter-spacing +2, counter right
- Left column (28% width, top-aligned): massive numeral "{QUESTION_NUMBER_PADDED}" in Montserrat Black 180pt purple #7C3AED flat solid
- Right column (65%):
  - Label "PERGUNTA {QUESTION_NUMBER} DE {TOTAL_QUESTIONS}" in purple Inter Bold uppercase 18pt letter-spacing +3
  - Below label: question "{QUESTION_TEXT}" in Montserrat Bold 40pt navy max 3 lines
  - Below question: options list of {OPTION_COUNT} items, each with:
    - checkbox 28x28px outline navy 2px rounded 4px
    - option text "{OPTION_TEXT}" in Inter SemiBold 22pt navy max 2 lines
    - right side small point indicator "+{POINT_VALUE} pt" in purple Inter SemiBold 18pt
- Footer (10%): persistent instruction "Conte seus pontos mentalmente" in Inter SemiBold 16pt navy 70% + segmented progress bar showing {QUESTION_NUMBER}/{TOTAL_QUESTIONS} purple-filled + brand left + counter right

STYLE: editorial question card, clean legible typography, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Question numeral
2. Question text
3. Options with checkboxes
4. Question label
5. Point indicators
6. Header + footer
```

### Slide 7 (Revelação)

```
Create slide 7 of {TOTAL_SLIDES} for Quiz/Assessment carousel, REVELATION slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: off-white #FAFAF5 with 3% grain
- Top header identical
- Label "SEU RESULTADO" in purple uppercase 22pt letter-spacing +3
- Below label: heading "{REVEAL_HEADING}" in Playfair Display Italic 44pt navy max 2 lines
- Center: large horizontal gauge, 3 segments:
  - Green segment (0-1 pt) labeled "{GREEN_TIER_LABEL}" with green icon
  - Yellow segment (2-3 pt) labeled "{YELLOW_TIER_LABEL}" with yellow icon
  - Coral segment (4-5 pt) labeled "{CORAL_TIER_LABEL}" with coral icon
  - Each segment spans equal width with tier label above and point range below
- Below gauge: 3 short description blocks (one per tier), each with tier title in tier-color Inter Bold 22pt + 2-line description in Inter Regular 20pt graphite
- Footer: instruction "Próximo: o que fazer com seu resultado" in purple Inter SemiBold 18pt + progress complete + brand + counter

STYLE: editorial result revelation, clear tier visualization, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Gauge with 3 tiers
2. Reveal heading
3. Tier descriptions
4. SEU RESULTADO label
5. Footer instruction
6. Header + counter
```

### Slide 8 (CTA por Perfil)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for Quiz/Assessment carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: deep navy #1A1A2E with 4% grain, bookend with cover
- Top label "O QUE FAZER AGORA" in purple Inter Bold uppercase 24pt letter-spacing +3
- Below label: headline "{CTA_HEADLINE}" in white Montserrat Bold 44pt max 2 lines
- Center: 3 mini-cards side by side, one per tier (green/yellow/coral), each with:
  - tier label in tier-color uppercase 16pt
  - short recommendation "{TIER_RECOMMENDATION}" in white Inter SemiBold 18pt max 3 lines
- Below mini-cards: bridge copy "{BRIDGE_COPY}" in white Inter Regular 22pt 80% max 2 lines
- Center-right: small product hero "{PRODUCT_HERO_VISUAL}" with soft lighting, 25% width
- Rectangular purple #7C3AED CTA button with white bold text "{CTA_TEXT}", 45% width, 8px rounded corners
- Below CTA: micro line "{CTA_MICRO}" in white 70% Inter Regular 18pt
- Top-right: counter "{TOTAL_SLIDES}/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 16pt white 70%

STYLE: editorial personalized CTA, bookend with cover, tiered recommendation, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. CTA button
2. CTA headline
3. 3 tier mini-cards
4. Bridge copy
5. Product hero
6. Brand mark
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `THEME` | sim | — | `"sarcopenia aos 55+"` |
| `COVER_HEADLINE` | sim | — | `"VOCÊ JÁ ESTÁ PERDENDO MASSA MAGRA?"` |
| `COVER_SUBTITLE` | sim | — | `"5 sinais em 1 minuto."` |
| `TOTAL_QUESTIONS` | sim | `"5"` | `"4"` / `"5"` / `"7"` |
| `TOTAL_SLIDES` | sim | `"8"` | perguntas + 3 (capa, regras, revel, CTA) |
| `SLIDE_NUMBER` | sim | — | `"4"` |
| `QUESTION_NUMBER` | sim | — | `"2"` |
| `QUESTION_NUMBER_PADDED` | sim | — | `"02"` |
| `RULES_HEADING` | sim | — | `"3 regras simples"` |
| `RULE_EXAMPLE` | sim | — | `"Ex: Pergunta 1 — 'Cansa subindo escada?' SIM = 1 ponto"` |
| `QUESTION_TEXT` | sim | — | `"Sente cãibra em pernas ou mãos à noite?"` |
| `OPTION_COUNT` | sim | — | `"2"` (normalmente SIM/NÃO) |
| `OPTION_TEXT` | sim | — | `"Sim, pelo menos 1x por semana"` |
| `POINT_VALUE` | sim | — | `"1"` / `"0"` |
| `REVEAL_HEADING` | sim | — | `"Onde você tá na escala?"` |
| `GREEN_TIER_LABEL` | sim | — | `"0-1 pt — ATENTO"` |
| `YELLOW_TIER_LABEL` | sim | — | `"2-3 pt — ALERTA"` |
| `CORAL_TIER_LABEL` | sim | — | `"4-5 pt — AGIR"` |
| `CTA_HEADLINE` | sim | — | `"OS PRÓXIMOS 90 DIAS DEPENDEM DO SEU PONTO"` |
| `TIER_RECOMMENDATION` | sim | — | `"0-1: mantém protocolo preventivo"` |
| `BRIDGE_COPY` | sim | — | `"Qualquer perfil se beneficia de creatina + força 2x semana."` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar of Douravita creatine 300g with gold foil label"` |
| `CTA_TEXT` | sim | `"VER PROTOCOLO"` | `"QUERO MEU KIT"` |
| `CTA_MICRO` | não | — | `"teste gratuito 7 dias"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"medico-amigavel"` | `"medico-amigavel"` / `"coach"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"premium"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (direto):**
```
5 perguntas. 1 minuto. A resposta é honesta.

Você já tá perdendo massa magra? Autodiagnóstico silencioso — ninguém vai saber seu score.

👉 Desliza. Conta os pontos. No slide 7 tá o resultado.
```

**Primary Text — Variação B (provocação leve):**
```
Sarcopenia começa em média aos 45. Aos 65, 40% já perdeu.

Mas como saber se tá começando com você? 5 perguntas.

Desliza pra descobrir seu ponto.
```

**Primary Text — Variação C (personalização):**
```
Protocolo pra evitar sarcopenia depende do seu ponto atual.

Fiz esse quiz rápido pra te mostrar onde você tá — e o que fazer.

5 perguntas, 1 min. Desliza.
```

**Título do anúncio (headline):**
- A: `Você já tem sarcopenia?`
- B: `Autodiagnóstico — 5 perguntas`
- C: `Descubra seu ponto em 1 min`

## Variações A/B do Formato

1. **V1 — Quiz Visual (emojis ou ícones por opção):** trocar checkbox por ícones (sorriso/neutro/triste). Mais acessível, taxa de conclusão maior em público +60.
2. **V2 — Quiz com Scroll Reveal (sem pontos):** remover sistema de pontos. Cada slide revela "se você marcou isso, significa X". Menos friccional, mais educativo, menos lead-gen.
3. **V3 — Quiz Tipológico (Buzzfeed):** em vez de gauge 0-5, categorizar em "você é tipo A/B/C/D" com arquétipos nomeados (ex: "Velocista", "Maratonista"). Maior viralidade e saves, perde rigor diagnóstico.

## Compliance (BR)

- **CDC + Art. 37:** autodiagnóstico não pode ser apresentado como diagnóstico médico. Sempre disclaimer "não substitui consulta profissional" visível.
- **Meta Ads:** quizzes de saúde são sensíveis. Evitar "você tem doença X" — enquadrar como "sinais de atenção", "fatores de risco".
- **ANVISA (suplementos Douravita):** recomendação do produto pode ser feita como "apoio", nunca como tratamento. Em qualquer faixa (verde/amarelo/coral), o CTA é "conheça o protocolo", não "trate sua sarcopenia".

## Export Specs

- Formato: PNG (preferido) ou JPG 90%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo aspect ratio em todos os slides do set
- Nome do arquivo: `C72-quiz-{tema}-slide-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Seta "deslize" precisa
- Logo Douravita real
- QR code / short link no slide CTA
- Gauge de resultado em vetor limpo (Nano Banana distorce proporções)
- Checkboxes em vetor (estado não selecionado pra ficar neutro)
- Disclaimer médico em fine print

## Erros Comuns

1. **Perguntas enviesadas pra CORAL:** se toda pergunta vira "SIM = 1 ponto = problema", leitor sente manipulação. Balancear — incluir 1-2 perguntas "invertidas" pra dar credibilidade.
2. **Revelação sem nuance:** gauge em 3 faixas é o mínimo. Só 2 faixas ("OK ou PERIGO") parece alarmista; 5+ faixas vira overkill.
3. **CTA único para todos os perfis:** o charme do quiz é segmentação. CTA mostrar diferenciação por faixa ("verde: protocolo leve / coral: protocolo intensivo") aumenta conversão muito.
