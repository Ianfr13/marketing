---
id: F535
template_version: 2.0
name: Predictive / Next-Best-Action
category: Personalization & AI-Driven
subcategory: Behavioral Targeting / Recommendation
industry: multi
ad_type: static
angles:
- personalization
- relevance
- anticipation
- authority
- curiosity
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 4
text_heavy: true
generation_steps: 1
best_for:
- retargeting
- cross-sell
- upsell
- retention
- personalized-offer
avoid_for:
- cold-audience
- brand-awareness
- premium-luxo-first-touch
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
    reason: Native — mock de UI de recomendação viola editorial
  - id: taboola_midarticle
    reason: Native — CTA pessoalizado parece re-targeting descarado
  - id: yt_masthead
    reason: 16:9 achata a UI card-based de recomendação
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para card + produto + prediction text
  - id: gdn_mobile_banner
    reason: 320x50 — impossível comunicar a personalização
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop — a legenda 'feito para você' fica ilegível
template_color_defaults:
  BG_PRIMARY: '#0F172A'
  ACCENT: '#06B6D4'
  ACCENT_2: '#1E293B'
  BADGE_BG: '#10B981'
  BG_PRIMARY_2: '#94A3B8'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, soft key light from
  top-left at 45 degrees, subtle rim-light cyan on product edge for tech feel, drop
  shadow beneath at 25 percent opacity
---

# Predictive / Next-Best-Action

Anúncio estático que simula uma interface de recomendação inteligente — card "Feito para você", pontuação de match, produto sugerido — usando sinais que o lead reconhece como seus (idade, objetivo, histórico). Usar em retargeting, cross-sell e upsell onde o match predito precisa soar óbvio e pessoal, nunca genérico.

## Psicologia

- **Efeito Cocktail Party:** ver dados que descrevem sua própria situação ("55+, objetivo longevidade") gera atenção seletiva — scroll trava mesmo em feed rápido.
- **Atribuição de competência à máquina:** interface que parece "sistema inteligente" herda autoridade de algoritmo; percepção de match personalizado supera desconto genérico.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cinza-azulado escuro (#0F172A) ou branco tech limpo (#F9FAFB) dependendo do `TONE`
- Card de recomendação: branco (#FFFFFF) ou cinza-muito-escuro (#1E293B)
- Primária/acento tech: ciano elétrico (#06B6D4) ou violeta (#8B5CF6)
- Badge "Match 96%": verde sucesso (#10B981) com brilho suave
- Texto principal: off-white (#F8FAFC) ou grafite (#0F172A) conforme fundo
- Texto secundário: cinza-médio (#94A3B8)
- Linhas/bordas de UI: cinza-frio (#334155) com 50% opacidade

**Tipografia:**
- Headline "Próxima recomendação": Inter Bold ou Geist Sans 32-40pt
- Nome do produto recomendado: Inter SemiBold 28pt
- Match score (%): sans-serif condensada bold (Inter Bold, 56pt), cor verde
- Labels de atributos (idade/objetivo): Inter Medium 14pt, tracking 1px
- CTA: Inter Bold 22pt

**Iluminação do produto dentro do card:** key light soft a 45° topo, sombra suave sob o produto (blur 20px, 25% opacidade). Produto mantém tom natural. Se o fundo for dark-mode, adicionar rim light ciano 15% na borda do produto para destaque sutil.

**Fundo:** se dark-mode, adicionar padrão sutil de grid tech (linhas 1px, 5% opacidade) ou partículas conectadas (network). Se light-mode, gradiente off-white para cinza-claro. Sempre 3-4% noise para evitar banding.

**Saturação:** baixa geral (estética tech/sóbria); alta apenas no badge de match e CTA.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Header top: selo/ícone de IA + texto "RECOMENDADO PARA VOCÊ" em tracking, small caps
2. Card principal centralizado ocupando 70% da largura, rounded corners 16-20px
3. Dentro do card, lado esquerdo (35% largura): imagem do produto recomendado
4. Dentro do card, lado direito (65% largura): nome do produto + pontuação "MATCH 96%" em verde + chips/tags com atributos do usuário ("55+", "objetivo: longevidade", "treino 3x/semana")
5. Abaixo do card: micro-copy "Baseado no seu perfil e histórico"
6. CTA na base: botão ciano/violeta sólido com texto "VER RECOMENDAÇÃO"
7. Detalhe tech: 2-3 pontos de conexão animados/partículas sugerindo "cálculo" ao redor do card

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px (profile bar) e bottom 250px (nav/swipe)
- Top 10-18%: Header "RECOMENDADO PARA VOCÊ" + ícone IA, centralizado
- 18-30%: Chips horizontais com atributos do perfil ("55+", "longevidade", "treino regular")
- 30-70%: Card do produto em layout vertical (produto no topo do card, info embaixo)
- 70-78%: Badge "MATCH 96%" grande, em verde
- 78-88%: CTA full-width
- 88-95%: Micro-copy "Baseado no seu perfil"

**16:9:** NÃO SUPORTADO. Layout horizontal wide dilui a hierarquia do card único. Para 16:9 usar formato F532 (Retargeting Carousel) ou adaptar em carousel multi-slide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium tech-aesthetic Next-Best-Action recommendation ad in {ASPECT_RATIO} aspect ratio for {BRAND_OR_OFFER}, featuring {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: deep navy-slate {BG_PRIMARY} with a subtle 1px grid pattern at 5 percent opacity, 3 to 4 percent film grain to prevent banding, faint connected-dots network pattern in soft cyan at 8 percent opacity
- Top area: small AI spark icon glyph in {ACCENT} next to all-caps tracked label "{RECOMMENDATION_HEADER}" in off-white Inter Bold 20pt with letter-spacing, centered horizontally
- Center: floating recommendation card mockup in dark slate {ACCENT_2}, rounded corners 20px, soft drop shadow and a faint cyan glow ring at 15 percent opacity, occupying 70 percent of image width
- Inside card left (35% width): {HERO_SCENE}
- Inside card right (65% width): product name "{PRODUCT_NAME}" in white Inter SemiBold 28pt, below it a large green badge "MATCH {MATCH_SCORE}%" in Inter Bold 56pt color {BADGE_BG} with soft glow, below the score three small pill-shaped chips with user attributes "{ATTRIBUTE_CHIPS}" in light gray text on transparent pill background with 1px border
- Below the card: micro-copy "{SUB_COPY}" in {BG_PRIMARY_2} Inter Medium 16pt, centered
- Bottom-center: CTA rectangular button in {ACCENT} with dark navy bold text "{CTA_TEXT}", rounded corners 12px, clean typography only, no icon inside button
- Around the card: 3 to 5 small luminous cyan dots connected by thin lines implying computation, very subtle

STYLE:
- Premium SaaS/AI-dashboard aesthetic, high-trust, sophisticated
- Card is the single hero element, everything else frames it
- Product inside card has photographic lighting, all UI elements flat
- All text elements use solid flat colors with correct spelling mandatory
- Custom UI illustration feel, no stock-photo appearance, no generic smartphone frame
- Readable at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Recommendation card (product + name + match score)
2. CTA button
3. Top header label
4. Attribute chips
5. Sub-copy
6. Network dots (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-18%): Header "{RECOMMENDATION_HEADER}" + AI icon centered
- Upper (18-30%): Three attribute chips in a horizontal row, centered
- Middle (30-70%): Recommendation card in vertical orientation — product hero at top of card, product name and match score below, card enlarged to near-full width
- Badge "MATCH {MATCH_SCORE}%" centered inside card, very large
- Lower-middle (70-78%): Match badge emphasized
- Lower (78-88%): CTA button full-width solid cyan
- Bottom (88-95%): Sub-copy centered small

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_OR_OFFER` | sim | — | `"Douravita recomenda"` |
| `PRODUCT_NAME` | sim | — | `"Coenzima Q10 + Creatina"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black supplement jar with gold label, premium clinical aesthetic"` |
| `RECOMMENDATION_HEADER` | sim | `"RECOMENDADO PARA VOCÊ"` | `"PRÓXIMO PASSO IDEAL"` / `"MATCH PERFEITO"` |
| `MATCH_SCORE` | sim | — | `"96"` (entre 85 e 99) |
| `ATTRIBUTE_CHIPS` | sim | — | `"55+ / Longevidade / Treino 3x"` |
| `SUB_COPY` | sim | `"Baseado no seu perfil e histórico"` | `"Escolha personalizada com base na sua rotina"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/saas/finance/fashion) |
| `PRODUCT_STYLE` | sim | `"tech-premium"` | `"tech-premium"` / `"clinical"` / `"minimalist"` |
| `TONE` | sim | `"authoritative"` | `"authoritative"` / `"warm-expert"` / `"clinical"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"VER RECOMENDAÇÃO"` | `"ADICIONAR AO MEU PROTOCOLO"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | `"#06B6D4"` | `"#8B5CF6"` (troca ciano por violeta) |
| `THEME_MODE` | não | `"dark"` | `"dark"` / `"light"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoridade + personalização):**
```
96% de match com o seu perfil.

Com base na sua idade (55+), no seu objetivo (longevidade) e no que você já usou, essa é a próxima peça do seu protocolo.

Coenzima Q10 + Creatina — a combinação que 9 em 10 clientes de longevidade adicionam na segunda compra.
```

**Primary Text — Variação B (antecipação):**
```
A gente olhou seu histórico e a resposta foi clara.

O próximo passo é Coenzima Q10 combinada com a sua creatina. Protocolo de longevidade que faz sentido pra quem tá passando dos 55.

Recomendação personalizada no link.
```

**Primary Text — Variação C (direta / clínica):**
```
Perfil: 55+, foco longevidade, treino regular.
Próxima recomendação: Q10 + Creatina.
Match: 96%.

Clica e entende por quê.
```

**Título do anúncio (headline):**
- A: `96% de match com você`
- B: `Próxima recomendação do seu protocolo`
- C: `Feito para 55+ em longevidade`

## Variações A/B do Formato

1. **V1 — Light Mode Premium:** fundo branco tech #F9FAFB, card cinza-claro, acento violeta #8B5CF6. Percebido como mais sóbrio/clínico — serve saúde 55+ e finance. Preserva aura de autoridade sem peso visual.
2. **V2 — Multi-card Stack:** em vez de 1 card, 3 cards empilhados em perspectiva com o top card em foco e os dois de baixo desfocados, implicando "mais recomendações por trás". Aumenta curiosity, ótimo em MOFU.
3. **V3 — Progress Timeline:** substituir chips de atributo por uma timeline horizontal "Compra anterior → Agora (recomendação) → Próximo passo", com o item "Agora" destacado. Funciona melhor em cross-sell/upsell sequencial.

## Compliance (BR)

- **LGPD:** se a personalização usa dados reais do usuário (idade, histórico), a base legal deve estar clara na política — consentimento ou legítimo interesse documentado. Não usar dados sensíveis (saúde específica, CPF) na imagem.
- **Meta Ads:** anúncios que simulem UI de "sistema" ou "conta do usuário" podem ser reprovados se parecerem phishing. Deixar claro que é a marca (logo visível no card) falando, não notificação genérica de sistema.
- **Produto saúde (Douravita):** não prometer resultado clínico ("recomendado pra dormir melhor em 7 dias"). Manter linguagem de match/compatibilidade com perfil, nunca de eficácia terapêutica garantida.

## Export Specs

- Formato: PNG (preferido, preserva nitidez da UI e do match score) ou JPG 92% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB para carregamento rápido no feed
- DPI: 72 (web)
- Nome do arquivo: `F535-{product-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Ícone de seta no botão CTA (modelo gera torto)
- Logo da marca em miniatura (topo do card)
- QR code / short link
- Termos legais em fonte pequena ("*recomendação não-clínica, consulte profissional")
- Selos regulatórios (ANVISA, LGPD)
- Ícone de IA/spark oficial se a marca tiver um

## Erros Comuns

1. **Chips genéricos ("adulto", "saúde"):** se os atributos não são específicos o bastante para o lead se reconhecer, a personalização percebida desmorona. Usar traços que o lead admite ter.
2. **Match score muito baixo (<85%) ou muito alto (100%):** <85% não convence que vale a pena; 100% parece falso/algorítmico genérico. Zona ótima: 88-97%.
3. **CTA transacional agressivo ("Comprar Agora"):** o formato é consultivo, CTA deve reforçar a curadoria ("Ver Recomendação", "Adicionar ao meu protocolo") — CTA de checkout direto quebra a narrativa.
