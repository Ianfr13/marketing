---
id: C66
template_version: 2.0
name: Behind the Scenes / BTS
category: E-Commerce & DTC
subcategory: Brand Storytelling Carousel
industry: multi
ad_type: carousel
angles:
- bastidores
- transparencia
- humanizacao
- autenticidade
- marca-pessoa
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: false
generation_steps: 1
best_for:
- brand-awareness
- engajamento
- conexao-emocional
- seguidores
avoid_for:
- flash-sale
- bofu-duro
- liquidacao
- performance-direta
event_tags: []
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
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  unsupported:
  - id: ig_stories
    reason: Carousel nativo não existe em Stories
  - id: ig_reels_cover
    reason: Reels é vídeo — virar Reel BTS
  - id: fb_stories
    reason: Idem IG Stories
  - id: ig_explore
    reason: Explore prioriza imagem única e Reels
  - id: fb_marketplace
    reason: Marketplace aceita apenas imagem única
  - id: yt_shorts_cover
    reason: Shorts é vídeo vertical
  - id: yt_masthead
    reason: Formato 16:9 não comporta sequência
  - id: taboola_feed_thumbnail
    reason: Native single-image
  - id: gdn_leaderboard
    reason: Banners estáticos
  - id: gdn_mobile_banner
    reason: Idem GDN
template_color_defaults:
  BG_PRIMARY: '#F5EFE4'
  TEXT_PRIMARY: '#2C2C2C'
---

# Behind the Scenes / BTS

Carrossel de bastidores — fotos documentais da equipe, da fábrica, do dia-a-dia do time. Humaniza a marca, constrói confiança por transparência emocional (não só operacional). Funciona em topo de funil para aquecer audiência fria e em mofu para reforçar valores de marca. Cada slide = um momento honesto com legenda curta.

## Psicologia

- **Efeito rosto-real:** ver pessoas (não produtos) ativa o sistema límbico de reconhecimento — aumenta confiança e memorização de marca em 2-3x vs catálogo.
- **Transparência como prova:** expor falhas pequenas, rotina real e imperfeição sinaliza "marca honesta". Reduz ceticismo e cria parassocial bond com o time.

## Visual DNA

**Paleta (uso exato):**
- Fundo de slides de texto: creme quente (#F5EFE4) — aparência de caderno/polaroid
- Headings: charcoal #2C2C2C
- Accent: amarelo-solar (#F4B942) ou verde-sábio (#6B8E23) — toque humano-orgânico
- Texto body: grafite #374151
- Slides de foto: cor natural da foto + borda polaroid branca 40-60px
- Data/legenda à mão: escrita manuscrita fonte Caveat/Kalam

**Tipografia:**
- Nome da série (capa): Playfair Display Italic 58pt "Nos bastidores de..."
- Heading slide: Montserrat Bold 36pt charcoal
- Body: Inter Regular 22pt grafite, line-height 1.5
- Legenda manuscrita sob foto: Caveat Regular 28pt charcoal
- Data/local: Inter SemiBold 16pt letter-spacing +2
- CTA: Montserrat Bold uppercase 24pt

**Iluminação (para as fotos documentais):** natural light predominante, mix de golden hour + overcast + artificial warm light. Evita look de "foto de catálogo". Aceitar grão visível (5-8%), leve desfoque em 1-2 imagens (sugere movimento real).

**Efeito polaroid:** cada foto aparece como polaroid levemente girada (-4° a +4° aleatório), borda branca com shadow suave 10px offset 14px blur 22% opacidade, legenda manuscrita abaixo.

**Fundo de slides texto:** creme quente + textura papel 5% + linhas horizontais "caderno" 3% opacidade opcional.

**Consistência:** header "BASTIDORES | {ROUND_LABEL}" top-left, counter top-right, data manuscrita recorrente ("março/2026") bottom-right.

## Sequência de Slides

**Total: 7 slides (flexível 6-9).** Estrutura padrão BTS:

- **Slide 1 — Capa:** título "NOS BASTIDORES DA {BRAND_NAME}" + data/mês + polaroid hero (time ou fundador sorrindo) + seta.
- **Slide 2 — O time:** foto do time junto ou em duplas, nome e função manuscritos sob cada rosto.
- **Slide 3 — O lugar/fábrica/escritório:** foto documental do espaço real de trabalho (não estúdio).
- **Slide 4 — Momento real 1:** flagra de rotina (alguém anotando, envasando, discutindo). Imperfeição OK.
- **Slide 5 — Momento real 2:** outro flagra — celebração de marco, erro corrigido, rotina de qualidade.
- **Slide 6 — Ritual/valor:** frase manuscrita grande sobre valor da marca ("toda semana, sexta de feedback").
- **Slide 7 — CTA Soft:** foto da embalagem saindo da fábrica + convite gentil ("conheça o que sai daqui") + CTA menos agressivo ("ver produtos").

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de foto polaroid (2-5):
1. Header (7%): "BASTIDORES | {ROUND_LABEL}" charcoal esquerda, counter direita
2. Foto polaroid centralizada ocupando 70% altura — rotação sutil, borda branca, shadow
3. Legenda manuscrita abaixo da polaroid em Caveat — 1-2 linhas
4. Mini-tag data/local canto superior-direito da polaroid em Inter SemiBold letter-spacing +2
5. Footer (8%): progress bar + brand + counter

Slide capa (1): polaroid maior + título serif italic + data manuscrita.
Slide ritual (6): fundo creme cheio + frase manuscrita centrada 48pt + citação de autor (nome do fundador).
Slide CTA (7): polaroid final menor no topo + heading curto + CTA discreto em base.

**9:16 (vertical):** NÃO SUPORTADO — carousel nativo Meta apenas em Feed. Para distribuição vertical, converter em sequência de Stories com stickers.

**16:9:** NÃO SUPORTADO. Polaroid perde presença em wide horizontal.

## Prompt Template Nano Banana Pro

**Contexto geral para TODOS os slides:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Header "BASTIDORES | {ROUND_LABEL}" top-left, counter top-right
- Style: honest documentary polaroid scrapbook, warm cream background, correct spelling mandatory, no over-retouching on faces

### Slide 1 (Capa)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a Behind the Scenes carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: {BG_PRIMARY} with 5% paper grain texture
- Top-center: title "NOS BASTIDORES DA {BRAND_NAME}" in Playfair Display Italic 54pt charcoal {TEXT_PRIMARY}, max 3 lines
- Center: large polaroid mockup, 4-degree tilt right, white border 60px, soft shadow 10px offset 14px blur 22% opacity — polaroid shows "{HERO_PHOTO_DESCRIPTION}", natural window light, honest expression, slight film grain
- Below polaroid: handwritten caption "{CAPE_CAPTION}" in Caveat Regular 32pt charcoal
- Bottom-right of polaroid: small "{MONTH_YEAR}" in handwritten Caveat 20pt charcoal
- Bottom-center: small arrow ">" with Caveat caption "vem conhecer" 26pt charcoal
- Top-right: counter "1/{TOTAL_SLIDES}" Inter Medium charcoal 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 14pt charcoal 60%

STYLE: scrapbook BTS cover, editorial honest warmth, Output text in {LANGUAGE}, correct spelling mandatory

LAYER PRIORITY:
1. Hero polaroid
2. Series title
3. Handwritten caption
4. Swipe indicator
5. Brand/counter
```

### Slide 2-5 (Polaroid Documental)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Behind the Scenes carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: warm cream #F5EFE4 with 5% paper grain
- Top header (7%): "BASTIDORES | {ROUND_LABEL}" in Inter Bold uppercase 16pt charcoal #2C2C2C letter-spacing +2, counter right
- Center: single polaroid mockup, rotation "{POLAROID_ROTATION}" degrees, white border 50-60px, soft shadow 10px offset 14px blur 22% opacity — photo content: "{DOCUMENTARY_PHOTO_DESCRIPTION}", natural honest documentary lighting, mix of golden hour and artificial warm, slight film grain 6%, non-posed expression if people included, occupies 68% of frame
- Below polaroid: handwritten caption "{SLIDE_CAPTION}" in Caveat Regular 28pt charcoal, max 2 lines
- Top-right corner of polaroid: small date tag "{DATE_LOCATION_TAG}" in Inter SemiBold 16pt charcoal letter-spacing +2
- Bottom footer (8%): minimal progress line + "{BRAND_NAME}" charcoal 60% + counter

STYLE: honest polaroid documentary scrapbook, no over-retouching, faces look real and Brazilian, Output text in {LANGUAGE}, correct spelling mandatory

LAYER PRIORITY:
1. Polaroid photo
2. Handwritten caption
3. Date tag
4. Header + footer
```

### Slide 6 (Ritual / Valor Manuscrito)

```
Create slide 6 of {TOTAL_SLIDES} for Behind the Scenes carousel, VALUE slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: warm cream #F5EFE4 with 5% paper grain and faint notebook lines 4% opacity
- Top header "BASTIDORES | {ROUND_LABEL}"
- Center: large handwritten phrase "{VALUE_PHRASE}" in Caveat Bold 68pt charcoal #2C2C2C, max 4 lines, with underline on one key word in mustard #F4B942 marker stroke
- Below phrase: attribution "— {VALUE_AUTHOR}" in Inter SemiBold 22pt charcoal 80%, max 1 line
- Bottom-left: small polaroid thumbnail of "{VALUE_AUTHOR}" face, 15% frame, 2-degree tilt
- Bottom footer with progress + brand + counter

STYLE: editorial brand-values page, intimate handwritten feel, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Handwritten phrase
2. Attribution
3. Author polaroid thumbnail
4. Header + footer
```

### Slide 7 (CTA Soft)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for Behind the Scenes carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: warm cream #F5EFE4 with 5% paper grain
- Top header identical
- Upper half (45%): polaroid mockup of "{PRODUCT_BTS_PHOTO}" — the product photographed in warehouse/packing setting (not studio), natural light, 3-degree tilt, white border, soft shadow
- Below polaroid: handwritten caption "{FINAL_CAPTION}" in Caveat 30pt charcoal, max 2 lines
- Center: soft headline "{CTA_HEADLINE}" in Playfair Display 36pt charcoal, max 2 lines
- Rectangular CTA button in mustard #F4B942 with charcoal bold text "{CTA_TEXT}", 45% width, 8px rounded corners
- Below CTA: micro line "{CTA_MICRO}" in Inter Regular 18pt charcoal 70%
- Bottom: brand + counter

STYLE: gentle soft-sell close, matches warm scrapbook tone, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Product polaroid
2. CTA headline
3. CTA button
4. Handwritten caption
5. Brand
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `ROUND_LABEL` | sim | — | `"MARÇO/2026"` / `"EDIÇÃO 04"` |
| `MONTH_YEAR` | sim | — | `"março, 2026"` |
| `TOTAL_SLIDES` | sim | `"7"` | `"6"` / `"7"` / `"9"` |
| `SLIDE_NUMBER` | sim | — | `"3"` |
| `HERO_PHOTO_DESCRIPTION` | sim | — | `"small team of 5 brazilians laughing together in supplement warehouse, warm afternoon light"` |
| `CAPE_CAPTION` | sim | — | `"o time que faz sua creatina"` |
| `DOCUMENTARY_PHOTO_DESCRIPTION` | sim | — | `"woman in lab coat carefully filling black jars on stainless counter, focused expression"` |
| `SLIDE_CAPTION` | sim | — | `"Lu envasando o lote 247"` |
| `DATE_LOCATION_TAG` | sim | — | `"10.03.26 — CURITIBA"` |
| `POLAROID_ROTATION` | sim | `"-3"` | `"-4"` / `"+2"` / `"-1"` |
| `VALUE_PHRASE` | sim | — | `"toda semana, sexta de feedback com cliente real"` |
| `VALUE_AUTHOR` | sim | — | `"Ian, fundador"` |
| `PRODUCT_BTS_PHOTO` | sim | — | `"black Douravita jar on shipping box, masking tape with handwritten order number"` |
| `FINAL_CAPTION` | sim | — | `"o pote 2.134 do dia — pronto pra ir"` |
| `CTA_HEADLINE` | sim | — | `"quer conhecer o que sai daqui?"` |
| `CTA_TEXT` | sim | `"VER PRODUTOS"` | `"CONHECER CREATINA"` |
| `CTA_MICRO` | não | — | `"sem pressa — só se quiser"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"intimo-honesto"` | `"intimo-honesto"` / `"artesanal"` |
| `PRODUCT_STYLE` | sim | `"artesanal"` | `"artesanal"` / `"editorial"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (intimista):**
```
A gente quase nunca mostra quem tá por trás.

Mês passado resolvemos abrir — fotos reais do time, do galpão, da rotina.

Desliza. Sem filtro, sem estúdio.
```

**Primary Text — Variação B (ritual):**
```
Toda sexta a gente escreve o número do pedido à mão na fita.

É pequeno. É chato. Mas é o jeito de não esquecer que do outro lado tem gente.

Conhece o resto do processo nos próximos slides.
```

**Primary Text — Variação C (fundador):**
```
Comecei a Douravita num quarto de 12m². Hoje somos 7.

Tirei o celular essa semana e registrei os bastidores. Tá tudo aqui.

— Ian
```

**Título do anúncio (headline):**
- A: `Nos bastidores da Douravita`
- B: `O time que faz sua creatina`
- C: `Março em 7 polaroids`

## Variações A/B do Formato

1. **V1 — Só Pessoas (Sem Produto):** cortar slide 7 (CTA com produto) e trocar por polaroid final do time ao pôr do sol com frase "obrigado pela confiança" + CTA "seguir @". Puxa follower crescimento, não conversão.
2. **V2 — BTS Fundador-Foco:** centralizar em 1 pessoa (fundador) em todos os slides — acordar, rotina, escrever, empacotar. Mais narrativa "founder-brand" (estilo Kopenhagen antigo). Funciona melhor em mercados pequenos.
3. **V3 — BTS Evento:** usar o formato para cobrir um evento pontual (primeiro expo, lançamento, feira). Mais urgente e datado, menos evergreen.

## Compliance (BR)

- **LGPD:** fotos de funcionários e visitas precisam de release de imagem assinado (mesmo para BTS de marca). Fotos de clientes 100% vetadas sem autorização formal.
- **Meta Ads:** BTS é normalmente aprovado fácil (baixo claim). Evitar superlativos ("melhor equipe do Brasil") para não cair em scam filter.
- **ANVISA (suplementos Douravita):** mostrar envase, lotes e rótulo real é OK. Cuidado para não mostrar acidentalmente claim ilegal no rótulo exposto ("cura X") — conferir takes.

## Export Specs

- Formato: PNG (preferido, preserva texturas de polaroid) ou JPG 92%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo aspect ratio em todos os slides do set
- Nome do arquivo: `C66-bts-{mes}-slide-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Seta "deslize" ou stickers
- Logo Douravita real (se precisar no rodapé)
- Data manuscrita real (Nano Banana erra datas com frequência)
- Tratamento de cor coerente entre as polaroids (LUT único pra família)
- Fine print de release "*imagem publicada com autorização"

## Erros Comuns

1. **Fotos com cara de stock:** BTS só funciona se parece real. Evitar poses forçadas, sorriso dental, cenário imaculado. Aceitar bagunça visual e luz imperfeita.
2. **Excesso de texto:** BTS é visual. Legenda manuscrita ≤ 2 linhas. Passa disso, vira catálogo.
3. **CTA agressivo no final:** formato é soft-sell. "COMPRA AGORA 40% OFF" quebra o clima e despromove o formato. Usar convite gentil.
