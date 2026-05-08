---
id: F376
template_version: 2.0
name: Endowed Progress / Head Start
category: Psychology, Viral & Trends
subcategory: Progress & Momentum
industry: multi
ad_type: static
angles:
- endowed-progress
- head-start
- free-boost
- loyalty-seed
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
- lead-gen
- loyalty-program
- onboarding
- first-purchase
avoid_for:
- retargeting-bofu
- venda-direta-alta-ticket
- cold-super-frio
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
    reason: Native — UI de progresso parece captura de app
  - id: taboola_midarticle
    reason: Native — contexto de onboarding não casa com editorial
  - id: yt_masthead
    reason: 16:9 — layout vertical-first
  - id: gdn_leaderboard
    reason: 728x90 — barra de progresso + prêmio + CTA não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — pequeno demais
  - id: fb_right_column
    reason: Low-res desktop — UI de progresso não lê
template_color_defaults:
  BG_PRIMARY: '#FAF6F0'
  BADGE_BG: '#E8C547'
  BADGE_TEXT: '#10B981'
  TEXT_PRIMARY: '#1E3A5F'
  TEXT_PRIMARY_2: '#2A2A2A'
  ACCENT: '#E5E7EB'
  CTA_TEXT: '#FFFFFF'
---

# Endowed Progress / Head Start

Anúncio estático que entrega progresso "de graça" para começar — "você já tem 2 selos carimbados do cartão fidelidade", "já liberamos 20% do seu kit", "primeiros 5 dias grátis já contam". Diferente do Goal Gradient (que assume progresso pessoal), o Endowed Progress REGALA o ponto inicial. Usar para lead-gen, loyalty seed, onboarding incentivado.

## Psicologia

- **Endowed Progress Effect (Nunes-Dreze):** um cartão fidelidade 2/10 com 2 grátis converte muito mais que um cartão 0/8 do mesmo valor — a sensação de "já comecei" é poderosa.
- **Sunk Cost Anticipation:** uma vez que o usuário recebe o head start, abandonar "perde" o progresso — aumenta retenção.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white #FAF6F0 ou azul claro #EAF2FB — feel app/dashboard amigável
- Cartão de progresso: branco #FFFFFF com borda rounded
- Selos/estrelas preenchidas (head start): dourado (#E8C547) ou verde (#10B981)
- Selos/estrelas vazias (restantes): cinza claro #E5E7EB
- Destaque "GRÁTIS" ou "JÁ SEU": verde positivo ou dourado
- CTA: cor primária sólida (azul #2563EB ou verde #10B981) com texto branco

**Tipografia:**
- Headline: Inter Bold ou Playfair SemiBold — tom de "presente/anúncio bom"
- Número de progresso (ex: "2/10"): ultra-bold condensada
- Body: Inter Regular
- CTA: Inter SemiBold caixa alta

**Iluminação do produto (se houver):** soft overcast, feel friendly-retail. Nada dramático. Sombra suave.

**Fundo:** sólido claro, 1-2% noise. Opcional: mini-confetti ou estrelas sutis em canto para sinalizar presente (max 10% opacidade).

**Saturação:** média. Destaque do head start em saturação mais alta que o fundo.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top (10%): tag "VOCÊ GANHOU" ou "HEAD START GRÁTIS" em dourado/verde
2. Headline (12-30%): "Já começamos por você"
3. Centro (30-60%): cartão de progresso visual — 10 selos/estrelas/círculos em linha, primeiros 2-3 preenchidos com cor destaque + tick/check, rest em cinza. Opcional: mini-produto ao lado como referência do prêmio
4. Progresso textual (60-70%): "2 de 10 carimbos já seus"
5. Contexto/prêmio (70-80%): "Complete o cartão e ganhe Kit Rotina grátis"
6. CTA (80-92%): "ATIVAR MEU CARTÃO"
7. Microcopy (92-98%): "Válido por 60 dias"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-10%: tag
- 10-25%: Headline
- 25-55%: Cartão de progresso centralizado (selos em 2 linhas de 5)
- 55-70%: progresso textual + prêmio
- 70-85%: CTA
- 85-100%: microcopy validade

**16:9:** NÃO SUPORTADO. Cartão de selos em formato wide fica desproporcional. Usar F372 (Almost There) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a friendly Endowed Progress / Head Start ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (head-start card layout):
- Background: {BG_PRIMARY}, 1% subtle paper grain, very calm, maybe 5 tiny gold confetti dots scattered in top corners at 10% opacity to hint at "gift"
- Top 10%: small all-caps celebratory tag "{GIFT_TAG}" (e.g., "VOCÊ GANHOU", "HEAD START GRÁTIS") in {BADGE_BG} or {BADGE_TEXT} with a small present/gift icon
- Headline (12-28%): friendly headline "{HEADLINE}" (e.g., "Já começamos por você") in {TEXT_PRIMARY} or grafite {TEXT_PRIMARY_2}, sentence case, centered
- Center (30-60%): a visual progress card — 10 equal segments/stamps/stars arranged in a horizontal row, the first {HEAD_START_COUNT} stamps are filled with the accent color {ACCENT_COLOR} (gold or green) and a small check mark inside each, the remaining stamps are {ACCENT} empty circles. Beside the card, a small product thumbnail {PRODUCT_HERO_VISUAL} representing the prize
- Textual progress (60-70%): "{PROGRESS_TEXT}" (e.g., "2 de 10 carimbos já seus") in Inter Bold grafite
- Prize context (70-80%): "{PRIZE_CONTEXT}" (e.g., "Complete e ganhe Kit Rotina grátis") in smaller Inter Regular
- CTA (80-92%): solid rectangular button in accent color with white bold caps "{CTA_TEXT}" (e.g., "ATIVAR MEU CARTÃO"), rounded corners 8px
- Bottom (92-98%): small gray microcopy "{VALIDITY_MICROCOPY}" (e.g., "Válido por 60 dias")

STYLE:
- Friendly, warm, gift-feel — like unwrapping something small
- Clean dashboard UI, readable UX-like elements
- All text correct spelling mandatory
- Head start stamps clearly filled and visually "won"
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Head start progress card (stamps)
2. Headline
3. Progress text
4. CTA
5. Prize context
6. Validity microcopy (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (0-10%): gift tag
- 10-25%: Headline
- 25-55%: Progress card — 10 stamps arranged in 2 rows of 5, first {HEAD_START_COUNT} filled
- 55-70%: progress text + prize context
- 70-85%: CTA full-width
- 85-100%: validity microcopy

Everything else (palette, warm gift-feel, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Cartão Fidelidade Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"small creatine jar as prize"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"friendly"` | `"friendly"` / `"gift"` / `"app-clean"` |
| `GIFT_TAG` | sim | `"VOCÊ GANHOU"` | `"HEAD START GRÁTIS"` / `"BÔNUS DE BOAS-VINDAS"` |
| `HEADLINE` | sim | — | `"Já começamos por você"` |
| `HEAD_START_COUNT` | sim | `2` | `2` / `3` (recomendado 2-3 de 10) |
| `TOTAL_STAMPS` | sim | `10` | `10` / `8` / `6` |
| `ACCENT_COLOR` | sim | `"gold #E8C547"` | `"green #10B981"` |
| `PROGRESS_TEXT` | sim | — | `"2 de 10 carimbos já seus"` |
| `PRIZE_CONTEXT` | sim | — | `"Complete e ganhe Kit Rotina grátis"` |
| `CTA_TEXT` | sim | `"ATIVAR CARTÃO"` | `"VER MEU PROGRESSO"` |
| `VALIDITY_MICROCOPY` | sim | — | `"Válido por 60 dias"` |
| `TONE` | sim | `"warm-friendly"` | `"warm-friendly"` / `"celebratory"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (presente direto):**
```
A gente adiantou 2 selos pra você. 🎁

Cartão Rotina Douravita: a cada compra, 1 selo. Complete 10 e ganha 1 Kit Rotina completo (R$ 249).

Você já começa com 2. Faltam 8.
```

**Primary Text — Variação B (momentum):**
```
20% do caminho pro Kit Rotina grátis: já seu.

Sem fazer nada, você ganha 2 selos iniciais no cartão fidelidade. Faltam 8 pra destravar 1 kit completo grátis.

Ativa agora e começa de fato.
```

**Primary Text — Variação C (calma):**
```
Não é desconto. É presente.

2 selos do cartão fidelidade Douravita, prontos pra você começar. Faltam 8 pra um Kit Rotina grátis.

Ativa quando quiser. Válido 12 meses.
```

**Título do anúncio (headline):**
- A: `Você ganhou 2 selos. Faltam 8.`
- B: `Head start grátis no cartão fidelidade`
- C: `20% do caminho · já seu`

## Variações A/B do Formato

1. **V1 — Barra de progresso ao invés de selos:** formato linear (progress bar 20% preenchida) no lugar do cartão de selos — funciona melhor para onboarding de serviço/SaaS.
2. **V2 — 3 selos iniciais (ao invés de 2):** mais head start = mais conversão de ativação. Mas custo de margem sobe — testar economics.
3. **V3 — Ícones temáticos ao invés de selos genéricos:** cada "selo" é um ícone do benefício (pote pequeno, estrela, coração). Mais lúdico, melhor para público 18-35.

## Compliance (BR)

- **CDC Art. 30:** se anuncia "2 selos grátis", tem que entregar — promessa vincula. Implementar backend real.
- **Meta Ads:** programa de fidelidade falso = ban. A landing precisa ter cadastro real e sistema funcional.
- **Produto saúde (Douravita):** prêmio "Kit Rotina grátis" não pode implicar uso clínico obrigatório — descrever como "amostra/presente", não como "tratamento".

## Export Specs

- Formato: PNG (preferido — UI precisa crisp pixels) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F376-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay:
- Seta dentro do CTA
- QR code
- Logo da marca em miniatura
- Termos e condições do programa de fidelidade
- URL / short link
- Selos regulatórios (ANVISA)

## Erros Comuns

1. **0 de X selos preenchidos:** quebra o ponto — precisa ter 2-3 pré-preenchidos para ativar endowed progress.
2. **Total absurdo (20+ selos):** se o objetivo parece inatingível, o head start não motiva — ficar em 6-10 selos totais.
3. **Sem prêmio claro:** "complete seu cartão" sem dizer o que ganha elimina a motivação — sempre tornar o prêmio concreto e visível.
