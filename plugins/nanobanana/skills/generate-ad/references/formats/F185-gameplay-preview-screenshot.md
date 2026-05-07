---
id: F185
template_version: 2.0
name: Gameplay Preview Screenshot
category: Mobile Apps & Games
subcategory: Game Install & Experience Preview
industry: tech
ad_type: static
angles: [preview, experiencia-real, curiosidade, imersao]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [game-install, app-discovery, experience-preview, gen-z-appeal]
avoid_for: [b2b-serious, premium-luxo, cold-audience-old-demo]
event_tags: [game-launch, event-season, tournament-push, trending]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal }
  "9:16": { pixels: "1080x1920", layout: vertical, recommended: true }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350" }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920", recommended: true }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — screenshot de game viola editorial" }
    - { id: taboola_feed_square,    reason: "Native — CTA de install é reprovado" }
    - { id: taboola_midarticle,     reason: "Native — game art é ad-like" }
    - { id: gdn_leaderboard,        reason: "728x90 — UI de game ilegível" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: gdn_large_mobile,       reason: "320x100 — espaço insuficiente" }
    - { id: fb_right_column,        reason: "Low-res — detalhes de gameplay perdem" }
---

# Gameplay Preview Screenshot

Anúncio estático com screenshot de gameplay real (ou render fiel) dominando a tela, com HUD parcialmente visível, personagem/ação central e headline curta sugerindo fantasia. Usar para mobile games, apps fitness gamificados, ou experiências interativas onde "ver = desejar".

## Psicologia

- **Transport into fantasy:** o cérebro se projeta na cena mesmo em imagem estática — gera desejo de "entrar no jogo".
- **Curiosidade por loop aberto:** mostrar ação em meio frame (explosão, pulo, reação) ativa "o que vem depois?" e motiva clique.

## Visual DNA

**Paleta (uso exato):**
- Dominante: cor do universo do game (fantasy = roxo/azul; survival = verde/marrom; neon = ciano/magenta)
- HUD elements: branco ou accent bright, estilo gaming
- Headline: branco (#FFFFFF) com contorno preto para legibilidade sobre imagem
- CTA: accent color game (vermelho, laranja quente)

**Tipografia:**
- Headline: displayface estilizada do game (Impact, Bebas, ou custom brand font) 48-64pt
- HUD labels: sans-serif monoespaçada (Orbitron, JetBrains Mono)
- Level/stat numbers: família do game
- CTA: Inter Bold caixa alta 22pt

**Iluminação da cena:** depends do universo. Cinematic lighting (god rays, dramatic contrast) ou flat cartoon (iluminação chapada estilo stylized). Particles, dust, glow — elementos de atmosfera.

**Fundo:** O screenshot É o fundo. Em volta, nada ou HUD overlay em cantos (minimapa top-right, health-bar top-left, etc). Evitar adicionar fundo extra por cima.

**Tratamento de UI overlay:** HUD parcial — só o essencial do jogo visível. Adicionar pill "JOGUE GRÁTIS" ou "INSTALE" em um canto sem cobrir a ação central.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Screenshot ocupa 100% do background
2. Top-left: mini HUD (health bar, xp bar) — 15% da área
3. Top-right: pill "JOGUE GRÁTIS" ou logo game
4. 70-85%: Headline em 2 linhas sobreposta em zona de menor ação ("Salve seu reino da invasão")
5. 85-95%: CTA pill full-width ou centralizado
6. 95-100%: Store badges (App Store + Google Play) como placeholders

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover) — RECOMMENDED:**
- Safe zones: evitar top 250px e bottom 250px
- Screenshot 100% background
- 15-25%: HUD + pill "JOGUE GRÁTIS"
- 50-75%: Ação central do gameplay (centralizada intencionalmente)
- 75-88%: Headline em 2-3 linhas
- 88-95%: CTA pill full-width
- 95-100%: Store badges

**16:9 (wide — yt_masthead):** SUPORTADO. Screenshot cinemascope, headline à esquerda, CTA à direita sobre a imagem. Funciona bem para masthead de games cinematográficos.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Gameplay Preview Screenshot ad in {ASPECT_RATIO} aspect ratio for mobile game "{GAME_NAME}".

COMPOSITION (gameplay-dominant layout):
- Full-bleed background: photorealistic or stylized in-game scene of "{GAMEPLAY_SCENE_DESC}", dramatic cinematic lighting, {GAME_UNIVERSE_PALETTE}, rich detail, mid-action frame capturing a dynamic moment with particles/dust/energy trails
- Top-left corner (0-20% width): mini HUD with health bar and XP bar in {HUD_STYLE} style, semi-transparent dark overlay for legibility
- Top-right corner: small pill "JOGUE GRÁTIS" in bold white uppercase on dark transparent background, plus small game logo wordmark "{GAME_NAME}"
- Lower third (68-85%): headline "{HEADLINE}" in bold display font 56pt, white #FFFFFF with 4px black stroke for legibility, max 8 words, centered
- 86-94%: solid CTA pill "{CTA_TEXT}" in {CTA_COLOR} with white bold uppercase text, subtle 2px dark border
- 95-100%: two rectangular placeholders for App Store and Google Play badges, side by side

STYLE:
- Mobile game marketing aesthetic, think Clash Royale / Genshin Impact ad creatives
- Gameplay scene is cinematic hero — everything else sits on top as HUD
- Dynamic frame: mid-action, not static pose
- All text with correct spelling mandatory
- Mobile-first legibility despite busy background via text stroke
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Gameplay scene action
2. Headline
3. CTA button
4. HUD elements
5. Store badges

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical full-bleed:
- Safe zones: avoid top 250px and bottom 250px
- Full background: same gameplay scene reframed vertically, action centered vertically
- 15-25%: HUD top-left + JOGUE GRÁTIS pill top-right
- 50-75%: Main gameplay action visible in this zone (hero frame positioning)
- 75-88%: Headline in 2-3 lines with black stroke
- 88-95%: CTA pill full-width
- 95-100%: Store badges side by side

Keep palette, lighting, HUD style identical to base.
```

### Override 16:9 (Masthead)

```
Replace COMPOSITION with cinemascope layout:
- Full-bleed gameplay scene reframed ultra-wide
- HUD in top corners, smaller
- Headline positioned on left third, vertical-centered, larger
- CTA button on right third, vertical-centered
- Store badges bottom-right corner

Keep palette and lighting identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `GAME_NAME` | sim | — | `"Longevity Quest"` |
| `PRODUCT_CATEGORY` | sim | — | `"mobile-game"` (mobile-game / gamified-fitness / gamified-app) |
| `PRODUCT_STYLE` | sim | `"fantasy"` | `"fantasy"` / `"survival"` / `"neon-sci-fi"` / `"cartoon"` |
| `GAMEPLAY_SCENE_DESC` | sim | — | `"heroic character with gold armor raising a glowing potion bottle, defeating aging shadow creatures in a vibrant nature arena, particles of golden energy"` |
| `GAME_UNIVERSE_PALETTE` | sim | — | `"warm gold and emerald green with deep indigo sky"` |
| `HUD_STYLE` | não | `"modern gaming"` | `"retro-arcade"` / `"minimal"` / `"sci-fi hexagon"` |
| `HEADLINE` | sim | — | `"Jogue. Desbloqueie. Viva mais."` |
| `CTA_TEXT` | sim | `"JOGAR GRÁTIS"` | `"INSTALAR AGORA"` |
| `CTA_COLOR` | não | `"#E94560"` | `"#F59E0B"` |
| `TONE` | sim | `"epic"` | `"epic"` / `"playful"` / `"mysterious"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"9:16"` | `"9:16"` / `"4:5"` / `"1:1"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (intriga):**
```
E se treinar e tomar a suplementação virasse um jogo?

Longevity Quest é o app da Douravita que te dá XP por cada treino, cada dose de creatina, cada copo de água.

Grátis. iOS e Android.
```

**Primary Text — Variação B (gamer direto):**
```
Missões diárias. XP por hábito. Chefões semanais (sim, perder peso é um boss fight real).

Longevity Quest tá no ar — baixa grátis e começa o teu run.
```

**Primary Text — Variação C (55+ sério):**
```
Sabemos: app de saúde fica chato no dia 7. Por isso a gente gamificou: você ganha XP, sobe de nível e vê progresso real.

Longevity Quest é pra quem cansa de app genérico.
```

**Título do anúncio (headline):**
- A: `Longevity Quest — grátis`
- B: `Saúde que vira game`
- C: `Baixe. Jogue. Viva mais.`

## Variações A/B do Formato

1. **V1 — Split Character:** metade da tela é close-up do personagem, outra metade é cena de ação. Mais editorial, menor CTR mas time-on-ad alto.
2. **V2 — UI Real Screenshot:** usar screenshot real do game ao invés de render estilizado. Mais honesto, transmite fidelidade. Exige o asset real.
3. **V3 — Cinematic Blur:** desfocar o fundo (bokeh) destacando só o personagem/ação. Mais "poster" que gameplay puro. Funciona para games narrativos.

## Compliance (BR)

- **CDC Art. 37:** screenshot precisa representar o gameplay real ("imagens meramente ilustrativas" exige disclaimer). Se render é estilizado acima da realidade, marcar isso.
- **Meta Ads:** games passam fácil; cuidado com claims "transforma sua vida" sem disclaimer de entretenimento.
- **Saúde (Douravita):** se gamificado com saúde, não pode prometer resultado clínico. Posicionar como motivação/adesão.

## Export Specs

- Formato: JPG 90% preferível (imagem rica preenche melhor em JPG); PNG se UI crisp for crítica (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F185-{game-slug}-{scene-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Screenshot real do game (substituir render se disponível)
- Badges App Store e Google Play oficiais em SVG
- Logo oficial do game em vetor
- QR code pros deep-links
- Fine print ("*imagens meramente ilustrativas do gameplay")
- URL / short link

## Erros Comuns

1. **Cena estática sem ação:** personagem parado = anúncio morto. Sempre mid-action ou mid-react.
2. **Texto sobre fundo caótico:** sem stroke/background behind text, a headline vira ruído. Usar stroke preto 4px no headline sempre.
3. **Gameplay embellishment exagerado:** render "melhor que o jogo real" gera reviews negativas após instalação. Manter fidelidade alta.
