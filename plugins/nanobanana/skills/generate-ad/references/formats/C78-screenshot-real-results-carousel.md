---
id: C78
template_version: 2.0
name: Screenshot / Real Results Carousel
category: E-Commerce & DTC
subcategory: Social Proof Carousel
industry: multi
ad_type: carousel
angles:
- prova-social
- resultados
- transparencia
- autoridade
- conversao
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao
- social-proof
- retargeting
- objection-handling
- infoproduto
avoid_for:
- cold-audience-premium
- brand-awareness-puro
- tofu-educativo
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
    supported: false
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
    reason: Carousel nativo não existe em Stories — usar sequência de Stories
  - id: ig_reels_cover
    reason: Reels é vídeo — converter em vídeo de prints
  - id: fb_stories
    reason: Idem IG Stories
  - id: ig_explore
    reason: Explore prioriza imagem única e Reels
  - id: fb_marketplace
    reason: Marketplace aceita apenas imagem única
  - id: yt_shorts_cover
    reason: Shorts é vídeo vertical
  - id: yt_masthead
    reason: Formato 16:9 wide não comporta sequência
  - id: taboola_feed_thumbnail
    reason: Native single-image, não aceita carousel
  - id: gdn_leaderboard
    reason: Banners estáticos, não suportam swipe
  - id: gdn_mobile_banner
    reason: Idem GDN
template_color_defaults:
  BG_PRIMARY: '#1A1A2E'
  ACCENT: '#FFD60A'
  TEXT_MUTED: '#D1D5DB'
---

# Screenshot / Real Results Carousel

Carrossel de prova social construído a partir de screenshots reais — depoimentos de WhatsApp, reviews de Instagram, prints de dashboard de vendas, comentários em posts, notificações de PIX recebido, mensagens de agradecimento. Cada slide é um print autêntico emoldurado de forma limpa, com destaque tipográfico ao lado. O formato mais convertedor em MOFU/BOFU porque transfere a credibilidade de terceiros (cliente real) para a marca.

## Psicologia

- **Prova social irrefutável:** um print de WhatsApp parece impossível de falsificar (mesmo que possa ser), ativando o viés de "vi com meus olhos". Reduz objeção em 40-60% em públicos quentes.
- **Transferência de autoridade:** quando o cérebro lê um depoimento escrito à mão por outra pessoa, processa como endosso pessoal, não publicidade. Confiança sobe 3x vs. copy escrita pela marca.
- **Acumulação quantitativa:** 5 prints diferentes em sequência criam sensação de volume ("todo mundo está comprando"), ativando conformidade social.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: navy profundo (#1A1A2E) ou cinza chumbo (#1F2937) — contrasta com prints claros
- Moldura do print: branco #FFFFFF com sombra sutil (simula papel/celular)
- Headings: branco (#FFFFFF) ou amarelo destaque (#FFD60A) para números/metricas
- Texto secundário: cinza claro (#D1D5DB)
- Accent de highlight (marcação fluorescente no print): amarelo #FFF176 em 40% opacidade
- CTA: verde #10B981 ou coral #E94560

**Tipografia:**
- Chrome/UI do print: fidelidade total — mesma fonte nativa do app (SF Pro em iOS, Roboto em Android, Helvetica em web). Não inventar.
- Título overlay do slide: Montserrat Bold 36-44pt branco
- Destaque do print em "marca-texto" amarelo: a frase-chave do depoimento sobressaltada
- Caption explicativa abaixo do print: Inter Regular 20pt cinza claro, max 2 linhas
- CTA: Montserrat Bold uppercase 24pt

**Iluminação/estilo visual:** os prints em si são flat (sem reiluminação — é um screenshot). A moldura ao redor pode receber sombra projetada sutil (45°, blur 30px, opacidade 25%) simulando "print sobre mesa escura" ou "celular apoiado sobre papel". Nunca aplicar filtro no conteúdo do print — manter autenticidade.

**Fundo:** cor sólida navy/grafite com 4% noise + leve gradiente radial. Em alguns slides, foto desfocada de fundo (ex: mão segurando celular fora de foco) dá profundidade sem competir com o print.

**Consistência entre slides:** header fixo "PROVAS REAIS | PRINT {N}" esquerda, slide counter direita. Rodapé com legenda "print autêntico — pode auditar em nosso site" em Inter italic 14pt cinza. Adicionar watermark discreto "{BRAND}.com.br" no canto inferior de cada print para prevenir que concorrentes reaproveitem.

## Sequência de Slides

**Total: 7 slides (flexível 6-9).** Estrutura padrão Screenshot:

- **Slide 1 — Capa/Promessa:** headline "5 PRINTS QUE MUDARAM NOSSA SEMANA" + subtítulo "Sem edição, sem filtro" + ícone grande de celular.
- **Slide 2 — Print 1 (depoimento WhatsApp):** mensagem de cliente em bolha verde/branco do WhatsApp com destaque amarelo na frase-chave. Overlay título: "O OMBRO VOLTOU AOS 63".
- **Slide 3 — Print 2 (review Instagram):** print de DM ou stories reposted pela cliente. Overlay: "ACORDA SEM DOR".
- **Slide 4 — Print 3 (métrica/dashboard):** print de dashboard de pedidos semana ou gráfico de recompra. Overlay: "83% RECOMPRARAM NO 2º MÊS".
- **Slide 5 — Print 4 (comentário orgânico em post):** print de comentário público em post da marca com like/response. Overlay: "NÃO ESPERAVA ESSE RESULTADO".
- **Slide 6 — Print 5 (email/ticket de suporte convertendo em elogio):** print de conversa com o atendimento que virou depoimento. Overlay: "E VIROU FÃ".
- **Slide 7 — CTA Final:** "QUE TAL O SEU PRINT SER O PRÓXIMO?" + botão CTA + social proof agregada (+12 mil clientes) + logo.

Todos os prints devem ter elementos de autenticidade preservados — horário, avatar pixelado do cliente (por privacidade), nome parcialmente ocultado ("Carla M.***"), carimbo de data visível.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de print (2-6):
1. Header superior (8% altura): "PROVAS REAIS | PRINT {N} DE {TOTAL}" esquerda, slide counter direita
2. Título overlay grande (12% altura): frase de destaque do print em Montserrat Bold uppercase branco 40pt (ex: "O OMBRO VOLTOU AOS 63")
3. Área central (60% altura): print do WhatsApp/Instagram/dashboard emoldurado em cartão branco com sombra 45° blur 30px, tilt sutil 2-3° (parece "caído sobre mesa"). Dentro do print:
   - Chrome nativo do app (barra de status iOS/Android com bateria, sinal, horário real)
   - Conteúdo do print: bolhas de mensagem, reviews, métricas
   - Marca-texto amarelo sobre a frase/número-chave (highlighter fluorescente 40% opacidade)
4. Caption contextual (10% altura): Inter Regular 20pt cinza claro explicando quem escreveu e quando (ex: "Carla M., 58, São Paulo — 12 abril 2026")
5. Rodapé (10% altura): "{BRAND_NAME}.com.br — todos os prints auditáveis" Inter italic 14pt cinza + mini-barra de progresso

Slide capa (1): fundo navy + ícone de celular gigante flutuando + headline centralizada + seta "deslize".
Slide CTA (final): fundo navy inteiro + headline "QUE TAL O SEU PRINT SER O PRÓXIMO?" + imagem de produto pequena + botão CTA verde retangular + contador agregado "+12.000 pessoas já compraram".

**9:16 (vertical):** NÃO SUPORTADO — carousel nativo Meta apenas em Feed. Para distribuição vertical, usar sequência de Stories com 1 print por Story.

**16:9:** NÃO SUPORTADO. Wide horizontal quebra o formato de print de celular.

## Prompt Template Nano Banana Pro

**Contexto geral para TODOS os slides:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Consistent 80px safe-zone, header "PROVAS REAIS | PRINT X DE N" top-left, brand "{BRAND_NAME}" footer
- Style: editorial dark gallery of authentic screenshots, framed like printed photos on navy backdrop, correct spelling mandatory, no shadows behind overlay text
- IMPORTANT: each screenshot must preserve native app chrome (status bar, timestamps) to convey authenticity

### Slide 1 (Capa)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a Screenshot/Real Results carousel about {RESULTS_TOPIC} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: {BG_PRIMARY} with 4% film grain and subtle radial gradient 15% lighter from center
- Top-center label "PROVAS REAIS" in Inter Bold uppercase 24pt {ACCENT}, letter-spacing +3
- Center hero element: stylized smartphone frame 400x700px slightly tilted 5 degrees, showing a blurred generic messaging app interface (suggest authenticity without being legible), soft glow around the phone
- Below phone: main headline "{COVER_HEADLINE}" Montserrat Bold uppercase 54pt white, max 3 lines, center-aligned
- Subheadline "{COVER_SUBHEADLINE}" Inter Regular 22pt {TEXT_MUTED}, max 2 lines, center-aligned
- Bottom-center: small yellow arrow "←" with caption "deslize e veja" Inter Medium 18pt white 80%
- Top-right corner: slide counter "1/{TOTAL_SLIDES}" Inter Medium white 60% opacity
- Bottom-left: "{BRAND_NAME}" brand mark Inter Regular 16pt white 70%

STYLE: editorial dark gallery cover, authentic print teaser, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Smartphone hero
2. Cover headline
3. Proof label
4. Subheadline
5. Swipe indicator
```

### Slide 2-N (Print Real)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Screenshot/Real Results carousel about {RESULTS_TOPIC} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: deep navy #1A1A2E with 4% grain, subtle radial gradient
- Top header strip (8% height): "PROVAS REAIS | PRINT {STEP_NUMBER} DE {TOTAL_STEPS}" in Inter Bold uppercase 20pt white letter-spacing +2, slide counter "{SLIDE_NUMBER}/{TOTAL_SLIDES}" right-side white 60%
- Overlay headline (12% height below header): "{HIGHLIGHT_QUOTE}" in Montserrat Bold uppercase 40pt white, max 2 lines, center-aligned, with key phrase underlined in yellow #FFF176 highlight 40% opacity
- Center main element (60% height): white card 880x900px with soft drop shadow (45-degree, blur 30px, 25% opacity), tilted 2 degrees, containing an authentic-looking {SCREENSHOT_TYPE} screenshot:
  - "{SCREENSHOT_TYPE}" options: WhatsApp conversation (green/white bubbles), Instagram DM, Instagram comment thread, order dashboard with metrics, email client, Shopify/Stripe notification
  - Preserve native chrome: status bar showing real time "09:47", battery, signal
  - Content "{SCREENSHOT_BODY}" — multi-line message or metric display
  - Author name partially anonymized "{AUTHOR_NAME_MASKED}" (e.g., "Carla M.***") with small avatar circle pixelated/blurred
  - Timestamp "{SCREENSHOT_TIMESTAMP}" visible
  - Yellow highlighter mark #FFF176 at 40% opacity across the key phrase "{KEY_PHRASE_HIGHLIGHTED}"
  - Small watermark "{BRAND_NAME}.com.br" bottom-right corner 10pt gray 50% (anti-theft)
- Below card (10% height): caption "{CAPTION_CONTEXT}" in Inter Regular 20pt light-gray #D1D5DB, max 2 lines, center-aligned (e.g., "Carla M., 58, São Paulo — 12 abril 2026")
- Bottom footer (10% height): "{BRAND_NAME}.com.br — prints auditáveis no site" Inter italic 14pt gray 60% bottom-left, mini-progress bar bottom-right

STYLE: editorial dark gallery of authentic screenshots, framed like print on navy, preserve native app fidelity, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Screenshot card
2. Overlay headline with highlight
3. Caption context
4. Header + footer
5. Background texture
```

### Slide Final (CTA)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for Screenshot/Real Results carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: deep navy #1A1A2E with 4% grain, matches cover for bookend effect
- Top-center label "E O SEU PRÓXIMO?" in yellow #FFD60A Inter Bold uppercase 22pt letter-spacing +3
- Main headline "{CTA_HEADLINE}" Montserrat Bold uppercase 52pt white, max 3 lines, center-aligned
- Center: product hero "{PRODUCT_FINAL_VISUAL}" with studio lighting from 45-degree top-left, soft shadow, occupying 30% of frame height
- Below product: big aggregated number "{BIG_NUMBER}" Montserrat Black 120pt yellow #FFD60A (e.g., "12.000"), with caption below "{BIG_NUMBER_CAPTION}" Inter SemiBold 22pt white (e.g., "brasileiros 55+ já compraram")
- Below: rectangular green #10B981 CTA button with white Montserrat Bold 24pt text "{CTA_TEXT}", 45% width, 8px rounded corners
- Below CTA: social proof "{SOCIAL_PROOF_LINE}" Inter SemiBold 20pt white 80%, max 2 lines
- Top-right: counter "{TOTAL_SLIDES}/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 16pt white 70%

STYLE: navy bookend with big-number authority, high contrast CTA, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Big aggregated number
2. CTA button
3. CTA headline
4. Product visual
5. Social proof
6. Brand mark
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `RESULTS_TOPIC` | sim | — | `"Prints reais de clientes 55+ da Douravita"` |
| `COVER_HEADLINE` | sim | — | `"5 PRINTS QUE MUDARAM NOSSA SEMANA"` |
| `COVER_SUBHEADLINE` | sim | — | `"Sem edição, sem filtro. Só o que chegou."` |
| `TOTAL_SLIDES` | sim | `"7"` | `"6"` / `"7"` / `"9"` |
| `TOTAL_STEPS` | sim | `"5"` | total slides - 2 de moldura |
| `SLIDE_NUMBER` | sim | — | `"3"` |
| `STEP_NUMBER` | sim | — | `"2"` |
| `SCREENSHOT_TYPE` | sim | — | `"WhatsApp conversation"` / `"Instagram DM"` / `"order dashboard"` / `"email thread"` |
| `SCREENSHOT_BODY` | sim | — | `"Oi, só passando pra agradecer. Depois de 2 meses tomando, acordei hoje sem dor no ombro pela primeira vez em 5 anos."` |
| `AUTHOR_NAME_MASKED` | sim | — | `"Carla M.***"` |
| `SCREENSHOT_TIMESTAMP` | sim | — | `"12 abr 2026, 09:47"` |
| `KEY_PHRASE_HIGHLIGHTED` | sim | — | `"acordei hoje sem dor"` |
| `HIGHLIGHT_QUOTE` | sim | — | `"O OMBRO VOLTOU AOS 63"` |
| `CAPTION_CONTEXT` | sim | — | `"Carla M., 58, São Paulo — 12 abril 2026"` |
| `PRODUCT_FINAL_VISUAL` | sim | — | `"matte-black Douravita creatine 300g jar on navy surface, studio lighting"` |
| `CTA_HEADLINE` | sim | — | `"QUE TAL O SEU PRINT SER O PRÓXIMO?"` |
| `CTA_TEXT` | sim | `"QUERO MEU POTE"` | `"QUERO MEU POTE"` / `"COMEÇAR AGORA"` |
| `BIG_NUMBER` | sim | — | `"12.000"` |
| `BIG_NUMBER_CAPTION` | sim | — | `"brasileiros 55+ já compraram"` |
| `SOCIAL_PROOF_LINE` | sim | — | `"83% recompram no 2º mês — confira no nosso site"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"prova-autoridade"` | `"prova-autoridade"` / `"direto"` / `"emocional"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"casual"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (prova direta):**
```
5 prints que chegaram essa semana. Sem edição, sem filtro.

WhatsApp, DM, dashboard, comentário, email. Todos reais, todos auditáveis.

👉 Deslize
🔍 Todos os prints estão no site — link na bio
```

**Primary Text — Variação B (autoridade agregada):**
```
A gente vende porque funciona. Mas não precisa acreditar na gente.

Aqui estão 5 prints dessa semana — WhatsApp, DM, dashboard, email.

Deslize e veja quem nunca esperou esse resultado.
```

**Primary Text — Variação C (convite social):**
```
Ano passado o ombro da Carla não subia. Essa semana ela mandou esse print.

A gente juntou os 5 melhores da semana.

👆 Deslize e veja se vale pra você.
```

**Título do anúncio (headline):**
- A: `5 prints reais da semana`
- B: `Não acredita? Olha o print.`
- C: `O que chegou no WhatsApp`

## Variações A/B do Formato

1. **V1 — Galeria Maximalista (9 prints em mosaico):** slide 2-6 substituído por único slide com 9 prints em grade 3x3 + zoom no principal. Mais impacto de volume, menos storytelling individual — bom para audiência quente já aquecida.
2. **V2 — Vídeo em Print Lapse:** carousel vira um Reel onde cada print aparece por 1.5s com som de notificação de WhatsApp. Multiplica engajamento em 3-4x mas tira da categoria "estático carousel".
3. **V3 — Before/After em Print:** cada print é um par — print antigo ("3 meses atrás") vs print atual ("ontem"). Mostra evolução temporal da mesma pessoa. Exige cliente disposto a mandar dois pontos no tempo.

## Compliance (BR)

- **LGPD + CDC:** screenshots com nome/foto de cliente exigem consentimento escrito explícito e documentado. Anonimizar nome ("Carla M.***") e pixelar avatar reduz risco mas NÃO substitui consentimento se a pessoa for identificável.
- **Meta Ads:** depoimentos em prints precisam ter disclaimer "resultados individuais podem variar" no fine print da legenda. Meta bloqueia claims absolutos ("todo mundo sente X").
- **ANVISA (suplementos Douravita):** depoimento pode dizer "senti mais força", "acordei sem dor" (experiência subjetiva). Não pode generalizar como "cura" ou "tratamento". Manter depoimento em primeira pessoa e marcar como "opinião do cliente".
- **Prints auditáveis:** manter página pública com a lista de prints originais (link na legenda). Meta e Procon verificam autenticidade em campanhas escaladas.

## Export Specs

- Formato: PNG (preferido — prints exigem nitidez de texto) ou JPG 95%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo fundo navy em todos os slides, mesma moldura branca com sombra 45°
- Nome do arquivo: `C78-{campaign-slug}-slide-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Prints REAIS substituindo os gerados por AI (o Nano Banana simula bem, mas o ideal é usar screenshot autêntico depois — mais honesto e auditável)
- Marca-texto amarelo fluorescente vetorial sobre a frase-chave (mais controlado)
- Watermark "{brand}.com.br" em cada print (anti-plágio de concorrentes)
- Logo real da marca
- QR code / short link no slide CTA
- Fine print legal: "resultados individuais podem variar — consentimento arquivado"
- Link "auditar prints em {brand}.com.br/provas" na legenda do post

## Erros Comuns

1. **Prints claramente fabricados:** tipografia errada do WhatsApp, hora impossível ("25:61"), avatar genérico padrão, ausência de chrome nativo. Reduz credibilidade em 70%+ imediatamente. Sempre usar prints reais ou simular com precisão total do app nativo.
2. **Destaque amarelo na frase errada:** highlighter em frase genérica ("muito bom") desperdiça o recurso. Marcar APENAS a frase de maior impacto emocional ou quantitativo ("acordei sem dor", "83% recompraram").
3. **CTA final sem "seu print pode ser o próximo":** o slide 7 precisa convidar explicitamente o espectador a virar o próximo print — senão o efeito de prova social não fecha em conversão. Evitar "Saiba mais" — usar "Quero meu pote" ou "Quero ser o próximo".
