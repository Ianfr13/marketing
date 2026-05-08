---
id: C74
template_version: 2.0
name: Transformation Story / Journey
category: E-Commerce & DTC
subcategory: Proof Carousel
industry: multi
ad_type: carousel
angles:
- transformacao
- antes-depois
- prova-social
- esperanca
- identificacao
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- retargeting
- prova-social
- emocional
- brand-authority
avoid_for:
- cold-frio-amplo
- premium-luxo-minimalista
- b2b-enterprise
event_tags:
- inicio-ano
- volta-aulas
- decisao-transformacao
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
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  unsupported:
  - id: ig_stories
    reason: Carousel nativo não existe em Stories
  - id: ig_reels_cover
    reason: Reels é vídeo — converter em Reel longo
  - id: fb_stories
    reason: Idem IG Stories
  - id: ig_explore
    reason: Explore prioriza imagem única
  - id: fb_marketplace
    reason: Marketplace aceita apenas imagem única
  - id: yt_shorts_cover
    reason: Shorts é vídeo vertical
  - id: yt_masthead
    reason: Formato 16:9 não comporta sequência
  - id: taboola_feed_thumbnail
    reason: Native single-image
  - id: gdn_leaderboard
    reason: Banners estáticos
  - id: gdn_mobile_banner
    reason: Idem GDN
template_color_defaults:
  TEXT_PRIMARY: '#1A1A2E'
  ACCENT: '#C17A4D'
---

# Transformation Story / Journey

Carrossel narrativo de transformação emocional — mais narrativo que o C64 (Case Study Deep-Dive). Conta a HISTÓRIA de uma jornada em primeira ou terceira pessoa: o fundo, o turning point, o processo emocional, o resultado humano (não só kg). Ideal para conexão afetiva forte com audiência fria e warm. Abre objeção emocional ("será que eu também consigo?") com narrativa completa.

## Psicologia

- **Narrativa tem 22x mais retenção que fato isolado (Stanford 2014):** história ativa múltiplas áreas cerebrais (emoção + memória + identificação) simultaneamente.
- **Identificação com protagonista = projeção:** ao se reconhecer no "capítulo 1" do personagem, o leitor já "planta" seu próprio capítulo final — vontade de comprar é de continuar a própria história.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: off-white filme (#F8F4E9) ou bege-memória (#EFE6D4) — evoca álbum de família
- Headings: charcoal #2C2C2C
- Accent emocional: cobre-âmbar (#C17A4D) ou verde-sábio (#7C9A6B)
- Texto body: grafite #374151
- Número de capítulo: Playfair serif letra grande ("capítulo I", "II", "III")
- Fotos: naturais, levemente desbotadas (estética de álbum honesto)
- Slide capa e CTA: fundo charcoal com accent cobre

**Tipografia:**
- Título da história (capa): Playfair Display Italic 60pt (elegante, editorial)
- "CAPÍTULO {N}" em romano: Playfair Display 32pt cobre accent
- Heading do capítulo: Montserrat Bold 38pt charcoal
- Body narrativa: Inter Regular 22pt grafite, line-height 1.6 (espaçamento "livro")
- Quote destaque: Playfair Italic 26pt charcoal
- Legenda de foto: Inter SemiBold 16pt letter-spacing +2 cinza
- CTA: Montserrat Bold uppercase 26pt

**Iluminação das fotos:** natural light documental, tom dourado ou overcast suave. Aceitar grão visível (6-8%), leve desfoque em momento emocional. Fotos com sensação "álbum pessoal" — não estúdio. Drop shadow 45° blur 18px opacidade 22%.

**Fundo:** off-white + 5% grain + textura de papel envelhecido 4% opcional. Separador entre capítulos em ornamentador serif pequeno ("✦" ou trigame floral simples em cobre).

**Consistência:** header "UMA HISTÓRIA | {PROTAGONIST_FIRST_NAME}" top-left, counter top-right, footer com "capítulo X / Y".

## Sequência de Slides

**Total: 8 slides (flexível 6-10).** Estrutura padrão Transformation Journey:

- **Slide 1 — Capa/Título da História:** foto retrato grande do protagonista (hoje, feliz) + título editorial + "uma história de X" + data.
- **Slide 2 — Capítulo I: Onde Começou:** foto do passado (ou foto atual em clima baixo) + contexto emocional de onde começou.
- **Slide 3 — Capítulo II: O Ponto de Virada:** o momento específico que mudou tudo (dia, frase, exame, evento).
- **Slide 4 — Capítulo III: A Decisão:** o que decidiu mudar, com quem decidiu, o que foi necessário.
- **Slide 5 — Capítulo IV: O Processo Real:** como foi na prática — dias difíceis, vitórias pequenas, hábitos construídos.
- **Slide 6 — Capítulo V: Agora:** vida atual, foto presente, ganhos emocionais (não só físicos).
- **Slide 7 — Quote + Aprendizado:** frase definitiva do protagonista + 1-2 lições.
- **Slide 8 — Convite Suave + CTA:** "se isso ressoa, talvez seu capítulo I comece hoje" + CTA gentil + produto.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de capítulo (2-6):
1. Header (7%): "UMA HISTÓRIA | {PROTAGONIST_FIRST_NAME}" charcoal esquerda, counter direita
2. "CAPÍTULO {N}" em serif cobre accent centralizado acima
3. Heading do capítulo abaixo em bold 38pt
4. Foto documental à direita (40% width, 60% height) ou full-bleed horizontal em alguns
5. Corpo narrativo à esquerda 4-6 linhas (Inter Regular livro-feel)
6. Legenda pequena sob foto em letter-spacing +2
7. Ornamento separador cobre no rodapé ("✦")
8. Footer (7%): "capítulo {N}/{TOTAL_CHAPTERS}" + brand + counter

Slide capa (1): foto grande full-bleed levemente dessaturada + overlay navy 30% + título em serif italic grande branco.
Slide quote (7): fundo creme + quote serif centralizado + foto pequena circular do protagonista.
Slide CTA (8): foto protagonista sorrindo + convite gentil + produto à direita + CTA cobre.

**9:16 (vertical):** NÃO SUPORTADO — carousel nativo Meta apenas em Feed.

**16:9:** NÃO SUPORTADO. Narrativa editorial precisa da verticalidade.

## Prompt Template Nano Banana Pro

**Contexto geral:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Header "UMA HISTÓRIA | {PROTAGONIST_FIRST_NAME}" top-left, counter top-right
- Style: editorial memoir/album, warm honest documentary, correct spelling mandatory, no over-retouching, no stock-photo feel

### Slide 1 (Capa)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a Transformation Story carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed documentary editorial portrait "{COVER_PORTRAIT_DESCRIPTION}" — the protagonist today, warm honest smile, natural window light from top-left 45 degrees, soft film grain 6%, authentic Brazilian features, non-stock expression
- Dark overlay gradient {TEXT_PRIMARY} at 35% opacity over the bottom two-thirds for text legibility
- Top label "UMA HISTÓRIA" in copper {ACCENT} Inter Bold uppercase 22pt letter-spacing +3
- Center-lower: title "{STORY_TITLE}" in white Playfair Display Italic 60pt max 3 lines — editorial memoir feel
- Below title: "uma história de {STORY_THEME}" in white Playfair Italic 26pt 85%
- Below: metadata "{PROTAGONIST_NAME}, {PROTAGONIST_AGE} — {TIME_SPAN}" in white Inter SemiBold 20pt letter-spacing +2
- Bottom-center: copper arrow ">" with caption "deslize com calma" Inter Medium 18pt white 80%
- Top-right: counter "1/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 14pt white 60%

STYLE: editorial memoir cover, cinematic warm, Output text in {LANGUAGE}, correct spelling mandatory

LAYER PRIORITY:
1. Cover portrait
2. Story title
3. Uma história label
4. Protagonist metadata
5. Swipe indicator
6. Brand/counter
```

### Slide 2-6 (Capítulo)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Transformation Story carousel, CHAPTER slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: warm off-white film #F8F4E9 with 5% paper grain and 4% vintage fiber texture
- Top header (7%): "UMA HISTÓRIA | {PROTAGONIST_FIRST_NAME}" in Inter Bold uppercase 16pt charcoal #2C2C2C letter-spacing +2, counter right
- Top-center: "CAPÍTULO {CHAPTER_ROMAN}" in Playfair Display 30pt copper #C17A4D letter-spacing +3
- Below: chapter heading "{CHAPTER_HEADING}" in Montserrat Bold 38pt charcoal max 2 lines
- Split content area:
  - Left column (55% width): narrative body "{CHAPTER_NARRATIVE}" in Inter Regular 22pt graphite #374151, max 8 lines, line-height 1.6 (book-like spacing)
  - Right column (40% width): documentary photo "{CHAPTER_PHOTO_DESCRIPTION}" in honest warm natural light 45 degrees, subtle film grain 6%, slight vintage color grade, framed subtly with 8px cream border, small shadow, occupies 60% frame height
- Below photo: small caption "{PHOTO_CAPTION}" in Inter SemiBold 14pt letter-spacing +2 gray 70%
- Center bottom: small serif ornament "✦" in copper 24pt
- Footer (7%): "capítulo {CHAPTER_NUMBER} de {TOTAL_CHAPTERS}" in charcoal 60% + "{BRAND_NAME}" left + counter right

STYLE: editorial memoir chapter page, book-like typography, warm honest photography, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Chapter narrative
2. Chapter photo
3. Chapter heading
4. CAPÍTULO label
5. Photo caption
6. Ornament
7. Header + footer
```

### Slide 7 (Quote + Aprendizado)

```
Create slide 7 of {TOTAL_SLIDES} for Transformation Story carousel, QUOTE slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: warm off-white #F8F4E9 with 5% paper grain
- Top header identical
- Center-top: large opening serif quote mark in copper #C17A4D at 25% frame height
- Center: quote text "{KEY_QUOTE}" in Playfair Display Italic 38pt charcoal #2C2C2C, max 5 lines
- Below quote: attribution "— {PROTAGONIST_NAME}, hoje" in Inter SemiBold 20pt charcoal 80%
- Below attribution: small circular photo crop of the protagonist today, 15% frame height
- Bottom section: two mini-lessons boxes side by side, each with:
  - "LIÇÃO" label copper uppercase 14pt letter-spacing +2
  - lesson text "{LESSON_TEXT}" in Inter Regular 18pt graphite italic max 3 lines
- Footer with ornament + brand + counter

STYLE: editorial quote chapter, intimate reflective, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Quote text
2. Attribution + photo
3. Lesson boxes
4. Quote mark ornament
5. Header + footer
```

### Slide 8 (Convite Suave + CTA)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for Transformation Story carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: warm charcoal #2C2C2C with subtle 5% grain, bookend with cover
- Upper 40%: horizontal strip showing protagonist-then on left (subtle desaturation) and protagonist-now on right (full color), subtle 3px copper divider between — "antes" and "depois" labels in copper uppercase 14pt
- Below strip: invitation headline "{CTA_HEADLINE}" in white Playfair Display Italic 42pt max 3 lines
- Below headline: bridge copy "{BRIDGE_COPY}" in white Inter Regular 22pt 80% max 3 lines
- Center-right: product hero "{PRODUCT_HERO_VISUAL}" with warm soft lighting, 25% width
- Rectangular copper #C17A4D CTA button with white bold text "{CTA_TEXT}", 45% width, 8px rounded corners
- Below CTA: micro line "{CTA_MICRO}" in white 70% Inter Regular 18pt
- Below micro: disclaimer "Resultados individuais — esta história é real e autorizada" in white 50% Inter Italic 14pt
- Top-right: counter "{TOTAL_SLIDES}/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 16pt white 70%

STYLE: editorial invitation finale, emotional bookend, soft CTA with product, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Before/after strip
2. Invitation headline
3. CTA button
4. Bridge copy
5. Product hero
6. Disclaimer
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `STORY_TITLE` | sim | — | `"O dia que o sofá perdeu"` |
| `STORY_THEME` | sim | — | `"coragem depois dos 60"` |
| `PROTAGONIST_NAME` | sim | — | `"Helena Queiroz"` |
| `PROTAGONIST_FIRST_NAME` | sim | — | `"Helena"` |
| `PROTAGONIST_AGE` | sim | — | `"64"` |
| `TIME_SPAN` | sim | — | `"setembro 2024 → abril 2026"` |
| `COVER_PORTRAIT_DESCRIPTION` | sim | — | `"brazilian woman 64, short silver hair, warm honest smile, soft natural window light, linen shirt, no makeup"` |
| `TOTAL_SLIDES` | sim | `"8"` | `"7"` / `"8"` / `"9"` |
| `TOTAL_CHAPTERS` | sim | `"5"` | `"4"` / `"5"` / `"6"` |
| `SLIDE_NUMBER` | sim | — | `"4"` |
| `CHAPTER_NUMBER` | sim | — | `"3"` |
| `CHAPTER_ROMAN` | sim | — | `"III"` |
| `CHAPTER_HEADING` | sim | — | `"O dia em que o exame mudou tudo"` |
| `CHAPTER_NARRATIVE` | sim | — | `"Dezembro de 2024. Exame de densitometria: osteopenia avançada. O médico falou em 4 anos até fratura provável."` |
| `CHAPTER_PHOTO_DESCRIPTION` | sim | — | `"hands holding medical exam paper on a kitchen table, natural overhead light, subtle vulnerability"` |
| `PHOTO_CAPTION` | sim | — | `"O EXAME — DEZ/24"` |
| `KEY_QUOTE` | sim | — | `"Achei que 64 era pra diminuir. Era pra começar."` |
| `LESSON_TEXT` | sim | — | `"O corpo aos 60+ responde. Só não é mais intuitivo — é intencional."` |
| `CTA_HEADLINE` | sim | — | `"Seu capítulo I pode começar hoje"` |
| `BRIDGE_COPY` | sim | — | `"O protocolo que a Helena seguiu começou com 3g de creatina todo dia."` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar of Douravita creatine 300g with gold foil label"` |
| `CTA_TEXT` | sim | `"COMEÇAR MINHA HISTÓRIA"` | `"VER PROTOCOLO"` |
| `CTA_MICRO` | não | — | `"kit completo — frete grátis"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"memorialistico-intimista"` | `"memorialistico-intimista"` / `"jornalistico"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"premium"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (emocional):**
```
A Helena parou de pular elástico aos 62.

Uma neta de 6 anos e um exame de densitometria mudaram tudo.

18 meses depois, ela voltou. Essa é a história — 8 capítulos curtos.
```

**Primary Text — Variação B (identificação):**
```
"Achei que 64 era pra diminuir. Era pra começar."
— Helena Queiroz, Curitiba.

Uma história em 5 capítulos. Sem milagre. Com coragem.

Desliza e veja.
```

**Primary Text — Variação C (convite direto):**
```
Se você está no capítulo I — o do "vovó não faz mais isso" — essa história é pra você.

Helena tinha 64. Agora tem 66 e pula elástico.

Desliza e descobre como começou.
```

**Título do anúncio (headline):**
- A: `A história da Helena`
- B: `64 anos — e voltou a pular`
- C: `O dia que o sofá perdeu`

## Variações A/B do Formato

1. **V1 — Primeira Pessoa (Founder-Narrada):** narrar em 1ª pessoa pelo fundador ("essa é minha história"). Converte excelentemente em marcas founder-led, mas amarra a marca à biografia — difícil escalar com múltiplas histórias.
2. **V2 — Journey Multi-Pessoa (3 micro-histórias):** 3 protagonistas com 2 slides cada em vez de 1 profundo. Cobre mais perfis (idade/gênero), menos profundidade emocional.
3. **V3 — Jornada em Vídeo-Embedded (com thumb de Reel):** slide final tem thumb de vídeo depoimento real — clicável. Aumenta engajamento, redireciona pro Reels.

## Compliance (BR)

- **CDC + Art. 37:** história deve ser verdadeira e autorizada por escrito. Foto precisa de release assinado. Exames mencionados precisam existir.
- **Meta Ads:** testemunho emocional forte de saúde precisa de disclaimer visível ("resultados individuais — história real e autorizada"). Evitar "curou", "acabou com a doença" — substituir por "voltou", "retomou".
- **ANVISA (suplementos Douravita):** NÃO pode associar creatina a tratamento de osteopenia. Enquadrar como "apoio a rotina de força e hábitos" — creatina melhora força/massa, isso ajuda qualidade de vida. Nunca "cura osso".

## Export Specs

- Formato: PNG (preferido, preserva textura editorial) ou JPG 92%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo aspect ratio em todos os slides do set
- Nome do arquivo: `C74-historia-{protagonista-slug}-slide-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Seta "deslize" precisa
- Logo Douravita real
- QR code / short link no slide CTA
- Ornamentos serif (Nano Banana às vezes distorce "✦")
- Datas manuscritas reais (Nano Banana erra datas específicas)
- Disclaimer de "história real e autorizada" em fine print
- Tratamento de cor coerente entre todas as fotos (LUT único filme warm)
- Recorte circular preciso da foto protagonista no slide quote/CTA

## Erros Comuns

1. **Slide 1 com foto genérica de stock:** a cara na capa ancora a história inteira. Foto real documental, não estúdio polido — ou o pacto de verdade quebra antes de começar.
2. **Narrativa só em fatos (sem emoção):** contar "aos 62 peso X, aos 64 peso Y" é relatório, não história. A alma está nas frases pequenas ("vovó já não pula mais") — essas são o que o leitor vai lembrar.
3. **CTA agressivo demais no final:** formato é emocional. "COMPRE AGORA 40% OFF" quebra o contrato narrativo. Usar convite gentil ("seu capítulo I pode começar hoje") + CTA pro produto, não pra liquidação.
