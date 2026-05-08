---
id: F501
template_version: 2.0
name: Animal Welfare / Pet Rescue
category: Nonprofit & Causes
subcategory: Animal Welfare & Rescue
industry: multi
ad_type: static
angles:
- empathy
- rescue
- transformation
- emotion
- community
funnel_stages:
- tofu
- mofu
- bofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- donor-acquisition
- adoption-drive
- brand-awareness
- emergency-fund
avoid_for:
- b2b-enterprise
- premium-luxo
- flash-sale
event_tags:
- adopt-a-pet-month
- world-animal-day
- disaster-response
- black-dog-bias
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
    name: Taboola Square Native
    aspect: '1:1'
    pixels: 1080x1080
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native 16:9 — foto de animal precisa de vertical para contato visual
  - id: taboola_midarticle
    reason: Native — mid-article exige sobriedade; empatia animal é chamativa
  - id: yt_masthead
    reason: 16:9 quebra hierarquia do close-up animal
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para nome + foto + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — insuficiente
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop destrói o close-up emocional
template_color_defaults:
  BG_PRIMARY: '#F5F1E8'
  ACCENT: '#2D2A26'
  ACCENT_2: '#C05621'
  ACCENT_3: '#3B82F6'
  CTA_BG: '#2D2A26'
  CTA_TEXT: '#FFFFFF'
---

# Animal Welfare / Pet Rescue

Anúncio estático focado em um animal individual resgatado — close-up em alta resolução com nome, idade e história curta. Estética humanizada: o animal tem identidade, não é estatística. Usar em adoção, doação para abrigos, campanhas de fundo emergencial pós-enchentes/incêndios e conscientização contra abandono.

## Psicologia

- **Efeito vítima identificável:** um animal com nome próprio gera 3x mais doação que "800 animais precisam de ajuda" — o cérebro não escala empatia, precisa de indivíduo.
- **Looking eye contact:** olhos do animal na câmera ativam áreas cerebrais de cuidado parental (oxitocina) — a foto precisa ter contato visual direto, sempre.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white quente #F5F1E8 ou verde-sálvia #A8B5A0
- Texto primário: carvão quente #2D2A26
- Nome do animal: terracota #C05621 ou azul-afeto #3B82F6
- CTA: carvão sólido com texto creme
- Divisor/acento: linha fina color-block

**Tipografia:**
- Nome do animal: serifa editorial quente (Fraunces, Lora Bold, Source Serif Bold)
- Headline: sans-serif humanista (Inter Medium)
- Body: sans-serif regular (Inter, Nunito)
- CTA: sans-serif bold

**Iluminação do animal:** luz natural soft de janela, 45° topo, capturar textura do pelo e brilho nos olhos. Sombra suave (blur 40px, opacidade 15%).

**Fundo:** liso off-white ou verde-sálvia com 4% grain orgânico. O animal é o foco; sem elementos competindo.

**Saturação:** neutra. Pelo e olhos do animal preservados em tom natural. Nome do animal em cor de destaque.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Foto close-up do animal em 55% da largura (esquerda), olhos direto na câmera
2. À direita: kicker small-caps "CONHEÇA" / "ADOTAR · SP"
3. Nome do animal em serifa bold grande (25% da altura)
4. Idade + espécie em linha pequena ("3 anos · SRD fêmea")
5. História curta em 2-3 linhas ("Resgatada em enchente · castrada · pronta pra amar")
6. CTA rectangular: "Quero Conhecê-la" ou "Apadrinhar"
7. Logo do abrigo canto inferior-direito pequeno

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: kicker "ADOTAR · SP"
- 12-55%: foto vertical do animal centralizada com olhar direto
- 55-65%: nome em serifa bold grande
- 65-72%: idade + espécie
- 72-82%: história curta em 2-3 linhas
- 82-92%: CTA full-width
- 96%: logo abrigo

**16:9:** NÃO SUPORTADO. Fotografia de animal precisa de vertical para enfatizar olhar. Para banners wide, usar carousel mostrando múltiplos animais.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an emotional animal-rescue adoption ad in {ASPECT_RATIO} aspect ratio for {CAUSE_NAME} featuring a specific rescued animal named "{ANIMAL_NAME}".

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with subtle 4 percent organic grain, soft matte finish
- Left 55 percent: photorealistic close-up portrait of {ANIMAL_DESCRIPTION}, eyes looking directly at camera with gentle expression, soft window light from top-left at 45 degrees highlighting fur texture and eye catchlight, shallow depth of field with the animal sharp and background slightly blurred, soft drop shadow at 40px blur 15 percent opacity
- Right 40 percent stacked vertically:
  - Top (8 percent): small-caps tracked kicker "{KICKER}" in warm charcoal {ACCENT} sans-serif
 - Animal name "{ANIMAL_NAME}" in large editorial serif bold (Fraunces / Lora Bold / Source Serif Bold style) in terracotta {ACCENT_2} or affection-{ACCENT_3} (whichever {HIGHLIGHT_COLOR}), 25 percent of image height
  - Age and species line "{ANIMAL_AGE_SPECIES}" in warm charcoal sans-serif regular smaller
  - Short story "{ANIMAL_STORY}" in warm charcoal sans-serif regular, 2-3 lines, generous line-height
  - Solid charcoal {CTA_BG} rectangular CTA button with cream text "{CTA_TEXT}"
- Bottom-right corner: small wordmark logo of "{CAUSE_NAME}" in charcoal

STYLE:
- Humanized portrait, magazine-feature polish, animal as individual not statistic
- All text elements use solid flat colors with correct spelling mandatory
- Only the animal portrait has photographic richness; typography stays flat
- Natural color grading, warm tones, preserved fur texture
- Feels like a Humans of New York feature with a four-legged subject
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Animal portrait with eye contact
2. Animal name in serif
3. CTA button
4. Age and species
5. Short story
6. Kicker and logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-18%): small-caps kicker "{KICKER}" centered charcoal
- 18-55%: vertical close-up portrait of animal centered, same window lighting and eye contact
- 55-66%: animal name "{ANIMAL_NAME}" in large serif bold terracotta, centered
- 66-73%: age and species line centered charcoal sans-serif
- 73-83%: short story "{ANIMAL_STORY}" centered, 3 lines max
- 83-92%: full-width charcoal CTA button with cream text
- 96%: small cause logo centered

Everything else (palette, grain, portrait lighting, tone) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CAUSE_NAME` | sim | — | `"Abrigo Douravita Pets"` |
| `ANIMAL_NAME` | sim | — | `"Flora"` |
| `ANIMAL_DESCRIPTION` | sim | — | `"a caramel mixed-breed female dog with soft brown eyes and a slightly tilted head"` |
| `ANIMAL_AGE_SPECIES` | sim | — | `"3 anos · SRD fêmea · 12kg"` |
| `ANIMAL_STORY` | sim | — | `"Resgatada na enchente do Rio Grande do Sul. Castrada, vacinada, amável com crianças."` |
| `KICKER` | sim | `"PARA ADOÇÃO"` | `"ADOTAR · SP"` / `"APADRINHAR"` |
| `HIGHLIGHT_COLOR` | sim | `"#C05621"` | `"#C05621"` / `"#3B82F6"` |
| `CTA_TEXT` | sim | `"Quero Conhecê-la"` | `"Apadrinhar"` / `"Fazer Adoção"` |
| `TONE` | sim | `"humanized"` | `"humanized"` / `"urgent-rescue"` / `"celebratory"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-animal"` | `"nonprofit-animal"` |
| `PRODUCT_STYLE` | sim | `"humanized-portrait"` | `"humanized-portrait"` / `"rescue-photo"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#A8B5A0"` (substitui fundo por verde-sálvia) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (apresentação individual):**
```
Essa é a Flora.

Ela sobreviveu à enchente do Rio Grande do Sul e passou 8 meses se recuperando. Hoje ela está 100% — castrada, vacinada, amável com crianças e outros cães — e procurando uma família.

Se você mora em SP e está pronto pra ter o amor da sua vida em 4 patas, fala com a gente.
```

**Primary Text — Variação B (apadrinhamento):**
```
A Flora já tem o que precisa pra sair daqui feliz: saúde, amor e paciência.

O que ela precisa agora é de um lar — ou, enquanto não acha, de um padrinho/madrinha que banque R$ 80/mês de ração e veterinário.

Padrinhos recebem foto dela todo mês.
```

**Primary Text — Variação C (curto):**
```
Flora · 3 anos · SRD · castrada.

Sobreviveu à enchente. Agora só falta um lar.
```

**Título do anúncio (headline):**
- A: `Flora Está Esperando uma Família`
- B: `Adote ou Apadrinhe a Flora`
- C: `SRD · 3 anos · SP · Pronta pra Amar`

## Variações A/B do Formato

1. **V1 — Fundo Verde-Sálvia:** troque off-white por #A8B5A0. Sensação mais "outdoor nature", adequado para cães que ficam melhor em fundo natural.
2. **V2 — Antes/Depois Resgate:** divida frame em duas fotos — antes (magro, assustado) e depois (saudável, confiante). Amplifica impacto do resgate.
3. **V3 — Grid de 4 Disponíveis:** para abrigos com muitos animais, mosaico 2x2 com nome de cada. CTR menor por animal individual, mas aumenta diversity de interesse.

## Compliance (BR)

- **CDC Art. 37:** todas as informações sobre o animal (idade, saúde, castração) devem ser verdadeiras — adotante pode processar abrigo por dados falsos.
- **Meta Ads:** animais feridos em fotos explícitas violam diretrizes de conteúdo gráfico. Usar "antes" em estado de recuperação, nunca aberto/sangrando.
- **Lei 9.605/98 (Crimes Ambientais):** não usar imagem de maus-tratos em tempo real sem contexto de denúncia oficial.

## Export Specs

- Formato: JPG 92% (fotografia) ou PNG (se houver tipografia sobreposta)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F501-{animal-slug}-{abrigo-slug}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve gerar estes elementos — adicione em overlay:
- Logo oficial do abrigo em vetor
- Selos de ONG (CEBAS, Registros Municipais)
- QR code para formulário de adoção
- Fine print sobre processo de adoção (entrevista, visita, etc.)
- URL curta do perfil individual do animal
- Ícone/flecha do botão CTA

## Erros Comuns

1. **Foto sem contato visual:** perde 60% do impacto emocional. Sempre olhos do animal direto na câmera.
2. **Histórias genéricas ("resgatado da rua"):** quebra individualização. Dar pelo menos 1 detalhe específico (data, local, temperamento).
3. **Mais de 1 animal em close-up:** espalha empatia. Um animal = uma decisão. Se quiser mostrar vários, usar carousel ou grid dedicado.
