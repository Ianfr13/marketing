---
id: C63
template_version: 2.0
name: Tips / Hacks Carousel
category: E-Commerce & DTC
subcategory: Educational Carousel
industry: multi
ad_type: carousel
angles:
- educacao
- valor-gratuito
- curiosidade
- autoridade
- utilidade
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
- brand-awareness
- engajamento
- lead-gen
- educacao
- save-share
avoid_for:
- premium-luxo-silencioso
- flash-sale
- bofu-puro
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
    reason: Carousel nativo não existe em Stories — converter em sequência de Stories
  - id: ig_reels_cover
    reason: Reels é vídeo — converter em vídeo vertical
  - id: fb_stories
    reason: Idem IG Stories
  - id: ig_explore
    reason: Explore prioriza imagem única e Reels
  - id: fb_marketplace
    reason: Marketplace aceita apenas imagem única
  - id: yt_shorts_cover
    reason: Shorts é vídeo vertical
  - id: yt_masthead
    reason: Formato 16:9 wide não comporta sequência
  - id: taboola_feed_thumbnail
    reason: Native single-image, não aceita carousel
  - id: gdn_leaderboard
    reason: Banners estáticos, não suportam swipe
  - id: gdn_mobile_banner
    reason: Idem GDN
template_color_defaults:
  BG_PRIMARY: '#1A1A2E'
  ACCENT: '#E94560'
---

# Tips / Hacks Carousel

Carrossel educativo de alto valor percebido — cada slide entrega uma dica numerada curta e acionável sobre um tema que conecta com o produto. Ideal para topo de funil: gera save/share, posiciona autoridade e aquece audiência fria antes do pitch comercial.

## Psicologia

- **Reciprocidade:** dicas úteis gratuitas ativam a norma social de retribuição — o usuário fica mais propenso a ouvir a oferta no slide final.
- **Lista numerada fechada:** "7 hacks" cria loop aberto — cérebro quer fechar a contagem, aumentando taxa de conclusão em 35-50%.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: off-white quente (#FAF7F2) ou amarelo-caderno suave (#FFF9E6) — sugere bloco de anotações/dica
- Headings: navy profundo (#1A1A2E)
- Número de dica (gigante): coral energético (#E94560) ou verde-hack (#10B981)
- Texto body: grafite (#374151)
- Highlight/grifo: amarelo marcador (#FFE066) atrás de palavra-chave
- Slide capa e CTA: fundo navy #1A1A2E com accent coral

**Tipografia:**
- Número de dica: Montserrat Black 160-200pt, cor accent
- Título do hack: Montserrat Bold 40-48pt navy, 2 linhas
- Body: Inter Regular 22pt grafite, line-height 1.45
- Label topo ("HACK #X DE N"): Inter Bold uppercase 18pt letter-spacing +3
- CTA: Montserrat Bold uppercase 26pt

**Iluminação:** elementos visuais (ícone, produto inserido em um slide) em luz suave 45° top-left, shadow blur 14px ângulo 45° opacidade 22%. Mantém look editorial de revista, não catálogo.

**Fundo:** flat color + 3% noise + textura sutil de papel (linhas de caderno fantasma 4% opacidade opcional). Slide de capa e CTA invertem para navy.

**Consistência entre slides:** header fixo "HACK #X DE N" top-left, slide counter top-right, brand footer bottom-left, seta "deslize" bottom-right nos slides intermediários.

## Sequência de Slides

**Total: 8 slides (flexível 6-10).** Estrutura padrão Tips:

- **Slide 1 — Capa/Promessa:** headline "{TOTAL_HACKS} HACKS PARA {OUTCOME}" + subtítulo curto + ícone visual + seta deslize. Fundo navy.
- **Slides 2-7 — Um Hack por Slide:** número gigante (01, 02...) + título curto do hack + 2-3 linhas explicativas + micro-ícone ilustrativo.
- **Slide 8 — CTA Bônus + Produto:** bridge do tema para o produto ("O hack #8 é silencioso: tomar {PRODUCT} todo dia") + CTA transacional + social proof.

Cada slide intermediário termina em uma "mini-payoff" (bullet concreto, número ou micro-prova) para o leitor sentir progresso.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de hack (2-7):
1. Header superior (8% altura): "HACK #{HACK_NUMBER} DE {TOTAL_HACKS}" esquerda, counter direita
2. Número gigante à esquerda ("01"-"07") ocupa 32% largura, vertical center, cor accent coral
3. Título do hack à direita do número, 2 linhas max, navy bold
4. Descrição 3-4 linhas abaixo do título em grafite
5. Grifo amarelo marcador atrás de 1-2 palavras-chave no título
6. Micro-ícone ilustrativo (hand-drawn editorial) bottom-right do bloco de texto
7. Rodapé (8%): brand footer esquerda, seta "deslize" direita

Slide capa: headline white centralizada sobre navy, "{TOTAL_HACKS} HACKS" em coral gigante, ícone hero.
Slide CTA: produto em foto à esquerda, bridge + CTA retangular coral à direita + social proof.

**9:16 (vertical):** NÃO SUPORTADO — carousel nativo Meta apenas em Feed. Para distribuição vertical, converter em sequência de Stories.

**16:9:** NÃO SUPORTADO. Wide horizontal quebra a leitura sequencial e reduz tamanho do número hero.

## Prompt Template Nano Banana Pro

**Contexto geral para TODOS os slides:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Header "HACK #{HACK_NUMBER} DE {TOTAL_HACKS}" top-left, brand "{BRAND_NAME}" footer
- Style: editorial magazine tips, warm paper background, correct spelling mandatory, no shadows behind text

### Slide 1 (Capa)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a Tips/Hacks carousel about {TOPIC} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: {BG_PRIMARY} with subtle 4% film grain and faint notebook-line texture 3% opacity
- Top-center label "{TOTAL_HACKS} HACKS" in Montserrat Black 120pt {ACCENT}, letter-spacing +1
- Below label: main headline "{COVER_HEADLINE}" in white Montserrat Bold 52pt max 3 lines, flat solid white
- Below headline: subtitle "{COVER_SUBTITLE}" in Inter Regular 24pt white 75% opacity, max 2 lines
- Center-bottom: hand-drawn editorial icon "{HERO_ICON}" coral outline flat illustration, 20% frame height
- Bottom-center: small coral arrow ">" with caption "deslize e salve" Inter Medium 18pt white 80%
- Top-right corner: counter "1/{TOTAL_SLIDES}" Inter Medium white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 14pt white 60%

STYLE: editorial save-worthy tips poster, clean warm feel despite dark background, Output text in {LANGUAGE}, correct spelling mandatory

LAYER PRIORITY:
1. Cover headline
2. "{TOTAL_HACKS} HACKS" coral display
3. Hero icon
4. Subtitle
5. Swipe indicator
6. Brand/counter
```

### Slide 2-N (Um Hack por Slide)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Tips/Hacks carousel about {TOPIC} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: warm off-white #FAF7F2 with 3% grain and faint horizontal notebook lines 4% opacity
- Top header (8% height): "HACK #{HACK_NUMBER_PADDED} DE {TOTAL_HACKS}" in Inter Bold uppercase 18pt navy #1A1A2E letter-spacing +3, counter "{SLIDE_NUMBER}/{TOTAL_SLIDES}" right-side navy 60%
- Left column (32% width, vertical center): massive numeral "{HACK_NUMBER_PADDED}" in Montserrat Black 200pt coral #E94560, flat solid color
- Right column (60% width): hack title "{HACK_TITLE}" in Montserrat Bold 44pt navy #1A1A2E, max 2 lines, with one keyword highlighted by yellow #FFE066 marker stroke behind it
- Below title: description "{HACK_DESCRIPTION}" in Inter Regular 22pt graphite #374151, max 4 lines, line-height 1.45
- Right-bottom corner: small hand-drawn editorial icon "{HACK_ICON}" coral outline, 18% frame height
- Bottom footer (8%): "{BRAND_NAME}" Inter Regular 14pt bottom-left navy 70%, coral arrow ">" bottom-right with "deslize" caption Inter Medium 16pt navy 60%

STYLE: editorial magazine tip card, clean warm paper aesthetic, flat typography, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Hack numeral
2. Hack title with marker highlight
3. Hack description
4. Icon
5. Header + footer
```

### Slide Final (CTA Bônus)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for Tips/Hacks carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: deep navy #1A1A2E with 4% grain, bookend with slide 1
- Top-left: "BÔNUS" label in coral #E94560 Montserrat Black 32pt, letter-spacing +2
- Main headline "{CTA_HEADLINE}" in white Montserrat Bold 48pt max 3 lines
- Mid-left: photorealistic product shot "{PRODUCT_HERO_VISUAL}" with soft studio lighting 45 degrees, 35% frame height
- Mid-right: bridge copy "{BRIDGE_COPY}" in white Inter Regular 22pt max 4 lines, with yellow #FFE066 marker highlight behind 2-3 key words
- Below bridge: rectangular coral #E94560 CTA button with white bold text "{CTA_TEXT}", 45% width, 8px rounded corners
- Below CTA: social proof "{SOCIAL_PROOF_LINE}" in white 75% opacity Inter SemiBold 20pt, max 2 lines
- Bottom-left: "{BRAND_NAME}" Inter Regular 16pt white 70%
- Top-right: "{TOTAL_SLIDES}/{TOTAL_SLIDES}" counter white 60%

STYLE: editorial bookend with slide 1, high contrast CTA, product looks premium not promotional, Output text in {LANGUAGE}

LAYER PRIORITY:
1. CTA button
2. CTA headline
3. Product hero
4. Bridge copy
5. Social proof
6. Brand mark
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `TOPIC` | sim | — | `"Como manter energia depois dos 55"` |
| `COVER_HEADLINE` | sim | — | `"7 HACKS DE ENERGIA DEPOIS DOS 55"` |
| `COVER_SUBTITLE` | sim | — | `"Ninguém te contou na consulta. Salve pra lembrar."` |
| `TOTAL_HACKS` | sim | `"7"` | `"5"` / `"7"` / `"10"` |
| `TOTAL_SLIDES` | sim | `"8"` | hacks + 1 capa + 1 CTA |
| `SLIDE_NUMBER` | sim | — | `"3"` |
| `HACK_NUMBER` | sim | — | `"2"` |
| `HACK_NUMBER_PADDED` | sim | — | `"02"` |
| `HACK_TITLE` | sim | — | `"Tome creatina no café da manhã"` |
| `HACK_DESCRIPTION` | sim | — | `"3g por dia, na mesma hora. Absorção melhor com carboidrato."` |
| `HACK_ICON` | sim | — | `"coffee mug with supplement scoop, hand-drawn editorial coral line"` |
| `HERO_ICON` | sim | — | `"lightbulb with number 7 inside"` |
| `CTA_HEADLINE` | sim | — | `"O HACK SILENCIOSO: CREATINA TODO DIA"` |
| `BRIDGE_COPY` | sim | — | `"Os 7 hacks somados não substituem o básico: 3g de creatina por dia."` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar of Douravita creatina 300g with gold foil label"` |
| `CTA_TEXT` | sim | `"CONHECER AGORA"` | `"QUERO O POTE"` |
| `SOCIAL_PROOF_LINE` | sim | — | `"+12 mil brasileiros 55+ já adotaram"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"amigo-autoridade"` | `"amigo-autoridade"` / `"cientifico-descolado"` / `"direto"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (utilidade direta):**
```
7 hacks que mudaram a energia de quem passou dos 55 — sem virar "atleta" nem acordar às 5h.

Salva pra não esquecer. O hack #3 é o mais ignorado (e o mais rápido).

👉 Desliza
```

**Primary Text — Variação B (curiosidade):**
```
Se eu pudesse voltar aos 55 e começar do zero, aplicaria estes 7 hacks.

Não é dieta. Não é academia. São ajustes de 2 minutos que a maioria ignora.

Desliza e salva antes de perder.
```

**Primary Text — Variação C (autoridade amiga):**
```
Meu pai começou a aplicar esses 7 hacks aos 62. Em 3 meses, parou de cochilar depois do almoço.

Tá tudo aqui. Sem milagre, só consistência.

👉 Desliza
```

**Título do anúncio (headline):**
- A: `7 hacks de energia depois dos 55`
- B: `Salva antes de esquecer`
- C: `O hack #3 é o mais ignorado`

## Variações A/B do Formato

1. **V1 — Fundo Caderno Amarelo:** trocar off-white #FAF7F2 por amarelo-caderno #FFF9E6 com linhas horizontais mais visíveis (8% opacidade). Percebido como "anotação pessoal", aumenta save rate. Bom para tom "amigo descolado".
2. **V2 — Dica Negativa (Anti-hacks):** inverter a lista — "7 coisas que DRENAM sua energia depois dos 55". Headline em coral com "X" icon no lugar do número. Mais clique, menor save.
3. **V3 — Hacks Ilustrados (sem número gigante):** substituir número hero por ilustração cheia da dica (scene). Funciona melhor para tema visual (receita, movimento) — perde ritmo em tema abstrato.

## Compliance (BR)

- **CDC + Art. 37:** dicas genéricas de hábito são OK. Qualquer claim de resultado ("reduz glicemia em 30%") precisa de fonte citada em tela ou legenda.
- **Meta Ads:** dicas sobre saúde/corpo não podem fazer promessa absoluta ("cura", "acaba com"). Sempre usar "ajuda", "apoia", "contribui para".
- **ANVISA (suplementos Douravita):** citar creatina como hack de energia/força é OK (claim estrutural reconhecido). Evitar "trata doença", "previne Alzheimer" mesmo em contexto educativo.

## Export Specs

- Formato: PNG (preferido) ou JPG 90%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo aspect ratio em todos os slides do set
- Nome do arquivo: `C63-{tema-slug}-slide-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Seta "deslize" precisa (modelo gera torta 40% das vezes)
- Logo real da marca Douravita
- QR code / short link no slide CTA
- Selos regulatórios ANVISA (imagem oficial)
- Fine print legal ("*consulte médico")
- URL / short link

## Erros Comuns

1. **Capa sem número explícito:** "Hacks de energia" sem "7" não ancora tempo de leitura — taxa de conclusão cai 50%. Sempre declarar quantos.
2. **Hack longo demais:** descrição passando de 4 linhas quebra o ritmo. Cada hack deve caber no tempo de 1 respiração.
3. **CTA sem bridge do tema:** pular do hack #7 direto pra "compre creatina" quebra o contrato educativo. Sempre fazer a ponte explícita ("o hack silencioso é...").
