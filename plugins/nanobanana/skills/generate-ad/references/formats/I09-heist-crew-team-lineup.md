---
id: I09
template_version: 2.0
name: Heist Crew / Team Lineup
category: E-Commerce & DTC
subcategory: Illustrated Scene
industry: multi
ad_type: illustrated-scene
angles: [value-stack, aspirational, bundle, community]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [bundle-offer, community-membership, multi-sku, stack-value]
avoid_for: [flash-sale-single-sku, hot-urgency]
event_tags: [launch, bundle-drop]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — lineup estilo poster é claramente ad" }
    - { id: taboola_feed_square,    reason: "Native — viola editorial" }
    - { id: taboola_midarticle,     reason: "Native — não é content" }
    - { id: gdn_leaderboard,        reason: "728x90 — 4+ personagens ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — perde detalhamento dos papéis" }
---

# Heist Crew / Team Lineup

Cena ilustrada estilo cartaz de filme de heist (tipo Ocean's 11 ou Avengers): 3 a 5 personagens alinhados em formação heróica, cada um labeled com seu "papel" — cada personagem representa um benefício, ingrediente ou componente do bundle. "YOUR [PRODUCT] TEAM." Um preço. Um time inteiro.

## Psicologia

- **Value stack visual:** cada personagem = um benefício tangível. Transforma "3 suplementos em 1" em time de super-heróis.
- **Assembling a crew:** o cérebro adora narrativa de "juntar um grupo" — ativa curiosidade ("quem é cada um?") e sensação de valor ("tudo isso por um preço?").

## Visual DNA

**Paleta:**
- Fundo: near-black (#0A0A0A) com gradient sutil para azul-noite (#0B1E2A)
- Personagens: rim light cyan (#2DD4FF) atrás, key light warm gold (#C9A84C) na frente
- Labels de papel: retângulos gold (#C9A84C) com texto preto bold
- Texto principal: branco (#FFFFFF)
- Acentos: amarelo-impact (#FFD60A) em números/preço

**Tipografia:**
- Headline topo: Impact / Anton caixa alta — estilo cartaz de filme
- Role labels: Oswald ou Condensed bold
- Character names: Montserrat Black

**Iluminação:** key light warm 3000K frontal-top vinda de um "holofote" simbólico, rim cyan 6500K forte atrás de cada personagem (heroic framing clássico de cartaz). Smoke/haze sutil ao fundo.

**Postura:** personagens em pose heróica de cartaz — braços cruzados, de lado, frente, perfil — cada um com postura diferente que sugere seu "especialidade".

**Estilo:** bold graphic novel / movie-poster illustration, painterly, dramatic shading.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed — RECOMENDADO):**
1. Top 12%: Headline em tipografia de cartaz caixa alta
2. Centro 68%: linha horizontal de 3-5 personagens em pose heróica, espaçados uniformemente, sobre fundo smoky
3. Abaixo de cada personagem: label retangular gold com "{ROLE_NAME}" e abaixo "{ROLE_BENEFIT}"
4. Bottom 20%: supporting text + preço do bundle + mini-CTA

**9:16 (ig_stories):**
- 3-4 personagens empilhados verticalmente (tipo rolling crew shot)
- Safe zones respeitadas

**16:9 (yt_masthead):** SUPORTADO. Lineup mais espaçado lateralmente, mais detalhe em cada personagem.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a heist-crew / team-lineup ad creative in {ASPECT_RATIO} aspect ratio, styled like a dramatic movie poster (Ocean's 11 / Avengers lineup energy). Bold graphic novel illustration, painterly, heroic framing.

SCENE:
{CREW_COUNT} characters standing in a horizontal line, each in a distinct heroic pose, evenly spaced across the frame. Each character represents a different role in "YOUR {BUNDLE_NAME} TEAM".

CHARACTERS (left to right):
- Character 1: "{ROLE_1_NAME}" — {ROLE_1_VISUAL_DESCRIPTION}, pose: {ROLE_1_POSE}
- Character 2: "{ROLE_2_NAME}" — {ROLE_2_VISUAL_DESCRIPTION}, pose: {ROLE_2_POSE}
- Character 3: "{ROLE_3_NAME}" — {ROLE_3_VISUAL_DESCRIPTION}, pose: {ROLE_3_POSE}
{OPTIONAL_CHAR_4}
{OPTIONAL_CHAR_5}

Each character is rendered with individuality — different hair, different wardrobe, different posture — but unified by art style, lighting, and color grade.

ENVIRONMENT:
- Near-black smoky atmospheric background #0A0A0A fading to deep navy #0B1E2A
- Subtle haze / fog at ankle level for cinematic depth
- Thin gold horizontal line beneath the figures connecting them (like a team banner)
- Minimal environmental detail — the characters ARE the focus

LIGHTING:
- Warm 3000K key light from upper front (like a spotlight) on each character's face
- Strong cyan #2DD4FF rim light behind each character outlining their silhouette
- Each character has a subtle personal accent color tied to their role: {ROLE_COLOR_NOTES}
- Volumetric haze catching the rim light

TEXT OVERLAY:
- Top (12 percent, safe zone): big headline "{HEADLINE}" in white or gold bold uppercase condensed sans-serif, poster-style
- Below each character (8 percent strip): gold rectangular banner with role name in black bold "{ROLE_N_NAME}" and smaller role benefit "{ROLE_N_BENEFIT}"
- Bottom center (10 percent): "{SUPPORTING_TEXT}" with bundle price highlighted in yellow #FFD60A
- Very bottom: "{CTA_TEXT}" in small Inter SemiBold

STYLE:
- Heroic movie poster / bold graphic novel illustration, painterly brush textures
- Premium commercial quality, high contrast, dramatic shading
- Near-black background throughout, NEVER light or white
- 3 percent film grain
- Output text in {LANGUAGE}, correct spelling mandatory
- Do not add extra unspecified characters beyond the defined crew
- Do not make it photorealistic

LAYER PRIORITY (if model must crop, keep in this order):
1. All crew members
2. Headline
3. Role labels below each character
4. Supporting text with price
5. Gold connection banner
6. Atmospheric haze

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Stack crew members vertically (top to bottom):
- Safe zones: avoid top 250 px and bottom 250 px
- Each character occupies ~20 percent of the vertical space
- Role label on the side of each character rather than below
- Headline at very top, supporting + price at very bottom
- Same heroic lighting per character

All style identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BUNDLE_NAME` | sim | — | `"Kit Longevidade Douravita"` |
| `CREW_COUNT` | sim | `"3"` | `"3"` / `"4"` / `"5"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement-bundle"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"bold"` |
| `ROLE_1_NAME` | sim | — | `"A FORÇA"` |
| `ROLE_1_VISUAL_DESCRIPTION` | sim | — | `"powerful muscular figure in deep-red uniform"` |
| `ROLE_1_POSE` | sim | — | `"arms crossed, direct gaze"` |
| `ROLE_1_BENEFIT` | sim | — | `"CREATINA — força muscular"` |
| `ROLE_2_NAME` | sim | — | `"O FOCO"` |
| `ROLE_2_VISUAL_DESCRIPTION` | sim | — | `"sharp-eyed strategist in navy outfit"` |
| `ROLE_2_POSE` | sim | — | `"analytical stance, hand on chin"` |
| `ROLE_2_BENEFIT` | sim | — | `"MULTI — clareza mental"` |
| `ROLE_3_NAME` | sim | — | `"O SONO"` |
| `ROLE_3_VISUAL_DESCRIPTION` | sim | — | `"calm figure in silver/violet robe"` |
| `ROLE_3_POSE` | sim | — | `"relaxed stance, eyes half-closed"` |
| `ROLE_3_BENEFIT` | sim | — | `"MAG+ZN — sono profundo"` |
| `ROLE_COLOR_NOTES` | sim | — | `"role 1 red, role 2 gold, role 3 violet"` |
| `HEADLINE` | sim | — | `"SEU TIME DOURAVITA"` |
| `SUPPORTING_TEXT` | sim | — | `"3 SUPLEMENTOS. 1 PREÇO. R$ 229 (DE R$ 297)"` |
| `CTA_TEXT` | sim | `"MONTAR MEU TIME"` | `"COMPRAR O KIT"` |
| `TONE` | sim | `"heroic-premium"` | `"heroic-premium"` / `"bold"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `OPTIONAL_CHAR_4` | não | — | entry for 4th char |
| `OPTIONAL_CHAR_5` | não | — | entry for 5th char |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (time):**
```
Conhece o seu novo time:

🥇 A Força (Creatina 300g) — músculo e memória.
🥈 O Foco (Multi 60 caps) — energia sem crash.
🥉 O Sono (Magnésio + Zinco) — 7h inteiras.

3 suplementos. 1 preço. Kit Longevidade Douravita por R$ 229 (economia de R$ 68).
```

**Primary Text — Variação B (direta):**
```
Ninguém aos 55+ vence sozinho.

A Creatina faz o músculo.
O Multi dá a energia.
O Magnésio devolve o sono.

Juntos, por R$ 229. Separados, sairiam R$ 297.
```

**Primary Text — Variação C (curta):**
```
Seu time de longevidade.
3 papéis. 1 preço.

Kit Douravita — R$ 229.
```

**Título do anúncio (headline):**
- A: `Seu time Douravita`
- B: `3 em 1 por R$ 229`
- C: `Monta o time aos 55+`

## Variações A/B do Formato

1. **V1 — Crew de 5:** 5 personagens em lineup mais extenso. Melhor para bundles maiores (longevity stack completo).
2. **V2 — Silhuetas em contra-luz:** personagens em silhueta escura com rim light forte, só os labels coloridos. Mais premium/misterioso.
3. **V3 — Personagens como produto personificado:** em vez de humanos em papéis, os próprios potes Douravita ganham "personagens" (rostos, poses) — mais lúdico, melhor para jovens 50+.

## Compliance (BR)

- **CDC Art. 37:** preço riscado (R$ 297) deve ser preço efetivamente praticado nos últimos 30 dias.
- **Meta Ads:** representações heroicas de suplementos devem evitar "superpoderes" explícitos — "força" é ok, "super-força" pode cair em policy.
- **ANVISA (bundle Douravita):** cada suplemento precisa dos claims permitidos individualmente. "Força muscular" para creatina, "suporte energético" para multi, "apoio ao sono" para mag+zn.

## Export Specs

- Formato: PNG (labels crispos) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `I09-{bundle-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo da marca em miniatura
- URL / short link
- Termos legais ("*preço válido até...")
- Selos regulatórios (ANVISA)
- QR code
- Ícone/seta do CTA

## Erros Comuns

1. **Personagens homogêneos demais:** se todos parecem do mesmo perfil, o "time" perde personalidade. Diversidade de postura, cor de roupa e pose é essencial.
2. **Labels pequenos:** em thumbnail, role names ilegíveis destroem o conceito. Font min 32pt equivalente.
3. **Bundle name ausente:** sem "Seu time Douravita" explícito, fica só uma ilustração. O copy verbal é o hook.
