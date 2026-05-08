---
id: F366
template_version: 2.0
name: Pattern Interrupt / Thumb Stop
category: Psychology, Viral & Trends
subcategory: Attention & Scroll-Stopping
industry: multi
ad_type: static
angles:
- pattern-interrupt
- curiosity
- disruption
- thumb-stop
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
- cold-traffic-hook
- engagement
- viral-reach
avoid_for:
- premium-luxo
- b2b-enterprise
- brand-safety-sensitive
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
    reason: Native — estética disruptiva viola padrão editorial
  - id: taboola_feed_square
    reason: Native — imagem quebra visual do feed de notícias
  - id: taboola_midarticle
    reason: Native — não combina com contexto de artigo
  - id: yt_masthead
    reason: 16:9 não suportado — formato é vertical-first
  - id: gdn_leaderboard
    reason: 728x90 — elemento disruptivo perde impacto em banner estreito
  - id: gdn_mobile_banner
    reason: 320x50 — pequeno demais para quebra de padrão visual
  - id: fb_right_column
    reason: Low-res desktop — efeito thumb-stop só funciona em feed mobile
template_color_defaults:
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, shot from {UNUSUAL_ANGLE},
  lit with frontal direct flash producing hard crisp edges, a sharp horizontal drop
  shadow offset 12px to one side at 60% opacity black
template_text_defaults:
  INTERRUPT_COLOR: '#FFCE00'
  KEY_WORD: TRAVADO
  UNUSUAL_ANGLE: off-center seam between mustard and navy
---

# Pattern Interrupt / Thumb Stop

Anúncio estático que quebra o padrão visual do feed com cor saturada inesperada, ângulo de câmera improvável ou elemento gráfico surpreendente. Usar para parar o polegar em tráfego frio, abrir campanha nova ou reativar audiência que ficou cega para o visual padrão da marca.

## Psicologia

- **Habituação + Novidade:** o cérebro filtra o que é familiar (banner blindness); qualquer quebra de padrão aciona o sistema de orientação e trava o scroll.
- **Curiosity Loop:** a pergunta "o que é isso?" cria abertura cognitiva de ~1.5s — tempo suficiente para ler a headline.

## Visual DNA

**Paleta (uso exato):**
- Fundo: amarelo cyber saturado (#FFE500) OU rosa neon (#FF2E88) OU verde lima (#A8FF00) — escolher cor que NÃO existe na categoria do produto
- Texto principal: preto puro (#0A0A0A)
- Contraste de apoio: branco (#FFFFFF) em blocos ou bordas
- CTA: preto sólido com texto branco, ou invertido

**Tipografia:**
- Headline: sans-serif ultra-bold cortada (Anton, Impact, Montserrat Black) caixa alta, com palavra-chave em caixa ainda maior
- Body: Inter Medium
- CTA: Inter Bold caixa alta

**Iluminação do produto:** key light frontal direto (estilo flash pop) — estética amadora-intencional. Sem specular suave. Sombra dura atrás do produto com offset horizontal (10-15px, 60% opacidade).

**Fundo:** cor sólida saturada sem gradiente, com 3% de noise para evitar banding. Nenhum elemento decorativo — a cor É o interrupt.

**Saturação:** fundo em saturação máxima (HSV S=100%), produto mantém tom natural para contraste com o absurdo cromático.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Produto hero deslocado off-center (30-70% posição), ângulo não-convencional (topo direto, worm's eye, ou Dutch tilt 12°)
2. Headline de 3-5 palavras em caixa alta, posicionada em contato com o produto (sobrepondo a borda)
3. Uma palavra-chave em tamanho 2x maior que o restante da headline
4. CTA retangular em canto inferior (não centralizado — quebra padrão de layout publicitário)
5. Nenhum selo, nenhum badge — single-element visual

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-40%: Headline dominante, texto quase batendo nas laterais
- 40-75%: Produto centralizado com sombra dura lateral
- 75-90%: CTA alinhado à esquerda (não centralizado)
- 90-100%: zona de sangria — ok perder elemento pequeno

**16:9:** NÃO SUPORTADO. Formato wide dilui a quebra de padrão; usar F362 (Contrast Block Banner) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a scroll-stopping Pattern Interrupt ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (disruption-first layout):
- Background: single solid saturated color {INTERRUPT_COLOR} filling 100% of the frame, with 3% film grain overlay to prevent banding, no gradient
- Off-center (roughly 30% from left OR 70% from left, pick the more unexpected side): {HERO_SCENE}
- Headline "{HEADLINE}" in black ultra-bold condensed sans-serif (Anton/Impact style), all caps, placed so the text touches or overlaps the product edge — one keyword "{KEY_WORD}" is rendered 2x larger than the rest of the headline
- Bottom corner (not centered): {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}", deliberately off-center to break ad-layout convention
- No decorative elements, no badges, no stars, no icons — the color IS the interrupt

STYLE:
- Cyber-maximalist flatness, almost glitch-y, reads as "accident" not "design"
- Feels like a poster ripped from a zine and pasted in the feed
- Correct spelling mandatory on all text elements
- Product kept photorealistic as the only "normal" element amid the color chaos
- Must stop the thumb at Instagram feed thumbnail size (~200px tall)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Background saturated color
2. Product hero
3. Headline with keyword emphasis
4. CTA
5. Sombra dura (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (0-40%): Headline "{HEADLINE}" dominant, black caps, text nearly edge-to-edge
- Middle (40-75%): Product hero centered, hard shadow to one side
- Lower (75-90%): CTA aligned to the LEFT edge (not centered) to keep disruption
- 90-100%: bleed zone — small elements may be cropped

Everything else (palette, lighting, typography, spelling rule) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label reading DOURAVITA CREATINA 300g, screw-top lid"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"bold"` | `"bold"` / `"minimalist"` / `"maximalist"` |
| `INTERRUPT_COLOR` | sim | `"#FFE500 cyber yellow"` | `"#FF2E88 neon pink"` / `"#A8FF00 lime"` |
| `UNUSUAL_ANGLE` | sim | `"top-down bird eye"` | `"worm eye looking up"` / `"Dutch tilt 12 degrees"` |
| `HEADLINE` | sim | — | `"ISSO É CREATINA.\nCOMO DEVERIA SER."` |
| `KEY_WORD` | sim | — | `"CREATINA"` |
| `CTA_TEXT` | sim | `"CONHECER"` | `"QUERO"` / `"VER AGORA"` |
| `TONE` | sim | `"disruptive"` | `"disruptive"` / `"playful"` / `"rebellious"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (disrupção direta):**
```
Pararam de tomar creatina porque "não funcionava".

Spoiler: 90% do mercado vende dose abaixo do clinicamente eficaz.

A nossa não. 5g cheios por dose, testados em laboratório.
```

**Primary Text — Variação B (curiosidade):**
```
Por que essa lata é amarela?

Porque a cor padrão de suplemento cansou, e a nossa creatina também não é padrão.
Pureza 99,9%, 60 doses, feita no Brasil.
```

**Primary Text — Variação C (rebelde / playful):**
```
Seu suplemento é chato.
O nosso não.

Creatina Douravita — porque 300g de poder não precisa parecer uma caixa de remédio.
```

**Título do anúncio (headline):**
- A: `Seu cérebro travou? A gente sabe por quê`
- B: `A creatina mais amarela do Brasil`
- C: `Não é suplemento. É combustível.`

## Variações A/B do Formato

1. **V1 — Monocromático Radioativo:** troque fundo por verde lima #A8FF00 + tipografia em preto. Funciona para audiências 18-35 tech/fitness. CTR mais alto, CPA um pouco maior (atrai curioso).
2. **V2 — Duotone Invertido:** fundo rosa neon #FF2E88, produto em tratamento duotone (preto+rosa). Mais artsy, converte melhor para público feminino cold.
3. **V3 — Headline-only (sem produto):** troque produto por uma única palavra GIGANTE no centro (ex: "FINALMENTE"). Produto aparece só em miniatura no canto. Brand-awareness puro.

## Compliance (BR)

- **CDC Art. 36:** a quebra visual não pode induzir a erro — headline disruptiva deve ser verdadeira (ex: "combustível" é metáfora aceita; "cura fadiga" seria alegação terapêutica proibida).
- **Meta Ads:** cores neon ultra-saturadas às vezes trigam revisão manual — manter contraste legível e evitar que o CTA pareça um "glitch fake" (imagem enganosa).
- **Produto saúde (Douravita):** ANVISA RDC 243/2018 — suplemento não pode prometer efeito farmacológico. Headline metafórica ok, alegações diretas não.

## Export Specs

- Formato: PNG (preferido — preserva saturação) ou JPG 95% (fundos saturados banding com JPG baixo)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F366-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- QR code
- Logo da marca em miniatura
- Termos legais em fonte pequena
- URL / short link
- Selos regulatórios (ANVISA)

## Erros Comuns

1. **Fundo "quase padrão":** usar azul-royal ou vermelho-clássico NÃO é interrupt — escolher cor que não existe na categoria do produto (suplemento nunca é amarelo cyber).
2. **Muito elemento decorativo:** adicionar selo + badge + ícone dilui a quebra. Single-element visual é a regra.
3. **Headline longa:** mais de 6 palavras arruína o thumb-stop — cérebro precisa processar em <0.5s.
