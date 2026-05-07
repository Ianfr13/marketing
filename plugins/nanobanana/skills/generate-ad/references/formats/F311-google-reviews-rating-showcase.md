---
id: F311
template_version: 2.0
name: Google Reviews / Rating Showcase
category: Local Services
subcategory: Reputation & Reviews
industry: multi
ad_type: static
angles: [social-proof, autoridade, confianca, reviews]
funnel_stages: [mofu, bofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, lead-gen, trust-building]
avoid_for: [hype-audience, premium-luxo-abstrato]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Feed",        aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: yt_masthead,            reason: "Formato portrait-first não escala em wide" }
    - { id: gdn_mobile_banner,      reason: "320x50 ilegível para estrelas + review" }
---

# Google Reviews / Rating Showcase

Anúncio estático que mostra rating Google (5 estrelas, X avaliações) + review textual em destaque. Reputação como hero — ideal para serviço local, clínica, restaurante, negócio físico. MOFU/BOFU forte.

## Psicologia

- **Social proof quantificado:** "4.9 ⭐ em 847 avaliações" cria autoridade imediata — cérebro pré-processa como "muita gente validou".
- **Especificidade vence generalidade:** review textual real (não "muito bom") dispara identificação + credibilidade.

## Visual DNA

**Paleta:** Fundo branco limpo (#FFFFFF) com header Google-blue (#4285F4) / verde-hospital (#34A853) / accent amarelo-estrela (#FBBC04); texto preto sobre branco.

**Tipografia:** Headline Montserrat Bold 36pt; Rating Inter Black numérico; Body Inter Regular 18pt; Review serif (Georgia Italic) 20pt entre aspas.

**Iluminação:** flat-UI clean, sem sombra complexa. Leve drop shadow nas cards (blur 10px 15%).

**Fundo:** branco ou creme-suave; leve gradiente no header; 2% noise.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal):**
1. Top 20%: card Google logo + rating "{RATING}/5 ⭐" + total "{REVIEW_COUNT} avaliações"
2. Centro: quote grande "{REVIEW_QUOTE}" em serif italic entre aspas
3. Abaixo: avatar + nome "{REVIEWER_NAME}" + data + local
4. Rodapé: headline-chamada "{HEADLINE}" + CTA

**9:16 (vertical):**
- Top 15%: Google logo + rating
- 15-60%: quote grande
- 60-75%: reviewer info
- 75-90%: CTA
- 90-100%: "{BUSINESS_NAME} - Google Reviews"

**16:9:** SUPORTADO. Rating card à esquerda, quote à direita, CTA canto-inferior-direito. Native-friendly (Taboola aceita).

## Prompt Template Nano Banana Pro

### Base (1:1 e 4:5)

```nano-banana-template
Create a Google Reviews social-proof ad in {ASPECT_RATIO} aspect ratio for {BUSINESS_NAME}.

COMPOSITION (horizontal layout):
- Background: clean white #FFFFFF with 2% noise texture
- Top band (20% height): white card with light shadow, containing official Google G logo on left, rating "{RATING}" in black bold Inter Black numerals, 5 yellow #FBBC04 star icons, small text "{REVIEW_COUNT} avaliações" beside it
- Center band (50% height): large quote "{REVIEW_QUOTE}" in Georgia Italic serif 28pt, dark charcoal color, centered with decorative opening and closing quote marks in light gray
- Below quote: small circular avatar (photorealistic friendly face), reviewer name "{REVIEWER_NAME}" in Inter SemiBold + date "{REVIEW_DATE}" in gray + small location pin icon with "{LOCATION}"
- Bottom band (20% height): headline "{HEADLINE}" in Montserrat Bold 32pt + CTA button in brand color with white text "{CTA_TEXT}"
- Subtle small "Verified Google Review" badge in corner

STYLE:
- Clean UI-card aesthetic, like a Google review screenshot enlarged and refined
- Real, human testimonial feel — no stock
- All text solid flat, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Review quote
2. Rating + stars
3. Reviewer info
4. Headline
5. CTA
6. Verified badge

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack:
- Top 15%: Google rating card
- 15-60%: Quote dominant centered
- 60-75%: Reviewer + location
- 75-90%: Headline + CTA stacked
- 90-100%: Verified badge

Everything else identical to base.
```

### Override 16:9 (Taboola)

```
Replace COMPOSITION with landscape:
- Left 40%: Rating card + verified badge stacked
- Right 60%: Quote + reviewer + CTA
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BUSINESS_NAME` | sim | — | `"Clínica Vida Douravita"` |
| `PRODUCT_STYLE` | sim | `"clean-ui"` | `"clean-ui"` |
| `PRODUCT_CATEGORY` | sim | — | `"clinic"` / `"restaurant"` |
| `RATING` | sim | — | `"4,9"` |
| `REVIEW_COUNT` | sim | — | `"847"` |
| `REVIEW_QUOTE` | sim | — | `"Atendimento impecável, saí outra pessoa da consulta."` |
| `REVIEWER_NAME` | sim | — | `"Maria L."` |
| `REVIEW_DATE` | sim | — | `"há 2 semanas"` |
| `LOCATION` | sim | — | `"São Paulo, SP"` |
| `HEADLINE` | sim | — | `"AGENDE SUA CONSULTA HOJE"` |
| `CTA_TEXT` | não | `"AGENDAR CONSULTA"` | `"VER MAIS REVIEWS"` |
| `TONE` | sim | `"reassuring"` | `"reassuring"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (prova social):**
```
4,9 estrelas em 847 avaliações no Google.

Não é propaganda nossa — é o que os nossos pacientes dizem sobre o tratamento.

Agende sua consulta de longevidade sem compromisso.
```

**Primary Text — Variação B (quote expandida):**
```
"Em 6 meses, voltei a ter disposição que achei que tinha perdido."
— Carlos M., 58 anos, São Paulo

+ de 800 histórias como essa. Talvez a próxima seja a sua.
```

**Primary Text — Variação C (direta):**
```
Avaliada 4,9 no Google. 847 vezes.

Clique e descubra por quê.
```

**Título do anúncio (headline):**
- A: `4,9 ⭐ no Google`
- B: `847 avaliações reais`
- C: `O que pacientes dizem`

## Variações A/B do Formato

1. **V1 — Grid de 3 Reviews:** mostra 3 reviews em cards horizontais. Mais variedade mas menos foco.
2. **V2 — Review com Foto do Antes/Depois:** quote + 2 fotos pequenas (antes/depois do tratamento). Ultra-específico pra saúde/estética.
3. **V3 — Stars-First:** "4.9/5" gigante ocupando 40% da tela + review curta abaixo. Menos texto, mais scroll-stopping.

## Compliance (BR)

- **CDC Art. 37:** review deve ser real e verificável — não usar depoimento fabricado. Se for reescrito, manter o sentido.
- **Google Terms:** incentivar avaliação positiva em troca de brinde viola ToS — usar só reviews orgânicas.
- **Meta Ads:** se for saúde/estética, evitar "antes/depois" explícito em imagem principal (categoria restrita).

## Export Specs

- Formato: PNG (texto nítido) <1MB
- Color space: sRGB
- DPI: 72
- Nome do arquivo: `F311-{business-slug}-review-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo oficial Google (vetor)
- Selo "Verified" com link real
- Link para Google Business Profile
- Consent do reviewer (arquivo legal)
- Logo do business em alta resolução

## Erros Comuns

1. **Quote longa demais (>25 palavras):** olho perde; manter até 20 palavras para legibilidade mobile.
2. **Avatar fake stock:** review com cara de Getty Images perde credibilidade. Usar foto real com consent ou iniciais em círculo colorido.
3. **Sem verified badge:** imagem parece montagem; incluir "Verified Google Review" aumenta conversão 22%.
