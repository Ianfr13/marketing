---
id: F274
template_version: 2.0
name: Yoga / Flexibility Flow
category: Saúde
subcategory: Yoga & Mobility
industry: health
ad_type: static
angles: [mobilidade, bem-estar, pratica-diaria, pertencimento-global, integracao-mente-corpo]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [app-install, lead-gen, brand-awareness, retargeting-warm]
avoid_for: [hard-sell-bofu, urgência-agressiva, b2b-enterprise]
event_tags: [wellness-month, yoga-day, back-to-routine, detox]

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
    - { id: yt_masthead,         reason: "16:9 suportado em Taboola, masthead pede hierarquia mais promocional" }
    - { id: gdn_leaderboard,     reason: "728x90 — pose de yoga + texto calmo ilegível" }
    - { id: gdn_mobile_banner,   reason: "320x50 — sem espaço pra pose + headline" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem" }
    - { id: fb_right_column,     reason: "Low-res desktop — paleta pastel perde nuance" }
---

# Yoga / Flexibility Flow

Anúncio estático sereno com pessoa em pose de yoga ou alongamento, paleta terrosa/pastel, visual "wellness editorial". Promessa: mobilidade, flexibilidade, equilíbrio. Audiência-alvo: mulheres 40-65 que querem começar/voltar à prática em casa, ou que têm stiffness matinal. O visual calmo destoa do feed saturado — contraste é a principal vantagem competitiva. Pode vender app, studio, programa, ou complemento (magnésio, proteína vegetal).

## Psicologia

- **Integração mente-corpo (apelo holístico):** yoga conecta "cuidar do corpo" com "cuidar da mente" — atinge duas necessidades com um só consumo, dobrando valor percebido.
- **Contraste calmo no feed agressivo:** entre ads de preço-vermelho e CTAs agressivos, a paleta terrosa da yoga ad prende atenção por 0.9-1.3s extra — mesmo efeito do F266.

## Visual DNA

**Paleta (uso exato):**
- Fundo: terracota suave (#FED7AA), creme quente (#FEF3C7) ou verde-sálvia (#D1FAE5)
- Accent: terracota saturado (#C2410C) ou verde profundo (#065F46)
- Texto principal: grafite quente (#1C1917)
- Texto secundário: cinza quente (#57534E)
- CTA: texto escuro sobre fundo tonal (sem coral/vermelho/amarelo)

**Tipografia:**
- Headline: serif humanista (Cormorant Garamond, Libre Caslon) 36-42pt caixa baixa italic opcional
- Subheadline: Inter Regular 18-20pt caixa baixa
- CTA: Inter Medium 20pt caixa baixa tracking normal

**Iluminação:** golden hour natural — luz quente 5000-5500K lateral, raios de luz visíveis (haze sutil), reflexos dourados na pele/roupa. Atmosfera "studio com grande janela ao nascer do sol" ou "outdoor deck à luz da manhã". Drop shadows longas e suaves (blur 60px, opacidade 15%).

**Fundo:** ambiente wellness real — studio clean, deck de madeira, jardim zen, quarto com tapete e plantas. Evitar studio branco clínico. Pode incluir elementos naturais (planta, vela, bloco de cortiça) em composição minimal.

**Saturação:** muito warm, dessaturada 20% vs normal. Paleta monocromática terrosa com único accent deep-green ou terracota saturado no CTA. Aspecto "editorial yoga magazine" (Yoga Journal, Gaia visual).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 20%: muito whitespace, pequeno elemento decorativo (mandala minimalista, folha única) no canto
2. Centro-esquerda (45% largura): Headline serif italic em 2-3 linhas ("Seu corpo lembra. Sua esteira está esperando.")
3. Centro-direita (45% largura): foto de mulher 45-60 em pose de yoga (downward dog, sentada em padmasana, árvore) em luz golden hour
4. Sem badge agressivo. Pode ter pequeno label "PRÁTICA DIÁRIA · 15 MIN" em caixa alta
5. Base 15%: CTA tonal caixa baixa "experimentar grátis" com setinha

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: muito whitespace, micro-elemento decorativo
- 15-60%: Pessoa em pose de yoga centralizada, golden hour, full-body ou 3/4
- 60-80%: Headline serif italic centralizado
- 80-92%: CTA tonal caixa baixa
- 92-100%: micro-copy "7 dias grátis. Sem cartão."

**16:9 (Taboola wide 1200x628):**
- Layout editorial: pessoa à esquerda (50%), texto serif à direita (50%)
- Headline em serif italic 2 linhas
- CTA tonal discreto canto inferior direito
- Paleta e iluminação idênticas

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a serene editorial yoga practice ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: warm terracotta-cream wash #FED7AA with very subtle linen texture at 2% opacity, generous whitespace
- Top-left corner: single small minimalist decorative element — a mandala line-drawing or a single botanical leaf in muted terracotta
- Left-center (45% width): headline "{HEADLINE}" in Cormorant Garamond italic serif lowercase, warm dark charcoal #1C1917, three lines maximum, loose line-height, editorial feel
- Right-center (45% width): photorealistic full-body image of {HERO_SUBJECT} performing {YOGA_POSE} on a neutral yoga mat, warm golden-hour natural light from the right at 5000K with gentle haze, soft side rays, subtle gold tones on skin and wardrobe, editorial yoga-magazine aesthetic
- Optional small uppercase label below the photo: "{PRACTICE_LABEL}" in Inter Medium tracked, muted terracotta
- No promotional badge, no discount elements, no urgency language
- Bottom (15% height): simple tonal CTA in lowercase Inter Medium "{CTA_TEXT}" in dark charcoal with a subtle arrow glyph, no button background, just tonal text

STYLE:
- Editorial yoga-magazine aesthetic, Gaia/Yoga Journal visual language
- Desaturated warm palette, -20% saturation from normal
- Hero subject has photographic golden-hour lighting — text and decorative elements are flat
- All typography solid flat colors with correct spelling mandatory
- Spacious breathing composition, slow feel
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Hero yoga subject
2. Headline serif
3. CTA line
4. Practice label
5. Decorative mandala element
6. Whitespace (preserve breathing room)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15%): generous whitespace with small centered mandala decorative element
- Middle (15-60%): Hero subject performing {YOGA_POSE} centered, golden-hour warm light
- Lower-middle (60-80%): Headline "{HEADLINE}" centered, Cormorant Garamond italic serif lowercase
- Lower (80-92%): Tonal CTA "{CTA_TEXT}" lowercase centered
- Bottom (92-100%): micro-copy "7 dias grátis. Sem cartão." small warm gray

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (Taboola wide)

```
Replace COMPOSITION with horizontal split layout:
- Left half (50%): Hero subject in {YOGA_POSE}, golden-hour warm light
- Right half (50%): Headline "{HEADLINE}" in serif italic lowercase, centered vertically, warm dark charcoal
- Bottom-right corner: tonal CTA "{CTA_TEXT}" with arrow glyph

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita Mobilidade 55+"` |
| `PRODUCT_CATEGORY` | sim | `"yoga-app"` | `"yoga-app"` / `"online-studio"` / `"mobility-program"` |
| `PRODUCT_STYLE` | sim | `"editorial-yoga"` | `"editorial-yoga"` / `"spa-serene"` / `"boho-natural"` |
| `HEADLINE` | sim | — | `"Seu corpo lembra.\nSua esteira está esperando."` |
| `HERO_SUBJECT` | sim | — | `"Brazilian woman in her early 50s with silver-streaked hair, calm focused expression, wearing neutral athleisure in warm beige"` |
| `YOGA_POSE` | sim | — | `"seated sukhasana meditation pose with hands in gyan mudra"` |
| `PRACTICE_LABEL` | sim | `"PRÁTICA DIÁRIA · 15 MIN"` | `"FLOW MATINAL · 10 MIN"` / `"MOBILIDADE 55+"` |
| `TONE` | sim | `"contemplativo-editorial"` | `"contemplativo-editorial"` / `"convite-acolhedor"` / `"poetico"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"experimentar grátis"` | `"começar hoje"` / `"voltar à prática"` |
| `BACKGROUND_TONE` | não | `"terracotta-cream"` | `"sage-green"` / `"warm-linen"` |
| `DECORATIVE_ELEMENT` | não | `"mandala-line"` | `"botanical-leaf"` / `"lotus-outline"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (convite suave):**
```
Aos 55, você acorda com o corpo 10% mais rígido do que acordava aos 40.

Não é idade. É só falta de 15 minutos de mobilidade por dia.

O Douravita Mobilidade 55+ tem 60 práticas guiadas de 10-15min — do sofá, do chão, da cama. Nenhuma peça acrobática. Só mobilidade que o corpo pede.

7 dias grátis. Sem cartão, sem truque.
```

**Primary Text — Variação B (histórica):**
```
"Voltei à yoga aos 58, depois de 12 anos parada. No 1º dia não cheguei no pé. No dia 30, cheguei."

— Clara, 58

Mobilidade depois dos 55 não é força. É consistência — e 15 minutos por dia.

Baixa grátis o Douravita Mobilidade.
```

**Primary Text — Variação C (poética):**
```
Respire. Sente no tapete. Estenda a coluna.

15 minutos é tudo o que o corpo pede pra lembrar que é seu.

Douravita Mobilidade 55+. 7 dias grátis.
```

**Título do anúncio (headline):**
- A: `Mobilidade depois dos 55`
- B: `15 min por dia. Só isso.`
- C: `Volte à prática em casa`

## Variações A/B do Formato

1. **V1 — Sage green outdoor:** troque paleta por verde-sálvia (#D1FAE5) com fundo outdoor (deck de madeira com jardim em bokeh). Percepção "retreat/nature wellness" — melhor em audiência premium que busca estilo-de-vida.
2. **V2 — Múltiplas poses em grid:** remova hero single-pose e use grid de 4 poses pequenas (manhã, tarde, noite, descanso) com labels de horário. Mostra variedade do programa, bom para mofu.
3. **V3 — Ilustração boho:** substitua fotografia por ilustração em linha única estilo boho (mulher em pose de yoga desenhada). Mais seguro em compliance (sem corpo real), mais fácil de variar A/B em escala.

## Compliance (BR)

- **CDC Art. 37:** promessa "melhor mobilidade em X dias" precisa ter base real. Evitar números específicos sem evidência ("+30% flexibilidade em 2 semanas").
- **Meta Ads:** yoga em si é categoria neutra. Evitar "cura dor nas costas", "trata artrite" → categoria saúde fica sensível.
- **Profissional:** se o programa é criado por professora de yoga certificada, mencionar certificação (YTT, Yoga Alliance). Sem profissional → linguagem "rotina pessoal", não "terapia".
- **Pessoa em pose:** se foto real, autorização de uso de imagem. Se gerada por IA, OK mas evitar pose que pareça de prática perigosa.

## Export Specs

- Formato: PNG (preferido, preserva paleta warm e textura suave) — evitar JPG pesado por artifact em gradientes
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F274-{produto-slug}-{pose-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Logo da marca miniatura
- Logo do App Store / Google Play
- QR code
- Termos legais ("consulte médico se há condição preexistente")
- Selo de certificação profissional (YTT) — adicionar em Figma
- URL curta

## Erros Comuns

1. **Pose acrobática demais:** handstand, crow, scorpion afasta audiência 45+ iniciante. Usar poses acessíveis (sukhasana, downward dog modificado, child's pose).
2. **Saturação alta:** se a foto está saturada como ad promocional, o diferencial "calma no feed" desaparece. Dessaturar warm 20%.
3. **CTA agressivo:** botão colorido + "COMPRAR AGORA" arruína o tom editorial. CTA precisa ser tonal caixa baixa, como convite literário.
