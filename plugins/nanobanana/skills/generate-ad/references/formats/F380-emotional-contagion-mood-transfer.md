---
id: F380
template_version: 2.0
name: Emotional Contagion / Mood Transfer
category: Lifestyle
subcategory: Brand & Mood
industry: multi
ad_type: static
angles: [emocao, contagio-emocional, brand-awareness, conexao]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, engajamento, conexao-emocional, social-proof]
avoid_for: [premium-luxo, b2b-enterprise, cold-hard-sell]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,               name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,            name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,        name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,            name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,               name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,            name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,        name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network",  aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_feed_square,   name: "Taboola Square",         aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: yt_masthead,           reason: "Formato portrait-first — corta narrativa facial" }
    - { id: gdn_leaderboard,       reason: "728x90 — rosto humano perde legibilidade emocional" }
    - { id: gdn_mobile_banner,     reason: "320x50 — emoção exige resolução de rosto" }
    - { id: gdn_large_mobile,      reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,       reason: "Thumbnail pequeno mata microexpressão" }
---

# Emotional Contagion / Mood Transfer

Anúncio estático que captura uma emoção humana intensa (alegria, surpresa, alívio, ternura) em primeiro plano e associa essa emoção à marca. A ideia é que o espectador "pegue" o sentimento antes de ler qualquer copy — transferência de humor via neurônios-espelho.

## Psicologia

- **Contágio emocional:** rostos humanos expressando emoção genuína ativam neurônios-espelho; o viewer sente o mesmo humor antes da análise racional.
- **Associação de marca (halo affect):** a emoção positiva transfere-se ao produto/logo colocado no mesmo frame, aumentando preferência sem argumento lógico.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente quente suave (#FFE5B4 → #FFB88C) ou cena real desfocada
- Pele: tons naturais preservados (sem filtro pesado)
- Acento: dourado #E8B923 ou amarelo sol #FFD447
- Logo/marca: branco #FFFFFF ou preto #1A1A1A (nunca cor saturada — concorre com o rosto)
- Texto: #1A1A2E sobre áreas claras

**Tipografia:**
- Headline: Serif editorial leve (Playfair Display, Canela) — contrasta com foto e sugere "história"
- Body/CTA: Inter Regular
- Tamanho headline: 44-56pt (respira, não compete com rosto)

**Iluminação do sujeito:** luz natural dourada (golden hour) ou soft box frontal-45°, soft shadows (blur 40px, opacidade 20%). Catchlight nos olhos obrigatório — é o que vende a emoção. Pele com textura preservada, nada de skin smoothing.

**Fundo:** bokeh suave f/1.8-2.8, sem elementos competindo com o rosto. 3-5% film grain adicionado para calor fotográfico.

**Saturação:** média-baixa — emoção vende quando parece real, não publicitário.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Rosto humano ocupando 50-60% do frame, lado esquerdo-centro, expressão genuína (riso natural, olhos fechados de emoção, lágrima de alegria)
2. Headline curto à direita-centro ou canto inferior (max 6 palavras): evoca a emoção, não descreve
3. Logo discreto bottom-right (5-8% da largura)
4. Produto, se presente, sutil no canto — NÃO compete com rosto
5. Negative space preservado — respiro visual é parte da mensagem

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: topo 250px, base 250px
- 15-75%: rosto + emoção ocupam dominantemente
- 75-88%: headline curto + logo
- 88-100%: CTA textual discreto (fora da safe, ok cortar)

**16:9:** NÃO SUPORTADO. Wide corta a intimidade do rosto. Para placements horizontais use F381 (In-group / Tribal Identity) ou peça horizontal dedicada.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an emotionally authentic lifestyle ad in {ASPECT_RATIO} aspect ratio showcasing {EMOTION_TYPE} for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Main subject: photorealistic portrait of {SUBJECT_DESCRIPTION} occupying 55% of frame on left-center, expressing {EMOTION_TYPE} authentically (micro-smile with crinkled eyes, genuine laugh mid-motion, soft tearful relief, quiet contentment), natural skin texture preserved with visible pores, catchlight in eyes mandatory
- Background: warm golden-hour lighting with bokeh at f/2.0, soft gradient from #FFE5B4 to #FFB88C, 4% film grain overlay for photographic warmth
- Right-center or bottom-right: headline "{HEADLINE}" in elegant serif (Playfair Display style), dark color #1A1A2E, max 2 lines, generous negative space around it
- Bottom-right corner: subtle brand mark "{BRAND_NAME}" in clean sans-serif, 6% of width, solid flat color
- Optional product cue: {PRODUCT_HERO_VISUAL} placed small in lower frame, never competing with the face

STYLE:
- Documentary editorial photography, Annie Leibovitz reference, zero retouching aesthetic
- Natural soft light, golden-hour warm bias, subtle Kodak Portra 400 color palette
- Emotion is the hero — composition breathes, text is quiet support
- All text elements use solid flat colors with correct spelling mandatory
- Avoid stocky/AI-plastic faces, skin must have human texture
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Human face with emotion
2. Catchlight in eyes
3. Headline
4. Brand mark
5. Product cue (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-75% of frame: vertical portrait of {SUBJECT_DESCRIPTION} in {EMOTION_TYPE}, face fills the upper-middle dominantly
- 75-85%: serif headline "{HEADLINE}" centered, max 6 words
- 85-92%: brand mark centered small
- Background bokeh extends full vertical
Everything else (lighting, palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Multivitamínico Douravita"` |
| `PRODUCT_HERO_VISUAL` | não | — | `"amber glass jar, minimal label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` / `"warm"` |
| `SUBJECT_DESCRIPTION` | sim | — | `"Brazilian woman 58, short gray hair, warm smile, linen shirt"` |
| `EMOTION_TYPE` | sim | — | `"quiet joy"` / `"relieved laughter"` / `"tender contentment"` |
| `HEADLINE` | sim | — | `"Voltei a dormir."` |
| `BRAND_NAME` | sim | `"Douravita"` | `"Douravita"` |
| `TONE` | sim | `"warm"` | `"warm"` / `"intimate"` / `"uplifting"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#0F766E"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (emocional pura):**
```
Tem dia que a gente só precisa acordar bem.

E quando acontece, a gente lembra de como é bom ter energia para as pequenas coisas.

Multivitamínico Douravita — formulado para quem já viveu o bastante pra valorizar cada manhã.
```

**Primary Text — Variação B (testemunho implícito):**
```
Marta tem 62 anos. Há 3 meses voltou a acordar antes do despertador.

Não é milagre. É o corpo recebendo o que faltava.

Multivitamínico Douravita.
```

**Primary Text — Variação C (intimista):**
```
A gente não precisa de muito.

Um bom café. Um bom dia. E energia pra aproveitar.

Douravita.
```

**Título do anúncio (headline):**
- A: `Voltei a dormir bem`
- B: `Energia de manhã, de novo`
- C: `Douravita — pra viver mais leve`

## Variações A/B do Formato

1. **V1 — Luz fria cinematográfica:** substitua golden hour por luz azul-fria (#B8CFE5) de janela, estética Wong Kar-wai. Funciona para emoções introspectivas (alívio, saudade).
2. **V2 — Duas pessoas no frame:** inclua segunda figura (neto, parceiro) capturando emoção compartilhada. Dobra o impacto de neurônios-espelho mas exige mais direção de casting.
3. **V3 — Mãos em close-up:** substitua rosto por mãos idosas segurando o produto com luz lateral suave. Menos viral, mais premium editorial.

## Compliance (BR)

- **CDC Art. 37:** emoção não pode induzir expectativa irreal de resultado. Headline não pode prometer cura/milagre implícito.
- **Meta Ads:** rostos de pessoas reais exigem release de imagem. Se usar IA generativa, garantir que não imita pessoa pública.
- **ANVISA (suplementos):** evitar palavras como "cura", "trata", "rejuvenesce" mesmo em tom emocional.

## Export Specs

- Formato: JPG 90% (preferido para fotografia) ou PNG
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F380-{produto-slug}-{variante}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo pequeno final (modelo tende a distorcer logos conhecidos)
- URL / short link
- Selos regulatórios (ANVISA)
- Termos legais em fonte pequena
- QR code
- Botão CTA com seta (modelo gera setas tortas)

## Erros Comuns

1. **Rosto "stocky"/genérico:** face sem textura, sorriso AI-plastic. Use referência de fotógrafo editorial (Leibovitz, Lindbergh) no prompt.
2. **Texto competindo com a emoção:** headline grande demais rouba atenção do rosto. Regra: se cobrir os olhos, está grande.
3. **Produto no centro:** se produto aparece do mesmo tamanho que o rosto, vira "product shot" e perde contágio emocional. Produto é coadjuvante.
