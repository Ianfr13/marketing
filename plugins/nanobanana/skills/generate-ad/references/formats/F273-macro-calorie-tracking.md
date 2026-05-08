---
id: F273
template_version: 2.0
name: Macro / Calorie Tracking
category: Saúde
subcategory: Nutrition Tracking
industry: health
ad_type: static
angles:
- dados-nutricionais
- precisao
- objetivo-especifico
- gamificacao
- quantified-self
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- app-install
- conversao-direta
- retargeting-warm
- feature-launch
avoid_for:
- cold-audience
- anti-tracking-audience
- audiência-distúrbio-alimentar
event_tags:
- new-year
- summer-body
- cutting-season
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
    reason: Native — mockup de app + dashboard de macros parece promo
  - id: taboola_feed_square
    reason: Native — CTA de app install viola editorial
  - id: taboola_midarticle
    reason: Native — dashboard de app não passa como content
  - id: yt_masthead
    reason: 16:9 — UI mobile vertical não adapta em wide
  - id: gdn_leaderboard
    reason: 728x90 — gráfico de macros ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — idem
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — UI de tracker perde detalhe
template_color_defaults:
  BG_PRIMARY: '#FAFAFA'
  TEXT_PRIMARY: '#111827'
  ACCENT: '#EC4899'
  ACCENT_2: '#F59E0B'
  ACCENT_3: '#3B82F6'
  BADGE_TEXT: '#FFFFFF'
  CTA_BG: '#111827'
  CTA_TEXT: '#FFFFFF'
---

# Macro / Calorie Tracking

Anúncio estático que mostra UI de tracker de macros/calorias — donut chart de proteína/carbo/gordura, counter de calorias diárias, mockup de prato com valores estimados. Hero é o mockup de smartphone com app aberto + callout sobre feature principal ("foto do prato → macros em 2s"). Audiência-alvo: quem já tentou contar macro manual e desistiu pela fricção. Promessa central: "tracking sem digitar".

## Psicologia

- **Redução de fricção cognitiva:** tracking manual exige decisão a cada refeição (2-3 minutos), o que consome energia; app com "foto do prato" remove decisão e mantém adesão.
- **Dopamina da meta atingida:** ver donut chart fechando em 100% do target ativa recompensa — vira hábito compulsivo positivo (gamificação saudável).

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white tech (#FAFAFA) ou cinza-escuro (#111827) em dark mode
- Accent proteína: rosa-vivo (#EC4899)
- Accent carbo: amarelo (#F59E0B)
- Accent gordura: azul (#3B82F6)
- Texto principal: grafite (#111827)
- Texto secundário: cinza (#6B7280)
- CTA: preto (#111827) ou accent saturado

**Tipografia:**
- Headline: sans-serif moderno tech (Inter Bold, SF Pro Display Bold) 38-44pt caixa baixa
- Números dos macros: Inter Bold tabular 36-48pt
- Labels (PROTEÍNA, CARBO, GORDURA): Inter SemiBold 14pt caixa alta tracking amplo
- CTA: Inter Bold 20pt

**Iluminação:** produto mobile — studio product shot minimalista. Ambient soft light uniformemente distribuída, sem highlights duros. Drop shadow embaixo do smartphone: ângulo 90°, blur 40px, preto 20% opacidade. Se houver prato real de comida, iluminação natural de mesa com luz lateral suave.

**Fundo:** sólido ou gradiente muito sutil. Pode ter elementos decorativos abstratos (curva de gráfico ao fundo em baixíssima opacidade). Evitar visual "techy overload" — a UI já é o herói, fundo precisa ser clean.

**Saturação:** acentos saturados em contraste com fundo neutro. Aspecto "modern SaaS fitness app" (MyFitnessPal premium, Lose It, Cronometer).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 15%: Headline caixa baixa ("Foto do prato. Macros em 2 segundos.")
2. Centro-esquerda (50% largura): mockup de smartphone com UI do app aberto — donut chart de macros (3 cores), counter de calorias "1.847 / 2.200", lista de refeições com thumbnails pequenos
3. Centro-direita (40% largura): mockup isométrico mostrando foto de prato real + "→" + dashboard de macros estimados (fluxo visual)
4. Badge topo-direita: "NOVO: IA NUTRICIONAL" em caixa alta
5. Base 15%: CTA preto "BAIXAR GRÁTIS"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: Headline centralizado
- 25-65%: Smartphone mockup centralizado, UI do app com donut chart dominante
- 65-85%: Foto do prato + flecha + macros estimados
- 85-95%: CTA preto full-width
- 95-100%: micro-copy "Sem digitar. Sem balança."

**16:9:** NÃO SUPORTADO. UI mobile vertical + dashboard quebra em wide. Para 16:9 usar variante F263 (horizontal split tracker).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a modern macro-tracking app ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: clean {BG_PRIMARY} with very subtle curve-line graphic at 4% opacity bottom-right, tech aesthetic
- Top (15% height): headline "{HEADLINE}" in Inter Bold lowercase, dark charcoal {TEXT_PRIMARY}, two lines maximum
- Left-center (50% width): photorealistic smartphone mockup tilted -6 degrees, screen showing the {PRODUCT_NAME} app dashboard with a prominent donut chart divided in three segments — {ACCENT} for protein, {ACCENT_2} for carbs, {ACCENT_3} for fat — with center label "{CALORIES_CONSUMED} / {CALORIES_TARGET} kcal" in Inter Bold tabular, below the donut a small meal list with thumbnail food icons
- Device has soft ambient studio light, drop shadow at 90 degrees 40px blur 20% opacity
- Right-center (40% width): a small photorealistic food-plate photograph ({FOOD_PLATE}) on the left, an arrow "→" in the middle, and a macros card on the right showing estimated values — "P {PROTEIN_G}g · C {CARBS_G}g · G {FAT_G}g", illustrating the AI-photo-to-macros flow
- Top-right corner: small pill badge with {BADGE_TEXT} text "{FEATURE_BADGE}" on dark background
- Bottom (15% height): full-width rounded CTA button in dark charcoal {CTA_BG} with white Inter Bold uppercase text "{CTA_TEXT}"

STYLE:
- Modern SaaS fitness app aesthetic, clean tech minimalism
- Only smartphone device and food plate are photographic — all UI elements flat
- All typography solid flat colors with correct spelling mandatory
- Editorial tech-product-launch vibe
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Smartphone with donut chart
2. Calorie counter in center of donut
3. Headline
4. Photo-to-macros flow illustration
5. CTA button
6. Feature badge

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Headline "{HEADLINE}" centered, Inter Bold
- Middle (25-65%): Smartphone mockup centered and enlarged, donut chart dominant
- Lower-middle (65-85%): Food plate photo + arrow + macros card in horizontal sequence
- Lower (85-95%): Full-width dark CTA button "{CTA_TEXT}"
- Bottom (95-100%): micro-copy "Sem digitar. Sem balança." small gray

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita Macro"` |
| `PRODUCT_CATEGORY` | sim | `"nutrition-tracking-app"` | `"nutrition-tracking-app"` / `"wellness-saas"` |
| `PRODUCT_STYLE` | sim | `"modern-saas"` | `"modern-saas"` / `"clinical-data"` / `"playful-gamified"` |
| `HEADLINE` | sim | — | `"Foto do prato.\nMacros em 2 segundos."` |
| `CALORIES_CONSUMED` | sim | — | `"1.847"` |
| `CALORIES_TARGET` | sim | — | `"2.200"` |
| `PROTEIN_G` | sim | — | `"48"` |
| `CARBS_G` | sim | — | `"62"` |
| `FAT_G` | sim | — | `"18"` |
| `FOOD_PLATE` | sim | — | `"overhead shot of a brazilian lunch plate with grilled chicken, rice, beans and sautéed greens"` |
| `FEATURE_BADGE` | sim | `"NOVO: IA NUTRICIONAL"` | `"NOVO: IA NUTRICIONAL"` / `"BETA"` |
| `TONE` | sim | `"tech-simples"` | `"tech-simples"` / `"motivacional"` / `"clinico-preciso"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"BAIXAR GRÁTIS"` | `"EXPERIMENTAR 7 DIAS"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `DARK_MODE` | não | `false` | `true` (fundo #111827) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (fricção reduzida):**
```
Você já tentou contar macros?

Abrir balança, digitar no app, procurar alimento na base, confirmar porção... 3 minutos por refeição. 9 minutos por dia. Ninguém aguenta.

A gente resolveu: tira foto do prato, a IA calcula proteína, carbo e gordura em 2 segundos.

📱 Douravita Macro
📸 Foto → macros estimados
🎯 Ajuste pela sua meta
🆓 Grátis por 7 dias, sem cartão

Baixa e testa no próximo almoço.
```

**Primary Text — Variação B (científica):**
```
Para ganhar massa muscular depois dos 50, a meta é 1.6g de proteína por kg de peso corporal.

Pra mulher de 65kg, isso é 104g de proteína por dia — quantidade que 73% das brasileiras não chegam, mesmo comendo "saudável".

Douravita Macro mostra em tempo real se você tá hit a meta. Foto do prato, IA calcula. Grátis 7 dias.
```

**Primary Text — Variação C (direta):**
```
Tracking de macros sem digitar nada.

Foto → P, C, G calculados → compara com sua meta → donut chart fecha quando você bate.

7 dias grátis. Não pede cartão na inscrição.
```

**Título do anúncio (headline):**
- A: `Macros em 2 segundos`
- B: `IA calcula tua proteína`
- C: `App de macro sem digitar`

## Variações A/B do Formato

1. **V1 — Dark mode tech:** fundo #111827, UI em dark com neon pinks/yellows mais saturados. Percepção "Apple Fitness/Strava premium". Melhor em audiência tech-savvy 25-45.
2. **V2 — Só dashboard full-screen:** remova mockup de device e showcase a UI em full-frame (como captura de tela completa). Mais impactante se a UI é especialmente bonita.
3. **V3 — Antes/Depois effort:** divida frame — esquerda "contando manual: 9min/dia" (ilustração de pessoa frustrada com balança e caderno), direita "com foto: 20s/dia" (pessoa relaxada com celular). Reforça o ganho de fricção.

## Compliance (BR)

- **CDC Art. 37:** promessa "macros em 2 segundos com foto" precisa funcionar assim de verdade. Se a precisão é ±20%, precisa constar em disclaimer.
- **Meta Ads:** categoria saúde + food tracking é sensível. Nunca prometer "emagreça 5kg" — usar "fique no controle dos seus macros".
- **Público com distúrbios alimentares:** Meta restringe ads de "contagem de calorias" para menores de 18 e alguns perfis sinalizados. Se a audiência é ampla, usar linguagem "saúde/macros" em vez de "calorias/emagrecimento".
- **ANVISA / CFN:** app não substitui nutricionista. Disclaimer no app store + termos.

## Export Specs

- Formato: PNG (preferido, UI crisp + donut chart liso) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F273-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Logo da marca miniatura
- Logo da App Store / Google Play
- QR code
- Ícones de status bar (hora/bateria/sinal) no topo do mockup — adicionar em Figma
- Termos legais ("precisão estimada, consulte nutricionista")
- URL curta

## Erros Comuns

1. **Donut chart sem label central:** mostrar só o donut sem número de calorias central = UI amputada. Sempre exibir "X / Y kcal" no centro.
2. **Valores de macros implausíveis:** 0g de carbo ou 200g de proteína num prato normal ativa desconfiança. Usar valores realistas para prato brasileiro típico.
3. **Foto de prato "estilizada demais":** plating de restaurante caro afasta. Usar prato casa-brasileira (arroz, feijão, carne, salada) — audiência identifica.
