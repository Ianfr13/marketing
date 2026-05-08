---
id: G07
template_version: 2.0
name: Controversial Take
category: DTC Creative
subcategory: Curiosity-Based
industry: multi
ad_type: dtc-creative
angles:
- curiosity-attention
- contrarian
- category-disruption
- scroll-stop
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 4
text_heavy: true
generation_steps: 1
best_for:
- brand-launch
- category-disruption
- cold-traffic
- ig_feed
- fb_feed
avoid_for:
- bofu-urgency
- warm-retargeting
- regulated-claims
- price-driven
event_tags:
- brand-launch
- manifesto-campaign
- category-redefine
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: text-dominant
    recommended: true
  '4:5':
    pixels: 1080x1350
    layout: vertical
    recommended: true
  '9:16':
    pixels: 1080x1920
    layout: vertical-stack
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
    recommended: true
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
    recommended: true
  - id: ig_stories
    name: Instagram Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_reels_cover
    name: Instagram Reels Cover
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
  - id: yt_masthead
    reason: 16:9 — manifesto textual vertical gera intimidade, wide dilui
  - id: gdn_leaderboard
    reason: 728x90 — controversial statement precisa peso visual
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para statement impactante
  - id: taboola_feed_thumbnail
    reason: Native — claim provocativo viola diretriz editorial
  - id: fb_right_column
    reason: Low-res — statement perde legibilidade
template_color_defaults:
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, dramatic side-lighting
  with deep shadow, positioned {PRODUCT_POSITION}, rim light separating from background,
  rendered as if it's the "rebel product" standing alone
template_text_defaults:
  ACCENT_COLOR: '#F59E0B'
  ALIGNMENT: left
  BG_COLOR_NAME: cream
  BG_HEX: '#F8F4EC'
  BRAND_NAME: Douravita
  BYLINE: DOURAVITA · 2026
  EMPHASIS_TREATMENT: italic + underline on key phrase
  FONT_STYLE: editorial serif
  HEADLINE_MAIN: ÔMEGA-3 GENÉRICO ≠ DOURAVITA.
  PRODUCT_POSITION: right-half
  TEXT_COLOR: '#0A0A0A'
---

# Controversial Take

Desafia sabedoria convencional da categoria com afirmação forte, quase ofensiva a quem está confortável. "Tudo o que você sabe sobre creatina está errado." "Suplemento pra 55+ é farsa." "Seu multivitamínico é placebo." Formato manifesto. Alto engagement porque polariza — gente que concorda compartilha, gente que discorda comenta argumentando (ambos viram reach).

## Psicologia

- **Polarization = engagement:** Meta algoritmo premia ads que geram comentários. Afirmações controversas disparam debate → comentários → distribuição orgânica extra.
- **Status quo challenge:** cérebro humano tem bias de confirmação — quando alguém ataca essa confirmação, ativa-se System 2 (pensamento analítico) → engajamento profundo vs scroll passivo.
- **Brand-as-rebel:** ads controversos posicionam a marca como "a que fala a verdade" vs concorrentes "safe" → diferenciação psicológica instantânea.

## Visual DNA

**Paleta:**
- Fundo: preto dominante #0A0A0A OU branco editorial #FAFAFA (depende do tom — sombrio ou investigativo)
- Texto: alto contraste (branco sobre preto, preto sobre branco)
- Accent color para palavra-bomba: vermelho #E63946, amarelo #FFD60A, ou laranja #FF6B35
- Produto: fiel à embalagem, posicionado como "rebelde" (canto, off-axis)

**Tipografia (herói absoluto):**
- Headline: serif editorial heavy (Playfair Display Black, Canela Black) OU sans-serif político (Helvetica Neue Black, Söhne Kraftig)
- Tamanho: 70-80% da altura quando possível
- Mix de fontes comum: statement em sans-serif + palavra-chave em serif italic (para ênfase editorial)
- Alinhamento: left-aligned (estilo manifesto) ou centered (estilo outdoor político)
- Caixa baixa é permitida se tom for "conversa de um amigo honesto"

**Iluminação do produto:**
- Dramática, quase noir: side-light com shadow densa
- Rim light opcional separando produto do fundo
- Lighting reforça o tom "verdade desconfortável"

**Fundo:**
- Solid color, 3-5% film grain (feel editorial/jornal)
- Possível textura sutil de "papel rasgado" ou "manchete de jornal" em variações
- Zero props, zero distrações

## Layout por Aspect Ratio

**1:1 / 4:5 (ig_feed, fb_feed — recomendado):**
1. Top 70-80%: headline manifesto, dominante, 3-5 linhas quando necessário
2. Palavra-bomba em cor accent ou tamanho 20% maior
3. Bottom 12-15%: produto pequeno + uma linha de subheadline ("Douravita — e a gente prova isso.")
4. Bottom 6%: CTA discreto ("Prove", "Ver Manifesto", "Discorde", "Concorda?")

**9:16 (stories/reels/shorts — override):**
- Headline ocupa terço superior e médio (respirando dentro das safe zones Meta)
- Produto em terço inferior
- CTA dominante bottom

**16:9:** NÃO SUPORTADO. Manifesto precisa verticalidade ou quadrado para feel íntimo — wide vira outdoor impessoal e perde força de convicção.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
You are a world-class advertising art director and commercial photographer creating a bold, conceptual Controversial Take advertisement for {BRAND_NAME}. This is a manifesto-style ad — think Dove's "Real Beauty" campaign typography, Patagonia's "Don't Buy This Jacket", Cards Against Humanity's black-and-white rebellion.

THE CONCEPT: a provocative contrarian statement dominates the ad. The headline directly challenges conventional wisdom in the {PRODUCT_CATEGORY} category. It's confident enough to polarize — people either nod in agreement or rage-comment. Both drive distribution.

COMPOSITION ({ASPECT_RATIO}):
- Background: solid {BG_COLOR_NAME} ({BG_HEX}), subtle 4% film grain for editorial/newsprint feel, zero gradient, zero props
- Dominant (75-80% of image height): manifesto headline "{HEADLINE_MAIN}" rendered in {FONT_STYLE}, {TEXT_COLOR}, {ALIGNMENT} aligned, line-breaks controlled for max rhetorical impact
- Key word emphasis: {EMPHASIS_TREATMENT}
- Lower-corner (15-18% of height): {HERO_SCENE}
- Bottom 6-8%: short byline "{BYLINE}" in smaller clean type (editorial signoff) + CTA "{CTA_TEXT}"

HEADLINE TYPOGRAPHY DETAILS:
- Font: {FONT_STYLE} (options: "heavy editorial serif like Playfair Display Black", "political sans-serif like Helvetica Neue Black", "newspaper serif like Canela", "stencil military like Bureau Grotesque")
- If {ALIGNMENT} == "left-aligned": manifesto-style, feels like personal letter
- If {ALIGNMENT} == "centered": feels like political poster / outdoor billboard
- Leading tight (1.05-1.10) for density
- Tracking: 0 or -2% (not too loose — manifesto feels compressed)

EMPHASIS TREATMENTS (choose per `EMPHASIS_TYPE`):
- "color-swap": the key word or phrase rendered in accent color ({ACCENT_COLOR}) while rest is base color
- "italic-serif-mix": the key word in italic serif, rest in sans-serif — adds rhetorical weight
- "crossed-out": word with strike-through and replacement word beside/below (myth-busting)
- "underlined-hand": hand-drawn underline in accent color beneath the key word
- "size-burst": key word 1.3x larger than surrounding text in same color

LIGHTING (product):
- Dramatic side-lighting from upper-right at 60 degrees, key-to-fill ratio 5:1
- Deep shadow on the opposite side, editorial/noir feel
- Rim light at -10 degrees from back to separate product from saturated background
- Color temp 4600K slight warm cast

HYPERREAL TEXTURES:
- Product packaging rendered sharp, label fully legible — the rebel product is REAL, not conceptual
- Film grain on background evokes newsprint / editorial magazine
- Headline typography crisp, zero aliasing, perfect kerning

REFERENCE IMAGE 1 (must follow if provided): This is the ACTUAL product. Reproduce packaging with photographic accuracy in the small corner hero shot.

COLOR DISCIPLINE:
- Background: ONE solid color
- Text: ONE color + ONE accent color on the emphasis
- Product: true packaging colors
- Total unique colors: max 4
- No ornamental graphics, no icons, no illustrations — just typography + product + accent

ANTI-GENERIC DIRECTIVE:
This should NOT look like a quote-card Instagram post. This should NOT look like a motivational slide. It should look like an editorial manifesto — the kind of ad that makes half the people angry and the other half say "FINALLY someone said it". If the headline could appear on any brand's generic quote card, rewrite until it's uniquely confrontational to THIS category.

Text crisp, legible, spelled correctly in {LANGUAGE}. Zero typos in the manifesto — ONE typo destroys credibility.

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack respecting Meta safe zones (avoid top 250px and bottom 250px):
- Headline dominates 25-70% vertical range (inside safe zones)
- Product in corner at 75-85% vertical
- Byline + CTA in bottom safe zone
- Everything else (typography, lighting, color discipline, anti-generic directive) identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"suplementos 55+"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil DOURAVITA CREATINA label, 300g"` |
| `HEADLINE_MAIN` | sim | — | `"SUPLEMENTO\nPRA 55+ É\nUMA FARSA."` (max 4 linhas, alto impacto) |
| `FONT_STYLE` | sim | — | `"heavy editorial serif like Playfair Display Black"` / `"political sans-serif like Helvetica Neue Black"` |
| `ALIGNMENT` | sim | — | `"left-aligned"` (manifesto pessoal) / `"centered"` (outdoor político) |
| `TEXT_COLOR` | sim | — | `"pure white #FFFFFF"` ou `"solid black #0A0A0A"` |
| `EMPHASIS_TYPE` | sim | — | `"color-swap"` / `"italic-serif-mix"` / `"crossed-out"` / `"underlined-hand"` / `"size-burst"` |
| `EMPHASIS_TREATMENT` | sim | — | `"the word 'FARSA' is rendered in saturated red #E63946, 20% larger than surrounding words, in italic heavy serif contrasting with surrounding sans-serif"` |
| `ACCENT_COLOR` | sim | — | `"red #E63946"` / `"yellow #FFD60A"` / `"orange #FF6B35"` |
| `PRODUCT_POSITION` | sim | — | `"lower-right corner, slightly off-axis rotated 5 degrees counter-clockwise, as if casually placed"` |
| `BYLINE` | sim | — | `"— Douravita. E a gente prova."` |
| `CTA_TEXT` | sim | — | `"VEJA A PROVA →"` |
| `BG_COLOR_NAME` | sim | — | `"pure black"` / `"off-white cream"` |
| `BG_HEX` | sim | — | `"#0A0A0A"` / `"#F5F1E8"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (manifesto completo):**
```
Vou falar o que ninguém do setor quer ouvir:

90% dos "suplementos pra 55+" são exatamente iguais ao suplemento comum — só que com rótulo laranja-terracota e preço 40% maior.

O "blend especial 55+" geralmente é creatina comum com uma pitada de cálcio pra justificar o marketing.

Douravita Creatina 300g é creatina pura. Ponto. Pureza HPLC > 99%. Mesmo pote, mesmo preço, sem placebo.

Se outro laboratório provar que tá errado, a gente devolve teu dinheiro em dobro.
```

**Primary Text — Variação B (punchline direta):**
```
"Suplemento pra 55+" é geralmente suplemento comum com marketing. 🤷

Ou você compra a creatina pura (que atleta de 25 anos toma) pela metade do preço, ou paga mais caro pra uma versão "premium idosa" que tem o mesmo ingrediente.

Douravita 300g — sem frescura. R$ 89.
```

**Primary Text — Variação C (provocação):**
```
Se você concorda, compartilha.
Se discorda, comenta o por quê que a gente responde.

Todo suplemento "55+" vendido no Brasil é uma versão marketada do mesmo produto comum. A única diferença é o preço (30-50% a mais).

Douravita 300g é só creatina de verdade, no preço honesto.
```

**Título do anúncio (headline):**
- A: `Suplemento 55+ é farsa`
- B: `O manifesto Douravita`
- C: `Nada contra os outros, mas...`

## Variações A/B do Formato

1. **V1 — Statement Serif Heavy:** manifesto puro em serif grande (Playfair), estilo "NY Times editorial".
2. **V2 — Anti-Industry Callout:** lista de práticas do setor sendo denunciada ("1. Rótulos mentirosos. 2. Preço inflado. 3. Ingrediente fake.").
3. **V3 — Opinion Piece Format:** texto em estilo de coluna de opinião de jornal, com tagline de autor.
4. **V4 — Myth vs Truth:** "O QUE DIZEM: [myth]." / "A VERDADE: [truth]." — dividido em 2 blocos.
5. **V5 — Refuting a Specific Competitor Claim:** statement direto sobre claim que concorrente faz (cuidado legal).
6. **V6 — Conspiracy-Light:** "Por que ninguém fala disso?" + lista de motivos — gera engagement altíssimo mas cuidado com tom (não pode parecer fake news real).

## Compliance (BR)

- **CONAR (Art. 32 — Publicidade comparativa):** controversial takes que mencionam nominalmente concorrentes podem ser processados. PREFERIR generalização ("indústria de suplementos") a nomes específicos.
- **Saúde/Suplementos (ANVISA):** controversial statement não pode desqualificar categoria inteira de produtos registrados ("todo multivitamínico é golpe" = potencial ação). Focar em "a maioria tem problemas X, Y, Z" + provar.
- **Meta Ads:** claims fortes exigem base factual — se reportado, Meta derruba ad e pode banir página. Ter estudo/teste que comprove claim.
- **Douravita 55+:** audiência 55+ responde BEM a tom contrarian/irreverente (geração questionadora), mas não tolera claims falsos (alta literacia midiática). Equilíbrio: ousadia + verdade verificável.

## Export Specs

- Formato: PNG (texto crítico) ou JPG 92%
- Color space: sRGB
- Peso máx: 800KB (pouco visual, muito texto)
- DPI: 72
- Nome do arquivo: `G07-{produto-slug}-{manifesto-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Refinamento de tipografia em Figma (Playfair + Helvetica juntos exigem ajuste manual de baseline)
- Logo em rodapé
- URL
- Disclaimer/fonte do claim (obrigatório em ad controverso)
- Adição de número de registro ANVISA se aplicável

## Erros Comuns

1. **Statement genérico:** "Sua marca merece melhor" não é controversial — é platitude. Precisa ATACAR uma crença específica da categoria.
2. **Claim sem base:** controversia sem prova = processo. Todo statement forte precisa ter página de prova (landing com teste/estudo).
3. **Tom raivoso/tóxico:** controversial ≠ ofensivo. Tom deve ser de "amigo honesto" ou "jornalista investigativo", não de "influencer brigando".
4. **Produto grande demais:** o TEXTO é o herói. Produto pequeno no canto reforça "é o rebelde que sabe da verdade".
5. **Muito elemento visual:** gráficos, ícones, ilustrações diluem manifesto. Tipografia + produto + cor de accent = só isso.
6. **Headline comprida demais:** máximo 4 linhas. Ideia complexa quebra o impacto de 0.5s.
