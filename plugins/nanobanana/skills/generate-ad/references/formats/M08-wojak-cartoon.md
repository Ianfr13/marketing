---
id: M08
template_version: 2.0
name: Wojak (Cartoon)
category: Meme & Native Social
subcategory: In-Group Meme
industry: multi
ad_type: meme-static
angles:
- in-group
- identity
- relatable-pain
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
- identity-targeting
- niche-audiences
- brand-awareness
avoid_for:
- premium-luxo
- b2b-enterprise
- mainstream-broad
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
    reason: Low-res — rosto ilegível
  - id: gdn_leaderboard
    reason: 728x90 — não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: yt_masthead
    reason: 16:9 — formato é vertical
template_color_defaults:
  BG_PRIMARY: '#F5F1E8'
  TEXT_MUTED: '#F7C9B5'
  TEXT_MUTED_2: '#2B2B2B'
  TEXT_PRIMARY: '#000000'
---

# Wojak (Cartoon)

Meme estático com o personagem Wojak — homem careca, pálido, traços simples em lápis — acompanhado de balão de pensamento descrevendo uma dor/situação específica do nicho. Use para ativar identificação tribal em públicos muito específicos ("essa é pra você").

## Psicologia

- **Relatabilidade niche:** Wojak é o "eu genérico" — qualquer que seja o conteúdo do balão, o leitor projeta a si mesmo. Ativa identificação em <1 segundo.
- **Humor compartilhável:** a simplicidade do traço sugere que "qualquer um poderia ter feito", reduzindo a percepção de publicidade.

## Visual DNA

**Paleta:**
- Fundo: branco (#FFFFFF) ou bege pálido (#F5F1E8)
- Wojak pele: pálido rosado (#F7C9B5)
- Contornos: lápis preto (#2B2B2B) desenhado a mão, traços não perfeitos
- Balão de pensamento: branco com contorno preto, bolhas decrescentes
- Texto: preto (#000000)

**Tipografia:**
- Texto do balão: caps lock, sans-serif humanist bold ou cursiva marcador
- Label auxiliar (opcional, base): Impact branco com outline preto

**Iluminação:** cartoon flat. Pele com leve sombreamento hachurado a lápis (efeito "esboço").

**Sombra:** linework de lápis com variação de peso. Sem drop shadow.

**Fundo:** branco ou bege papel — o charme do Wojak é parecer "desenhado rápido no Paint".

**Saturação:** baixa — paleta minimalista (3 cores no total).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Wojak centralizado ocupando ~45% da altura, corpo visível até o peito
2. Balão de pensamento à direita/topo da cabeça do Wojak, ocupando ~40% da área da imagem
3. Texto do balão em caixa alta humanist bold
4. Base opcional 15%: label pequeno "{RESOLUTION_LABEL}" com produto
5. Fundo flat bege ou branco

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top/bottom 250px
- Top 25-55%: Wojak centralizado
- 15-25%: balão de pensamento acima
- 55-85%: espaço para o texto do balão expandir (se longo)
- 85-95%: resolution label

**16:9:** NÃO SUPORTADO. Wojak é composição vertical (rosto + pensamento acima). Para wide usar M11 Distracted Boyfriend.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cartoon Wojak meme in {ASPECT_RATIO} aspect ratio on a flat beige paper-tone background {BG_PRIMARY}.

CENTER (WOJAK):
- Hand-drawn pencil-style cartoon illustration of a balding pale man (classic Wojak meme character): round simple face, slight frown or neutral resigned expression, visible shoulders, wearing a simple plain shirt. Pale pinkish skin {TEXT_MUTED}. Hand-drawn pencil outlines in {TEXT_MUTED_2} with variable line weight — intentionally imperfect, looks sketched in MS Paint or pencil. Simple hatched shading on the face, no polished gradients.
- Wojak occupies center of frame, visible from chest up, ~45% of image height.

THOUGHT BUBBLE:
- Classic comic thought bubble (cloud-shaped with decreasing small bubbles connecting to Wojak's head) positioned top-right of Wojak's head, occupying ~40% of the image area. White fill, 3px dark grey outline.
- Inside the bubble: uppercase bold humanist sans-serif text "{WOJAK_THOUGHT}" in {TEXT_PRIMARY}, max 15 words total (can be 2-3 lines).

BOTTOM LABEL (optional resolution):
- Small bold humanist text "{RESOLUTION_LABEL}" in dark grey, positioned in bottom 10-15% of frame, max 8 words. Include product name "{PRODUCT_NAME}" naturally. If empty, omit this section.

STYLE:
- Pencil-sketch cartoon style, NOT photorealistic. Intentionally rough linework, imperfect circles for the head, hand-lettered feel.
- Minimal palette: beige background, pale skin, black/grey linework only.
- The meme IS the ad: no logo bar, no footer, no watermark, no CTA button.
- All text uses solid flat colors with correct spelling mandatory.
- Output text in {LANGUAGE}.

LAYER PRIORITY (if model must crop, keep in this order):
1. Wojak face
2. Thought bubble with text
3. Bottom resolution label (contains product)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace layout for 9:16:
- Safe zones: avoid top 250px and bottom 250px
- 15-25%: large thought bubble at top
- 25-70%: Wojak figure centered and larger
- 70-85%: space for longer thought text extension if needed
- 85-95%: resolution label

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"direct"` |
| `WOJAK_THOUGHT` | sim | — | `"EU PENSANDO EM TOMAR CREATINA MAS O POTE CUSTA R$ 200"` |
| `RESOLUTION_LABEL` | não | — | `"DOURAVITA 300G POR R$ 89"` |
| `TONE` | sim | `"relatable-playful"` | `"relatable-playful"` / `"sad"` / `"confused"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `BACKGROUND_COLOR` | não | `"#F5F1E8"` | `"#F5F1E8"` / `"#FFFFFF"` |
| `WOJAK_EXPRESSION` | não | `"neutral-resigned"` | `"neutral-resigned"` / `"confused"` / `"dreaming"` |
| `SHIRT_COLOR` | não | `"#D1C9B8"` | `"#D1C9B8"` / `"#4A5D7E"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (identificação niche):**
```
Todo mundo que já pensou em começar creatina e foi assustado pelo preço, levanta a mão.

Douravita 300g → R$ 89. Laudo em cada lote. Sem frescura.
```

**Primary Text — Variação B (humor resigned):**
```
"Queria tomar creatina, mas não tenho R$ 250 no bolso."

Aí você descobre Douravita: 300g, R$ 89, 90 dias de uso.
```

**Primary Text — Variação C (direta curta):**
```
Wojak pensava. Douravita resolveu.

R$ 89. Link na bio.
```

**Título do anúncio (headline):**
- A: `Acabou a desculpa`
- B: `R$ 89 resolve`
- C: `Pensou, conseguiu`

## Variações A/B do Formato

1. **V1 — Crying Wojak:** substituir Wojak neutro por versão chorando (lágrimas grandes, boca tremendo) — mais dramático, intensifica a dor do "before". Bom para audiências que precisam de ativação emocional maior.
2. **V2 — Doomer Wojak:** adicionar gorro preto e cigarro, fundo cinza #3A3A3A — estética mais "darker aesthetic", para audiências 18-24 urbanas.
3. **V3 — Soyjak (apontando animado):** versão com Wojak de boca aberta apontando para algo — inverte o tom: excitação ao descobrir o produto. Label inverte polaridade.

## Compliance (BR)

- **Direito de imagem:** Wojak é meme de domínio cultural desde 2010 (origem 4chan/Krautchan). Sem problema de copyright.
- **CDC:** ok — humor identitário, sem claim.
- **Meta Ads:** ok. Tom Doomer/Crying Wojak excessivo pode ser restringido se retratar saúde mental séria.
- **ANVISA:** resolution label focar em preço/rendimento.

## Export Specs

- Formato: PNG (preferido — linework fino precisa de nitidez) ou JPG 95%
- Color space: sRGB
- Peso máx: 700 KB (paleta simples)
- DPI: 72 (web)
- Nome do arquivo: `M08-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo footer — NÃO
- CTA button — NÃO
- URL / short link — legenda
- Selos ANVISA
- QR code
- Legal fine print

## Erros Comuns

1. **Wojak polido/limpo demais:** o charme vem do traço imperfeito. Reforçar "hand-drawn, intentionally rough, like MS Paint sketch".
2. **Thought text sem especificidade:** "pensando na vida" não converte. Force um pain-point concreto com número/nome.
3. **Pele saturada demais:** Wojak é pálido, quase doente. Se o modelo render tom saudável, perde a estética.
