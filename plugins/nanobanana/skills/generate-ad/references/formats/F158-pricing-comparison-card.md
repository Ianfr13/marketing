---
id: F158
template_version: 2.0
name: Pricing Comparison Card
category: B2B, SaaS & Lead Gen
subcategory: Pricing & Plans
industry: tech
ad_type: static
angles:
- comparison
- transparencia
- ancoragem-preco
- decisao-rapida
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
- lead-gen
- trial-signup
- upgrade-plano
avoid_for:
- premium-luxo
- cold-audience
- brand-awareness
- produtos-emocionais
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
  - id: ig_stories
    name: Instagram Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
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
    reason: Native — card de preço agressivo viola diretrizes editoriais
  - id: taboola_feed_square
    reason: Native — tabela de planos parece retail
  - id: taboola_midarticle
    reason: Native — preço destacado não encaixa em contexto editorial
  - id: yt_masthead
    reason: 16:9 não acomoda 3 colunas legíveis em thumbnail wide
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para 3 tiers + CTAs
  - id: gdn_mobile_banner
    reason: 320x50 — inviável para tabela comparativa
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop — texto de tiers ilegível
template_color_defaults:
  TEXT_PRIMARY: '#1A1A2E'
  CTA_BG: '#FFFFFF'
  CTA_TEXT: '#E5E7EB'
  CTA_TEXT_2: '#10B981'
  CTA_TEXT_3: '#FFD60A'
  CTA_TEXT_4: '#E94560'
  TEXT_MUTED: '#6B7280'
---

# Pricing Comparison Card

Anúncio estático que exibe 2-3 tiers de preço lado a lado como uma mini pricing page dentro do feed — cada coluna com nome do plano, valor, bullets de benefícios e CTA. Usar quando o objetivo é conversão direta de MOFU/BOFU e quando a decisão depende de comparar opções.

## Psicologia

- **Ancoragem e Decoy Effect:** exibir 3 tiers faz o intermediário parecer "o inteligente" — o cérebro escolhe por contraste, não por mérito absoluto.
- **Transparência reduz fricção:** preço visível antes do clique filtra tráfego e entrega leads mais quentes à landing.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white #F8F9FA ou azul-marinho profundo #1A1A2E
- Card neutro: branco #FFFFFF com borda #E5E7EB 1px
- Card destaque (plano recomendado): azul #1E40AF ou roxo #6D28D9, com shadow suave
- Texto primário: #1A1A2E
- Texto secundário: #6B7280
- CTA destaque: #E94560 (vermelho-rosa) com texto branco
- Selo "MAIS POPULAR": amarelo #FFD60A ou verde #10B981

**Tipografia:**
- Nome do plano: Montserrat Bold 32pt caixa alta
- Preço principal: Montserrat Black 56-64pt
- Bullets: Inter Regular 18-20pt
- CTA: Montserrat SemiBold 20pt

**Iluminação:** ambiente flat sem sombras fortes — é UI, não produto. Cards têm drop shadow sutil (0px 4px 12px rgba(0,0,0,0.08)) para elevação.

**Fundo:** sólido ou gradiente linear muito suave. Adicionar 3% noise para evitar banding em compressão Meta.

**Saturação:** cores corporativas contidas; apenas o card-destaque e o CTA usam saturação alta.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline top-center em 1 linha: "Escolha o plano ideal" ou benchmark "Seu time merece [benefício]"
2. 3 cards paralelos ocupando 80% da largura, espaçamento de 16px entre eles
3. Card do meio elevado 8-12px com borda destacada e selo "MAIS POPULAR" flutuando no topo
4. Cada card: nome do plano, preço grande, "/mês", 3-4 bullets com checkmarks coloridos, botão CTA individual
5. Bottom strip: garantia ("Cancele quando quiser") em fonte leve

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: Headline compacta
- 10-85%: 3 cards empilhados verticalmente (não lado a lado) — ordem Basic → Pro → Business
- Card central (Pro) com altura 15% maior e selo "MAIS POPULAR"
- 85-95%: CTA consolidado "Ver todos os planos"

**16:9:** NÃO SUPORTADO. Formato horizontal wide comprime os cards a ponto de ilegibilidade em thumbnail. Usar F167 (Product Demo Screenshot Card) para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean Pricing Comparison Card ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal 3-column layout):
- Background: solid {BACKGROUND_COLOR} with subtle 3% noise texture, no banding
- Top-center: headline "{HEADLINE}" in Montserrat Bold uppercase, {TEXT_PRIMARY}, single line, max 6 words
- Three pricing cards arranged side-by-side, each occupying 30% of width with 16px gap:
  - Left card (Tier 1 — "{TIER_1_NAME}"): white background {CTA_BG}, 1px border {CTA_TEXT}, 12px rounded corners, plan name top, massive price "{CURRENCY_SYMBOL}{TIER_1_PRICE}/mo" in Montserrat Black, three benefit bullets with small green checkmark {CTA_TEXT_2}, solid outlined CTA button "{CTA_TEXT}" at bottom
 - Center card (Tier 2 — "{TIER_2_NAME}", HIGHLIGHTED): elevated 12px above others, background {HIGHLIGHT_COLOR}, white text inside, {CTA_TEXT_3} pill badge "{POPULAR_LABEL}" floating at top edge with -5 degrees rotation, massive price in white, four benefit bullets with white checkmarks, {CTA_TEXT_4} CTA button
  - Right card (Tier 3 — "{TIER_3_NAME}"): same style as left card but with four bullets including premium-tier features
- Bottom-center: thin reassurance line "{GUARANTEE_TEXT}" in Inter Regular 16pt {TEXT_MUTED}
- Soft drop shadow beneath all three cards: 0px 4px 12px rgba(0,0,0,0.08)

STYLE:
- Corporate SaaS aesthetic, clean flat UI design, no gradients inside cards
- All typography flat-color with correct spelling mandatory
- Center card visually dominant through elevation, border color and badge
- No product photography — this is a UI composition
- Readable at Instagram thumbnail size (~200px tall)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Center highlighted card (price + CTA)
2. Popular badge
3. Side cards
4. Headline
5. Guarantee line

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stacked layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (5-15%): Headline "{HEADLINE}" centered
- Middle (15-85%): Three cards stacked vertically, each full-width with 20px vertical spacing
  - Order top-to-bottom: Tier 1, Tier 2 (HIGHLIGHTED, 15% taller with "MAIS POPULAR" badge), Tier 3
  - Each card: plan name left-aligned, huge price center, bullets right, CTA at card bottom
- Bottom (85-95%): Single consolidated CTA "{CTA_TEXT}" in red #E94560
- Everything else (style, palette, typography) identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita Club"` |
| `PRODUCT_STYLE` | sim | — | `"corporate-saas"` (minimalist/corporate/playful/premium) |
| `PRODUCT_CATEGORY` | sim | — | `"subscription-service"` |
| `BACKGROUND_COLOR` | sim | `"#F8F9FA"` | `"#F8F9FA"` / `"#1A1A2E"` |
| `HIGHLIGHT_COLOR` | sim | `"#1E40AF"` | `"#1E40AF"` / `"#6D28D9"` / `"#111827"` |
| `HEADLINE` | sim | — | `"Escolha o plano que cabe no seu ritmo"` |
| `TIER_1_NAME` | sim | `"Essencial"` | `"Starter"` / `"Básico"` |
| `TIER_1_PRICE` | sim | — | `"49"` |
| `TIER_2_NAME` | sim | `"Pro"` | `"Pro"` / `"Padrão"` |
| `TIER_2_PRICE` | sim | — | `"89"` |
| `TIER_3_NAME` | sim | `"Business"` | `"Premium"` / `"Empresarial"` |
| `TIER_3_PRICE` | sim | — | `"149"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` / `"€"` |
| `POPULAR_LABEL` | sim | `"MAIS POPULAR"` | `"MAIS POPULAR"` / `"RECOMENDADO"` |
| `CTA_TEXT` | sim | `"Começar agora"` | `"Assinar"` / `"Testar grátis"` |
| `GUARANTEE_TEXT` | sim | `"Cancele quando quiser • 7 dias grátis"` | — |
| `TONE` | sim | `"corporate"` | `"corporate"` / `"friendly"` / `"direct"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | — |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (foco em clareza):**
```
Três planos. Zero pegadinha.

Você escolhe o que faz sentido pro seu ritmo — a gente entrega direto na sua porta todo mês.

✅ Essencial: creatina para manter
✅ Completo: creatina + multivitamínico
✅ Premium 55+: linha completa de longevidade

Cancele quando quiser. Frete grátis sempre.
```

**Primary Text — Variação B (decoy + ancoragem):**
```
A maioria dos nossos clientes escolhe o plano Completo — e tem motivo.

Pelo preço de 2 cafés por dia, você recebe creatina + multivitamínico formulados pra quem passou dos 55.

Nunca mais esquece de comprar. Nunca mais paga o preço cheio da farmácia.
```

**Primary Text — Variação C (direto/corporativo):**
```
Plano Essencial R$ 79. Plano Completo R$ 129. Plano Premium R$ 199.

Todos com frete grátis, cancelamento a qualquer momento e garantia de 30 dias.

Qual faz sentido pra você?
```

**Título do anúncio (headline):**
- A: `Escolha seu plano Douravita`
- B: `3 planos de longevidade, a partir de R$ 79`
- C: `Assine e economize 20%`

## Variações A/B do Formato

1. **V1 — Duas colunas (Básico vs Pro):** remove o tier 3 e duplica o espaço dos dois restantes; funciona quando a oferta tem apenas dois níveis claros (mensal vs anual). Maior peso tipográfico no preço.
2. **V2 — Dark corporate:** fundo #1A1A2E, cards translucentes com borda luminosa, preço em branco puro. Visual premium B2B, usar para Premium 55+/empresarial.
3. **V3 — Toggle mensal/anual:** adicione um pill switch no topo ("Mensal | Anual — economize 20%") e destaque o preço anual riscando o mensal. Aumenta conversão de planos anuais.

## Compliance (BR)

- **CDC + Art. 31:** preço exibido deve ser o preço final praticado na checkout; qualquer "a partir de" precisa estar explícito na imagem.
- **Meta Ads:** assinaturas recorrentes precisam ter termo de cancelamento visível (por isso o bottom strip de garantia é obrigatório).
- **Produto saúde (Douravita):** suplementos em assinatura não podem prometer cura ou tratamento — manter bullets focados em conveniência (frete grátis, nunca acaba), não em efeito terapêutico.

## Export Specs

- Formato: PNG (preferido para texto crisp) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F158-{marca-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicionar via Figma/Canva:
- Ícones de check dentro dos bullets (o modelo desalinha metade das vezes)
- Logo da marca no topo do card
- Toggle mensal/anual (variação V3)
- Selos regulatórios (ANVISA, ABNT)
- URL / short link no rodapé
- Termos legais em fonte pequena

## Erros Comuns

1. **3 tiers com preços próximos:** se os valores são R$79/R$89/R$99, o decoy não funciona — a diferença entre tiers precisa ser de 40%+ para ativar ancoragem.
2. **Card central sem destaque visual suficiente:** se o "MAIS POPULAR" tem apenas um selo, 60% do tráfego vai para o tier mais barato. Eleve o card em 12px+ e troque a cor de fundo.
3. **Bullets longos:** cada benefício precisa caber em 1 linha. Bullets de 2+ linhas viram wall-of-text e ninguém lê no feed.
