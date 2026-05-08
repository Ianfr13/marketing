---
id: M11
template_version: 2.0
name: Distracted Boyfriend (Cartoon)
category: Meme & Native Social
subcategory: FOMO Meme
industry: multi
ad_type: meme-static
angles:
- fomo
- attention-shift
- switch
- humor
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- switch-marketing
- fomo
- engagement
- scroll-stop
avoid_for:
- premium-luxo
- b2b-enterprise
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: horizontal
    recommended: true
  '4:5':
    pixels: 1080x1350
    layout: horizontal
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
    recommended: true
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — meme viola editorial
  - id: taboola_feed_square
    reason: Native
  - id: taboola_midarticle
    reason: Native
  - id: fb_right_column
    reason: Low-res — 3 figuras ilegíveis
  - id: gdn_leaderboard
    reason: 728x90 — 3 figuras não cabem com labels
  - id: gdn_mobile_banner
    reason: 320x50 — impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: yt_masthead
    reason: 16:9 — labels em cima das cabeças ficam micro
template_color_defaults:
  BG_PRIMARY: '#B4B4B4'
  BG_SECONDARY: '#94A3B8'
  BORDER: '#FFD60A'
---

# Distracted Boyfriend (Cartoon)

Meme estático em formato Distracted Boyfriend ilustrado. Três figuras caminhando na rua: namorada à direita (indignada), namorado ao centro (virando o pescoço), nova mulher à esquerda (passando despercebidamente) — cada personagem com label acima representando conceitos. Use para pitch de switch/FOMO: o cliente virando a atenção da opção antiga para a sua.

## Psicologia

- **FOMO visual:** a troca de foco é mostrada, não descrita. O cliente "vê" o movimento de atenção.
- **Permissão de traição:** compara-se a trocar algo antigo por algo novo sem culpa — reduz a inércia.

## Visual DNA

**Paleta:**
- Fundo: cidade dessaturada (calçada cinza #B4B4B4, prédios cinza-azulado #94A3B8) — fundo flat sem detalhe
- Namorada (direita): camisa branca/azul claro, cabelo loiro ou castanho, pele branca — expressão de indignação
- Namorado (centro): camisa xadrez vermelha/azul, pele clara — virando o pescoço dramaticamente
- Mulher nova (esquerda): vestido vermelho ou laranja vibrante — é a que CHAMA atenção
- Labels: amarelo vibrante (#FFD60A) com texto preto, como banner/etiqueta acima de cada figura

**Tipografia:**
- Labels das 3 etiquetas: Arial Black caps, preto sobre amarelo
- Border de cada label: preto 3px

**Iluminação:** flat cartoon, dia ensolarado implícito.

**Sombra:** contornos pretos 3-4px. Sombras leves no chão.

**Fundo:** cidade dessaturada para não competir com as figuras.

**Saturação:** baixa no fundo, ALTA nas três figuras (especialmente mulher do vestido vermelho/laranja).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Cena horizontal: 3 figuras caminhando em linha na calçada
2. Da esquerda pra direita: mulher nova (o produto) — namorado (o cliente) — namorada (o concorrente/antigo)
3. Cada figura com label amarela retangular acima da cabeça em Arial Black
4. Namorado olhando para trás com expressão fascinada; namorada olhando indignada pra ele
5. Labels max 6 palavras cada

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top/bottom 250px
- Top 15-25%: label "sua atenção agora"
- 25-85%: 3 figuras empilhadas verticalmente em vez de horizontalmente — mulher nova topo, namorado centro, namorada base (cada uma com sua label)
- OU: mantém horizontal com zoom na cena central
- Preferencial: rearranjar em 3 colunas verticais finas em 9:16 (menos natural)

**16:9:** NÃO SUPORTADO. Embora horizontal, as labels em cima das cabeças ficam micro em 1200x628. Usar M02 Virgin vs Chad em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cartoon Distracted Boyfriend meme in {ASPECT_RATIO} aspect ratio. Desaturated city street background — flat grey sidewalk {BG_PRIMARY}, muted blue-grey buildings {BG_SECONDARY}, no specific detail, slight depth blur.

THREE FIGURES walking side by side on the sidewalk (left to right):

LEFT FIGURE (the new interest — your product represented):
- Cartoon illustration of a woman in a vibrant {NEW_DRESS_COLOR} dress, confident walk, subtle smile, oblivious. Bold black 3px outlines, flat cartoon colors with SATURATED palette (stands out from desaturated background).
- Above her head: rectangular yellow banner label {BORDER} with 3px black border, containing bold black Arial Black caps text "{LEFT_LABEL}" (max 6 words). This is the product/new option.

CENTER FIGURE (the boyfriend — the customer):
- Cartoon illustration of a man in a red and blue plaid shirt, blue jeans, turning his head dramatically over his shoulder to look back LEFT at the first woman, fascinated expression, mouth slightly open. His girlfriend is to his RIGHT but he's looking away from her.
- Above his head: rectangular yellow banner label {BORDER} with 3px black border, containing bold black Arial Black caps text "{CENTER_LABEL}" (max 6 words). This is the customer / audience.

RIGHT FIGURE (the girlfriend — the competitor/old way):
- Cartoon illustration of a woman in a white or light blue top, hair tied, looking at the boyfriend with an indignant/offended expression, arms crossed or reaching toward him.
- Above her head: rectangular yellow banner label {BORDER} with 3px black border, containing bold black Arial Black caps text "{RIGHT_LABEL}" (max 6 words). This is the competitor / old way.

STYLE:
- Pure cartoon illustration, NOT photorealistic. Bold outlines, flat cartoon colors.
- Background desaturated so the three figures pop.
- The meme IS the ad: no logo bar, no footer, no watermark, no CTA button.
- All text uses solid flat black on yellow with correct spelling mandatory.
- Output text in {LANGUAGE}.

LAYER PRIORITY (if model must crop, keep in this order):
1. All 3 figures
2. All 3 yellow labels
3. Customer (center) expression
4. Background

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace horizontal trio with vertical stack for 9:16:
- Safe zones: avoid top 250px and bottom 250px
- Top 15-30%: new interest figure (woman in dress) with label above
- 30-55%: center boyfriend figure, now turning DOWN (looking back at figure above)
- 55-85%: right girlfriend figure (below the boyfriend), indignant
- Each figure has its yellow label beside or above

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"direct"` |
| `LEFT_LABEL` | sim | — | `"CREATINA DOURAVITA R$ 89"` (o novo) |
| `CENTER_LABEL` | sim | — | `"VOCÊ QUE TREINA"` (o cliente) |
| `RIGHT_LABEL` | sim | — | `"CREATINA IMPORTADA R$ 250"` (o antigo) |
| `TONE` | sim | `"playful"` | `"playful"` / `"sarcastic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `NEW_DRESS_COLOR` | não | `"red"` | `"red"` / `"orange"` / `"electric-pink"` |
| `BACKGROUND_DESATURATION` | não | `0.6` | `0.4-0.8` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (confissão leve):**
```
Tá tudo bem trocar.

Creatina Douravita 300g → R$ 89. Mesma pureza, 1/3 do preço. Sua namorada gringa que se cuide.
```

**Primary Text — Variação B (FOMO):**
```
Quem tá no treino já virou a cabeça. A creatina do futuro não tem markup de importadora.

Douravita. Link na bio.
```

**Primary Text — Variação C (direta):**
```
Passou a fase do "marca gringa é sinônimo de qualidade"? Então vem.

Douravita 300g. R$ 89. Laudo por lote.
```

**Título do anúncio (headline):**
- A: `Virou a cabeça por R$ 89`
- B: `A nova creatina na calçada`
- C: `Pode trocar, tá tudo bem`

## Variações A/B do Formato

1. **V1 — Cor do Vestido Laranja:** mulher nova em laranja neon #FF6B35 em vez de vermelho — mais "produto vibrante", bom para nicho energia/vitaminas.
2. **V2 — Fundo Gradient:** trocar cidade cinza por gradiente sutil azul-rosa — mais "editorial Instagram", menos "clássico meme".
3. **V3 — Versão Gender-Neutral:** substituir as figuras por objetos/símbolos (ex: pote de produto novo / pessoa / pote concorrente) — remove carga de gênero e serve para B2B leve.

## Compliance (BR)

- **Direito de imagem:** Distracted Boyfriend é foto stock de Antonio Guillem (2015) — o formato ILUSTRADO é interpretação cartoon, não usa a foto original. Reduz risco.
- **CDC:** publicidade comparativa OK com truthfulness. Usar categoria genérica no RIGHT_LABEL ("importada") em vez de marca específica.
- **Meta Ads:** ok. Versões com infidelidade explícita no caption podem ter restrição — manter metáfora leve.
- **Gender sensitivity:** formato Distracted Boyfriend historicamente criticado como sexista. Considerar V3 gender-neutral para ampliar sem controversia.
- **ANVISA:** label do produto focar em preço/pureza.

## Export Specs

- Formato: PNG (preferido — preserva labels amarelos e contornos) ou JPG 95%
- Color space: sRGB
- Peso máx: 900 KB
- DPI: 72 (web)
- Nome do arquivo: `M11-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo footer — NÃO
- CTA button — NÃO
- URL / short link — legenda
- Selos ANVISA
- QR code
- Legal fine print

## Erros Comuns

1. **3 figuras mal distribuídas espacialmente:** se ficam empilhadas ou uma atrás da outra, perde o "olhar de lado". Reforçar "side by side walking, left to right".
2. **Labels amarelos sem borda:** ficam ilegíveis em fundos variados. Sempre exigir 3px black border.
3. **Namorado olhando pra frente:** tem que virar o pescoço VISIVELMENTE. Descrever "dramatic head turn, mouth slightly open".
