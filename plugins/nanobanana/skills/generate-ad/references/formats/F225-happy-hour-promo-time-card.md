---
id: F225
template_version: 2.0
name: Happy Hour / Promo Time Card
category: Food & Beverage
subcategory: Time-Window Promo
industry: food
ad_type: static
angles:
- urgencia
- conveniencia
- promo-temporal
- lifestyle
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
- conversao-direta
- happy-hour
- promo-janela
- local-services
avoid_for:
- premium-luxo
- cold-audience
- b2b-enterprise
- brand-awareness
event_tags:
- weekday-happy-hour
- weekend-brunch
- late-night
- flash-window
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
    reason: Native — promo temporal é promocional, viola tom editorial
  - id: taboola_feed_square
    reason: Native — janela de horário é CTA, reprovado
  - id: taboola_midarticle
    reason: Native — parece retail
  - id: yt_masthead
    reason: 16:9 dilui hierarquia de horário dominante
  - id: gdn_leaderboard
    reason: 728x90 — horário + drink ilegíveis
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — perde impacto de horário pixelado
template_color_defaults:
  BG_PRIMARY: '#FF1493'
  BG_SECONDARY: '#7C3AED'
  BG_SECONDARY_2: '#0A0A0A'
  ACCENT: '#FFD60A'
  TEXT_MUTED: '#9CA3AF'
  ACCENT_2: '#E94560'
  CTA_BG: '#0A0A0A'
  CTA_TEXT: '#FFFFFF'
---

# Happy Hour / Promo Time Card

Anúncio estático com janela de horário gigante como protagonista (ex: "17H às 19H") acompanhada de drink/item hero, dias da semana ativos e preço promocional. Usar para divulgar happy hour fixo, brunch de domingo, late-night menu ou qualquer janela temporal recorrente que precisa virar hábito na mente do cliente.

## Psicologia

- **Ancoragem temporal:** horário grande funciona como alarme mental ("às 17h eu lembro desse bar").
- **FOMO de janela fechada:** "só até 19h" ativa urgência sem parecer liquidação agressiva — torna rotina, não crise.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente rosa-neon → roxo (#FF1493 → #7C3AED) OU preto bar (#0A0A0A) premium
- Horário dominante: neon brilhante amarelo (#FFD60A) ou branco (#FFFFFF)
- Drink/item hero: cores naturais com highlight dramático de neon
- Dias da semana ativos: círculos rosa coral (#E94560) preenchidos
- Dias inativos: círculos com borda fina (#FFFFFF 40%)
- CTA: preto sólido com texto branco OU amarelo neon com texto preto

**Tipografia:**
- Horário gigante: Anton condensed OU Druk Wide ultra-bold, 240pt
- Headline "HAPPY HOUR": Montserrat Black, 54pt letter-spacing 0.1em uppercase
- Dias da semana: Inter Black, 20pt uppercase
- Preço promo: Anton condensed, 90pt
- CTA: Inter SemiBold uppercase, 22pt

**Iluminação do produto:** rim light neon rosa/azul nas bordas do copo/prato (estilo bar à noite), key soft 3200K para interior warm. Ice cubes e condensação em highlight. Contact shadow: ângulo 60°, blur 25px, preto 40% com tom levemente roxo (ambient neon).

**Fundo:** gradiente saturado ou preto com leve bokeh circular suave (luzes de bar fora de foco 5% opacidade).

**Saturação:** tudo saturado, neon intencional. Ambiente "festa de quinta à noite".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 15%: Headline "HAPPY HOUR" em caps spaced out
2. Centro-topo (25%): horário GIGANTE "17H – 19H" em Anton condensed ocupando largura quase total
3. Centro-meio: drink hero à esquerda (40% largura) com rim light neon
4. Direita: preço promo grande (ex: "R$ 12") com "de R$ 24" riscado acima
5. Base (15%): row horizontal de 7 círculos (dias) — dias ativos preenchidos rosa, inativos borda branca
6. Rodapé: CTA preto full-width

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: Headline "HAPPY HOUR"
- 12-45%: Horário gigante "17H – 19H" centralizado
- 45-70%: Drink hero centralizado com rim light
- 70-80%: Preço promo + preço riscado
- 80-88%: Row de dias (SEG-DOM circulares)
- 88-95%: CTA

**16:9:** NÃO SUPORTADO. Horário dominante precisa espaço vertical; em 16:9 vira banner de rua sem impacto. Usar F121 se precisa horizontal de promo.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-energy Happy Hour / Promo Time Card ad in {ASPECT_RATIO} aspect ratio for {VENUE_NAME}.

COMPOSITION (horizontal layout):
- Background: saturated gradient from hot {BG_PRIMARY} to electric {BG_SECONDARY} (or {BG_SECONDARY_2} for {BG_STYLE}), subtle bokeh circles at 5% opacity simulating out-of-focus bar lights
- Top (8-20%): headline "{HEADLINE}" in Montserrat Black uppercase with 0.1em letter-spacing, white, centered
- Center-upper (20-45%): MASSIVE time-window "{TIME_WINDOW}" in Anton condensed or Druk Wide ultra-bold, neon {ACCENT} or white, occupying 80% of width, treated as the absolute hero element
- Center-middle (45-70%): Left side (40% width) photorealistic hero of {DRINK_VISUAL} with dramatic neon rim light in pink/cyan along edges, warm 3200K interior lighting, visible condensation on glass, contact shadow 60 degrees 40% opacity with slight purple tint; Right side (45% width) promotional price "{CURRENCY_SYMBOL}{PROMO_PRICE}" in Anton condensed large white/yellow, with "{CURRENCY_SYMBOL}{REGULAR_PRICE}" in smaller {TEXT_MUTED} above with diagonal strike-through
- Lower area (70-85%): horizontal row of 7 circles representing days of the week, active days "{ACTIVE_DAYS}" filled in {ACCENT_2} with white day abbreviation letter inside, inactive days as thin white 40% opacity outlined circles
- Bottom strip (85-95%): full-width rectangular CTA button in {CTA_BG} with white bold text "{CTA_TEXT}"

STYLE:
- Late-night bar / neon signage aesthetic, energetic and scroll-stopping
- Time window is THE hero — everything else supports
- Drink/food item looks cinematic with dramatic rim lighting
- All text elements use solid flat colors with correct spelling mandatory
- Days-of-week row reads instantly as a weekly schedule
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Time window
2. Drink hero with rim light
3. Promo price
4. Headline
5. Days of week row
6. CTA button

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (8-15%): Headline "{HEADLINE}" centered white
- Upper (15-45%): Time window "{TIME_WINDOW}" massive centered, Anton condensed
- Middle (45-72%): Drink hero centered with neon rim light, same lighting specs
- Lower-middle (72-82%): Promo price "{CURRENCY_SYMBOL}{PROMO_PRICE}" + struck-through "{CURRENCY_SYMBOL}{REGULAR_PRICE}"
- Lower (82-90%): Row of 7 day circles
- Bottom (90-95%): CTA full-width black button

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `VENUE_NAME` | sim | — | `"Douravita Bar & Shake"` |
| `HEADLINE` | sim | `"HAPPY HOUR"` | `"RECOVERY HOUR"` / `"BRUNCH WINDOW"` |
| `TIME_WINDOW` | sim | — | `"17H – 19H"` |
| `DRINK_VISUAL` | sim | — | `"frosted tall glass of protein shake with banana slice garnish, creatine dust on rim"` |
| `PRODUCT_CATEGORY` | sim | — | `"beverage"` (beverage/food) |
| `PRODUCT_STYLE` | sim | `"energetic"` | `"energetic"` / `"premium-dark"` / `"playful"` |
| `PROMO_PRICE` | sim | — | `"12"` |
| `REGULAR_PRICE` | sim | — | `"24"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `ACTIVE_DAYS` | sim | — | `"QUI,SEX,SAB"` |
| `BG_STYLE` | sim | `"neon-gradient"` | `"neon-gradient"` / `"premium-black"` |
| `TONE` | sim | `"energetic"` | `"energetic"` / `"premium"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | não | `"GARANTIR MESA"` | `"RESERVAR AGORA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (rotina pós-treino):**
```
Terminou o treino? A Recovery Hour te espera.

Das 17h às 19h, todo dia útil: shake pós-treino com creatina Douravita por R$ 14,90 (de R$ 24,90).

Seg · Ter · Qua · Qui · Sex. Seu ritual pós-academia agora tem horário fixo.
```

**Primary Text — Variação B (FOMO leve):**
```
Uma janela. 2 horas. 40% OFF.

Recovery Hour todo dia útil, 17h-19h. Shake pós-treino Douravita com creatina inclusa por R$ 14,90.

Se você treina e não aproveita, tá perdendo dinheiro e recuperação.
```

**Primary Text — Variação C (direta):**
```
17h - 19h, toda semana.

Shake pós-treino R$ 14,90. Creatina Douravita incluída.

Passa aqui depois do treino.
```

**Título do anúncio (headline):**
- A: `Recovery Hour: shake 14,90`
- B: `17h-19h, seg a sex`
- C: `40% OFF no pós-treino`

## Variações A/B do Formato

1. **V1 — Fundo Preto Premium:** troca gradiente neon por preto + horário em dourado (#C9A961). Perde energia, ganha posicionamento "bar gourmet".
2. **V2 — Sem Preço Riscado:** remove preço original e deixa só preço promo + "DRINK DO DIA". Mais leve, menos promocional, passa melhor em Meta.
3. **V3 — Horário Manuscrito/Neon Sign:** substitui tipografia sans-serif por simulação de letreiro neon real (tubos curvos, brilho). Mais divertido, reforça bar vibe.

## Compliance (BR)

- **CDC + Art. 37:** preço promocional deve ser válido nos dias/horários exibidos. Disclaimer "*válido 17h-19h, dias úteis" deve estar visível.
- **Meta Ads:** se bebida alcoólica, ad será restrito por targeting (18+) e placements. Shake/suco não tem essa restrição.
- **Alcoólicos (se aplicável):** Brasil exige alerta "BEBA COM MODERAÇÃO" de tamanho mínimo — adicionar em pós-processamento.

## Export Specs

- Formato: PNG (preserva nitidez do horário gigante + neon)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F225-{venue-slug}-{horario}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Ícones dos dias da semana (SEG/TER/QUA/QUI/SEX/SAB/DOM) em tipografia limpa
- Logo da marca em miniatura (rodapé)
- Asterisco + disclaimer "*válido somente nos horários indicados"
- URL / short link para reserva
- Selo "BEBA COM MODERAÇÃO" se álcool
- QR code do menu happy hour

## Erros Comuns

1. **Horário pequeno em relação ao produto:** "17H-19H" PRECISA ser o elemento dominante. Se drink ficar maior, formato vira promo genérica sem gancho temporal.
2. **Dias da semana todos ativos:** se é happy hour válido todos os dias, formato perde graça. Destacar 3-5 dias cria exclusividade percebida.
3. **Neon excessivo em produto:** rim light neon é pra borda do copo, não pra comida. Comida com neon = aparência plastificada/falsa.
