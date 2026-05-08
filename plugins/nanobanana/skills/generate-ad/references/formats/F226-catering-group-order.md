---
id: F226
template_version: 2.0
name: Catering / Group Order
category: Food & Beverage
subcategory: B2B & Event Catering
industry: food
ad_type: static
angles:
- conveniencia
- B2B
- grupo
- evento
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
- lead-gen
- conversao-direta
- B2B
- eventos
- corporate
avoid_for:
- cold-audience
- premium-luxo-individual
- brand-awareness-mass
event_tags:
- corporate-events
- holiday-party
- birthdays
- weddings
- year-end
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
    supported: true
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
  - id: taboola_midarticle
    name: Taboola Mid-article
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — B2B catering é promocional direto, viola tom editorial de thumbnail
  - id: taboola_feed_square
    reason: Native — CTA de orçamento é promocional
  - id: yt_masthead
    reason: Stack de serving + lista de inclusos não respira em wide wide
  - id: gdn_leaderboard
    reason: 728x90 — lista de inclusos ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — mesa de catering pixelada
template_color_defaults:
  BG_PRIMARY: '#F8F5F0'
  BG_SECONDARY: '#0A0A0A'
  TEXT_PRIMARY: '#1A1A2E'
  BADGE_BG: '#2563EB'
  BADGE_TEXT: '#FFFFFF'
  ACCENT: '#C9A961'
  CTA_BG: '#0A0A0A'
  CTA_TEXT: '#FFFFFF'
---

# Catering / Group Order

Anúncio estático com mesa de catering/buffet hero, badges de "serve X pessoas", lista de pratos inclusos e CTA para orçamento. Usar para capturar B2B (empresas), eventos sociais (casamentos, aniversários) e pedidos corporativos recorrentes — segmento com ticket alto e LTV elevado.

## Psicologia

- **Redução de fricção para decisor:** quem organiza evento carrega ansiedade ("vai dar pra todo mundo?"); ver mesa farta + "serve X pessoas" resolve objeção principal.
- **Ancoragem de valor per capita:** mostrar "R$ 45/pessoa para 50 pessoas" faz o cérebro calcular sozinho o custo total e perceber como econômico frente a alternativas.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco quebrado (#F8F5F0) OU preto premium (#0A0A0A) para eventos corporativos high-end
- Mesa de catering: cores naturais saturação +10%, luz quente acolhedora
- Badges de serving: azul confiança (#2563EB) com texto branco
- Accent: dourado (#C9A961) para preço per capita
- Texto principal: preto carvão (#1A1A2E)
- CTA: preto sólido com texto branco OU dourado sólido com texto preto

**Tipografia:**
- Headline: Poppins SemiBold, 44pt
- "SERVE X PESSOAS": Anton condensed, 140pt
- Lista de inclusos: Inter Medium, 20pt line-height 1.6
- Preço per capita: Playfair Display serif, 36pt
- CTA: Inter SemiBold uppercase, 22pt

**Iluminação da mesa:** key light warm 3500K top-45° **soft** com difusor largo para cobrir mesa inteira sem hotspot. Fill frontal suave. Tábuas de madeira, louças claras, comida em bowls generosos. Contact shadow 60° blur 35px preto 25%.

**Fundo:** mesa vista top-down 45° sobre madeira clara ou toalha linho. Evitar toalha estampada que compete.

**Saturação:** comida +10%, mesa natural. Percepção "farta mas limpa" — nunca confusa ou agrupada.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Topo 12%: Headline "BUFFET CORPORATIVO" ou "CATERING PREMIUM"
2. Centro (50%): mesa/buffet hero top-down 45° com múltiplos pratos e bowls
3. Top-right: badge azul retangular "SERVE ATÉ 50 PESSOAS" rotacionado 0°
4. Direita-inferior: preço per capita dourado "R$ 45/pessoa"
5. Esquerda-inferior (30% largura): lista numerada de 4-6 pratos inclusos em Inter Medium
6. Base: CTA preto full-width "SOLICITAR ORÇAMENTO"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: Headline
- 12-55%: Mesa/buffet hero centralizado em top-down
- 55-70%: Badge "SERVE 50 PESSOAS" centralizado
- 70-82%: Lista curta de inclusos (3-4 pratos) + preço per capita
- 82-92%: CTA

**16:9 (SUPORTADO — taboola_midarticle):**
- Layout horizontal: mesa/buffet à esquerda (55%), painel direito (40%) com headline + badge + lista + preço + CTA empilhados

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium Catering / Group Order ad in {ASPECT_RATIO} aspect ratio for {CATERING_BRAND}.

COMPOSITION (buffet hero layout):
- Background: {BG_PRIMARY} (or deep premium {BG_SECONDARY} for {BG_STYLE}), clean with minimal texture
- Top (8-18%): headline "{HEADLINE}" in Poppins SemiBold, dark charcoal {TEXT_PRIMARY}, max 2 lines centered
- Center (18-68%): photorealistic overhead 45-degree top-down view of a catering buffet table featuring {BUFFET_VISUAL}, light wooden board or linen tablecloth base, warm 3500K key light from top-left with large soft diffuser, subtle fill frontal, contact shadows beneath serving dishes at 60 degrees with 25% opacity, natural food colors saturated +10%, composition reads as abundant but organized
- Top-right corner: rectangular {BADGE_BG} badge with {BADGE_TEXT} bold text "{SERVING_BADGE}", solid flat
- Right side (below buffet): per-capita price block with Playfair serif "{CURRENCY_SYMBOL}{PER_CAPITA_PRICE}" in aged {ACCENT}, sub-label "{PER_CAPITA_UNIT}" in smaller Inter
- Left-bottom (below buffet, 30% width): numbered list of 4-6 included items "{INCLUSION_LIST}" in Inter Medium dark charcoal, line-height 1.6, clean typographic list
- Bottom strip (90-98%): full-width CTA button in {CTA_BG} with white bold text "{CTA_TEXT}"

STYLE:
- Upscale corporate-catering / premium event aesthetic
- Buffet looks abundant, inviting, professional — NOT chaotic
- All text elements use solid flat colors with correct spelling mandatory
- Lighting emphasizes warmth (hospitality) while keeping colors clean
- Scroll-stopping via scale of the spread and clear value signals
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Buffet / catering table hero
2. Serving badge
3. Per-capita price block
4. Inclusion list
5. Headline
6. CTA button

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (8-18%): Headline "{HEADLINE}" centered
- Upper-middle (18-55%): Buffet table centered, top-down 45-degree view with full abundance
- Middle (55-68%): Serving badge "{SERVING_BADGE}" centered in blue
- Lower-middle (68-82%): Short 3-4 item inclusion list + per-capita price in gold
- Bottom (82-92%): CTA full-width black button

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (Taboola)

```
Replace COMPOSITION with horizontal two-panel layout:
- Left panel (55% width): Catering buffet table photographed at 45 degrees, full vertical
- Right panel (40% width): Headline, serving badge, inclusion list, per-capita price, and CTA all stacked left-aligned with ample spacing
- 15px margin between panels

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CATERING_BRAND` | sim | — | `"Douravita Catering Corporativo"` |
| `HEADLINE` | sim | — | `"BUFFET SAUDÁVEL PARA EMPRESAS"` |
| `BUFFET_VISUAL` | sim | — | `"wooden board table with bowls of quinoa salad, grilled chicken, roasted vegetables, fruit platter, protein smoothie pitchers with creatine powder jar labeled DOURAVITA"` |
| `PRODUCT_CATEGORY` | sim | — | `"catering"` (food/catering/corporate) |
| `PRODUCT_STYLE` | sim | `"corporate"` | `"corporate"` / `"event"` / `"wedding"` |
| `SERVING_BADGE` | sim | `"SERVE ATÉ 50 PESSOAS"` | `"SERVES 100+"` |
| `PER_CAPITA_PRICE` | sim | — | `"45"` |
| `PER_CAPITA_UNIT` | sim | — | `"por pessoa"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `INCLUSION_LIST` | sim | — | `"01 Salada 3 folhas · 02 Proteína do dia · 03 Carboidrato · 04 Acompanhamento · 05 Shake pós-evento · 06 Bebida"` |
| `BG_STYLE` | sim | `"light"` | `"light"` / `"premium-black"` |
| `TONE` | sim | `"corporate"` | `"corporate"` / `"celebratory"` / `"premium"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | não | `"SOLICITAR ORÇAMENTO"` | `"FALAR COM CONSULTOR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (B2B corporativo):**
```
Evento corporativo saudável sem comprometer sabor?

Douravita Catering: buffet funcional para 30 a 100 pessoas, com shake pós-almoço e creatina inclusa, a partir de R$ 47,90/pessoa.

Já atendemos times da Magalu, iFood e Ambev. Peça seu orçamento em 24h.
```

**Primary Text — Variação B (simplicidade):**
```
Um buffet. Cem pessoas. Zero dor de cabeça.

Cardápio funcional com proteína, salada, acompanhamento e shake com creatina pós-almoço — tudo entregue montado no seu evento.

Orçamento em 1 dia útil.
```

**Primary Text — Variação C (prova + CTA):**
```
De reunião de 15 a evento de 200 pessoas: a gente monta.

R$ 47,90 por pessoa com shake pós-almoço Douravita incluso. Menu adaptável pra qualquer restrição.

Responde essa mensagem pra pedir o seu.
```

**Título do anúncio (headline):**
- A: `Catering corporativo com creatina`
- B: `Buffet saudável R$ 47,90/pessoa`
- C: `Evento com Douravita Catering`

## Variações A/B do Formato

1. **V1 — Fundo Preto Premium:** troca off-white por #0A0A0A + dourado. Posicionamento "wedding catering high-end".
2. **V2 — Mesa em Perspectiva Lateral:** em vez de top-down 45°, foto lateral da mesa estendida (long table). Amplifica percepção "farta".
3. **V3 — Sem Lista Numerada:** substitui numerações por 3 fotos menores (close de pratos) em row abaixo da mesa principal. Mais visual, menos textual.

## Compliance (BR)

- **CDC + Art. 37:** preço per capita deve ser com impostos e taxa de serviço OU avisar "+ 10% taxa de serviço". Omissão é enganosa.
- **ANVISA:** serviço de catering deve ter licença sanitária visível no site (nº de registro).
- **Meta Ads:** claims como "melhor catering" são reprovados; usar "catering funcional", "saudável", "corporativo".
- **B2B:** LGPD exige disclaimer de uso de dados para orçamento automático.

## Export Specs

- Formato: JPG 90% (foto de mesa tolera compressão) ou PNG
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F226-{brand-slug}-{variante}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Ícones vetoriais de serving (talheres, bandeja) no badge
- Logo da marca em miniatura (rodapé)
- Disclaimer "*orçamento válido para eventos em São Paulo capital"
- URL / short link para formulário
- Selo ANVISA + nº de registro sanitário
- QR code para orçamento online

## Erros Comuns

1. **Mesa vazia ou tímida:** catering = abundância. Se faltam pratos ou mesa parece pequena, todo argumento cai.
2. **Preço total em vez de per capita:** "R$ 2.500" assusta; "R$ 47,90/pessoa" ancora baixo. Sempre per capita como dominante.
3. **Lista de inclusos genérica ("comida, bebida, sobremesa"):** precisa ser específica (salada 3 folhas, proteína grelhada). Sem especificidade, B2B não confia.
