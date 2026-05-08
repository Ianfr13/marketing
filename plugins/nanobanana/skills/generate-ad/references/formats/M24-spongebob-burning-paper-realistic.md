---
id: M24
template_version: 2.0
name: Spongebob Burning Paper (Realistic)
category: E-Commerce & DTC
subcategory: Meme — Photo Template
industry: multi
ad_type: meme-static
angles: [transformation, abandonar-metodo, destruicao-simbolica, upgrade]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 2
best_for: [brand-awareness, pattern-interrupt, meme-social, upgrade-messaging, quebra-de-paradigma]
avoid_for: [premium-luxo, b2b-enterprise, tom-sobrio]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: horizontal }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,        name: "Instagram Feed",     aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,     name: "Instagram Stories",  aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_feed,        name: "Facebook Feed",      aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,     name: "Facebook Stories",   aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,     name: "Instagram Explore",  aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_marketplace, name: "Facebook Marketplace", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Meme — violam diretrizes editoriais native" }
    - { id: taboola_feed_square,    reason: "Native — não aceita referência de cartoon" }
    - { id: taboola_midarticle,     reason: "Native — contexto pop inadequado" }
    - { id: fb_right_column,        reason: "Low-res quebra outline do texto" }
    - { id: gdn_leaderboard,        reason: "728x90 — composição não cabe em banner" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para label + papel em chamas" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: yt_masthead,            reason: "16:9 — meme é portrait/square-first" }
funnel_stage_primary: tofu
---

# Spongebob Burning Paper (Realistic)

Meme foto-realista baseado no template "Spongebob Burning Paper" — o personagem queimando um papel com satisfação. Use para simbolizar o abandono/destruição de um método, lista, ou produto antigo. Ângulo central: transformação por descarte ritual do velho.

## Psicologia

- **Destruição simbólica:** o ato de queimar algo é arquetípico — viewer entende "isto acabou" sem precisar ler. Cria fechamento emocional com o método antigo.
- **Alívio + catarse:** substitui a frustração do hábito ruim pela satisfação da queima. Transfere a emoção positiva para o produto novo.

## Visual DNA

**Paleta (do template):**
- Amarelo Spongebob saturado (#F7D500 a #FFE500) preservado no personagem central
- Papel: branco/creme (#F5F0E6) com chamas laranja-vermelho (#FF6B35 a #D92D20)
- Fundo subaquático: azul-ciano (#3AA7D6 a #5FB4E0)
- Texto label: branco puro (#FFFFFF) com outline preto (#000000) 6-8px

**Tipografia:**
- Impact bold caixa alta, outline preto grosso, tracking 0
- Fonte: Impact, Anton, Oswald Bold

**Iluminação:** o template original é renderização digital cartoon (embora "realistic" aqui signifique "match o template como é"). Preservar a luz difusa subaquática original + brilho quente vindo do papel em chamas.

**Textura:** sem grão — o template é renderização limpa. Manter as cores chapadas e o visual cartoon-coerente do template.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Template original preservado: Spongebob segurando um papel em chamas
2. Label TOP (contexto): sobre a cabeça do personagem — max 6 palavras
3. Label no PAPEL: texto dentro/sobre o papel em chamas indicando O QUE ESTÁ SENDO QUEIMADO — max 5 palavras. Preferencialmente como texto visível no próprio papel antes do fogo consumi-lo.
4. Expressão satisfeita/feliz do Spongebob mantida
5. Zero footer, zero logo, zero CTA

**9:16 (vertical — ig_stories, fb_stories):**
- Spongebob enquadrado corpo inteiro com safe zones top/bottom 250px
- Label TOP na região 12-20% do frame
- Personagem + papel em chamas ocupam 30-80%
- Texto no papel centralizado no próprio papel
- Labels ampliados ~30% para leitura vertical

**16:9:** NÃO SUPORTADO. Cena vertical do personagem com papel em pé perde força em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Use the "Spongebob Burning Paper" meme photo template as the base image. Recreate the EXACT composition, color palette, character pose, facial expression, and rendering style from the template: Spongebob Squarepants holding a piece of paper that is visibly on fire, with a satisfied/happy expression. Match the underwater cartoon aesthetic — saturated yellows on the character, blue-cyan ambient lighting, warm orange glow from the flames. Keep the template's rendering style (it is a cartoon meme, not photorealistic — "realistic" here means "match the template exactly as it exists").

Add labels in white Impact-style ultra-bold uppercase typography with thick black outline (6-8px):

Top label (context — what is being abandoned or rejected): "{LABEL_TOP}" — positioned at the top of the frame, max 6 words.
Paper label (the thing being burned): "{LABEL_PAPER}" — written ON the paper itself before the flames, max 5 words, readable despite the fire partially consuming the page.

STYLE:
- Match the reference meme rendering style exactly
- Preserve Spongebob's pose, expression, and the flame/paper composition
- Correct spelling mandatory on all labels
- Output text in {LANGUAGE}
- Labels are flat white with solid black outline — no shadow, no gradient
- Do NOT add logos, watermarks, footers, CTAs, or extra characters
- Aspect ratio: {ASPECT_RATIO}

LAYER PRIORITY (if model must crop, keep in this order):
1. Spongebob's face and expression
2. Paper with text (before flames consume it)
3. Flames
4. Top label
5. Underwater background
```

### Override 9:16 (Stories)

```
Recompose vertically while preserving the character/paper/flame composition:
- Safe zones: avoid top 250px and bottom 250px
- Spongebob centered vertically (25-80% range), full-body
- Paper with flame held in front of character at chest-mid height
- Top label in safe-zone-adjacent area (12-20%)
- Paper text remains centered on the paper itself
- Labels scaled ~30% larger than base

Everything else (palette, lighting, typography, meme aesthetic) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"bold"` / `"celebratory"` |
| `LABEL_TOP` | sim | — | `"DEPOIS DA CREATINA DOURAVITA"` (max 6 palavras) |
| `LABEL_PAPER` | sim | — | `"LISTA DE DESCULPAS PRA NÃO TREINAR"` (max 5 palavras — simplificar: `"MINHAS DESCULPAS"`) |
| `OLD_METHOD_BURNING` | sim | — | `"lista de desculpas"` / `"plano de dieta antigo"` |
| `TONE` | sim | `"playful"` | `"playful"` / `"celebratory"` / `"sarcastic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `TEMPLATE_REFERENCE_PATH` | sim | — | `"brand-assets/meme-references/realistic/spongebob-burning-paper-template.jpg"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (transformação celebrativa):**
```
"Hoje não, estou sem energia."
"Amanhã eu começo."
"Depois dos 50 não adianta mais."

Bye. 🔥

Creatina Douravita 300g — 90 dias, R$ 89. Desculpa a menos.
```

**Primary Text — Variação B (queima de mito):**
```
Creatina "engorda" ✗
Creatina "faz mal pro rim" ✗
Creatina "é só pra jovem" ✗

Todos esses mitos? Queimados.

700+ estudos científicos dizem: creatina é seguro, eficaz e ideal para quem passou dos 50.
```

**Primary Text — Variação C (lista descartada):**
```
Jogue no fogo:
→ A planilha de 7 suplementos que você não toma
→ A dieta mirabolante que nunca seguiu
→ A academia cara que você não vai

Mantém um único pote de creatina. Resolvido.
```

**Título do anúncio (headline):**
- A: `Queima as desculpas`
- B: `Mitos de creatina: desmascarados`
- C: `Um pote. 90 dias. R$ 89.`

## Variações A/B do Formato

1. **V1 — Chama gigante dominante:** amplia as chamas para 30% do frame. Maior impacto visual. Usar quando `TONE: celebratory`.
2. **V2 — Papel com lista longa:** troca LABEL_PAPER por uma lista de 3 itens (ainda max 5 palavras no total). Funciona quando há vários "itens" a queimar (mitos, desculpas).
3. **V3 — Fundo escuro noturno:** substitui background subaquático claro por fundo preto com brilho da chama dominando. Estética mais cinematic/dramática.

## Compliance (BR)

- **Meta Ads:** meme popular, aprovação estável. Evite LABEL_PAPER com texto agressivo a grupos específicos.
- **CDC Art. 37:** ao "queimar" concorrentes ou produtos genéricos, evite nomes próprios de marcas. Use categoria ("CREATINA SEM CERTIFICAÇÃO") não marca específica.
- **ANVISA:** não queimar "doenças" no label (dá sensação de cura). Queimar hábitos/desculpas/mitos é seguro.
- **Direito autoral:** Spongebob é IP da Nickelodeon. O formato meme tem uso consolidado como fair use para adaptação virais, mas para uso comercial de alta tiragem considere alternativa sem personagem licenciado (M24-alt sem o personagem, mantendo o ato de queimar papel). Para campanhas internas / orgânico, uso tradicional aceito.

## Export Specs

- Formato: PNG (preferido) ou JPG 92% (arquivo <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `M24-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Logo da marca (meme dispensa)
- URL / short link
- Selos regulatórios (ANVISA, Creapure®)
- Hashtags dentro da imagem
- CTA button sobreposto

## Erros Comuns

1. **Texto do papel ilegível:** chamas consomem demais o papel, label não lê. Reforçar "paper label remains readable, flames at edges only".
2. **Spongebob com expressão errada:** se o modelo gerar expressão triste/neutra, o meme quebra. Pedir explicitamente "satisfied/happy expression".
3. **Chama fria/apagada:** cor amarela-esbranquiçada em vez de laranja-vermelha. Especificar hex (#FF6B35 a #D92D20).
