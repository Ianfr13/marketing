---
id: M23
template_version: 2.0
name: Stepped in Shit (Realistic)
category: E-Commerce & DTC
subcategory: Meme — Photo Template
industry: multi
ad_type: meme-static
angles: [avoidable-mistake, pain-point, warning, comparison]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 2
best_for: [pain-point, aviso, pattern-interrupt, meme-social, retargeting]
avoid_for: [premium-luxo, b2b-enterprise, compliance-rigida, tom-sensivel]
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
    - { id: taboola_feed_thumbnail, reason: "Meme — humor escatológico viola diretrizes editoriais native" }
    - { id: taboola_feed_square,    reason: "Native — não aceita humor grosseiro" }
    - { id: taboola_midarticle,     reason: "Native — rejeita contexto meme" }
    - { id: fb_right_column,        reason: "Low-res perde detalhe do rosto/reação" }
    - { id: gdn_leaderboard,        reason: "728x90 — meme não lê em banner estreito" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para composição" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: yt_masthead,            reason: "16:9 — meme é portrait/square-first" }
funnel_stage_primary: tofu
---

# Stepped in Shit (Realistic)

Meme foto-realista baseado no template "Stepped in Shit" — uma pessoa com expressão de nojo/frustração olhando o pé que acabou de pisar em algo desagradável. Use para chamar atenção para um erro evitável que a audiência vive continuamente — dores recorrentes que o produto resolve.

## Psicologia

- **Pain-point empático:** o rosto de frustração é universal; o viewer sente o "ugh" visceralmente e reconhece a própria situação em 1s.
- **Mistake framing:** posiciona o hábito antigo como um erro que se repete — motivação comportamental mais forte que "benefício abstrato".

## Visual DNA

**Paleta (fotográfica do template):**
- Fundo urbano: tons terra/cinza da calçada (#8B8680, #6B6560)
- Roupa e pele: naturais, ligeiramente desaturadas
- Texto label: branco puro (#FFFFFF) com outline preto (#000000) 6-8px

**Tipografia:**
- Impact bold caixa alta, outline preto grosso, tracking 0
- Fonte: Impact, Anton, Oswald Bold (fallback: sans-serif condensada black)

**Iluminação:** luz natural de dia (nublado ou ensolarado direto) com sombra dura visível sob o pé. Mantém aspecto candid/snapshot.

**Textura:** grão fotográfico leve (3-4% noise), compressão JPEG perceptível — estética meme orgânica.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Template original preservado: pessoa em pé com rosto frustrado, olhando para baixo
2. Pé visível na parte inferior do frame com o "stepped" (sem mostrar detalhe gráfico explícito — sujeira sugerida, não exibida)
3. Label TOP: descreve o contexto/situação — "toda vez que eu..." — max 8 palavras
4. Label BOTTOM: nomeia o erro evitável (o produto/hábito ruim) — max 8 palavras
5. Zero footer, zero logo, zero CTA

**9:16 (vertical — ig_stories, fb_stories):**
- Pessoa enquadrada em corpo inteiro com safe zones top/bottom 250px
- Label TOP na região 10-20% do frame
- Pé e sujeira sugerida na região 70-80%
- Label BOTTOM na região 85-92%
- Labels ampliados ~30% para leitura vertical

**16:9:** NÃO SUPORTADO. Enquadramento vertical/quadrado é essencial para mostrar corpo + pé. Wide perde a leitura.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Use the "Stepped in Shit" meme photo template as the base image. Recreate the EXACT photographic composition, framing, lighting, and facial expression from the template: a person standing outdoors on a sidewalk, looking down at their foot with a disgusted and frustrated facial expression. Match the amateur snapshot aesthetic of the original meme — natural outdoor daylight, slight grain, desaturated skin tones, sidewalk in the background.

Keep the "stepped in" element subtle — a small smudge or dark patch on the shoe, no explicit graphic depiction, tasteful enough for social feed approval.

Add two panel labels in white Impact-style ultra-bold uppercase typography with thick black outline (6-8px), standard meme caption style:

Top label (context / recurring situation): "{LABEL_TOP}" — positioned at the top of the frame, max 8 words. Describes the recurring moment when the mistake happens.
Bottom label (the avoidable mistake / old habit): "{LABEL_BOTTOM}" — positioned at the bottom of the frame, max 8 words. Names the habit, product or behavior the viewer keeps falling into.

STYLE:
- Photorealistic, amateur snapshot style, match the reference meme exactly
- Preserve the original body posture and facial reaction
- Correct spelling mandatory on all labels
- Output text in {LANGUAGE}
- Labels are flat white with solid black outline — no shadow, no gradient
- Do NOT add logos, watermarks, footers, CTAs, or extra characters
- Aspect ratio: {ASPECT_RATIO}

LAYER PRIORITY (if model must crop, keep in this order):
1. Face with frustrated expression
2. Foot and ground context
3. Top label
4. Bottom label
5. Surrounding sidewalk/background
```

### Override 9:16 (Stories)

```
Recompose vertically while preserving full-body framing:
- Safe zones: avoid top 250px and bottom 250px
- Person fills the vertical frame head-to-foot, centered horizontally
- Face with reaction in upper-middle (20-45%)
- Foot with subtle smudge in lower-middle (65-80%)
- Top label in safe-zone-adjacent area (12-18%)
- Bottom label in safe-zone-adjacent area (84-90%)
- Labels scaled ~30% larger than base

Everything else (palette, lighting, typography, meme aesthetic) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"sarcastic"` / `"bold"` |
| `LABEL_TOP` | sim | — | `"TODA VEZ QUE VOU TREINAR"` (max 8 palavras) |
| `LABEL_BOTTOM` | sim | — | `"ESQUEÇO A CREATINA NO ARMÁRIO"` (max 8 palavras) |
| `AVOIDABLE_MISTAKE` | sim | — | `"esquecer creatina"` / `"comprar marca barata"` |
| `TONE` | sim | `"sarcastic"` | `"sarcastic"` / `"playful"` / `"self-deprecating"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `TEMPLATE_REFERENCE_PATH` | sim | — | `"brand-assets/meme-references/realistic/stepped-in-shit-template.jpg"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (alerta direto):**
```
Creatina barata "de posto" quase nunca é creatina pura.

Testes independentes encontram:
→ Pureza abaixo de 85% (deveria ser 99.9%)
→ Metais pesados acima do limite ANVISA
→ Rótulos que escondem blend de amido e dextrose

Douravita 300g: certificado de análise em cada lote. R$ 89.
```

**Primary Text — Variação B (tom sarcástico):**
```
"Paguei R$ 40 no pote de creatina" = você pagou R$ 40 em amido.

Creatina de verdade custa, no mínimo, R$ 70/300g. Abaixo disso é blend.

Douravita é creapure® importada — 99.9% pura, laudo no site.
```

**Primary Text — Variação C (pain-point recorrente):**
```
Pela terceira vez comprando creatina genérica e reclamando que "não sentiu efeito"?

Não é você. É o pote.

90% das creatinas vendidas no Brasil têm pureza abaixo de 85%. Douravita é Creapure® — 99.9%.
```

**Título do anúncio (headline):**
- A: `Creatina barata = amido caro`
- B: `Por que você não sente efeito?`
- C: `99.9% pura. R$ 89.`

## Variações A/B do Formato

1. **V1 — Close-up no rosto frustrado:** crop apertado na expressão, label bottom dominante. Aumenta impacto emocional. Usar quando `TONE: sarcastic`.
2. **V2 — Full-body distante:** crop mais afastado mostrando contexto urbano, dá leveza ao meme (menos agressivo). Bom para audiência cold sensível.
3. **V3 — Iluminação golden hour:** sol baixo dourado vinda da lateral, sombras longas. Dá estética mais cinematográfica, afasta do "meme cru".

## Compliance (BR)

- **Meta Ads:** meme "stepped in shit" é aceito desde que nenhuma sujeira explícita seja mostrada — mantenha o elemento sugerido, não gráfico.
- **Humor sensível:** evitar em marcas de saúde premium/hospitalar. Funciona para DTC, suplementos, DTC tech, finanças playful.
- **CDC Art. 37:** comparativos ("creatina de posto é amido") precisam de base factual (laudos, testes independentes) — guardar evidência.
- **ANVISA:** não afirmar que concorrentes específicos "contêm metais pesados" sem laudo público — use linguagem generalizada ("pureza abaixo de 85%").
- **Direito autoral:** template meme viral, uso livre.

## Export Specs

- Formato: PNG (preferido) ou JPG 92% (arquivo <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `M23-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Logo da marca (meme dispensa; só se política interna exigir)
- URL / short link
- Selos regulatórios (ANVISA, Creapure®)
- Hashtags dentro da imagem
- CTA button sobreposto

## Erros Comuns

1. **Representação explícita do "stepped in":** modelo às vezes renderiza sujeira detalhada — isso reprova no Meta. Reforçar "tasteful, subtle smudge only".
2. **Label top e bottom invertidos:** contexto vai em cima, erro em baixo. Se invertido, meme não parse.
3. **Tom muito agressivo/bullying:** acusar a audiência diretamente ("VOCÊ É BURRO") queima engagement. Manter self-deprecating ou situacional.
