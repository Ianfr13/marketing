---
id: I08
template_version: 2.0
name: Comic Book Origin (3 Panels)
category: E-Commerce & DTC
subcategory: Illustrated Scene
industry: multi
ad_type: illustrated-scene
angles: [transformation, curiosity, origin-story, narrative]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [brand-awareness, storytelling, transformation, course-community]
avoid_for: [flash-sale, minimal-luxury, cold-audience-fast-scan]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: horizontal }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350" }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — formato HQ viola editorial" }
    - { id: taboola_feed_square,    reason: "Native — claramente ad" }
    - { id: taboola_midarticle,     reason: "Native — não é content" }
    - { id: gdn_leaderboard,        reason: "728x90 — 3 painéis ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — perde legibilidade dos painéis" }
---

# Comic Book Origin (3 Panels)

Tira horizontal de 3 painéis estilo HQ: Painel 1 = "antes" (struggle genuíno). Painel 2 = "descoberta" (momento de virada com o produto). Painel 3 = "depois" (transformação conquistada). Clássica estrutura de origin-story de super-herói aplicada ao produto.

## Psicologia

- **Narrativa sequencial:** o cérebro processa 3 painéis como "história", não "ad" — baixa resistência comercial.
- **Identificação + aspiração:** painel 1 dá espelho (dor reconhecida), painel 3 dá sonho. Painel 2 é o "momento eureka" que o produto ocupa.

## Visual DNA

**Paleta:**
- Base: near-black (#0A0A0A) com bordas dos painéis grossas em branco (#FFFFFF) ou preto conforme fundo
- Painel 1: cool gray-blue (#4A5568), acento vermelho (#7B1818) em tensão
- Painel 2: amarelo-relâmpago (#FFD60A) explosivo + dourado (#C9A84C) — "the aha moment"
- Painel 3: warm gold (#C9A84C) + saturado positivo
- Texto caption nos topos de painel: branco em caixa preta "scroll" retangular
- Balões de fala: branco com borda preta grossa, letra manual bold

**Tipografia:**
- Headline topo: Comic-style (Bangers, Anton, Impact) caixa alta
- Caption nos painéis: sans-serif bold (tipo comic lettering)
- Speech bubbles: estilo HQ manual

**Estilo:** comic book moderno com inking bold (Frank Miller/Mike Mignola influência), dramatic shading, halftone dots ocasionais, speed lines no painel 2, motion blur.

**Borders:** painéis com bordas retangulares pretas grossas (8px), espaçamento de 15px entre painéis (gutter).

## Layout por Aspect Ratio

**1:1 (horizontal — ig_explore — RECOMENDADO):**
1. Top 10%: Headline em comic-style caixa alta
2. Centro 80%: 3 painéis retangulares lado a lado (cada 32% da largura, 15px gutter)
3. Painel 1 (esquerda): struggle state com caption "{PANEL_1_CAPTION}"
4. Painel 2 (meio): momento eureka — personagem descobrindo o produto, efeito de "lightbulb"/relâmpago, caption "{PANEL_2_CAPTION}"
5. Painel 3 (direita): transformação, personagem confiante, caption "{PANEL_3_CAPTION}"
6. Bottom 10%: supporting text + mini-CTA

**4:5 (ig_feed, fb_feed):**
- Painéis empilhados verticalmente ou 2-em-cima-1-embaixo

**9:16 (ig_stories):**
- 3 painéis empilhados verticalmente (top-bottom)
- Safe zones respeitadas

**16:9 (yt_masthead):** SUPORTADO. Painéis esticados lateralmente com mais detalhamento em cada um.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a 3-panel comic-strip ad creative in {ASPECT_RATIO} aspect ratio. Bold modern graphic novel inking style (Frank Miller meets Mike Mignola), high-contrast painterly, dramatic shadows, halftone accents.

LAYOUT:
Three horizontal panels side by side, each 32 percent width, thick black 8 px borders, 15 px gutter between panels.

PANEL 1 (left) — THE STRUGGLE:
- Same character ({CHARACTER_DESCRIPTION}) in pain state {PANEL_1_SCENE_DESCRIPTION}
- Cool desaturated palette: gray-blue #4A5568, red-blood accent #7B1818
- Heavy dramatic shadows, tight close-up or medium shot
- Caption scroll at top of panel in white-on-black rectangular box: "{PANEL_1_CAPTION}"
- Mood: frustrated, exhausted, defeated

PANEL 2 (middle) — THE DISCOVERY:
- Same character encountering/discovering {PRODUCT_NAME}, product {PRODUCT_HERO_VISUAL} glowing in the character's hand or floating nearby
- Explosive yellow-gold lightning-bolt background #FFD60A with radiating speed lines, halftone dots behind the character
- Character's expression shifts — eyes wide, mouth slightly open, moment of realization
- Caption scroll at top: "{PANEL_2_CAPTION}"
- Mood: eureka, electric, turning point
- Strong diagonal composition, slight tilted angle for energy

PANEL 3 (right) — THE TRANSFORMATION:
- Same character now fully empowered {PANEL_3_SCENE_DESCRIPTION}
- Warm saturated palette: gold #C9A84C and rich orange, warm rim light
- Confident posture, genuine smile, heroic framing
- Caption scroll at top: "{PANEL_3_CAPTION}"
- Mood: victory, confidence, transformation complete

OVERALL:
- Near-black outer background #0A0A0A beyond the panel borders
- All three panels show the SAME character clearly — same face, same gender, same hair, same body type
- Halftone dot patterns in shadows for authentic comic texture
- Visible inking lines, strong black outlines
- Small "POW" / "SNAP" SFX text optional in panel 2 in yellow bold-italic

TEXT OVERLAY:
- Top (10 percent, safe zone): big headline "{HEADLINE}" in comic-style bold uppercase, black with yellow outline glow
- Bottom (10 percent): "{SUPPORTING_TEXT}" in smaller Inter SemiBold white

STYLE:
- Modern comic book / graphic novel inking, premium commercial comic quality
- High contrast, heavy dramatic ink work
- Near-black ambient background around panels, NEVER overall light or white
- 4 percent film grain for vintage comic vibe
- Output text in {LANGUAGE}, correct spelling mandatory
- Do not add extra unspecified characters, extra text, logos or watermarks
- Do not make it photorealistic

LAYER PRIORITY (if model must crop, keep in this order):
1. All 3 panels with their content
2. Character consistency across panels
3. Headline at top
4. Panel captions
5. Product hero in panel 2
6. Supporting text at bottom

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Stack panels vertically (top to bottom):
- Safe zones: avoid top 250 px and bottom 250 px
- Panel 1 (struggle) at top (15-40 percent)
- Panel 2 (discovery) in middle (40-65 percent)
- Panel 3 (transformation) at bottom (65-90 percent)
- Full-width panels with same 8 px black borders and 15 px vertical gutter
- Headline above top panel, supporting below bottom panel

All style, palette, inking identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Magnésio + Zinco Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"white plastic bottle with gold cap"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"bold"` | `"bold"` / `"premium"` |
| `CHARACTER_DESCRIPTION` | sim | — | `"woman late 50s, medium build"` |
| `PANEL_1_SCENE_DESCRIPTION` | sim | — | `"tossing in bed at 3AM, clock glowing red"` |
| `PANEL_1_CAPTION` | sim | — | `"TODA NOITE A MESMA BATALHA..."` |
| `PANEL_2_CAPTION` | sim | — | `"...ATÉ O DIA QUE ENCONTREI"` |
| `PANEL_3_SCENE_DESCRIPTION` | sim | — | `"deep peaceful sleep, cat curled on bed"` |
| `PANEL_3_CAPTION` | sim | — | `"HOJE EU DURMO DE VERDADE"` |
| `HEADLINE` | sim | — | `"A HISTÓRIA DO MEU SONO"` |
| `SUPPORTING_TEXT` | sim | — | `"MAGNÉSIO + ZINCO, 21 DIAS"` |
| `TONE` | sim | `"storytelling-bold"` | `"storytelling-bold"` / `"dramatic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (história pessoal):**
```
3 painéis que contam o que virou a minha rotina.

Eu passei 4 anos travando com a insônia. Até descobrir que o corpo aos 55+ precisa de magnésio e zinco que parou de absorver.

1 cápsula antes de dormir. 21 dias depois, eu dormia como antes.
```

**Primary Text — Variação B (gancho narrativo):**
```
Capítulo 1: Cansaço.
Capítulo 2: Descoberta.
Capítulo 3: Sono de verdade.

Magnésio + Zinco Douravita. R$ 79 o pote para 30 noites.
```

**Primary Text — Variação C (curta):**
```
Antes do Douravita → despertava 3x por noite.
Depois → durmo 7h direto.

Magnésio + Zinco. 1 cápsula. Simples assim.
```

**Título do anúncio (headline):**
- A: `A história do meu sono`
- B: `3 painéis, 1 descoberta`
- C: `Dorme como antes`

## Variações A/B do Formato

1. **V1 — 4 painéis:** quadrado 2x2 com 4 momentos (struggle → trigger → descoberta → transformação). Mais profundidade narrativa.
2. **V2 — Vertical 9:16:** mesma narrativa em coluna, ótimo para Stories/Reels/TikTok.
3. **V3 — Painel 2 sem produto visível:** produto só aparece no painel 3 como "recompensa". Cria curiosidade adicional, melhor para TOFU frio.

## Compliance (BR)

- **CDC Art. 37:** narrativa ficcional precisa de disclaimer "história ilustrativa" se não baseada em cliente real. Depoimentos reais precisam de consentimento.
- **Meta Ads:** formato HQ/comic costuma passar bem, mas evitar violência explícita no painel 1 (dor emocional OK, física nunca).
- **ANVISA (suplemento Douravita):** claims devem ser funcionais ("apoio ao sono"), não terapêuticos ("cura insônia"). "Dormir bem" é aceitável se não afirmar cura.

## Export Specs

- Formato: PNG (linework crispo) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `I08-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo da marca em miniatura
- URL / short link
- Termos legais ("*história ilustrativa", "*consulte médico")
- Selos regulatórios (ANVISA)
- QR code
- Ícone/seta do CTA

## Erros Comuns

1. **Personagem inconsistente entre painéis:** mesma pessoa precisa aparecer em todos os 3. Reforçar 2x no prompt.
2. **Captions muito longos:** HQ funciona com 4-7 palavras por caption. Mais do que isso quebra ritmo.
3. **Painel 2 fraco:** o "momento eureka" é o gancho. Sem explosion de cor/halftone/posture shock, o arco narrativo perde o clímax.
