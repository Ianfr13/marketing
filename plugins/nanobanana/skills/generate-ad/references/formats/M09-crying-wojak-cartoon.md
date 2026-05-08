---
id: M09
template_version: 2.0
name: Crying Wojak (Cartoon)
category: Meme & Native Social
subcategory: In-Group Pain Meme
industry: multi
ad_type: meme-static
angles:
- in-group
- pain-amplification
- identity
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
- engagement
- pain-activation
- reativacao
- brand-awareness
avoid_for:
- premium-luxo
- b2b-enterprise
- saude-mental-seria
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
    reason: Native — meme + choro viola editorial
  - id: taboola_feed_square
    reason: Native
  - id: taboola_midarticle
    reason: Native
  - id: fb_right_column
    reason: Low-res
  - id: gdn_leaderboard
    reason: 728x90 — não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: yt_masthead
    reason: 16:9 — formato vertical
template_color_defaults:
  BG_PRIMARY: '#F5F1E8'
  BORDER: '#FFFFFF'
  TEXT_MUTED: '#A8D0FF'
  TEXT_MUTED_2: '#F7C9B5'
  TEXT_MUTED_3: '#2B2B2B'
  TEXT_PRIMARY: '#000000'
---

# Crying Wojak (Cartoon)

Meme estático com Wojak chorando — lágrimas grossas, boca tremendo de tristeza — acompanhado de balão de pensamento ou legenda que nomeia a dor. Funciona como versão amplificada do M08: quando é preciso mais ativação emocional do pain-point antes do pitch do produto.

## Psicologia

- **Amplificação emocional:** o choro acelera a identificação (reconhecimento em <500ms). Cliente vê a própria frustração no personagem.
- **Permissão de vulnerabilidade:** humor permite admitir uma dor sem perder status — o meme "assume por você".

## Visual DNA

**Paleta:**
- Fundo: branco (#FFFFFF) ou bege pálido (#F5F1E8)
- Wojak pele: pálido rosado (#F7C9B5) com toque avermelhado nos olhos (chorando)
- Lágrimas: azul claro (#A8D0FF) com contorno preto
- Contornos: preto-cinza escuro (#2B2B2B) traço a lápis/caneta
- Balão ou label: branco com texto preto

**Tipografia:**
- Texto/balão: caps lock, sans-serif humanist bold ou marker style

**Iluminação:** cartoon flat. Olhos avermelhados (hachura rosa).

**Sombra:** linework hand-drawn variável. Sem drop shadow.

**Fundo:** flat, cor única.

**Saturação:** baixa geral; lágrimas azul claro são o único acento saturado.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Crying Wojak centralizado, cabeça ocupando ~55% da altura
2. Lágrimas grossas caindo visíveis (2-3 lágrimas por olho)
3. Label superior opcional "EU QUANDO {PAIN}" em Impact caps com outline preto
4. Label inferior "{RESOLUTION_LABEL}" com o produto
5. Fundo bege ou branco

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top/bottom 250px
- Top 15-25%: narrative label
- 25-75%: Crying Wojak ampliado centralizado
- 75-90%: resolution label
- Lágrimas podem atravessar a maior parte da altura

**16:9:** NÃO SUPORTADO. Composição é centrada vertical. Usar M11 Distracted Boyfriend em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cartoon Crying Wojak meme in {ASPECT_RATIO} aspect ratio on a flat beige paper-tone background {BG_PRIMARY}.

TOP NARRATIVE LABEL (optional):
- Uppercase bold Impact text "{NARRATIVE_LABEL}" in {BORDER} with 4px solid black outline, positioned in top 15%, max 8 words. Omit if not provided.

CENTER (CRYING WOJAK):
- Hand-drawn pencil-style cartoon illustration of a balding pale man crying: round head, intensely sad expression, mouth trembling downward in a frown that shows teeth, eyes scrunched and reddened with small pink hatched shading under them, two or three thick cartoon tears streaming down each cheek in {TEXT_MUTED} with black outlines. Pale pinkish skin {TEXT_MUTED_2}. Hand-drawn variable pencil lines in {TEXT_MUTED_3}, intentionally rough like MS Paint.
- Wojak occupies center of frame, visible from chest up, ~55% of image height.

BOTTOM LABEL (resolution):
- Uppercase bold humanist sans-serif text "{RESOLUTION_LABEL}" in {TEXT_PRIMARY} or dark grey, positioned in bottom 15%, max 8 words. Include product name "{PRODUCT_NAME}" naturally here.

STYLE:
- Pencil-sketch cartoon style, NOT photorealistic. Rough imperfect linework, variable stroke weight.
- Minimal palette: beige background, pale skin, light blue tears, black/grey linework.
- Emotional exaggeration: tears are cartoon-sized, mouth is dramatic — part of the meme charm.
- The meme IS the ad: no logo bar, no footer, no watermark, no CTA button.
- All text uses solid flat colors with correct spelling mandatory.
- Output text in {LANGUAGE}.

LAYER PRIORITY (if model must crop, keep in this order):
1. Wojak face with tears
2. Bottom resolution label (contains product)
3. Top narrative label

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace layout for 9:16:
- Safe zones: avoid top 250px and bottom 250px
- 15-25%: narrative label
- 25-75%: Crying Wojak scaled up ~20%
- 75-90%: resolution label

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"direct"` |
| `NARRATIVE_LABEL` | não | — | `"EU QUANDO A CREATINA ACABA E A IMPORTADA TÁ R$ 250"` |
| `RESOLUTION_LABEL` | sim | — | `"DOURAVITA 300G POR R$ 89"` |
| `TONE` | sim | `"dramatic-playful"` | `"dramatic-playful"` / `"sad"` / `"sarcastic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `BACKGROUND_COLOR` | não | `"#F5F1E8"` | `"#F5F1E8"` / `"#FFFFFF"` |
| `TEAR_INTENSITY` | não | `"high"` | `"low"` / `"medium"` / `"high"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (empatia + solução):**
```
A gente sabe. O preço da creatina importada tá insustentável.

Douravita 300g → R$ 89. Mesmo laudo, mesma pureza, metade do preço. Chega de chorar.
```

**Primary Text — Variação B (identificação):**
```
Quando você abre o carrinho do site de suplemento e vê R$ 250 em UMA creatina.

Existe plano B. Douravita 300g, R$ 89, 90 dias de uso, laudo por lote. Link na bio.
```

**Primary Text — Variação C (humor resigned):**
```
Essa lágrima? É economia mensal.

Troca pra Douravita. R$ 89 é o novo preço justo.
```

**Título do anúncio (headline):**
- A: `Chora menos, treina mais`
- B: `Alívio: R$ 89`
- C: `A creatina que não dói no bolso`

## Variações A/B do Formato

1. **V1 — Fundo Azul Desbotado:** trocar bege por azul pálido #D4E4F7 — intensifica a melancolia e combina com tom das lágrimas. Estética mais "digital sad".
2. **V2 — Apenas Rosto (close):** zoom facial extremo (só cabeça + lágrimas), sem ombros — mais intenso, bom para stories.
3. **V3 — Wojak Sorridente com Lágrima Única:** versão "chorando de alívio" — boca sorrindo com uma única lágrima. Inverte o uso: RESOLUTION fica no narrative label (cliente já encontrou o produto e está chorando de alegria).

## Compliance (BR)

- **Direito de imagem:** Wojak é domínio cultural desde 2010. Sem problema.
- **CDC:** humor identitário OK.
- **Meta Ads:** CUIDADO — retratar choro pode acionar políticas de "shaming" ou "saúde mental". Manter tom claramente humorístico/dramático, NÃO realista emocional. Evitar se a audiência tem histórico depressão.
- **ANVISA:** resolution focar em preço/rendimento.

## Export Specs

- Formato: PNG (preferido — preserva lágrimas + linework) ou JPG 95%
- Color space: sRGB
- Peso máx: 700 KB
- DPI: 72 (web)
- Nome do arquivo: `M09-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo footer — NÃO
- CTA button — NÃO
- URL / short link — legenda
- Selos ANVISA
- QR code
- Legal fine print

## Erros Comuns

1. **Choro realista:** se o modelo gerar lágrimas fotorealistas, sai do registro meme. Reforçar "cartoon oversized tears, stylized".
2. **Dor genérica no narrative:** "vida difícil" não gera identificação. Seja específico ("preço da importada em 2026").
3. **Resolution sem alívio visível:** a estrutura do meme pede o contraste choro→alívio. Se o resolution label for técnico frio ("5g creatina monohidratada"), perde o humor.
