---
id: I01
template_version: 2.0
name: Two Doors
category: E-Commerce & DTC
subcategory: Illustrated Scene
industry: multi
ad_type: illustrated-scene
angles: [comparison, pain-point, decision, transformation]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, pain-point-agitation, comparison, lead-gen]
avoid_for: [flash-sale, premium-luxo-ultra, direct-response-price]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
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
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — cena ilustrada destoa do feed editorial" }
    - { id: taboola_feed_square,    reason: "Native — composição ilustrada parece ad, não content" }
    - { id: taboola_midarticle,     reason: "Native — viola editorial, cena é publicitária" }
    - { id: yt_masthead,            reason: "16:9 — cena foi desenhada vertical, perde o impacto das portas" }
    - { id: gdn_leaderboard,        reason: "728x90 — estreito demais para duas portas lado a lado" }
    - { id: gdn_mobile_banner,      reason: "320x50 — ilustração não legível nesse tamanho" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res desktop — perde textura cinematográfica" }
---

# Two Doors

Cena ilustrada cinematográfica com uma pessoa de costas parada entre duas portas: a da esquerda cracked, escura, com luz vermelha vazando por baixo (o jeito antigo/errado); a da direita dourada, convidativa, com luz quente vazando (o produto). Usar para posicionar o produto como escolha óbvia contra um status quo doloroso.

## Psicologia

- **Metáfora binária:** o cérebro processa decisões bimodais mais rápido que avaliações multi-dimensionais — duas portas reduzem fricção cognitiva.
- **Viés de aversão à perda:** a porta vermelha ativa medo do "continuar do mesmo jeito"; a dourada ativa desejo por mudança imediata.

## Visual DNA

**Paleta:**
- Fundo/ambiente: near-black (#0A0A0A) com gradiente escuro sutil para #1A1A1A nas bordas
- Porta errada: vermelho profundo (#7B1818) com luz vermelha (#FF4444) vazando por baixo
- Porta certa: dourado quente (#C9A84C) brilhando, com glow amarelo-creme (#F5DEB3)
- Personagem: silhueta semi-escura, roupa casual neutra (cinza-escuro)
- Texto headline: branco puro (#FFFFFF)

**Tipografia:**
- Headline: sans-serif bold condensada (Montserrat Black, Anton) — 4-6 palavras
- Label das portas: serif display (Playfair, Cormorant) em branco sobre as portas
- Supporting text: Inter SemiBold caixa alta

**Iluminação:** key light quente saindo de baixo da porta dourada (ângulo 30° subindo), rim light vermelho baixo contra a esquerda. Luz hard nos contornos das portas, soft no personagem. Volumetric light/god rays saindo da fresta da porta dourada.

**Sombras:** sombra longa do personagem projetada ao chão em direção ao observador, ângulo 90° (frente), blur 15px, preto 50%.

**Fundo:** piso reflexivo com 20% de specularidade (wet-look ou concreto polido) para dobrar a luz das portas.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline topo (15% altura) em branco bold caixa alta, com gradient fade preto atrás
2. Centro-esquerda: porta vermelha cracked (25% largura), label "THE OLD WAY" ou equivalente
3. Centro-direita: porta dourada brilhando (25% largura), label "{PRODUCT_NAME}" ou "{RIGHT_CHOICE_LABEL}"
4. Centro-baixo: personagem de costas entre as portas (20% altura), levemente inclinado para a direita
5. Bottom 15%: supporting text + micro CTA em Inter SemiBold

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Top 15% (safe zone): Headline
- 15-55%: Porta vermelha cracked ocupando centro-alto, com luz vermelha vazando
- 55-85%: Porta dourada no centro-baixo, personagem pequeno entre as duas verticalmente
- 85-95%: Supporting text ou CTA
- Evitar top 250px e bottom 250px (profile/swipe bar)

**16:9:** NÃO SUPORTADO. A composição depende da verticalidade das portas. Usar I03 (Isometric Cutaway) para formatos 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cinematic illustrated ad creative in {ASPECT_RATIO} aspect ratio, bold graphic novel style with painterly shading.

SCENE:
A single figure seen from behind, dark silhouette wearing simple casual clothing ({CHARACTER_WARDROBE}), standing centered in the lower third of the frame. Ahead of the figure are two ominous tall wooden doors roughly 3 meters apart.

LEFT DOOR (the old way):
- Cracked, weathered dark wood with peeling paint, rusted iron hinges
- A sliver of harsh red light #FF4444 leaks out from beneath and through the crack
- Label engraved above the door: "{WRONG_CHOICE_LABEL}" in serif display typography, dim white
- Feels threatening, cold, claustrophobic

RIGHT DOOR (the right choice — {PRODUCT_NAME}):
- Polished dark-bronze wood with warm golden trim #C9A84C
- Soft warm light #F5DEB3 pours out from the crack and edges, volumetric god-rays visible
- Label above the door: "{RIGHT_CHOICE_LABEL}" in serif display, crisp white with subtle gold glow
- Feels inviting, elevated, promising

ENVIRONMENT:
- Near-black background #0A0A0A with subtle gradient to #1A1A1A at the corners, heavy atmosphere
- Reflective polished concrete floor with 20 percent specular — both door lights reflect into the foreground as warm and cold pools
- Fine particulate dust floating in the light beams for cinematic depth
- The figure casts a long shadow forward toward the camera, angle 90 degrees, blur 15 px, 50 percent opacity

TEXT OVERLAY:
- Top (safe zone, 15 percent of image height): headline "{HEADLINE}" in white bold uppercase condensed sans-serif (Montserrat Black or Anton style), behind a subtle black-to-transparent gradient so text stays legible
- Bottom strip (10 percent): "{SUPPORTING_TEXT}" in smaller white Inter SemiBold uppercase, centered

STYLE:
- Bold graphic novel / cinematic illustration, painterly, high contrast, premium art direction
- Visible brush textures on the doors, subtle film grain across the scene
- The LEFT door must feel genuinely bad (cracked, cold, red) and the RIGHT door must feel genuinely better (warm, glowing, gold)
- Output text in {LANGUAGE}, correct spelling mandatory
- Do not add extra characters, extra text, logos, watermarks or stock-photo finish
- Do not use a light or white background

LAYER PRIORITY (if model must crop, keep in this order):
1. Two doors with their distinct lighting
2. Figure between the doors
3. Headline
4. Door labels
5. Supporting text
6. Floor reflections

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stacked layout:
- Safe zones: avoid top 250 px and bottom 250 px
- Top (15-30 percent): Headline "{HEADLINE}" centered, white bold uppercase
- Middle-upper (30-60 percent): LEFT door (wrong choice) enlarged, red glow pouring down
- Middle-lower (55-85 percent): RIGHT door (right choice) glowing gold, figure small between the two doors vertically rather than horizontally
- Lower (85-92 percent): Supporting text "{SUPPORTING_TEXT}"

All style, palette, lighting, typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"playful"` / `"editorial"` |
| `HEADLINE` | sim | — | `"ESCOLHA COM CUIDADO"` |
| `WRONG_CHOICE_LABEL` | sim | `"O JEITO ANTIGO"` | `"CANSAÇO CRÔNICO"` |
| `RIGHT_CHOICE_LABEL` | sim | — | `"CREATINA DOURAVITA"` |
| `CHARACTER_WARDROBE` | não | `"dark casual clothing"` | `"gray sweatshirt and jeans"` |
| `SUPPORTING_TEXT` | sim | — | `"A FORÇA QUE VOCÊ MERECE AOS 55+"` |
| `TONE` | sim | `"premium-cinematic"` | `"premium-cinematic"` / `"serious"` / `"bold"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `DOOR_COLOR_OVERRIDE` | não | `"gold"` | `"emerald"` / `"electric-blue"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (metáfora direta):**
```
Toda manhã aos 55+ é uma escolha entre duas portas.

A do cansaço que virou rotina.
Ou a da creatina que devolve a força que você sempre teve.

Qual porta você vai abrir hoje?
```

**Primary Text — Variação B (pain-point):**
```
Cansaço aos 55 não é destino — é falta de creatina.

O músculo precisa do combustível que o corpo parou de produzir. Creatina Douravita 300g devolve força, disposição e clareza mental em 21 dias.

Escolha a porta certa.
```

**Primary Text — Variação C (direta/curta):**
```
Uma porta leva pro mesmo cansaço de sempre.
A outra leva pra energia que você tinha aos 30.

Creatina Douravita. R$ 89.
```

**Título do anúncio (headline):**
- A: `Escolha com cuidado`
- B: `Duas portas, uma decisão`
- C: `O jeito antigo acabou`

## Variações A/B do Formato

1. **V1 — Portas laterais com personagem grande:** aumente o personagem para 40% da altura, portas ficam menores mas mantêm o glow. Foco no "eu me vejo nessa escolha".
2. **V2 — POV 1a pessoa:** câmera baixa no ombro do personagem, vemos as portas do ponto de vista dele. Mais imersivo. Usar para audiências jovens/55-60 mais digitais.
3. **V3 — Porta dourada com silhueta do produto:** em vez de label, a luz da porta direita forma a silhueta do pote do produto (Creatina, Colágeno). Mais abstrato, premium.

## Compliance (BR)

- **CDC Art. 37:** a "porta errada" não pode nomear marcas concorrentes nem fazer comparação depreciativa explícita — usar conceitos genéricos ("cansaço", "jeito antigo").
- **Meta Ads:** evitar linguagem que prometa cura ou resultado garantido na headline. "Escolha", "decisão", "caminho" são seguros.
- **ANVISA (suplemento Douravita):** não prometer resultado fisiológico específico na imagem (ex.: "cura artrose"). Manter benefícios em tom aspiracional, não terapêutico.

## Export Specs

- Formato: PNG (preferido para texto nítido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `I01-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em miniatura (canto inferior)
- URL ou short link
- Termos legais ("*consulte condições", "*ANVISA")
- Selos regulatórios (ANVISA, Selo de Qualidade)
- QR code
- Ícone/seta do CTA final (modelo distorce o contorno)

## Erros Comuns

1. **Portas com brilho parecido:** se a porta dourada não tem glow claramente mais intenso que a vermelha, a hierarquia da decisão quebra — aumente o volumetric light na direita.
2. **Personagem olhando para câmera:** quebra a imersão e o ponto de vista decisório. Sempre de costas ou 3/4 para trás.
3. **Labels em fonte pequena:** se o label da porta não é legível no thumbnail do feed (~200px), o formato perde o hook. Aumentar pelo menos 40% do recomendado inicial.
