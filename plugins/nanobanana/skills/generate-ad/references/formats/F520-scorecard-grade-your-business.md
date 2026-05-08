---
id: F520
template_version: 2.0
name: Scorecard / Grade Your Business
category: Lead Generation
subcategory: Interactive Assessment
industry: multi
ad_type: static
angles:
- curiosity
- self-assessment
- gamification
- lead-gen
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- engajamento
- qualificacao-lead
- diagnostico-gratis
avoid_for:
- premium-luxo
- bofu-direto
- retargeting-quente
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
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — formato de quiz interativo parece lead-gen agressivo
  - id: taboola_midarticle
    reason: Native — scorecard chama ação, viola editorial
  - id: yt_masthead
    reason: Formato 16:9 — hierarquia de nota não escala em wide
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para scorecard + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — texto ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res — nota visual perde impacto
template_color_defaults:
  BG_PRIMARY: '#1A1A2E'
  BG_SECONDARY: '#16213E'
  BG_PRIMARY_2: '#22C55E'
  BG_SECONDARY_2: '#FACC15'
  BG_SECONDARY_3: '#E94560'
  BORDER: '#22C55E'
  BORDER_2: '#E94560'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
---

# Scorecard / Grade Your Business

Anúncio estático que simula uma avaliação/nota (A, B, C, D, F ou 0-100) aplicada ao negócio, rotina ou estilo de vida do prospect. Usar para lead-gen em topo de funil quando a promessa é um diagnóstico gratuito que qualifica leads quentes.

## Psicologia

- **Auto-avaliação competitiva:** todo gestor/pessoa quer saber a própria nota — efeito Barnum + comparação social forçam o clique.
- **Loop de curiosidade:** a nota é mostrada em branco ("Sua nota: ___") — o cérebro precisa fechar o loop e clica para descobrir.

## Visual DNA

**Paleta (uso exato):**
- Fundo primário: azul-marinho profundo (#1A1A2E)
- Fundo secundário: azul-ardósia (#16213E)
- Destaque/CTA: vermelho-coral (#E94560)
- Campo de nota: branco puro (#FFFFFF) sobre cartão cinza-claro (#F8F9FA)
- Letra-nota grande: verde-escolar (#22C55E) para A/B, amarelo (#FACC15) para C, vermelho (#E94560) para D/F

**Tipografia:**
- Letra-nota gigante: Archivo Black ou Inter Black, 400-500pt (maior elemento)
- Headline: Montserrat Bold caixa alta, 42pt
- Critérios listados: Inter SemiBold, 22pt
- CTA: Montserrat Bold, 24pt

**Iluminação:** flat-design sem fotografia pesada. Cartão de nota com drop shadow ângulo 90°, blur 24px, preto 15% opacidade — emula papel de boletim sobre fundo escuro.

**Fundo:** gradiente sutil #1A1A2E → #16213E com 3% de noise. Pattern opcional de linhas diagonais #FFFFFF 4% de opacidade, 45°.

**Ícones:** checkmark (#22C55E) e X (#E94560) para critérios avaliados, outline 2px, estilo clean.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline topo-centro: "SEU NEGÓCIO É NOTA A?" (branco, caixa alta)
2. Cartão de boletim (70% largura, centro): fundo branco, borda arredondada 16px
3. Dentro do cartão: letra-nota GIGANTE à esquerda (ex: "C+") ocupando 45% da altura do cartão
4. À direita da nota: 4 critérios em linha com checkmark/X
5. Subheadline abaixo do cartão: "Descubra em 60 segundos"
6. CTA retangular coral na base: "FAZER MINHA AVALIAÇÃO"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: Headline em 2 linhas
- 15-55%: Cartão de boletim centralizado, nota vertical (acima) + critérios (abaixo)
- 55-75%: Subheadline + ícone de cronômetro
- 75-90%: CTA full-width coral
- 90-100%: scarcity/lead-magnet tag (fora da safe zone)

**16:9:** NÃO SUPORTADO. Hierarquia vertical da nota quebra em wide. Usar F522 (Diagnostic) para placements horizontais.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a lead-generation Scorecard ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} / {ASSESSMENT_TOPIC}.

COMPOSITION (horizontal layout):
- Background: deep navy gradient from {BG_PRIMARY} to {BG_SECONDARY} with subtle 3% noise texture and faint diagonal line pattern at 4% white opacity
- Top-center (10-25%): headline "{HEADLINE}" in white uppercase Montserrat Bold, max 2 lines
- Center (30-80%): white report-card style panel with 16px rounded corners, subtle drop shadow (90 degrees angle, 24px blur, 15% opacity), occupying 70% of width
- Inside panel-left: massive letter grade "{GRADE_LETTER}" (for example "C+") in {BG_PRIMARY_2} green if good, {BG_SECONDARY_2} yellow if medium, {BG_SECONDARY_3} red if poor, Archivo Black typography, 500pt, occupying 45% of card height
- Inside panel-right: 4 evaluation criteria listed vertically, each with 2px outline checkmark {BORDER} or X {BORDER_2} icon and {CRITERIA_LABEL} text in Inter SemiBold 22pt dark gray
- Below card: subheadline "{SUBHEADLINE}" in white Inter Medium 24pt
- Bottom 10%: solid rectangular CTA button in {CTA_BG}, white bold text "{CTA_TEXT}"

STYLE:
- Flat design mixed with subtle card depth, scorecard/report card aesthetic
- All text uses solid flat colors with correct spelling mandatory
- Professional but approachable, suggesting a free useful diagnostic
- Scroll-stopping: grade letter must be legible at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Grade letter and card
2. Headline
3. Criteria list
4. CTA
5. Subheadline

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): headline "{HEADLINE}" centered, white bold uppercase, 2 lines
- Middle-upper (25-55%): white report card centered, grade letter "{GRADE_LETTER}" at top of card occupying 40% of card, criteria listed below
- Middle-lower (60-75%): subheadline in white with stopwatch icon
- Lower (75-90%): full-width CTA button, coral red with white bold text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita Longevidade"` |
| `ASSESSMENT_TOPIC` | sim | — | `"rotina de suplementação"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"clean"` | `"clean"` / `"corporate"` / `"playful"` |
| `HEADLINE` | sim | — | `"SUA ROTINA É NOTA A?"` |
| `SUBHEADLINE` | sim | — | `"Descubra em 60 segundos"` |
| `GRADE_LETTER` | sim | `"C+"` | `"A"` / `"B"` / `"C+"` / `"D"` / `"F"` |
| `CRITERIA_LABEL` | sim | — | `"Proteína · Sono · Creatina · Hidratação"` |
| `TONE` | sim | `"diagnostic"` | `"diagnostic"` / `"playful"` / `"serious"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"FAZER MINHA AVALIAÇÃO"` | `"DESCOBRIR MINHA NOTA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (curiosidade):**
```
Sua rotina de suplementação é nota A, B ou C?

Em 60 segundos você descobre onde está perdendo saúde depois dos 55.

✅ 8 perguntas rápidas
✅ Diagnóstico personalizado
✅ Sem cadastro chato

Clica e responde. Pode surpreender.
```

**Primary Text — Variação B (prova social):**
```
+14 mil brasileiros já descobriram a nota da própria rotina.

A média? C+. Quase ninguém passa de B.

Faz o seu em menos de 1 minuto — e recebe o plano para virar A.
```

**Primary Text — Variação C (direto):**
```
Teste grátis. 60 segundos. Descobre se você está fazendo a suplementação certa.

Ou continua no chute.
```

**Título do anúncio (headline):**
- A: `Sua rotina é nota A?`
- B: `Avaliação grátis — 60s`
- C: `Descubra sua nota`

## Variações A/B do Formato

1. **V1 — Nota Numérica:** substitua letra por número 0-100 (ex: "72/100"). Percepção mais "quantitativa/profissional". Usa-se em nichos finance/B2B.
2. **V2 — Fundo Claro:** inverte paleta — fundo #F8F9FA, cartão navy escuro, letra-nota em coral. Mais "quiz moderno", menos "boletim escolar".
3. **V3 — Progress Ring:** substitui letra por gauge circular preenchido (estilo Apple Watch rings). Percentual no centro. Funciona melhor para health/fitness.

## Compliance (BR)

- **CDC + Art. 37:** a "nota" não pode induzir diagnóstico médico real — incluir disclaimer "Avaliação educativa, não substitui orientação profissional" no pós-processamento.
- **Meta Ads:** quizzes com promessas absolutas ("Descubra se você tem deficiência") são reprovados. Usar linguagem de estimativa ("descubra onde melhorar").
- **Produto saúde (Douravita):** ANVISA RDC 243/2018 — suplemento não pode prometer diagnosticar/tratar doença. Manter tom educacional.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F520-{produto-slug}-{grade}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicionar em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- QR code para landing do quiz
- Logo Douravita em miniatura no rodapé
- Disclaimer legal "Avaliação educativa"
- URL / short link
- Selos ANVISA/ABNT se aplicável

## Erros Comuns

1. **Nota "A" como default:** dá sensação de parabenização falsa, reduz curiosidade. Use nota média ("C+") para criar gap de auto-imagem.
2. **Critérios genéricos:** "qualidade, preço, serviço" não conecta. Usar critérios específicos do nicho (creatina, sono, etc) dispara reconhecimento.
3. **CTA "Saiba mais":** formato é lead-gen, CTA precisa ser de ação ("Fazer minha avaliação", "Descobrir minha nota").
