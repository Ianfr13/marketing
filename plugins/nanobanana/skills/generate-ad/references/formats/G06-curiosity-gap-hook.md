---
id: G06
template_version: 2.0
name: Curiosity Gap Hook
category: DTC Creative
subcategory: Curiosity-Based
industry: multi
ad_type: dtc-creative
angles:
- curiosity
- open-loop
- click-driver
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
- cold-traffic
- click-through
- curiosity-driven
- ig_feed
- fb_feed
avoid_for:
- bofu-urgency
- flash-sale
- warm-retargeting
- premium-luxury
event_tags:
- content-push
- landing-page-test
- category-education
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
    reason: 16:9 — texto dominante em wide vira outdoor, perde intimidade
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para headline-enigma + produto
  - id: gdn_mobile_banner
    reason: 320x50 — curiosity gap precisa respiro visual
  - id: taboola_feed_thumbnail
    reason: Native — claim provocativo pode ser flagged como clickbait
  - id: fb_right_column
    reason: Low-res — headline perde legibilidade
template_color_defaults:
  ACCENT: '#E63946'
  ACCENT_2: '#FFD60A'
  CTA_TEXT: '#FFFFFF'
default_hero: small product hero shot of {PRODUCT_HERO_VISUAL}, clean catalog lighting,
  label crisp and legible — serves as visual credibility
template_text_defaults:
  BG_COLOR_NAME: warning yellow
  BG_HEX: '#FFD60A'
  BRAND_NAME: Douravita
  HEADLINE_COLOR: '#0A0A0A'
  HEADLINE_MAIN: ESSE ÔMEGA ESTÁ ERRADO.
  HIGHLIGHT_TREATMENT: circle
  SUBHEADLINE: A diferença molecular que decide se o ômega absorve.
---

# Curiosity Gap Hook

Headline provocativo que cria loop aberto mental — o viewer PRECISA clicar para fechar o gap. "Sua creatina tá perdendo 6 coisas." "97% dos brasileiros 55+ não sabem disso." "O ingrediente que 9 em cada 10 multivitamínicos esquecem." Visual serve ao texto — produto aparece como prova discreta, não herói. Objetivo: CTR alto para landing page ou artigo.

## Psicologia

- **Information gap theory (Loewenstein, 1994):** quando alguém percebe lacuna entre o que sabe e o que quer saber, surge um impulso cognitivo quase físico para fechar essa lacuna. Clickbait honesto explora esse mecanismo.
- **Zeigarnik effect:** tarefas incompletas dominam a memória de trabalho mais que tarefas completas. Headline sem resposta fica "pendurado" no cérebro → clique.
- **Novelty + specificity:** números específicos ("6 ingredientes", "97%") são mais críveis e disparadores do que genéricos ("muitos", "a maioria").

## Visual DNA

**Paleta:**
- Fundo: UMA cor sólida com alto contraste para legibilidade (geralmente preto #0A0A0A, branco #FAFAFA, ou amarelo advertência #FFD60A)
- Texto principal (headline): cor alto-contraste oposta (branco em preto, preto em amarelo)
- Produto: cores reais, pequeno, no canto inferior
- Accent color opcional: vermelho #E63946 para palavra-chave destacada ("MISSING", "ERRADO")

**Tipografia (herói do formato):**
- Headline ocupa 50-70% da altura da imagem — texto É o visual
- Fonte: sans-serif ultra-bold condensada (Impact, Anton, Helvetica Neue Black, Futura Extra Bold)
- Tracking apertado, caixa alta ou title case dependendo do tom
- Possível mixing: palavra-chave em fonte DIFERENTE (serif italic, handwritten) para criar ritmo visual
- Hierarquia: texto principal gigante + número/palavra-destaque circulada/sublinhada/em cor de accent

**Iluminação (do produto):**
- Iluminação limpa de catálogo — o produto NÃO é a estrela, serve de referência
- Sem drama, sem rim light — foto de referência

**Fundo:**
- Cor sólida, 2-3% film grain
- Possível textura de "papel de jornal" / "bloco de notas" em variações editoriais

## Layout por Aspect Ratio

**1:1 / 4:5 (ig_feed, fb_feed — recomendado):**
1. Top 60-70%: headline-enigma, dominante, centralizado ou top-left
2. Palavra ou número-chave destacado (cor diferente, circulado à mão, sublinhado em marker)
3. Bottom 20-25%: produto pequeno em canto (direita ou esquerda), label legível mas discreto
4. Bottom 8%: subheadline resolvendo parcialmente o gap + CTA forte ("Descubra", "Veja a Lista", "Ver Mais")
5. Respiro de 8-10% nas bordas

**9:16 (stories/reels/shorts — override):**
- Headline ocupa terço superior e médio
- Produto em terço inferior (safe zone antes do CTA swipe)
- CTA dominante na base

**16:9:** NÃO SUPORTADO. Headline enigma vertical gera intimidade ("conversa com você"); wide vira outdoor impessoal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
You are a world-class advertising art director and commercial photographer creating a bold, conceptual Curiosity Gap Hook advertisement for {BRAND_NAME}. This is a direct-response-style editorial ad — think Mailchimp's weird headlines, The Hustle newsletter covers, Morning Brew's curiosity-driven ads, Tim Ferriss podcast thumbnails.

THE CONCEPT: the ENTIRE ad is dominated by a provocative headline that opens a loop in the viewer's mind — they MUST click to close the gap. The product plays a supporting role, visible in a corner as proof the ad is legit, but the text is the hero.

COMPOSITION ({ASPECT_RATIO}):
- Background: solid saturated {BG_COLOR_NAME} ({BG_HEX}), subtle 2% film grain to feel editorial, no gradient, no props, no distractions
- Top/Center (55-65% of image height): massive headline "{HEADLINE_MAIN}" in ultra-bold condensed sans-serif (Impact / Helvetica Neue Black / Anton style), tracking tight, color {HEADLINE_COLOR}, centered or left-aligned
- Highlight treatment on key word: {HIGHLIGHT_TREATMENT} — this draws the eye to the "curiosity trigger" word or number within the headline
- Lower-right or lower-left corner (15-20% of image height): {HERO_SCENE}
- Bottom 10%: subheadline "{SUBHEADLINE}" in smaller clean sans-serif (Inter SemiBold), same color as main headline or slightly lighter — partially resolves the gap but teases the full answer
- Bottom edge: clear CTA "{CTA_TEXT}" in contrasting color pill/bar — the "close the loop" button

HIGHLIGHT TREATMENTS (choose per `HIGHLIGHT_TYPE`):
- "circled": hand-drawn imperfect circle around the key word in accent {ACCENT} or {ACCENT_2}, slightly off-center, rough marker texture
- "underlined": wavy hand-drawn underline in accent color beneath the key word
- "color-swap": the key word rendered in accent color while rest is base color
- "crossed-out": strike-through on a word with replacement word above (for myth-busting headlines)
- "number-burst": if headline contains a specific number, render that number 20% larger than surrounding text in accent color

TYPOGRAPHY RULES:
- Headline max 2 lines, each line 3-7 words
- NO body copy in the image body — everything lives in the headline + subheadline
- Number or stat in headline must be SPECIFIC ("6 ingredientes", "97%", "R$ XX") — vague numbers kill curiosity
- Correct spelling non-negotiable in {LANGUAGE}

LIGHTING (for product only):
- Clean catalog lighting on product: soft key from upper-front at 30 degrees, minimal shadow, color temp 5200K
- Product color true to packaging
- Product sits flat on the solid color background (no separate surface)

REFERENCE IMAGE 1 (must follow if provided): This is the ACTUAL product. Reproduce the packaging with photographic accuracy in the small corner shot.

COLOR DISCIPLINE:
- Background: ONE solid color
- Headline text: ONE color (high contrast to bg)
- Accent highlight color: ONE additional color (used ONLY on the highlight treatment)
- Product: true packaging colors
- Total unique colors in frame: max 4

ANTI-GENERIC DIRECTIVE:
This should NOT look like a generic "banner ad" or a product-photo-with-text. The text is a HEADLINE, editorial-weight, confident enough that the product shrinks to a supporting role. If the product dominates, shrink it. The curiosity MUST be the star.

Text crisp, legible, spelled correctly in {LANGUAGE}. Zero typos.

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack respecting Meta safe zones (avoid top 250px and bottom 250px):
- Top 15-25%: Empty safe zone (with optional tiny brand logo centered)
- 25-65% vertical: massive headline dominant
- 65-75% vertical: small product shot
- 75-85% vertical: subheadline
- 85-92% vertical: CTA pill full-width
- Everything else (typography, highlights, color discipline, anti-generic) identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil DOURAVITA CREATINA label, 300g, screw-top lid"` |
| `HEADLINE_MAIN` | sim | — | `"SUA CREATINA TÁ PERDENDO 3 COISAS."` (max 2 linhas, 3-7 palavras por linha) |
| `HIGHLIGHT_TYPE` | sim | — | `"circled"` / `"underlined"` / `"color-swap"` / `"crossed-out"` / `"number-burst"` |
| `HIGHLIGHT_TREATMENT` | sim | — | `"the number '3' in the headline is hand-circled in imperfect red #E63946 marker, slightly rough edges, drawn as if by a real pen"` |
| `SUBHEADLINE` | sim | — | `"Testamos 12 marcas. Só 1 passou. Spoiler: a nossa."` |
| `CTA_TEXT` | sim | — | `"VER A LISTA COMPLETA →"` |
| `BG_COLOR_NAME` | sim | — | `"pure black"` / `"warm cream off-white"` / `"saturated yellow"` |
| `BG_HEX` | sim | — | `"#0A0A0A"` / `"#F5F1E8"` / `"#FFD60A"` |
| `HEADLINE_COLOR` | sim | — | `"pure white #FFFFFF"` (em fundo escuro) ou `"solid black #0A0A0A"` (em fundo claro) |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `TONE` | não | `"provocative"` | `"provocative"` / `"investigative"` / `"contrarian"` / `"curious-friend"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (abrir o gap):**
```
3 coisas que a sua creatina deveria ter e provavelmente não tem.

1. Pureza acima de 99% (testada em HPLC, não "conforme rótulo")
2. Micronização fina pra absorção (senão vira pedra no copo)
3. Lote rastreável com código no site do fabricante

Teste o seu: se falhar em qualquer um dos 3, você tá pagando por placebo.
Creatina Douravita 300g — passa nos 3.
```

**Primary Text — Variação B (contrarian):**
```
97% das creatinas vendidas no Brasil não passam em 1 teste simples. 🚨

A gente testou 12 marcas (inclusive importadas).
Só 1 passou na análise de pureza HPLC.

Descobre qual no link.
```

**Primary Text — Variação C (curiosity + direct):**
```
Você sabe o que tá tomando?

A creatina mais vendida do Brasil foi analisada e tem 3 problemas sérios.
Douravita 300g foi testada no mesmo lab e passou. Pureza acima de 99%.

Pega a sua antes que esgote.
```

**Título do anúncio (headline):**
- A: `3 coisas que falta na sua creatina`
- B: `97% não passam no teste`
- C: `O teste que ninguém faz`

## Variações A/B do Formato

1. **V1 — Number-First:** começa com número gigante ("97%", "3 coisas", "12 marcas") ocupando 40% do frame, headline explicativo em volta.
2. **V2 — Question Hook:** headline como pergunta direta ("Por que sua creatina vira pedra?", "Quanto da sua creatina seu corpo absorve?"). Pergunta aberta > afirmação.
3. **V3 — Myth-Buster:** "MYTH" riscado + "FACT" em baixo, produto pequeno no canto — formato contrarian.
4. **V4 — Specific Stat:** uma estatística chocante em destaque + contexto tiny ("73% das creatinas nacionais têm impurezas detectáveis").
5. **V5 — Negative Review Format:** simula um "1-star review" grande ("É pior do que eu imaginava — e era barata!") com produto COMPETITOR no canto, e você revela que teu produto é a solução no click.
6. **V6 — "Before You Buy":** texto editorial "O que ninguém te conta antes de comprar creatina" — formato blog-like.

## Compliance (BR)

- **CDC + Art. 37 (CONAR):** claim numérico deve ter base real (não inventar "97%"). Citar fonte em rodapé ou garantir que landing page tem estudo/teste real.
- **Saúde/Suplementos (ANVISA):** não pode fazer claim de cura ou eficácia médica. "Pureza" é OK (atributo físico-químico). "Cura dor nas articulações" NÃO.
- **Meta Ads:** formato "97% das pessoas" pode ser reprovado se muito clickbait sem landing page equivalente. Garantir concordância ad-LP.
- **Douravita 55+:** linguagem investigativa funciona bem com ICP 55+ (respondem a "verdades escondidas"). Evitar linguagem gíria/jovem.

## Export Specs

- Formato: PNG (texto crítico, zero compressão) ou JPG 92%
- Color space: sRGB
- Peso máx: 800KB (formato é text-heavy, não tem muita imagem)
- DPI: 72
- Nome do arquivo: `G06-{produto-slug}-{hook-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Refinamento de tipografia em Figma (Impact às vezes sai com kerning estranho)
- Adição de logo em rodapé
- URL da landing page (crítico para CTR)
- Disclaimer ANVISA / fonte do claim numérico (se houver)
- Círculo/sublinhado à mão: se o modelo fez chapado demais, refazer com brush hand-drawn real

## Erros Comuns

1. **Headline vago:** "Algumas marcas são ruins" — zero curiosity. Precisa ser específico ("3 coisas", "97%").
2. **Gap que não fecha no clique:** headline promete mais do que a landing page entrega = CTR alto, conversão zero. Garantir que LP responde EXATAMENTE o gap aberto.
3. **Produto grande demais:** produto roubando cena dilui a força do texto. Produto fica pequeno, no canto.
4. **Texto pequeno:** headline tem que ser LEGÍVEL EM THUMBNAIL. Se não dá pra ler em 200px, falhou.
5. **Accent color em mais de 1 elemento:** cor de destaque (vermelho do círculo) só pode aparecer em 1 lugar. Se aparece no CTA também, dilui o destaque do highlight.
6. **Tom genérico:** "Descubra mais sobre creatina" não abre gap. "A creatina que 9 marcas erram" abre.
