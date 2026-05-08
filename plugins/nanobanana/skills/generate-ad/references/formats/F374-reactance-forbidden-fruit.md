---
id: F374
template_version: 2.0
name: Reactance / Forbidden Fruit
category: Psychology, Viral & Trends
subcategory: Exclusivity & Restriction
industry: multi
ad_type: static
angles:
- reactance
- exclusivity
- forbidden
- invitation-only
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
- premium-launch
- waitlist
- members-only
- scarcity-legit
avoid_for:
- cold-traffic-puro
- commodity
- bolsa-baixa-renda
event_tags:
- launch
- members-only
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — exclusividade viola padrão editorial democrático
  - id: taboola_midarticle
    reason: Native — tom restritivo não casa com contexto
  - id: fb_marketplace
    reason: Marketplace é democrático — exclusividade não ressoa
  - id: yt_masthead
    reason: 16:9 não suportado — visual restritivo precisa de enquadramento fechado
  - id: gdn_leaderboard
    reason: 728x90 — restrição precisa de peso visual vertical
  - id: gdn_mobile_banner
    reason: 320x50 — impossível estabelecer exclusividade
  - id: fb_right_column
    reason: Low-res desktop — detalhe premium se perde
template_color_defaults:
  BG_PRIMARY: '#0A0A0A'
  ACCENT: '#C9A568'
  TEXT_PRIMARY: '#F5F5F0'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL} with 80-degree side
  light creating dramatic raking shadow, specular highlight along one edge, long soft
  drop shadow behind, product feels like a jewelry still life
template_text_defaults:
  ACCENT: '#D4AF37'
  EXCLUSIVE_HEADLINE: NÃO É PRA TODO MUNDO.
  KEY_WORD: EXCLUSIVO
  RESTRICTION_TAG: MEMBROS DOURAVITA
  SCARCITY_MICROCOPY: vagas limitadas em 2026
  SUBHEAD_ITALIC: Para quem leva longevidade a sério
  TEXT_PRIMARY: '#FFFFFF'
---

# Reactance / Forbidden Fruit

Anúncio estático que SINALIZA restrição ou exclusividade — "não para todos", "apenas lista", "invitation only", "não fizemos propaganda". Aciona reactance psychology: tentar restringir acesso aumenta desejo. Usar para launches premium, waitlists, clubes de assinatura, SKUs limitados legítimos.

## Psicologia

- **Psychological Reactance (Brehm):** quando a liberdade de escolha é percebida como ameaçada, o objeto restrito fica mais desejável.
- **Scarcity + Exclusivity (Cialdini):** acesso limitado aumenta valor percebido. Combinado com reactance, multiplica motivação para ação.

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto profundo (#0A0A0A) ou vinho muito escuro (#3A0A18) — visual "cofre/noite premium"
- Texto principal: dourado (#C9A568) ou branco quente (#F5F5F0)
- Destaque: dourado saturado para palavra-chave de restrição
- Elementos decorativos: linhas finas douradas (1px) formando frame
- CTA: contorno dourado com texto dourado, fundo transparente — estilo "access"

**Tipografia:**
- Headline: serif clássica elegante (Playfair Display, Didot) — caixa alta moderada, tracking generoso
- Subheadline: serif italic
- Palavra-chave de restrição ("PRIVADO", "APENAS", "NÃO PARA"): caixa alta pesada
- CTA: serif caps com tracking espaçado

**Iluminação do produto:** key light lateral 80° (quase rasante), specular forte em borda dourada, sombra longa atrás. Estética "still life de joalheria".

**Fundo:** preto sólido com 3% noise + leve vinheta radial (centro 5% mais claro). Linhas douradas finas em frame ou canto.

**Saturação:** baixa geral, alta apenas no dourado (destacar) e no produto premium.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Frame dourado fino (1-2px) nas 4 bordas da imagem
2. Top center (10%): tag "PRIVADO" ou "APENAS 100 CONVITES" em dourado
3. Headline grande 2-3 linhas em serif, dourado ou branco quente
4. Produto hero à direita-centro, side-lit, em destaque
5. Subheadline à esquerda-centro em italic
6. CTA minimal estilo contorno na base: "SOLICITAR CONVITE"
7. Microcopy rodapé: "Lista limitada · encerra em X dias"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-12%: tag restritiva
- 12-40%: Headline dominante
- 40-70%: Produto hero centralizado side-lit
- 70-85%: Subhead italic
- 85-92%: CTA contorno
- 92-100%: microcopy deadline

**16:9:** NÃO SUPORTADO. Exclusividade precisa de enquadramento vertical/quadrado fechado. Usar F373 (Mere Exposure) para brand em 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium Reactance / Forbidden Fruit ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (exclusive vault layout):
- Background: {BG_PRIMARY} with 3% film grain and subtle radial vignette (center slightly brighter)
- Thin 1-2px {ACCENT} line frame inset 40px from all edges
- Top center (8-14%): small caps restriction tag "{RESTRICTION_TAG}" (e.g., "PRIVADO", "APENAS 100 CONVITES", "NÃO DISPONÍVEL AO PÚBLICO") in gold, tracking wide
- Headline area (15-45%): large serif headline "{EXCLUSIVE_HEADLINE}" in {TEXT_PRIMARY} or gold, Playfair Display or Didot family, 2-3 lines, tracking generous, the restriction keyword "{KEY_WORD}" in heavier weight or gold
- Middle-right (45-75%): {HERO_SCENE}
- Middle-left (45-75%): italic serif subhead "{SUBHEAD_ITALIC}" — adds context but stays mysterious
- Bottom (80-90%): outlined CTA rectangle with 1px gold border and gold serif caps text "{CTA_TEXT}" (e.g., "SOLICITAR CONVITE", "ENTRAR NA LISTA")
- Bottom (90-98%): small warm-white microcopy "{SCARCITY_MICROCOPY}" (e.g., "Lista limitada · encerra em 7 dias")

STYLE:
- Premium vault aesthetic — feels like an invitation to a private club, not a retail ad
- Deep shadows, minimal light, warmth only in gold accents
- All text correct spelling mandatory, serif typography across all elements
- Product photography editorial still-life, not studio-bright
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Restriction tag
2. Headline
3. Product hero
4. CTA
5. Subhead italic
6. Scarcity microcopy (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (0-12%): Restriction tag centered in gold
- 12-40%: Headline centered, 2-3 lines, key word in gold
- 40-70%: Product hero centered with raking side light and long shadow
- 70-85%: Subhead italic below product
- 85-92%: CTA outlined gold button full-width
- 92-100%: scarcity microcopy

Everything else (palette, premium mood, serif typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita Gold Edition — Edição Limitada"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"black glass jar with gold engraved cap, numbered edition tag"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement-premium"` |
| `PRODUCT_STYLE` | sim | `"luxury"` | `"luxury"` / `"vault"` / `"editorial-premium"` |
| `RESTRICTION_TAG` | sim | — | `"APENAS 500 UNIDADES"` / `"PRIVADO"` |
| `EXCLUSIVE_HEADLINE` | sim | — | `"Não fizemos propaganda.\nMesmo assim, esgotou."` |
| `KEY_WORD` | sim | — | `"esgotou"` / `"propaganda"` |
| `SUBHEAD_ITALIC` | sim | — | `"500 frascos numerados. Nunca refeitos."` |
| `CTA_TEXT` | sim | `"SOLICITAR CONVITE"` | `"ENTRAR NA LISTA"` / `"ACESSAR"` |
| `SCARCITY_MICROCOPY` | sim | — | `"Lista de espera · encerra em 7 dias"` |
| `TONE` | sim | `"exclusive"` | `"exclusive"` / `"vault"` / `"editorial-premium"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (restrição direta):**
```
Uma vez por ano. 500 frascos numerados. Sem reposição.

A Gold Edition Douravita abre lista de 2024 por 7 dias — depois volta a ficar indisponível por 12 meses.

Se quiser um, é agora ou em 2025.
```

**Primary Text — Variação B (anti-marketing):**
```
A gente não faz campanha pra Gold Edition.

Quem descobre, descobre por indicação. A lista fica aberta 7 dias por ano, fecha, e volta ano que vem.

Se essa é a sua primeira vez vendo — agora é uma das 500 chances desse ciclo.
```

**Primary Text — Variação C (convite):**
```
Não é pra todo mundo.

500 unidades numeradas, formulação exclusiva, produção uma vez por ano.
Se você quer entender a diferença entre suplemento e Gold Edition, a lista está aberta.

7 dias. Depois fecha.
```

**Título do anúncio (headline):**
- A: `Esgotou sem propaganda em 2023`
- B: `500 frascos · 7 dias · uma vez por ano`
- C: `Lista Gold Edition · aberta até domingo`

## Variações A/B do Formato

1. **V1 — Vinho profundo:** trocar preto por vinho #3A0A18 — sensação "clube privado vintage". CTR menor mas ticket médio mais alto.
2. **V2 — "Não fizemos propaganda" como headline:** formato anti-marketing — funciona muito bem em Instagram com audiência saturada de ads.
3. **V3 — Número de série visível no produto:** produto hero destaca "#042/500" gravado — transforma exclusividade em prova visual.

## Compliance (BR)

- **CDC Art. 30:** se anuncia "500 unidades", precisa ter 500 reais — estoque limitado fictício é propaganda enganosa.
- **Meta Ads:** "invitation only" + landing sem formulário real de lista = ban. Sempre ter waitlist funcional.
- **Produto saúde (Douravita):** "edição limitada premium" não pode sugerir fórmula diferente sem registro específico — ANVISA RDC 243 exige registro por fórmula.

## Export Specs

- Formato: PNG (preferido — dourado precisa preservar sem banding) ou JPG 95% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F374-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay:
- Seta dentro do CTA (formato prefere NÃO ter seta — estilo "access")
- QR code (contra a estética — evitar)
- Logo da marca em miniatura
- Termos legais / política de lista
- URL / short link
- Selos regulatórios (ANVISA)

## Erros Comuns

1. **Restrição fictícia:** "edição limitada" sem real limite destrói confiança — uma vez que cliente descobre, churn permanente.
2. **Desconto + exclusividade:** combinar oferta com restrição quebra o enquadramento — premium não dá desconto, só acesso.
3. **CTA imediato de compra:** "Comprar agora" quebra o enquadramento de convite — usar "Entrar na lista", "Solicitar acesso".
