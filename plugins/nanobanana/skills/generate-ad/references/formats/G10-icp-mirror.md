---
id: G10
template_version: 2.0
name: ICP Mirror
category: DTC Creative
subcategory: Connection-Based
industry: multi
ad_type: dtc-creative
angles: [connection-identity, this-is-for-me, demographic-specific, scroll-stop]
funnel_stages: [tofu, mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 4
text_heavy: false
generation_steps: 1
best_for: [audience-specific-targeting, connection-driver, niche-icp, ig_feed, fb_feed]
avoid_for: [mass-market-awareness, price-driven, generic-positioning]
event_tags: [persona-specific-launch, retargeting-by-segment, community-push]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: centered, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: vertical, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical-full-body }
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
    - { id: yt_masthead,            reason: "16:9 — ICP mirror precisa intimidade vertical/quadrada" }
    - { id: gdn_leaderboard,        reason: "728x90 — persona + contexto não cabe em banner" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível renderizar persona reconhecível" }
    - { id: taboola_feed_thumbnail, reason: "Native — specificidade de persona pode ser misclassified" }
    - { id: fb_right_column,        reason: "Low-res — nuance de demographic perde" }
---

# ICP Mirror

Mostra EXATAMENTE a pessoa que o ICP se vê — na idade específica, no contexto de rotina específico, com o problema específico — usando o produto no mundo dela. É a fórmula OLLY "mãe de criança pequena aos 35" ou Liquid Death "cara de metal de 28 que odeia corporate". Ainda com art direction (commitment de cor, lighting intencional) — NÃO é stock photo lifestyle. É "espelho editorial": o ICP se reconhece na 1ª olhada, pensa "essa pessoa é eu" e clica.

## Psicologia

- **Self-referential encoding:** informações que o cérebro categoriza como "sobre mim" são processadas 3-4x mais profundamente. Ver ICP exato = ativação do self-schema = memorabilidade alta.
- **Belonging cue:** ad que mostra alguém "como eu" sinaliza "essa marca é pra gente como nós" → reduz resistência a claim + aumenta confiança.
- **Specificity paradox:** quanto MAIS específico o ICP retratado, mais AMPLO o público que se identifica. "Mãe brasileira 35-45 de 2 filhos em escola particular" ressoa MAIS que "mulher adulta" porque qualquer mãe vê "alguém como eu".

## Visual DNA

**Paleta:**
- UMA cor dominante ainda exigida (aspiracional/brand) — mas aplicada em 60-70% do frame (não 95% como em G01)
- Contextos reais são PERMITIDOS (cozinha real, escritório real, academia real) MAS a paleta geral tem que respeitar a marca
- Produto em cores reais
- Texto em alto contraste

**Tipografia:**
- Headline: sans-serif medium (Futura Medium, Inter Medium, Söhne Buch) — tom de "alguém conversando com você"
- Tamanho: 6-8% da altura
- Cor: branco #FFFFFF ou preto #0A0A0A
- Posição: top-center ou bottom-center
- Tom: identitário ("Pra você que..."), não vendedor

**Iluminação:**
- Natural-feeling mas art-directed: luz de janela + reflector, golden hour se outdoor
- Não flash studio chapado — precisa parecer "um momento real da vida dessa pessoa"
- Color temp 5200-5500K

**Modelo (CRÍTICO):**
- Corresponde EXATAMENTE ao ICP demográfico — idade, etnia, status socioeconômico aparente, estilo de vida
- Roupas autênticas do ICP (não "figurino produtor" — roupa real que ICP usa)
- Expressão autêntica: fazendo a atividade normal da rotina (cozinhando, trabalhando, caminhando, cuidando de neto) — NÃO olhando para câmera
- Produto integrado na cena naturalmente (sobre a mesa, nas mãos durante rotina, na bancada da cozinha)

**Set / contexto:**
- Ambiente real da vida do ICP (cozinha brasileira classe média, escritório home-office, academia popular, calçada de bairro, jardim quintal) — não cenário aspiracional inalcançável
- Propriedades autênticas: WhatsApp na tela, café brasileiro, objetos do cotidiano brasileiro

## Layout por Aspect Ratio

**1:1 / 4:5 (ig_feed, fb_feed — recomendado):**
1. Modelo em atividade ocupando 60-70% do frame, contexto em 30-40%
2. Produto visível em posição natural (sobre mesa, nas mãos)
3. Headline top-center ou bottom-center (3-6 palavras)
4. CTA bottom discreto

**9:16 (stories/reels/shorts):**
- Modelo em corpo inteiro ou 3/4, vertical dominante
- Contexto acima/abaixo
- Headline top safe zone, CTA bottom safe zone

**16:9:** NÃO SUPORTADO. ICP mirror precisa close-medium shot vertical/quadrado para intimidade.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
You are a world-class advertising art director and commercial photographer creating a bold, conceptual ICP Mirror advertisement for {BRAND_NAME}. This is an editorial lifestyle shoot that shows the EXACT target customer living her/his real life — not a stock photo, not a generic aspirational scene. Think OLLY's "mom at the kitchen counter", Liquid Death's "metalhead on a job site", Athletic Greens' "founder on a morning walk".

THE CONCEPT: we are mirroring the {BRAND_NAME} ICP back at themselves. The person in the frame is {ICP_DESCRIPTION_DETAILED}. They are in {CONTEXT_SCENE} doing {ACTIVITY}. The product is present naturally in the scene — not being "presented", just existing there as part of this person's real life. Someone from the ICP will see this ad and think "wait, that's me".

COMPOSITION ({ASPECT_RATIO}):
- Scene setup: {SCENE_SETUP} — realistic, specific to the ICP's actual life, NOT an aspirational fantasy version
- Model (primary subject, 60-70% of frame): {MODEL_DESCRIPTION}
  - Wardrobe: {MODEL_WARDROBE} — authentic clothing the ICP actually wears, not "styled" outfit
  - Pose: {MODEL_ACTIVITY_POSE} — doing the activity naturally, NOT looking at camera, NOT posing
  - Expression: {MODEL_EXPRESSION} — real emotion tied to the activity
- Product: {PRODUCT_HERO_VISUAL}, placed {PRODUCT_PLACEMENT_IN_SCENE} with full label visibility, true packaging colors
- Context props (authentic to ICP's life): {CONTEXT_PROPS}
- Dominant color palette: {DOMINANT_COLOR_PALETTE} — brand colors still dominate 60-70% of the tonal range of the frame, but realistic environment allows for accent colors
- Headline at {HEADLINE_POSITION}: "{HEADLINE}" in {HEADLINE_FONT}, {HEADLINE_COLOR}, 6-7% image height, tracking tight
- Small CTA at bottom 5-8%: "{CTA_TEXT}"

LIGHTING:
- Natural environmental light (window, open sky, practical indoor) at {LIGHT_TIME_OF_DAY}
- Color temp: {COLOR_TEMP}K
- Soft fill via reflector OR practical bounce — not flat, not dramatic noir
- Should feel like "this was captured as a real moment" not "this was lit by a 5-person crew"

MODEL CASTING RIGOR (this is the crux of the format):
- Age: {ICP_AGE_RANGE} — MUST match, no "styled younger" actors pretending
- Ethnicity/appearance: {ICP_ETHNICITY_NOTE}
- Authenticity markers: {AUTHENTICITY_MARKERS} (e.g., real aging skin texture, realistic body shape for age, weathered hands if outdoor worker, manicured nails if corporate)
- NO model-catalog face. Natural, imperfect, specific.

HYPERREAL TEXTURES:
- Real clothing weaves and wear patterns
- Authentic skin with pores, lines, age-appropriate texture — no airbrushing to plastic
- Real environment textures: kitchen counter wear, authentic floor, real walls with realistic finish
- Product label sharp and legible
- Natural light creates realistic small shadows and highlights

REFERENCE IMAGE 1 (must follow if provided): This is the ACTUAL product. Reproduce the packaging with photographic accuracy as it sits naturally in the scene.

COLOR DISCIPLINE:
- Brand color family covers ~60-70% of the frame through environment choices (wall color, furniture, props)
- Model's wardrobe allowed to be realistic (may include 1 secondary color aligned with persona's style)
- Product in true packaging colors
- Avoid jarring color intrusions that clash with brand family

ANTI-GENERIC DIRECTIVE:
This should NOT look like a stock photo of "happy person with supplement". This should NOT look like a commercial shot with a model pretending to be a "mom" or "retiree". It should look like a candid documentary moment of a REAL person from the ICP doing their real thing. If the model is posed looking at camera presenting the product, redirect them to DO the activity. If the environment looks like an Instagram-perfect photo studio, add realistic imperfection.

Text crisp, legible, correctly spelled in {LANGUAGE}.

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical full-body or 3/4 body shot respecting Meta safe zones:
- Model in vertical-dominant 25-80% of frame, doing the activity in context
- Context extends above/below within safe zones
- Headline in top safe zone (15-22%)
- Product visible at torso or hip level
- CTA in bottom safe zone (85-92%)
- Everything else (lighting, casting, authenticity, anti-generic) identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil DOURAVITA CREATINA label, 300g"` |
| `ICP_DESCRIPTION_DETAILED` | sim | — | `"a Brazilian man in his early 60s, former engineer now retired, lives in a middle-class suburban neighborhood in the Brazilian interior, takes his granddaughter to school on Mondays and Fridays, uses WhatsApp heavily, values practical products with good value"` |
| `ICP_AGE_RANGE` | sim | — | `"58-65 years old"` |
| `ICP_ETHNICITY_NOTE` | sim | — | `"Brazilian, diverse representation welcomed — Afro-Brazilian, Euro-Brazilian, or mixed; natural silver or salt-and-pepper hair (no dye)"` |
| `CONTEXT_SCENE` | sim | — | `"his home kitchen on a weekday morning"` |
| `ACTIVITY` | sim | — | `"preparing his morning coffee and breakfast"` |
| `SCENE_SETUP` | sim | — | `"a typical middle-class Brazilian apartment kitchen — modest tiles, realistic countertop with small wear marks, a window showing a Brazilian neighborhood, sunlight pouring in, a coffee machine, a banana peel on the counter, newspaper from today"` |
| `MODEL_DESCRIPTION` | sim | — | `"a 62-year-old Brazilian man, silver salt-and-pepper hair slightly tousled, reading glasses pushed up on forehead, warm natural skin with visible age lines, casually confident"` |
| `MODEL_WARDROBE` | sim | — | `"a simple cotton henley shirt in heather grey, well-worn blue jeans (not faded-fancy, just real-wear), black reading glasses on a cord around his neck, no shoes (house setting), a simple wedding ring"` |
| `MODEL_ACTIVITY_POSE` | sim | — | `"leaning one hand on the kitchen counter, the other hand scooping creatina into a glass of water beside a steaming coffee mug, looking down at what he's doing (not at camera), soft natural movement"` |
| `MODEL_EXPRESSION` | sim | — | `"calm focus, slight soft smile at the corner of his mouth — the satisfaction of a morning routine he knows works"` |
| `PRODUCT_PLACEMENT_IN_SCENE` | sim | — | `"on the kitchen counter in the right-middle of the frame, open, with a chrome scoop resting partially inside, a glass of water next to it half-filled with creatina stirring"` |
| `CONTEXT_PROPS` | sim | — | `"steaming coffee mug with the {BRAND} or generic Brazilian ceramic style, folded newspaper, banana, a small vase of flowers (neutral tone), visible window with neighborhood view behind"` |
| `DOMINANT_COLOR_PALETTE` | sim | — | `"warm neutrals — cream walls, wood tones, soft gold from window light, cream/brown/gold covers 60-70% of frame"` |
| `HEADLINE` | sim | — | `"A ROTINA QUE FUNCIONA."` (max 6 palavras) |
| `HEADLINE_POSITION` | sim | — | `"top-center, 10% from top"` / `"bottom-center above CTA"` |
| `HEADLINE_FONT` | sim | — | `"Futura Medium"` |
| `HEADLINE_COLOR` | sim | — | `"pure white #FFFFFF"` (if BG area dark) ou `"solid charcoal #2C2C2C"` (if BG light) |
| `LIGHT_TIME_OF_DAY` | sim | — | `"early morning golden hour"` |
| `COLOR_TEMP` | sim | — | `"5200"` |
| `AUTHENTICITY_MARKERS` | sim | — | `"visible age lines around eyes and mouth, realistic body posture of a 60+ male (slightly thicker waist, relaxed shoulders), hands showing realistic wear, no plastic-smooth skin, no botox, no heavy retouching"` |
| `CTA_TEXT` | não | `"CONHECER"` | `"VER O POTE"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (persona recognition):**
```
Pra o Seu Antônio, 62, engenheiro aposentado em BH:
todo dia começa com café, jornal, e 1 colher de Creatina Douravita.

A rotina simples que já virou costume — e que dá pra continuar cuidando do neto aos 70.

R$ 89, 100 doses, chega em 48h.
```

**Primary Text — Variação B (direct connection):**
```
Tem uma rotina dessa? 👋

Café + 1 dose + jornal. Simples. Funciona.
Creatina Douravita 300g — pureza laboratorial testada, feita pra quem já tem mais de 55 anos de rotina.
```

**Primary Text — Variação C (value + identity):**
```
Aos 62, Seu Antônio não precisa de aplicativo chique nem de treinador.
Precisa de 1 coisa que funcione, que caiba no bolso, e que valha o tempo.

Creatina Douravita 300g. R$ 89. 3 meses.
Simples assim.
```

**Título do anúncio (headline):**
- A: `A rotina que funciona`
- B: `Pra quem já tem rotina`
- C: `Pra 55+ que valorizam simples`

## Variações A/B do Formato

1. **V1 — Persona Feminina (Dona Marta):** mulher 58 anos, professora aposentada, cozinha preparando almoço, neto brincando ao lado — mesmo padrão, outro ICP-segment.
2. **V2 — Persona Ativa (Seu Pedro 65 no jardim):** idoso cuidando do jardim com neto, produto na mesa do jardim — foco em "ativo".
3. **V3 — Persona Academia (Dona Regina 60):** mulher 60 anos após caminhada matinal no parque brasileiro, produto na mão — foco em active lifestyle.
4. **V4 — Persona Tecnológica (Antônio no smartphone):** 60+ usando WhatsApp/Instagram, produto na mesa — quebra estereótipo "idoso analógico".
5. **V5 — Persona Família (vovó com neto):** interação intergeracional, produto como parte da rotina que a permite estar presente.
6. **V6 — Persona Work-From-Home 55+:** profissional ainda ativo trabalhando de casa, produto na mesa de escritório — segmento "não aposentado ainda".

## Compliance (BR)

- **Saúde/Suplementos (ANVISA):** mirror não pode fazer claim de cura via modelo. "Pra quem quer continuar ativo" = OK. "Cura dor aos 60" = NÃO.
- **Meta Ads:** ICP mirror é MUITO bem performado. Raramente reprovado. ATENÇÃO: se persona for específica de condição médica ("após infarto", "com diabetes") — pode ser reprovado por targeting sensível.
- **Douravita 55+:** OBRIGATÓRIO — modelo REAL do segmento, não jovem envelhecido com makeup. Audiência 55+ detecta instantaneamente e se aliena.
- **Ageism check:** persona tem que ser ATIVA e COMPETENTE, não "avô frágil" ou "idosa confusa". Douravita 55+ é "empowerment 55+", não "cuidado geriátrico".

## Export Specs

- Formato: PNG ou JPG 92%
- Color space: sRGB
- Peso máx: 1.5 MB
- DPI: 72
- Nome do arquivo: `G10-{produto-slug}-{persona-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo em rodapé
- Disclaimer ANVISA
- Refinamento de textura de pele (preservar idade, não retouchar)
- Ajuste de tom de fotografia documentário em Lightroom (menos polimento, mais "momento real")
- Text overlay final em Figma se tipografia saiu distorcida

## Erros Comuns

1. **Modelo errado de idade:** se o ICP é 60+, modelo precisa ser 58-65 real, não 45-50 "envelhecido". Audiência detecta.
2. **Cenário aspiracional-fantasia:** cozinha-loft-novaiorquina-impecável não reflete vida do brasileiro 60+ classe média. Cenário tem que ser REALISTICAMENTE brasileiro.
3. **Pose olhando pra câmera + sorrindo:** quebra o "documentário". Modelo fazendo a atividade (de perfil ou 3/4) é mais forte.
4. **Headline genérico:** "Para você" não faz sentido. "A rotina que funciona" ou "Pra quem já tem rotina" ativa identidade.
5. **Contexto esterilizado:** cozinha "sem vida" parece stock. Precisar ter detalhes autênticos (tigela de banana, jornal, toalha usada) pra feel documentário.
6. **Segmento amplo demais:** "brasileiros adultos" não é ICP. "Brasileiros 60+ classe B, interior MG/SP, engenheiros-professores-comerciantes aposentados" é ICP.
