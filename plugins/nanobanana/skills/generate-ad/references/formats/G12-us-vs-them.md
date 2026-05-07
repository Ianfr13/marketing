---
id: G12
template_version: 2.0
name: Us vs Them
category: DTC Creative
subcategory: Connection-Based
industry: multi
ad_type: dtc-creative
angles: [comparison-connection, differentiation, positioning, scroll-stop]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 4
text_heavy: true
generation_steps: 1
best_for: [category-disruption, competitive-differentiation, conversion, ig_feed, fb_feed]
avoid_for: [cold-audience-brand-new, premium-luxury, regulated-named-competitor]
event_tags: [category-disruption, positioning-push, post-review-attack]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: split-vertical, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: split-horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: stacked-vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: yt_masthead,            reason: "16:9 — split comparison em wide vira banner, perde impacto" }
    - { id: gdn_leaderboard,        reason: "728x90 — 2 colunas + produto + texto impossível" }
    - { id: gdn_mobile_banner,      reason: "320x50 — split impossível no espaço" }
    - { id: taboola_feed_thumbnail, reason: "Native — comparativo pode ser flagged como ataque" }
    - { id: fb_right_column,        reason: "Low-res — detalhe de comparação perde" }
---

# Us vs Them

Split-screen explícito posicionando o produto contra uma alternativa claramente inferior. "THEM" (categoria velha, concorrente genérico, hábito ruim) no lado A. "US" (marca) no lado B. Ícones, textos curtos, checkmarks vs X. Visual claro em 0.5s: "A gente é melhor em coisas específicas." Agressivo, confrontacional, direto — formato BOFU para converter quem já tá pesquisando concorrentes.

## Psicologia

- **Choice architecture:** cérebro humano decide por comparação, não por valor absoluto. Apresentar alternativa inferior ancora percepção de superioridade.
- **In-group tribal identity:** "US vs THEM" ativa circuito tribal (social identity theory, Tajfel) — viewer se identifica com "US" antes mesmo de processar argumentos.
- **Decision simplification:** formato reduz complexidade de avaliar 10 atributos de cada marca → 4-6 comparações diretas → decisão rápida (BOFU conversão).
- **Commitment escalation:** quem lê a lista "US" toda (vs THEM) já fez mini-commitment cognitivo com a marca antes de clicar no CTA.

## Visual DNA

**Paleta (polar — THEM vs US):**
- THEM (lado ruim): paleta dessaturada, cinza/azul frio, vibe clínica-chata-antigaing
- US (lado bom): paleta saturada de marca, warm lighting, vibe moderna-confiante
- Ícones comparativos: X vermelho #E63946 (THEM) vs ✓ verde #10B981 (US)
- Texto: branco ou preto alto-contraste em cada lado

**Tipografia:**
- Headers "THEM" / "US" (ou "CONCORRENTE" / "DOURAVITA"): sans-serif bold caps, top de cada coluna
- Bullets: sans-serif medium, 3-6 itens por lado
- Bullets THEM: começando com ✗ vermelho
- Bullets US: começando com ✓ verde
- Tamanho bullets: 3-4% da altura por item

**Produto:**
- Lado THEM: produto genérico/competitor (SEM marca específica por compliance — "suplemento genérico", "marca líder", "supermercado")
- Lado US: produto REAL da marca, destacado, com label legível

**Iluminação:**
- THEM: key light chapado frontal, sem rim, feel "fluorescent supermarket" 4200K
- US: key light dramático-editorial 45° com rim, golden warm 5400K
- Diferença de lighting amplifica "qualidade vs commodity"

## Layout por Aspect Ratio

**1:1 (ig_explore — split vertical recomendado):**
- Coluna esquerda THEM 50% + Coluna direita US 50%
- Linha divisória central (pode ser vertical sólida ou zigzag dramático)
- Headers topo de cada coluna
- 4-6 bullets em cada coluna
- Produtos em foto pequena abaixo dos bullets

**4:5 (ig_feed, fb_feed — split horizontal recomendado):**
- Topo THEM 40-45%, Base US 45-50%, divisória horizontal
- Ou mantém split vertical se visual permite
- Headline geral no topo (opcional, 5-8% da altura)
- CTA bottom

**9:16 (stories/reels/shorts):**
- Stack vertical: topo THEM, meio divisória, base US
- Headers em respective sections
- CTA em safe zone bottom

**16:9:** NÃO SUPORTADO. Formato comparativo precisa verticalidade/quadrado para apresentar 2 colunas legíveis.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
You are a world-class advertising art director creating a bold, conceptual Us vs Them comparison advertisement for {BRAND_NAME}. This is a direct comparison ad — think Apple's "I'm a Mac, I'm a PC" campaign, Dollar Shave Club's "Gillette vs Us" ads, Liquid Death's "mineral water vs a can of death" posts.

THE CONCEPT: we split the frame in half. On one side, "THEM" — the generic, boring, inferior alternative ({GENERIC_COMPETITOR_DESCRIPTOR}). On the other side, "US" — {BRAND_NAME}. Each side has 4-6 specific punchy bullet points that highlight the difference. Icons reinforce the contrast: red X's on THEM, green checkmarks on US. The viewer gets the argument in 0.5 seconds and can click for more.

COMPOSITION ({ASPECT_RATIO}):
- {SPLIT_DIRECTION}: clear dividing line between THEM (left or top) and US (right or bottom)
  - Divider style: {DIVIDER_STYLE}
- THEM SIDE ({THEM_PANEL_POSITION}):
  - Background: dessaturated {THEM_BG_COLOR} ({THEM_BG_HEX}) — feels clinical, boring, 1990s supermarket
  - Header at top: "{THEM_HEADER}" in bold caps sans-serif, {THEM_TEXT_COLOR}, 6% image height
  - Generic product photo: {THEM_PRODUCT_DESCRIPTOR} — shot with flat fluorescent-feel lighting, washed out, uninspired framing
  - 4-6 bulleted drawbacks: {THEM_BULLETS}
  - Each bullet preceded by a red X icon (#E63946)
- US SIDE ({US_PANEL_POSITION}):
  - Background: saturated warm {US_BG_COLOR} ({US_BG_HEX}) — feels modern, confident, premium
  - Header at top: "{US_HEADER}" in bold caps sans-serif, {US_TEXT_COLOR}, 6% image height
  - Real product photo: {PRODUCT_HERO_VISUAL} shot with editorial lighting, rim light separating from background, crisp and confident
  - 4-6 bulleted strengths: {US_BULLETS}
  - Each bullet preceded by a green checkmark (#10B981)
- Optional headline above the split: "{HEADLINE_OVERALL}" in white or black bold sans-serif, spans full width, 7% image height
- Bottom CTA: "{CTA_TEXT}" in a solid colored pill spanning bottom edge

TYPOGRAPHY RULES:
- Headers "THEM" / "US" (or localized like "CONCORRENTE" / "DOURAVITA"): Helvetica Neue Black / Futura Extra Bold caps
- Bullets: Inter SemiBold or Helvetica Neue Medium, 3-4% image height
- Bullets MAX 6 words each — punchy, specific
- Total typography in frame: max 3 font weights (bold header, medium bullets, bold CTA)

LIGHTING (two setups):
- THEM side: flat frontal fluorescent 4200K, no rim light, shadow-heavy but uninspired, slight green cast (feels like gas station cooler)
- US side: editorial 45-degree key at 5400K with rim light, warm golden undertone, confident and modern
- The lighting difference IS the argument — premium vs commodity communicated without words

HYPERREAL TEXTURES:
- THEM product: deliberately generic, slightly dated packaging, visible plastic cheapness
- US product: full crisp label detail, photographic accuracy on every branding element
- Icons (X and checkmark): rendered crisp and flat — no 3D, no shadow, no gradient — just pure vector-feeling icons

REFERENCE IMAGE 1 (must follow if provided): This is the ACTUAL {BRAND_NAME} product. Reproduce the packaging with photographic accuracy on the US side.

COLOR DISCIPLINE:
- THEM side: dessaturated, cool, muted — max 3 unique colors
- US side: saturated, warm, branded — max 4 unique colors
- Icons: red #E63946 for X, green #10B981 for checkmark — ONLY on icons, not elsewhere
- Product colors: true to packaging on US side, generic-muted on THEM side

ANTI-GENERIC DIRECTIVE:
This should NOT look like a boring product-comparison chart. This should NOT look like a spec-sheet PDF. It should look like a confrontational, confident, funny-serious ad that makes a crisp argument. If THEM side looks too similar in quality to US side, dessaturate and flatten MORE. If the bullets on US are vague ("better quality"), rewrite with SPECIFIC claims ("pureza HPLC > 99%", "R$ XX vs R$ YY").

COMPLIANCE NOTE: THEM must be generic/anonymized (no named competitor brand visible on packaging) to avoid CONAR Art. 32 issues.

Text crisp, legible, correctly spelled in {LANGUAGE}. Every bullet must be factually supportable.

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stacked comparison respecting Meta safe zones:
- Top safe zone (10-15%): overall headline if present
- THEM section (15-45% vertical): header + generic product + 3-4 bullets with red X's, dessaturated
- Divider horizontal line (45-50%)
- US section (50-85% vertical): header + real product + 3-4 bullets with green checkmarks, saturated
- Bottom safe zone (85-92%): CTA pill
- Everything else (typography, lighting, color discipline, anti-generic) identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil DOURAVITA CREATINA label, 300g"` |
| `GENERIC_COMPETITOR_DESCRIPTOR` | sim | — | `"the generic drugstore creatina, the imported bodybuilder bucket, the overpriced fitness-mag brand"` |
| `SPLIT_DIRECTION` | sim | — | `"vertical split (THEM on left, US on right)"` (para 1:1) ou `"horizontal split (THEM on top, US on bottom)"` (para 4:5) |
| `DIVIDER_STYLE` | sim | — | `"clean solid white line 4px thick"` / `"zig-zag tear-line dramatic"` / `"thin dashed grey line"` |
| `THEM_HEADER` | sim | — | `"CONCORRENTE"` / `"A MAIORIA"` / `"ELES"` |
| `THEM_BG_COLOR` | sim | — | `"dessaturated cool grey"` |
| `THEM_BG_HEX` | sim | — | `"#D4D7DB"` |
| `THEM_TEXT_COLOR` | sim | — | `"muted dark grey #4A4E55"` |
| `THEM_PRODUCT_DESCRIPTOR` | sim | — | `"a generic plain white supplement tub with a featureless bland label reading 'CREATINE' in cheap serif font, shot with flat fluorescent lighting, washed-out and forgettable"` |
| `THEM_PANEL_POSITION` | sim | — | `"left panel (50% width)"` ou `"top panel (50% height)"` |
| `THEM_BULLETS` | sim | — | lista de 4-6 contras, cada um max 6 palavras, ex: `"• Pureza duvidosa, sem HPLC\n• R$ 159 importada ou R$ 99 nacional genérica\n• Rótulo sem rastreabilidade\n• Vendida em mil lugares sem lote\n• Sabor químico / dissolução ruim"` |
| `US_HEADER` | sim | — | `"DOURAVITA"` |
| `US_BG_COLOR` | sim | — | `"saturated warm gold"` |
| `US_BG_HEX` | sim | — | `"#D4A017"` |
| `US_TEXT_COLOR` | sim | — | `"pure white #FFFFFF"` ou `"solid black #0A0A0A"` |
| `US_PANEL_POSITION` | sim | — | `"right panel (50% width)"` ou `"bottom panel (50% height)"` |
| `US_BULLETS` | sim | — | lista de 4-6 prós, cada um max 6 palavras, ex: `"• Pureza HPLC > 99% testada\n• R$ 89 direto do fabricante\n• Lote rastreável no site\n• 300g rende 100 doses\n• Dissolve limpo no copo"` |
| `HEADLINE_OVERALL` | não | — | `"CHEGA DE PAGAR PLACEBO."` |
| `CTA_TEXT` | sim | — | `"COMPARAR AGORA →"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (argumento direto):**
```
R$ 89 vs R$ 159.
Pureza HPLC vs "conforme rótulo".
100 doses rastreáveis vs pote que tu não sabe de onde veio.

Creatina Douravita 300g — a mesma molécula, metade do preço, o dobro da transparência.

Comparar no site.
```

**Primary Text — Variação B (conversational):**
```
Todo mundo compra aquela creatina branca da farmácia e acha que tá tomando suplemento de verdade. 🤷

Só que metade não passa em teste de pureza (HPLC).
A nossa passa. E custa R$ 70 a menos.

Douravita 300g — R$ 89, lote rastreável, 100 doses.
```

**Primary Text — Variação C (BOFU direto):**
```
Você tá pagando importado e não precisa.
Você tá pagando genérico e não deveria.

Douravita Creatina 300g: feita no Brasil, pureza testada, R$ 89 direto do fabricante.
Link no perfil.
```

**Título do anúncio (headline):**
- A: `Chega de pagar placebo`
- B: `O que você paga vs o que você recebe`
- C: `Douravita vs o resto`

## Variações A/B do Formato

1. **V1 — 3 Colunas (THEM/THEM/US):** 2 alternativas ruins vs 1 boa — "Importado R$ 159 / Genérico sem teste R$ 99 / Douravita HPLC R$ 89". Contexto de commodity.
2. **V2 — Tabela Comparativa:** estilo spreadsheet com 6-8 critérios em linhas e 2 colunas — mais data-driven, menos emocional.
3. **V3 — Inversão Dramática:** começa com "CONCORRENTE: TEM" lista longa de positivos falsos, depois "DOURAVITA: TEM DE VERDADE" — reveal do marketing concorrente mentiroso.
4. **V4 — Cronograma "Você Agora vs Você com Nós":** split temporal (rotina atual chata vs rotina com produto melhorada) — mix com G08 Before/After.
5. **V5 — Price Equivalence:** "Por R$ 159, você pode ter: 1x do concorrente OU 1.8x da Douravita (mesmo período)" — foco em custo-benefício matemático.
6. **V6 — Ícones-Only Comparativo:** menos texto, mais ícones (estrelas, selos, checkmarks) — bom para mercado visual-heavy.

## Compliance (BR)

- **CONAR Art. 32 (Publicidade Comparativa):** ad pode citar categoria ("concorrente", "maioria das marcas") mas NÃO pode nomear marca específica sem autorização. Evitar logos/nomes de concorrentes. Descritor "genérico" ou "a maioria" é OK.
- **Claims comparativos:** toda afirmação ("HPLC > 99%", "R$ 70 mais barato") precisa ter base documentada. Estar pronto pra defender em procedimento CONAR.
- **Saúde/Suplementos (ANVISA):** não afirmar que concorrente "faz mal" ou "tem impurezas tóxicas" — só comparar atributos próprios ("nós temos HPLC testado").
- **Meta Ads:** formato comparativo é bem performado MAS ads que denigram concorrente podem ser reprovados. Focar em "nossos diferenciais" vs "ataque a concorrente".
- **Douravita 55+:** tom comparativo precisa ser CONFIANTE, não agressivo. Público 55+ valoriza argumento educado + dados claros, rejeita "trash talk" juvenil.

## Export Specs

- Formato: PNG (texto crítico) ou JPG 92%
- Color space: sRGB
- Peso máx: 1.2 MB
- DPI: 72
- Nome do arquivo: `G12-{produto-slug}-{comparison-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Ícones (X vermelho / check verde) refinados em Figma — Nano Banana às vezes faz chapado demais
- Logo de marca em US side (rodapé)
- Divisória central retificada (pode sair irregular)
- Disclaimer "Comparativo baseado em laudos laboratoriais de [data]" para compliance
- URL / link na bottom
- Selo ANVISA em US side

## Erros Comuns

1. **Nomear concorrente específico:** processo CONAR + risco legal. Sempre descritor genérico.
2. **THEM e US com qualidade visual igual:** se os dois lados parecem produtos "iguais", a comparação não comunica diferença. THEM PRECISA parecer pior (lighting, cor, packaging) SEM ser caricato.
3. **Bullets vagos:** "melhor qualidade" vs "qualidade inferior" é placeholder. Toda bullet precisa ser ESPECÍFICA ("HPLC > 99%", "R$ 89 vs R$ 159", "lote rastreável vs sem lote").
4. **Muitos bullets:** 4-6 é o sweet spot. 8+ vira ilegível em thumbnail. 2-3 parece sem argumento.
5. **THEM exagerado/caricato:** se THEM parece comicamente ruim, o viewer duvida da honestidade do ad. Credibilidade > drama.
6. **Tom agressivo demais:** "O OUTRO É LIXO" aliena. Preferir "O outro não tem isso. Nós temos." (factual).
7. **Sem CTA claro:** comparação sem "próximo passo" = viewer impressionado mas sem ação. CTA forte e específico é obrigatório.
