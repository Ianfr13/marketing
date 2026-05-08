---
id: F125
template_version: 2.0
name: UGC Screenshot Collage
category: E-Commerce & DTC
subcategory: Social Proof
industry: multi
ad_type: static
angles:
- prova-social
- ugc
- testimonial
- authenticity
- peer-validation
funnel_stages:
- tofu
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- brand-awareness
- conversao-direta
- social-proof
- retargeting
- launch
avoid_for:
- b2b-enterprise
- ultra-premium-luxo
- zero-reviews
event_tags:
- launch
- anniversary
- milestone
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
    reason: Native — collage de screenshots parece visual editorial de redes sociais, fora do formato native
  - id: taboola_feed_square
    reason: Native — texto de testimonial denso reprova CTR editorial
  - id: taboola_midarticle
    reason: Native — visual de UGC se confunde com post orgânico
  - id: yt_masthead
    reason: 16:9 — collage vertical não se adapta a wide, screenshots ficam pequenos
  - id: gdn_leaderboard
    reason: 728x90 — screenshots ilegíveis em banner estreito
  - id: gdn_mobile_banner
    reason: 320x50 — texto de review impossível de ler
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop — perde a textura 'social' dos screenshots
template_color_defaults:
  BG_PRIMARY: '#FAFAF7'
  BG_PRIMARY_2: '#25D366'
  BG_PRIMARY_3: '#DCF8C6'
  ACCENT: '#EE4D2D'
  ACCENT_2: '#1DA1F2'
  ACCENT_3: '#FEF08A'
  TEXT_PRIMARY: '#FFB800'
  BADGE_TEXT: '#FFFFFF'
  CTA_TEXT: '#FFFFFF'
---

# UGC Screenshot Collage

Anúncio estático composto por múltiplos screenshots reais (ou simulados) de mensagens WhatsApp/DM, comentários Instagram, avaliações Shopee/Mercado Livre e tweets, organizados em collage sobreposto. Converte muito bem em audiência fria porque o formato não parece "anúncio", parece prova orgânica.

## Psicologia

- **Prova social por agregação:** ver 5-7 vozes independentes elogiando o produto dispara o viés de consenso — "se tanta gente aprova, deve funcionar".
- **Credibilidade por autenticidade visual:** screenshots de apps conhecidos (WhatsApp verde, Instagram gradient, Shopee laranja) aumentam a confiança porque o cérebro reconhece o contexto como "real" antes de ler o conteúdo.

## Visual DNA

**Paleta (uso exato):**
- Fundo base: off-white (#FAFAF7) com textura paper levíssima, ou gradiente pastel quente (#FEF3C7 → #FDE68A)
- WhatsApp screenshot: verde #25D366 com bolha #DCF8C6
- Instagram comment: gradient #833AB4 → #E1306C no avatar, texto branco sobre escuro ou texto escuro sobre claro
- Shopee/ML review: laranja #EE4D2D ou amarelo #FFC107 com estrelas douradas #FFB800
- Twitter/X screenshot: fundo branco, texto preto, checkmark azul #1DA1F2
- Destaques/highlights: amarelo marcador (#FEF08A) em trechos de texto
- Headline central: preto sólido (#0A0A0A)

**Tipografia:**
- Texto dos screenshots: fontes nativas simuladas (SF Pro, Helvetica, Roboto) — essencial para parecer real
- Headline central (sobre collage): Montserrat Black caixa alta, 32-40pt
- Sub-headline: Inter SemiBold
- CTA: Montserrat Bold caixa alta

**Iluminação:** screenshots como se fossem printados em papel — sombra sutil sob cada card a 45°, blur 12px, preto 15% opacidade, dando aparência de "cards colados". Sem iluminação dramática.

**Fundo:** textura de papel sutil (5% noise + leve grão) para reforçar a sensação de collage físico. Opcionalmente, pode ter leve rotação aleatória (-3° a +3°) em cada screenshot para efeito "colados à mão".

**Saturação:** cores dos apps mantidas exatas (brand colors reais); collage levemente dessaturado (-10%) no fundo para que os screenshots saltem.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. 5-7 screenshots espalhados em collage sobreposto, cada um com leve rotação (-3° a +3°)
2. Headline central poderosa em 2 linhas (max 6 palavras) no meio do collage, com background sólido ou fundo de fita adesiva: "MAIS DE 12 MIL CLIENTES"
3. Estrelas douradas (★★★★★) flutuando perto de alguns screenshots
4. Subheadline abaixo da headline (1 linha): "Veja o que falam"
5. CTA na base
6. Opcional: selo circular canto superior "+12.000 reviews"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-20%: Headline grande centralizada
- 20-80%: Collage de screenshots empilhados verticalmente (3-5 visíveis), com overlap e rotação leve — alguns parcialmente visíveis nas bordas
- 80-92%: CTA retangular full-width
- 92-100%: Selo de total de reviews (fora safe zone — ok perder)

**16:9:** NÃO SUPORTADO. Formato wide força screenshots em fila horizontal, quebrando a sensação de collage orgânico. Usar F131 (Best Seller / Social Proof Rank) para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an authentic UGC Screenshot Collage ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: off-white paper texture {BG_PRIMARY} with 5% subtle noise grain for handmade collage feel
- Scattered across the frame: {SCREENSHOT_COUNT} realistic screenshot cards overlapping each other with slight rotation between -3 and +3 degrees each:
  1. WhatsApp chat screenshot: green header {BG_PRIMARY_2}, green chat bubble {BG_PRIMARY_3} containing short customer message "{TESTIMONIAL_1}", timestamp, profile name "{REVIEWER_1}"
  2. Instagram comment screenshot: gradient avatar circle, username "@{HANDLE_2}", comment text "{TESTIMONIAL_2}", small heart icon
  3. Shopee/Mercado Livre review card: orange accent {ACCENT}, 5 gold stars ★★★★★, reviewer name "{REVIEWER_3}", review text "{TESTIMONIAL_3}"
  4. Twitter/X post screenshot: white card, bold name "{REVIEWER_4}" with blue verified checkmark {ACCENT_2}, handle @{HANDLE_4}, tweet text "{TESTIMONIAL_4}"
  5. Another WhatsApp or SMS screenshot with short text "{TESTIMONIAL_5}"
- Each screenshot card has subtle drop shadow at 45 degrees 12px blur 15% opacity, giving the feel of paper cutouts
- Small highlighter-yellow strokes {ACCENT_3} underline the strongest phrases in a couple of the screenshots
- Center of the frame: bold uppercase headline "{HEADLINE}" in Montserrat Black dark, 2 lines max, placed over a clean white rectangle or strip of masking-tape graphic so it stays readable above the collage
- Near the headline: floating 5-star cluster in {TEXT_PRIMARY}
- Just below headline: subheadline "{SUBHEADLINE}" in Inter SemiBold medium gray
- Bottom center: solid black CTA button with white uppercase bold text "{CTA_TEXT}", clean rounded rectangle
- Optional top-right corner: small circular badge "{REVIEW_COUNT_BADGE}" in black with {BADGE_TEXT} text

STYLE:
- Authentic handmade collage feel, as if screenshots were printed and taped onto paper
- Each app screenshot must look like the real app (correct colors, correct layout for that platform)
- Typography inside screenshots uses the native app font style (WhatsApp, Instagram, Twitter defaults)
- Only very subtle lighting — this is flat paper-on-paper, not a studio shot
- Headline typography is bold and modern, contrasts with the casual collage
- All text correctly spelled and legible at thumbnail size
- Commercial photography polish combined with organic social-media authenticity
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Central headline
2. Star cluster
3. At least 3 screenshots (WhatsApp + Instagram + Shopee/ML)
4. CTA button
5. Additional screenshots
6. Review count badge (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): Headline "{HEADLINE}" centered in bold black on white strip
- Middle (20-80%): Vertical cascade of 3-5 screenshot cards, each rotated slightly, overlapping the one above. Order top-to-bottom: WhatsApp chat → Instagram comment → Shopee 5-star review → Twitter/X tweet → another short message
- Star cluster floating between screenshots
- Lower (80-92%): Full-width black CTA button with white text "{CTA_TEXT}"
- Bottom (92-100%): Small review count badge "{REVIEW_COUNT_BADGE}"

Everything else (style, screenshot detail, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"authentic"` | `"authentic"` / `"premium"` |
| `SCREENSHOT_COUNT` | sim | `"5"` | `"5"` / `"6"` / `"7"` |
| `TESTIMONIAL_1` | sim | — | `"Chegou rapidão e já to sentindo diferença na 2a semana!"` |
| `REVIEWER_1` | sim | — | `"Marina L."` |
| `TESTIMONIAL_2` | sim | — | `"Recomendo muuuito essa creatina"` |
| `HANDLE_2` | sim | — | `"rafa.treina"` |
| `TESTIMONIAL_3` | sim | — | `"Qualidade top, embalagem reforçada"` |
| `REVIEWER_3` | sim | — | `"Paulo S."` |
| `TESTIMONIAL_4` | sim | — | `"Finalmente uma creatina brasileira que não faz corpo mole."` |
| `REVIEWER_4` | sim | — | `"Dr. Felipe Almeida"` |
| `HANDLE_4` | sim | — | `"drfelipecreatina"` |
| `TESTIMONIAL_5` | sim | — | `"pq ngm falou antes kkk"` |
| `HEADLINE` | sim | — | `"MAIS DE 12 MIL\nCLIENTES APROVAM"` |
| `SUBHEADLINE` | não | `"Veja o que estão falando"` | `"Reviews verificados"` |
| `REVIEW_COUNT_BADGE` | não | `"+12.000 avaliações"` | `"4.9/5 estrelas"` |
| `CTA_TEXT` | não | `"QUERO TESTAR"` | `"VER AVALIAÇÕES"` / `"COMPRAR AGORA"` |
| `TONE` | sim | `"authentic"` | `"authentic"` / `"hyped"` / `"premium-trust"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (consenso social):**
```
Não é só a gente que fala. 💬

+12.000 clientes já testaram a Creatina Douravita — e essa foi a reação deles.

Se tanta gente tá aprovando, talvez valha a pena pra você também.

Dá uma olhada nas reviews 👇
```

**Primary Text — Variação B (curiosidade + autoridade):**
```
Dr. Felipe, Marina, Paulo, Rafaela — o que eles têm em comum?

Todos compraram a Creatina Douravita nas últimas semanas. E todos falaram a mesma coisa.

Confere nos prints.
```

**Primary Text — Variação C (playful/curto):**
```
A gente podia ficar falando bonito. 🤷

Mas é mais fácil deixar quem já comprou falar por nós.

Lê os prints.
```

**Título do anúncio (headline):**
- A: `+12.000 clientes aprovam`
- B: `Veja o que falam da Creatina`
- C: `Reviews reais, sem filtro`

## Variações A/B do Formato

1. **V1 — Dark Mode Screenshots:** collage em fundo dark #0A0A0A com screenshots em dark mode (WhatsApp dark, Instagram dark). Percebido como "moderno/tech" — use para audiência mais jovem.
2. **V2 — Foco em 1 Review Gigante:** substitua collage por 1 screenshot central gigante (WhatsApp ou Twitter longo) com outros 2-3 menores ao redor. Melhor quando há 1 review super forte.
3. **V3 — Mural com Emojis:** adicione emojis flutuantes (🔥 💪 ❤️) entre os screenshots, estilo "mural de reações". CTR maior em audiência fria mais jovem.

## Compliance (BR)

- **CDC + Art. 37:** testimonials precisam ser reais — não inventar reviewers fictícios. Usar cliente real com autorização ou deixar claro "print ilustrativo baseado em review real".
- **Meta Ads:** screenshots que mimetizem apps com alta fidelidade podem ser interpretados como "fake UGC" pelo algoritmo — manter cards com pequenas dessaturações ou watermark "Depoimento de cliente".
- **Produto saúde (Douravita):** reviews não podem conter promessas de cura ou resultado clínico ("curei X em 30 dias") — filtrar copy. Preferir vagas ("me sinto melhor", "vale a pena").
- **LGPD:** obter consentimento expresso de cada reviewer para uso da imagem, nome ou handle. Sem consentimento → anonimizar ou usar iniciais.

## Export Specs

- Formato: PNG (preferido, texto dos screenshots nítido) ou JPG 90% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F125-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- QR code
- Logo da marca em miniatura (rodapé)
- Termos legais em fonte pequena ("*depoimentos reais, resultados individuais")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Screenshots muito limpos/uniformes:** se todos parecem com o mesmo template, o cérebro detecta "criado em Canva". Variar apps, fontes, avatars e pequenas imperfeições (rotação, pontuação coloquial).
2. **Testemunhos longos demais:** screenshots viram "paredão de texto", ninguém lê. Cada card deve ter no máximo 1-2 frases curtas, com highlight amarelo nas palavras-chave.
3. **Ausência de app conhecido:** se os 5 screenshots são todos "cards de review genéricos", perde a âncora de autenticidade. Sempre incluir pelo menos 1 WhatsApp + 1 Instagram/Twitter reconhecíveis.
