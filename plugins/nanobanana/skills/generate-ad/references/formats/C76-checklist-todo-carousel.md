---
id: C76
template_version: 2.0
name: Checklist / To-Do Carousel
category: E-Commerce & DTC
subcategory: Educational Carousel
industry: multi
ad_type: carousel
angles:
- educacao
- actionable
- clareza
- promessa-pratica
- save-worthy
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
- lead-gen
- educacao
- save-share
- brand-awareness
- autoridade
avoid_for:
- flash-sale
- premium-luxo-minimalista
- bofu-puro
event_tags: []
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
    supported: false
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
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  unsupported:
  - id: ig_stories
    reason: Carousel nativo não existe em Stories — usar sequência de Stories
  - id: ig_reels_cover
    reason: Reels é vídeo — converter em vídeo-checklist
  - id: fb_stories
    reason: Idem IG Stories
  - id: ig_explore
    reason: Explore prioriza imagem única e Reels
  - id: fb_marketplace
    reason: Marketplace aceita apenas imagem única
  - id: yt_shorts_cover
    reason: Shorts é vídeo vertical
  - id: yt_masthead
    reason: Formato 16:9 wide não comporta sequência
  - id: taboola_feed_thumbnail
    reason: Native single-image, não aceita carousel
  - id: gdn_leaderboard
    reason: Banners estáticos, não suportam swipe
  - id: gdn_mobile_banner
    reason: Idem GDN
template_color_defaults:
  BG_PRIMARY: '#FAF7F2'
  ACCENT: '#E94560'
  BORDER: '#1A1A2E'
  BORDER_2: '#E94560'
  TEXT_PRIMARY: '#374151'
---

# Checklist / To-Do Carousel

Carrossel estruturado como lista de verificação acionável ("5 coisas pra fazer antes de começar a treinar depois dos 55"). Cada slide é um item marcável da lista, com checkbox visível e instrução executável em uma frase. Alta taxa de save porque o usuário quer voltar para executar. Ideal para educação em nichos onde o público precisa de clareza passo-a-passo (saúde, finanças, produtividade, nutrição).

## Psicologia

- **Efeito Zeigarnik:** listas incompletas geram tensão cognitiva que força a conclusão — aumenta conclusão de carousel de 40% para 70% quando o checkbox está explícito.
- **Promessa de execução:** "5 coisas que você deve fazer" promete clareza prática, diferente de "5 dicas" (vago). Reduz custo cognitivo e aumenta taxa de salvamento em 2-3x.
- **Commitment escalado:** marcar itens mentalmente cria comprometimento com a marca que entregou a clareza — prepara o BOFU.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: off-white quente (#FAF7F2) ou papel bege (#F5EFE3) — evoca caderno/planner
- Headings: navy profundo (#1A1A2E)
- Texto corpo: cinza grafite (#374151)
- Accent checkbox marcado: verde confiança (#10B981) ou coral (#E94560)
- CTA: fundo navy #1A1A2E, texto branco

**Tipografia:**
- Número da tarefa: Montserrat Black 120-140pt (bloco numérico à esquerda)
- Label "PASSO X DE N" ou "TAREFA X": Inter Bold uppercase 18pt com tracking +2
- Título da tarefa: Montserrat Bold 38-44pt (ação imperativa: "Meça", "Beba", "Agende")
- Descrição de suporte: Inter Regular 20-22pt, line-height 1.5, max 3 linhas
- CTA: Montserrat Bold uppercase 24pt

**Iluminação/estilo visual:** flat design editorial — sem fotos de produto em slides de tarefa. Ilustração vetorial mínima ou ícone line-art 2px stroke ao lado do item. Checkbox é o herói visual — grande (120px), com marca verde ✓ bold em todos os slides anteriores ao atual (efeito "avanço").

**Fundo:** cor sólida off-white/bege com textura de papel sutil (3% grain + linhas horizontais muito claras a 10% opacidade simulando caderno pautado). Reforça metáfora de "lista de afazeres".

**Consistência entre slides:** header fixo "CHECKLIST | {TITULO_LISTA}" esquerda, slide counter direita. Na lateral esquerda de cada slide, miniatura vertical da lista completa com todos os itens — o item atual destacado, os anteriores com check verde, os seguintes com checkbox vazio. Isso dá contexto de progresso em cada swipe.

## Sequência de Slides

**Total: 7 slides (flexível 6-9).** Estrutura padrão Checklist:

- **Slide 1 — Capa/Promessa:** headline "{N} COISAS PRA FAZER ANTES DE TREINAR AOS 55+" + subtítulo curto + ícone grande de checkbox vazio com ✓ coral sobreposto.
- **Slide 2 — Tarefa 1:** "01 — FAÇA O CHECK-UP" + descrição + checkbox gigante sem marca.
- **Slide 3 — Tarefa 2:** "02 — MEÇA SUA PRESSÃO SEMANAL" + descrição.
- **Slide 4 — Tarefa 3:** "03 — COMECE COM CREATINA" + descrição.
- **Slide 5 — Tarefa 4:** "04 — AJUSTE A HIDRATAÇÃO" + descrição.
- **Slide 6 — Tarefa 5:** "05 — AGENDE 3 TREINOS SEMANAIS" + descrição.
- **Slide 7 — CTA Final:** "PRONTO PRA COMEÇAR?" + todos os itens com ✓ verde + botão CTA + logo.

O último slide fecha o loop Zeigarnik mostrando todos os checkboxes marcados — gratifica o cérebro e converte.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de tarefa (2-6):
1. Header superior (8% altura): "CHECKLIST | {LIST_TITLE}" esquerda, slide counter direita
2. Lateral esquerda (12% largura): miniatura da lista vertical completa com ícones de checkbox pequenos — item atual circulado, anteriores com ✓ verde, seguintes vazios
3. Coluna central/direita (88% largura):
   - Número da tarefa gigante no topo esquerdo da coluna ("01", "02"...) em navy
   - Label pequeno uppercase ("PASSO 1 DE 5") em coral ou verde accent
   - Título da tarefa em imperativo Montserrat Bold 42pt (2 linhas max)
   - Checkbox gigante 120x120px à direita do título, borda navy 6px, vazio
   - Descrição 2-3 linhas Inter Regular 22pt em grafite
   - Ícone line-art (24px stroke) 80x80px canto inferior direito reforçando a ação
4. Rodapé (5% altura): "{BRAND_NAME}" esquerda, barra de progresso "▬▬▬▬○○○" direita

Slide capa (1): headline centralizada, checkbox gigante com ✓ coral, subtítulo, seta "deslize".
Slide CTA (final): todos os 5 itens listados com ✓ verde + headline "PRONTO PRA COMEÇAR?" + botão CTA navy retangular.

**9:16 (vertical):** NÃO SUPORTADO — carousel nativo Meta apenas em Feed. Para distribuição vertical, usar sequência de Stories.

**16:9:** NÃO SUPORTADO. Wide horizontal quebra leitura vertical de lista.

## Prompt Template Nano Banana Pro

**Contexto geral para TODOS os slides:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Consistent 80px safe-zone, header "CHECKLIST | {LIST_TITLE}" top-left, brand "{BRAND_NAME}" footer
- Style: editorial checklist planner, warm paper aesthetic, correct spelling mandatory, no shadows behind text

### Slide 1 (Capa)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a Checklist/To-Do carousel about {CHECKLIST_TOPIC} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: {BG_PRIMARY} with subtle horizontal ruled lines at 10% opacity (notebook paper feel) and 3% film grain
- Top-center label "CHECKLIST" in Inter Bold uppercase 22pt {ACCENT}, letter-spacing +3
- Center hero element: giant empty checkbox 400x400px with thick {BORDER} border 10px, containing a bold {BORDER_2} checkmark ✓ slightly oversized and tilted 8 degrees (playful)
- Below checkbox: main headline "{COVER_HEADLINE}" Montserrat Bold uppercase 52pt navy, max 3 lines, center-aligned
- Below headline: subheadline "{COVER_SUBHEADLINE}" Inter Regular 22pt graphite {TEXT_PRIMARY}, max 2 lines
- Bottom-center: small coral arrow "←" with caption "deslize e marque" Inter Medium 18pt navy 70%
- Top-right corner: slide counter "1/{TOTAL_SLIDES}" Inter Medium navy 60%
- Bottom-left: "{BRAND_NAME}" brand mark Inter Regular 16pt navy 70%

STYLE: editorial planner cover, warm notebook aesthetic, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Giant checkbox with checkmark
2. Cover headline
3. Subheadline
4. Checklist label
5. Swipe indicator
```

### Slide 2-N (Tarefa)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Checklist/To-Do carousel about {CHECKLIST_TOPIC} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: warm off-white #FAF7F2 with subtle horizontal ruled lines at 10% opacity (notebook feel) and 3% grain
- Top header strip (8% height): "CHECKLIST | {LIST_TITLE}" in Inter Bold uppercase 20pt navy #1A1A2E letter-spacing +2, slide counter "{SLIDE_NUMBER}/{TOTAL_SLIDES}" right-side navy 60%
- Left sidebar (12% width): vertical mini-list showing all {TOTAL_STEPS} items with small 28px checkboxes — items 1 to {STEP_NUMBER_MINUS_1} marked with green #10B981 ✓, current item {STEP_NUMBER} in navy circle border, following items as empty checkboxes
- Main area (88% width):
  - Top-left: massive numeral "{STEP_NUMBER_PADDED}" Montserrat Black 140pt navy #1A1A2E
  - Small label above title "PASSO {STEP_NUMBER} DE {TOTAL_STEPS}" in coral #E94560 Inter Bold uppercase 18pt letter-spacing +3
  - Imperative task title "{TASK_TITLE}" Montserrat Bold 44pt navy #1A1A2E, max 2 lines, left-aligned
  - Right of title: giant empty checkbox 120x120px with thick navy border 6px, slight tilt 3 degrees
  - Below title: task description "{TASK_DESCRIPTION}" Inter Regular 22pt graphite #374151, max 3 lines, line-height 1.5
  - Bottom-right corner: minimal line-art icon 80x80px 2px stroke navy illustrating "{TASK_ICON_CONCEPT}"
- Bottom footer (5% height): "{BRAND_NAME}" Inter Regular 14pt navy 60% bottom-left, horizontal progress bar bottom-right showing {SLIDE_NUMBER}/{TOTAL_SLIDES} filled coral

STYLE: editorial planner, flat design with warm paper texture, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Task title
2. Empty checkbox
3. Step numeral
4. Task description
5. Mini-list sidebar
6. Header + footer
```

### Slide Final (CTA)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for Checklist/To-Do carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: warm off-white #FAF7F2 with subtle ruled lines at 10% opacity and 3% grain
- Top-center headline "{CTA_HEADLINE}" Montserrat Bold uppercase 48pt navy #1A1A2E, max 2 lines, center-aligned
- Below headline: vertical stack of all {TOTAL_STEPS} items with green #10B981 filled checkboxes ✓ and item titles in Inter SemiBold 22pt navy, each line 60px tall, left-aligned within a centered block (70% width)
- Below checklist: rectangular navy #1A1A2E CTA button with white Montserrat Bold 24pt text "{CTA_TEXT}", 45% width, 8px rounded corners, solid flat color
- Below CTA: social proof "{SOCIAL_PROOF_LINE}" Inter SemiBold 22pt graphite #374151, max 2 lines, center-aligned
- Top-right: counter "{TOTAL_SLIDES}/{TOTAL_SLIDES}" navy 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 16pt navy 70%

STYLE: warm planner closing, all-green-checks satisfaction, high-contrast CTA, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Checked list (all green)
2. CTA button
3. CTA headline
4. Social proof
5. Brand mark
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CHECKLIST_TOPIC` | sim | — | `"Coisas pra fazer antes de treinar depois dos 55"` |
| `LIST_TITLE` | sim | — | `"COMEÇO DE ROTINA"` |
| `COVER_HEADLINE` | sim | — | `"5 COISAS PRA FAZER ANTES DE TREINAR AOS 55+"` |
| `COVER_SUBHEADLINE` | sim | — | `"Antes de começar, checa se já fez essas 5."` |
| `TOTAL_SLIDES` | sim | `"7"` | `"6"` / `"7"` / `"9"` |
| `TOTAL_STEPS` | sim | `"5"` | total slides - 2 de moldura |
| `SLIDE_NUMBER` | sim | — | `"4"` |
| `STEP_NUMBER` | sim | — | `"3"` |
| `STEP_NUMBER_PADDED` | sim | — | `"03"` |
| `STEP_NUMBER_MINUS_1` | sim | — | `"2"` (para a sidebar) |
| `TASK_TITLE` | sim | — | `"Comece com creatina aprovada pela Anvisa"` |
| `TASK_DESCRIPTION` | sim | — | `"5g/dia, pode ser antes ou depois do treino. Escolha um pote com laudo de lote disponível."` |
| `TASK_ICON_CONCEPT` | sim | — | `"matte jar of creatine with scoop"` / `"heart rate monitor"` / `"water bottle"` |
| `CTA_HEADLINE` | sim | — | `"PRONTO PRA COMEÇAR?"` |
| `CTA_TEXT` | sim | `"COMEÇAR AGORA"` | `"COMEÇAR MEU POTE"` / `"SALVAR CHECKLIST"` |
| `SOCIAL_PROOF_LINE` | sim | — | `"+12 mil brasileiros 55+ já salvaram essa lista"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"pratico-didatico"` | `"pratico-didatico"` / `"acolhedor"` / `"direto"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"casual"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (save-worthy):**
```
Salva essa lista antes de começar a treinar depois dos 55.

5 coisas simples que ninguém conta — e que mudam tudo no primeiro mês.

👉 Deslize e marca cada uma
💾 Dica: salva pra voltar depois
```

**Primary Text — Variação B (didático autoridade):**
```
A gente atende muito paciente que começa a treinar depois dos 55 e se machuca em 30 dias.

Quase sempre é a mesma coisa: pulou uma dessas 5.

Deslize → corre pra checar.
```

**Primary Text — Variação C (direto e pragmático):**
```
5 itens. 1 minuto de leitura. Uma rotina sem susto.

Se você tem mais de 55 e quer treinar, esse checklist é ponto zero.

👆 Deslize e marca.
```

**Título do anúncio (headline):**
- A: `Checklist de começo aos 55+`
- B: `5 coisas antes de treinar`
- C: `Salve antes de começar`

## Variações A/B do Formato

1. **V1 — Cada slide com ilustração grande:** troca o line-art pequeno por ilustração editorial 400x400px ocupando 40% do slide. Mais lento de produzir, maior save rate — ótimo para nichos saturados (fitness, nutrição).
2. **V2 — Stickers de post-it digital:** cada tarefa vira um post-it amarelo/verde rotacionado 3-5°. Aesthetic planner millennial, mais informal. Bom para público 25-45 em produtividade/finanças.
3. **V3 — Checklist interativo em Story Reels:** cada slide vira um Story com sticker de "marcar" — o seguidor toca para marcar. Muda o canal mas multiplica interação por 3x.

## Compliance (BR)

- **CDC + Art. 37:** recomendações práticas ("faça check-up", "5g/dia") não podem ser apresentadas como prescrição médica. Usar "consulte seu médico" no fine print do slide 3 (creatina).
- **Meta Ads:** checklist não pode prometer resultado ("em 30 dias você vai X") — apenas ação ("faça X"). Meta bloqueia "before/after" implícito.
- **ANVISA (suplementos Douravita):** a tarefa sobre creatina pode dizer "5g/dia, aprovada pela Anvisa" (fato) mas não "cura sarcopenia" ou "previne queda". Restringir a benefício funcional ("força", "performance", "rotina").

## Export Specs

- Formato: PNG (preferido) ou JPG 90%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo aspect ratio, mesma textura de papel em todos os slides
- Nome do arquivo: `C76-{list-slug}-slide-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Checkbox vetorial limpo (Nano Banana às vezes distorce — substituir por vetor preciso)
- Barra de progresso horizontal do rodapé (vetor)
- Linhas pautadas de caderno em pós (mais controladas que em prompt)
- Logo real da marca
- QR code / short link no slide CTA
- Fine print legal ("consulte seu médico antes de iniciar")

## Erros Comuns

1. **Títulos não-imperativos:** "Importância do check-up" vira bolo. O formato exige verbo no imperativo: "Faça o check-up". Tarefa precisa ser executável em uma frase.
2. **Mais de 7 tarefas:** checklist com 9-10 itens mata a percepção de "posso fazer". Sweet spot: 5 tarefas. Se houver mais, quebrar em 2 carrosséis ("parte 1" / "parte 2").
3. **CTA final sem os checks verdes:** pular a satisfação visual de "lista toda marcada" no slide CTA desperdiça o efeito Zeigarnik. Taxa de clique cai ~30%.
