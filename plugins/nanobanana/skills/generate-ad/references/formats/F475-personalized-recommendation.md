---
id: F475
template_version: 2.0
name: Personalized Recommendation
category: Retargeting & Remarketing
subcategory: Personalized Suggestion
industry: multi
ad_type: static
angles: [personalizacao, recomendacao, relevancia, curadoria]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [cross-sell, upsell, retargeting-comportamental, lifecycle-email]
avoid_for: [cold-audience, b2b-enterprise, brand-awareness]
event_tags: [retargeting, personalization, lifecycle]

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
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — personalização explícita viola tom editorial" }
    - { id: taboola_feed_square,    reason: "Native — CTA no criativo é reprovado" }
    - { id: taboola_midarticle,     reason: "Native — recomendação direta quebra leitura" }
    - { id: yt_masthead,            reason: "16:9 não comporta a dupla produto-você" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para hierarquia personalizada" }
    - { id: gdn_mobile_banner,      reason: "320x50 — estreito" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: yt_shorts_cover,        reason: "Personalização exige leitura textual > 2s, Shorts cover é visto em 0.5s" }
    - { id: fb_right_column,        reason: "Low-res — perde texto personalizado" }
---

# Personalized Recommendation

Anúncio estático que apresenta uma recomendação de produto como "pra você" — usando linguagem personalizada ("para {PERSONA}", "baseado no que você viu", "pessoas como você também levaram"). Aumenta relevância percebida e diminui resistência ao ad.

## Psicologia

- **Efeito cocktail-party:** o cérebro prioriza estímulos direcionados ao self — "pra você" captura atenção mesmo em scroll rápido.
- **Prova social direcionada:** "pessoas como você" é mais persuasiva que prova social genérica (Cialdini: similarity as influence vector).

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white #FAFAFA ou gradiente suave rosa-creme (#FDF2F8 → #FAFAFA)
- Selo "PRA VOCÊ": roxo #8B5CF6 ou rosa #EC4899
- Texto principal: #111827
- Texto secundário: #6B7280
- CTA: preto sólido #000000 ou cor brand

**Tipografia:**
- Selo/label: Inter SemiBold caixa alta com tracking
- Headline personalizada: Playfair Display Italic OR Montserrat Bold (duas variantes de tom)
- Body: Inter Regular 16-20pt
- CTA: Inter SemiBold 18-22pt

**Iluminação do produto:** key light 45° topo-esquerda, soft editorial, feeling curado. Specular suave. Drop shadow ângulo 45°, blur 20px, opacidade 20%. Fundo com sutil soft vignette para focar no produto.

**Fundo:** cor sólida ou gradiente suave com 3% noise. Clean-curatorial, nunca agressivo.

**Saturação:** fundo desaturado (~30%), selo em cor pop para chamar "pra você", produto em tons naturais.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top-left: label "PARA {PERSONA_TAG}" em caixa alta, tracking alto, roxo/rosa
2. Logo acima do label: texto menor "Selecionado pra você" em cinza
3. Produto hero à esquerda-centro (42% da largura), editorial lighting
4. Bloco à direita: headline em Playfair Italic "Combinou com você" + subheadline "Porque você gostou de {RELATED_PRODUCT}"
5. Mini-prova social: "83% de quem viu comprou" em cinza
6. CTA retangular na base
7. Tag opcional de preço ao lado do CTA

**9:16 (vertical — ig_stories, fb_stories, ig_reels_cover):**
- Safe zones: top 250px, bottom 250px
- 12-22%: Label "PARA VOCÊ" + micro-label de razão
- 22-55%: Produto hero centralizado com soft spotlight
- 55-72%: Headline personalizada + subheadline
- 72-82%: Prova social pequena
- 82-92%: CTA full-width

**16:9:** NÃO SUPORTADO. Formato precisa de espaço vertical para "label + hero + headline personalizada". 16:9 esmaga hierarquia. Usar F127 (Wide Recommendation Row) para horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Personalized Recommendation ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: soft off-white #FAFAFA with subtle 3% film grain and gentle soft vignette, no banding
- Top-left: small italic script or semibold uppercase micro-text "Selecionado pra você" in medium gray #6B7280, just above a bolder label
- Below micro-text: uppercase label "{PERSONA_TAG}" in Inter SemiBold with wide letter tracking, saturated purple #8B5CF6 color
- Left-center (42% width): photorealistic editorial shot of {PRODUCT_HERO_VISUAL}, soft key light from top-left 45 degrees, subtle specular highlights, drop shadow at 45 degrees 20px blur 20% opacity, curated boutique mood
- Right-center: headline "{HEADLINE}" in elegant Playfair Display Italic or Montserrat Bold depending on tone, dark #111827, 1-2 lines, plus subheadline "{SUBHEADLINE}" in Inter Regular medium gray explaining the recommendation reason
- Small line below subheadline: social proof micro "{SOCIAL_PROOF_TEXT}" in small Inter Regular gray
- Bottom center: rectangular CTA button in solid black #000000 or brand color with white Inter SemiBold text "{CTA_TEXT}", clean typography only, no icons inside button
- Optional: small price tag "{PRICE_TAG}" adjacent to CTA

STYLE:
- Clean personalized boutique commercial design, feels like a tailored suggestion
- All text elements use solid flat colors with correct spelling mandatory
- Only the hero product has photographic lighting — all UI elements are flat
- Warm, curated, relational tone — not pushy
- Scroll-stopping: readable at Instagram thumbnail size (~200px tall)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Persona tag / "pra você"
3. Headline
4. CTA
5. Subheadline with reason
6. Social proof line (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- 12-22%: "Selecionado pra você" micro-text + "{PERSONA_TAG}" label in saturated purple, centered
- 22-55%: Product hero centered and enlarged with soft editorial lighting
- 55-72%: Headline "{HEADLINE}" centered in 1-2 lines + "{SUBHEADLINE}" explaining reason
- 72-82%: Small "{SOCIAL_PROOF_TEXT}" social proof line centered
- 82-92%: Full-width CTA button "{CTA_TEXT}" with optional price tag

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with gold foil, premium supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` / `"boutique"` |
| `PERSONA_TAG` | sim | `"PARA VOCÊ"` | `"PARA QUEM TREINA 55+"` / `"PRA VOCÊ, MARIA"` |
| `HEADLINE` | sim | — | `"Combinou com o seu perfil"` |
| `SUBHEADLINE` | sim | — | `"Porque você viu o multivitamínico semana passada"` |
| `SOCIAL_PROOF_TEXT` | não | — | `"83% de quem viu acabou levando"` |
| `RELATED_PRODUCT` | não | — | `"Multivitamínico Douravita"` |
| `PRICE_TAG` | não | — | `"R$ 89"` |
| `TONE` | sim | `"curatorial"` | `"curatorial"` / `"friendly"` / `"premium"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"VER RECOMENDAÇÃO"` | `"CONHECER"` / `"COMPRAR AGORA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (personalização direta):**
```
A gente separou isso baseado no que você andou olhando. 👀

Creatina Douravita 300g — combina com o multivitamínico que você viu.

78% de quem olhou os dois levou em combo.
```

**Primary Text — Variação B (recomendação amiga):**
```
Se você gostou do multivitamínico, vai gostar disso aqui também.

Creatina 300g — pureza testada, rende 90 dias.

(e os dois juntos liberam frete grátis)
```

**Primary Text — Variação C (curatorial):**
```
Pra você, Maria — selecionamos:

Creatina 300g. Porque quem passa dos 55 e treina precisa das duas coisas: energia e músculo.
```

**Título do anúncio (headline):**
- A: `Selecionado pra você`
- B: `Combinou com seu perfil`
- C: `Recomendação Douravita`

## Variações A/B do Formato

1. **V1 — Tema premium-dark:** fundo #0F172A, label rosa #EC4899, headline em branco italic. Boutique feel, melhor para premium.
2. **V2 — Grid 2-produtos complementares:** mostra produto principal + complemento ("Creatina + Multi" lado a lado). Upsell explícito.
3. **V3 — Testimonial curado:** substitui prova social numérica por mini-citação "Adorei o combo" - Maria, 58 anos. Mais humano.

## Compliance (BR)

- **LGPD:** usar nome do usuário ("Pra você, Maria") exige base legal clara (retargeting via pixel vs. dados explícitos). Sem nome é sempre seguro.
- **Meta Ads:** percentuais de prova social ("78% levaram") precisam ser auditáveis; evitar cifras inventadas.
- **Produto saúde (Douravita):** recomendação baseada em "perfil" ok; nunca usar "indicado para [condição médica]" — ANVISA proíbe claim terapêutico em retargeting.

## Export Specs

- Formato: PNG (preferido) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F475-{produto-slug}-{persona}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Ícone/seta dentro do botão CTA
- QR code
- Logo da marca em miniatura
- Termos legais em fonte pequena
- URL / short link
- Selos regulatórios (ANVISA, ABNT)
- Nome dinâmico do usuário (render via API, não na imagem)

## Erros Comuns

1. **Personalização falsa:** rodar "pra você, Maria" sem dados reais quebra confiança. Só usar se há persona validada.
2. **Prova social genérica:** "muita gente comprou" não ancora — sempre usar número ("78% de 500 leitores").
3. **CTA de descoberta em BOFU:** se o lead é hot, "Conhecer" é fraco; usar "Comprar agora". Ajustar por audience_temp.
