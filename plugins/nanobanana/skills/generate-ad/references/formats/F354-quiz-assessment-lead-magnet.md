---
id: F354
template_version: 2.0
name: Quiz / Assessment Lead Magnet
category: EdTech, Courses & Coaching
subcategory: Lead Generation & Qualification
industry: multi
ad_type: static
angles:
- curiosidade
- auto-descoberta
- lead-gen
- baixa-friction
funnel_stages:
- tofu
- mofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- cold-audience
- qualificacao
- self-assessment
avoid_for:
- bofu-conversao-direta
- premium-luxo
- urgencia-pura
event_tags:
- new-year
- seasonal-reset
- launch-funnel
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
    supported: true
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
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 — pergunta + opções não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — checkboxes ficam embaralhados
  - id: fb_marketplace
    reason: Marketplace é retail — quiz soa fora de contexto
template_color_defaults:
  BG_PRIMARY: '#6366F1'
  BG_SECONDARY: '#8B5CF6'
  BG_SECONDARY_2: '#10B981'
  BG_SECONDARY_3: '#059669'
  BG_PRIMARY_2: '#FFFFFF'
  TEXT_PRIMARY: '#111827'
  TEXT_MUTED: '#F3F4F6'
  ACCENT: '#10B981'
  CTA_BG: '#000000'
  CTA_TEXT: '#FACC15'
---

# Quiz / Assessment Lead Magnet

Anúncio estático que simula uma pergunta-tela de quiz com 3-4 opções de resposta, prometendo resultado personalizado após completar. Usar para captar leads frios via curiosidade — o clique leva para um quiz real na landing page que qualifica e segmenta.

## Psicologia

- **Gatilho de auto-descoberta:** pergunta sobre o próprio prospect ("Qual seu maior desafio com energia aos 55?") ativa curiosidade narcisista — muito difícil ignorar.
- **Fricção invisível:** "responda 5 perguntas" parece menos compromisso que "cadastre seu e-mail", mas entrega o mesmo lead + dados de qualificação.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente suave púrpura-azul (#6366F1 → #8B5CF6) OU verde-azul (#10B981 → #059669)
- Card da pergunta: branco puro (#FFFFFF) com sombra leve
- Texto da pergunta: preto carvão (#111827)
- Opções (checkboxes/radios): cinza claro (#F3F4F6) com texto preto, opção "hover" em verde vivo (#10B981)
- CTA: preto (#000000) com texto branco ou amarelo destaque (#FACC15)
- Indicador de progresso: barra fina com "1 de 5"

**Tipografia:**
- Pergunta: Montserrat Bold 32-40pt, 2-3 linhas
- Opções: Inter Medium 18-22pt
- Label "QUIZ GRATUITO": Inter Bold uppercase 16pt com letter-spacing
- CTA: Montserrat Bold uppercase
- Indicador de progresso: Inter Medium 14pt

**Iluminação:** mockup de dispositivo (tablet/celular) mostrando o quiz é flat design — não fotorealista. Drop shadow sutil (20° blur 15px opacidade 15%) sob o card da pergunta.

**Fundo:** gradiente saturado + 3% noise. Opcional: pequenas formas geométricas flutuantes (bolinhas, triângulos) em baixa opacidade para energia visual.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 10%: label "QUIZ GRATUITO · 2 MIN" em branco uppercase + indicador "1 DE 5" à direita
2. Headline 15%: "DESCUBRA SEU PERFIL DE LONGEVIDADE"
3. Card central 50%: pergunta em bold + 3-4 opções com radio buttons (círculos vazios)
4. Uma das opções pré-selecionada (círculo verde preenchido) para dar exemplo
5. Micro-texto "Receba resultado personalizado no final"
6. CTA base 10%: "COMEÇAR O TESTE"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: avoid top 250px and bottom 250px
- Top 8%: Label QUIZ + progresso
- 8-25%: Headline centralizado
- 25-78%: Card da pergunta ocupando quase toda largura com opções stack vertical
- 78-90%: CTA full-width

**16:9 (wide — yt_masthead, Taboola):** SUPORTADO. Headline à esquerda, card da pergunta com opções à direita, CTA em faixa inferior. Ideal para campanhas de lead-gen em larga escala.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an engaging Quiz Lead Magnet ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal quiz simulation):
- Background: smooth gradient from {GRADIENT_COLOR_1} to {GRADIENT_COLOR_2} (ex: {BG_PRIMARY} to {BG_SECONDARY} purple-blue OR {BG_SECONDARY_2} to {BG_SECONDARY_3} green), with 3% film grain and subtle geometric floating shapes (small circles and triangles in 15% opacity white)
- Top 8% area: left side "QUIZ_LABEL" text "{QUIZ_LABEL}" (ex: "QUIZ GRATUITO · 2 MIN") in white Inter Bold uppercase with letter-spacing; right side progress indicator "{PROGRESS_LABEL}" (ex: "1 DE 5") in white
- Top 15-25%: headline "{HEADLINE}" in white Montserrat Bold uppercase, 2 lines max, centered
- Center 50-60% of image: a {BG_PRIMARY_2} rounded card with soft 20px drop shadow at 20 degrees 15% opacity, containing:
 - Question text "{QUESTION}" in {TEXT_PRIMARY} Montserrat Bold 32-40pt, 2-3 lines
 - {OPTION_COUNT} options stacked vertically below, each option is a {TEXT_MUTED} pill/rectangle 60px tall containing:
 - Radio circle on the left (28px, hollow for unselected, filled {ACCENT} for the "preselected" option)
    - Option text "{OPTION_TEXT}" in black Inter Medium 18-20pt
- Directly below the card: micro-text "{MICRO_COPY}" (ex: "Resultado personalizado no final") in white Inter Regular 14pt
- Bottom 10%: centered CTA button "{CTA_TEXT}" in {CTA_BG} with white bold text OR {CTA_TEXT} with black text, rectangular rounded corners

OPTIONS for the question:
- Option 1: "{OPTION_1}" (preselected — green filled radio)
- Option 2: "{OPTION_2}"
- Option 3: "{OPTION_3}"
- Option 4 (if OPTION_COUNT is 4): "{OPTION_4}"

STYLE:
- Playful tech-quiz feel, high engagement, low-friction
- All text elements solid flat colors, correct spelling mandatory
- Card has subtle soft shadow; everything else flat
- Scroll-stopping: question readable at Instagram thumbnail
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Question text
2. Headline
3. Options (at least 2 visible)
4. CTA
5. Quiz label + progress
6. Micro copy (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical quiz stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 8-14%: Quiz label + progress indicator
- 14-25%: Headline centered
- 25-80%: White card with question on top + options stacked vertically, full card width
- 80-92%: CTA full-width button

Everything else identical to base.
```

### Override 16:9 (yt_masthead, Taboola)

```
Replace COMPOSITION with horizontal wide layout:
- Left 40%: Headline stacked above CTA button
- Right 50%: White card with question + options
- Top 8% full-width: Quiz label + progress
- Bottom 8%: Micro copy + disclaimer line

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Quiz Longevidade Douravita"` |
| `PRODUCT_CATEGORY` | sim | `"lead-magnet"` | `"lead-magnet"` / `"assessment"` / `"funnel-quiz"` |
| `PRODUCT_STYLE` | sim | `"playful-tech"` | `"playful-tech"` / `"editorial"` / `"clinical"` |
| `QUIZ_LABEL` | sim | `"QUIZ GRATUITO · 2 MIN"` | `"TESTE RÁPIDO · 3 MIN"` |
| `PROGRESS_LABEL` | sim | `"1 DE 5"` | `"1 DE 7"` |
| `HEADLINE` | sim | — | `"DESCUBRA SEU PERFIL\nDE LONGEVIDADE"` |
| `QUESTION` | sim | — | `"Qual seu maior desafio com energia aos 55+?"` |
| `OPTION_COUNT` | sim | `"4"` | `"3"` / `"4"` |
| `OPTION_1` | sim | — | `"Acordar cansado"` |
| `OPTION_2` | sim | — | `"Perder força nas pernas"` |
| `OPTION_3` | sim | — | `"Sono ruim"` |
| `OPTION_4` | não | — | `"Todos acima"` |
| `MICRO_COPY` | não | `"Resultado personalizado no final"` | — |
| `GRADIENT_COLOR_1` | sim | `"#6366F1"` | `"#6366F1"` / `"#10B981"` |
| `GRADIENT_COLOR_2` | sim | `"#8B5CF6"` | `"#8B5CF6"` / `"#059669"` |
| `CTA_TEXT` | não | `"COMEÇAR O TESTE"` | `"FAZER O QUIZ"` |
| `TONE` | sim | `"playful-curious"` | `"playful-curious"` / `"analytical"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (curiosidade direta):**
```
2 minutos. 5 perguntas.

No final, um plano personalizado de longevidade baseado no SEU perfil depois dos 55.

Faça o teste. É de graça.
```

**Primary Text — Variação B (auto-descoberta):**
```
A maioria das pessoas 55+ não sabe QUAL é o seu maior gargalo de energia.

Esse quiz descobre em 2 minutos.
E sugere exatamente o que fazer primeiro.

Link na bio.
```

**Primary Text — Variação C (direta lead-gen):**
```
Quiz gratuito: descubra seu perfil de longevidade.
5 perguntas. Resultado no final.
Sem spam, sem telefonema.
```

**Título do anúncio (headline):**
- A: `Qual seu perfil de longevidade?`
- B: `Teste gratuito · 2 minutos`
- C: `Descubra em 5 perguntas`

## Variações A/B do Formato

1. **V1 — Gradiente Verde Saúde:** substitua púrpura-azul por verde-menta (#10B981 → #059669). Performa melhor para nicho saúde/bem-estar; púrpura melhor para tech/educação.
2. **V2 — Pergunta Única GIGANTE:** remova o card branco; pergunta em texto branco ocupando 60% da altura sobre o gradiente + opções simples abaixo. Mais impacto, menos polido.
3. **V3 — Formato Swipe (Stories):** para 9:16, adicione visual de "arraste pra cima" com seta animada implícita. Taxa de completion do quiz sobe 20-30%.

## Compliance (BR)

- **LGPD:** se o quiz captura e-mail/telefone, obrigatório consentimento explícito e política de privacidade linkada antes do envio. Incluir menção "seu dado é protegido" na landing.
- **CDC Art. 37:** se "resultado personalizado" não é realmente personalizado (só redireciona pra mesma oferta), vira propaganda enganosa. O quiz precisa gerar output de fato diferenciado por resposta.
- **Meta Ads:** política aceita quizzes como lead magnet; problemas surgem quando a pergunta implica condição médica ("você tem diabetes?") — evitar linguagem diagnóstica direta.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F354-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Cursor/mouse hover em opção (gera estranho)
- QR code
- Logo da marca em miniatura
- URL do quiz
- Seta/ícone dentro do CTA
- Ícones personalizados por opção

## Erros Comuns

1. **Pergunta genérica demais:** "como você se sente?" não engaja. A pergunta precisa ser ESPECÍFICA e ressoar com o avatar ("Qual seu maior gargalo de energia aos 55+?").
2. **4+ opções visíveis:** mais de 4 opções vira poluição e reduz taxa de clique. Máximo 4, ideal 3.
3. **Promessa de resultado vago:** "descubra seu perfil" sem dizer "perfil do quê" perde gatilho. Seja específico ("perfil de longevidade", "perfil de sono", "perfil metabólico").
