---
id: F367
template_version: 2.0
name: Paradox of Choice / Simplify
category: Psychology, Viral & Trends
subcategory: Decision Architecture
industry: multi
ad_type: static
angles:
- simplification
- decision-ease
- curation
- clarity
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- reducao-friccao
- upsell-simplificado
- bundle-clarity
avoid_for:
- premium-luxo
- colecao-ampla
- customizacao-alta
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — formato tabular parece comparativo promocional
  - id: taboola_midarticle
    reason: Native — opções lado-a-lado viram CTA agressivo
  - id: yt_masthead
    reason: 16:9 — distorce as 3 colunas
  - id: gdn_leaderboard
    reason: 728x90 — estreito demais para 3 opções lado-a-lado
  - id: gdn_mobile_banner
    reason: 320x50 — impossível mostrar opções comparáveis
  - id: fb_right_column
    reason: Low-res desktop — texto das opções não lê
template_color_defaults:
  BG_PRIMARY: '#F9F7F2'
  TEXT_PRIMARY: '#1A1A1A'
  BG_PRIMARY_2: '#FFFFFF'
  BG_SECONDARY: '#E5E7EB'
  CTA_BG: '#000000'
  TEXT_MUTED: '#6B7280'
  CTA_TEXT: '#FFFFFF'
---

# Paradox of Choice / Simplify

Anúncio estático que apresenta APENAS 2 ou 3 opções claras (bom / melhor / melhor custo-benefício, ou goal-based), eliminando a paralisia por excesso. Usar quando a loja tem muitos SKUs e o cliente trava, ou para empurrar um bundle/plano recomendado em mofu/bofu.

## Psicologia

- **Paradox of Choice (Schwartz):** acima de 5-7 opções, a taxa de conversão CAI — reduzir para 3 transforma "explorar" em "decidir".
- **Decoy Effect:** a opção do meio ou destacada se torna a "óbvia" quando comparada com 2 alternativas.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white quente (#F9F7F2) ou creme claro — reduz estímulo, convida a comparar
- Cards: branco puro (#FFFFFF) com borda 1px em cinza #E5E7EB
- Opção recomendada: destaque em verde salvia (#4F7A4F) ou azul-petróleo (#1E3A5F) — borda 3px + badge "RECOMENDADO"
- Texto: preto grafite (#1A1A1A)
- CTA: preto sólido ou cor da marca, texto branco

**Tipografia:**
- Headline: serif moderna (Playfair Display) ou sans humanista (Inter Display) — tom consultivo, não agressivo
- Nome da opção: Inter SemiBold caixa alta pequena
- Preço/benefício: Inter Bold
- Body dos cards: Inter Regular

**Iluminação do produto:** key light soft a 45°, box de luz frontal para cards iguais. Sombra sutil sob os cards: ângulo 90°, blur 30px, 15% opacidade — flutuação sem agressividade.

**Fundo:** cor sólida off-white, sem noise, sem gradiente. Espaço branco é o assunto.

**Saturação:** baixa-média. Apenas a opção destacada tem cor saturada; as outras ficam em tons neutros.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline consultiva no topo (ex: "QUAL É O SEU OBJETIVO?") — centrado
2. 3 cards lado-a-lado com: mini-produto no topo, nome em caixa alta, 1 linha de benefício, preço
3. Card central (ou o desejado) com borda 3px colorida + badge "RECOMENDADO" acima
4. CTA único na base referente ao card destacado — OU 3 mini-CTAs idênticos ("Escolher")
5. Rodapé: microcopy de garantia ("30 dias" / "troca grátis")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-15%: Headline consultiva
- 15-80%: 3 cards empilhados VERTICALMENTE (não lado-a-lado), cada um ~20% da altura, card do meio com destaque
- 80-90%: CTA único
- 90-100%: microcopy de garantia

**16:9:** NÃO SUPORTADO. 3 cards lado-a-lado em wide ficam estreitos e o texto corta. Usar F307 (Horizontal Comparison Table) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a calm Paradox of Choice simplification ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} line.

COMPOSITION (3-card comparison layout):
- Background: {BG_PRIMARY}, no texture, no gradient, generous white space
- Top 12%: consultative headline "{HEADLINE}" centered, black grafite {TEXT_PRIMARY}, modern serif or humanist sans, sentence case not all caps
- Middle 60%: three product cards side by side, equal size, separated by 32px gutters
  - Each card: white background {BG_PRIMARY_2}, 1px border {BG_SECONDARY}, rounded corners 12px, subtle drop shadow 0/4/30px at 15% opacity
  - Card interior: photorealistic mini-product image (top 40% of card), goal label "{OPTION_LABEL_N}" in small caps, one benefit line, bold price "{PRICE_N}"
  - The middle card (or {RECOMMENDED_INDEX}) has a 3px accent border {ACCENT_COLOR} and a small pill badge "{RECOMMENDED_BADGE}" sitting above the card
- Bottom 15%: single {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}", centered, referring to the recommended card
- Bottom 5%: microcopy guarantee "{GUARANTEE_MICROCOPY}" in small {TEXT_MUTED}

STYLE:
- Editorial, calm, consultive — feels like a curated recommendation, not a hard sell
- Photography: soft studio light, 45 degree key, same lighting treatment on all 3 products
- All text with correct spelling mandatory
- Hierarchy strict: headline > recommended card > other cards > CTA > microcopy
- Readable at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Three product cards
3. Recommended badge + accent border
4. CTA
5. Guarantee microcopy (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (0-15%): consultative headline "{HEADLINE}"
- Middle (15-80%): three product cards stacked VERTICALLY, each card ~20% of canvas height, same card anatomy as base
- The middle card keeps the 3px accent border and "{RECOMMENDED_BADGE}" pill
- Lower (80-90%): single CTA referring to recommended card
- Very bottom: guarantee microcopy

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Linha Douravita Creatina"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"three creatine jars 100g, 300g, 600g, same matte-black lids, gold foil labels"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"premium"` / `"clean"` |
| `HEADLINE` | sim | — | `"Qual é o seu objetivo?"` |
| `OPTION_LABEL_1` | sim | — | `"COMEÇAR"` |
| `OPTION_LABEL_2` | sim | — | `"ROTINA"` |
| `OPTION_LABEL_3` | sim | — | `"ECONOMIA"` |
| `PRICE_1` | sim | — | `"R$ 59"` |
| `PRICE_2` | sim | — | `"R$ 89"` |
| `PRICE_3` | sim | — | `"R$ 149"` |
| `RECOMMENDED_INDEX` | sim | `2` | `1`/`2`/`3` |
| `RECOMMENDED_BADGE` | sim | `"RECOMENDADO"` | `"MAIS ESCOLHIDO"` / `"MELHOR CUSTO"` |
| `ACCENT_COLOR` | sim | `"#4F7A4F verde salvia"` | `"#1E3A5F azul petroleo"` |
| `CTA_TEXT` | sim | `"ESCOLHER ROTINA"` | `"QUERO ESSE"` |
| `GUARANTEE_MICROCOPY` | sim | `"Garantia 30 dias"` | `"Frete grátis acima de R$ 99"` |
| `TONE` | sim | `"consultive"` | `"consultive"` / `"friendly"` / `"premium"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (consultiva):**
```
3 opções. Nenhuma errada.

→ Testar (100g, 30 doses): primeiro contato com creatina
→ Rotina (300g, 90 doses): o que 80% dos nossos clientes pegam
→ Economia (600g, 180 doses): melhor custo por dose, 6 meses garantidos

Escolhe a que faz sentido pra sua fase.
```

**Primary Text — Variação B (decoy):**
```
Quanto tempo você quer ficar tranquilo sem precisar recomprar?

1 mês → 100g · R$ 49
3 meses → 300g · R$ 89 (economia de R$ 58)
6 meses → 600g · R$ 149 (economia de R$ 145)

Maioria escolhe 3 meses. Faz sentido pra maioria dos objetivos.
```

**Primary Text — Variação C (direta):**
```
Para não travar: pega o 300g.

É o que 8 em cada 10 clientes escolhem.
Rende 3 meses, tem o melhor custo-por-dose dentro da faixa, e dá tempo de ver resultado.

Se quiser ver os outros tamanhos, todos estão no link.
```

**Título do anúncio (headline):**
- A: `Qual é o seu objetivo?`
- B: `3 opções. Nenhuma errada.`
- C: `O que 80% dos clientes pegam`

## Variações A/B do Formato

1. **V1 — 2 cards apenas (binary choice):** reduzir a 2 opções (mensal vs. trimestral). Conversão costuma ser melhor que 3 em audiência quente/bofu.
2. **V2 — Goal-based labels:** trocar tamanhos por objetivos ("Foco", "Energia", "Recuperação"). Funciona melhor para linha multi-produto.
3. **V3 — Recomendado centralizado com borda dourada:** trocar verde salvia por dourado #C9A568 — percepção premium, converte melhor para ticket mais alto.

## Compliance (BR)

- **CDC Art. 31:** informação de preço clara e comparável obrigatória — se mostrar preço, mostrar quantidade/dose equivalente.
- **Meta Ads:** múltiplos preços numa imagem disparam revisão; manter tipografia de preço consistente e sem pixels enganosos (setas apontando que não correspondam).
- **Produto saúde (Douravita):** cada opção deve citar a mesma quantidade de princípio ativo por dose — sugerir "300g mais escolhido" sem justificar dose diferente entre versões seria omissão.

## Export Specs

- Formato: PNG (preferido para manter cards crisp) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F367-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay:
- Seta/ícone dentro do botão CTA
- QR code
- Logo da marca em miniatura
- Termos legais em fonte pequena (*consulte condições)
- URL / short link
- Selos regulatórios (ANVISA)

## Erros Comuns

1. **4+ opções:** volta à paralisia — ficar em 2 ou 3, nunca mais.
2. **Recomendado pouco diferenciado:** se a borda destaque é 1px ou a cor é sutil, o cérebro não identifica o "decoy winner" — 3px de borda + badge é mínimo.
3. **Preços inconsistentes:** dose/grama por opção precisa ser proporcional ou o cliente desconfia — mostrar "R$/dose" resolve.
