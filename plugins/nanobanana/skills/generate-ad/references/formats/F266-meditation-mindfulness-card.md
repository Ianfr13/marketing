---
id: F266
template_version: 2.0
name: Meditation / Mindfulness Card
category: Saúde
subcategory: Mental Wellness & Mindfulness
industry: health
ad_type: static
angles: [calma, anti-ansiedade, pausa, bem-estar-mental, sono]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [app-install, lead-gen, brand-awareness, retargeting-warm]
avoid_for: [urgência-agressiva, bofu-direct-sale, promo-liquidation]
event_tags: [mental-health-awareness, january-reset, back-to-work, detox]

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
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_square,  name: "Taboola Feed Square",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_midarticle,   name: "Taboola Mid-Article",   aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumbnail", aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: yt_masthead,         reason: "16:9 suportado em Taboola, mas masthead pede hierarquia promocional mais forte" }
    - { id: gdn_leaderboard,     reason: "728x90 — estético minimalista vira ilegível em banner pequeno" }
    - { id: gdn_mobile_banner,   reason: "320x50 — sem espaço para respiro visual do formato" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem" }
    - { id: fb_right_column,     reason: "Low-res desktop — paleta suave perde sutileza" }
---

# Meditation / Mindfulness Card

Anúncio estático minimalista e sereno — paleta pastel, fotografia serena ou ilustração de pessoa em posição de pausa, tipografia leve, muito whitespace. O produto/app aparece discreto ao fundo. Usar para audiência que procura alívio de ansiedade, sono ruim ou burnout — o visual "já acalma antes de ler". O contraste com o resto do feed (agressivo, saturado) é a principal vantagem competitiva do formato.

## Psicologia

- **Contraste de estímulo no feed:** scroll cheio de CTAs e cores vibrantes — um card calmo pastel é anomalia que retém atenção por 0.8-1.2s extra (neurociência: dopamine refresh).
- **Promessa de alívio emocional:** audiência com ansiedade/burnout processa o visual como "aqui tem algo que pode me acalmar" — reciprocidade pré-click, conversão maior em mofu.

## Visual DNA

**Paleta (uso exato):**
- Fundo: creme suave (#FAF5EF), rosa-pó (#FCE7F3), lavanda (#E0E7FF) ou verde-sálvia (#D1FAE5)
- Accent primário: azul-lavanda profundo (#6366F1) ou terracota suave (#C2410C)
- Texto principal: cinza-azulado escuro (#1E293B)
- Texto secundário: cinza neutro (#64748B)
- CTA: texto escuro sobre fundo levemente mais escuro que o fundo (tonal), sem vermelho/amarelo

**Tipografia:**
- Headline: serif leve (Libre Caslon, Cormorant Garamond) 36-44pt caixa baixa — sinaliza contemplação
- Subheadline: Inter Regular 18-20pt
- CTA: Inter Medium 20pt caixa baixa (sem caixa alta agressiva)

**Iluminação:** natural soft — luz difusa de janela, golden hour (5500-6500K). Se houver pessoa, iluminação janela lateral suave, highlights minimal. Drop shadows muito sutis (blur 60px, opacidade 8%). Nenhum high-contrast. Toda aparência "editorial wellness magazine".

**Fundo:** gradiente muito suave (2 tons próximos) ou textura linen/papel muito discreta. Pode incluir elemento botânico minimalista (folha única, pedra zen, flor isolada) em canto.

**Saturação:** extremamente dessaturada — quase monocromática. O accent único (app icon, CTA) é o ponto de saturação. Tudo mais vive numa paleta de -30% saturação vs normal.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 25%: muito whitespace, pequena linha decorativa ou pedra zen à esquerda
2. Centro-esquerda (40% largura): Headline serif em 2-3 linhas ("Respire. Sua noite pede mais calma do que café.")
3. Centro-direita (40% largura): foto ou ilustração de mulher 50+ meditando em luz de janela, ou mockup sutil de app com tela de meditação
4. Sem badge promocional — remove qualquer elemento "comercial"
5. Base 15%: CTA tonal caixa baixa "começar com 5 minutos" + setinha sutil

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 20%: muito whitespace, elemento botânico/zen pequeno centralizado
- 20-50%: Foto ou ilustração de pessoa em pausa, luz de janela
- 50-75%: Headline serif centralizado caixa baixa
- 75-90%: CTA tonal caixa baixa "começar com 5 minutos"
- 90-100%: micro-copy "Grátis por 7 dias"

**16:9 (Taboola mid-article 1200x628):**
- Layout wide editorial: foto à esquerda (50%), texto serif à direita (50%)
- Headline serif em caixa baixa, 2 linhas
- CTA tonal discreto no canto inferior direito
- Paleta e iluminação idênticas

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a serene minimalist mindfulness ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: soft cream #FAF5EF with very subtle linen texture at 2% opacity, generous whitespace
- Top-left corner area: single minimalist decorative element — a small ink-line drawing of a single botanical leaf or a stacked zen stone, soft gray
- Left-center (40% width): headline "{HEADLINE}" in Cormorant Garamond or Libre Caslon serif lowercase, dark slate #1E293B, three lines maximum, loose line-height, editorial feel
- Right-center (40% width): a photorealistic image of {HERO_SUBJECT}, natural soft window light from the right at warm 5500K, minimal contrast, pastel color grading, editorial wellness magazine aesthetic
- No promotional badge, no urgency elements, no price
- Bottom (15% height): simple tonal CTA in lowercase Inter Medium "{CTA_TEXT}" in dark slate, with a tiny arrow-right glyph, no button background, just tonal text

STYLE:
- Editorial wellness magazine aesthetic, Kinfolk / Calm-app visual language
- Extremely desaturated palette, -30% saturation from normal
- All typography solid flat colors with correct spelling mandatory
- Only the hero subject photograph has photographic lighting — text is flat
- Soft diffuse window light, no hard shadows anywhere
- Slow, breathing, spacious composition
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Hero subject photograph
2. Headline serif text
3. CTA tonal line
4. Botanical decorative element
5. Whitespace (preserve breathing room)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): generous whitespace with a single small centered botanical line element
- Upper-middle (25-50%): Photorealistic hero subject of {HERO_SUBJECT} centered, soft natural window light, pastel grade
- Middle (50-75%): Headline "{HEADLINE}" centered, Cormorant Garamond serif lowercase, dark slate, three lines
- Lower (75-90%): Tonal CTA "{CTA_TEXT}" lowercase, centered
- Bottom (90-100%): micro-copy "Grátis por 7 dias" small gray

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (Taboola wide)

```
Replace COMPOSITION with horizontal split layout:
- Left half (50%): photorealistic hero subject {HERO_SUBJECT} with soft window light
- Right half (50%): headline "{HEADLINE}" in serif lowercase, centered vertically, dark slate text
- Bottom-right corner: tonal CTA "{CTA_TEXT}" with arrow glyph

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita Calma"` / `"Calm"` |
| `PRODUCT_CATEGORY` | sim | `"wellness-app"` | `"wellness-app"` / `"supplement"` / `"meditation-course"` |
| `PRODUCT_STYLE` | sim | `"serene-editorial"` | `"serene-editorial"` / `"spa-minimal"` / `"japandi"` |
| `HEADLINE` | sim | — | `"Respire. Sua noite pede\nmais calma do que café."` |
| `HERO_SUBJECT` | sim | — | `"woman in her late 50s with silver hair, eyes closed, sitting by a window with soft morning light, wearing neutral linen"` |
| `TONE` | sim | `"contemplativo"` | `"contemplativo"` / `"gentle-invitation"` / `"poetic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"começar com 5 minutos"` | `"experimentar grátis"` / `"respirar agora"` |
| `BACKGROUND_TONE` | não | `"cream"` | `"cream"` / `"blush"` / `"lavender"` / `"sage"` |
| `DECORATIVE_ELEMENT` | não | `"botanical-leaf"` | `"zen-stone"` / `"feather"` / `"moon-crescent"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `ACCENT_COLOR` | não | `"#6366F1"` | `"#C2410C"` (terracota) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (contemplativa):**
```
Quando foi a última vez que você dormiu a noite toda?

O magnésio treonato cruza a barreira cerebral e ajuda o sistema nervoso a desacelerar — sem deixar você grogue de manhã.

✨ Feito para 55+ que acordam 3h da manhã sem motivo
🌙 1 cápsula 30 min antes de dormir
☁️ Testado em laboratório brasileiro

Vamos tentar 7 noites?
```

**Primary Text — Variação B (histórica pessoal):**
```
"Eu achava que dormir mal depois dos 50 era normal."

— Regina, 58, professora aposentada. Começou magnésio treonato faz 6 semanas. Agora acorda às 6h já descansada.

Não é milagre. É mineral que 82% dos brasileiros não consome em quantidade suficiente.
```

**Primary Text — Variação C (poética):**
```
O corpo sabe a hora de parar.

A mente, às vezes, esquece.

Douravita Magnésio Sereno. 1 cápsula. 30 minutos antes de apagar a luz.
```

**Título do anúncio (headline):**
- A: `Dormir a noite toda`
- B: `Magnésio pra noite`
- C: `Sua noite merece mais`

## Variações A/B do Formato

1. **V1 — Paleta Blush:** fundo rosa-pó #FCE7F3, accent terracota. Percepção "feminine wellness", performa melhor em audiência mulher 45+ interessada em autocuidado.
2. **V2 — Japandi Moon:** fundo creme com lua crescente ilustrada em gradiente azul-noite; foto substituída por natureza-morta (xícara + livro + cobertor). Mais abstrato, menos "product".
3. **V3 — Ilustração hero:** substitua fotografia por ilustração em linha única estilo hand-drawn (mulher em posição de meditação). Mais seguro em compliance (sem "before/after corporal") e mais barato de variar A/B.

## Compliance (BR)

- **CDC Art. 37:** promessas de "dormir melhor" ou "menos ansiedade" precisam ser ancoradas em mecanismo de ação do ingrediente (ex: magnésio + relaxamento muscular), não em promessa vaga.
- **Meta Ads:** políticas de saúde proíbem linguagem clínica direta ("cura insônia", "trata ansiedade"). Usar "ajuda a relaxar", "sensação de calma".
- **ANVISA:** suplemento não trata doença. Incluir disclaimer no PDF de venda, não na criativa.
- **Termos sensíveis:** evitar "depressão", "pânico", "ansiedade severa" — ativa filtro de moderação de saúde mental da Meta.

## Export Specs

- Formato: PNG (preferido, preserva sutileza pastel) — evitar JPG pesado por artifact em áreas flat
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F266-{produto-slug}-{tone}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Logo da marca (adicionar discreto no rodapé em Figma)
- QR code
- Termos legais
- Selos ANVISA / CRN
- URL curta
- Ícones de store (App Store / Google Play) — se for app

## Erros Comuns

1. **Saturação alta:** se o fundo ou a foto estão saturados como um ad promocional normal, o contraste-no-feed (principal ativo do formato) desaparece. Dessaturar agressivamente.
2. **CTA em botão agressivo:** botão amarelo/vermelho arruína o tom serene. CTA precisa ser tonal, caixa baixa, como se fosse convite literário.
3. **Texto demais:** o formato vive de whitespace. Mais de 15 palavras no frame mata a promessa visual de "calma". Cortar até caber em 3 linhas.
