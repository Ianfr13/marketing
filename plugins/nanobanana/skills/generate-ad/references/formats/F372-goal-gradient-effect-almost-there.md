---
id: F372
template_version: 2.0
name: Goal Gradient Effect / Almost There
category: Psychology, Viral & Trends
subcategory: Progress & Momentum
industry: multi
ad_type: static
angles:
- goal-gradient
- progress
- momentum
- almost-done
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- carrinho-abandonado
- onboarding-push
- programa-fidelidade
- retargeting
avoid_for:
- cold-traffic-first-touch
- brand-awareness
- audiencia-nao-logada
event_tags:
- retargeting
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
    reason: Native — barra de progresso parece UI de app, não native
  - id: taboola_midarticle
    reason: Native — contexto de retargeting não casa com editorial
  - id: yt_masthead
    reason: 16:9 — barra de progresso horizontal perde impacto em wide
  - id: gdn_leaderboard
    reason: 728x90 — barra + texto + CTA não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — pequeno demais
  - id: fb_right_column
    reason: Low-res desktop — barra de progresso não lê
template_color_defaults:
  BG_PRIMARY: '#F0F6FF'
  BG_SECONDARY: '#FFFFFF'
  TEXT_PRIMARY: '#1E3A5F'
  ACCENT: '#10B981'
  ACCENT_2: '#2563EB'
  BG_PRIMARY_2: '#E5E7EB'
  ACCENT_3: '#2A2A2A'
  CTA_TEXT: '#FFFFFF'
---

# Goal Gradient Effect / Almost There

Anúncio estático que mostra uma barra de progresso quase completa (80-90%) com microcopy "falta só X para Y". Explora o goal gradient effect: quanto mais perto percebido do objetivo, maior o esforço pra completar. Usar para carrinho abandonado, milestone de fidelidade, onboarding incompleto.

## Psicologia

- **Goal Gradient Effect (Hull):** esforço cresce exponencialmente à medida que o objetivo se aproxima — 85% parece completável, 40% parece longe.
- **Endowed Progress:** se o usuário acredita que já começou ("você já tem 80%"), a motivação para terminar aumenta, mesmo que os primeiros passos tenham sido dados pela marca.

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul confiança (#F0F6FF) ou branco puro #FFFFFF — estética app/dashboard
- Barra de fundo: cinza claro (#E5E7EB)
- Barra de progresso preenchida: verde positivo (#10B981) ou azul primário (#2563EB)
- Texto principal: azul-marinho (#1E3A5F) ou preto grafite
- Porcentagem/número: ultra-bold em cor da barra
- CTA: azul/verde sólido, texto branco, bordas arredondadas

**Tipografia:**
- Porcentagem: ultra-bold condensada (Inter Display Black) — maior elemento
- Headline: Inter Bold
- Body/explicação: Inter Regular
- CTA: Inter SemiBold caixa alta

**Iluminação do produto (se houver):** neutra, overcast, estética limpa de screenshot de app. Sombra mínima, feel "UI real".

**Fundo:** sólido muito claro, 1-2% noise. Pode ter um mini-mockup de app framing a barra (opcional — aumenta familiaridade).

**Saturação:** baixa-média no fundo, saturação média-alta apenas na porcentagem e CTA.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top (15%): Headline "Você está quase lá" ou "Falta pouco para X"
2. Centro (25-50%): Porcentagem gigante "80%" ou "3 de 4" em fonte ultra-bold
3. Barra de progresso horizontal (50-60%): preenchida em 80-90%, com marca visual do "último pedaço"
4. Microcopy (60-70%): "Complete para receber [benefício]"
5. Mini-preview do benefício (ícone ou mini-produto) na lateral (70-85%)
6. CTA destacado na base (85-95%)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-15%: Headline
- 15-40%: Porcentagem gigante
- 40-55%: Barra de progresso
- 55-75%: Microcopy + preview benefício
- 75-90%: CTA
- 90-100%: microcopy de deadline

**16:9:** NÃO SUPORTADO. Barra horizontal em formato wide perde proporção. Usar F121 ou F125 para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an "almost there" Goal Gradient progress ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (progress-dashboard layout):
- Background: very {BG_PRIMARY} (or {BG_SECONDARY}), clean, minimal, feels like app/dashboard, 1% grain to avoid banding
- Top 15%: headline "{HEADLINE}" (e.g., "Você está quase lá") in {TEXT_PRIMARY} bold, centered
- Middle-upper (25-50%): giant percentage or fraction "{PROGRESS_VALUE}" (e.g., "85%", "3 de 4") in ultra-bold condensed Inter Display Black, colored in success {ACCENT} or primary {ACCENT_2}
- Middle (50-60%): horizontal progress bar, 10-12px thick, rounded ends, background track {BG_PRIMARY_2}, fill color matching the percentage, fill level at {PROGRESS_VALUE}, a small tick mark or marker showing the end goal at 100%
- Middle-lower (60-70%): microcopy "{PROGRESS_CONTEXT}" (e.g., "Falta só 1 passo pra destravar seu kit") in grafite {ACCENT_3}
- Side area (70-85%): small mini-preview of the benefit or product — a photorealistic thumbnail of {PRODUCT_HERO_VISUAL} or a flat-icon representation of the reward
- Bottom (85-95%): prominent CTA button in solid progress-color, bold white text "{CTA_TEXT}" (e.g., "COMPLETAR AGORA"), 8px rounded corners
- Bottom (95-100%): tiny gray microcopy "{DEADLINE_MICROCOPY}" if deadline applies

STYLE:
- Clean dashboard UI, modern SaaS-like, feels like real progress screen
- Soft UI shadows on cards and buttons (0/4/20px at 10% opacity)
- All text correct spelling mandatory
- Percentage is the hero element — everything else supports it
- Readable at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Percentage / fraction
2. Progress bar
3. Headline
4. Context microcopy
5. CTA
6. Benefit preview (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (0-15%): Headline "{HEADLINE}"
- 15-40%: Giant percentage/fraction
- 40-55%: Progress bar horizontal (still wide in vertical)
- 55-75%: Context microcopy + benefit preview
- 75-90%: CTA button full-width
- 90-100%: deadline microcopy if present

Everything else (palette, UI feel, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Kit Rotina Douravita"` |
| `PRODUCT_HERO_VISUAL` | não | — | `"3 jars stacked, creatine + multivitamin + collagen"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"clean"` | `"clean"` / `"dashboard"` / `"app-native"` |
| `HEADLINE` | sim | — | `"Você está quase lá"` |
| `PROGRESS_VALUE` | sim | — | `"85%"` / `"3 de 4"` |
| `PROGRESS_CONTEXT` | sim | — | `"Falta só 1 item pra completar seu kit"` |
| `BENEFIT_DESCRIPTION` | sim | — | `"Kit Rotina Douravita + frete grátis + 15% off"` |
| `CTA_TEXT` | sim | `"COMPLETAR AGORA"` | `"FINALIZAR"` / `"DESTRAVAR"` |
| `DEADLINE_MICROCOPY` | não | — | `"Oferta expira em 24h"` |
| `TONE` | sim | `"supportive"` | `"supportive"` / `"motivational"` / `"calm"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (suporte direto):**
```
Você chegou a 85%. Falta 1 clique. ✅

A gente guardou seu kit + aplicou o frete grátis.
Só validar o pagamento e ele chega em 2-3 dias.

Carrinho expira em 24h.
```

**Primary Text — Variação B (momentum):**
```
É mais fácil continuar do que recomeçar.

Seu kit tá montado, o desconto está aplicado, a rotina tá desenhada.
Falta 1 passo pra destravar os 3 meses de autocuidado.
```

**Primary Text — Variação C (calma):**
```
Sem pressa. Mas também sem precisar começar do zero.

Salvamos onde você parou: Kit Rotina Douravita, 85% do caminho feito.
Quando quiser finalizar, está aqui.
```

**Título do anúncio (headline):**
- A: `Falta 1 clique pra finalizar`
- B: `Você está a 85% do seu kit`
- C: `Seu carrinho te esperando · 24h`

## Variações A/B do Formato

1. **V1 — Progresso por etapas (stepper):** substituir barra por 4 círculos (3 preenchidos, 1 vazio) com labels "Escolha / Kit / Endereço / Pagar". Mais tangível para checkout abandonado.
2. **V2 — Fracionário ao invés de %:** "3 de 4" em vez de "85%" — funciona melhor pra programa de fidelidade (pontos, selos).
3. **V3 — Tom motivacional:** trocar azul calmo por gradiente de energia laranja→amarelo + copy "Você já quase conseguiu!" — funciona melhor em onboarding/fitness.

## Compliance (BR)

- **CDC Art. 30:** a promessa "85%" não pode ser fictícia — tem que refletir progresso real (carrinho com itens reais, onboarding começado de fato).
- **Meta Ads:** barras de progresso "fake" (nunca reais) disparam ban por imagem enganosa — usar apenas em campanhas de retargeting com dados reais.
- **Produto saúde (Douravita):** se o "kit" envolve produtos saúde, checkout não pode ser 1 clique sem consent claro (ANVISA e LGPD).

## Export Specs

- Formato: PNG (preferido — UI precisa de crisp pixels) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F372-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay:
- Seta dentro do CTA
- QR code
- Logo da marca em miniatura
- Termos legais / política de cookies
- URL / short link
- Selos de segurança (SSL, compra segura)

## Erros Comuns

1. **Progresso abaixo de 70%:** não ativa o goal gradient — abaixo disso o usuário percebe "muito por fazer". Sempre 75% pra cima.
2. **Barra completa (100%):** não cria urgência — precisa da sensação de "quase, mas não ainda".
3. **Progresso fictício:** mostrar 85% quando usuário nem começou = scam e Meta ban.
