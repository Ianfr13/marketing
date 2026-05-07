---
id: M01
template_version: 2.0
name: Drake Hotline Bling (Cartoon)
category: Meme & Native Social
subcategory: Comparison Meme
industry: multi
ad_type: meme-static
angles: [comparison, transformation, in-group, humor]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [engagement, scroll-stop, native-feed, brand-awareness]
avoid_for: [premium-luxo, b2b-enterprise, regulatory-strict]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: horizontal }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — meme format viola diretrizes editoriais" }
    - { id: taboola_feed_square,    reason: "Native — memes não são percebidos como native content" }
    - { id: taboola_midarticle,     reason: "Native — humor reduz credibilidade editorial" }
    - { id: fb_right_column,        reason: "Low-res — painéis ficam ilegíveis em 254x133" }
    - { id: gdn_leaderboard,        reason: "728x90 — dois painéis não cabem" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível ler panel labels" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: yt_masthead,            reason: "16:9 — formato Drake é vertical por natureza" }
---

# Drake Hotline Bling (Cartoon)

Meme estático em duas molduras no formato Drake Hotline Bling, ilustrado em estilo cartoon. Painel superior: Drake rejeitando o jeito antigo/dor; painel inferior: Drake aprovando o produto/solução. Use para comparação direta "antes vs depois" com tom leve em TOFU/MOFU.

## Psicologia

- **Pattern recognition + pattern interrupt:** o cérebro reconhece o meme em <500ms (dopamina da familiaridade) e depois lê os labels customizados, baixando a guarda publicitária.
- **Ancoragem por rejeição:** ver alguém rejeitar a opção ruim é mais persuasivo que ver alguém aprovar a boa (negativity bias).

## Visual DNA

**Paleta:**
- Fundo painéis: amarelo cartoon (#FFD93D) ou creme (#F4E9D8) — alto contraste com pele
- Contornos: preto sólido 4-6px (#000000)
- Pele Drake: marrom médio (#8B5A3C) com highlight (#C78B5F)
- Casaco: vermelho (#D9372E) ou branco dependendo da referência
- Texto labels: preto sólido sobre fundo branco (#FFFFFF) do lado direito de cada painel

**Tipografia:**
- Labels: sans-serif bold condensada (Arial Black, Impact cartoon) — peso 900, tracking apertado
- Evitar serif; memes pedem peso gráfico pesado

**Iluminação:** flat cartoon — sem sombras dramáticas. Pequeno highlight esférico no rosto (tradição ilustração 2D).

**Sombra:** apenas contorno preto 4px em torno das figuras; sem drop shadow.

**Fundo:** cor sólida flat sem noise — é desenho, não foto.

**Saturação:** alta e chapada, paleta de 5-7 cores no total.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Frame dividido horizontalmente em dois painéis iguais 50/50
2. Painel superior (rejeição): Drake à esquerda (cabeça virada, mão levantada em "não"), label de texto à direita ocupando ~55% da largura do painel
3. Painel inferior (aprovação): Drake à esquerda (sorrindo, apontando), label de texto à direita
4. Labels max 8 palavras cada, fonte bold condensada
5. Margem interna de 40px em cada painel
6. Borda preta 4-6px separando os painéis

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Painéis empilhados na vertical mas COM MESMA divisão horizontal (Drake à esquerda, label à direita) em cada um
- Top 15%: espaço vazio para UI da story
- 15-55%: Painel rejeição
- 55-90%: Painel aprovação
- 90-100%: espaço vazio

**16:9:** NÃO SUPORTADO. Formato Drake perde a comparação vertical empilhada em wide. Usar M02 (Virgin vs Chad) para comparações horizontais.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cartoon/illustrated Drake Hotline Bling meme in {ASPECT_RATIO} aspect ratio. Two horizontally stacked panels, equal 50/50 split, separated by a solid 5px black border.

PANEL 1 (TOP - REJECTION):
- Left half: illustrated cartoon Drake with his face turned sideways, hand raised in a blocking "no thanks" gesture, wearing a red jacket, neutral to displeased expression. Bold black outlines 4px thick, flat cartoon shading with warm brown skin tone, minimal highlights.
- Right half: solid white background with bold uppercase label text "{PANEL_1_TEXT}" in black Impact-style condensed sans-serif, max 8 words, centered vertically, 40px inner margin.
- Background of panel: flat warm yellow #FFD93D.

PANEL 2 (BOTTOM - APPROVAL):
- Left half: same illustrated Drake but now smiling and pointing to the right with an approving "yes this" gesture, same red jacket, positive expression. Same cartoon style.
- Right half: solid white background with bold uppercase label text "{PANEL_2_TEXT}" in black Impact-style condensed sans-serif, max 8 words, centered vertically, 40px inner margin. Include product/brand name "{PRODUCT_NAME}" naturally in this label.
- Background of panel: flat warm yellow #FFD93D.

STYLE:
- Pure cartoon illustration, NOT photorealistic. Bold black outlines, flat colors, high contrast.
- Clean vector-style shading, minimal gradients.
- The meme IS the ad: no logo bar, no footer, no watermark, no CTA button.
- All text elements use solid flat black on white with correct spelling mandatory.
- Output text in {LANGUAGE}.

LAYER PRIORITY (if model must crop, keep in this order):
1. Both Drake figures (left side of each panel)
2. Panel 2 text (approval label — contains product)
3. Panel 1 text (rejection label)
4. Yellow panel backgrounds

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace panel split with vertical stack optimized for 9:16:
- Safe zones: avoid top 250px (profile bar) and bottom 250px (nav bar)
- Panel 1 occupies 15-55% of frame height; Panel 2 occupies 55-90%
- Within each panel keep the left/right Drake+label layout
- Scale Drake figure up ~15% for vertical legibility

Everything else (style, palette, typography, text rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"premium"` / `"bold"` |
| `PANEL_1_TEXT` | sim | — | `"PAGAR R$ 200 EM WHEY DE MARCA GRINGA"` |
| `PANEL_2_TEXT` | sim | — | `"CREATINA DOURAVITA POR R$ 89"` |
| `TONE` | sim | `"playful"` | `"playful"` / `"sarcastic"` / `"confident"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `CARTOON_PALETTE` | não | `"classic-yellow"` | `"classic-yellow"` / `"cream"` / `"pink"` |
| `DRAKE_JACKET_COLOR` | não | `"red"` | `"red"` / `"white"` / `"black"` |
| `LABEL_BG_COLOR` | não | `"#FFFFFF"` | `"#FFFFFF"` / `"#FFF8E7"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (humor direto):**
```
Gastar 200 reais em creatina importada pra "parecer" premium? Nah.

Creatina Douravita 300g — mesma pureza laboratorial, metade do preço. Rende até 90 dias.

Pega o link na bio.
```

**Primary Text — Variação B (identificação):**
```
Essa é pra você que já caiu na armadilha da creatina gringa de R$ 200.

Douravita entrega o mesmo resultado (creatina monohidratada pura) por R$ 89 — e ainda chega em casa em 48h.
```

**Primary Text — Variação C (call-out curto):**
```
Admite: você já pagou caro demais em creatina.

Douravita 300g → R$ 89. Acabou a desculpa.
```

**Título do anúncio (headline):**
- A: `Creatina sem pagar caro`
- B: `A escolha óbvia por R$ 89`
- C: `Drake já decidiu por você`

## Variações A/B do Formato

1. **V1 — Fundo Creme/Pastel:** trocar amarelo #FFD93D por creme #F4E9D8. Percebido como mais "premium meme" e menos agressivo. Testa melhor em audiências 45+.
2. **V2 — Drake Invertido:** painel 1 = aprovação (jeito antigo que funcionava), painel 2 = rejeição (nova alternativa que NÃO é você) — anti-comparação reversa, cria curiosidade. Use para reposicionar concorrente.
3. **V3 — Labels em Caixa Alta Vermelha:** texto do painel 2 em vermelho #D9372E em vez de preto. Aumenta salience do "approved" em 15% (teste interno).

## Compliance (BR)

- **CDC:** se o PANEL_1_TEXT nomear concorrente diretamente, consultar Art. 37 (publicidade comparativa) — BR permite se truthful e não denigrir. Preferir "creatina importada cara" a nome de marca.
- **Meta Ads:** memes são aceitos, mas tom sarcástico/depreciativo de concorrente pode ter CPM elevado. Manter comparativo genérico.
- **ANVISA (suplementos):** não usar claims de cura/emagrecimento no label. Foco em preço, praticidade, ingrediente, não em efeito.
- **Direito de imagem:** Drake é meme template amplamente domínio público na cultura meme; ilustração cartoon reduz risco (não usa foto real do artista).

## Export Specs

- Formato: PNG (preferido — preserva contornos pretos sem artifact) ou JPG 95%
- Color space: sRGB
- Peso máx: 800 KB (meme simples, sem fotografia)
- DPI: 72 (web)
- Nome do arquivo: `M01-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve gerar estes elementos — adicione em overlay se necessário:
- Logo da marca em miniatura (evitar — quebra o meme)
- CTA button ("Comprar") — o meme é o CTA
- URL / short link — vai na legenda do post
- Selos regulatórios (ANVISA) — fora da arte
- QR code
- Legal fine print

## Erros Comuns

1. **Panel label com >8 palavras:** meme vira texto longo, perde a leitura em 2 segundos e o CTR cai >50%. Corte para o osso.
2. **Product name fora do label (tipo footer/logo):** quebra a estética meme e o anúncio é percebido como ad. Force o brand DENTRO do texto do painel 2.
3. **Estilo photorealistic no cartoon:** se o modelo gerar Drake realista, a estética fica híbrida e sem graça. Reforçar "cartoon illustration, NOT photorealistic" no prompt.
