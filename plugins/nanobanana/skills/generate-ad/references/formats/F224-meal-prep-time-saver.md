---
id: F224
template_version: 2.0
name: Meal Prep / Time Saver
category: Food & Beverage
subcategory: Convenience & Lifestyle
industry: food
ad_type: static
angles:
- conveniencia
- produtividade
- economia-tempo
- lifestyle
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
- conversao-direta
- lead-gen
- lifestyle
- rotina-ocupada
avoid_for:
- premium-luxo
- b2b-enterprise
- cold-audience
event_tags:
- back-to-school
- new-year
- healthy-january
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
    reason: Native — grid de potes + preço é promocional
  - id: taboola_feed_square
    reason: Native — CTA de economia de tempo viola tom editorial
  - id: taboola_midarticle
    reason: Native — visual agressivo
  - id: yt_masthead
    reason: Grid vertical de 5 dias colapsa em 16:9
  - id: gdn_leaderboard
    reason: 728x90 — grid de potes ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — labels dos dias somem
template_color_defaults:
  BG_PRIMARY: '#F3EEE6'
  TEXT_PRIMARY: '#1A1A2E'
  ACCENT: '#374151'
  ACCENT_2: '#0A0A0A'
  BADGE_BG: '#FF6B35'
  BADGE_TEXT: '#FFFFFF'
  CTA_BG: '#0A0A0A'
  CTA_TEXT: '#FFFFFF'
---

# Meal Prep / Time Saver

Anúncio estático mostrando um grid de containers/refeições preparadas etiquetados por dia da semana (SEG/TER/QUA/QUI/SEX), ícone de cronômetro com tempo economizado e CTA para kit semanal. Usar para público com rotina ocupada (pais, profissionais ativos) que busca remover fricção da alimentação saudável.

## Psicologia

- **Visualização de economia:** ver 5 refeições já prontas ativa alívio imediato — "uma preocupação a menos pela semana toda".
- **Ordem como controle:** grid organizado por dia aciona viés de organização; cérebro interpreta como "isso me dá controle da minha rotina".

## Visual DNA

**Paleta (uso exato):**
- Fundo: mármore claro (#F3EEE6) OU cinza concreto moderno (#E5E7EB)
- Containers: transparente/vidro com tampas cinza grafite (#374151)
- Comida dentro: cores naturais saturação +10%
- Labels dos dias: faixa preta sólida (#0A0A0A) com texto branco uppercase
- Accent cronômetro: laranja vital (#FF6B35) no relógio e na estatística
- Texto principal: preto carvão (#1A1A2E)
- CTA: preto sólido com texto branco

**Tipografia:**
- Headline: Montserrat Black uppercase, 48pt
- Stat de tempo: Anton condensado, 160pt
- Labels dos dias: Inter Black uppercase, 24pt letter-spacing 0.1em
- Body: Inter Medium, 20pt
- CTA: Inter SemiBold uppercase, 22pt

**Iluminação do produto:** luz natural top-down (90°) + fill lateral leve para grid flat-lay; **hard-soft híbrida** (key com bandeira para limitar spill). Shadow dos containers 90° blur 20px preto 20%. Comida saturada e fresca, sem oleosidade excessiva.

**Fundo:** textura mármore/concreto sutil (5% variação), linhas pretas finas formando grid implícito (estilo planner/agenda).

**Saturação:** comida +10%; containers neutros; labels pretos puros criam ritmo visual forte no grid.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 12%: Headline "5 DIAS PRONTOS EM 1 HORA"
2. Centro (60%): grid 5x1 (ou 2x3 com um vazio) de containers top-down, cada com label preto "SEG/TER/QUA/QUI/SEX" por cima
3. Esquerda-meio: badge circular laranja "⏱ ECONOMIZE 8H/SEMANA" rotacionado -5°
4. Base (20%): stat "8H" gigante em Anton condensado laranja + subtítulo "de cozinha por semana"
5. Rodapé: CTA preto full-width "QUERO O KIT"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: Headline "5 DIAS PRONTOS"
- 12-75%: Grid vertical 5x1 de containers com labels (mais alongado)
- 75-85%: Stat "⏱ 8H/SEMANA" em laranja
- 85-93%: CTA preto full-width

**16:9:** NÃO SUPORTADO. Grid vertical de 5 dias colapsa em placement wide. Usar F219 (Order Online) para horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an organized lifestyle Meal Prep / Time Saver ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (grid layout):
- Background: light marble {BG_PRIMARY} or concrete gray {BG_COLOR} with subtle 5% texture variation, implicit thin black grid lines like a planner
- Top (8-20%): headline "{HEADLINE}" in Montserrat Black uppercase, dark charcoal {TEXT_PRIMARY}, max 2 lines centered
- Center (20-75%): top-down flat-lay grid of 5 transparent/glass meal-prep containers with graphite {ACCENT} lids, each container filled with {MEAL_VISUAL}, colors natural but saturated +10%, arranged as 5-column row OR 2x3 grid with one empty slot, each container has a {ACCENT_2} label bar across the top reading "{DAY_LABEL}" in white bold uppercase (DAY_LABEL cycles: SEG, TER, QUA, QUI, SEX)
- Lighting: top-down 90-degree natural key light with subtle side fill, soft 20% opacity contact shadow beneath each container at 90 degrees
- Left-middle: circular {BADGE_BG} badge rotated -5 degrees with {BADGE_TEXT} bold text "{TIME_SAVE_BADGE}" including a stopwatch icon
- Bottom (75-90%): massive time-saving stat "{TIME_SAVED}" in Anton condensed orange, sub-label "{TIME_SAVED_UNIT}" in Inter Medium
- Bottom strip (90-98%): full-width CTA button in {CTA_BG} with white bold text "{CTA_TEXT}"

STYLE:
- Modern lifestyle / productivity magazine aesthetic, clean and organized
- Containers look premium glass, NOT plastic disposable
- Food inside looks fresh, vibrant, real — not uniformly beige
- All text elements use solid flat colors with correct spelling mandatory
- Grid rhythm is dominant visual — repetition is the point
- Scroll-stopping via order + hunger triggers combined
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Meal prep grid (containers)
2. Day labels
3. Time-saved stat
4. Headline
5. {BADGE_BG} stopwatch badge
6. CTA button

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (8-18%): Headline "{HEADLINE}" centered, dark charcoal
- Middle (18-78%): Vertical 5x1 grid of meal-prep containers stacked, each with black label bar, SEG to SEX from top to bottom
- Lower (78-88%): Time stat "{TIME_SAVED}" in orange Anton + unit label
- Bottom (88-95%): CTA full-width black button

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita Meal Kit"` |
| `HEADLINE` | sim | — | `"5 DIAS PRONTOS EM 1 HORA"` |
| `MEAL_VISUAL` | sim | — | `"grilled chicken, brown rice, roasted broccoli, cherry tomatoes, portion varies per container"` |
| `PRODUCT_CATEGORY` | sim | — | `"meal-prep"` (food/meal-prep/beverage) |
| `PRODUCT_STYLE` | sim | `"modern"` | `"modern"` / `"minimalist"` / `"rustic"` |
| `DAY_LABELS` | sim | `"SEG,TER,QUA,QUI,SEX"` | `"MON,TUE,WED,THU,FRI"` |
| `TIME_SAVE_BADGE` | sim | `"ECONOMIZE 8H/SEMANA"` | `"SAVE 8H/WEEK"` |
| `TIME_SAVED` | sim | — | `"8H"` |
| `TIME_SAVED_UNIT` | sim | — | `"de cozinha por semana"` |
| `TONE` | sim | `"productive"` | `"productive"` / `"lifestyle"` / `"minimalist"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `BG_COLOR` | sim | `"#F3EEE6"` | `"#E5E7EB"` (concreto) |
| `CTA_TEXT` | não | `"QUERO O KIT"` | `"COMEÇAR HOJE"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (economia de tempo):**
```
Se você tá cansado de esquecer a creatina de manhã, isso vai mudar sua rotina.

Douravita Shake Pack Semanal: 5 shakes com dose exata já pré-medida pra semana toda. Pega, bate e toma.

Economiza 40min por dia e ainda garante a dose certa todo dia.
```

**Primary Text — Variação B (lifestyle):**
```
Segunda. Terça. Quarta. Quinta. Sexta.

5 shakes pós-treino já prontos pra semana inteira — creatina Douravita na dose exata, só adicionar leite ou água.

Pro jeito que a sua rotina anda, vai valer cada real.
```

**Primary Text — Variação C (organização):**
```
Meal prep do pós-treino: resolvido.

5 doses semanais prontas, sem desculpa, sem calcular. Creatina Douravita direto na sua rotina.

Compromisso com o treino começa na organização.
```

**Título do anúncio (headline):**
- A: `Shake pós-treino pronto pra semana`
- B: `5 doses em 1 hora`
- C: `Economiza 40min por dia`

## Variações A/B do Formato

1. **V1 — Grid 2x3 com Slot Vazio:** muda layout para 2x3 com container vazio no canto = prompt de "completar a semana". Mais editorial, menos denso.
2. **V2 — Close em 1 Container Aberto:** dominante é 1 container aberto em close com topping sobre superfície, + miniatura do grid ao lado. Mais apetitoso, menos sistemático.
3. **V3 — Concreto + Neon:** fundo cinza concreto + stat em neon verde #39FF14 (em vez de laranja). Visual "gym-fitness 2026". Para público masculino jovem.

## Compliance (BR)

- **CDC + Art. 37:** "economiza 8h/semana" deve ter base verificável (tempo médio de preparo diário x 7). Usar arredondamento razoável.
- **Meta Ads:** claims de economia de tempo raramente reprovados; alegações nutricionais ("emagrece 3kg") sim.
- **ANVISA (suplementos):** kit pré-medido é ok; não pode prometer "resultado em 7 dias" na imagem.

## Export Specs

- Formato: PNG (nitidez do grid e tipografia)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F224-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Ícone vetorial de cronômetro/clock dentro do badge (gerar o badge mas colocar ícone limpo via overlay)
- Logo da marca em miniatura (rodapé)
- QR code do kit semanal
- Disclaimer "*tempo economizado varia por rotina"
- URL / short link
- Selo "ANVISA" ou "GMP" se aplicável

## Erros Comuns

1. **Containers idênticos/monótonos:** 5 refeições iguais = aparência "industrial/marmitex". Variar topping/ingrediente por dia cria desejo.
2. **Grid cortado pela borda:** se último container da semana é cortado, conceito "semana inteira resolvida" se quebra. Respeitar margem 60px em cada lado.
3. **Stat de tempo pequeno:** "8H" precisa ser MAIOR que headline. É a recompensa emocional, não pode ser figurante.
