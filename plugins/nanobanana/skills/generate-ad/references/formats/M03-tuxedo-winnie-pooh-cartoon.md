---
id: M03
template_version: 2.0
name: Tuxedo Winnie Pooh (Cartoon)
category: Meme & Native Social
subcategory: Comparison Meme
industry: multi
ad_type: meme-static
angles:
- comparison
- reframing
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
- positioning
- brand-awareness
- reframe-objecao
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
    reason: Low-res
  - id: gdn_leaderboard
    reason: 728x90 — 2 painéis não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: yt_masthead
    reason: 16:9 — formato é vertical
template_color_defaults:
  BG_PRIMARY: '#FFFFFF'
  ACCENT: '#E3B448'
  ACCENT_2: '#D9372E'
  TEXT_PRIMARY: '#000000'
  ACCENT_3: '#000000'
---

# Tuxedo Winnie Pooh (Cartoon)

Meme estático em duas molduras empilhadas, formato Tuxedo Winnie Pooh ilustrado. Painel superior: Pooh casual ao lado da frase "jeito comum"; painel inferior: Pooh de smoking ao lado da frase "jeito premium/sofisticado" — mas descrevem A MESMA COISA. Use para reframing: transformar um preço/benefício do produto em posicionamento sofisticado.

## Psicologia

- **Reframing por contraste:** mesma verdade dita de dois jeitos — o cérebro percebe o segundo como mais desejável mesmo sem mudança de substância.
- **Humor de elevação:** a transição Pooh casual → Pooh smoking gera prazer pelo "upgrade" percebido, transferido pro produto.

## Visual DNA

**Paleta:**
- Fundo: branco puro (#FFFFFF)
- Pooh casual: amarelo mostarda (#E3B448) com camiseta vermelha (#D9372E)
- Pooh smoking: mesmo amarelo + smoking preto (#000000), gravata borboleta branca, monóculo opcional
- Texto: preto sólido (#000000)
- Divisória entre painéis: linha preta 4px

**Tipografia:**
- Labels: sans-serif humanist (Arial, Helvetica) peso bold — não usar Impact (destoa do humor "classy")
- Em caixa alta com leve tracking

**Iluminação:** cartoon flat. Leve "shine" no smoking (verniz preto).

**Sombra:** contorno preto 3-4px. Sem drop shadow.

**Fundo:** branco flat. Opcional: pequeno brilho de estrelas cintilando ao redor do Pooh smoking para reforçar o "elevated".

**Saturação:** média. O contraste vem do traje, não da paleta.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Frame dividido horizontalmente 50/50
2. Painel superior (casual): Pooh camiseta vermelha à esquerda (~35% da largura), label à direita (~65%)
3. Painel inferior (smoking): Pooh de smoking à esquerda, label à direita, leve sparkle effect no smoking
4. Labels max 8 palavras cada, humanist bold
5. Divisória preta horizontal 4px
6. Margem interna de 40px

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top/bottom 250px
- Painéis empilhados, mantendo o layout Pooh-esquerda + label-direita em cada um
- Pooh figures escalonados ~20% maiores

**16:9:** NÃO SUPORTADO. Formato perde a comparação vertical "casual→elevado". Para wide, usar M01 Drake.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cartoon Tuxedo Winnie the Pooh meme in {ASPECT_RATIO} aspect ratio. Two horizontally stacked panels, equal 50/50 split, separated by a solid 4px black horizontal line. Flat {BG_PRIMARY} background in both panels.

PANEL 1 (TOP - CASUAL):
- Left 35%: cartoon illustration of a chubby yellow bear (Winnie the Pooh style, original character safe parody), wearing his classic simple red cropped t-shirt, neutral expression, looking toward the right. Bold black outlines, flat {ACCENT} body, {ACCENT_2} shirt.
- Right 65%: uppercase bold humanist sans-serif text "{CASUAL_LABEL}" in {TEXT_PRIMARY}, max 8 words, centered vertically, 40px inner margin.

PANEL 2 (BOTTOM - SOPHISTICATED):
- Left 35%: SAME chubby yellow bear character, now wearing a formal black tuxedo with a white bowtie and optional monocle, slight smirk, dignified expression. Subtle sparkle/shine dots around the tuxedo. Bold black outlines, flat colors.
- Right 65%: uppercase bold humanist sans-serif text "{SOPHISTICATED_LABEL}" in {ACCENT_3}, max 8 words, centered vertically, 40px inner margin. Include product/brand name "{PRODUCT_NAME}" naturally in this label.

STYLE:
- Pure cartoon illustration, NOT photorealistic. Bold outlines, flat colors, zero gradients.
- Character design inspired by classic Winnie Pooh cartoon meme template (chubby yellow bear). Keep stylized generic, avoid trademarked likeness.
- The meme IS the ad: no logo bar, no footer, no watermark, no CTA button.
- All text uses solid flat black with correct spelling mandatory.
- Output text in {LANGUAGE}.

LAYER PRIORITY (if model must crop, keep in this order):
1. Both Pooh figures
2. Sophisticated label (bottom — contains product)
3. Casual label (top)
4. Panel divider

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace panel sizing for 9:16:
- Safe zones: avoid top 250px and bottom 250px
- Panel 1 occupies 15-55% of frame height; Panel 2 occupies 55-90%
- Keep the Pooh-left / label-right layout within each panel
- Scale Pooh figure up ~20% for vertical legibility

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"playful"` |
| `CASUAL_LABEL` | sim | — | `"CREATINA BARATA"` |
| `SOPHISTICATED_LABEL` | sim | — | `"PUREZA LABORATORIAL A PREÇO JUSTO"` |
| `TONE` | sim | `"elevated"` | `"elevated"` / `"playful"` / `"classy"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `POOH_SHIRT_COLOR` | não | `"#D9372E"` | `"#D9372E"` / `"#4A9EDB"` |
| `TUXEDO_ACCENT` | não | `"bowtie"` | `"bowtie"` / `"monocle"` / `"both"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (reframing direto):**
```
Tem gente que chama de "creatina barata".

Nós chamamos de pureza laboratorial a preço de custo. Douravita 300g — mesmo laudo das marcas gringas, sem o markup.
```

**Primary Text — Variação B (humor elevado):**
```
Dizem que R$ 89 é "pouco pra creatina". Nós preferimos: preço honesto sem intermediário.

Porque paga margem de atacadista quem tem orçamento sobrando.
```

**Primary Text — Variação C (elegante curto):**
```
Não é creatina barata. É creatina sem markup.
Douravita 300g → R$ 89.
```

**Título do anúncio (headline):**
- A: `Não é barata. É honesta.`
- B: `Pureza laboratorial a preço justo`
- C: `Quando o preço é elegante`

## Variações A/B do Formato

1. **V1 — Fundo Preto:** trocar branco por #0A0A0A e Pooh permanece amarelo saturado — efeito "editorial premium", percebido como luxo.
2. **V2 — 3 Painéis:** adicionar um terceiro painel "Pooh top-hat" com label ainda mais elevado — escala de 3 níveis, útil quando o produto tem 3 tiers de posicionamento.
3. **V3 — Pooh Invertido:** smoking no topo (versão casual-demais? exagerada?), camiseta embaixo (a escolha honesta) — inverte o humor, "sem frescura" vence.

## Compliance (BR)

- **Direito de imagem:** Winnie the Pooh pré-1926 é domínio público nos EUA. No Brasil, checar lei 9.610/98 — usar versão estilizada "generic chubby yellow bear" reduz risco; NÃO usar a versão Disney específica.
- **CDC:** reframing é OK se truthful. Se SOPHISTICATED_LABEL contiver claim ("pureza laboratorial"), precisa ter laudo real disponível.
- **Meta Ads:** ok, formato clássico de meme.
- **ANVISA:** não prometer efeito corporal no label; foco em atributos (pureza, origem, preço).

## Export Specs

- Formato: PNG (preferido — amarelo do Pooh mantém saturação) ou JPG 95%
- Color space: sRGB
- Peso máx: 800 KB
- DPI: 72 (web)
- Nome do arquivo: `M03-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo footer — NÃO (quebra o meme)
- CTA button — NÃO
- URL / short link — vai na legenda
- Selos regulatórios — fora da arte
- QR code
- Legal fine print

## Erros Comuns

1. **Dois labels com conteúdo diferente:** o meme SÓ funciona se os dois descrevem a MESMA coisa em registros diferentes. Se são ideias distintas, o humor some.
2. **Pooh realista:** se o modelo gerar render 3D/realista, perde o tom clássico. Reforçar "flat cartoon, NOT photorealistic".
3. **Product name no label casual:** o brand DEVE estar no label sofisticado (painel de baixo), não no casual. Caso contrário o reframing fica ao contrário.
