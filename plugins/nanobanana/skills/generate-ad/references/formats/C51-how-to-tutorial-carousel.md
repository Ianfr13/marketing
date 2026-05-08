---
id: C51
template_version: 2.0
name: How-To Tutorial Carousel
category: Educação & Info Product
subcategory: Tutorial & Educacional
industry: multi
ad_type: carousel
angles:
- educacional
- authority
- save-worthy
- engajamento
funnel_stages:
- tofu
- mofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- brand-awareness
- save-rate
- engajamento
- autoridade
avoid_for:
- premium-luxo
- conversao-imediata
- bofu-aggressive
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
    supported: false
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
    reason: Carrossel nativo não roda em Stories — usar sequência de Stories manual
  - id: fb_stories
    reason: Idem Instagram Stories
  - id: ig_reels_cover
    reason: Reels cover é single-frame, não carrossel
  - id: yt_shorts_cover
    reason: Shorts não suporta formato carrossel
  - id: ig_explore
    reason: Explore renderiza apenas o primeiro card — hook perde contexto
  - id: fb_marketplace
    reason: Marketplace é single-image
  - id: meta_audience_network
    reason: Audience Network não suporta multi-card
  - id: taboola_feed_thumbnail
    reason: Native é single-frame
  - id: taboola_feed_square
    reason: Native é single-frame
  - id: taboola_midarticle
    reason: Native é single-frame
  - id: yt_masthead
    reason: 16:9 wide — não suporta carrossel
  - id: gdn_medium_rectangle
    reason: Display banner é single-frame
  - id: gdn_leaderboard
    reason: Display banner é single-frame
  - id: fb_right_column
    reason: Low-res desktop, single-image
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  ACCENT: '#1A1A2E'
  ACCENT_2: '#2D3142'
  ACCENT_3: '#E94560'
---

# How-To Tutorial Carousel

Carrossel educativo que ensina um processo passo a passo — cada slide representa uma etapa numerada. É o formato mais **salvo** do Instagram: serve para autoridade, alcance orgânico disfarçado de ad e aquecimento de audiência fria antes do BOFU.

## Psicologia

- **Reciprocidade educacional:** o tutorial gratuito cria dívida cognitiva — quem aprende de graça, compra depois com mais facilidade.
- **Save-worthy trigger:** formatos enumerados ("Passo 1 de 5") aumentam saves em até 3x vs. posts contínuos, e saves alimentam o algoritmo.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: off-white #F8F9FA ou creme #FAF3E0
- Headline/números de passo: navy deep #1A1A2E
- Texto de apoio: cinza grafite #2D3142
- Accent/CTA: coral #E94560 ou verde accent #06A77D
- Linha divisória sutil: #E5E7EB

**Tipografia:**
- Números gigantes de passo: Montserrat Black, 200-280pt (dominante no slide)
- Headline de passo: Montserrat Bold, 44pt caixa alta
- Corpo descritivo: Inter Regular, 24pt
- Slide final CTA: Montserrat ExtraBold

**Iluminação do produto (quando aparecer nos slides):** key light a 45° topo-esquerda, soft diffused (não hard), specular leve. Drop shadow: ângulo 45°, blur 16px, opacidade 20% — estética editorial limpa, não promocional.

**Fundo:** cor sólida com **3% noise** adicional para evitar banding. Slide 1 (hook) pode ter gradiente sutil navy→preto para destacar do feed.

## Sequência de Slides

- **Slide 1 — Hook:** título curto com promessa ("Como fazer X em Y passos"), número total de passos visível, seta "deslize →" no rodapé.
- **Slide 2 — Passo 1:** número "01" gigante, headline do passo, 1-2 linhas de descrição, foto/ícone de apoio opcional.
- **Slide 3 — Passo 2:** mesma estrutura ("02").
- **Slide 4 — Passo 3:** mesma estrutura ("03").
- **Slide 5 — Passo 4:** mesma estrutura ("04").
- **Slide 6 — Passo 5:** mesma estrutura ("05").
- **Slide 7 — Resumo + CTA:** recap dos 5 passos em lista, ícone de "salve este post", CTA para link/produto.

Número de slides recomendado: 5-8. Menos de 4 não justifica o formato; mais de 10 tem dropoff alto.

## Layout por Aspect Ratio

**1:1 (1080x1080 — ig_feed/fb_feed secondary):**
- Slide 1: Headline centralizada 50% altura, badge "5 PASSOS" no topo, seta "→" rodapé.
- Slides 2-6: Número grande à esquerda (40% largura), headline+body à direita.
- Slide 7: Mini-grid 2x3 com ícones de recap, CTA button centralizado no rodapé.

**4:5 (1080x1350 — recomendado ig_feed/fb_feed):**
- Slide 1: Número total "5" top-left, headline 3 linhas center, seta bottom-right, marca top-right pequena.
- Slides 2-6: Número "0X" top-left (ocupa 35% largura), headline abaixo do número (2 linhas max), body text meio, ícone/imagem de apoio bottom (40% altura).
- Slide 7: Lista numerada dos 5 passos (cada linha 100px), CTA retangular bottom (80px altura).

**9:16 NÃO SUPORTADO.** Carrossel não roda em Stories/Reels. Para versão vertical, usar formato F135 (Tutorial Static) como série sequencial de Stories.

**16:9 NÃO SUPORTADO.** Ratio wide não suporta carrossel Meta.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5) — gerar um prompt por slide

```nano-banana-template
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} in a How-To Tutorial Carousel for {PRODUCT_NAME}, aspect ratio {ASPECT_RATIO}.

GLOBAL STYLE (identical across all slides):
- Background: {BG_PRIMARY} with 3% subtle film grain, no banding
- Typography family: Montserrat for headlines, Inter for body
- Palette: {ACCENT} for primary text, graphite {ACCENT_2} for body, {ACCENT_3} for accent
- Photographic style when product appears: studio lighting, soft diffused key light from top-left at 45 degrees, clean editorial feel, drop shadow at 45 degrees 20% opacity
- Correct spelling mandatory, all flat-color typography, no decorative gradients on text
- Output text in {LANGUAGE}

SLIDE-SPECIFIC COMPOSITION: {SLIDE_COMPOSITION}

LAYER PRIORITY (if model must crop, keep in this order):
1. Step number (large numeral)
2. Step headline
3. Body description
4. Supporting visual
5. Swipe arrow
6. Brand mark

Aspect ratio: {ASPECT_RATIO}
```

### Per-Slide Overrides

**Slide 1 (Hook):**
```
SLIDE_COMPOSITION:
- Top 15%: small brand wordmark {BRAND_NAME} in navy, pill badge "{TOTAL_SLIDES} PASSOS" in coral
- Center 40-70%: headline "{HOOK_HEADLINE}" in navy Montserrat Black, max 3 lines, uppercase
- Below headline: one-line promise "{HOOK_SUBTEXT}" in graphite Inter Regular
- Bottom-right: arrow glyph "→" with label "deslize" in coral
```

**Slides 2 through N-1 (Steps):**
```
SLIDE_COMPOSITION:
- Top-left: giant numeral "{STEP_NUMBER_PADDED}" in navy Montserrat Black, occupying 35% of image width
- Right of numeral: step title "{STEP_TITLE}" in navy bold uppercase, max 2 lines
- Middle: body description "{STEP_BODY}" in graphite Inter Regular, max 4 lines
- Bottom 35%: supporting photographic vignette of {STEP_VISUAL} with soft studio lighting, 45-degree key light, clean drop shadow, product or gesture in frame
- Bottom-right corner: small arrow glyph "→"
```

**Slide N (Recap + CTA):**
```
SLIDE_COMPOSITION:
- Top 15%: headline "{RECAP_HEADLINE}" in navy bold
- Center 20-75%: numbered list of all {TOTAL_SLIDES_MINUS_TWO} steps, each line with coral step number and navy step title
- Bottom 15-25%: coral rectangular CTA button with white uppercase text "{CTA_TEXT}"
- Bottom-right: bookmark icon outline with label "SALVE ESTE POST" in graphite
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `BRAND_NAME` | sim | — | `"DOURAVITA"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"minimalist"` / `"premium"` |
| `TONE` | sim | `"educacional"` | `"educacional"` / `"autoridade"` / `"amigavel"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `HOOK_HEADLINE` | sim | — | `"COMO TOMAR CREATINA CORRETAMENTE"` |
| `HOOK_SUBTEXT` | sim | — | `"o guia de 5 passos validado por nutricionistas"` |
| `TOTAL_SLIDES` | sim | `7` | `5`, `6`, `7`, `8` |
| `STEP_TITLE` | sim (por slide) | — | `"DOSE CERTA"` |
| `STEP_BODY` | sim (por slide) | — | `"5g por dia, todos os dias — sem ciclar."` |
| `STEP_VISUAL` | sim (por slide) | — | `"dosador com pó branco sobre bancada de mármore"` |
| `RECAP_HEADLINE` | sim | `"RESUMO"` | `"RESUMO DOS 5 PASSOS"` |
| `CTA_TEXT` | sim | `"SAIBA MAIS"` | `"QUERO A MINHA"` / `"BAIXAR PDF"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (educacional direto):**
```
Quase ninguém toma creatina do jeito certo — e por isso não vê resultado.

Salvei este post pra você consultar sempre que bater dúvida. 👇

Deslize para ver os 5 passos que todo nutricionista recomenda.
```

**Primary Text — Variação B (autoridade):**
```
Depois de atender mais de 12 mil clientes, esses são os 5 erros que a gente repete 100x por dia no WhatsApp sobre creatina.

Deixa salvo.
```

**Primary Text — Variação C (curiosidade + CTA):**
```
Tomar creatina errado desperdiça dinheiro e tempo.

5 passos, 1 minuto de leitura, resultado pra sempre. →
```

**Título do anúncio (headline):**
- A: `Como tomar creatina em 5 passos`
- B: `O guia que nutricionista manda salvar`
- C: `Creatina: 5 passos validados`

## Variações A/B do Formato

1. **V1 — Dark editorial:** inverta paleta (fundo navy #0A0E27, texto branco, accent amarelo #FFD60A). Percebido como "premium tutorial" — usar para audiência 35+ com renda alta.
2. **V2 — Numerais serifa:** troque Montserrat Black por Playfair Display Black nos números de passo. Estética editorial revista — bom para beleza, saúde premium, gourmet.
3. **V3 — Foto full-bleed:** slides 2-N passam a ter foto do passo ocupando 100% do fundo, com tarja semitransparente navy 70% cobrindo o texto. Mais visual, menos "artigo de blog".

## Compliance (BR)

- **CDC + Art. 37:** passos de tutorial não podem prometer resultado garantido ("tome assim e engorda X kg"). Usar linguagem de recomendação nutricional, não terapêutica.
- **Meta Ads:** conteúdo educacional tem aprovação estável mesmo em saúde, desde que não afirme cura ou prevenção de doenças.
- **ANVISA (suplementos):** não alegar propriedades funcionais não reconhecidas. Creatina pode falar "força e massa muscular" (reconhecido) — não pode falar "queima gordura" (não reconhecido).

## Export Specs

- Formato: PNG por slide (preferido) ou JPG 90% (<1MB cada)
- Color space: sRGB
- Peso máx por slide: 1 MB
- Entregar: 1 arquivo por slide, numerados sequencialmente
- Nome do arquivo: `C51-{produto-slug}-slide-{NN}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Ícone da seta "→" (modelo gera torta 40% das vezes)
- Ícone de bookmark/salvar
- Logo pequeno da marca no rodapé dos slides
- URL / link in bio
- Selos regulatórios (ANVISA, ABNT)
- QR code se houver

## Erros Comuns

1. **Slide 1 sem promessa clara:** "5 dicas" sem completar o benefício. O hook precisa vender o valor do scroll ("5 passos pra finalmente ver resultado da creatina").
2. **Passos longos demais:** cada slide deve ter max 4 linhas de body. Se precisar de mais, divide em dois passos.
3. **CTA fraco no último slide:** "Obrigado por ler" não converte. Usar CTA transacional ("Quero a minha", "Baixar PDF completo") ou save-driven ("Salve pra não esquecer").
