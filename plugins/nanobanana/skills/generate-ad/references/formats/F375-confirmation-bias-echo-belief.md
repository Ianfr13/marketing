---
id: F375
template_version: 2.0
name: Confirmation Bias / Echo Belief
category: Psychology, Viral & Trends
subcategory: Belief Reinforcement
industry: multi
ad_type: static
angles:
- confirmation-bias
- echo-belief
- tribal-signaling
- identity-affirmation
funnel_stages:
- tofu
- mofu
- bofu
funnel_stage_primary: tofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- nurture
- community-building
- tribal-identity
- niche-targeting
avoid_for:
- cold-traffic-generico
- mass-market
- brand-safety-sensitive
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
    reason: Native — tom de pertencimento tribal pode soar divisivo
  - id: taboola_midarticle
    reason: Native — afirmação de crença não casa com editorial
  - id: yt_masthead
    reason: 16:9 — formato requer enquadramento vertical de depoimento
  - id: gdn_leaderboard
    reason: 728x90 — crença precisa espaço para desenvolvimento
  - id: gdn_mobile_banner
    reason: 320x50 — pequeno demais para articular crença
  - id: fb_right_column
    reason: Low-res desktop — tipografia afirmativa não lê
template_color_defaults:
  BG_PRIMARY: '#0A0A0A'
  BG_SECONDARY: '#0F1B2D'
  BG_SECONDARY_2: '#F4EFE6'
  BG_SECONDARY_3: '#FAF0F0'
  CTA_TEXT: '#FFFFFF'
---

# Confirmation Bias / Echo Belief

Anúncio estático que ECOA uma crença que a audiência já tem — "você sabe que X, mas ninguém te escuta; nós também acreditamos em X". Valida identidade tribal e posiciona a marca como membro da mesma tribo. Usar para comunidades de nicho, biohackers, longevidade, fitness sério, mães de pets premium etc.

## Psicologia

- **Confirmation Bias:** pessoas processam e aceitam mais facilmente informações que confirmam crenças prévias — ecoar a crença reduz resistência em ~40%.
- **In-Group Signaling:** sinalizar pertencimento à mesma tribo aciona afeição e confiança imediata ("essa marca entende").

## Visual DNA

**Paleta (uso exato):**
- Fundo: tom signature da tribo (ex: fitness sério = preto; biohacker = azul escuro; longevidade 55+ = creme/azul-petróleo; mães premium = off-white + rose)
- Texto principal: alta contraste com fundo
- Destaque da crença: cor que representa a tribo (vermelho para fitness, azul para biohacker, dourado para longevidade)
- CTA: secundário — o elemento principal é a crença, não o clique

**Tipografia:**
- Headline afirmativa: pesada (sans-serif bold ou serif display) caixa alta parcial — tom declarativo
- Aspas gigantes se for quote-style
- Body: sans-serif regular
- CTA: menor, discreto

**Iluminação:** depende da tribo. Fitness = hard light; longevidade = soft warm; biohacker = clean cool. Consistência com estética da tribo é mais importante que técnica específica.

**Fundo:** textura/paleta que a tribo reconhece como "deles" — evita genérico.

**Saturação:** média-baixa. Destaque da crença tem saturação maior para capturar olhar.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Aspas ou elemento tipográfico de abertura no topo (8%)
2. Headline-crença 2-4 linhas ocupando 55% da altura — afirmação direta no tom da tribo
3. Atribuição opcional ("— Douravita" ou "— todos que treinam sério sabem") abaixo
4. Produto hero pequeno ao lado ou cantinho (20% área) — NÃO é o foco
5. CTA discreto na base: "Acessar" / "Saber mais"
6. Microcopy de tribo: "para quem leva isso a sério"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-10%: aspas / elemento abertura
- 10-65%: Headline-crença dominante
- 65-75%: atribuição
- 75-85%: produto discreto
- 85-92%: CTA
- 92-100%: microcopy tribo

**16:9:** NÃO SUPORTADO. Enquadramento declarativo precisa altura vertical. Usar F373 (brand) ou F371 (curiosity editorial) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a tribal Confirmation Bias / Echo Belief ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} aimed at {TRIBE_AUDIENCE}.

COMPOSITION (declarative belief layout):
- Background: signature palette for the tribe — {TRIBE_BACKGROUND_COLOR} (e.g., {BG_PRIMARY} for serious-fitness, {BG_SECONDARY} for biohackers, {BG_SECONDARY_2} for longevity-55+, off-white with rose accent {BG_SECONDARY_3} for premium-moms), with 2% texture typical of the tribe (grain for editorial, grid for biohacker, soft paper for longevity)
- Top 10%: opening element — an oversized quotation mark in a secondary color, or a tribe-specific small icon
- Headline area (12-65%): declarative belief "{BELIEF_HEADLINE}" in heavy typography (sans-serif bold or display serif depending on tribe), partial caps, 2-4 lines, color with strong contrast, one key word "{KEY_AFFIRMATION}" in tribe-highlight color {HIGHLIGHT_COLOR}
- Below headline (65-75%): attribution line "{ATTRIBUTION}" (e.g., "— quem treina sério sabe", "— {BRAND_NAME}, feito pra isso") in smaller italic or light weight
- Side or corner (75-85%): small photorealistic product thumbnail {PRODUCT_HERO_VISUAL} — intentionally not the star, just present
- Bottom (85-92%): discreet CTA "{CTA_TEXT}" (e.g., "Acessar"), low-profile link style or thin-outlined button
- Bottom (92-98%): tribe microcopy "{TRIBE_MICROCOPY}" (e.g., "Pra quem leva longevidade a sério")

STYLE:
- Declarative, tribal, high-identity — reads like a manifesto page
- Lighting matches tribe aesthetic (hard for fitness, soft warm for longevity, clean cool for biohacker)
- All text correct spelling mandatory
- Belief statement dominates — product is incidental
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Belief headline
2. Key affirmation word with highlight
3. Attribution
4. Product thumbnail
5. CTA
6. Tribe microcopy (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (0-10%): opening quote mark or tribe icon
- 10-65%: Belief headline dominant, 3-4 lines, key affirmation highlighted
- 65-75%: attribution italic
- 75-85%: product small thumbnail
- 85-92%: discreet CTA
- 92-100%: tribe microcopy

Everything else (tribe palette, typography, texture) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"creatine jar, small and incidental"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"identity-driven"` | `"identity-driven"` / `"manifesto"` |
| `TRIBE_AUDIENCE` | sim | — | `"adultos 55+ que levam longevidade a sério"` |
| `TRIBE_BACKGROUND_COLOR` | sim | — | `"warm cream #F4EFE6"` |
| `HIGHLIGHT_COLOR` | sim | — | `"#C9A568 aged gold"` |
| `BELIEF_HEADLINE` | sim | — | `"Longevidade não é pílula.\nÉ rotina."` |
| `KEY_AFFIRMATION` | sim | — | `"rotina"` |
| `ATTRIBUTION` | sim | — | `"— quem envelhece com intenção sabe"` |
| `CTA_TEXT` | sim | `"Acessar"` | `"Conhecer"` |
| `TRIBE_MICROCOPY` | sim | — | `"Pra quem leva longevidade a sério"` |
| `TONE` | sim | `"manifesto"` | `"manifesto"` / `"tribal-warm"` / `"declarative"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (manifesto):**
```
A gente acredita que os 55 são o começo.

Não o começo do fim. O começo do seu corpo trabalhando COM você, com os dados que a ciência finalmente tem.

Não tem fórmula mágica. Tem rotina. E a gente faz o suplemento pra rotina acontecer.
```

**Primary Text — Variação B (validação de crença):**
```
Você já sabe que:
→ Creatina não é só coisa de adolescente
→ Rotina vale mais que hype
→ Ciência > influencer

Foi por isso que a Douravita existe: pra quem pensa assim e cansou de suplemento mal-feito.
```

**Primary Text — Variação C (direta):**
```
Pra quem já entendeu que longevidade é construção, não milagre.

Douravita. Rotina que funciona.
```

**Título do anúncio (headline):**
- A: `Longevidade não é pílula. É rotina.`
- B: `Pra quem já entendeu.`
- C: `55 é começo, não fim.`

## Variações A/B do Formato

1. **V1 — Fitness sério (fundo preto):** trocar creme por preto #0A0A0A, highlight vermelho #E63946, headline "Progresso é lento. Constância é tudo." — funciona pra atleta-hobbyist 30-45.
2. **V2 — Biohacker clean:** fundo azul escuro #0F1B2D + highlight ciano, linguagem mais técnica ("mitocôndria", "NAD+"). Nicho estreito mas converte muito.
3. **V3 — Manifesto sem produto:** remover produto totalmente, texto ocupa frame inteiro — brand + tribe statement puro. Melhor para topo de funil nurture.

## Compliance (BR)

- **CDC:** afirmações identitárias não são reguladas diretamente, mas não podem ser discriminatórias (Lei 12.288/2010).
- **Meta Ads:** "pra quem é sério" / "pra quem entende" pode disparar detection de "personal attribute" — preferir linguagem de valor ("pra quem preza X") a linguagem de julgamento ("pra quem é X").
- **Produto saúde (Douravita):** não fazer manifesto que contradiga orientação médica oficial ("fuja do seu cardiologista" é proibido).

## Export Specs

- Formato: PNG (preferido para tipografia crisp) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F375-{produto-slug}-{tribe}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay:
- Seta/ícone dentro do CTA (formato prefere SEM seta — tom manifesto)
- QR code
- Logo da marca em miniatura
- Termos legais
- URL / short link
- Selos regulatórios (ANVISA)

## Erros Comuns

1. **Tribo errada / tribo genérica:** "para você que gosta de qualidade" não ecoa nada — a crença precisa ser específica da tribo alvo.
2. **Contradizer crença da tribo:** mesmo sem perceber, usar jargão da tribo oposta (ex: linguagem motivacional pop em público biohacker) destrói o efeito.
3. **Produto como estrela:** se o produto dominar o frame, quebra o enquadramento manifesto — produto deve ser incidental, crença domina.
