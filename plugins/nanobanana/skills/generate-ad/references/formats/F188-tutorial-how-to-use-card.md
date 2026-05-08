---
id: F188
template_version: 2.0
name: Tutorial / How-to-Use Card
category: App, Mobile & Games
subcategory: Onboarding & Education
industry: multi
ad_type: static
angles:
- educacao
- reducao-friccao
- clareza
- demonstracao
funnel_stages:
- tofu
- mofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- ativacao
- app-install
- onboarding
- produto-complexo
avoid_for:
- hot-audience
- bofu-direto
- impulse-buy
event_tags:
- launch
- feature-release
- onboarding-campaign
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
  - id: taboola_feed_square
    name: Taboola Native Square
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: taboola_midarticle
    reason: Native — steps numerados dentro da imagem parecem CTA forçado
  - id: yt_masthead
    reason: 16:9 — 3 passos verticais não escalam
  - id: gdn_leaderboard
    reason: 728x90 — tipografia de steps ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para explicar processo
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop — steps ficam borrados
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  TEXT_PRIMARY: '#111827'
  BORDER: '#FFFFFF'
  BORDER_2: '#E5E7EB'
  TEXT_PRIMARY_2: '#6B7280'
  CTA_TEXT: '#FFFFFF'
---

# Tutorial / How-to-Use Card

Anúncio estático que reduz a fricção de adoção mostrando em 3 passos numerados como usar o produto/app. Usar para produtos com percepção de "complicado demais", features novas, ou público frio que precisa de clareza antes de instalar/comprar.

## Psicologia

- **Redução de fricção cognitiva:** passos numerados visíveis dizem "isso é simples" antes mesmo de ler; ativa viés de esforço mínimo percebido.
- **Clareza como prova:** se a marca consegue explicar o uso em 3 passos de ícones, o cérebro conclui "produto bem desenhado" (prova de usabilidade).

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white limpo (#F8F9FA) ou azul muito claro (#EEF2FF)
- Step containers: branco puro (#FFFFFF) com borda sutil (#E5E7EB)
- Números dos steps: círculos sólidos em cor primária da marca (default #1A1A2E)
- Ícones: azul marinho (#1A1A2E) ou cor primária, sempre sólidos flat
- Texto principal: #111827 (quase preto)
- CTA: accent color contrastante (#E94560 ou cor da marca)

**Tipografia:**
- Headline superior: Montserrat Bold 36-44pt
- Número de step: Montserrat Black 48-60pt (dentro de círculo)
- Step title: Inter SemiBold 22-26pt
- Step description: Inter Regular 16-18pt
- CTA: Montserrat Bold 22pt caixa alta

**Iluminação:** plano, flat, sem drop shadow pesado. Steps têm sombra suave: ângulo 90°, blur 16px, preto 8% opacidade — apenas para separar do fundo.

**Fundo:** solid color flat ou gradiente muito sutil (<5% variação). Zero noise. Iconografia vetorial, nunca raster.

**Saturação:** baixa no fundo, alta no CTA e nos números dos círculos para guiar olho.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Headline top-center (1-2 linhas, max 7 palavras)
2. 3 step cards empilhados verticalmente, cada um ocupando ~25% da altura
3. Cada card: círculo numerado à esquerda (1, 2, 3), ícone ilustrativo no centro, título + descrição curta à direita
4. CTA retangular ou pill na base (full-width menos padding)
5. Mockup do app à direita em 4:5 (pequeno, se sobrar espaço)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px e bottom 250px
- Top 10-18%: Headline
- 18-35%: Step 1 (número grande + ícone + título)
- 35-55%: Step 2
- 55-75%: Step 3
- 75-88%: CTA pill
- 88-100%: Logo/URL (crop-safe)

**16:9:** NÃO SUPORTADO. 3 steps verticais quebram em wide. Usar F192 (step-by-step horizontal) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean Tutorial How-to-Use Card ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION:
- Background: {BG_PRIMARY} flat, zero noise, minimalist
- Top-center (10-18%): headline "{HEADLINE}" in {TEXT_PRIMARY} bold sans-serif, max 2 lines, centered
- Three step cards stacked vertically with 24px gap between them, each card 100% width of safe area, {BORDER} fill with subtle 1px border {BORDER_2} and soft drop shadow 90 degrees 8% opacity 16px blur
 - Card 1: left-side solid circle in {BRAND_COLOR} with bold white "1", center flat vector icon representing "{STEP_1_ICON}", right side step title "{STEP_1_TITLE}" in SemiBold dark navy + one-line description "{STEP_1_DESC}" in regular {TEXT_PRIMARY_2}
  - Card 2: same structure with "2", icon "{STEP_2_ICON}", title "{STEP_2_TITLE}", desc "{STEP_2_DESC}"
  - Card 3: same structure with "3", icon "{STEP_3_ICON}", title "{STEP_3_TITLE}", desc "{STEP_3_DESC}"
- Bottom: rectangular CTA button in {ACCENT_COLOR} solid fill with white bold uppercase text "{CTA_TEXT}", full width minus 48px padding

STYLE:
- Clean flat minimalist UI design, app-store-feature aesthetic
- Iconography is vector flat, single color, stroke weight consistent at 2-3px
- All text elements use solid flat colors with correct spelling mandatory
- Zero photography, zero texture, zero gradient — pure flat design
- Friendly professional, reduces perceived complexity
- Mobile-first, readable at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Three step cards
2. Headline
3. CTA button
4. Card icons
5. Card descriptions

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack spread more aggressively across height:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-18%): headline centered
- 18-35%: Step 1 card, enlarged icon and number
- 35-55%: Step 2 card
- 55-75%: Step 3 card
- Bottom-safe (75-88%): pill CTA centered
- Below safe (88-100%): small logo or URL (crop-safe)

Everything else (style, palette, iconography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"App Douravita Lembrete"` |
| `HEADLINE` | sim | — | `"Comece em 3 passos simples"` |
| `STEP_1_ICON` | sim | — | `"download arrow into phone"` |
| `STEP_1_TITLE` | sim | — | `"Baixe o app"` |
| `STEP_1_DESC` | sim | — | `"Grátis na App Store e Google Play"` |
| `STEP_2_ICON` | sim | — | `"user profile with checkmark"` |
| `STEP_2_TITLE` | sim | — | `"Crie seu perfil"` |
| `STEP_2_DESC` | sim | — | `"Leva menos de 2 minutos"` |
| `STEP_3_ICON` | sim | — | `"bell with notification dot"` |
| `STEP_3_TITLE` | sim | — | `"Receba os lembretes"` |
| `STEP_3_DESC` | sim | — | `"Tome seu suplemento na hora certa"` |
| `BRAND_COLOR` | sim | `"#1A1A2E"` | `"#1A1A2E"` / hex da marca |
| `ACCENT_COLOR` | sim | `"#E94560"` | hex do CTA |
| `CTA_TEXT` | não | `"BAIXAR AGORA"` | `"COMEÇAR GRÁTIS"` |
| `TONE` | sim | `"friendly-professional"` | `"playful"` / `"professional"` |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"playful"` |
| `PRODUCT_CATEGORY` | sim | `"app"` | `"app"` / `"saas"` / `"health-supplement"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (simplicidade):**
```
Tomar creatina no horário certo é o que faz diferença. 💪

O app Douravita te lembra em 3 passos:
1️⃣ Baixa o app (grátis)
2️⃣ Cadastra seus suplementos
3️⃣ Recebe o lembrete

Pronto. Nunca mais esquece.
```

**Primary Text — Variação B (benefício direto):**
```
80% das pessoas param de tomar suplemento por esquecimento.

Resolve isso em 2 minutos com o app Douravita Lembrete.

Grátis, sem anúncio, sem cadastro invasivo.
```

**Primary Text — Variação C (descontraída):**
```
"Ah, esqueci de tomar a creatina hoje."

A gente criou um app pra você nunca mais falar essa frase.

3 passos. 2 minutos. Grátis.
```

**Título do anúncio (headline):**
- A: `Seu Lembrete em 3 Passos`
- B: `Nunca Mais Esqueça o Suplemento`
- C: `App Grátis — Baixe Agora`

## Variações A/B do Formato

1. **V1 — Horizontal 3 colunas:** em vez de stack vertical, 3 cards lado-a-lado (apenas em 1:1). Hierarquia mais "tour de feature". Usar para público desktop/tablet preview.
2. **V2 — Com Mockup Device:** steps à esquerda, mockup de celular à direita mostrando a tela correspondente ao passo 2. Aumenta conversão em 15-20% para apps (NN/g research). Requer asset de mockup pronto.
3. **V3 — Estilo Lista Checklist:** remove círculos numerados e usa checkmarks verdes; vira "o que você ganha" ao invés de "como fazer". Muda o enquadramento de tutorial → benefício.

## Compliance (BR)

- **CDC Art. 31:** se um passo envolver pagamento/trial, deixar claro no texto ("período grátis de X dias, renova automaticamente"). Ocultar cobrança é propaganda enganosa.
- **Meta Ads:** apps de saúde que prometem diagnóstico precisam de disclaimer; Meta reprova se o ícone do step sugerir diagnóstico médico.
- **LGPD:** se step 2 envolve coleta de dado pessoal sensível, landing deve ter consentimento explícito — manter texto do anúncio genérico ("Crie seu perfil", não "Informe suas condições médicas").

## Export Specs

- Formato: PNG (preserva crispness de texto pequeno)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F188-{produto-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do CTA
- Logo da marca no rodapé
- Badges App Store / Google Play
- QR code (se stories print)
- Termos legais ("*grátis por 7 dias, depois R$ X/mês")
- URL / short link

## Erros Comuns

1. **4+ passos:** o formato QUEBRA com mais de 3 steps — cérebro processa "tutorial = rápido" até 3, depois vira "manual". Condensar ou usar F193 (multi-step carousel).
2. **Ícones genéricos:** emoji ou ícone de stock sem customização mata o formato. Cada step precisa de ícone que representa A AÇÃO do step (não o conceito geral).
3. **Descrição longa:** se a descrição de cada step tem mais de 8 palavras, o card fica visualmente pesado — cortar pela metade ou usar apenas título.
