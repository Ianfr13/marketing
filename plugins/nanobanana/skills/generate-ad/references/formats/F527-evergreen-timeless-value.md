---
id: F527
template_version: 2.0
name: Evergreen / Timeless Value
category: Brand & Awareness
subcategory: Value Proposition
industry: multi
ad_type: static
angles: [autoridade, brand-value, educativo, sempre-verde]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [brand-awareness, sempre-rodando, escala-longa, cold-traffic]
avoid_for: [promo-sazonal, bofu-urgente, liquidacao]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumb",  aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
  unsupported:
    - { id: taboola_midarticle,     reason: "Native mid-article — tom educativo funciona mas layout precisa de mais densidade" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para proposta de valor completa" }
    - { id: gdn_mobile_banner,      reason: "320x50 — ilegível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — perde sofisticação editorial" }
---

# Evergreen / Timeless Value

Anúncio estático com proposta de valor atemporal — não depende de oferta, data ou desconto. Serve como criativo "sempre verde" rodando o ano todo em awareness. Foco em benefício claro, credibilidade calma e pregnância de marca.

## Psicologia

- **Autoridade calma:** sem urgência artificial, o criativo projeta segurança e maturidade de marca — audiência fria confia mais.
- **Repetição-frequência funciona:** formato que não "envelhece" pode rodar 6+ meses em escala, gerando consolidação de memória de marca (efeito de mera exposição).

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white quente (#F8F5F0) ou bege suave (#F5F1E8)
- Texto principal: carvão (#1F2937)
- Accent editorial: verde-sálvia (#84A98C) ou terracota (#C96442)
- CTA: navy sólido (#0F172A) ou marrom profundo (#5F3D29)
- Produto: cores naturais sem saturação artificial

**Tipografia:**
- Headline: Playfair Display ou Canela serif Bold, 44pt — sensação editorial
- Subcopy: Inter Medium 22pt, line-height 1.5
- CTA: Inter Bold caixa alta 22pt
- Pull-quote de benefício: Playfair italic 28pt

**Iluminação:** fotografia editorial natural — key light janela, soft, 60-70% difusa. Sem hard shadows dramáticas. Produto com drop shadow ângulo 90°, blur 30px, preto 12% opacidade — sutil.

**Fundo:** papel texturizado 4-6% grão visível (textura linen ou paper). Gradiente opcional da paleta bege para criar ambiente editorial de revista/livro.

**Ícones:** mínimos — linhas serifadas, ornamentos tipo asterisco (✱) ou linha horizontal fina para separar seções.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 15%: pequeno label "NUTRIÇÃO DE VERDADE" ou nome da marca em caps caixa pequena + linha horizontal
2. Headline editorial (15-40%): frase em 2 linhas, Playfair Bold, com uma palavra em itálico para destaque
3. Produto hero (40-72%): foto editorial calma — luz de janela, fundo integrado, sem aggressive props
4. Subcopy (72-82%): 1 linha curta explicando o benefício principal (sem números)
5. Ornamento/divider
6. Bottom 15%: CTA sutil — retângulo outline navy + texto "CONHEÇA" ou "VER LINHA"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-25%): label marca + linha horizontal + headline editorial em 3 linhas
- Middle (25-70%): produto hero centralizado, cenário natural
- Lower (70-82%): subcopy curto
- Bottom (82-92%): CTA minimalista

**16:9 (supported — taboola_feed_thumbnail, yt_masthead, taboola_feed_square):**
- Layout horizontal — produto à esquerda 35%, texto editorial + CTA à direita 65%
- Ideal para native content e display
- Mantém a mesma estética editorial

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial Evergreen brand ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: warm off-white #F8F5F0 with subtle 5% paper linen texture, zero noise banding
- Top (8-18%): small uppercase label "{BRAND_LABEL}" in Inter Medium 14pt charcoal #1F2937, followed by thin 1px horizontal divider line centered
- Headline (18-40%): "{HEADLINE}" in Playfair Display Bold serif 44pt charcoal, max 2 lines, one key word in italic for emphasis, generous 1.2 line-height
- Hero product (40-72%): photographic editorial shot of {PRODUCT_HERO_VISUAL} with soft natural window lighting from left at 60 degrees, 70% diffused key, shallow depth of field, subtle shadow at 90 degrees 30px blur 12% opacity, composed calmly with breathing room
- Subcopy row (72-82%): single line "{SUBCOPY}" in Inter Medium 22pt charcoal, centered
- Small ornament (~82%): subtle decorative asterisk or thin line
- Bottom (85-97%): outline rectangle CTA button, 2px charcoal border, transparent fill, "{CTA_TEXT}" in Inter Bold uppercase 22pt charcoal

STYLE:
- Editorial magazine / premium slow-brand aesthetic
- All text uses solid flat colors with correct spelling mandatory
- Product photographed like a still-life, not a sales pitch
- No urgency elements, no price, no discount badges
- Evergreen timeless — works 365 days a year
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Headline
3. Brand label
4. Subcopy
5. CTA

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical editorial stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): brand label + divider + headline in 3 lines, Playfair Bold serif
- Middle (25-70%): product hero centered, natural editorial lighting
- Lower (70-82%): subcopy in 1 line, Inter Medium
- Bottom (85-92%): outline CTA button minimal

Everything else (style, palette, typography rules) identical to base.
```

### Override 16:9 (Masthead / Taboola Feed)

```
Replace COMPOSITION with horizontal wide layout:
- Left 35%: product hero with editorial lighting
- Right 65%: brand label top + headline Playfair Bold in 2 lines + subcopy + outline CTA, all left-aligned with generous whitespace

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar of premium creatine supplement with gold foil label, still-life editorial"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"premium"` / `"minimal"` |
| `BRAND_LABEL` | sim | — | `"DOURAVITA — NUTRIÇÃO DE VERDADE"` |
| `HEADLINE` | sim | — | `"Força que *não envelhece* com você."` |
| `SUBCOPY` | sim | — | `"Creatina pura, fabricada no Brasil."` |
| `TONE` | sim | `"editorial-calm"` | `"editorial-calm"` / `"authoritative"` / `"poetic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"CONHECER"` | `"VER LINHA"` / `"SABER MAIS"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (educativo-calmo):**
```
Depois dos 55, o corpo perde cerca de 1% de massa muscular por ano. 

Creatina é um dos poucos suplementos com evidência sólida pra frear esse ciclo — e você só precisa de 3g por dia.

Sem pressa, sem milagre. Apenas ciência aplicada.
```

**Primary Text — Variação B (brand-voice):**
```
A gente fala de nutrição de verdade.

Não promete virar atleta aos 60. Promete manter força, energia e clareza pra viver os anos bons com autonomia.

Creatina Douravita. Feita no Brasil, com padrão farmacêutico.
```

**Primary Text — Variação C (curto-poético):**
```
Força que não envelhece com você.

Creatina Douravita.
```

**Título do anúncio (headline):**
- A: `Força que não envelhece`
- B: `Creatina, todo dia`
- C: `Nutrição de verdade`

## Variações A/B do Formato

1. **V1 — Black Edition:** substitui fundo bege por preto profundo #0A0A0A e texto cru em bege claro. Percepção "luxo silencioso" — ideal para audiências premium.
2. **V2 — Dual-Product:** dois produtos lado a lado com linha divisória fina (ex: creatina + multivitamínico). Reforça "linha" de produtos, não peça única.
3. **V3 — Benefit Triplet:** em vez de 1 headline, 3 benefícios curtos em coluna à direita do produto (força · sono · recuperação). Funciona em 1:1 e ganha densidade informacional sem perder tom editorial.

## Compliance (BR)

- **CDC + Art. 37:** formato sempre-verde exige que o claim (benefício) seja verificável. Usar linguagem genérica ("força", "energia") ao invés de afirmações específicas.
- **Meta Ads:** tom editorial reduz risco de rejeição. Sem antes/depois, sem promessas dramáticas — aprovação fácil.
- **Produto saúde (Douravita):** ANVISA — não pode prometer cura, diagnóstico, emagrecimento. Manter linguagem nutricional.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F527-{produto-slug}-evergreen-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicionar em overlay via Figma/Canva:
- Seta/ícone CTA (raro nesse formato)
- QR code (opcional, pequena em rodapé)
- Logo Douravita minúsculo (já pode estar no label do produto)
- Disclaimer legal fino
- URL / short link
- Selos ANVISA/ABNT

## Erros Comuns

1. **Adicionar urgência:** incluir "OFERTA" ou prazo mata o propósito evergreen. Se precisar urgência, use F121 ou F529, não F527.
2. **Texto demais:** formato editorial precisa respiro. Headline curto (≤8 palavras) + subcopy 1 linha. Evitar bullets.
3. **Foto agressiva:** iluminação dura / studio flash destrói o tom editorial. Usar luz natural difusa sempre.
