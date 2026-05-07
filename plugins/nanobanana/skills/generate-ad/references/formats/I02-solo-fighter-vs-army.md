---
id: I02
template_version: 2.0
name: Solo Fighter vs Army
category: E-Commerce & DTC
subcategory: Illustrated Scene
industry: multi
ad_type: illustrated-scene
angles: [pain-point, aspirational, fomo, leverage]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, lead-gen, bundle-offer, community]
avoid_for: [flash-sale, single-sku-basic, premium-luxury-minimal]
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
    - { id: taboola_feed_thumbnail, reason: "Native — cena de batalha não é editorial" }
    - { id: taboola_feed_square,    reason: "Native — ilustração forte parece ad, não content" }
    - { id: taboola_midarticle,     reason: "Native — viola formato editorial" }
    - { id: yt_masthead,            reason: "16:9 — o contraste de escala depende de composição 4:5 ou 9:16" }
    - { id: gdn_leaderboard,        reason: "728x90 — impossível ler o exército em estreito" }
    - { id: gdn_mobile_banner,      reason: "320x50 — detalhamento ilegível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res — perde detalhamento do exército" }
---

# Solo Fighter vs Army

Cena ilustrada épica mostrando dois lados lado a lado: à esquerda, uma única pessoa exausta enfrentando uma hydra/monte de tarefas; à direita, a mesma pessoa relaxada comandando um exército de ajudantes (robôs, soldados, agentes). O contraste de escala IS a mensagem — leverage visualizado.

## Psicologia

- **Contraste de escala como narrativa:** o cérebro lê 1 vs 20 em milissegundos; a assimetria comunica "alavancagem" mais rápido que qualquer headline.
- **Aversão à fadiga:** o lado esquerdo ativa identificação imediata com exaustão cotidiana; o direito ativa desejo por descanso sem perder produtividade.

## Visual DNA

**Paleta:**
- Fundo: near-black (#0A0A0A) com gradient sutil para azul-petróleo (#0B1E2A) na transição entre os lados
- Lado esquerdo (struggle): tons dessaturados, cinza-frio (#4A5568), vermelho-sangue sutil (#7B1818) nos inimigos
- Lado direito (abundance): dourado quente (#C9A84C) e azul elétrico (#2DD4FF) nos ajudantes
- Personagem: mesma figura em ambos os lados, roupa neutra escura
- Texto: branco puro (#FFFFFF)

**Tipografia:**
- Headline top: sans-serif ultra-bold condensada (Anton, Impact, Montserrat Black)
- Labels de lado ("SOZINHO" / "COM {PRODUCT}"): sans-serif caixa alta, gold nos labels do lado direito
- Supporting: Inter SemiBold

**Iluminação:** lado esquerdo com luz fria (5500K) top-down dura, criando sombras longas e duras no personagem cansado. Lado direito com luz dourada quente (3000K) vinda do alto com god-rays, ajudantes com rim light sutil em cyan. Divisor central com glow vertical sutil.

**Sombras:** personagem esquerdo projeta sombra comprida para trás (abatido); direito projeta sombra curta (confiante). Blur 10px, 40% opacidade.

**Textura:** brush strokes pintados visíveis, leve grain 3% para textura editorial.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**
1. Top 12%: Headline caixa alta com gradient fade preto atrás
2. Divisor vertical sutil no centro (50/50)
3. Esquerda 50%: personagem sozinho em pé, postura curvada/cansada, enfrentando uma "hydra" de tarefas (monstros pequenos, ícones de tarefa, papelada voando)
4. Direita 50%: mesma pessoa em pé ereta, postura confiante, atrás dela um exército de 15-20 ajudantes em formação (robôs/soldados/assistentes)
5. Faixa inferior (12%): labels "SOZINHO" à esquerda, "COM {PRODUCT_NAME}" à direita, supporting text centralizado

**9:16 (vertical — ig_stories, fb_stories):**
- Top 15%: Headline
- 15-55%: "Sozinho" ocupa metade superior — personagem pequeno cercado de tarefas
- 55-90%: "Com {PRODUCT}" ocupa metade inferior — personagem confiante com exército ao fundo
- Safe zones: top 250px / bottom 250px

**16:9:** NÃO SUPORTADO. A divisão 50/50 vertical quebra em wide. Usar formato I10 (Classroom) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cinematic illustrated ad creative in {ASPECT_RATIO} aspect ratio, bold graphic novel painterly style with epic scale contrast.

SPLIT-SCREEN SCENE (50/50 vertical split with subtle glowing divider line in the center):

LEFT HALF — "The old way, alone":
- Near-black environment #0A0A0A with cold desaturated gray-blue ambient
- One exhausted figure ({CHARACTER_DESCRIPTION}) standing slightly hunched in the foreground, fatigued posture, dark circles under eyes visible even in illustration
- Surrounding the figure: a chaotic swarm of small menacing entities representing the pain point — flying papers, small monsters, tangled wires, glowing red notification bubbles, clock icons — crowding in from all sides
- Harsh cold blue-gray top-down lighting, long hard shadows, color temperature 5500K
- The figure is fighting alone — sword raised, shoulders drooping

RIGHT HALF — "With {PRODUCT_NAME}":
- Same figure, now standing tall in confident heroic posture, relaxed shoulders, subtle smile
- Behind the figure: an ARMY of 15 to 20 helpers in organized formation receding into depth — can be {ARMY_TYPE} (soldiers, robots, glowing agents, knights)
- Warm golden lighting from above #C9A84C with visible god-rays, cyan rim light #2DD4FF outlining the helpers
- Product {PRODUCT_HERO_VISUAL} glowing in the figure's hand or floating beside them as the source of the army
- The scale contrast must be DRAMATIC — left side one vs many tasks, right side one commanding many

DIVIDER:
- Thin vertical glowing line down the exact center of the image, soft gold-to-cyan gradient, subtle lens-flare where it meets the horizon

TEXT OVERLAY:
- Top (12 percent of image height, safe zone): headline "{HEADLINE}" in white bold uppercase condensed sans-serif, with black gradient fade behind so text stays legible
- Bottom strip (12 percent): left label "{LEFT_LABEL}" in desaturated white, right label "{RIGHT_LABEL}" in gold #C9A84C. Center: "{SUPPORTING_TEXT}" in smaller Inter SemiBold white

STYLE:
- Bold graphic novel / epic illustration, painterly brush textures visible
- High contrast, 3 percent film grain overlay
- Dark near-black background throughout, NEVER light or white
- The LEFT half must feel genuinely exhausting (cold, crowded, burdensome), the RIGHT half genuinely empowering (warm, spacious, commanding)
- Output text in {LANGUAGE}, correct spelling mandatory
- Do not add extra unspecified characters, extra text, logos or watermarks
- Do not make it photorealistic or stock-photo-like

LAYER PRIORITY (if model must crop, keep in this order):
1. Both versions of the character (same face on both sides)
2. The task swarm on the left vs the army on the right
3. Headline
4. Labels
5. Product visual
6. Supporting text

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace SPLIT-SCREEN with vertical stack layout:
- Safe zones: avoid top 250 px and bottom 250 px
- Top area (15-25 percent): Headline "{HEADLINE}" white bold uppercase
- Upper half (25-55 percent): "Alone" state — exhausted figure surrounded by chaos, cold lighting
- Lower half (55-88 percent): "With {PRODUCT_NAME}" state — confident figure with army of helpers receding into warm golden depth
- Horizontal glowing divider line between the two halves at 55 percent
- Bottom (88-95 percent): Labels side-by-side, supporting text centered

All style, palette, lighting, typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Multivitamínico Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"amber glass bottle with gold cap, 60 caps"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"bold"` / `"editorial"` |
| `CHARACTER_DESCRIPTION` | sim | — | `"man in his late 50s, gray hair, casual sweatshirt"` |
| `ARMY_TYPE` | sim | `"glowing golden helpers"` | `"robotic assistants"` / `"medieval knights"` |
| `HEADLINE` | sim | — | `"PARE DE LUTAR SOZINHO"` |
| `LEFT_LABEL` | sim | `"SOZINHO"` | `"ANTES"` |
| `RIGHT_LABEL` | sim | — | `"COM DOURAVITA"` |
| `SUPPORTING_TEXT` | sim | — | `"ENERGIA, IMUNIDADE E FOCO EM 1 CÁPSULA"` |
| `TONE` | sim | `"epic-empowering"` | `"epic-empowering"` / `"serious"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (empatia + solução):**
```
Aos 55+ você acorda, toma café e já começa a luta do dia.

Só que seu corpo não tem mais o mesmo time de trás dando suporte. B12, magnésio, zinco, D3… tudo caindo.

Multivitamínico Douravita coloca 27 nutrientes do seu lado. Você para de lutar sozinho.
```

**Primary Text — Variação B (direta):**
```
Ninguém deveria enfrentar o cansaço aos 55 com as próprias mãos.

1 cápsula por dia. 27 nutrientes. Um time inteiro trabalhando por você, enquanto você foca no que importa.
```

**Primary Text — Variação C (curiosidade):**
```
Tem gente aos 55 enfrentando o dia sozinho.
Tem gente aos 55 com 27 aliados trabalhando junto.

Qual você quer ser amanhã de manhã?
```

**Título do anúncio (headline):**
- A: `Pare de lutar sozinho`
- B: `27 aliados em 1 cápsula`
- C: `Você vs você com Douravita`

## Variações A/B do Formato

1. **V1 — Exército maior:** aumente o exército direito para 30+ figuras, criando sensação de massa. Melhor para produtos com muitos benefícios/ingredientes.
2. **V2 — Hero em primeiro plano com exército atrás:** câmera mais próxima, personagem dominando 50% do frame direito, exército em silhueta atrás. Mais heroico, menos "informacional".
3. **V3 — Esquerda vazia, direita cheia:** em vez de tarefas caóticas à esquerda, deixe o personagem sozinho em fundo preto com 1 sombra ameaçadora. À direita, o exército. Mais premium/minimalista.

## Compliance (BR)

- **CDC Art. 37:** evitar comparação direta com marcas concorrentes — o "sozinho" é estado genérico, não ataque a competidor.
- **Meta Ads:** a palavra "lutar" + cena de batalha pode trigger content-policy se usar armas muito explícitas. Preferir espadas estilizadas ou simplesmente postura de resistência.
- **ANVISA (suplemento Douravita):** não prometer "cura" ou "tratamento" na headline. "Energia", "imunidade", "disposição" são aceitos como benefícios funcionais.

## Export Specs

- Formato: PNG (texto crisp) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `I02-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo da marca em miniatura (canto inferior)
- URL ou short link
- Termos legais ("*consulte um médico")
- Selos regulatórios (ANVISA)
- QR code
- Ícone/seta do CTA final

## Erros Comuns

1. **Contraste de escala fraco:** se o exército à direita tem apenas 4-5 figuras, o impacto visual morre. Mínimo 15 figuras visíveis.
2. **Personagem diferente nos dois lados:** o modelo tende a gerar pessoas diferentes. Forçar "same face, same character, same outfit" no prompt.
3. **Lado direito igual ao esquerdo em tom:** se ambos os lados ficam na mesma paleta, a transformação não lê. Fria-esquerda + quente-direita é non-negotiable.
