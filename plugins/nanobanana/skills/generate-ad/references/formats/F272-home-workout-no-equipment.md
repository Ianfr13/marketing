---
id: F272
template_version: 2.0
name: Home Workout / No Equipment
category: Saúde
subcategory: Home Fitness & Bodyweight
industry: health
ad_type: static
angles: [conveniencia, acessibilidade, sem-desculpa, bodyweight, lar-como-academia]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [lead-gen, app-install, conversao-direta, retargeting-warm]
avoid_for: [premium-gym-equipment, b2b-enterprise, audiência-já-treina-academia]
event_tags: [january-reset, new-year, back-to-routine, stay-at-home]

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
    - { id: taboola_feed_square,  name: "Taboola Feed Square",   aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "16:9 — grid de exercícios vertical não adapta wide" }
    - { id: taboola_midarticle,     reason: "16:9 — idem" }
    - { id: yt_masthead,            reason: "16:9 — layout pessoa + 4 poses não cabe em banner wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para grid + texto" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res desktop — pose de exercício perde nitidez" }
---

# Home Workout / No Equipment

Anúncio estático que promete treino em casa sem equipamentos — peso corporal, em pouco espaço, em pouco tempo. Hero: pessoa em postura de exercício em sala de estar comum, + grid de 4-6 thumbnails mostrando variedade de movimentos. Usar para audiência que não tem tempo/dinheiro/vontade de academia — a barreira "não posso" precisa ser destruída visualmente. Formato funciona especialmente bem em cold audience 35-60 que desistiu de treinar.

## Psicologia

- **Remoção de barreira (Fogg Behavior Model):** "sem equipamento, em casa, 15 min" elimina três das quatro barreiras clássicas — prospecto sente que "agora não tem desculpa".
- **Identificação com cenário realista:** quando o vídeo/foto mostra pessoa numa sala normal (não academia), o cérebro projeta "eu posso fazer aqui mesmo" — reduz gap psicológico.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white warm (#F5F2ED) ou bege-rosé (#FAEBD7) simulando sala de estar iluminada
- Accent: coral energia (#F97316) ou verde-lime (#84CC16)
- Texto principal: grafite (#1F2937)
- Texto secundário: cinza médio (#6B7280)
- CTA: coral saturado ou preto

**Tipografia:**
- Headline: sans-serif bold moderno (Inter Bold, Söhne Bold) 40-48pt caixa baixa
- Destaque tempo/count ("15 MIN", "0 EQUIPAMENTOS"): Inter ExtraBold tabular 48-60pt
- Labels dos exercícios: Inter Medium 14pt caixa alta tracking amplo
- CTA: Inter Bold 22pt caixa alta

**Iluminação:** natural morning light through a window, 5500K, soft side light que simula sala-de-estar real (não studio profissional). Fill baixo, shadows naturais suaves. Aspecto "Instagram home workout" real, não "fitness ad polido".

**Fundo:** sala-de-estar ou canto de quarto realista (sofá ao fundo em blur, planta, abajur). Evitar academia, evitar studio de yoga com espelho de parede inteira.

**Saturação:** natural com accent saturado em 1-2 elementos (roupa esportiva, tapete de yoga, texto de tempo). Aspecto "real person at home", não "ad-glossy".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 15%: Headline caixa baixa ("15 minutos. Sua sala. Zero equipamento.")
2. Centro-esquerda (50% largura): foto de pessoa em exercício bodyweight em sala de estar com luz natural (agachamento, prancha, elevação de joelhos)
3. Centro-direita (40% largura): grid 2×2 de thumbnails pequenas mostrando 4 outros exercícios (agachamento, flexão modificada, dead bug, prancha lateral) com labels curtos
4. Destaque numérico overlay: "15 MIN" em ExtraBold tabular grande, "0 EQUIPAMENTOS" abaixo
5. Base 15%: CTA coral "QUERO O PLANO GRÁTIS"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: Headline centralizado
- 25-60%: Pessoa em exercício centralizado
- 60-80%: Grid 2×2 de thumbnails dos outros exercícios + destaque "15 MIN"
- 80-90%: CTA coral full-width
- 90-100%: micro-copy "7 dias grátis. Sem cartão."

**16:9:** NÃO SUPORTADO. Grid de exercícios + pessoa vertical não traduz em wide. Para 16:9 usar variante F272 landscape (pessoa em linha horizontal + 3 pictogramas).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a relatable home-workout ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: warm off-white home-interior #F5F2ED with subtle hint of living room details in bokeh background (soft sofa outline, indoor plant, warm lamp), natural morning window light
- Top (15% height): headline "{HEADLINE}" in Inter Bold lowercase, dark charcoal #1F2937, two lines maximum
- Left-center (50% width): photorealistic image of {HERO_SUBJECT} performing {HERO_EXERCISE} in their living room, natural morning window light from the right at 5500K, relaxed authentic posture, "real person at home" aesthetic, not studio-polished
- Right-center (40% width): 2×2 grid of small square thumbnail images showing four other bodyweight exercises — "{EXERCISE_1}", "{EXERCISE_2}", "{EXERCISE_3}", "{EXERCISE_4}" — each thumbnail with short uppercase caption label in Inter Medium tracked
- Center overlay or corner badge: big tabular display number "{SESSION_MINUTES} MIN" in Inter ExtraBold, with secondary label "0 EQUIPAMENTOS" beneath
- Bottom (15% height): full-width rounded CTA button in coral orange #F97316 with white Inter Bold uppercase text "{CTA_TEXT}"

STYLE:
- Authentic Instagram home-workout aesthetic, real-person-at-home feel
- Only hero subject and thumbnails have photographic lighting — text and overlays are flat
- No gym equipment in background, no polished fitness-studio look
- All typography solid flat colors with correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Hero person performing exercise
2. Headline
3. Session minutes display
4. CTA button
5. Exercise thumbnail grid
6. "0 equipamentos" label

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Headline "{HEADLINE}" centered, Inter Bold lowercase
- Middle (25-60%): Hero subject performing {HERO_EXERCISE} centered, warm natural home light
- Lower-middle (60-80%): 2×2 thumbnail grid of other exercises + overlay "{SESSION_MINUTES} MIN" on the side
- Lower (80-90%): Full-width coral CTA button "{CTA_TEXT}"
- Bottom (90-100%): micro-copy "7 dias grátis. Sem cartão." small gray

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita Casa Treino"` |
| `PRODUCT_CATEGORY` | sim | `"home-workout-app"` | `"home-workout-app"` / `"video-program"` / `"pdf-plan"` |
| `PRODUCT_STYLE` | sim | `"relatable-home"` | `"relatable-home"` / `"athletic-home-studio"` / `"minimal-clean"` |
| `HEADLINE` | sim | — | `"15 minutos. Sua sala.\nZero equipamento."` |
| `HERO_SUBJECT` | sim | — | `"Brazilian woman in her early 50s, casual athletic wear, comfortable posture, genuine expression"` |
| `HERO_EXERCISE` | sim | — | `"a modified squat with arms extended forward"` |
| `SESSION_MINUTES` | sim | `"15"` | `"10"` / `"15"` / `"20"` |
| `EXERCISE_1` | sim | — | `"AGACHAMENTO"` |
| `EXERCISE_2` | sim | — | `"PRANCHA"` |
| `EXERCISE_3` | sim | — | `"ELEVAÇÃO DE JOELHO"` |
| `EXERCISE_4` | sim | — | `"FLEXÃO MODIFICADA"` |
| `TONE` | sim | `"convite-pratico"` | `"convite-pratico"` / `"motivacional-amigavel"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"QUERO O PLANO GRÁTIS"` | `"EXPERIMENTAR 7 DIAS"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `ACCENT_COLOR_OVERRIDE` | não | `"#F97316"` | `"#84CC16"` (lime) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (remoção de barreira):**
```
Não tem academia perto.
Não tem tempo pra trajeto.
Não tem dinheiro pra mensalidade.
Não tem vontade de aparecer no espelho.

Tudo bem. Sua sala serve.

15 minutos por dia, 4 exercícios que você já sabe, peso do próprio corpo. Plano grátis pra começar hoje.
```

**Primary Text — Variação B (ciência de hábito):**
```
Os 21 minutos de trajeto pra academia são o 1º motivo de desistência em adultos acima dos 40.

A solução não é comprar peso em casa — é reduzir o atrito. Treino de 15 minutos, em casa, sem nada além do corpo.

Plano Douravita Casa. Grátis pra testar 7 dias.
```

**Primary Text — Variação C (empática):**
```
Se você nunca treinou "de verdade" e tem medo de entrar numa academia, eu te entendo.

Preparei um plano caseiro de 15 minutos. Você fecha a porta do quarto, põe o tapete, e faz.

Começa quando quiser. É grátis por 7 dias.
```

**Título do anúncio (headline):**
- A: `15 min por dia, em casa`
- B: `Sem academia, sem peso`
- C: `Teu treino, tua sala`

## Variações A/B do Formato

1. **V1 — Homem 55+ low-impact:** troque hero subject para homem 55+ fazendo exercício low-impact (agachamento em cadeira, caminhada estacionária). Performa melhor em audiência masculina sedentária pós-aposentadoria.
2. **V2 — Antes/Depois espaço:** divida frame em 2 — esquerda "sala antes" (sofá normal), direita "sala como academia" (mesmo lugar com tapete, pessoa em pose). Mostra visualmente que qualquer lugar serve.
3. **V3 — Flat-lay de exercícios:** remova pessoa, use flat-lay top-down com tapete + tênis + garrafa d'água + celular mostrando app. Mais produto-centered, menos pessoa-centered — melhor para cold audience tímida.

## Compliance (BR)

- **CDC Art. 37:** promessa de "15 min por dia" precisa ser verdadeira. Se o plano real pede 30min, propaganda enganosa.
- **Meta Ads:** categoria fitness não pode prometer perda de peso específica. Usar "mais disposição", "começar a se mexer".
- **ANVISA:** N/A para plano de exercício em si (não é produto).
- **CONFEF (Educador Físico):** se o plano é prescrito por educador físico, pode mencionar CREF. Sem profissional → linguagem "sugestão de rotina", não "prescrição".
- **Lead magnet grátis:** se pedir e-mail/WhatsApp, consentimento LGPD na landing.

## Export Specs

- Formato: PNG (preferido, thumbnails crisp) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F272-{produto-slug}-{hero-exercise}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Logo da marca miniatura
- Logo do app store / Google Play
- QR code
- Termos legais ("consulte médico antes de iniciar")
- CREF do educador físico (adicionar manualmente se aplicável)
- URL curta

## Erros Comuns

1. **Ambiente com academia de fundo:** se aparece equipamento, bancos, espelho de parede inteira — a promessa "sem equipamento" vira incoerente. Fundo precisa ser sala/quarto real.
2. **Modelo jovem atlético demais:** 28 anos com abs aparentes afasta audiência-alvo 45+. Usar pessoa em forma acessível, não fitness influencer.
3. **Exercícios difíceis nas thumbnails:** handstand push-up e pistol squat assustam iniciante. Mostrar versão modificada (flexão de joelho, agachamento em cadeira).
