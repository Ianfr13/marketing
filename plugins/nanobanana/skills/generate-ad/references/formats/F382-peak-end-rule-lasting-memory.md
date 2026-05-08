---
id: F382
template_version: 2.0
name: Peak-End Rule / Lasting Memory
category: Lifestyle
subcategory: Brand & Storytelling
industry: multi
ad_type: static
angles: [memoria, climax, narrativa, emocao]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, recall, emotional-anchor, storytelling]
avoid_for: [conversao-imediata, bofu-agressivo, b2b-enterprise]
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
    - { id: meta_audience_network, name: "Meta Audience Network",  aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_feed_square,   name: "Taboola Square",         aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: yt_masthead,           reason: "Wide dilui o momento de pico" }
    - { id: gdn_leaderboard,       reason: "728x90 — clímax exige resolução" }
    - { id: gdn_mobile_banner,     reason: "320x50 — micro-momento ilegível" }
    - { id: gdn_large_mobile,      reason: "320x100 — idem" }
    - { id: fb_right_column,       reason: "Thumbnail mata emoção do pico" }
funnel_stage_primary: tofu
---

# Peak-End Rule / Lasting Memory

Anúncio que captura o momento de PICO emocional de uma experiência — o instante mais intenso — ou o FIM dela, pois são esses dois momentos que o cérebro grava na memória (regra de Kahneman). Ideal para branding e recall.

## Psicologia

- **Peak-end rule:** memória de uma experiência é formada pelo momento mais intenso + momento final; retratar um desses cria âncora duradoura.
- **Efeito Von Restorff:** clímax emocional destoa do feed cinzento — cérebro marca como evento importante.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente cinematográfico (azul profundo #0F2027 → teal #2C5364) ou dourado magic hour (#FF6B35 → #F7931E)
- Destaque: branco puro #FFFFFF no sujeito principal (luz volumétrica)
- Produto/acento: cor de marca dessaturada para não competir com pico
- Texto: serif editorial, dourado #D4AF37 ou branco

**Tipografia:**
- Headline: Serif (Playfair Display, Cormorant Garamond) — carrega peso de "momento"
- Body: Inter Light
- Tamanho: 40-56pt, respirando

**Iluminação:** dramática com backlight / rim light forte, criando silhueta parcial. Luz volumétrica (god rays) opcional — 15% opacidade. Sombras longas blur 30px, opacidade 40%.

**Sombras:** direcionais de 60°, pretas profundas. Fundo com 4% grain para cinema feel.

**Saturação:** média-alta no sujeito, baixa no fundo — contraste cria o "pico".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Cena de clímax: sujeito em ápice emocional (braços no alto pós-corrida, abraço final, pôr-do-sol contemplado)
2. Sujeito 40-50% do frame, rim light forte
3. Fundo cinematográfico com leading lines convergindo
4. Headline em 1-2 linhas no quadrante oposto — frase de "memória" ("A manhã que tudo voltou.")
5. Logo discreto bottom-right
6. Produto ausente ou extremamente sutil (pote ao fundo, copo na mão)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: topo 250px, base 250px
- 15-75%: composição vertical com sujeito centralizado em momento-pico
- 75-85%: headline serif centralizado
- 85-92%: logo

**16:9:** NÃO SUPORTADO. Wide dispersa a concentração emocional do pico. Use formato específico F390 (Story-Driven) para wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a peak-moment cinematic ad in {ASPECT_RATIO} aspect ratio capturing the climactic instant of {EXPERIENCE_DESCRIPTION} associated with {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Subject: {SUBJECT_DESCRIPTION} captured in peak emotional instant ({PEAK_MOMENT}) — arms raised post-run, final embrace at dawn, quiet contemplation at sunset — occupying 45% of frame
- Rim light / backlight dominant: strong warm or cool edge-light outlining subject silhouette, Roger Deakins cinematography reference
- Background: cinematic gradient {BG_GRADIENT}, leading lines converging to subject, 4% film grain for cinema feel, optional subtle volumetric god rays at 15% opacity
- Foreground bokeh or atmospheric particles for depth
- Quadrant opposite subject: serif headline "{HEADLINE}" in Playfair Display style, soft cream or gold color, max 2 lines, breathing space around
- Bottom-right: brand mark "{BRAND_NAME}" small in 6% width, muted tone
- Product, if present: {PRODUCT_HERO_VISUAL} as incidental detail — cup in hand, jar in background, never hero

STYLE:
- Cinematic documentary photography, Deakins / Chivo aesthetic, 2.39:1 feel cropped to {ASPECT_RATIO}
- High dynamic range but painterly, Kodak Vision3 500T color palette
- Zero advertising polish — this must feel like a memory, not a campaign
- All text elements use solid flat colors with correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Subject silhouette at peak moment
2. Rim light
3. Headline
4. Brand mark
5. Product cue (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-75% of frame: vertical cinematic composition, subject in {PEAK_MOMENT}, rim light preserved
- 75-85%: serif headline centered, max 2 lines
- 85-90%: brand mark centered
Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Multivitamínico Douravita"` |
| `PRODUCT_HERO_VISUAL` | não | — | `"amber jar on bedside table"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` |
| `SUBJECT_DESCRIPTION` | sim | — | `"Brazilian woman 58 jogging along coastal path"` |
| `EXPERIENCE_DESCRIPTION` | sim | — | `"first run after long recovery"` |
| `PEAK_MOMENT` | sim | — | `"arms raised at summit, golden hour, tears of joy"` |
| `BG_GRADIENT` | sim | — | `"deep teal #0F2027 to warm orange #FF6B35"` |
| `HEADLINE` | sim | — | `"A manhã que tudo voltou."` |
| `BRAND_NAME` | sim | `"Douravita"` | `"Douravita"` |
| `TONE` | sim | `"cinematic"` | `"cinematic"` / `"contemplative"` / `"triumphant"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (narrativa):**
```
Seu José voltou a andar no morro depois de 18 meses parado.

Hoje ele subiu sem parar pra descansar. Sentou no banco de cima e chorou um pouco.

A gente formula pra esses dias.

Coenzima Q10 Douravita.
```

**Primary Text — Variação B (metáfora):**
```
Algumas manhãs ficam.

A primeira que você acorda sem dor.
A primeira que o neto pede colo e você pega sem pensar.
A primeira que o corpo obedece de novo.

Douravita — formulada pra essas.
```

**Primary Text — Variação C (curta):**
```
Não é sobre voltar a ter 30.
É sobre voltar a ter o SEU corpo inteiro.

Douravita.
```

**Título do anúncio (headline):**
- A: `A manhã que tudo voltou`
- B: `Dois anos depois, a vista`
- C: `Douravita — pra esses dias`

## Variações A/B do Formato

1. **V1 — End moment em vez de peak:** cena do final tranquilo da experiência (sujeito sentado, olhos fechados, pós-esforço). Menos épico, mais memorável para públicos introspectivos.
2. **V2 — Silhueta total:** sujeito completamente em silhueta contra backlight, zero detalhe de rosto. Headline carrega mais peso. Ótimo para targeting amplo.
3. **V3 — Black & white high-contrast:** remove cor, intensifica pico via luz e sombra. Aspecto documentário premium.

## Compliance (BR)

- **CDC Art. 37:** não criar expectativa irreal (headline "nunca mais sentir dor" é enganosa).
- **Meta Ads:** cenas emocionais de recuperação médica podem exigir disclaimer se implicarem tratamento.
- **ANVISA:** suplemento não pode ser retratado como causador único da recuperação.

## Export Specs

- Formato: JPG 90% (preferido para cinematografia) ou PNG
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F382-{produto-slug}-{variante}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo refinado final
- URL / short link
- Selos regulatórios (ANVISA)
- Termos legais / disclaimer
- QR code
- Botão CTA com seta

## Erros Comuns

1. **Pico genérico:** "pessoa sorrindo com produto" não é pico — é stock photo. Pico exige especificidade narrativa (primeiro passo, último abraço, vista depois da subida).
2. **Texto que explica:** se o headline descreve a cena, quebra a memória. Use elipse ("A manhã que tudo voltou" em vez de "Recupere energia com Douravita").
3. **Produto no pico:** se o produto aparece no centro do clímax, vira product shot e destrói âncora emocional. Produto é detalhe periférico ou ausente.
