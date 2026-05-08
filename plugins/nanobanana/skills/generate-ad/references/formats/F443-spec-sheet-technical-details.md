---
id: F443
template_version: 2.0
name: Spec Sheet / Technical Details
category: E-Commerce & DTC
subcategory: Informational & Educational
industry: multi
ad_type: static
angles:
- autoridade
- tecnico
- comparacao
- especificacao
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- comprador-informado
- b2b-light
- diferenciacao-tecnica
- reducao-objecao
avoid_for:
- cold-audience
- impulse-buyers
- brand-awareness
- kids-products
event_tags:
- launch
- spec-comparison
- category-expansion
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
    name: Taboola Mid-Article
    aspect: '16:9'
    pixels: 1200x628
  - id: gdn_large_rectangle
    name: GDN Large Rectangle
    aspect: 1.2:1
    pixels: 336x280
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — especificação técnica quebra o tom editorial
  - id: taboola_feed_square
    reason: Native — layout técnico lê como catálogo B2B
  - id: yt_masthead
    reason: 16:9 wide — spec-sheet denso perde legibilidade em masthead
  - id: gdn_leaderboard
    reason: 728x90 — não cabe tabela de specs
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para dados
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res — números pequenos ficam ilegíveis
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  TEXT_PRIMARY: '#1A1A2E'
  BADGE_BG: '#00D4FF'
  CTA_BG: '#0052FF'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic orthographic-style hero of {PRODUCT_HERO_VISUAL}, shot
  frontally with hard key light from 45 degrees top-left, crisp shadows beneath (12px
  blur, 40% opacity, 30-degree angle), specular highlights marked, product perfectly
  level on Y axis
template_text_defaults:
  FEATURE_TAG: PUREZA CERTIFICADA
  PRODUCT_CATEGORY_TAG: SUPLEMENTO
  SPEC_COUNT: '5'
  SPEC_LABEL: EPA+DHA
  SPEC_VALUE: 600mg
  TECHNICAL_NOTE: Triglicerídeo natural — biodisponibilidade superior.
---

# Spec Sheet / Technical Details

Anúncio estático que expõe as especificações técnicas do produto como se fosse um datasheet de catálogo — produto hero + lista de specs com ícones + callouts de diferenciação. Usar para audiência informada que compara antes de comprar (suplementos com dosagem, eletrônicos, beleza funcional).

## Psicologia

- **Autoridade por transparência:** mostrar dados brutos comunica "não temos nada a esconder" — reduz objeção técnica.
- **Processamento analítico:** quando a audiência está em modo comparação, grid de specs bate copy emocional em CTR qualificado.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white técnico (#F8F9FA) ou azul-noite (#0A2540) em modo dark
- Cor primária (headings/specs): azul-escuro #1A1A2E
- Texto secundário: cinza-grafite #4B5563
- Destaque/callout: ciano #00D4FF ou laranja #FF6B35
- CTA: azul sólido #0052FF com texto branco

**Tipografia:**
- Headline: Inter Bold 40-56pt (sans-serif limpa, tech-feel)
- Spec labels: IBM Plex Mono Medium 16-20pt (mono reforça autoridade técnica)
- Spec values: Inter Bold 22-28pt
- CTA: Inter Bold

**Iluminação do produto:** key light hard a 45° top-left, fill light 40% oposto, **sharp shadow** a 30° (blur 12px, opacidade 40%) — sombra mais técnica que orgânica. Specular highlights marcados na embalagem. Isolamento cirúrgico do produto sobre fundo sólido.

**Fundo:** grid técnico sutil (linhas 0.5px a cada 60px, opacidade 5%) para reforçar "documento técnico" sem distrair.

**Saturação:** produto em tom natural + 5%; texto e linhas em cor chapada. Callouts em cor única de destaque.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline top-center ("{PRODUCT_NAME} — Especificação Técnica")
2. Produto hero à esquerda (45% da largura), rotação 0° (frontal/ortogonal, não inclinado)
3. Linhas finas saindo do produto apontando para callouts (lead lines estilo blueprint)
4. Tabela/grid de specs à direita, 4-6 linhas, cada uma com ícone + label mono + value bold
5. Selo de destaque "FEATURE TAG" top-right
6. CTA retangular base-centro
7. Disclaimer técnico em fonte mono 10pt base direita (opcional)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: Headline + subheadline técnica
- 25-55%: Produto hero centralizado, rotação 0°, com 2-3 lead lines para callouts laterais
- 55-85%: Grid de specs em 2 colunas (ícone + label + value), 5-6 linhas
- 85-95%: CTA full-width azul

**16:9 (wide — taboola_midarticle, gdn_large_rectangle):**
- Produto hero à esquerda (40%), grid horizontal de specs à direita em 3 colunas x 2 linhas
- Headline topo, CTA canto-inferior-direito
- Legibilidade: máximo 6 specs no wide

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a technical spec-sheet ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal datasheet layout):
- Background: clean {BG_PRIMARY} with a very subtle technical grid pattern (0.5px lines every 60px, 5% opacity), no banding
- Top-center: headline "{PRODUCT_NAME} | {PRODUCT_CATEGORY_TAG}" in Inter Bold {TEXT_PRIMARY}
- Left 45%: {HERO_SCENE}
- Thin 1px dark-gray lead lines extending from specific points on the product to labels on the right side (blueprint/technical callout style)
- Right 55%: structured spec grid with {SPEC_COUNT} rows, each row has: small monochrome icon on the left, IBM Plex Mono label in medium gray "{SPEC_LABEL}" stacked above Inter Bold navy value "{SPEC_VALUE}"
- Top-right corner: rectangular {BADGE_BG} badge with dark navy bold text "{FEATURE_TAG}", sharp corners
- Bottom center: {CTA_BG} rectangular CTA button with white Inter Bold text "{CTA_TEXT}"
- Bottom-right: tiny monospace disclaimer "{TECHNICAL_NOTE}" in IBM Plex Mono 10pt gray 60% opacity

STYLE:
- Clean technical documentation aesthetic, datasheet from a premium brand (Apple / Dyson / Theragun engineering page)
- High contrast between product and typography, mobile-first legibility
- All text elements use solid flat colors with correct spelling mandatory
- Only the product has photographic lighting — all UI elements, lead lines, and icons are flat vector
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Spec grid (right side)
3. Headline
4. Feature tag badge
5. CTA
6. Technical note disclaimer

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-25%): Headline "{PRODUCT_NAME}" + subheadline "{PRODUCT_CATEGORY_TAG}" centered
- Middle-upper (25-55%): Product hero centered and enlarged, 2-3 lead lines extending outward to short callouts on left and right
- Middle-lower (55-85%): Spec grid in 2 columns × 3 rows format, each cell with icon + mono label + bold value
- Lower (85-95%): Blue CTA button full-width

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (Wide — Taboola mid-article, GDN)

```
Replace COMPOSITION with horizontal wide layout:
- Left 40%: Product hero with lead lines
- Right 60%: Spec grid in 3 columns × 2 rows (max 6 specs)
- Top strip: Headline
- Bottom-right: CTA button
- Remove technical disclaimer if space-constrained

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black cylindrical jar with gold label, frontal orthographic angle"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/tech/beauty/home) |
| `PRODUCT_STYLE` | sim | — | `"technical-premium"` (minimalist/technical/medical/engineering) |
| `PRODUCT_CATEGORY_TAG` | sim | — | `"SUPLEMENTO PURO | CREAPURE 100%"` |
| `SPEC_COUNT` | sim | `"5"` | `"4"` / `"5"` / `"6"` |
| `SPEC_LABEL` | sim | — | `"DOSAGEM"` / `"PUREZA"` / `"VALIDADE"` |
| `SPEC_VALUE` | sim | — | `"5g/porção"` / `"99.9%"` / `"24 meses"` |
| `FEATURE_TAG` | não | `"DESTAQUE"` | `"CREAPURE"` / `"VEGANO"` / `"CERTIFICADO"` |
| `TECHNICAL_NOTE` | não | — | `"*Análise laboratorial disponível no site"` |
| `CTA_TEXT` | não | `"VER FICHA COMPLETA"` | `"COMPRAR"` / `"BAIXAR DATASHEET"` |
| `TONE` | sim | `"technical-authoritative"` | `"technical-authoritative"` / `"medical"` / `"engineering"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (transparência técnica):**
```
A maioria das creatinas do mercado não mostra a ficha técnica. A gente sim.

✔ 99,9% de pureza (HPLC)
✔ Matéria-prima Creapure® (Alemanha)
✔ 5g de monohidrato por dose
✔ 60 doses por pote

Datasheet completo no site. Compara e decide.
```

**Primary Text — Variação B (comparação implícita):**
```
Se a sua creatina não tem Creapure® no rótulo, ela pode ter até 8% de impurezas.

A Douravita tem. E nós mostramos o laudo.

99,9% de pureza certificada. 300g por R$ 89.
```

**Primary Text — Variação C (autoridade seca):**
```
Creatina Douravita 300g.
Creapure® | 99,9% | 5g/dose | 60 doses.

Simples assim.
```

**Título do anúncio (headline):**
- A: `Creatina Douravita — Ficha Técnica`
- B: `99,9% Pureza | Creapure®`
- C: `Datasheet da Creatina`

## Variações A/B do Formato

1. **V1 — Dark Mode Engineering:** troque fundo off-white por azul-noite #0A2540 + texto branco + callouts ciano. Percepção "Apple engineering page". Use para audiência tech-savvy.
2. **V2 — Comparison Grid:** divida o frame em 2 colunas — "Mercado comum" (cinza) vs "{PRODUCT_NAME}" (cores vivas). Cada spec vira linha comparativa. Aumenta diferenciação mas reduz clareza do produto.
3. **V3 — Blueprint Style:** troque fundo por ciano claro com grid forte estilo blueprint arquitetônico + produto em line-art branco. Estética nichada — ótima para produto artesanal/engineered.

## Compliance (BR)

- **CDC Art. 31:** todas as especificações declaradas devem ser verdadeiras e verificáveis (laudo disponível). Dados inventados = propaganda enganosa.
- **ANVISA (suplementos):** se mostrar pureza/dosagem, precisa registro e laudo acessível. Não prometer efeito terapêutico no spec sheet.
- **Meta Ads:** formato datasheet é aprovado facilmente (percebido como informativo) — desde que claims técnicos sejam verificáveis na landing.
- **LGPD:** se coleta dado para "baixar datasheet", precisa consentimento explícito e política de privacidade linkada.

## Export Specs

- Formato: PNG (obrigatório — texto pequeno das specs precisa ser nítido, sem artefato de compressão)
- Color space: sRGB
- Peso máx: 1.2 MB (texto-heavy, tolerância maior)
- DPI: 72 (web)
- Nome do arquivo: `F443-{produto-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code do datasheet
- Logo da marca em miniatura (rodapé)
- Selos regulatórios (ANVISA, Creapure® oficial)
- URL curto e hash do laudo
- Ícones específicos das specs (pode ser gerado OK, mas revisar alinhamento)

## Erros Comuns

1. **Mais de 7 specs:** cérebro desiste. Limite a 4-6 com hierarquia clara; o resto vai pro site.
2. **Ícone decorativo sem relação com spec:** quebra autoridade. Cada ícone deve representar a spec (balança para dose, escudo para pureza).
3. **Produto inclinado ou com pose comercial:** formato exige ortográfico frontal. Inclinação 15° é para Price-Drop, não para datasheet.
