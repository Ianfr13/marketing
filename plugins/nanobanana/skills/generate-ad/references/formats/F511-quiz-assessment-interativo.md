---
id: F511
template_version: 2.0
name: Quiz / Assessment Interativo
category: Lead Generation & Interactive
subcategory: Qualification & Self-Diagnosis
industry: multi
ad_type: static
angles:
- curiosidade
- auto-descoberta
- personalizacao
- qualificacao
- gamificacao
funnel_stages:
- tofu
- mofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- email-capture
- audience-segmentation
- low-cpl
- retargeting-seed
avoid_for:
- bofu-transacional-direto
- b2b-enterprise
- audiencia-premium-impaciente
event_tags:
- lead-gen-sprint
- launch
- product-market-fit-research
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native feed — quiz pode soar como clickbait editorial
  - id: taboola_midarticle
    reason: Native — reprovado como padrão enganoso
  - id: yt_masthead
    reason: Formato 16:9 perde a estética de interface mobile
  - id: gdn_leaderboard
    reason: 728x90 insuficiente para mockup de quiz
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para opções A/B/C/D
  - id: fb_right_column
    reason: Low-res desktop compromete detalhe da UI simulada
template_color_defaults:
  BG_PRIMARY: '#6D28D9'
  BG_SECONDARY: '#3B82F6'
  ACCENT: '#22C55E'
  ACCENT_2: '#FFFFFF'
  TEXT_PRIMARY: '#1F2937'
  CTA_BG: '#FACC15'
  CTA_TEXT: '#FFFFFF'
---

# Quiz / Assessment Interativo

Anúncio estático que simula a interface de um quiz de descoberta/diagnóstico — pergunta dominante + opções A/B/C/D em cards tocáveis + barra de progresso + CTA "começar agora". Usar para lead-gen de baixo CPL, segmentação de audiência e criação de seed para retargeting personalizado.

## Psicologia

- **Curiosidade auto-dirigida (effet Zeigarnik):** pergunta aberta sobre o próprio usuário cria tensão cognitiva que só a resposta resolve — alta compulsão de clicar.
- **Baixo compromisso percebido:** "responder 3 perguntas" parece trivial e reversível — friction real é mínima, mas gera e-mail qualificado ao final.

## Visual DNA

**Paleta (uso exato):**
- Fundo: degradê suave roxo→azul #6D28D9 → #3B82F6 ou solid teal #0E9F6E
- Cards de resposta: branco #FFFFFF com sombra suave
- Barra de progresso: verde #22C55E (progresso positivo)
- Texto da pergunta: branco #FFFFFF sobre fundo colorido
- Texto dos cards: cinza-escuro #1F2937
- CTA: amarelo energia #FACC15 com texto preto #000000

**Tipografia:**
- Pergunta: sans-serif bold rounded (Nunito Bold, Poppins SemiBold), 28-36pt
- Opções: Inter Medium
- Micro-copy (progresso, contador): Inter Regular
- CTA: Inter Bold caixa alta

**Iluminação/mockup:** estética de UI plana — sem sombras fotográficas, apenas drop shadow sutil nos cards (4px blur, 12% opacidade). Moldura de celular opcional em 9:16.

**Fundo:** gradiente solid sem textura ou gradient com "ruído digital" 2%. Visual cleanly mobile-first.

**Saturação:** alta saturação nas cores primárias de interface. Cards brancos puros para máximo contraste.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Barra de progresso top (ex: "Pergunta 1 de 3" + barra 33%)
2. Pergunta dominante centralizada-top (40% da altura) — 1-2 linhas
3. 3-4 cards de resposta empilhados verticalmente (ou 2x2 grid) no centro-base
4. Cada card: emoji/ícone à esquerda + texto da opção + checkmark outline à direita
5. CTA "COMEÇAR AGORA" fixo na base (aparece como botão amarelo flutuante)
6. Logo pequeno no canto superior direito

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Opcional: moldura de iPhone/Android enquadrando a interface (reforça "é um quiz real")
- Top 8-18%: logo + barra de progresso
- 18-45%: pergunta dominante em 2-3 linhas caixa baixa
- 45-85%: 4 cards de resposta empilhados full-width
- 85-92%: CTA amarelo full-width "COMEÇAR AGORA"
- 92-100%: micro-copy ("Leva 30 segundos • grátis")

**16:9:** NÃO SUPORTADO. A estética mobile-quiz perde identidade em wide. Para 16:9, redirecionar a F512 (Calculator / ROI Tool) que tem ergonomia horizontal natural.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a mobile-first interactive quiz UI mockup static ad in {ASPECT_RATIO} aspect ratio for the quiz titled "{QUIZ_TITLE}".

COMPOSITION (horizontal layout):
- Background: smooth gradient from {BG_PRIMARY} at top to {BG_SECONDARY} at bottom, subtle 2% digital noise texture
- Top (5-12%): thin horizontal progress bar in vibrant {ACCENT} filled to {PROGRESS_PERCENT} percent over white track, with small label "{PROGRESS_LABEL}" in white semibold above
- Upper-middle (15-40%): dominant question text "{QUESTION}" in white bold rounded sans-serif (Nunito Bold style), 1 to 2 lines, centered
- Middle (40-80%): stack of {NUM_OPTIONS} answer cards, each a {ACCENT_2} rectangle with soft drop shadow (4px blur, 12% opacity), rounded corners 16px, containing:
  - Left: small emoji or flat icon representing the option
 - Center-left: option text in {TEXT_PRIMARY} medium weight
  - Right: thin circular outline checkmark indicator in light gray
- Bottom (85-95%): floating rectangular CTA button {CTA_BG} with black bold uppercase text "{CTA_TEXT}"
- Top-right corner: small brand logo or wordmark
- Bottom micro-copy: "{MICROCOPY_BOTTOM}" in white regular small text (e.g. "Leva 30 segundos / gratis")

STYLE:
- Modern mobile app UI aesthetic, flat design, clean scannable hierarchy
- No photographic lighting — pure digital interface mockup
- All text is solid flat colors with correct spelling mandatory
- Cards have subtle drop shadow only, no 3D depth
- Feels like a real quiz app a user would tap on their phone
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Question text
2. Answer cards
3. CTA button
4. Progress bar
5. Brand logo
6. Bottom micro-copy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout, optionally framed by a subtle iPhone-style rounded rectangle device frame:
- Safe zones: avoid top 250px and bottom 250px
- Top (8-18%): brand logo small + thin green progress bar with label "{PROGRESS_LABEL}"
- Middle-upper (18-45%): dominant question "{QUESTION}" centered in 2 to 3 lines, white bold rounded sans-serif
- Middle (45-85%): 4 answer cards stacked full-width, same white card style with emoji + option text + circular checkmark
- Lower (85-92%): full-width yellow CTA button with black bold uppercase text "{CTA_TEXT}"
- Bottom (92-100%): micro-copy "{MICROCOPY_BOTTOM}" in white regular

Everything else (palette, card style, typography rules, noise level) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `QUIZ_TITLE` | sim | — | `"Descubra seu perfil de longevidade"` |
| `QUESTION` | sim | — | `"Qual e o seu maior desafio aos 55+?"` |
| `NUM_OPTIONS` | sim | `4` | `3` / `4` (max) |
| `OPTION_1` | sim | — | `"Energia para o dia"` |
| `OPTION_2` | sim | — | `"Massa muscular"` |
| `OPTION_3` | sim | — | `"Sono e humor"` |
| `OPTION_4` | não | — | `"Imunidade"` |
| `PROGRESS_PERCENT` | sim | `33` | `33` / `50` / `66` |
| `PROGRESS_LABEL` | sim | `"Pergunta 1 de 3"` | `"Pergunta 1 de 3"` |
| `CTA_TEXT` | sim | `"COMECAR AGORA"` | `"DESCOBRIR MEU PERFIL"` |
| `MICROCOPY_BOTTOM` | sim | `"Leva 30 segundos / gratis"` | `"Sem cadastro no inicio"` |
| `TONE` | sim | `"friendly-curious"` | `"friendly-curious"` / `"playful"` / `"serious-diagnostic"` |
| `PRODUCT_CATEGORY` | sim | `"interactive-quiz"` | `"interactive-quiz"` / `"self-diagnosis"` |
| `PRODUCT_STYLE` | sim | `"flat-mobile-ui"` | `"flat-mobile-ui"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `PALETTE_VARIANT` | não | `"purple-blue"` | `"purple-blue"` / `"teal"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (curiosidade):**
```
3 perguntas. 30 segundos. Seu perfil personalizado de longevidade.

A gente mapeou 8 perfis diferentes de brasileiros 55+ — do "perpétuo cansado" ao "maratonista tardio". Qual é o seu?

Descobre no link. E a gente recomenda os 2 suplementos certos para você (sem achismo).
```

**Primary Text — Variação B (prova + personalização):**
```
Mais de 47 mil brasileiros já descobriram seu perfil.

O quiz foi construído com base em 3 marcadores: energia, massa magra, qualidade do sono. Em 30 segundos você sabe qual suplemento faz diferença real — e qual é marketing.
```

**Primary Text — Variação C (direta):**
```
Creatina é pra todo mundo? Não.

Faz o quiz (30 segundos, grátis) e descobre se é isso mesmo que seu corpo tá pedindo aos 55+.
```

**Título do anúncio (headline):**
- A: `Descubra seu perfil em 30s`
- B: `Qual suplemento é pra você?`
- C: `Quiz: Perfil de Longevidade`

## Variações A/B do Formato

1. **V1 — Paleta Teal Sólida:** troca degradê roxo→azul por solid teal #0E9F6E. Tom mais "médico/serio". Performa melhor em audiência 55+ conservadora.
2. **V2 — Grid 2x2 de Opções:** em vez de cards empilhados, usar 2x2 grid com ícones grandes. Mais lúdico, melhor em audiência jovem. Funciona melhor em 1:1.
3. **V3 — Com Moldura de Celular:** adicionar mockup de iPhone com notch visível. Reforça autenticidade de "quiz real". Usar em cold audience que precisa mais credibilidade.

## Compliance (BR)

- **Meta Ads — Anti-clickbait:** ad é reprovado se a promessa do quiz ("descubra seu perfil") não se cumpre na landing real. Landing deve ter o quiz funcional, nunca direct-to-sales.
- **LGPD + coleta de e-mail:** opt-in claro + política de privacidade linkada antes do submit final. Quiz de saúde gera dado sensível — consentimento explícito obrigatório.
- **ANVISA — Suplementos:** se o resultado do quiz recomenda produto de saúde (suplemento), NÃO prometer diagnóstico ou cura. Usar "sugestão de suplementação" e deixar claro "consulte seu médico".

## Export Specs

- Formato: PNG (preservar tipografia e bordas de card nítidas) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F511-{quiz-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay (Figma/Canva):
- Seta/ícone dentro do CTA
- Dedo/cursor apontando para card (afordância)
- Logo da marca em miniatura no rodapé
- Fine print ("*resultado é sugestão, não diagnóstico médico")
- URL curto do quiz
- Selos (LGPD-compliant, SSL)

## Erros Comuns

1. **Pergunta abstrata:** "Qual sua relação com o bem-estar?" performa 60% pior que "Qual seu maior desafio agora?". Pergunta precisa ser concreta e pessoal.
2. **Mais de 4 opções:** quiz com 5+ opções no card visual perde cognição — reduzir para 3-4.
3. **CTA não-coerente:** se o ad fala em "quiz" mas o CTA diz "Comprar agora", o usuário se sente enganado. CTA deve ser "Descobrir", "Começar", "Responder" — consistente com a promessa.
