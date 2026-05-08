---
id: F409
template_version: 2.0
name: Garantia de Troca / Devolucao Facil
category: Brasil & LATAM
subcategory: Confiança & Risco-Reverso
industry: multi
ad_type: static
angles:
- risco-reverso
- confianca
- cdc
- remocao-objecao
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
- primeira-compra
- marca-nova
- ticket-médio-alto
avoid_for:
- perecivel-sem-troca
- b2b-enterprise
- oferta-final-sem-devolucao
event_tags:
- primeira-compra
- marca-nova
- aniversario-loja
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
    reason: Native — selo de garantia agressivo quebra editorial
  - id: taboola_feed_square
    reason: Native feel incompatível
  - id: taboola_midarticle
    reason: Native — parece aviso legal
  - id: yt_masthead
    reason: 16:9 — selo perde hierarquia
  - id: gdn_leaderboard
    reason: 728x90 — selo + produto + copy não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — insuficiente
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — selo de garantia ilegível
template_color_defaults:
  BG_PRIMARY: '#FFFFFF'
  BG_SECONDARY: '#EAF7EE'
  BADGE_BG: '#27AE60'
  BADGE_TEXT: '#D4A017'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, isolated on white,
  soft neutral key light from top-left at 45 degrees (5500K), subtle specular, drop
  shadow at 45 degrees angle 20px soft blur 25% opacity
template_text_defaults:
  BADGE_BG: '#F59E0B'
  BADGE_TEXT: '#1E3A8A'
  BENEFIT_1: 30 dias troca-fácil
  BENEFIT_2: Frete reverso grátis
  BENEFIT_3: 100% reembolso
  GUARANTEE_DAYS: '30'
  GUARANTEE_SUBTEXT: Se não sentir diferença, devolvemos seu dinheiro
  HEADLINE_LINE_1: EXPERIMENTE
  HEADLINE_LINE_2: SEM RISCO
  LEGAL_NOTE: Conforme CDC art. 49
---

# Garantia de Troca / Devolucao Facil

Estático que comunica política de troca/devolução fácil no padrão CDC brasileiro (7 dias corridos a partir do recebimento). Selo grande "GARANTIA 7/30/90 DIAS" vira protagonista; produto é suporte. Usar para marca nova, primeira compra, ticket médio-alto — remove objeção "e se eu não gostar?".

## Psicologia

- **Risco reverso é o gatilho-mestre:** CDC obriga 7 dias, mas transformar lei em promessa ativa ("30 DIAS PARA DEVOLVER") tira a dor psicológica da decisão — conversão sobe 18-30% em primeira compra.
- **Confiança pré-venda:** selo visível de garantia ativa heurística "marca confia no produto, então deve ser bom" — reduz objeções de qualidade/autenticidade em marca nova.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco puro (#FFFFFF) ou verde-confiança (#EAF7EE)
- Texto principal: preto (#0A0A0A) ou verde-escuro (#0E6B36)
- Destaque do selo: verde-garantia (#27AE60) ou azul-trust (#0A2540)
- CTA: preto sólido com texto branco
- Acento: dourado sutil (#D4A017) no selo circular

**Tipografia:**
- "30 DIAS": sans-serif ultra-bold condensada (Anton, Impact) — dentro do selo circular
- Headline: Montserrat Bold caixa alta
- Body/CTA: Inter SemiBold

**Iluminação do produto:** key light 45° top-left, luz soft neutra (5500K), specular sutil. Drop shadow 45°, blur 20px, preto 25%. Produto isolado sobre fundo limpo.

**Fundo:** branco clean com padrão sutil de checkmarks (✓) em baixa opacidade 3% como textura de fundo. Opcional: leve gradiente radial branco→verde muito claro no centro.

**Saturação:** baixa-média, tom de "política oficial de loja" — sinal de confiança.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Selo circular GIGANTE top-right (35% da largura) "30 DIAS PARA TROCAR OU DEVOLVER" com rotação -8°
2. Produto hero centro-esquerda (35% largura), limpo
3. Headline top-left em 2 linhas: "NÃO GOSTOU?\nDEVOLVEMOS O DINHEIRO"
4. Lista vertical com 3 benefícios com checkmark verde: "✓ Sem burocracia", "✓ Frete de volta por conta da casa", "✓ Reembolso em até 5 dias"
5. CTA preto retangular na base
6. Microcopy legal ("*conforme CDC Art. 49")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-20%: Headline "NÃO GOSTOU? DEVOLVEMOS"
- 20-45%: Produto hero centralizado
- 45-72%: Selo circular gigante com "30 DIAS" no centro + lista de 3 benefícios
- 72-88%: CTA full-width preto
- 88-100%: microcopy legal

**16:9:** NÃO SUPORTADO. Selo circular gigante quebra em wide. Redirecionar para F121 + linha rodapé "30 dias garantia".

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a risk-reversal guarantee ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: clean {BG_PRIMARY} with very subtle 3% checkmark icon pattern in pale green, optional soft radial gradient white toward {BG_SECONDARY} edges, no heavy texture
- Top-right corner: massive circular green badge {BADGE_BG} (35% of image width) with white bold text "{GUARANTEE_DAYS} DIAS" on top line and "{GUARANTEE_SUBTEXT}" on lower line (e.g. "PARA TROCAR OU DEVOLVER"), ultra-bold condensed sans-serif inside, thin golden {BADGE_TEXT} border ring, badge rotated -8 degrees, large clean drop shadow beneath badge
- Center-left (35% width): {HERO_SCENE}
- Top-left: headline "{HEADLINE_LINE_1}" on line one and "{HEADLINE_LINE_2}" on line two in black Montserrat Bold uppercase
- Mid-left vertical list: 3 benefit lines each with a solid green checkmark icon, text in dark gray Inter SemiBold: "{BENEFIT_1}", "{BENEFIT_2}", "{BENEFIT_3}"
- Bottom center: solid {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}"
- Bottom micro-text: "*{LEGAL_NOTE}" (e.g. "conforme CDC Art. 49") in medium gray Inter Regular

STYLE:
- Trust-forward, institutional-clean aesthetic
- Guarantee badge is the dominant visual anchor — it must communicate "safety" at thumbnail size
- All text solid flat colors with correct spelling mandatory
- Only hero product has photographic lighting — badge/text flat
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Guarantee badge with "DIAS"
2. Product hero
3. Headline
4. Benefit list
5. CTA
6. Legal micro-text

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-20%): headline stacked
- Middle-upper (20-45%): product hero centered
- Middle-lower (45-72%): giant circular guarantee badge centered + 3 benefit lines stacked vertically below
- Lower (72-88%): full-width black CTA button
- Bottom (88-100%): legal micro-text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, 300g supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"trust-clean"` (trust-clean/premium/minimal) |
| `GUARANTEE_DAYS` | sim | — | `"30"` (7/30/60/90) |
| `GUARANTEE_SUBTEXT` | sim | `"PARA TROCAR OU DEVOLVER"` | `"PARA TROCAR OU DEVOLVER"` |
| `HEADLINE_LINE_1` | sim | — | `"NÃO GOSTOU?"` |
| `HEADLINE_LINE_2` | sim | — | `"DEVOLVEMOS O DINHEIRO"` |
| `BENEFIT_1` | sim | — | `"Sem burocracia"` |
| `BENEFIT_2` | sim | — | `"Frete de volta por nossa conta"` |
| `BENEFIT_3` | sim | — | `"Reembolso em até 5 dias úteis"` |
| `LEGAL_NOTE` | sim | `"conforme CDC Art. 49"` | `"conforme CDC Art. 49"` |
| `TONE` | sim | `"institucional-direto"` | `"institucional-direto"` / `"acolhedor"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"COMPRAR SEM RISCO"` | `"GARANTIR"` / `"COMPRAR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (risco-reverso direto):**
```
Não gostou? Devolvemos o dinheiro.

30 dias para testar a Creatina Douravita 300g. Se não render, a gente paga o frete de volta e reembolsa em até 5 dias úteis.
Sem burocracia.
```

**Primary Text — Variação B (CDC reforçado):**
```
CDC dá 7 dias. A gente dá 30.

Creatina Douravita 300g com garantia de 30 dias para trocar ou devolver — frete de volta por nossa conta.
```

**Primary Text — Variação C (primeira compra):**
```
Primeira vez na Douravita? Compra sem medo.

Creatina 300g com 30 dias de garantia total. Não serviu, devolvemos tudo.
```

**Título do anúncio (headline):**
- A: `30 dias para devolver`
- B: `Compre sem risco`
- C: `Não gostou, devolvemos`

## Variações A/B do Formato

1. **V1 — Selo Azul-Trust:** troca verde #27AE60 por azul #0A2540 no selo. Sinaliza "institucional" / "bancário", menor emoção, mais autoridade.
2. **V2 — Timeline Visual:** lista de 3 benefícios vira linha do tempo horizontal com ícones numerados (1. Pediu, 2. Testou, 3. Devolveu se quiser). Mais didático.
3. **V3 — Garantia 90 Dias:** selo vai para 90 dias (acima de competidores). Variante para ticket alto/assinatura.

## Compliance (BR)

- **CDC Art. 49:** 7 dias corridos de arrependimento a partir do recebimento para compra fora de estabelecimento físico — é PISO LEGAL; oferecer 30/90 é diferencial. Nunca oferecer menos que 7.
- **Meta Ads:** claim de garantia precisa ser real e cumprível. Se cliente reclama e política não é cumprida, ad pode ser reprovado por "misleading claim".
- **Produto saúde (Douravita):** ANVISA — garantia é sobre reembolso, não sobre eficácia. Não prometer "se não tiver resultado, devolvemos" para suplemento (ANVISA reprova claim de eficácia).

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F409-{produto-slug}-{dias}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo da marca Douravita
- Selos regulatórios (ANVISA, ABNT)
- QR code
- URL/short link
- Seta/ícone de CTA
- Termos legais completos (política de troca, link para página)

## Erros Comuns

1. **Selo pequeno:** se selo "30 DIAS" não ocupa pelo menos 25% da área útil, o gatilho de confiança não dispara. Manter o selo como elemento dominante.
2. **Garantia com asteriscos demais:** "*exceto produtos em promoção", "*não vale para combo" etc. matam a promessa. Simplificar regras até caber em 1 linha de microcopy.
3. **Promessa de eficácia disfarçada de garantia:** "se não crescer músculo, devolvemos" é reprovado pela ANVISA. Garantia deve ser sobre insatisfação geral, não sobre resultado fisiológico.
