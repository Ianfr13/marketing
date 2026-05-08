---
id: F370
template_version: 2.0
name: Hyperbolic Discounting / Instant Gratification
category: Psychology, Viral & Trends
subcategory: Time Preference & Now Framing
industry: multi
ad_type: static
angles:
- instant-gratification
- same-day
- immediate-value
- now-bias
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
- same-day-delivery
- impulse
- flash-sale
avoid_for:
- considered-purchase
- high-ticket
- b2b-enterprise
event_tags:
- flash-sale
- same-day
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
    reason: Native — CTA now-driven viola padrão editorial
  - id: taboola_midarticle
    reason: Native — urgência imediata parece promoção
  - id: yt_masthead
    reason: 16:9 — formato vertical-first perde hierarquia
  - id: gdn_leaderboard
    reason: 728x90 — benefício imediato + CTA não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — pequeno demais
  - id: fb_right_column
    reason: Low-res desktop — impacto imediato quebra
template_color_defaults:
  BG_PRIMARY: '#00C853'
  BG_SECONDARY: '#0066FF'
  ACCENT: '#FFD60A'
  TEXT_PRIMARY: '#FFD60A'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, slight forward tilt
  as if arriving toward viewer, bright frontal key light, short hard drop shadow at
  30 degrees
template_text_defaults:
  ACCENT: '#F59E0B'
  BG_SECONDARY: '#0F172A'
  CONTEXT_HEADLINE: AGORA OU DEPOIS?
  DEADLINE_MICROCOPY: começa hoje, sente em 30 dias
  ENERGY_COLOR: '#FACC15'
  TEMPORAL_WORD: AGORA
  TEXT_PRIMARY: '#FFFFFF'
---

# Hyperbolic Discounting / Instant Gratification

Anúncio estático que enfatiza o benefício IMEDIATO — "hoje", "em 2h", "chegando amanhã", "sinta em 30 dias". Explora a preferência irracional do cérebro por recompensa agora vs. depois. Usar para same-day delivery, teste rápido, efeito de curto prazo.

## Psicologia

- **Hyperbolic Discounting:** o cérebro desconta enormemente recompensas futuras — "R$ 10 hoje" pesa mais que "R$ 15 em 30 dias".
- **Present Bias:** palavras como "agora", "hoje", "imediato" ativam sistema dopaminérgico de recompensa antecipada.

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde vivo (#00C853) OU azul elétrico (#0066FF) — cor-energia associada a velocidade
- Texto principal: branco puro (#FFFFFF)
- Destaque do "AGORA" / "HOJE": amarelo impacto (#FFD60A) em caixa alta
- CTA: amarelo sólido com texto preto, ou preto com texto branco
- Relógio/ícone temporal: branco com linhas finas 2px

**Tipografia:**
- Palavra-chave temporal (AGORA/HOJE): ultra-bold condensada (Impact, Anton) — maior elemento
- Headline contexto: Inter Bold caixa alta
- Body: Inter SemiBold
- CTA: Inter Bold caixa alta

**Iluminação do produto:** key light frontal brilhante, style "retail shelf". Specular forte mas não exagerado. Drop shadow curta: 30°, blur 10px, 40% opacidade — produto parece "chegando, presente".

**Fundo:** cor saturada sólida ou gradiente suave entre 2 tons da mesma família (verde escuro → verde claro). 3% noise.

**Saturação:** alta no fundo e na palavra-chave temporal. Produto em saturação natural.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Palavra-chave temporal GIGANTE no topo (ocupa 25% da altura): "AGORA", "HOJE", "EM 2H"
2. Headline contexto logo abaixo em 1-2 linhas: "receba hoje · pague depois" etc.
3. Produto hero centralizado levemente inclinado, "voando" em direção ao leitor
4. Ícone temporal (relógio, raio, seta) sobre o produto como accent
5. CTA amarelo na base: "PEDIR AGORA" ou "GARANTIR HOJE"
6. Microcopy de prazo: "Pedidos até 16h — entrega hoje"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-30%: Palavra-chave temporal dominante
- 30-40%: Headline contexto
- 40-75%: Produto hero centralizado com ícone temporal
- 75-90%: CTA
- 90-100%: microcopy de prazo

**16:9:** NÃO SUPORTADO. A urgência temporal precisa de hierarquia vertical para impacto. Usar F125 (Price-Drop Banner Horizontal) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-energy Instant Gratification ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (now-focused energetic layout):
- Background: saturated vivid {ENERGY_COLOR} (e.g., {BG_PRIMARY} or electric {BG_SECONDARY}), subtle 2-tone gradient within the same family, 3% film grain, feels fast and fresh
- Top 30%: massive temporal keyword "{TEMPORAL_WORD}" (e.g., "AGORA", "HOJE", "EM 2H") in white ultra-bold condensed sans-serif (Impact/Anton style), all caps, occupying up to 25% of canvas height, slight motion-forward tilt 4 degrees
- Just below temporal keyword: context headline "{CONTEXT_HEADLINE}" in white Inter Bold caps, 1-2 lines
- Middle (40-75%): {HERO_SCENE}
- Accent element near product: a small {ACCENT} icon of a clock, a lightning bolt, or an arrow — indicating speed
- Bottom 15%: prominent CTA rectangular button with {TEXT_PRIMARY} fill and black bold uppercase text "{CTA_TEXT}", rounded corners 8px
- Bottom 5%: white small microcopy "{DEADLINE_MICROCOPY}" (e.g., "Pedidos até 16h — entrega hoje")

STYLE:
- High-energy, retail-shelf bright, feels like express delivery branding
- All text with correct spelling mandatory, solid flat colors
- Product feels arriving NOW, not distant
- Readable at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Temporal keyword
2. Product hero
3. Context headline
4. CTA
5. Deadline microcopy (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (0-30%): Temporal keyword "{TEMPORAL_WORD}" dominant
- 30-40%: Context headline
- 40-75%: Product hero with temporal accent icon
- 75-90%: CTA button full-width yellow
- 90-100%: deadline microcopy

Everything else (palette, energy, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar tilted forward, gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"bold"` | `"bold"` / `"energetic"` / `"retail"` |
| `ENERGY_COLOR` | sim | `"vivid green #00C853"` | `"electric blue #0066FF"` / `"vibrant orange #FF6B00"` |
| `TEMPORAL_WORD` | sim | — | `"HOJE"` / `"AGORA"` / `"EM 2H"` |
| `CONTEXT_HEADLINE` | sim | — | `"Receba hoje. Pague em 30 dias."` |
| `CTA_TEXT` | sim | `"PEDIR AGORA"` | `"GARANTIR HOJE"` |
| `DEADLINE_MICROCOPY` | sim | — | `"Pedidos até 16h — entrega hoje em SP"` |
| `TONE` | sim | `"energetic"` | `"energetic"` / `"urgent"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (agora literal):**
```
Peça até 16h e recebe HOJE. 🚀

✅ Creatina Douravita 300g
✅ Entrega same-day em SP, RJ e BH
✅ Pague em 30 dias (sem juros)

Começar amanhã depende de clicar agora.
```

**Primary Text — Variação B (recompensa imediata):**
```
Não é pra daqui 2 semanas. É pra HOJE.

A gente entrega a creatina no mesmo dia (SP/RJ/BH) pra você começar a rotina antes do fim de semana.

Pedidos até 16h.
```

**Primary Text — Variação C (playful):**
```
Aquela coisa de "quando sobrar tempo eu começo"?
Desculpa, mas "sobrar" nunca vem.

Peça a creatina agora → recebe hoje → começa amanhã.
3 cliques resolvem.
```

**Título do anúncio (headline):**
- A: `Receba hoje, começa amanhã`
- B: `Same-day delivery · SP/RJ/BH`
- C: `Até 16h · na sua casa hoje`

## Variações A/B do Formato

1. **V1 — Azul elétrico:** troque fundo por #0066FF — percepção "tech-fast" (estilo delivery app). Funciona melhor para audiência urbana 25-40.
2. **V2 — Countdown visual:** adicione um círculo progresso vazio + número de horas restantes ("4h RESTANTES"). Aumenta urgência literal.
3. **V3 — Foco em velocidade do efeito (não da entrega):** trocar "entrega hoje" por "sinta em 30 dias" — mesmo framing de imediatismo, para produtos sem logística rápida.

## Compliance (BR)

- **CDC Art. 30:** promessa de entrega same-day VINCULA contrato — se não entregar, é descumprimento. Só anunciar onde realmente entrega.
- **Meta Ads:** "entrega imediata" dispara revisão se não for real — comprovação logística nos termos.
- **Produto saúde (Douravita):** "sinta em 30 dias" é alegação de efeito — precisa ter base científica (creatina tem; prometer resultado rápido para produto com evidência fraca é propaganda enganosa).

## Export Specs

- Formato: PNG (preferido — cor saturada sem banding) ou JPG 95% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F370-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay:
- Seta/ícone dentro do CTA
- QR code
- Logo da marca em miniatura
- Termos legais / áreas de entrega (*consulte condições)
- URL / short link
- Selos regulatórios (ANVISA)
- Countdown timer real

## Erros Comuns

1. **Promessa temporal irreal:** "entrega em 2h" sem operação logística = reclamação e ban de conta.
2. **Palavra-chave temporal ambígua:** "breve" ou "em breve" não dispara o viés — precisa ser específico ("HOJE", "2H", "AMANHÃ").
3. **Produto sem relação com imediatismo:** suplementos com efeito em 3 meses mentir sobre "HOJE você sente" → propaganda enganosa.
