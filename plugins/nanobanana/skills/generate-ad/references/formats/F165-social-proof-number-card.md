---
id: F165
template_version: 2.0
name: Social Proof Number Card
category: E-Commerce & DTC
subcategory: Social Proof & Milestones
industry: multi
ad_type: static
angles: [social-proof, authority, bandwagon, trust-building]
funnel_stages: [tofu, mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [awareness, retargeting, conversao-direta, milestone-marketing]
avoid_for: [niche-ultra-segmentado, lançamento-sem-historico]
event_tags: [anniversary, milestone, launch-celebration]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Native",      aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_midarticle,  name: "Taboola Midarticle",     aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: gdn_leaderboard,     reason: "728x90 — número gigante perde impacto em wide estreito" }
    - { id: gdn_mobile_banner,   reason: "320x50 — inviável" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem" }
    - { id: fb_right_column,     reason: "Low-res desktop — número perde hierarquia" }
---

# Social Proof Number Card

Anúncio estático onde o elemento central é um único número gigante representando um milestone social (clientes atendidos, unidades vendidas, anos de mercado, reviews positivas). Usar em aniversários, lançamentos celebrativos, e em retargeting para bandwagon effect.

## Psicologia

- **Bandwagon effect:** "+12.000 já compraram" ativa o gatilho de "se tanta gente comprou, deve funcionar" — reduz risco percebido para quem hesita.
- **Processamento pré-atencional do número:** o cérebro reconhece números grandes em <200ms; antes de ler copy, o lead já processou a magnitude.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente saturado de celebração (dourado #F59E0B → laranja #EA580C), ou dark premium #0F172A
- Número gigante: branco #FFFFFF, dourado #FBBF24, ou cor de marca saturada
- Texto contextual: branco #FFFFFF ou off-white
- Confetti/elementos decorativos: amarelo/dourado em opacidade 40%
- CTA: preto sólido #000000 ou branco sólido

**Tipografia:**
- Número hero: sans-serif ultra-bold condensada (Impact, Anton, Montserrat Black) — OCUPA 45% da altura
- Sufixo/unidade: Montserrat Bold 28-32pt
- Contexto acima/abaixo do número: Inter Regular 22pt
- Headline micro: Montserrat SemiBold 24pt
- CTA: Montserrat Bold caixa alta 22pt

**Iluminação:** visual flat de celebração — fundo saturado, sem iluminação fotográfica. O número tem glow sutil em sua cor (text-shadow 0px 0px 30px cor@40%) para elevação.

**Fundo:** gradiente radial com centro mais claro (spotlight) atrás do número. Confetti geométrico pequeno em opacidade 30-40%. Noise 3%.

**Saturação:** muito alta — é anúncio celebrativo, precisa gritar. O número compete apenas com si mesmo.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top strip: headline contextual ("JÁ SÃO") em caixa alta pequena, letter-spacing amplo
2. Centro absoluto: número gigante ocupando 50% da altura, ex: "12.547"
3. Sufixo/unidade abaixo do número ("pessoas 55+ tomando creatina Douravita") em fonte menor
4. Opcional: miniaturas de avatares de clientes em fileira abaixo (5-7 circles em cascata) ou 5 estrelas douradas
5. Bottom: CTA pill + linha de reforço ("Entra no time")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-20%: Headline contextual
- 20-65%: Número hero dominante centralizado
- 65-75%: Sufixo/unidade
- 75-82%: Linha de avatares ou estrelas
- 82-92%: CTA pill
- 92-95%: Linha micro

**16:9 (suportado — taboola, yt_masthead):**
- Split ou centralizado. Modo centralizado: headline à esquerda do número + número ocupando 60% da largura ao centro-direita.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a celebratory Social Proof Number Card in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: radial gradient from bright {BG_COLOR_1} at center to deeper {BG_COLOR_2} at edges, with small geometric confetti (circles, triangles, lines) in golden #FBBF24 at 35% opacity scattered across, subtle 3% noise, no banding
- Top-center (8-18%): contextual headline "{CONTEXT_LABEL}" in Inter SemiBold uppercase 24pt with wide letter-spacing, white color, centered
- Absolute center (18-65%): giant hero number "{HERO_NUMBER}" in Montserrat Black ultra-bold condensed, solid {NUMBER_COLOR}, occupying 50% of image height, flat typography with subtle glow (text-shadow 0px 0px 30px number-color at 40% opacity) for depth, centered
- Below number (65-75%): suffix/unit description "{NUMBER_SUFFIX}" in Montserrat Bold 32pt white, centered, max 2 lines
- Below suffix (75-85%): row of 6 small circular avatar placeholders in light skin tones varied, slightly overlapping, OR five golden solid star icons #FBBF24
- Bottom (85-95%): pill-shaped CTA button "{CTA_TEXT}" in solid black #000000 with white bold text, centered
- Bottom strip (95-100%): reinforcement line "{REINFORCE_TEXT}" in Inter Regular 18pt white at 80% opacity

STYLE:
- Celebratory, milestone-driven aesthetic, confetti-energy
- Hero number must be the dominant visual element, impossible to miss
- All typography flat solid color with correct spelling mandatory
- No photography — purely typographic with geometric confetti
- High saturation, scroll-stopping
- Readable at Instagram thumbnail size (~200px)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Hero number
2. Number suffix/unit
3. Contextual headline
4. CTA button
5. Avatar row or stars
6. Reinforcement line

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): Contextual headline
- 20-65%: Hero number dominant
- 65-75%: Suffix/unit
- 75-82%: Avatars row or stars
- 82-92%: CTA pill full-width
- 92-95%: Reinforcement line
- Everything else identical to base
```

### Override 16:9 (Taboola/Masthead)

```
Replace COMPOSITION with split:
- Left 40%: contextual label + suffix + CTA stacked
- Right 60%: hero number dominant at center-right
- Everything else identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_STYLE` | sim | — | `"celebratory-bold"` |
| `PRODUCT_CATEGORY` | sim | — | `"social-proof-milestone"` |
| `HERO_NUMBER` | sim | — | `"12.547"` / `"+50.000"` |
| `NUMBER_SUFFIX` | sim | — | `"pessoas 55+ tomando creatina Douravita"` |
| `NUMBER_COLOR` | sim | `"#FFFFFF"` | `"#FFFFFF"` / `"#FBBF24"` |
| `CONTEXT_LABEL` | sim | `"JÁ SÃO"` | `"MAIS DE"` / `"NOSSA COMUNIDADE"` |
| `BG_COLOR_1` | sim | `"#F59E0B"` | `"#F59E0B"` / `"#0F172A"` |
| `BG_COLOR_2` | sim | `"#EA580C"` | `"#EA580C"` / `"#1E1B4B"` |
| `CTA_TEXT` | sim | `"Entrar no time"` | `"Comprar a minha"` / `"Ver a comunidade"` |
| `REINFORCE_TEXT` | sim | — | `"4.9 de nota média • 2.300 reviews verificadas"` |
| `AVATAR_OR_STARS` | sim | `"avatars"` | `"avatars"` / `"stars"` |
| `TONE` | sim | `"celebratory"` | — |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | — |
| `ASPECT_RATIO` | sim | `"4:5"` | — |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (celebrativo):**
```
12.547 pessoas acima dos 55 tomando creatina Douravita todo dia.

Se você ainda tá na dúvida se funciona, esse número responde. 💪

Nota média 4.9 · 2.300+ reviews verificadas · Frete grátis acima de R$ 99

Bora entrar no time?
```

**Primary Text — Variação B (direto / bandwagon):**
```
Quando a gente começou, 147 pessoas compraram no primeiro mês.

4 anos depois, somos 12.547 clientes ativos — a maioria acima dos 55.

Não é coincidência. É produto certo, com preço certo, pra quem precisa.

Vem.
```

**Primary Text — Variação C (milestone editorial):**
```
12.547.

Esse é o número de pessoas que confiaram na Douravita pra cuidar da longevidade depois dos 55.

Obrigado a cada um. E se você ainda não entrou no time — a porta tá aberta.
```

**Título do anúncio (headline):**
- A: `Mais de 12 mil pessoas 55+`
- B: `12.547 clientes ativos`
- C: `A maior comunidade 55+`

## Variações A/B do Formato

1. **V1 — Dark celebrativo:** fundo preto #0F172A + número em dourado #FBBF24 + confetti dourado. Visual premium, ideal para milestone de aniversário.
2. **V2 — Múltiplos números:** 3 números empilhados com suas métricas ("12.547 clientes • 4.9 nota • 47 países"). Reduz impacto de cada número mas aumenta densidade de social proof.
3. **V3 — Contador animado (static frame):** renderize o número com efeito de "contador subindo" (primeiros 3 dígitos em destaque + últimos 2 borrados/em movimento). Sugere crescimento vivo.

## Compliance (BR)

- **CDC:** número deve ser verificável/auditável — se afirmar "12.547 clientes", precisa ter base de dados que suporte.
- **Meta Ads:** alegações numéricas sobre reviews precisam ter plataforma vinculada (Trustpilot, ReclameAqui, Google) — não inventar "4.9 de nota".
- **Produto saúde (Douravita):** número não pode implicar eficácia clínica ("12 mil pessoas se curaram") — sempre posicionar como adoção, não resultado.

## Export Specs

- Formato: PNG (preferido, texto crisp em número grande) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F165-{milestone-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Avatares reais de clientes (com autorização)
- Logo Douravita no rodapé
- Selo Trustpilot/Google/ReclameAqui
- QR code para reviews
- URL curta
- Termos legais pequenos (fonte da contagem)

## Erros Comuns

1. **Número redondo não plausível:** "+1.000.000 de clientes" para brand pequena soa inflado. Preferir números específicos "12.547" — mais crível que "+10.000".
2. **Sufixo vago:** "pessoas" em vez de "pessoas 55+ tomando creatina" — a especificidade transforma número em prova relevante para a persona certa.
3. **Sem contexto temporal:** "12.547 clientes" sem "em 4 anos" soa frio; "12.547 clientes em 4 anos" adiciona peso de trajetória.
