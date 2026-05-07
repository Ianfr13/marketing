---
id: F190
template_version: 2.0
name: Daily Streak / Habit Card
category: App, Mobile & Games
subcategory: Engagement & Retention
industry: tech
ad_type: static
angles: [habito, engajamento, gamificacao, progresso, consistencia]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [app-install, retention, re-engagement, habit-building, daily-active-users]
avoid_for: [premium-luxo, b2b-enterprise, cold-audience, one-shot-purchase]
event_tags: [new-year, january-goals, back-to-school]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — UI de app com badges de streak não passa como editorial" }
    - { id: taboola_midarticle,     reason: "Native — formato muito promocional de app" }
    - { id: yt_masthead,            reason: "Formato 16:9 — mockup do app perde verticalidade nativa" }
    - { id: gdn_leaderboard,        reason: "728x90 — mockup do phone fica irreconhecível" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para streak counter + UI" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res desktop — chama de fogo e números perdem legibilidade" }
---

# Daily Streak / Habit Card

Anúncio estático que mostra um mockup de tela de app com contador de dias consecutivos (streak), ícone de chama e celebração do progresso do usuário. Usar para promover apps de hábito, fitness, idioma, produtividade, finanças e meditação — principalmente em campanhas de retenção, reativação e app install para audiência já familiarizada com a mecânica.

## Psicologia

- **Loss aversion + endowment effect:** uma vez que o usuário "possui" um streak, perdê-lo dói mais que ganhá-lo — a imagem já ativa o medo de quebrar a sequência.
- **Commitment device visual:** números consecutivos funcionam como prova social interna; "já cheguei no dia 47" é um compromisso que o cérebro não quer desperdiçar.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente laranja-vibrante (#FF6B35 → #FFA94D) ou roxo-engajamento (#7C3AED → #C084FC)
- UI do app mockup: superfície branca #FFFFFF com sombra flutuante
- Chama / ícone streak: laranja-vermelho #FF4500 com glow #FFD60A
- Número do streak: preto #111111 em fonte ultra-bold
- Texto de apoio (dias/label): cinza #6B7280
- CTA: preto sólido #000000 com texto branco #FFFFFF

**Tipografia:**
- Número do streak: sans-serif ultra-bold (SF Pro Display Black, Inter Black), 200-240pt
- Label "DAYS" / "DIAS": Montserrat Bold caixa alta, 28pt
- Headline do anúncio: Montserrat Bold, 42-48pt
- CTA: Inter SemiBold, 22pt

**Iluminação do produto:** phone mockup iluminado frontal com key light soft a 30°, fill light branco para equilibrar, sombra drop a 60° com blur 40px e opacidade 20%. Screen brightness do mockup emula display ligado (luminance +15% na área da UI).

**Fundo:** gradiente solid-color com 3% grain texture; opcional confete sutil em baixa opacidade (8%) para reforçar celebração sem poluir.

**Saturação:** alta no fundo e na chama; UI do app em tons limpos e neutros para contrastar com o entorno.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Phone mockup 9:19.5 flutuando no centro-esquerda (40% da largura), rotacionado 8° para a direita
2. Tela do app dentro do mockup: ícone grande de chama no topo + número gigante "47" centralizado + label "DAY STREAK" abaixo
3. Headline em 2 linhas top-right (ex: "47 DIAS SEM PERDER UM TREINO")
4. Badge de conquista abaixo da headline (ex: "NÍVEL OURO")
5. CTA retangular na base direita
6. Confete/sparkles sutis em volta do mockup

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-20%: Headline em 2 linhas
- 20-70%: Phone mockup gigante centralizado com a tela streak visível em detalhe
- 70-85%: Badge + mini-depoimento "Maria, 58 anos — 47 dias"
- 85-95%: CTA
- Confete vertical flutuando sobre o gradiente

**16:9:** NÃO SUPORTADO. Phone mockup vertical quebra em wide; use F192 (App of the Day) para placements horizontais.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a vibrant Daily Streak habit ad in {ASPECT_RATIO} aspect ratio for {APP_NAME}.

COMPOSITION (horizontal layout):
- Background: saturated gradient from {BG_COLOR_1} to {BG_COLOR_2}, subtle 3% film grain, small sparkle particles scattered at 8% opacity
- Left-center (40% width): photorealistic smartphone mockup floating at 8 degree rotation, modern bezel-less phone, soft key light from top-left at 30 degrees, drop shadow below phone at 60 degrees with 20% opacity and 40px blur
- Inside phone screen: clean white app UI showing big orange flame icon at top with yellow #FFD60A glow, massive black streak number "{STREAK_NUMBER}" centered in ultra-bold sans-serif (Inter Black style) occupying 40% of screen height, label "{STREAK_LABEL}" below in gray uppercase bold, small progress bar near bottom filled {PROGRESS_PERCENT}%
- Right-top: headline "{HEADLINE}" in white bold uppercase, max 2 lines, Montserrat Bold
- Below headline: golden pill badge reading "{BADGE_TEXT}" with subtle gold gradient and tiny crown or star symbol
- Bottom-right: black rectangular CTA button with white bold text "{CTA_TEXT}", clean typography only
- Around the phone: 6-8 small confetti particles in yellow, white and coral colors, low opacity

STYLE:
- Modern mobile app marketing aesthetic, Duolingo and Headspace visual energy
- All UI elements inside phone are flat vector; only the phone hardware has photographic lighting
- Celebratory but clean — never cartoonish
- High contrast between phone UI and vibrant background
- All text elements use solid flat colors with correct spelling mandatory
- Readable at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Streak number inside phone
2. Flame icon
3. Phone mockup
4. Headline
5. Badge
6. CTA

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): Headline "{HEADLINE}" centered, white bold uppercase, max 2 lines
- Middle (20-70%): Phone mockup huge and centered with streak screen clearly visible, same lighting specs, flame glow intensified
- Lower-middle (70-85%): golden badge "{BADGE_TEXT}" centered + mini testimonial line "{MINI_SOCIAL_PROOF}"
- Lower (85-95%): full-width black CTA with white bold text
- Confetti floats vertically across the gradient

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Douravita Longevidade"` |
| `PRODUCT_NAME` | sim | — | `"App Douravita Hábito Diário"` |
| `PRODUCT_CATEGORY` | sim | — | `"tech"` (tech/health/education/finance) |
| `PRODUCT_STYLE` | sim | `"playful"` | `"minimalist"` / `"playful"` / `"premium"` |
| `STREAK_NUMBER` | sim | — | `"47"` |
| `STREAK_LABEL` | sim | `"DAY STREAK"` | `"DIAS SEGUIDOS"` / `"DAY STREAK"` |
| `PROGRESS_PERCENT` | não | `"70"` | `"85"` |
| `BG_COLOR_1` | sim | `"#FF6B35"` | `"#7C3AED"` |
| `BG_COLOR_2` | sim | `"#FFA94D"` | `"#C084FC"` |
| `HEADLINE` | sim | — | `"47 DIAS\nSEM PERDER UM TREINO"` |
| `BADGE_TEXT` | sim | `"NÍVEL OURO"` | `"TOP 1% USUÁRIOS"` |
| `MINI_SOCIAL_PROOF` | não | — | `"Maria, 58 — 47 dias"` |
| `TONE` | sim | `"energetic"` | `"energetic"` / `"calm"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"BAIXAR GRÁTIS"` | `"COMEÇAR HOJE"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (loss aversion):**
```
47 dias. É o recorde atual da Dona Maria, 58 anos, que não esqueceu de tomar creatina nem um dia desde março.

E o app lembra ela todo dia às 7h, no café.

✅ Lembrete personalizado no horário que faz sentido pra você
✅ Streak gamificado que vicia (no bom sentido)
✅ Receita do pote direto no app

Baixe grátis e comece seu streak hoje.
```

**Primary Text — Variação B (desafio):**
```
Quanto tempo você aguenta tomar sua creatina TODO dia sem falhar?

12% dos usuários passaram dos 30 dias no primeiro mês. 3% chegaram em 90.

Topa o desafio?

O app Douravita te ajuda a não falhar. Grátis.
```

**Primary Text — Variação C (casual):**
```
A Dona Maria tá no dia 47.
E você?

App Douravita — grátis. Lembra você todo dia da creatina, do magnésio, do que for.

Link na bio pra baixar.
```

**Título do anúncio (headline):**
- A: `47 dias sem falhar`
- B: `O app que vicia em suplementação`
- C: `Seu streak começa hoje`

## Variações A/B do Formato

1. **V1 — Paleta Roxa Meditação:** troque o fundo laranja por gradiente roxo #7C3AED → #C084FC, chama em cyan. Performa melhor para audiência de meditação/mindfulness e mulheres 45+.
2. **V2 — Calendário Preenchido:** em vez do número gigante, mostre um calendário mensal com 47 dias marcados em chama. Mais racional, menos emocional — melhor para B2B health apps.
3. **V3 — Comparação Ontem/Hoje:** split vertical com dois celulares: "Dia 1" (vazio) vs "Dia 47" (chama enorme). Clássico before/after para reativação de usuários inativos.

## Compliance (BR)

- **CDC Art. 37:** se anúncio sugere que "47 dias" é média ou mediana, precisa ser verdade (ter dado interno que sustente). Caso contrário, enquadrar como "caso de uso" ou "usuária real".
- **Meta Ads:** evitar prometer resultado de saúde direto ("47 dias de creatina = mais massa") — o app é ferramenta de hábito, não prescrição.
- **ANVISA (se app de suplemento):** o app não dispensa registro profissional; não indicar dose/posologia sem consulta; manter disclaimer em landing page.

## Export Specs

- Formato: PNG (preferido para UI do mockup) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F190-{app-slug}-streak-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicionar em overlay via Figma/Canva:
- Ícone da App Store / Google Play no canto
- QR code para download direto
- Logo da marca em miniatura (rodapé)
- Termos legais em fonte pequena ("*Disponível para iOS e Android")
- Seta/ícone dentro do botão CTA (modelo distorce)

## Erros Comuns

1. **Streak number pequeno:** se o número não ocupa pelo menos 30% da tela do phone mockup, o impacto desaparece no thumbnail — o número É o protagonista.
2. **Chama estilizada demais:** ícone de fogo com 3D cartunesco vira "bug de renderização" no olho; usar flat vector consistente com ícones Apple/Google.
3. **UI do app poluída:** encher a tela do mockup com múltiplos elementos (menu, navegação, mascote) dilui o único número que importa. Keep it 1 metric.
