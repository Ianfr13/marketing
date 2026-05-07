---
id: I04
template_version: 2.0
name: Race Track
category: E-Commerce & DTC
subcategory: Illustrated Scene
industry: multi
ad_type: illustrated-scene
angles: [fomo, comparison, speed, leverage]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, lead-gen, fomo, launch]
avoid_for: [premium-silencio, luxury-minimal, hot-audience-retarget]
event_tags: [launch, seasonal-fitness]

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
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — cena competitiva viola editorial" }
    - { id: taboola_feed_square,    reason: "Native — ilustração ad" }
    - { id: taboola_midarticle,     reason: "Native — não é content" }
    - { id: gdn_leaderboard,        reason: "728x90 — veículos ficam minúsculos" }
    - { id: gdn_mobile_banner,      reason: "320x50 — ilegível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — perde gap dramático" }
---

# Race Track

Cena ilustrada cinematográfica de uma pista de corrida vista lateralmente: à frente, foguetes, carros de Fórmula 1 e helicópteros voando; muito atrás, o avatar do espectador numa bicicleta vagarosa. O gap extremo entre os veículos ativa FOMO imediata — todo mundo está correndo, menos você.

## Psicologia

- **FOMO visualizado:** o cérebro aversão de perder; a distância explícita faz o "perder" virar inescapável.
- **Contraste de velocidade:** bicicleta vs foguete é leitura de meio segundo — não precisa decodificar.

## Visual DNA

**Paleta:**
- Fundo/céu: near-black (#0A0A0A) com gradient horizontal para azul-escuro profundo (#1E3A8A) no horizonte
- Pista: cinza-asfalto (#2D3748) com marcações brancas tracejadas
- Veículos à frente: dourados quentes (#C9A84C) + azul elétrico (#2DD4FF) nos escapamentos
- Bicicleta (lado errado): cinza dessaturado (#6B7280), luzes vermelhas sutis (#FF4444) piscando
- Speed lines: branco com motion blur
- Texto: branco (#FFFFFF)

**Tipografia:**
- Headline: Impact / Anton / Montserrat Black caixa alta
- Labels de veículos: sans-serif bold em gold sobre os rápidos
- Supporting: Inter SemiBold

**Iluminação:** cena noturna com headlights dos veículos criando speed lines. Motion blur sutil atrás dos rápidos, bicicleta está perfeitamente nítida (reforça lentidão). God-rays de pista vazando de lâmpadas de arena.

**Sombras:** veículos com shadow embaixo intenso por velocidade, bicicleta com shadow longa e parada.

**Motion:** speed lines radiais saindo dos veículos à frente, partículas/poeira no chão.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed — RECOMENDADO):**
1. Top 15%: Headline com gradient fade atrás
2. Centro-superior 40-50%: linha de horizonte com pista desaparecendo à direita — foguetes/carros F1/helicópteros se afastam, escalonados em profundidade
3. Centro-inferior 60-80%: bicicleta vagarosa com avatar do espectador, vista de 3/4 de trás, bem à esquerda
4. Bottom 15%: labels "VOCÊ" (na bicicleta) / "TODO MUNDO COM {PRODUCT}" (nos rápidos) + supporting

**9:16 (vertical — ig_stories, fb_stories):**
- Topo: foguetes/carros rápidos em pista vertical indo para cima
- Base: bicicleta pequena bem embaixo
- Pista tipo "estrada subindo no céu"

**16:9 (yt_masthead, gdn_billboard):** SUPORTADO. Pista lateral wide, gap ainda mais extremo (mais espaço para escalonar).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cinematic illustrated race-scene ad in {ASPECT_RATIO} aspect ratio, bold graphic novel painterly style with dynamic motion.

SCENE: A wide race track at dusk under deep blue sky #1E3A8A fading to near-black #0A0A0A.

FOREGROUND (left side, close to camera) — "YOU without {PRODUCT_NAME}":
- A single figure ({CHARACTER_DESCRIPTION}) pedaling a plain desaturated gray bicycle #6B7280, seen from 3/4 rear angle
- Rider looks slightly tired, head down, slow posture
- The bike casts a long still shadow — NO motion blur on this figure (they are slow)
- Small blinking red lights #FF4444 on the back of the bike

BACKGROUND (center and right, pulling away) — "EVERYONE with {PRODUCT_NAME}":
- A Formula-1 race car in shining gold #C9A84C with cyan-blue #2DD4FF exhaust flame, 30 meters ahead
- A helicopter lifting off just past the F1 car, same gold-and-cyan palette
- A rocket ship blasting off in the far distance with a blazing trail of fire — vanishing point near the horizon
- Each vehicle is labeled subtly on its side: "{FAST_LABEL}" in gold sans-serif
- Dramatic speed lines, motion blur, heat shimmer trailing behind each fast vehicle
- Asphalt track with tracer white dashed markings leading from the bicycle toward the vanishing point

LIGHTING:
- Night scene with warm arena lamps overhead creating god-rays
- Headlights from the fast vehicles casting bright light forward
- Subtle cyan rim light on the fast vehicles, cool pale-gray ambient on the bicyclist

TEXT OVERLAY:
- Top (15 percent, safe zone): headline "{HEADLINE}" in white bold uppercase condensed sans-serif, behind black gradient fade
- Bottom strip (15 percent): left label "{LEFT_LABEL}" (near the bicyclist) in desaturated white, right label "{RIGHT_LABEL}" (pointing at the fast vehicles) in gold. Center: "{SUPPORTING_TEXT}" in smaller Inter SemiBold

STYLE:
- Bold graphic novel / cinematic illustration, painterly brush textures
- Heavy atmospheric perspective — fast vehicles should have slight haze, implying distance and speed
- Near-black ambient background, NEVER light or white
- 3 percent film grain overlay
- Output text in {LANGUAGE}, correct spelling mandatory
- Do not add extra unspecified characters, extra text, logos or watermarks
- Do not make it photorealistic

LAYER PRIORITY (if model must crop, keep in this order):
1. Bicyclist (the viewer surrogate)
2. Fast vehicles receding into distance
3. Headline
4. Labels
5. Supporting text
6. Speed lines

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace HORIZONTAL track with a vertical track rising into the sky:
- Safe zones: avoid top 250 px and bottom 250 px
- Top (15-55 percent): rocket, helicopter, and F1 car climbing vertically, each higher than the last, heavy motion blur and speed lines
- Bottom (55-88 percent): bicyclist at base, small, slow, looking up
- Headline at very top, labels at bottom

All style and palette identical to base.
```

### Override 16:9 (YouTube Masthead / Billboard)

```
Ultra-wide horizontal track:
- Bicyclist far left
- Vehicles escalate across the full width to the right, each labeled
- Horizon line 40 percent from top
- Headline right side large, supporting text bottom-center
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"bold"` | `"bold"` / `"premium"` |
| `CHARACTER_DESCRIPTION` | sim | — | `"generic older adult figure"` |
| `FAST_LABEL` | sim | — | `"COM CREATINA"` |
| `HEADLINE` | sim | — | `"A CORRIDA NÃO ESTÁ NEM PERTO"` |
| `LEFT_LABEL` | sim | `"VOCÊ"` | `"SEM SUPORTE"` |
| `RIGHT_LABEL` | sim | — | `"COM DOURAVITA"` |
| `SUPPORTING_TEXT` | sim | — | `"NÃO FIQUE PARA TRÁS AOS 55+"` |
| `TONE` | sim | `"urgent-bold"` | `"urgent-bold"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (FOMO direta):**
```
Enquanto você ainda anda de bicicleta no cansaço, tem gente aos 55+ de moto, de carro e de foguete.

A diferença? Uma colher de creatina por dia.

Força, clareza mental e disposição em 21 dias. Ou você entra na corrida ou fica parado vendo.
```

**Primary Text — Variação B (pain):**
```
A ciência já provou: depois dos 40, o corpo perde 3-5% de massa muscular por década SEM creatina.

Enquanto isso, quem toma todo dia acelera pra frente — mais força, mais energia, mais memória.

Você vai ficar assistindo ou entra na corrida?
```

**Primary Text — Variação C (curta):**
```
Tem gente pedalando devagar no cansaço.
Tem gente em carro de F1 com creatina.

Creatina Douravita 300g — R$ 89.
Entra na corrida.
```

**Título do anúncio (headline):**
- A: `A corrida não está perto`
- B: `Todo mundo acelerou menos você`
- C: `Entra na corrida aos 55+`

## Variações A/B do Formato

1. **V1 — 3 veículos progressivos:** em vez de foguete à frente, mostre evolução (bike → carro popular → F1 → foguete). Cada estágio labelado com tempo de uso de produto.
2. **V2 — Camera POV:** câmera de primeira pessoa atrás da bicicleta, visto os foguetes se afastando. Mais imersivo.
3. **V3 — Inverso aspiracional:** personagem JÁ está no carro F1/foguete, olhando para trás para ver o "outro eu" na bicicleta se afastar. Melhor para audiência hot/retarget.

## Compliance (BR)

- **CDC Art. 37:** comparação é simbólica (velocidade), não nomeia marca concorrente. OK.
- **Meta Ads:** FOMO visual é permitido se não prometer "resultado garantido" na headline. "Não fique para trás" é aspiracional aceitável.
- **ANVISA (creatina Douravita):** creatina é suplemento permitido; benefícios funcionais (força, disposição) OK; evitar promessas médicas (cura, tratamento).

## Export Specs

- Formato: PNG (motion blur nítido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `I04-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo da marca em miniatura
- URL / short link
- Termos legais ("*consulte médico")
- Selos regulatórios (ANVISA)
- QR code
- Ícone/seta do CTA

## Erros Comuns

1. **Gap de velocidade sutil:** bicicleta vs moto não funciona — o gap precisa ser bicicleta vs foguete. Escala extrema é non-negotiable.
2. **Motion blur uniforme:** se tudo tem motion blur, nada tem. A bicicleta precisa ficar NÍTIDA para reforçar lentidão.
3. **Headline positiva demais:** o formato precisa gerar FOMO — headlines muito otimistas ("venha correr conosco") perdem o puxão emocional. Sempre incluir alguma forma de "não fique para trás".
