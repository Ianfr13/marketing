---
id: C77
template_version: 2.0
name: This or That / Choice Carousel
category: E-Commerce & DTC
subcategory: Interactive Carousel
industry: multi
ad_type: carousel
angles:
- engajamento
- comparacao
- interativo
- posicionamento
- diferenciacao
funnel_stages:
- tofu
- mofu
- bofu
audience_temp:
- cold
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- engajamento
- comment-bait
- posicionamento
- diferenciacao-concorrente
- quiz
avoid_for:
- flash-sale-puro
- premium-luxo-minimalista
- B2B-enterprise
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
    reason: Carousel nativo não existe em Stories — usar sticker de enquete
  - id: ig_reels_cover
    reason: Reels é vídeo — converter em vídeo-comparação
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
  BG_PRIMARY: '#F5EFE6'
  BG_SECONDARY: '#E5E7EB'
  BORDER: '#1A1A2E'
  TEXT_MUTED: '#4B5563'
  ACCENT: '#E94560'
  TEXT_MUTED_2: '#6B7280'
---

# This or That / Choice Carousel

Carrossel interativo onde cada slide apresenta duas opções lado a lado e o espectador escolhe mentalmente — "esta ou aquela?". Usado para posicionar marca contra concorrente/categoria velha, ensinar decisão correta, gerar comentários ("qual você escolheu?") e ancorar o produto como resposta inevitável. Funciona por engajamento ativo + ancoragem comparativa.

## Psicologia

- **Escolha forçada ativa:** o cérebro não consegue ignorar uma dicotomia visual lado-a-lado — aumenta tempo de tela no slide em 3-5x vs. slide informativo.
- **Comment bait natural:** "qual você escolheria?" é a pergunta mais replyada em carrossel no Meta. Comments disparam reach orgânico em algoritmo.
- **Ancoragem pela repetição:** 5 slides "isto ou aquilo" onde SEU produto é sempre "isto" → o cérebro codifica sua marca como lado preferido mesmo sem escolha racional.

## Visual DNA

**Paleta (uso exato):**
- Fundo lado esquerdo (opção A — preferida): creme quente (#F5EFE6) ou verde-confiança suave (#E7F5EA)
- Fundo lado direito (opção B — rejeitada): cinza frio (#E5E7EB) ou bege opaco (#D6CCC2)
- Divisor central: linha navy 4px (#1A1A2E) ou traço desenhado à mão
- Headings: navy profundo (#1A1A2E)
- Accent de escolha/CTA: verde #10B981 (vitória) ou coral #E94560 (decisão)
- Texto secundário: cinza grafite (#4B5563)

**Tipografia:**
- Título da pergunta topo: Montserrat Bold 36-44pt uppercase (pergunta curta)
- Label de opção ("OPÇÃO A" / "OPÇÃO B" ou "ISSO" / "OU AQUILO"): Inter Bold uppercase 22pt letter-spacing +3
- Descrição da opção: Inter Regular 20-22pt, max 3 linhas por lado
- Tick/marca vencedora (só na opção A): "✓ RESPOSTA" Inter Black 24pt em accent verde
- CTA: Montserrat Bold uppercase 24pt

**Iluminação/estilo visual:** flat design puro sem fotos de produto reais em slides de comparação. Ícones ou ilustrações line-art 4px stroke em ambos os lados, mesmo tamanho, para não enviesar visualmente (o viés vem do texto). Nos slides onde há produto real, lado esquerdo recebe luz quente natural; lado direito, luz fria sem vida.

**Fundo:** flat color dividido verticalmente 50/50 com leve 3% noise. Divisor central pode ser uma linha reta navy OU traço pincelado à mão (mais editorial/autêntico). Opcional: sombra projetada sutil que "inclina" o lado A para frente (peso visual 55%/45% sem quebrar simetria de leitura).

**Consistência entre slides:** header fixo "ESCOLHA 1" / "ESCOLHA 2" etc. centrado no topo, slide counter direita. Rodapé com ícones das duas opções em miniatura e um contador "você escolheu: [barrinha]/[barrinha]" — serve de progresso.

## Sequência de Slides

**Total: 7 slides (flexível 6-8).** Estrutura padrão This-or-That:

- **Slide 1 — Capa/Desafio:** headline "ESTA OU AQUELA?" + subtítulo "5 escolhas que mudam seu treino depois dos 55" + ícone de duas portas/setas.
- **Slide 2 — Escolha 1 (ex: pote confiável vs pote barato sem laudo):** lado A "CREATINA COM LAUDO" vs lado B "CREATINA SEM LAUDO" + micro-descrição em cada lado.
- **Slide 3 — Escolha 2 (ex: dose fixa vs loading pesado):** "5G/DIA SEGURO" vs "20G LOADING"
- **Slide 4 — Escolha 3 (ex: antes vs depois do treino):** "CONSISTÊNCIA DIÁRIA" vs "ÀS VEZES LEMBRA"
- **Slide 5 — Escolha 4 (ex: marca nacional Anvisa vs importada incerta):** "APROVADA ANVISA" vs "TRADUZIDA DO GRINGO"
- **Slide 6 — Escolha 5 (ex: água boa vs água pouca):** "35ML/KG DE ÁGUA" vs "SÓ QUANDO LEMBRA"
- **Slide 7 — CTA Final:** "A ESCOLHA CERTA EXISTE" + revelação do produto como resposta às 5 escolhas + CTA.

Em cada slide de escolha, o lado A (resposta "certa" alinhada com o produto) pode ser revelado mais explicitamente no slide 7 com um "✓ você escolheu certo 5 vezes".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de escolha (2-6):
1. Header superior (10% altura): "ESCOLHA {STEP_NUMBER} DE {TOTAL_STEPS}" centrado em Inter Bold uppercase navy, slide counter direita
2. Pergunta curta centralizada abaixo do header (8% altura): "QUAL É A SUA?" ou "O QUE VOCÊ ESCOLHE?" Montserrat Bold 36pt navy
3. Divisor central vertical (linha navy 4px ou traço pincelado) divide o slide em 50/50
4. Lado esquerdo (opção A — preferida, fundo creme #F5EFE6):
   - Label topo "ISSO" uppercase coral/verde Inter Bold 22pt
   - Ícone line-art 160x160px centrado
   - Título da opção Montserrat Bold 32pt (2 linhas max)
   - Mini-descrição Inter Regular 20pt (2-3 linhas)
5. Lado direito (opção B — rejeitada, fundo cinza #E5E7EB):
   - Label topo "OU AQUILO" uppercase cinza grafite Inter Bold 22pt
   - Ícone line-art 160x160px centrado em cinza menos saturado
   - Título da opção Montserrat Bold 32pt cinza escuro
   - Mini-descrição Inter Regular 20pt cinza
6. Rodapé (8% altura): mini-progresso "A|B|A|A|B" mostrando escolhas anteriores sugeridas em miniatura + "{BRAND_NAME}" canto

Slide capa (1): fundo dividido creme/cinza com headline gigante centralizada + ícone de portas ou setas ↔ + seta "deslize".
Slide CTA (final): fundo navy inteiro, headline "A ESCOLHA CERTA EXISTE" + imagem do produto + lista das 5 respostas corretas com ✓ verde + botão CTA verde.

**9:16 (vertical):** NÃO SUPORTADO — carousel nativo Meta apenas em Feed. Para Stories, usar sticker de poll ("ISSO ou AQUILO?") por story individual.

**16:9:** NÃO SUPORTADO. Wide horizontal distorce simetria de lado-a-lado.

## Prompt Template Nano Banana Pro

**Contexto geral para TODOS os slides:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Consistent 80px safe-zone, header "ESCOLHA X DE N" top-center, brand "{BRAND_NAME}" footer
- Style: editorial split-screen decision, clean flat design with subtle paper grain, correct spelling mandatory, no shadows behind text

### Slide 1 (Capa)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a This-or-That choice carousel about {CHOICE_TOPIC} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background split vertically 50/50: left half {BG_PRIMARY}, right half {BG_SECONDARY}, with 3% grain on both
- Central vertical divider: thick {BORDER} 4px line, slight hand-drawn imperfection
- Top-center label "{COVER_LABEL}" in Inter Bold uppercase 22pt navy letter-spacing +3
- Center headline "{COVER_HEADLINE}" Montserrat Bold uppercase 58pt navy, max 3 lines, center-aligned crossing the divider
- Subheadline below "{COVER_SUBHEADLINE}" Inter Regular 24pt graphite {TEXT_MUTED}, max 2 lines, center-aligned
- Two mirrored line-art icons 180x180px: left side "{ICON_LEFT}" in {ACCENT}, right side "{ICON_RIGHT}" in {TEXT_MUTED_2}
- Horizontal arrow ↔ 80px between icons center of frame, navy
- Bottom-center: small coral arrow "←" with caption "deslize e escolha" Inter Medium 18pt navy 70%
- Top-right corner: slide counter "1/{TOTAL_SLIDES}" Inter Medium navy 60%
- Bottom-left: "{BRAND_NAME}" brand mark Inter Regular 16pt navy 70%

STYLE: editorial decision-framework cover, split-screen balance, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Cover headline
2. Split background
3. Mirror icons
4. Subheadline
5. Swipe indicator
```

### Slide 2-N (Escolha)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for This-or-That carousel about {CHOICE_TOPIC} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background split vertically 50/50: left half warm cream #F5EFE6 (preferred side), right half cool gray #E5E7EB (rejected side), 3% grain
- Central divider: navy #1A1A2E 4px vertical line with slight hand-drawn imperfection
- Top header strip (10% height): "ESCOLHA {STEP_NUMBER} DE {TOTAL_STEPS}" Inter Bold uppercase 20pt navy letter-spacing +3 center, slide counter "{SLIDE_NUMBER}/{TOTAL_SLIDES}" right-side navy 60%
- Central question below header: "{CHOICE_QUESTION}" Montserrat Bold uppercase 36pt navy, max 2 lines, center-aligned

LEFT COLUMN (preferred — aligned with brand):
  - Top label "ISSO" in coral #E94560 Inter Bold uppercase 24pt letter-spacing +3
  - Center line-art icon "{OPTION_A_ICON}" 160x160px navy 4px stroke
  - Option title "{OPTION_A_TITLE}" Montserrat Bold 32pt navy, max 2 lines
  - Mini-description "{OPTION_A_DESC}" Inter Regular 20pt graphite #4B5563, max 3 lines

RIGHT COLUMN (rejected):
  - Top label "OU AQUILO" in gray #6B7280 Inter Bold uppercase 24pt letter-spacing +3
  - Center line-art icon "{OPTION_B_ICON}" 160x160px gray #6B7280 4px stroke, slightly lower contrast
  - Option title "{OPTION_B_TITLE}" Montserrat Bold 32pt dark gray #374151, max 2 lines
  - Mini-description "{OPTION_B_DESC}" Inter Regular 20pt gray #6B7280, max 3 lines

- Bottom footer (8% height): mini-progress showing previous choices as small A/B blocks "{PROGRESS_PATTERN}" in navy/gray, "{BRAND_NAME}" Inter Regular 14pt navy 60% bottom-left

STYLE: editorial split decision, clean flat contrast warm-vs-cool, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Central question
2. Split columns (A vs B)
3. Icons
4. Labels (ISSO / OU AQUILO)
5. Header + progress
```

### Slide Final (CTA)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for This-or-That carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: deep navy #1A1A2E with 3% grain and subtle radial gradient center
- Top-center label "✓ A RESPOSTA" in green #10B981 Inter Bold uppercase 24pt letter-spacing +3
- Main headline "{CTA_HEADLINE}" Montserrat Bold uppercase 52pt white, max 3 lines, center-aligned
- Center: product hero image "{PRODUCT_FINAL_VISUAL}" with studio lighting 45-degree top-left, soft shadow, occupying 35% of frame height
- Below product: vertical stack of 5 short answer lines, each with green ✓ and white text in Inter SemiBold 22pt ("{ANSWER_LINE_1}" through "{ANSWER_LINE_5}")
- Below answers: rectangular green #10B981 CTA button with white Montserrat Bold 24pt text "{CTA_TEXT}", 45% width, 8px rounded corners
- Below CTA: social proof "{SOCIAL_PROOF_LINE}" Inter SemiBold 20pt white 80%, max 2 lines
- Top-right: counter "{TOTAL_SLIDES}/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 16pt white 70%

STYLE: navy bookend of choice, product-as-answer reveal, high contrast CTA, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Product visual
2. CTA button
3. CTA headline
4. Answer list with green checks
5. Social proof
6. Brand mark
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CHOICE_TOPIC` | sim | — | `"5 escolhas de quem treina aos 55+"` |
| `COVER_LABEL` | sim | `"ESTA OU AQUELA?"` | `"ESTA OU AQUELA?"` |
| `COVER_HEADLINE` | sim | — | `"5 escolhas que mudam seu treino aos 55+"` |
| `COVER_SUBHEADLINE` | sim | — | `"Deslize e veja qual você vinha fazendo"` |
| `ICON_LEFT` | sim | — | `"jar with lab report icon"` |
| `ICON_RIGHT` | sim | — | `"generic jar with question mark"` |
| `TOTAL_SLIDES` | sim | `"7"` | `"6"` / `"7"` / `"8"` |
| `TOTAL_STEPS` | sim | `"5"` | total slides - 2 de moldura |
| `SLIDE_NUMBER` | sim | — | `"4"` |
| `STEP_NUMBER` | sim | — | `"3"` |
| `CHOICE_QUESTION` | sim | — | `"QUAL É A SUA?"` |
| `OPTION_A_TITLE` | sim | — | `"Creatina com laudo"` |
| `OPTION_A_DESC` | sim | — | `"Lote rastreável, pureza 99.9%, teste de laboratório independente."` |
| `OPTION_A_ICON` | sim | — | `"jar with certificate badge"` |
| `OPTION_B_TITLE` | sim | — | `"Creatina sem laudo"` |
| `OPTION_B_DESC` | sim | — | `"Preço bom, origem incerta, sem análise de pureza disponível."` |
| `OPTION_B_ICON` | sim | — | `"generic jar with question mark"` |
| `PROGRESS_PATTERN` | não | — | `"A|A|B|_|_"` (até o slide atual) |
| `PRODUCT_FINAL_VISUAL` | sim | — | `"matte-black Douravita creatine 300g jar on neutral navy surface"` |
| `CTA_HEADLINE` | sim | — | `"A ESCOLHA CERTA EXISTE"` |
| `CTA_TEXT` | sim | `"ESCOLHER AGORA"` | `"ESCOLHER MEU POTE"` / `"QUERO A CERTA"` |
| `ANSWER_LINE_1..5` | sim | — | `"Com laudo"` / `"5g/dia"` / `"Anvisa"` / `"Consistência"` / `"35ml/kg água"` |
| `SOCIAL_PROOF_LINE` | sim | — | `"+12 mil brasileiros 55+ escolheram certo"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"decisivo-didatico"` | `"decisivo-didatico"` / `"provocador"` / `"educativo"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"casual"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (comment bait):**
```
5 escolhas que todo mundo faz sem pensar. E talvez esteja fazendo errado.

Deslize e me diz nos comentários: quantas você acertou? 👇

A gente revela a resposta certa no slide 7.
```

**Primary Text — Variação B (posicionamento):**
```
A diferença entre treinar bem depois dos 55 e se machucar em 30 dias mora em 5 escolhas pequenas.

Quase ninguém ensina. A gente sim.

👉 Deslize e veja qual era a sua.
```

**Primary Text — Variação C (desafio direto):**
```
Aposto que você acertou 2. No máximo 3.

5 escolhas sobre creatina e rotina 55+ que quase ninguém acerta.

👆 Deslize e me conta.
```

**Título do anúncio (headline):**
- A: `5 escolhas que quase ninguém acerta`
- B: `Qual é a sua escolha?`
- C: `Isso ou aquilo — 55+`

## Variações A/B do Formato

1. **V1 — Fotografia Real das Duas Opções:** troca line-art por foto real de dois potes (o seu vs o genérico). Mais agressivo competitivo; usar só quando o contraste visual for honesto — jar premium vs genérico de supermercado.
2. **V2 — Escolha Emoji/Reaction:** versão mais jovem/casual com emojis gigantes em cada lado (✅ vs ❌, 😎 vs 😬). Funciona em público 18-35, perde autoridade 55+.
3. **V3 — Split Horizontal (topo/base):** em vez de 50/50 vertical, usar topo ("ANTES") e base ("DEPOIS"/"AGORA"). Vira mais próximo de before/after, mas mantém a lógica de escolha.

## Compliance (BR)

- **CDC + Art. 37:** comparação direta com concorrente nominado é permitida se verdadeira e verificável. Sem nominar marca específica, manter comparação em categoria ("creatina com laudo" vs "creatina sem laudo" é OK).
- **Meta Ads:** comparação não pode usar linguagem depreciativa ("o outro é lixo"). Manter neutro e factual ("com laudo" vs "sem laudo").
- **ANVISA (suplementos Douravita):** pode posicionar "aprovada pela Anvisa" como diferencial (fato). Não pode dizer que o outro é "perigoso" ou "prejudicial à saúde" sem prova.

## Export Specs

- Formato: PNG (preferido) ou JPG 90%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo aspect ratio, mesmo divisor central em todos os slides
- Nome do arquivo: `C77-{topic-slug}-slide-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Divisor central (vetor mais preciso que o prompt)
- Barra de progresso com escolhas anteriores (A|B|A|A) em vetor
- Logo real da marca
- QR code / short link no slide CTA
- Ajuste fino de contraste warm vs cool entre os dois lados (LUT unificado)
- Fine print legal ("fonte: laudo interno de lote X")

## Erros Comuns

1. **Lados visualmente enviesados demais:** se o lado B tiver ícone feio/roxo/pixelado, o espectador percebe a manipulação e desconfia. Manter ícones na MESMA qualidade, só a paleta muda (warm vs cool).
2. **Perguntas complexas demais:** "QUAL DIETA FAZ SENTIDO CONSIDERANDO SEU BIOTIPO?" não funciona. Pergunta de this-or-that precisa ser binária e de 3-5 palavras no máximo.
3. **Sem revelação no slide final:** se o slide 7 não conectar as 5 escolhas ao produto, o engajamento vira ruído. CTA precisa amarrar "você escolheu certo 5 vezes = nosso pote é o reflexo disso".
