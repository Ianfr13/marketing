---
id: F241
template_version: 2.0
name: Get Ready With Me (GRWM)
category: Beauty & Personal Care
subcategory: Routine & Lifestyle
industry: health
ad_type: static
angles: [lifestyle, routine, aspiration, community, self-identification]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, relatability, routine-building, early-morning-moment]
avoid_for: [b2b, enterprise-saas, hard-performance-discount]
event_tags: [launch, lifestyle-campaign, morning-ritual, self-care-week]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical, recommended: true }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920", recommended: true }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920", recommended: true }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "GRWM é íntimo, colide com ad native editorial" }
    - { id: taboola_feed_square,    reason: "Idem" }
    - { id: taboola_midarticle,     reason: "Idem" }
    - { id: yt_masthead,            reason: "16:9 destrói feel de mirror selfie vertical" }
    - { id: fb_marketplace,         reason: "Marketplace não favorece lifestyle soft" }
    - { id: fb_right_column,        reason: "Low-res perde textura e ambientação íntima" }
    - { id: gdn_leaderboard,        reason: "728x90 — impossível enquadrar GRWM" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
funnel_stage_primary: tofu
---

# Get Ready With Me (GRWM)

Anúncio estático que captura um **momento da rotina matinal/noturna** da persona real usando o produto — banheiro aconchegante, luz natural, café, roupão, toalha, pote da marca junto com os demais itens da rotina. Formato emprestado de Reels (GRWM) adaptado para estática: feels autêntico, "vida real da gente". Ideal para suplementos, skincare e beleza de nicho 55+.

## Psicologia

- **Proximidade/intimidade:** mostrar cenas de banheiro/quarto real desativa gatilho "é propaganda" e ativa "é gente como eu" — aumenta confiança e identificação.
- **Rotina como comportamento sustentável:** posicionar o produto dentro de um ritual diário sinaliza adesão de longo prazo, não compra pontual.

## Visual DNA

**Paleta (uso exato):**
- Fundo: banheiro/quarto real com luz natural — tons quentes de manhã (#F4E8D4 / #ECE0D1) ou toalha branca (#F7F4F0)
- Acentos naturais: madeira clara (#C9A877), cerâmica branca (#EEEEE8), planta verde (#6B7F3F)
- Produto em destaque: cor natural da embalagem preservada
- Texto (se houver): grafite (#2A2A2A) ou marrom-café (#5D4A3A)
- Accent de marca: sutil, dourado (#C9A574) ou verde (#6B7F3F)

**Tipografia:**
- Headline/texto manuscrito: serif italic (Cormorant Italic, Crimson Italic) ou handwritten (Caveat) — feel íntimo
- Labels/tags: sans-serif light caps (Inter Light)
- Timestamp ou tag horária (se houver): mono small (Plex Mono)

**Iluminação:** **luz natural de janela** — dourada quente se manhã, azulada fria se noite. Soft wrap light, zero studio-look. Sombras longas, suaves, blur 40px, opacidade 20%. Reflexo suave em azulejo ou espelho.

**Fundo:** ambiente real — bancada de banheiro, prateleira, tampo de pia, mesa de cabeceira. Props orgânicos: xícara de café fumegante, toalha dobrada, escova, livro, planta, pijama. Nada aspiracional plástico.

**Saturação:** quente +5 (manhã) ou fria -5 (noite), saturação -8 (vibe film natural), grain fotográfico 8%. Vibes Kinfolk / Cereal Magazine.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**
1. Cena de rotina real enquadrando bancada/prateleira em 3/4
2. Produto da marca + 3-5 props de rotina (xícara de café, planta, toalha, escova, pulseira)
3. Possível reflexo parcial no espelho mostrando pessoa (ombro, mão, perfil parcial — nunca rosto inteiro, mantém anonimato/identificação)
4. Headline sutil sobreposta em canto superior ou inferior em serif italic
5. Wordmark da marca discretíssimo canto
6. Sem CTA agressivo — vibe lifestyle orgânico

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover — PRINCIPAL):**
- Safe zones: evitar top 250px e bottom 250px
- Formato ideal pra imitar foto de celular em banheiro real
- Top 10-20%: Tag horária/timestamp OU headline italic ("a rotina que eu não largo")
- 20-85%: Cena full vertical — mão segurando produto sobre pia, reflexo no espelho, toalha + xícara + pote
- 85-95%: Wordmark + pequena legenda tipo caption de rede social
- Vibe: foto de celular em mirror ou flat-lay de bancada

**16:9:** NÃO SUPORTADO. GRWM precisa da verticalidade que comunica "foto da rotina real". Wide quebra a intimidade. Usar F242 (Seasonal Collection) para formatos horizontais lifestyle.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a photorealistic "Get Ready With Me" lifestyle static ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, capturing an intimate morning/evening routine moment.

COMPOSITION (lifestyle 3/4 scene):
- Setting: {ROUTINE_SETTING} (real home bathroom counter with warm natural window light / bedside table with morning coffee / vanity shelf) with {AMBIENT_TONE} palette
- Window light from 30 degrees at {LIGHT_TIME_OF_DAY} (warm golden morning / cool diffused evening), soft wrap-around, long gentle shadows blur 40px opacity 20%, gentle specular on ceramic/glass
- Hero placement: {PRODUCT_HERO_VISUAL} placed naturally among real routine props — {PROP_1}, {PROP_2}, {PROP_3}, {PROP_4}, {PROP_5} — not arranged like a flat-lay, arranged like real life
- Partial presence of a person (not required, optional): {HUMAN_ELEMENT} such as "a hand reaching for the jar", "shoulder in soft robe visible at edge", "reflected partial face in mirror out of focus" — never full face, identity neutral
- Overlay text top or bottom corner: headline "{HEADLINE}" in Cormorant Italic or Caveat handwritten style, small, soft, {TEXT_COLOR}, lowercase
- Tiny timestamp or date tag "{TIMESTAMP_TAG}" in Plex Mono small, placed like a photo caption
- Very small {BRAND_NAME} wordmark bottom corner, subtle, {ACCENT_HEX}

STYLE:
- Kinfolk / Cereal Magazine lifestyle photography aesthetic, film grain 8%, slightly desaturated -8
- Feels like a candid phone photo, NOT studio commercial — zero perfect composition
- Real ambient light from a window — no ring lights, no softboxes visible
- Props are actually used objects — toothbrush with slight wear, cup with coffee stain, towel slightly crumpled
- Tonal palette stays in warm neutrals, creams, natural wood and ceramic
- All text solid flat color, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero (visible among props)
2. Routine scene (ambiance)
3. Human element (partial)
4. Headline overlay
5. Brand wordmark
6. Timestamp tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts — principal)

```
Replace COMPOSITION with vertical phone-style mirror/counter shot:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): Timestamp tag "{TIMESTAMP_TAG}" + soft headline "{HEADLINE}" italic small
- Main (20-85%): Vertical frame of a bathroom mirror or counter vertical shot — hand holding or reaching for {PRODUCT_HERO_VISUAL}, partial reflection of person in mirror (never full face), props visible (coffee mug / towel / plant), warm window light from side, very natural feel
- Lower (85-95%): Tiny brand wordmark + one-line caption-style text like a social post

Everything else (palette, lighting, grain, style) identical to base. Emphasize "shot on phone in real home" aesthetic.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Colágeno Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"amber glass jar with kraft label on bathroom marble counter"` |
| `PRODUCT_CATEGORY` | sim | — | `"beauty-supplement"` / `"skincare"` |
| `PRODUCT_STYLE` | sim | `"lifestyle-warm"` | `"lifestyle-warm"` / `"scandi-minimal"` / `"cozy-home"` |
| `ROUTINE_SETTING` | sim | — | `"warm modest bathroom counter with marble top and wood shelf"` |
| `AMBIENT_TONE` | sim | `"warm neutral"` | `"warm neutral"` / `"cool evening"` / `"golden morning"` |
| `LIGHT_TIME_OF_DAY` | sim | — | `"7am warm morning"` / `"9pm soft evening"` |
| `PROP_1` | sim | — | `"ceramic mug with steaming coffee"` |
| `PROP_2` | sim | — | `"folded white cotton towel"` |
| `PROP_3` | sim | — | `"small potted eucalyptus plant"` |
| `PROP_4` | sim | — | `"wooden hairbrush"` |
| `PROP_5` | não | — | `"open paperback book face down"` |
| `HUMAN_ELEMENT` | não | — | `"a hand reaching for the jar from the right"` |
| `HEADLINE` | sim | — | `"a rotina que eu não largo"` |
| `TIMESTAMP_TAG` | não | — | `"07:14 AM"` |
| `TEXT_COLOR` | sim | `"#5D4A3A"` | `"#5D4A3A"` / `"#2A2A2A"` |
| `ACCENT_HEX` | sim | `"#C9A574"` | `"#C9A574"` / `"#6B7F3F"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `TONE` | sim | `"intimate-lifestyle"` | `"intimate-lifestyle"` / `"cozy-morning"` / `"minimal-ritual"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"9:16"` | `"9:16"` / `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (ritual íntimo):**
```
7:15 da manhã.

Antes do primeiro gole de café, a dose de Colágeno.

Rotina boba? Talvez. Mas faz 8 meses que eu não acordo com cara cansada.

Compartilha se também já entrou na sua rotina. 🤎
```

**Primary Text — Variação B (conversacional):**
```
Me pedem muito a rotina matinal: é simples.

Abre a torneira. Bebe água.
Mede 5g de Colágeno + Vitamina C Douravita.
Mistura no suco.
Toma ANTES do café.

Pronto. Não tem ciência secreta — tem constância.
```

**Primary Text — Variação C (sutil):**
```
Tudo que eu uso antes de sair de casa cabe nessa foto.

Pouco é mais. E funciona.
```

**Título do anúncio (headline):**
- A: `A rotina que firma a pele`
- B: `Começa pela manhã`
- C: `Cuidar virou hábito`

## Variações A/B do Formato

1. **V1 — Mirror Selfie:** pessoa real parcialmente visível em mirror selfie segurando produto, blur na câmera, gesto natural. Mais UGC, funciona excelente em 9:16 pra reel cover.
2. **V2 — Flat-Lay Bedside:** visão de cima da mesa de cabeceira (pote + livro + relógio analógico + xícara + planta). Mais editorial-Kinfolk, atemporal.
3. **V3 — Noturna (PM):** substitui luz quente manhã por luz âmbar de abajur noturno, tons mais escuros, props noturnos (chá ao invés de café, pijama, creme noturno). Segmenta pra audiência que prefere tomar à noite.

## Compliance (BR)

- **CDC Art. 37:** rotina mostrada deve ser plausível e não prometer resultado específico na imagem.
- **Meta Ads:** lifestyle ad com produto de saúde continua sujeito à política de saúde — sem claims visuais de transformação.
- **ANVISA (Douravita):** rotina pode mostrar tomar o produto, mas headline não pode prometer efeito ("não acordo com cara cansada" na legenda é borderline, manter em depoimento primeira pessoa).
- **LGPD:** se for pessoa real, consent para uso publicitário.

## Export Specs

- Formato: JPG 90% (foto natural comprime bem mantendo grain)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F241-{produto-slug}-grwm-{period}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos:
- Logo vetorial da marca (inserir com opacidade baixa, 30-40%)
- Tag social (IG handle @) se houver
- URL / link direto
- Selos de certificação
- CTA button formal
- Legendas longas dentro da imagem

## Erros Comuns

1. **Excesso de produção:** iluminação perfeita, bancada brilhando, produto no centro absoluto — vira comercial de TV, perde o feel "real". Deixa bagunça controlada, imperfeição calculada.
2. **Rosto da pessoa totalmente visível:** bloqueia identificação (cliente pensa "essa modelo, não eu"). Manter ombro, mão, reflexo parcial.
3. **Produto central demais:** se o pote é o foco absoluto, vira ad comum, não GRWM. O produto tem que estar "junto" da rotina, não "dominando" — igual importância aos outros props.
