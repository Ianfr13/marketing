---
id: F497
template_version: 2.0
name: Gift Donation / In Honor
category: Nonprofit & Causes
subcategory: Gift & Honor Giving
industry: multi
ad_type: static
angles:
- presente
- gifting
- honor
- occasion
- emotion
funnel_stages:
- mofu
- bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- donor-retention
- emotional-connection
- seasonal-gifting
avoid_for:
- cold-audience
- flash-sale
- commodity-retail
- b2b-enterprise
event_tags:
- mothers-day
- fathers-day
- christmas
- birthday-gifting
- end-of-year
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — tom emotivo de gift-card não casa com editorial
  - id: taboola_midarticle
    reason: Native — mid-article exige sobriedade
  - id: yt_masthead
    reason: 16:9 quebra hierarquia do cartão de presente vertical
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para mensagem + cartão
  - id: gdn_mobile_banner
    reason: 320x50 — insuficiente
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop destrói a emoção do formato
template_color_defaults:
  BG_PRIMARY: '#F5E6E0'
  ACCENT: '#8B1E3F'
  TEXT_PRIMARY: '#7C3635'
  ACCENT_2: '#C9A961'
  CTA_BG: '#8B1E3F'
  CTA_TEXT: '#FDF6E3'
---

# Gift Donation / In Honor

Anúncio estático que apresenta a doação como "presente em honra de" — o doador escolhe um ente querido (mãe, avô, professor), faz a doação, e a causa envia um cartão físico/digital personalizado. Visual gift-card premium com embalagem, fita e slot para nome do homenageado. Usar em datas comemorativas e como alternativa a presentes consumistas.

## Psicologia

- **Dupla recompensa emocional:** o doador se sente bem por dar (prosocial boost) e ainda ganha gratidão do homenageado — 2 hits de serotonina por R$ 100 gastos, contra 1 de um presente material.
- **Enquadramento como presente:** "substitua aquela vela que ela nunca usa por uma doação em nome dela" reposiciona a causa dentro do orçamento de presentes (já reservado), e não competindo com caridade.

## Visual DNA

**Paleta (uso exato):**
- Fundo: rosé nude #F5E6E0 ou creme pergaminho #FDF6E3
- Texto primário: terracota escura #7C3635 ou carvão #2D2D2D
- Fita/acento: bordô #8B1E3F ou dourado #C9A961
- Cartão/envelope: branco puro #FFFFFF com sombra suave
- CTA: bordô sólido com texto creme

**Tipografia:**
- Headline: serifa caligráfica (Cormorant, Playfair Display)
- Nome do homenageado: script manuscrita (Allura, Great Vibes)
- Body: serifa regular (Lora, Source Serif)
- CTA: sans-serif (Inter Medium)

**Iluminação do cartão/envelope:** luz soft natural a 30° vinda do topo-esquerda, tipo mesa ao lado de janela. Sombra suave sob o cartão (blur 30px, opacidade 20%).

**Fundo:** rosé nude com textura de papel com 5% grain delicado. Opcional: pétalas, fita, ou pequenos ornamentos botânicos em aquarela dessaturada.

**Saturação:** dessaturada -10% global. Bordô e dourado mantêm riqueza.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Topo: kicker small-caps "UM PRESENTE QUE DURA" em bordô
2. Headline em serifa caligráfica em 2 linhas (ex: "Doe em nome de quem você ama.")
3. Cartão branco fotografado em ângulo sutil (25°) centralizado, com:
   - Fita bordô em volta
   - Script "Em honra de [NOME]" escrito no cartão
   - Pequeno ícone/selo da causa no topo do cartão
4. Abaixo do cartão: subheadline explicativa ("A pessoa homenageada recebe um cartão com sua mensagem")
5. CTA rectangular bordô base: "Criar Meu Presente"
6. Logo da causa canto inferior-direito pequeno

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: kicker em bordô
- 12-28%: headline serifa caligráfica
- 28-65%: cartão branco com fita bordô dominante (maior que em 4:5)
- 65-78%: subheadline explicativa
- 78-88%: CTA full-width
- 96%: logo pequeno

**16:9:** NÃO SUPORTADO. Formato depende da composição vertical do cartão de presente. Para wide, usar F491 (Tribute).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an elegant "gift donation in honor" nonprofit ad in {ASPECT_RATIO} aspect ratio for {CAUSE_NAME}.

COMPOSITION (horizontal layout):
- Background: warm rose nude {BG_PRIMARY} with subtle 5 percent paper texture grain, soft matte finish
- Optional delicate watercolor botanical petals or a fine burgundy silk ribbon curl in one corner, desaturated
- Top-center (8 percent): small-caps kicker "{KICKER}" in burgundy {ACCENT} sans-serif tracked
- Upper area (18 percent): headline "{HEADLINE}" in elegant calligraphic serif (Cormorant Italic / Playfair Display Italic style) in dark terracotta {TEXT_PRIMARY}, 2 lines centered
- Center (45 percent height): photographic shot of a pure white premium gift card tilted at 25 degree angle, wrapped with a slim burgundy {ACCENT} satin ribbon tied in a small elegant knot. On the card face, handwritten script text reads "Em honra de {HONOREE_NAME}" in {ACCENT_2} script (Allura style), with a small cause emblem icon printed at the top of the card. Soft drop shadow under the card at 30 degrees, 30px blur, 20 percent opacity, natural window light from top-left at 30 degrees
- Below card (12 percent): subheadline "{SUBHEADLINE}" in regular serif dark terracotta, 1-2 lines centered
- Bottom (12 percent): solid burgundy {CTA_BG} rectangular CTA button with {CTA_TEXT} bold text "{CTA_TEXT}"
- Bottom-right corner: small cream wordmark logo of "{CAUSE_NAME}"

STYLE:
- Premium gift-card aesthetic, stationery-boutique polish, emotional warmth
- All text elements use solid flat colors with correct spelling mandatory
- Only the physical card and ribbon have photographic lighting; typographic UI stays flat
- Desaturated palette by 10 percent, burgundy and gold keep their warmth
- Feels like a handwritten sympathy card crossed with a boutique gift shop
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. White gift card with burgundy ribbon
2. Headline calligraphic serif
3. CTA button
4. Honoree name on card (already part of card)
5. Subheadline
6. Kicker and logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-18%): small-caps burgundy kicker "{KICKER}" centered
- 18-30%: headline "{HEADLINE}" in calligraphic serif italic, 2 lines centered
- 30-65%: gift card with burgundy ribbon centered, larger scale, same soft window lighting
- 65-78%: subheadline "{SUBHEADLINE}" centered
- 78-88%: full-width burgundy CTA button with cream text
- 96%: small cause logo centered

Everything else (palette, paper texture, lighting, tone) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CAUSE_NAME` | sim | — | `"Instituto Douravita"` |
| `KICKER` | sim | `"UM PRESENTE QUE DURA"` | `"DIA DAS MÃES"` / `"PRESENTE COM PROPÓSITO"` |
| `HEADLINE` | sim | — | `"Doe em nome de quem você ama."` |
| `HONOREE_NAME` | sim | — | `"Mamãe"` |
| `SUBHEADLINE` | sim | — | `"A pessoa homenageada recebe um cartão com sua mensagem."` |
| `CTA_TEXT` | sim | `"Criar Meu Presente"` | `"Presentear Agora"` |
| `TONE` | sim | `"tender"` | `"tender"` / `"celebratory"` / `"intimate"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-gift"` | `"nonprofit-gift"` |
| `PRODUCT_STYLE` | sim | `"boutique"` | `"boutique"` / `"stationery"` / `"floral"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `RIBBON_COLOR` | não | `"burgundy"` | `"gold"` / `"navy"` / `"forest-green"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#FDF6E3"` (troca fundo por creme pergaminho) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (Dia das Mães):**
```
Chocolate, flores, perfume — ela já tem 40.

Esse ano, dê algo que nunca vai murchar: uma doação em nome dela para a pesquisa que prolonga vidas saudáveis.

Ela recebe um cartão bordado com sua mensagem. Você cuida do futuro dela sem ela perceber.
```

**Primary Text — Variação B (presente reflexivo):**
```
Tem gente que não precisa de mais nada.

Para essas pessoas, fizemos o presente perfeito: uma doação em honra delas, que elas recebem como um cartão escrito à mão — e que vira ciência aplicada à saúde humana.

R$ 80 · entrega do cartão em 5 dias.
```

**Primary Text — Variação C (curto):**
```
Um presente que não vai para o fundo da gaveta.

Doe em honra de quem você ama — nós enviamos o cartão.
```

**Título do anúncio (headline):**
- A: `Dia das Mães: Presente com Propósito`
- B: `Doe em Honra de Quem Você Ama`
- C: `O Presente que Dura a Vida Toda`

## Variações A/B do Formato

1. **V1 — Fundo Pergaminho:** troque rosé por creme pergaminho #FDF6E3 com fita dourada. Sensação mais neutra, funciona em todas as datas.
2. **V2 — Envelope Aberto:** substitua cartão por envelope bege aberto com o cartão saindo (mão entregando opcional). Storytelling implícito.
3. **V3 — Buquê de Pétalas:** adicione pétalas reais dispersas ao redor do cartão (rosa, salmão), luz ainda mais soft. Floral-first, ideal para Dia das Mães e aniversários de mulheres.

## Compliance (BR)

- **CDC Art. 37:** prazo de entrega do cartão físico/digital deve estar claro — "em até 5 dias úteis" na landing.
- **Meta Ads:** "Social Issues" exige declaração de patrocinador. Formato gift funciona melhor em categorias não-políticas (saúde, educação infantil, animais).
- **LGPD:** nome e e-mail do homenageado são dados pessoais coletados sem consentimento direto da pessoa — tratar com base legal de "legítimo interesse em comunicação de gratidão pontual, sem uso comercial futuro".

## Export Specs

- Formato: PNG (preserva sombra suave do cartão) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F497-{causa-slug}-{data-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve gerar estes elementos — adicione em overlay:
- Logo oficial da causa em vetor
- Selos regulatórios (OSCIP, Doação Dedutível)
- QR code para landing com seletor de data e valor
- Fine print sobre entrega do cartão (físico vs digital) e prazos
- URL curta com UTM de datas comemorativas
- Ícone/flecha do botão CTA

## Erros Comuns

1. **Cartão em ângulo muito agressivo (>40°):** quebra a elegância. Manter 15-25° de inclinação com sombra suave.
2. **Nome do homenageado em sans-serif:** perde a intimidade do gesto. Sempre script manuscrita.
3. **Fundo saturado tipo vermelho natalino:** tira a sofisticação do gesto. Manter rosé nude ou pergaminho mesmo em campanhas de Natal.
