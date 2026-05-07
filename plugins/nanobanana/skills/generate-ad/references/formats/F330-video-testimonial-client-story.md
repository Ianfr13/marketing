---
id: F330
template_version: 2.0
name: Video Testimonial / Client Story
category: E-Commerce & DTC
subcategory: Social Proof
industry: multi
ad_type: static
angles: [prova-social, autenticidade, historia-real, transformacao]
funnel_stages: [mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, quebra-objecao, cold-audience-converter, retargeting]
avoid_for: [produto-commodity-sem-historia, b2b-super-tecnico]
event_tags: [casos-de-uso, depoimento-mes, um-ano-usando]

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
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "16:9 native — play button mockup + testimonial parece clickbait" }
    - { id: taboola_midarticle,     reason: "Native — prova social direta com CTA destoa de conteúdo" }
    - { id: yt_masthead,            reason: "16:9 — rosto + quote não mantém impacto em wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — rosto perde expressão" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para quote e rosto" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res desktop — rosto fica pixelado" }
---

# Video Testimonial / Client Story

Anúncio estático que simula um thumbnail de vídeo depoimento — rosto real do cliente + quote + selo "play" + barra de progresso. O estático paga o custo de um vídeo real, mas usa a gramática visual de vídeo para herdar sua credibilidade. Também funciona como cover de Reel/Stories que abre o vídeo completo no clique.

## Psicologia

- **Autenticidade facial:** o cérebro humano lê rostos em milissegundos — rosto real de cliente verdadeiro + quote dispara confiança muito mais rápido que claim da marca.
- **Promessa de transformação narrada:** "é a história dela" traz um arco emocional antes mesmo do clique — reduz resistência tática de "me vendendo algo".

## Visual DNA

**Paleta (uso exato):**
- Fundo: neutro quente — bege (#F5F1E8) ou creme (#FAFAF9) — papel de fundo que não compete com rosto
- Quote: navy #1A1A2E em Playfair Display Italic
- Nome do cliente: Montserrat SemiBold em navy
- Destaque numérico (transformação): vermelho #DC2626 ou verde #16A34A
- Play button overlay: preto semi-transparente 60% com triângulo branco #FFFFFF centro
- Barra de progresso: branco translúcido no rodapé do frame
- CTA: preto sólido com texto branco

**Tipografia:**
- Quote: Playfair Display Italic (serif traz peso editorial de "depoimento real")
- Nome + idade + cidade: Montserrat SemiBold
- Headline opcional: Montserrat Black caixa alta
- Body: Inter Regular

**Iluminação:** foto do rosto em luz soft natural — janela lateral 45°, skin tone realista (sem filtro exagerado), olhos nítidos e focados. Evitar luz de estúdio dramática — vira "atriz contratada", mata autenticidade.

**Shadow:** sutil para elementos UI (play button, barra). Rosto com sombra natural ambient.

**Fundo:** foto real do cliente (home, escritório, ambiente próprio) com blur sutil se necessário para dar foco ao rosto. Nada de chroma key verde — autenticidade importa.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal):**
1. Foto do rosto do cliente ocupa 70% da frame (Rule of Thirds — olhos na linha superior)
2. Play button mockup centro (círculo 60% preto com triângulo branco)
3. Barra de progresso no rodapé do "vídeo" (timestamp tipo 0:23 / 1:15)
4. Quote em Playfair Italic overlay no topo da imagem: "A creatina Douravita mudou meu treino" ou quote de resultado
5. Nome + idade + cidade logo abaixo do quote
6. Bottom strip branco (10% altura) com CTA + logo

**9:16 (vertical):**
- Safe zones: evitar top 250px e bottom 250px
- Foto vertical do cliente full-bleed atrás
- Top (15-30%): Quote em overlay semi-transparente
- 30-70%: Rosto do cliente + play button mockup centralizado
- 70-82%: Nome + idade + cidade + pequenos stats ("6 meses usando")
- 82-92%: CTA full-width
- 92-100%: Microcopy

**16:9:** NÃO SUPORTADO. Video testimonial estático em wide perde o "close-up rosto + quote" que é o coração do formato. Usar G02 ou outro formato horizontal de prova social.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Video Testimonial thumbnail ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal video-thumbnail layout):
- Full-frame background: photorealistic candid portrait of {CLIENT_PERSONA_DESCRIPTION} looking warmly toward camera, natural window light from 45 degrees left, realistic skin tones, authentic home or office environment softly out of focus, not a studio shot, real-person aesthetic
- Subject position: Rule of Thirds, eyes on upper third line, shoulders visible
- Centered over the portrait: semi-transparent black circular play button overlay 60% opacity with clean white triangle icon, 15% of frame width
- Bottom of image (90%): thin white progress bar 3px thick with small timestamp text "{VIDEO_TIMESTAMP}" right-aligned in white bold small
- Top-left area (10-35%): quote overlay on semi-transparent white backdrop 75% opacity, quote text "{CLIENT_QUOTE}" in Playfair Display Italic navy #1A1A2E, max 2 lines
- Below quote: client identity "{CLIENT_NAME}, {CLIENT_AGE}" in Montserrat SemiBold navy and smaller location/context "{CLIENT_CONTEXT}" (e.g., "São Paulo, usa há 8 meses")
- Bottom 10% strip: solid white bar with left-aligned brand logo space (reserve — do not render text brand) and right-aligned rectangular black CTA button with white bold text "{CTA_TEXT}"

STYLE:
- Documentary-authentic aesthetic, real-person not influencer, not stock-photo, not AI-perfect
- Warm natural color grade, minimal editorial polish
- Quote typography is classic editorial (serif italic) to convey "actual words spoken"
- Correct spelling mandatory, all text crisp and legible
- Scroll-stopping via the authenticity of the face and the video-UI cues (play button, progress bar)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Client face (eyes area)
2. Play button
3. Quote
4. Client identity
5. CTA
6. Progress bar

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Background: full-bleed vertical portrait of the client, warm natural window light
- Top (15-30%): Quote overlay on semi-transparent backdrop, centered
- Middle (30-70%): Client face + play button centered
- Middle-lower (70-82%): Client name + age + context stacked
- Lower (82-92%): CTA button full-width
- Bottom (92-100%): Microcopy or progress bar indicator

Everything else (authentic portrait style, typography, play button UI) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `CLIENT_PERSONA_DESCRIPTION` | sim | — | `"a Brazilian woman aged 58, short gray hair, gentle smile, warm brown eyes, soft beige top, home background"` |
| `CLIENT_NAME` | sim | — | `"Sandra"` |
| `CLIENT_AGE` | sim | — | `"58 anos"` |
| `CLIENT_CONTEXT` | sim | — | `"São Paulo, usa há 8 meses"` |
| `CLIENT_QUOTE` | sim | — | `"Voltei a ter energia pra atravessar o dia inteiro"` |
| `VIDEO_TIMESTAMP` | não | `"0:23 / 2:45"` | `"1:12 / 3:20"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"documentary-warm"` | `"documentary-warm"` / `"clinical-neutral"` |
| `CTA_TEXT` | não | `"VER HISTÓRIA"` | `"ASSISTIR"` / `"VER DEPOIMENTO"` |
| `TONE` | sim | `"warm-authentic"` | `"warm-authentic"` / `"clinical-sober"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (emocional):**
```
A Sandra tem 58 anos e estava cansada antes do almoço. Todo dia.

Oito meses depois de começar a rotina Douravita, ela gravou um vídeo pra contar o que mudou. Não é antes/depois caricatural — é o tipo de coisa que ela demorou meses pra acreditar.

Clica e escuta a história dela. Talvez você se reconheça.
```

**Primary Text — Variação B (prova):**
```
"Voltei a ter energia pra atravessar o dia inteiro."
— Sandra, 58, São Paulo.

Ela usa Douravita há 8 meses. Multivitamínico + Creatina + Magnésio. Protocolo desenhado por nutricionista.

Dois minutos de depoimento. Vale assistir antes de decidir.
```

**Primary Text — Variação C (direta):**
```
Sandra, 58, SP. Oito meses com Douravita.

Assiste o depoimento completo — ela fala do cansaço antes, e do que mudou na rotina.
```

**Título do anúncio (headline):**
- A: `Sandra, 58 — a história real`
- B: `Depoimento Douravita`
- C: `O que mudou em 8 meses`

## Variações A/B do Formato

1. **V1 — Split Before/After:** divide frame ao meio — esquerda "Sandra em janeiro" (expressão cansada), direita "Sandra em setembro" (expressão energética). Play button atravessa a divisão.
2. **V2 — Stat Overlay:** adiciona stat numérico ao lado do rosto ("+62% energia relatada"). Reforça claim com número. Atenção à compliance.
3. **V3 — Multi-Face Mosaic:** 4 rostos em grid pequeno com quote coletivo "4 de 5 clientes seguem usando". Usa quantidade de depoimentos como sinal.

## Compliance (BR)

- **CDC Art. 30:** depoimento precisa ser real — exigível apresentar vídeo completo e termo de autorização do cliente. Uso de ator caracterizado sem disclaimer é propaganda enganosa.
- **Meta Ads:** depoimentos de saúde precisam de disclaimer "resultados individuais variam" — não prometer cura/emagrecimento/efeito específico.
- **ANVISA (suplementos):** RDC 27/2010 veta promessa de efeito terapêutico em depoimento — quote deve focar em sensação/hábito, não em "curou", "emagreceu", "eliminou".
- **LGPD:** termo de uso de imagem assinado + finalidade clara. Direito de revogação a qualquer tempo.

## Export Specs

- Formato: JPG 85% (foto retrato comprime bem, manter tamanho <1MB) — PNG apenas se overlay textual crítico
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F330-{cliente-slug}-{produto-slug}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

- Play button vetorizado clean (modelo pode gerar torto)
- Logo Douravita no rodapé
- Barra de progresso precisa com timestamp coerente
- Legenda closed-caption se for cover de vídeo real
- Disclaimer "Resultados individuais variam"
- URL curta

## Erros Comuns

1. **Rosto "stock-photo":** modelo gera rosto perfeito demais, vira "AI face" óbvio e mata autenticidade. Forçar prompt em características reais (rugas, assimetrias, idade marcada) e iluminação natural.
2. **Quote promocional:** "o melhor suplemento do mercado" não soa como fala humana real — vira citação fabricada. Quote deve soar conversacional, específico, imperfeito.
3. **Play button mal posicionado ou torto:** quebra a ilusão de thumbnail de vídeo. Melhor fazer overlay em pós-processamento do que gerar no prompt.
