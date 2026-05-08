---
id: M02
template_version: 2.0
name: Virgin vs Chad (Cartoon)
category: Meme & Native Social
subcategory: Comparison Meme
industry: multi
ad_type: meme-static
angles:
- comparison
- identity
- in-group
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
- identity-marketing
- scroll-stop
- brand-awareness
avoid_for:
- premium-luxo
- b2b-enterprise
- audiencia-sensivel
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
    reason: Native — meme sarcástico viola editorial
  - id: taboola_feed_square
    reason: Native — tom agressivo
  - id: taboola_midarticle
    reason: Native — não é conteúdo editorial
  - id: fb_right_column
    reason: Low-res — bullets ficam ilegíveis
  - id: gdn_leaderboard
    reason: 728x90 — duas figuras + listas não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: yt_masthead
    reason: 16:9 — formato é vertical em 2 colunas
template_color_defaults:
  TEXT_PRIMARY: '#6B7280'
  ACCENT: '#B84949'
  TEXT_PRIMARY_2: '#000000'
  ACCENT_2: '#F5D0A9'
  ACCENT_3: '#2E7D32'
---

# Virgin vs Chad (Cartoon)

Meme estático em duas colunas lado a lado, formato Virgin vs Chad ilustrado. Coluna esquerda: "Virgin" (postura fraca, encolhido, frases auto-derrotistas); coluna direita: "Chad" (postura dominante, confiante, usando o produto). Use para ativar identidade tribal e transformar o produto em símbolo de grupo.

## Psicologia

- **Identidade tribal:** o cérebro escolhe inconscientemente o grupo com mais status — Chad vence sem precisar argumentar racionalmente.
- **Humor autodepreciativo:** permite ao leitor rir de si mesmo no "Virgin" e depois se projetar no "Chad" sem sentir que foi vendido.

## Visual DNA

**Paleta:**
- Fundo: branco puro (#FFFFFF) ou cinza claro (#EDEDED)
- Virgin: cinza-pálido (#9CA3AF) com traços finos, sem músculos, ombros caídos
- Chad: tom pele saudável (#F5D0A9) com contorno bold, mandíbula quadrada, ombros largos
- Contornos: preto 3-5px
- Labels Virgin (bullets): vermelho desbotado (#B84949) ou cinza
- Labels Chad (bullets): verde forte (#2E7D32) ou preto bold

**Tipografia:**
- Títulos "THE VIRGIN [X]" / "THE CHAD [Y]": Impact condensed, caixa alta
- Bullets: sans-serif humanist (Arial, Helvetica) tamanho médio
- Virgin bullets: texto menor, afunilado
- Chad bullets: texto maior, negrito

**Iluminação:** cartoon flat. Chad recebe leve "glow" (halo amarelado) na cabeça; Virgin fica sem halo.

**Sombra:** contorno apenas. Nenhum drop shadow externo.

**Fundo:** flat branco ou cinza claro. Sem noise.

**Saturação:** moderada no Virgin (dessaturado), saturada no Chad.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Split vertical central 50/50
2. Esquerda (Virgin): figura encolhida ocupando 40% da altura no topo, seta/flecha apontando para si, 5-7 bullets abaixo
3. Direita (Chad): figura dominante ocupando 50% da altura (maior que Virgin), braços cruzados ou pose confiante, 5-7 bullets abaixo
4. Header de cada lado: "THE VIRGIN [X]" / "THE CHAD [Y]" em Impact
5. Bullets conectados por pequenas setas ou asteriscos

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px e bottom 250px livres
- Virgin no topo (15-50%), Chad embaixo (50-90%) — empilhados
- OU mantém split vertical 50/50 e estica tudo verticalmente (preferido se bullets forem poucos)
- Headers maiores (Impact tamanho +30%)

**16:9:** NÃO SUPORTADO. Formato perde o contraste vertical das figuras. Para wide, usar M01 (Drake) adaptado.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cartoon Virgin vs Chad comparison meme in {ASPECT_RATIO} aspect ratio. Vertical 50/50 split, two columns side by side on a flat {BACKGROUND_COLOR} background with 4px black vertical divider line.

LEFT COLUMN (THE VIRGIN {VIRGIN_LABEL}):
- Top header: bold uppercase Impact text "THE VIRGIN {VIRGIN_LABEL}" in {TEXT_PRIMARY}, centered
- Figure: scrawny cartoon man drawn with thin wobbly lines, hunched shoulders, sad expression, small frame, wearing plain grey shirt, standing meekly in center. Dessaturated palette, pale grey skin, weak posture.
- Below figure: 4-6 bullet points of weakness/pain, each with a small arrow or asterisk pointing to the figure, text in {ACCENT} or grey, max 6 words per bullet. Content: "{VIRGIN_BULLETS}"

RIGHT COLUMN (THE CHAD {CHAD_LABEL}):
- Top header: bold uppercase Impact text "THE CHAD {CHAD_LABEL}" in strong {TEXT_PRIMARY_2}, centered
- Figure: muscular confident cartoon man drawn with bold thick lines, square jaw, wide shoulders, standing tall with arms crossed or victory pose, warm healthy skin tone {ACCENT_2}, subtle yellow glow halo around head
- Below figure: 4-6 bullet points of strength/benefit, each in bold black or strong {ACCENT_3}, max 6 words per bullet. Include product name "{PRODUCT_NAME}" in at least one bullet. Content: "{CHAD_BULLETS}"

STYLE:
- Pure cartoon illustration (classic Virgin vs Chad meme style), NOT photorealistic.
- Bold black outlines, flat cartoon colors, zero gradients, visible pencil/ink texture optional.
- High contrast Virgin (weak linework, pale palette) vs Chad (strong linework, warm palette).
- The meme IS the ad: no logo bar, no footer, no watermark, no CTA button.
- All text uses solid flat colors with correct spelling mandatory.
- Output text in {LANGUAGE}.

LAYER PRIORITY (if model must crop, keep in this order):
1. Both figures (Virgin left, Chad right)
2. Column headers "THE VIRGIN / THE CHAD"
3. Chad bullets (contain product)
4. Virgin bullets

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace side-by-side split with vertical stack for 9:16:
- Safe zones: avoid top 250px and bottom 250px
- Top half (15-50%): THE VIRGIN column (header + figure + bullets)
- Bottom half (50-90%): THE CHAD column (header + figure + bullets, scaled larger)
- Horizontal 4px black divider between halves instead of vertical

Everything else (style, palette, typography, text rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"bold"` | `"bold"` / `"playful"` |
| `VIRGIN_LABEL` | sim | — | `"QUE COMPRA SUPLEMENTO DE FARMÁCIA"` |
| `CHAD_LABEL` | sim | — | `"DOURAVITA"` |
| `VIRGIN_BULLETS` | sim | — | array 4-6 bullets, max 6 palavras cada |
| `CHAD_BULLETS` | sim | — | array 4-6 bullets, max 6 palavras cada |
| `TONE` | sim | `"sarcastic"` | `"sarcastic"` / `"playful"` / `"confident"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `BACKGROUND_COLOR` | não | `"#FFFFFF"` | `"#FFFFFF"` / `"#EDEDED"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autodepreciação assumida):**
```
Sim, eu já fui o Virgin da foto. Pagava 200 reais num whey de farmácia que durava 2 semanas.

Hoje sou Chad: creatina Douravita 300g por R$ 89 — e o pote preto nem precisa de foto na academia.

Link na bio.
```

**Primary Text — Variação B (identidade tribal):**
```
Existem dois tipos de gente que malha:
1) Quem ainda paga caro em suplemento de farmácia.
2) Quem já descobriu a Douravita.

Qual dos dois você vai ser amanhã?
```

**Primary Text — Variação C (direta):**
```
Chad não explica. Chad só mostra o pote.

Creatina Douravita 300g → R$ 89.
```

**Título do anúncio (headline):**
- A: `Chad não paga caro`
- B: `Virgin vs Chad: qual você é?`
- C: `300g por R$ 89`

## Variações A/B do Formato

1. **V1 — Fundo Cinza Claro:** trocar branco por #EDEDED — suaviza o contraste, mais "meme antigo" e menos "editorial". Bom para audiência nostálgica.
2. **V2 — Apenas Uma Coluna:** remover o Virgin e manter só o Chad com bullets verdes — versão "direta" sem sarcasmo, para públicos mais sensíveis.
3. **V3 — Glow Dourado no Chad:** adicionar halo amarelo mais pronunciado e bullets em dourado #D4AF37 em vez de verde — puxa para estética premium/aspiracional.

## Compliance (BR)

- **CDC:** publicidade comparativa é permitida se truthful. Evitar nomear marca concorrente específica no VIRGIN_LABEL — preferir categoria genérica ("whey de farmácia", "creatina importada").
- **Meta Ads:** tom autodepreciativo OK; evitar linguagem que ridicularize grupos protegidos (gênero, raça, religião, orientação) — formato Virgin vs Chad já tem carga masculina, ajustar copy para ser inclusivo ou usar personagem neutro.
- **ANVISA (suplementos):** bullets do Chad devem evitar claims de resultado corporal (ex: "ganha 5kg"). Focar em atributos do produto (pureza, preço, rendimento).
- **Direito de imagem:** Virgin vs Chad é meme clássico de 4chan/Wojak em domínio cultural; não representa pessoa real.

## Export Specs

- Formato: PNG (preferido — preserva linework preto) ou JPG 95%
- Color space: sRGB
- Peso máx: 900 KB
- DPI: 72 (web)
- Nome do arquivo: `M02-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — overlay se precisar:
- Logo footer (evitar — quebra o meme)
- CTA button
- URL / short link — vai na legenda
- Selos ANVISA
- QR code
- Legal fine print

## Erros Comuns

1. **Virgin desenhado igual ao Chad:** se os dois têm linework parecido, o contraste visual some. Reforçar "thin wobbly lines" vs "bold thick lines" no prompt.
2. **Bullets longos:** >6 palavras por bullet vira lista de ad, perde humor. Cortar para frase nominal curta.
3. **Chad sem produto nos bullets:** se o nome da marca não aparece nos bullets do Chad, o anúncio vira só meme genérico sem conversão.
