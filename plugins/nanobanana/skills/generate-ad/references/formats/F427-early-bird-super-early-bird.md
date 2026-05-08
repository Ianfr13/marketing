---
id: F427
template_version: 2.0
name: Early Bird / Super Early Bird
category: Product Launch
subcategory: Tiered Pre-Launch Pricing
industry: multi
ad_type: static
angles:
- urgencia
- ancoragem-preco
- escassez-quantidade
- recompensa-velocidade
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- pre-lancamento
- lista-vip-aquecimento
- early-revenue
avoid_for:
- premium-luxo-sem-desconto
- brand-awareness
- cold-audience
event_tags:
- pre-launch
- super-early-bird
- early-access-pricing
- tier-drop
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
    reason: Native — tabela de tiers é promo, não editorial
  - id: taboola_midarticle
    reason: Native — preços agressivos reprovados
  - id: yt_masthead
    reason: 16:9 não acomoda 3 tiers lado a lado legíveis
  - id: gdn_leaderboard
    reason: 728x90 não comporta comparativo de tiers
  - id: gdn_mobile_banner
    reason: 320x50 sem espaço para preços + vagas
  - id: fb_right_column
    reason: Low-res apaga a hierarquia de preços
template_color_defaults:
  BG_PRIMARY: '#FAF7F2'
  TEXT_PRIMARY: '#0A0A0A'
  TEXT_PRIMARY_2: '#6B7280'
  TEXT_MUTED: '#E5E7EB'
  TEXT_MUTED_2: '#DC2626'
  BADGE_BG: '#10B981'
  CTA_BG: '#0A0A0A'
  CTA_TEXT: '#FFFFFF'
---

# Early Bird / Super Early Bird

Anúncio estático que apresenta 3 tiers escalonados de preço — Super Early Bird (esgotado ou riscado), Early Bird (ativo com contador de vagas), Preço Cheio (futuro). Usar em pré-lançamentos de produtos, eventos ou cursos para ancorar valor e criar urgência por degrau.

## Psicologia

- **Ancoragem em cascata:** mostrar 3 níveis de preço faz o atual parecer "oportunidade agora" comparado ao próximo mais caro — sem precisar descontar do preço real.
- **Custo oportunidade visível:** "Super Early Bird: ESGOTADO" riscado mostra que quem demorou perdeu — amplifica ação imediata no tier vigente.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco #FFFFFF ou creme suave #FAF7F2 (confiança + clareza)
- Tier ativo: card com destaque em accent color (verde #10B981 ou coral #E94560) + borda colorida 3px
- Tier esgotado: card cinza #E5E7EB com riscado + selo "ESGOTADO"
- Tier futuro: card branco com borda pontilhada cinza
- CTA: preto sólido #0A0A0A com texto branco

**Tipografia:**
- Preços: Montserrat Black, 48-64pt (maior no tier ativo)
- Nome do tier: Montserrat Bold 24pt caixa alta
- "VAGAS RESTANTES" / "ESGOTADO": Inter SemiBold 16pt
- Headline: Montserrat Bold 36pt
- CTA: Montserrat Bold 22pt caixa alta

**Iluminação:** flat/vectorial. Não usa foto. Cards com leve sombra pra separar do fundo. Tier ativo pode ter glow sutil na borda.

**Sombras:** cards com drop shadow (angle 90°, blur 16px, opacity 10%). Tier ativo com elevação maior (blur 24px, opacity 20%). Tier esgotado sem sombra (deprimido).

**Fundo:** branco/creme chapado com 2% grain ou pattern sutil de dots/linhas muito discretas. Evitar gradientes dramáticos — foco total na tabela de tiers.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 15%: headline "ECONOMIZE MAIS COMPRANDO AGORA"
2. Subheadline 1 linha: "Preço sobe quando as vagas acabam"
3. Center 55%: 3 cards de tier lado a lado (esgotado | ativo | futuro)
4. Cada card tem: nome do tier, preço, "X vagas restantes" ou status
5. Card ativo é 15% maior e destacado com borda colorida
6. Bottom: CTA grande + timer opcional abaixo
7. Logo da marca top-right

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-22%: headline
- 22-80%: 3 cards de tier empilhados verticalmente (esgotado em cima, ativo no meio maior, futuro embaixo)
- 80-90%: CTA
- 90-100%: logo (pode ser cortado)

**16:9:** NÃO SUPORTADO. 3 cards lado a lado em wide ficam ou muito pequenos ou muito achatados — hierarquia "ativo vs outros" se perde. Usar F424 (crowdfunding) com update textual se precisar wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a three-tier early-bird pricing ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} by {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with 2% subtle grain, very faint dot pattern at 2% opacity
- Top 15%: headline "{HEADLINE_PT}" in {TEXT_PRIMARY}, Montserrat Bold 2 lines, centered
- Below headline (17-22%): subheadline "{SUBHEADLINE_PT}" in {TEXT_PRIMARY_2}, Inter SemiBold, centered
- Center (25-78%): three tier cards laid out horizontally with 24px gaps:
 * LEFT CARD (Super Early Bird - SOLD OUT): slightly gray background {TEXT_MUTED}, tier name "{TIER1_NAME}" in Montserrat Bold uppercase, price "{CURRENCY_SYMBOL}{TIER1_PRICE}" with diagonal strike-through line, "ESGOTADO" stamp in {TEXT_MUTED_2} rotated -8 degrees overlaid, slightly smaller scale than middle card
 * MIDDLE CARD (Early Bird - ACTIVE): bright white background with 3px {BADGE_BG} border, soft elevation shadow, 15% larger than side cards, tier name "{TIER2_NAME}", large price "{CURRENCY_SYMBOL}{TIER2_PRICE}" in Montserrat Black, below price "{TIER2_SPOTS_LEFT} VAGAS RESTANTES" in green pill badge
   * RIGHT CARD (Full Price - FUTURE): white background with dashed gray border, tier name "{TIER3_NAME}", price "{CURRENCY_SYMBOL}{TIER3_PRICE}" in gray Montserrat Bold, label "A PARTIR DE {TIER3_START_DATE}" in small gray text beneath
- Below cards (80-90%): solid rectangular CTA button filled with {CTA_BG}, white bold text "{CTA_TEXT}" in Montserrat Bold uppercase, centered, button occupies 70% width
- Optional below CTA: thin timer strip showing time remaining in active tier
- Top-right corner: small {BRAND_NAME} logo in navy

STYLE:
- Clean commercial pricing-table aesthetic (SaaS pricing page meets event registration)
- All text elements use solid flat colors with correct spelling mandatory
- Clear visual hierarchy: middle card dominates, left is defeated, right is aspirational
- No photography, pure graphic/typographic composition
- Mobile-first: each tier card legible at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Middle active tier card
2. Headline
3. CTA button
4. Left sold-out tier
5. Right future tier
6. Subheadline
7. Logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-22%): headline centered
- Middle (22-82%): three tier cards stacked vertically with 16px gaps
  - Top card: TIER1 sold-out (gray with stamp)
  - Middle card: TIER2 active (WHITE, green border, LARGEST scale, centered prominence)
  - Bottom card: TIER3 future (white dashed border, smaller)
- Lower (82-92%): CTA button full-width black
- Bottom: brand logo (can be cropped)

Everything else (palette, card styling, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Longevity Complex"` |
| `HEADLINE_PT` | sim | — | `"ECONOMIZE MAIS\nCOMPRANDO AGORA"` |
| `SUBHEADLINE_PT` | sim | — | `"Preço sobe quando as vagas acabam"` |
| `TIER1_NAME` | sim | — | `"SUPER EARLY BIRD"` |
| `TIER1_PRICE` | sim | — | `"69"` |
| `TIER2_NAME` | sim | — | `"EARLY BIRD"` |
| `TIER2_PRICE` | sim | — | `"89"` |
| `TIER2_SPOTS_LEFT` | sim | — | `"237"` |
| `TIER3_NAME` | sim | — | `"PREÇO DE LANÇAMENTO"` |
| `TIER3_PRICE` | sim | — | `"129"` |
| `TIER3_START_DATE` | sim | — | `"15/MAI"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"launch-tiers"` (launch-tiers/event-tickets/course-pricing) |
| `TONE` | sim | `"urgent-clear"` | `"urgent-clear"` / `"event-style"` / `"saas-style"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"GARANTIR PREÇO EARLY BIRD"` | `"COMPRAR AGORA"` / `"PEGAR MEU LUGAR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (urgência tier):**
```
Super Early Bird (R$ 69): ESGOTADO em 6 dias.
Early Bird (R$ 89): 237 vagas restantes.
Lançamento (R$ 129): 15 de maio.

Quem chegar agora pega o Early Bird por R$ 89 — antes de subir R$ 40.
Link na bio.
```

**Primary Text — Variação B (clareza tática):**
```
A gente vai lançar o Longevity Complex em 3 etapas de preço:

1️⃣ Super Early Bird R$ 69 — JÁ ACABOU
2️⃣ Early Bird R$ 89 — 237 vagas hoje
3️⃣ Lançamento R$ 129 — 15 de maio

Cada tier tem 500 unidades. Quem entra agora paga R$ 40 a menos que quem espera o lançamento.
```

**Primary Text — Variação C (FOMO + prova):**
```
R$ 69 já acabou (500 pessoas correram em 6 dias).

Agora tá R$ 89 — ainda são R$ 40 a menos que o preço cheio.

237 vagas. Você tá vendo em tempo real: vai acabar também.
Passa o cartão.
```

**Título do anúncio (headline):**
- A: `Early Bird — R$ 89 (237 vagas)`
- B: `R$ 40 a menos — só até acabar`
- C: `Preço sobe em 237 vagas`

## Variações A/B do Formato

1. **V1 — Fundo escuro premium:** troca creme por preto #0A0A0A + texto branco + accent dourado no tier ativo. Estética "evento premium / masterclass" em vez de "pricing table SaaS".
2. **V2 — Progress bar por tier:** adiciona abaixo de cada card uma mini barra de progresso mostrando % das vagas ocupadas. Reforço visual da urgência vinda por tier.
3. **V3 — Timer embutido no tier ativo:** no card do meio, inclui "ACABA EM 14:37:58" visível no topo do card. Dobro de gatilho (vagas + tempo) — usar com moderação (só quando tem deadline real curto).

## Compliance (BR)

- **CDC:** tiers e preços anunciados devem ser reais e cumpridos. Se "Super Early Bird R$ 69" não existiu (não foi vendido a esse preço), é propaganda enganosa. Documentar vendas reais do tier anterior.
- **Meta Ads:** estrutura de pricing tiers é permitida, mas evitar "última chance" em loop — políticas de escassez falsa rejeitam. Fechar tier quando as vagas acabam de verdade.
- **Produto saúde (Douravita):** pricing não pode incluir claim terapêutico ("R$ 89 — curou minha fadiga"). Manter mensagem em preço/escassez, não em efeito.

## Export Specs

- Formato: PNG (preferido — texto e cards nítidos) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F427-{produto}-tiers-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Carimbo "ESGOTADO" estilizado (modelo gera inconsistente)
- Timer dinâmico abaixo do CTA
- QR code
- URL / short link
- Logo grande da marca (manter pequeno no template)
- Disclaimer "*vagas por ordem de compra, não reembolsável"

## Erros Comuns

1. **Diferença de preço pequena entre tiers:** se Early Bird é R$ 89 e Cheio é R$ 95, o incentivo é inexistente. Diferença mínima eficaz é 20-30% entre tiers para que o anchor funcione.
2. **Tier 1 sem "ESGOTADO" claro:** se o primeiro tier ainda parece disponível, enfraquece a pressão do segundo. Stamp grande + riscado + cor mais apagada são todos necessários.
3. **CTA genérico ("Comprar agora"):** formato é tier-específico — CTA deve citar o tier atual ("Garantir Early Bird", "Pegar meu lugar no tier 2") para reforçar a oferta específica.
