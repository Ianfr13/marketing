---
id: F412
template_version: 2.0
name: Compra Coletiva / Groupon BR
category: Brasil & LATAM
subcategory: Group Buying & Volume
industry: multi
ad_type: static
angles:
- compra-coletiva
- desconto-progressivo
- prova-social
- volume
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
- conversao-volume
- grupos-whatsapp
- comunidade
- b2c2c
avoid_for:
- premium-luxo
- b2b-enterprise
- ticket-extremo
event_tags:
- black-friday
- cyber-monday
- lancamento
- pre-venda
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
    reason: Native — compra coletiva viola editorial
  - id: taboola_feed_square
    reason: Native feel incompatível
  - id: taboola_midarticle
    reason: Incompatível com native
  - id: yt_masthead
    reason: 16:9 — escada de preços perde hierarquia
  - id: gdn_leaderboard
    reason: 728x90 — tiers de desconto não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — insuficiente
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — números de tiers ilegíveis
template_color_defaults:
  BG_PRIMARY: '#6A4C93'
  BG_SECONDARY: '#4361EE'
  ACCENT: '#27AE60'
  ACCENT_2: '#FFD60A'
  CTA_BG: '#6A4C93'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL} with soft white halo
  glow around it, soft key light from top-left at 45 degrees, polished specular, drop
  shadow at 45 degrees angle 20px soft blur 30% opacity
---

# Compra Coletiva / Groupon BR

Estático que apresenta mecânica de compra coletiva — "quanto mais compram, menor o preço" — como escada visual de desconto. Ativa prova social, FOMO e engajamento em grupos de WhatsApp/Telegram. Usar para lançamentos, pré-vendas, produtos com margem para desconto progressivo.

## Psicologia

- **Prova social + desconto progressivo:** "já têm 187 pessoas no grupo" + "faltam 13 para desbloquear -30%" ativa cooperação competitiva — cada novo comprador vira recrutador orgânico.
- **Ancoragem por escada:** ver tiers visuais (10 pessoas = 10% OFF, 50 = 20%, 100 = 30%) cria expectativa de melhor preço se esperar, mas urgência fecha porque "vagas são limitadas ou o preço sobe de volta".

## Visual DNA

**Paleta (uso exato):**
- Fundo: roxo-coletivo (#6A4C93) ou gradiente roxo→azul (#4361EE → #7209B7)
- Texto principal: branco (#FFFFFF)
- Destaque de tier atingido: verde-ok (#27AE60)
- Destaque do tier atual: amarelo-impacto (#FFD60A)
- CTA: branco com texto roxo ou preto sólido

**Tipografia:**
- "% OFF" por tier: sans-serif ultra-bold condensada (Impact, Anton)
- Contador de pessoas: Inter Black com número gigante
- Headline: Montserrat Bold
- Body/CTA: Inter SemiBold

**Iluminação do produto:** key light 45° top-left, luz soft, specular polido. Drop shadow 45°, blur 20px, preto 30%. Produto centro-superior do frame, com halo de luz suave ao redor.

**Fundo:** gradiente roxo/azul com padrão sutil de silhuetas humanas (multidão estilizada) em baixa opacidade 5% no fundo. 6% noise.

**Saturação:** alta, tom de app/plataforma social.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Produto hero top-center (30% altura) com halo de luz
2. Escada de 3 tiers horizontais no centro do frame:
   - Tier 1: "10 PESSOAS → 10% OFF" (check verde se atingido)
   - Tier 2: "50 PESSOAS → 20% OFF" (check verde ou highlight amarelo)
   - Tier 3: "100 PESSOAS → 30% OFF" (cinza se não atingido)
3. Contador grande ao lado da escada: "87 JÁ COMPRARAM"
4. Headline top-left: "QUANTO MAIS, MENOS"
5. CTA retangular branco na base "ENTRAR NO GRUPO"
6. Barra de progresso horizontal sutil sob a escada
7. Microcopy ("*promoção até atingir 100 ou 30/06")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-20%: Headline "QUANTO MAIS, MENOS"
- 20-42%: Produto hero centralizado
- 42-72%: Escada vertical de 3 tiers + contador de participantes + barra de progresso
- 72-88%: CTA full-width branco
- 88-100%: microcopy

**16:9:** NÃO SUPORTADO. Escada de desconto perde hierarquia em wide. Redirecionar para F121 + mencionar tiers no caption.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a group-buying Brazilian ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} with a progressive discount tier ladder.

COMPOSITION (horizontal layout):
- Background: gradient from {BG_PRIMARY} to {BG_SECONDARY} diagonal, with subtle 5% silhouette crowd pattern in lighter overlay suggesting "many buyers together", 6% noise
- Top-center (30% height): {HERO_SCENE}
- Center area: three horizontal tier bars stacked vertically, each showing a threshold and its discount:
  - Tier 1: "{TIER_1_PEOPLE} PESSOAS → {TIER_1_DISCOUNT}% OFF" — if reached, show green checkmark {ACCENT} and green bar fill; otherwise light purple
 - Tier 2: "{TIER_2_PEOPLE} PESSOAS → {TIER_2_DISCOUNT}% OFF" — highlight with {ACCENT_2} if currently active
  - Tier 3: "{TIER_3_PEOPLE} PESSOAS → {TIER_3_DISCOUNT}% OFF" — gray if locked
- Right-side next to ladder: giant counter "{CURRENT_COUNT} JÁ COMPRARAM" in white Inter Black, numeric portion extra-large
- Top-left: headline "{HEADLINE}" (e.g. "QUANTO MAIS,\nMENOS") in white Montserrat Bold uppercase
- Below ladder: thin horizontal progress bar showing {CURRENT_COUNT}/{TIER_3_PEOPLE} filled in yellow
- Bottom center: solid white rectangular CTA button with {CTA_BG} bold text "{CTA_TEXT}"
- Bottom micro-text: "*{RULES_TEXT}" (e.g. "promoção até atingir 100 compras ou 30/06") in white Inter Regular

STYLE:
- Modern collaborative-commerce app aesthetic, community-driven feel
- Tier ladder must be scannable in 1 second (discount amounts dominate)
- All text solid flat colors with correct spelling mandatory
- Only hero product has photographic lighting — tiers/UI flat
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Tier ladder
2. Current participant counter
3. Product hero
4. Headline
5. Progress bar
6. CTA
7. Rules micro-text

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-20%): headline "{HEADLINE}"
- Middle-upper (20-42%): product hero centered with halo glow
- Middle-lower (42-72%): tier ladder vertical, participant counter integrated, progress bar below
- Lower (72-88%): full-width white CTA button
- Bottom (88-100%): rules micro-text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, 300g supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"community-modern"` (community-modern/playful/fintech) |
| `TIER_1_PEOPLE` | sim | — | `"10"` |
| `TIER_1_DISCOUNT` | sim | — | `"10"` |
| `TIER_2_PEOPLE` | sim | — | `"50"` |
| `TIER_2_DISCOUNT` | sim | — | `"20"` |
| `TIER_3_PEOPLE` | sim | — | `"100"` |
| `TIER_3_DISCOUNT` | sim | — | `"30"` |
| `CURRENT_COUNT` | sim | — | `"87"` |
| `HEADLINE` | sim | — | `"QUANTO MAIS,\nMENOS"` |
| `RULES_TEXT` | sim | — | `"promoção até atingir 100 compras ou 30/06"` |
| `TONE` | sim | `"community-direto"` | `"community-direto"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"ENTRAR NO GRUPO"` | `"QUERO PARTICIPAR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (coletivo/urgência):**
```
Já são 87 pessoas no grupo. Faltam 13 para destravar -30%.

Creatina Douravita 300g na compra coletiva — quanto mais gente entra, menor o preço pra todo mundo.
Vai até 100 compras ou 30/06, o que vier primeiro.
```

**Primary Text — Variação B (explicativa):**
```
Como funciona:
10 pessoas = 10% OFF
50 pessoas = 20% OFF
100 pessoas = 30% OFF pra todo mundo

Creatina Douravita 300g, 87 já compraram. Entra com a gente.
```

**Primary Text — Variação C (direta):**
```
O desconto sobe sozinho. Você só precisa entrar.

Creatina Douravita 300g: hoje tá em 20% OFF. Se fecharmos 100 compras, todo mundo paga -30%.
```

**Título do anúncio (headline):**
- A: `Quanto mais, menos`
- B: `87 já entraram`
- C: `Compra coletiva -30%`

## Variações A/B do Formato

1. **V1 — WhatsApp/Telegram Focus:** CTA vira "ENTRAR NO GRUPO WHATSAPP" com ícone verde WA e screenshot estilizado de grupo ao fundo. Para estratégia de lista de transmissão.
2. **V2 — Contador ao Vivo:** linguagem "AO VIVO" + número piscante simulado + silhuetas animadas entrando. Cria FOMO mais intenso, requer clareza se é dinâmico real ou simulado (compliance).
3. **V3 — Apenas Dois Tiers:** simplifica para 2 degraus (50 = -15%, 100 = -25%). Menos confuso, funciona melhor para ticket baixo.

## Compliance (BR)

- **CDC Art. 37:** mecânica precisa ser real — contador "87" tem que refletir compras reais. Falso contador = propaganda enganosa.
- **Meta Ads:** "promoção coletiva" é ok; evitar prometer desconto que depende de condição vaga. Regras (prazo, tiers, preço original) visíveis.
- **Produto saúde (Douravita):** ANVISA neutro — formato mecânico/financeiro. Não associar desconto coletivo a efeito fisiológico.
- **Procon:** se desconto não é aplicado porque tier não foi atingido, cliente recebe ao preço cheio — comunicar claramente o risco.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F412-{produto-slug}-{tier-max}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo da marca Douravita
- Logo WhatsApp/Telegram se campanha é em grupo
- Selos regulatórios (ANVISA, ABNT)
- QR code para grupo
- URL/short link
- Seta/ícone de CTA
- Termos legais completos (mecânica, prazo, como desconto é aplicado)

## Erros Comuns

1. **Contador falso:** número inflado sem compras reais gera denúncia de propaganda enganosa (CDC + Procon). Sempre usar contador real com lógica server-side.
2. **Tiers confusos:** 5+ degraus diluem a mensagem. Manter 3 tiers claros, cada um com salto significativo (+10% mínimo).
3. **Sem prazo limite:** "quanto mais compras, menos" sem data final deixa cliente esperando eternamente — CAC sobe. Sempre incluir "até DD/MM ou até atingir N compras".
