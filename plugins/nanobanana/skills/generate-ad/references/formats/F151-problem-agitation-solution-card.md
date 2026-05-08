---
id: F151
template_version: 2.0
name: Problem-Agitation-Solution (PAS) Card
category: E-Commerce & DTC
subcategory: Copy Framework Visual
industry: multi
ad_type: static
angles:
- dor
- agitacao
- solucao
- framework-copy
- conversao
funnel_stages:
- tofu
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- direct-response
- cold-audience
- lead-gen
- vsl-aquecimento
avoid_for:
- premium-luxo
- brand-awareness-institucional
- produtos-sem-dor-clara
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: horizontal
  '4:5':
    pixels: 1080x1350
    layout: horizontal
    recommended: true
  '9:16':
    pixels: 1080x1920
    layout: vertical
  '16:9':
    pixels: 1200x628
    layout: wide
    supported: false
placements:
  supported:
  - id: ig_feed
    name: Instagram Feed
    aspect: '4:5'
    pixels: 1080x1350
    recommended: true
  - id: ig_stories
    name: Instagram Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_reels_cover
    name: Instagram Reels Cover
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — texto de dor agitada viola editorial
  - id: taboola_feed_square
    reason: Native — tom PAS e agressivo para native
  - id: taboola_midarticle
    reason: Native — framework direct-response e inadequado
  - id: yt_masthead
    reason: 16:9 achata a narrativa em tres blocos verticais
  - id: gdn_leaderboard
    reason: 728x90 — sem espaco para tres blocos de texto
  - id: gdn_mobile_banner
    reason: 320x50 — impossivel
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — texto de tres blocos vira borrao
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  TEXT_PRIMARY: '#1F2937'
  ACCENT: '#F3F4F6'
  ACCENT_2: '#6B7280'
  ACCENT_3: '#FEE2E2'
  ACCENT_4: '#DC2626'
  ACCENT_5: '#D1FAE5'
  ACCENT_6: '#10B981'
  ACCENT_7: '#065F46'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
---

# Problem-Agitation-Solution (PAS) Card

Anuncio estatico estruturado no framework PAS classico: um bloco apresenta a dor, um segundo intensifica a frustracao, um terceiro oferece a solucao com o produto. Usar para audiencias frias ou mornas com dor clara e mensuravel onde e preciso ativar consciencia antes do desejo.

## Psicologia

- **Identificacao imediata:** ver a propria dor descrita com precisao dispara "essa marca me entende" — cria rapport antes da oferta.
- **Contraste emocional:** o salto de frustracao para alivio (bloco 2 -> bloco 3) maximiza a percepcao de valor da solucao. Quanto mais amargo o problema, mais doce a solucao parece.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white neutro (#F8F9FA) ou bege claro (#F5F1EA)
- Bloco Problem: cinza-medio (#6B7280) com fundo cinza claro (#F3F4F6)
- Bloco Agitation: vermelho suave (#DC2626) com fundo rose-palido (#FEE2E2)
- Bloco Solution: verde (#10B981) com fundo menta (#D1FAE5) OU azul (#1E3A8A) com branco
- Icones: 3 icones minimalistas line-art (dor/agitacao/solucao)
- CTA: preto (#000000) ou azul escuro com texto branco

**Tipografia:**
- Headline: Montserrat Bold 36pt caixa alta
- Labels de bloco ("PROBLEMA"/"AGITA"/"SOLUCAO"): Montserrat Black 18pt, espacamento 3pt caixa alta
- Texto dos blocos: Inter Medium 22pt, line-height 1.4
- CTA: Montserrat Bold 22pt

**Iluminacao do produto:** so aplicavel no bloco 3 (solucao). Key light soft a 45°, luz suave editorial. Drop shadow: angulo 45°, blur 15px, opacidade 20%.

**Fundo:** cor solida chapada com 3% noise. Blocos com cantos arredondados 12px e separacao visual por cor, nao por linha.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline topo centralizado (max 8 palavras): "{HEADLINE_PAS}" (geralmente provocativa ou uma pergunta)
2. Bloco 1 PROBLEMA (30% altura): card cinza claro com icone + label "PROBLEMA" + texto "{PROBLEM_TEXT}"
3. Bloco 2 AGITACAO (25% altura): card rose-palido com icone + label "E AINDA" + texto "{AGITATION_TEXT}"
4. Bloco 3 SOLUCAO (35% altura): card menta ou azul com icone do produto + label "A SOLUCAO" + texto "{SOLUTION_TEXT}" + mini produto hero ao lado
5. CTA retangular base: "{CTA_TEXT}"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: Headline
- 10-35%: Bloco Problema full-width
- 35-55%: Bloco Agitacao full-width
- 55-85%: Bloco Solucao com produto hero pequeno embutido
- 85-95%: CTA full-width

**16:9:** NAO SUPORTADO. Tres blocos verticais perdem narrativa em wide. Para wide, usar F152 (PAS Horizontal Storyboard).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Problem-Agitation-Solution copywriting framework ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (three vertical blocks):
- Background: clean {BG_PRIMARY} with 3% grain, no banding
- Top 10%: Headline "{HEADLINE_PAS}" centered in Montserrat Bold uppercase {TEXT_PRIMARY}, max 8 words across 1-2 lines
- Block 1 PROBLEM (30% height): {ACCENT} rounded card with 12px corners, minimal line-art icon on left (broken object or worried face), label "PROBLEMA" in Montserrat Black 18pt letterspaced {ACCENT_2}, body text "{PROBLEM_TEXT}" in Inter Medium 22pt dark gray, line-height 1.4, max 3 lines
- Block 2 AGITATION (25% height): pale rose {ACCENT_3} rounded card with same rounded corners, icon in {ACCENT_4} line-art (ascending problem or anxiety), label "E AINDA" in Montserrat Black 18pt letterspaced {ACCENT_4}, body text "{AGITATION_TEXT}" in Inter Medium 22pt darker red-brown, max 2 lines
- Block 3 SOLUTION (35% height): {ACCENT_5} rounded card, icon in {ACCENT_6} (checkmark or solution symbol), label "A SOLUCAO" in Montserrat Black 18pt letterspaced {ACCENT_7}, body text "{SOLUTION_TEXT}" in Inter Medium 22pt dark green-black, max 3 lines, plus a small hero shot of {PRODUCT_HERO_VISUAL} on the right side with soft studio lighting from top-left at 45 degrees, subtle drop shadow
- Bottom 10%: {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}", full width minus padding

STYLE:
- Editorial infographic design, copy-forward not visual-forward
- Flat UI blocks with solid color backgrounds, only the product photo has photographic lighting
- Color psychology: gray=neutral problem, red=tension, green=relief — palette does storytelling work
- High legibility at thumbnail scale, all text with correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Problem block with label
3. Agitation block with label
4. Solution block with product
5. CTA

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with tall vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top 10%: Headline centered
- 10-35%: Problem block full-width with icon and label
- 35-55%: Agitation block full-width
- 55-85%: Solution block full-width with product hero embedded
- 85-95%: Full-width CTA

Everything else (style, palette, color psychology, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with gold foil label, 300g creatine"` |
| `HEADLINE_PAS` | sim | — | `"CANSADO DE TREINAR E NAO RENDER?"` |
| `PROBLEM_TEXT` | sim | — | `"Voce treina 4x por semana, come certo, dorme bem — e mesmo assim o resultado demora a aparecer."` |
| `AGITATION_TEXT` | sim | — | `"E enquanto voce se esforca, seu musculo nao tem o combustivel certo pra explodir carga."` |
| `SOLUTION_TEXT` | sim | — | `"Creatina Douravita 300g entrega 3-5g por dia de pura energia ATP. Em 4 semanas voce sente a diferenca."` |
| `CTA_TEXT` | sim | `"QUERO TESTAR"` | `"COMECAR AGORA"` / `"VER DETALHES"` |
| `TONE` | sim | `"direct-empathetic"` | `"direct-empathetic"` / `"provocative"` / `"educational"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (dor detalhada):**
```
Treino 4x na semana, como certo, durmo bem — mas o resultado parece que nao chega. Familiar?

Quase sempre nao e preguica nem genetica. E falta do combustivel certo pro musculo trabalhar no limite.

Creatina Douravita 300g entrega 3-5g por dia. Em 4 semanas voce sente.
```

**Primary Text — Variação B (provocativa):**
```
Se voce se esforca, come certo, treina firme e mesmo assim o espelho nao muda — talvez nao seja voce.

Seja o que falta na hora do set final: creatina, a molecula mais pesquisada do planeta.

Testa 30 dias. Se nao sentir, a gente devolve.
```

**Primary Text — Variação C (educativa):**
```
A maioria do platô em treino nao vem de dieta ou tecnica. Vem de falta de ATP no musculo.

Creatina e a forma mais barata e eficaz de resolver. Dose simples: 3-5g por dia.

Douravita 300g rende 90 dias com pureza testada em lab.
```

**Título do anuncio (headline):**
- A: `Voce treina, mas nao rende?`
- B: `O que falta no seu treino`
- C: `Platô tem solucao simples`

## Variações A/B do Formato

1. **V1 — Dark Urgente:** fundo preto, bloco problema em roxo escuro, agitacao em vermelho neon, solucao em dourado. Percepcao premium-agressiva, funciona em audiencias quentes.
2. **V2 — Ilustrado Cartoon:** substituir icones line-art por ilustracoes cartoon simples (mascote com cara triste, mascote com cara alegre). Mais ludico, baixa barreira em cold audience.
3. **V3 — Depoimento Integrado:** bloco 3 (solucao) inclui foto de cliente real + frase de review em vez de produto + texto. Transforma PAS em PAS+Proof.

## Compliance (BR)

- **CDC Art. 37 (propaganda enganosa):** a dor descrita deve ser real e a solucao proposta deve entregar o beneficio prometido. Evitar generalizacoes nao comprovaveis ("todo mundo passa por isso").
- **Meta Ads:** framework PAS com tom muito negativo pode disparar politica de "personal attributes" — nao acusar o usuario ("voce e preguicoso"), manter foco na situacao.
- **Produto saude (Douravita):** nao prometer cura, emagrecimento, transformacao corporal. Limitar solucao a atributo do produto (dosagem, pureza, tempo de uso).

## Export Specs

- Formato: PNG (preferido para blocos de texto nitidos) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso max: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F151-{produto-slug}-pas-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo nao deve tentar gerar estes elementos — adicionar em overlay via Figma:
- Seta/icone do botao CTA
- Logo da marca em miniatura
- Disclaimer regulatorio ANVISA
- URL / short link
- QR code
- Selos de garantia / certificacao

## Erros Comuns

1. **Texto longo demais:** cada bloco com mais de 30 palavras vira "TL;DR ignorado". Cortar para essencia (max 3 linhas problem, 2 agitation, 3 solution).
2. **Problema e solucao desconectados:** se o problema e "cansaco" e a solucao e "creatina para forca", o salto nao fecha. Garantir ponte logica direta.
3. **Falta de cor diferenciando blocos:** se os tres blocos tem o mesmo fundo, a narrativa visual se perde. Cores precisam carregar a jornada emocional (neutro -> tensao -> alivio).
