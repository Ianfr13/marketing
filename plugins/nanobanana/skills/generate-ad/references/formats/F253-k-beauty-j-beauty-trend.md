---
id: F253
template_version: 2.0
name: K-Beauty / J-Beauty Trend
category: E-Commerce & DTC
subcategory: Beauty & Wellness — Asian Trend
industry: health
ad_type: static
angles: [trend-global, ritual-multi-step, glass-skin, wellness-estetico]
funnel_stages: [tofu, mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, trend-riding, audiencia-feminina-jovem-madura, viral-potential]
avoid_for: [audiencia-exclusivamente-masculina-tradicional, b2b-enterprise]
event_tags: [k-beauty-week, glass-skin-trend, skin-cycling, asian-beauty]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: step-grid-or-portrait }
  "4:5":  { pixels: "1080x1350", layout: step-grid-or-portrait, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical-routine }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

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
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Wide 16:9 — step grid vertical não traduz" }
    - { id: yt_masthead,            reason: "Wide — composição vertical de ritual quebra" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível mostrar multi-step" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: gdn_leaderboard,        reason: "728x90 — idem" }
    - { id: fb_right_column,        reason: "Low-res — perde detalhe de produto pequeno" }
---

# K-Beauty / J-Beauty Trend

Anúncio estático que usa códigos visuais de beleza coreana/japonesa: paleta pastel com neutros quentes, rotina multi-step, tipografia hangul/katakana decorativa, glass skin iridescente. Posiciona o produto dentro do maior movimento global de skincare. Usar para audiência feminina 35-65 interessada em trends, abrir categoria nova e atrair mídia orgânica.

## Psicologia

- **Social proof global:** vincular a K-beauty/J-beauty ativa associação com rigor e inovação coreana/japonesa, dando halo de qualidade independente da marca local.
- **Ritualização:** multi-step (4-7 passos) transforma o produto de "compra" em "rotina" — aumenta LTV via uso diário disciplinado.

## Visual DNA

**Paleta (uso exato):**
- Fundo: pastel quente — rosa poeira (#F5D6D0), pêssego leitoso (#F7E4D3), verde-chá matcha (#C9D9B8), lavanda leitosa (#E8DFF0)
- Acento: prata cromada (#C8CDD4) ou dourado champagne (#E6D9B8)
- Texto: off-black quente (#2A2422)
- Produto: paletas suaves coreanas (azuis bebê, rosas pálidos, transparências)

**Tipografia:**
- Headline pt-br: sans-serif suave (Noto Sans, Spectral) Light ou Medium
- Tag decorativa em hangul/katakana: Noto Sans KR ou Noto Sans JP Regular (apenas decorativo, sem tradução necessária no frame — pode virar "케이뷰티" ou "スキンケア")
- Números de passos: serif fininho (Cormorant Garamond) Regular em cor pastel

**Iluminação:** soft-light frontal + rim-light sutil (reflexo pastel) que cria glow "glass skin" iridescente nos produtos. Shadow muito suave: 90° direto abaixo, blur 60px, opacidade 12%.

**Fundo:** pastel sólido com leve gradient hemisférico (5% darker nos cantos) + grão finíssimo 2% para textura leitosa.

**Saturação:** média-baixa pastel, tons leitosos. NUNCA saturação alta — o efeito é "milky dream".

## Layout por Aspect Ratio

**1:1 / 4:5 (step-grid ou portrait — ig_feed, fb_feed, ig_explore):**
Opção A (step-grid):
1. Top: headline serif light ("ROTINA GLASS SKIN" ou "5 PASSOS K-BEAUTY")
2. Caractere hangul/katakana decorativo grande em acento pastel atrás do grid
3. Grid 3x2 ou 2x3 de mini-produtos numerados em ordem, cada um com mini-label do passo
4. Base: nome da linha + CTA fino "Ver rotina completa"

Opção B (portrait close-up):
1. Retrato tight de rosto oriental ou brasileiro com glass skin visível (pele hidratada brilhante, poros limpos)
2. Nome da rotina em serif sobreposto ao topo
3. 1-2 produtos em primeiro plano desfocados artisticamente (dreamy bokeh)
4. Tag hangul/katakana decorativa

**9:16 (vertical-routine — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: headline serif light
- 10-60%: stack vertical de 4-5 produtos enfileirados, cada um com número de passo em serif ("01 · Óleo de Limpeza", "02 · Espuma", etc.)
- 60-80%: close-up de glass skin ao lado ou abaixo
- 80-92%: nome da linha
- 92-100%: CTA fino

**16:9:** NÃO SUPORTADO. Ritual multi-step precisa de verticalidade. Para wide, usar F137 com variação.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a K-Beauty / J-Beauty trend ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION ({LAYOUT_MODE}):
- Background: pastel {BACKGROUND_COLOR} solid color with very subtle radial gradient (5% darker at corners), fine milky grain 2%
- Decorative asian typography: large {DECORATIVE_CHARACTERS} character (hangul "케이뷰티" for Korean trend, or katakana "スキンケア" for Japanese) behind main elements in a slightly darker pastel tone, 25% opacity, as graphic texture
- {LAYOUT_MODE_DESCRIPTION}:
  • if step-grid: 2x3 grid of {NUMBER_OF_STEPS} product photographs, each numbered with thin serif numeral "01", "02", etc., and small label "{STEP_LABEL}" underneath, all arranged cleanly
  • if portrait close-up: photorealistic closeup of {PORTRAIT_SUBJECT} showing glass skin effect (hydrated luminous complexion, visible iridescent highlight on cheekbones and forehead, no heavy makeup, natural poreless look), with 1 product softly blurred in foreground bokeh
- Top area: serif light headline "{HEADLINE}" in 2 lines (Cormorant Garamond or Spectral Light style), color warm off-black #2A2422
- Bottom area: line name "{LINE_NAME}" in small serif italic, optional thin-line CTA "{CTA_TEXT}"
- Photography of products: soft frontal key light with pastel rim-light creating glass skin glow, soft shadow 90 degrees below at 12% opacity

STYLE:
- Dreamy milky pastel aesthetic, K-beauty / J-beauty editorial codes
- Glass skin iridescence on both product packaging and skin
- No saturated colors, no neon, no pop pink — keep it dusty milky pastel
- All typography light weights, plenty of negative space
- Decorative asian characters purely aesthetic, not primary text
- All main text in {LANGUAGE} with correct spelling mandatory
- Feels like COSRX / Laneige / Tatcha editorial campaign
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Main composition (products grid OR portrait)
2. Serif headline
3. Decorative asian character
4. Line name
5. Step labels
6. CTA

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical routine layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10%): serif light headline "{HEADLINE}"
- Middle (10-60%): {NUMBER_OF_STEPS} products stacked vertically, each with serif numeral "01", "02" etc. to the left and step label to the right
- Lower-middle (60-80%): small glass-skin closeup centered, softly lit
- Lower (80-92%): line name "{LINE_NAME}" in serif italic
- Bottom (92-100%): thin line CTA "{CTA_TEXT}"

Everything else (pastel palette, milky grain, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Linha Glass Skin Douravita"` |
| `LAYOUT_MODE` | sim | — | `"step-grid"` / `"portrait close-up"` |
| `LAYOUT_MODE_DESCRIPTION` | sim | — | descritivo por modo |
| `NUMBER_OF_STEPS` | sim | `"5"` | `"3"` / `"4"` / `"5"` / `"7"` |
| `STEP_LABEL` | sim | — | `"Óleo de Limpeza"` / `"Essence"` / `"Serum"` / `"Creme"` / `"FPS"` |
| `PORTRAIT_SUBJECT` | depende | — | `"Brazilian woman age 55, natural silver-threaded hair, luminous hydrated skin, minimal makeup"` |
| `HEADLINE` | sim | — | `"Rotina Glass Skin\n55+"` |
| `LINE_NAME` | sim | — | `"Linha Glass Skin Douravita"` |
| `DECORATIVE_CHARACTERS` | sim | — | `"hangul characters for 케이뷰티 (K-beauty)"` / `"katakana for スキンケア (skincare)"` |
| `BACKGROUND_COLOR` | sim | `"#F5D6D0"` | `"#F5D6D0"` / `"#F7E4D3"` / `"#C9D9B8"` / `"#E8DFF0"` |
| `PRODUCT_CATEGORY` | sim | — | `"beauty-skincare"` / `"wellness-supplement"` |
| `PRODUCT_STYLE` | sim | `"milky-pastel"` | `"milky-pastel"` / `"dreamy-soft"` |
| `TONE` | sim | `"soft-ritual"` | `"soft-ritual"` / `"dreamy-wellness"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"Ver rotina completa"` | `"Descobrir a linha"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (ritual aspiracional):**
```
A pele coreana não é milagre — é rotina. 5 passos, todos os dias, 30 minutos por semana.

Douravita adaptou o protocolo Glass Skin para mulheres 55+: hidratação profunda, barreira da pele fortalecida, brilho natural.

Colágeno · Vitamina C · Hialurônico · Ceramidas · FPS.
É nessa ordem.
```

**Primary Text — Variação B (trend awareness):**
```
Glass skin não é tendência passageira — é o efeito de uma pele bem hidratada e com barreira intacta.

Cinco produtos, cinco passos, trinta dias. É o que a cultura coreana chama de 케이뷰티 (K-beauty) — a gente chama de cuidado diário feito pra durar.
```

**Primary Text — Variação C (ponte etaria):**
```
Em Seul, mulheres 60+ têm pele que parece 40.
Não é genética — é disciplina de 5 passos, cada um com um ativo certo.

Douravita traduziu isso pra você. Sem 40 mil reais em clínica, sem 8 produtos importados.
```

**Título do anúncio (headline):**
- A: `5 passos, pele de vidro aos 55`
- B: `A rotina coreana adaptada`
- C: `Glass Skin em 30 min/semana`

## Variações A/B do Formato

1. **V1 — Triptico Split em 3 Pastéis:** canvas dividido em 3 bandas verticais com 3 cores pastel diferentes (rosa, verde-chá, lavanda), um produto/categoria por banda. Muito instagrammable.
2. **V2 — Minimalist White:** remova decorative hangul, fundo branco puro, produtos em fileira única com reflexo iridescente no chão. Versão "J-beauty quiet" mais sofisticada.
3. **V3 — Portrait Heavy:** 70% do canvas é o retrato em glass skin extreme closeup, produto pequeno no canto. Emotivo, alta conversão em Stories.

## Compliance (BR)

- **CDC:** se a rotina tem 5 produtos, os 5 precisam estar disponíveis à venda em conjunto ou separadamente (declarar se são vendidos juntos como kit ou individualmente).
- **Meta Ads:** uso de hangul/katakana decorativo é permitido; evitar sugerir "produto coreano" se não for — manter posicionamento "inspirado na rotina coreana".
- **Produto saúde (Douravita — ANVISA):** cosméticos e suplementos têm claims diferentes. "Glass skin" é claim estético, ok. Evitar "igual ao coreano" por risco de indução a erro de origem.
- **Propriedade intelectual:** não usar marcas coreanas reais (Laneige, Sulwhasoo) como referência comparativa sem permissão.

## Export Specs

- Formato: PNG (preservar grão milky) ou JPG 95% (<1MB)
- Color space: sRGB (Display P3 recomendado para Reels)
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F253-{linha-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em wordmark fino (rodapé)
- URL / handle
- Selo "Vegan" / "Cruelty-free" quando aplicável
- QR code
- Microcopy de segurança ("Ativos dermatologicamente testados")
- Ícones pequenos ao lado de cada passo (gota, sol, estrela)
- Registro ANVISA

## Erros Comuns

1. **Saturação pop ao invés de pastel leitoso:** destrói a estética K/J. Tons pastéis SUAVES, nada de rosa chiclete ou verde limão.
2. **Muito texto em caracteres asiáticos:** se usar hangul como texto principal traduzido, audiência brasileira não entende e perde mensagem. Hangul/katakana é decorativo, SEMPRE.
3. **Rotina com 10+ passos:** overwhelming, trava conversão. Mantenha 4-7 passos. "Simpler is selling" mesmo em K-beauty atual ("skip-care trend").
