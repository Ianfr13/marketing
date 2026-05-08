---
id: F350
template_version: 2.0
name: Results Timeline / What to Expect
category: EdTech, Courses & Coaching
subcategory: Expectation Setting & Trust Building
industry: multi
ad_type: static
angles:
- transformation
- expectativa-realista
- prova-processo
- confianca
funnel_stages:
- mofu
funnel_stage_primary: bofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- course-launch
- brand-awareness
- trust-building
avoid_for:
- premium-luxo
- urgencia-pura
- impulso-rapido
event_tags:
- launch
- seasonal
- new-year
- january-fitness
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
    reason: Native — timeline de resultado soa promessa, viola native
  - id: taboola_feed_square
    reason: Native — formato multi-checkpoint é confuso em thumbnail
  - id: taboola_midarticle
    reason: Native — estrutura de promessa temporal quebra fluxo editorial
  - id: yt_masthead
    reason: 16:9 — timeline vertical perde hierarquia em wide
  - id: gdn_leaderboard
    reason: 728x90 — não cabe 3+ checkpoints temporais
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para timeline
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_marketplace
    reason: Marketplace não combina com promessa de resultado gradual
  - id: fb_right_column
    reason: Low-res — tipografia de timeline fica ilegível
template_color_defaults:
  BG_PRIMARY: '#F5F1E8'
  TEXT_PRIMARY: '#0A0A0A'
  ACCENT: '#064E3B'
  ACCENT_2: '#10B981'
  TEXT_PRIMARY_2: '#1F2937'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
---

# Results Timeline / What to Expect

Anúncio estático que mostra uma linha do tempo de resultados progressivos — "Semana 1", "Semana 2", "Mês 1" — com o micro-resultado esperado em cada checkpoint. Usar para reduzir desconfiança em produtos/cursos com entrega gradual (suplemento, curso online, coaching, rotina de saúde).

## Psicologia

- **Expectativa realista ancora confiança:** quebrar a jornada em marcos específicos reduz o "isso funciona mesmo?" e aumenta commit do prospect.
- **Efeito IKEA antecipado:** ao visualizar onde ele vai estar em 30 dias, o cérebro já começa a se identificar com o resultado — reduz taxa de cancelamento.

## Visual DNA

**Paleta (uso exato):**
- Fundo: bege suave (#F5F1E8) ou branco-off (#FAFAF7) — tom tranquilo, de confiança
- Linha do tempo: verde profundo (#064E3B) ou azul marinho (#0B1120)
- Checkpoints ativos: círculo preenchido verde vivo (#10B981)
- Checkpoints futuros: círculo outline cinza (#9CA3AF)
- Headline: preto absoluto (#0A0A0A)
- Texto de cada checkpoint: cinza escuro (#1F2937)
- CTA: preto (#000000) com texto branco

**Tipografia:**
- Headline: Montserrat Bold caixa alta, 2 linhas
- Label do checkpoint ("SEMANA 1", "MÊS 1"): Inter Bold uppercase, 18-22pt
- Resultado do checkpoint: Inter Regular, 14-18pt, 2 linhas máx
- CTA: Montserrat Bold

**Iluminação:** minimal — o formato é tipográfico/infográfico, não fotográfico. Se houver ícones (raio, coração, seta), flat design 2D sem sombra forte. Opcional: um mockup do produto pequeno no canto top-right com key light 45° soft.

**Fundo:** papel texturizado suave (3% grain warm) — reforça sensação de "plano de ação" manuscrito, confiável.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Headline topo 15%: "O QUE ESPERAR NOS PRIMEIROS 30 DIAS"
2. Linha horizontal espessa atravessando o centro (ou vertical em 4:5)
3. 3 a 4 checkpoints espaçados na linha:
   - Círculo verde + label "SEMANA 1" + 1 linha de resultado
   - Círculo verde + label "SEMANA 2" + 1 linha de resultado
   - Círculo verde + label "MÊS 1" + 1 linha de resultado
   - (Opcional) Círculo outline + label "MÊS 3" + "resultado duradouro"
4. Bottom 15%: CTA retangular + micro-frase "*resultados individuais variam"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Top 10%: Headline centralizado
- Linha vertical central do pixel 300 ao pixel 1700
- Checkpoints verticais espaçados: 3 ou 4, cada um com círculo + label + resultado curto
- Bottom 10%: CTA full-width
- Ícone pequeno (raio/coração) dentro de cada círculo

**16:9:** NÃO SUPORTADO. Timeline perde hierarquia em formato wide — preferir F125 (banner) ou layout em carrossel (C##).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a trust-first Results Timeline ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal timeline layout):
- Background: soft warm off-{BG_PRIMARY} with subtle 3% paper grain texture
- Top 15% area: headline "{HEADLINE}" in bold {TEXT_PRIMARY} uppercase, Montserrat Bold style, max 2 lines, left-aligned
- Mid area (30% to 70% of image height): thick horizontal timeline line in {ACCENT} stretching 80% of image width, ending with a subtle arrowhead
- On the timeline: {CHECKPOINT_COUNT} evenly-spaced checkpoints, each consisting of:
 - A {ACCENT_2} filled circle (80px diameter) with a small flat white icon inside (lightning bolt / heart / sparkle / check)
  - Directly above the circle: bold uppercase label "{CHECKPOINT_LABEL}" in Inter Bold {ACCENT}
  - Directly below the circle: short result text "{CHECKPOINT_RESULT}" in Inter Regular {TEXT_PRIMARY_2}, max 2 lines, 14-16pt
- Optional product mockup in top-right corner (15% width): {PRODUCT_HERO_VISUAL}, soft studio lighting from top-left 45 degrees, minimal drop shadow
- Bottom 10%: centered CTA button "{CTA_TEXT}" in {CTA_BG} with white bold text, rectangular rounded corners
- Very bottom line: tiny disclaimer "{DISCLAIMER}" in 40% opacity gray

CHECKPOINTS:
- Checkpoint 1: {C1_LABEL} — {C1_RESULT}
- Checkpoint 2: {C2_LABEL} — {C2_RESULT}
- Checkpoint 3: {C3_LABEL} — {C3_RESULT}
- Checkpoint 4 (optional): {C4_LABEL} — {C4_RESULT} (shown as outline circle if aspirational future)

STYLE:
- Editorial infographic design, trust-building, honest medical-adjacent feel
- Flat 2D icons only, all text solid flat colors, correct spelling mandatory
- No dramatic lighting on UI elements
- Scroll-stopping: timeline readable at Instagram thumbnail size (~300px tall)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Timeline with checkpoints 1-3
3. Product mockup
4. CTA
5. Checkpoint 4 (can be cropped)
6. Disclaimer (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical timeline layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 8-18%: Headline centered
- 18-90%: Vertical timeline line running center-aligned, with checkpoints stacked vertically
  - Each checkpoint: circle on the line, label to the right, result below in 2 lines
  - Space evenly between 4 checkpoints
- 90-95%: CTA button full-width

Everything else (style, palette, typography, icons) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | não | — | `"matte-black supplement jar with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` / `"digital-course"` / `"coaching"` |
| `PRODUCT_STYLE` | sim | `"trust-forward"` | `"trust-forward"` / `"clinical"` / `"warm-editorial"` |
| `HEADLINE` | sim | — | `"O QUE ESPERAR NOS\nPRIMEIROS 30 DIAS"` |
| `CHECKPOINT_COUNT` | sim | `"3"` | `"3"` / `"4"` |
| `C1_LABEL` | sim | — | `"SEMANA 1"` |
| `C1_RESULT` | sim | — | `"Mais disposição ao acordar"` |
| `C2_LABEL` | sim | — | `"SEMANA 2"` |
| `C2_RESULT` | sim | — | `"Performance nos treinos sobe"` |
| `C3_LABEL` | sim | — | `"MÊS 1"` |
| `C3_RESULT` | sim | — | `"Recuperação muscular visível"` |
| `C4_LABEL` | não | — | `"MÊS 3"` |
| `C4_RESULT` | não | — | `"Força de pegada 20% maior"` |
| `CTA_TEXT` | não | `"COMEÇAR AGORA"` | `"QUERO ESSE RESULTADO"` |
| `DISCLAIMER` | sim | `"*resultados individuais variam"` | `"*resultados individuais podem variar"` |
| `TONE` | sim | `"trustworthy"` | `"trustworthy"` / `"clinical"` / `"warm"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (expectativa realista):**
```
Não é mágica. É processo.

Semana 1: você sente que acorda mais disposto.
Semana 2: os treinos ficam mais firmes.
Mês 1: a pegada aperta mais e a recuperação é outra.

Creatina Douravita — 300g que rende 90 dias.
```

**Primary Text — Variação B (quebra de objeção):**
```
"Mas quanto tempo pra fazer efeito?"

Sinceramente: não é no primeiro dia.
Mas em 7 dias você começa a notar.
Em 30 dias, a diferença é difícil de ignorar.

Veja o que esperar, semana por semana.
```

**Primary Text — Variação C (direta):**
```
3 checkpoints. 30 dias.
Zero promessa milagrosa.

Só o que a ciência mostra que acontece quando você toma creatina todo dia.
Link na bio.
```

**Título do anúncio (headline):**
- A: `Semana 1 a Mês 1: timeline real`
- B: `O que esperar em 30 dias`
- C: `Seu plano de 30 dias`

## Variações A/B do Formato

1. **V1 — 4 Checkpoints Verticais:** versão com SEMANA 1 / SEMANA 2 / MÊS 1 / MÊS 3. Ideal para produto com resultado de longo prazo (colágeno, curso de 3 meses). Aumenta percepção de valor futuro.
2. **V2 — Timeline em Arco:** linha do tempo curvada em arco em vez de reta. Mais "jornada", menos "cronograma clínico" — testa bem em saúde/bem-estar.
3. **V3 — Com Rosto Humano:** adicione foto pequena de um rosto real sorrindo no checkpoint final. Forte em prova social implícita, mas requer release de imagem. Use para retargeting quente.

## Compliance (BR)

- **ANVISA (suplementos/saúde):** NUNCA prometer cura, tratamento ou prevenção de doença. Resultados devem ser apresentados como "sensações" e "variação esperada" — nunca como garantia clínica. "Resultados individuais variam" obrigatório.
- **CDC Art. 37:** propaganda enganosa se o resultado prometido é estatisticamente improvável. Basear checkpoints em estudo real ou em média observada (>60% dos usuários).
- **Meta Ads:** política proíbe "before/after" com exageros. Formato de timeline é mais aceito, mas evitar números absolutos de perda de peso/ganho de músculo.

## Export Specs

- Formato: PNG (preferido — texto nítido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F350-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Ícones muito detalhados dentro dos círculos (raio/coração/sparkle geram tortos — adicionar em overlay)
- QR code
- Logo da marca em miniatura
- Termos legais completos (ANVISA, CRF)
- URL / short link
- Seta final do CTA (adicionar em Figma)

## Erros Comuns

1. **Checkpoints vagos:** "você vai se sentir melhor" não ancora nada. Cada checkpoint precisa de 1 resultado sensorial específico ("disposição ao acordar", "força na pegada").
2. **Promessas absolutas sem disclaimer:** "em 30 dias você perde 5kg" sem "*resultados variam" = reprovação no Meta + violação CDC.
3. **Timeline longa demais:** mais de 4 checkpoints vira poluição visual e perde impacto. Máximo 4, ideal 3.
