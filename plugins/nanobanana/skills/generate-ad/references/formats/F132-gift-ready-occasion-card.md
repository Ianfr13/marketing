---
id: F132
template_version: 2.0
name: Gift-Ready / Occasion Card
category: E-Commerce & DTC
subcategory: Seasonal & Gifting
industry: multi
ad_type: static
angles: [presente, ocasiao, sazonal, emocional, thoughtful-gift]
funnel_stages: [tofu, mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, conversao-direta, seasonal-campaigns, gift-guide]
avoid_for: [b2b-enterprise, clinical-categories, cold-non-relational-audience]
event_tags: [dia-das-maes, dia-dos-pais, natal, valentines, birthday, graduation]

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
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — embalagem de presente em thumb pequeno perde detalhe" }
    - { id: taboola_midarticle,     reason: "Native — tom sazonal/emocional não encaixa em editorial hard news" }
    - { id: yt_masthead,            reason: "16:9 — composição vertical do presente não traduz para wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — caixa de presente ilegível em banner estreito" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para cena emocional + produto" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res desktop — detalhes da embalagem perdem textura" }
---

# Gift-Ready / Occasion Card

Anúncio estático emocional que posiciona o produto como presente ideal para uma ocasião específica (Dia das Mães, Dia dos Pais, Natal, aniversário). Mostra produto embalado em gift wrap + fita, acompanhado de cartão/tag com mensagem e ambientação sazonal. Converte bem porque remove a fricção de "não sei o que dar" e transforma o produto em solução emocional.

## Psicologia

- **Alívio cognitivo (decision fatigue):** escolher presente é decisão custosa — um anúncio que diz "esse é o presente certo pro seu pai" elimina o trabalho mental.
- **Gratificação antecipada:** visualizar o momento de entregar o presente ativa neurônios de recompensa social, tornando a compra emocional mais rápida.

## Visual DNA

**Paleta (uso exato) — depende da ocasião:**
- **Dia das Mães:** rosa suave (#FFE4E1), dourado (#D4AF37), creme (#FDF6EC) + pequenas flores secas
- **Dia dos Pais:** verde-musgo (#556B5D), marrom couro (#8B5A3C), marfim (#FDFBF7) + acentos rústicos
- **Natal:** vermelho profundo (#B91C1C), verde pinheiro (#064E3B), dourado (#D4AF37), branco (#FFFFFF)
- **Aniversário genérico:** pastel variado (rosa + amarelo + azul claro) + confete
- Embalagem: papel kraft bege (#C9A876), papel seda, fita de cetim, cartão tag com borda irregular

**Tipografia:**
- Título da ocasião ("DIA DAS MÃES"): Playfair Display Italic ou script caligrafada (Alex Brush, Dancing Script), 40-52pt
- Sub-título ("Para quem ensinou tudo"): Inter Regular, 20-24pt
- Mensagem no tag/cartão: caligrafia manuscrita
- CTA: Montserrat Bold caixa alta, 22pt — contrasta com o tom delicado

**Iluminação:** luz natural de janela à direita, golden hour (5500K), **soft** com pouca sombra, atmosfera acolhedora. Sombras sob os objetos orgânicas e suaves. Bokeh leve no fundo (f/2.8-4).

**Fundo:** superfície texturizada (linho dobrado, madeira clara com veio visível, mármore cremoso) — realista e tátil. Pode incluir elementos sazonais ao fundo desfocados (pinheiro para Natal, flores para Dia das Mães).

**Saturação:** cores dessaturadas -15% para tom editorial/fotográfico. Produto mantém cor natural com leve aumento de saturação (+5%). Grão de filme 5%.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Cena em plano médio: mesa/bancada com produto embalado como presente, fita laçada
2. Tag/cartão pendurado no laço com mensagem manuscrita visível ("Feliz Dia das Mães")
3. Elementos decorativos (flores secas, pinheiro, confete) espalhados naturalmente
4. Headline em script/serifada no topo ou canto: "O PRESENTE QUE ELA VAI LEMBRAR"
5. Sub-headline em sans-serif: "Dia das Mães Douravita"
6. CTA retangular na base: "VER PRESENTES"
7. Opcional: micro-badge "Entrega até 10 Mai" no canto

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-20%: Headline em script elegante
- 20-75%: Cena em overhead ou plano médio vertical — presente central, props ao redor, tag visível
- 75-85%: Sub-headline + pequena mensagem
- 85-92%: CTA full-width
- 92-100%: Micro-badge de entrega (ok perder)

**16:9:** NÃO SUPORTADO. Cena de presente depende de composição quadrada/vertical para criar intimidade. Layout wide distorce a intimidade do "cartão". Usar F131 ou outros formatos horizontais para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an emotional Gift-Ready Occasion Card ad in {ASPECT_RATIO} aspect ratio for {OCCASION_NAME} featuring {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Scene: {SCENE_DESCRIPTION} — realistic textured surface with shallow depth of field (f/3.5 blur in background), soft natural golden hour lighting from the right window, warm and intimate atmosphere
- Center: photorealistic product {PRODUCT_HERO_VISUAL} wrapped in {WRAP_MATERIAL} (kraft paper / silk / linen) with a {RIBBON_STYLE} satin ribbon bow in {RIBBON_COLOR}, slightly off-center for natural composition
- Tied to the ribbon: a small cardstock gift tag with deckled edges, containing handwritten-style message "{TAG_MESSAGE}" in elegant script (Alex Brush or Dancing Script style)
- Around the gift: contextual seasonal props for {OCCASION_TYPE} — {SEASONAL_PROPS} (e.g., dried pink flowers for Mother's Day, small pine branch and cinnamon stick for Christmas, leather-bound notebook for Father's Day), casually arranged
- Top of frame: headline "{HEADLINE}" in elegant italic serif (Playfair Display Italic) or calligraphy script, dark ink on light background
- Just below headline: subheadline "{SUBHEADLINE}" in Inter Regular medium gray
- Bottom center: rectangular CTA button solid {CTA_COLOR} with white uppercase bold text "{CTA_TEXT}", clean sans-serif typography
- Optional top-right or bottom-right badge: "{DELIVERY_MICRO}" in small Inter Medium text (e.g., "Entrega até 10 Mai")

STYLE:
- Editorial lifestyle photography, warm and intimate
- Desaturated palette -15% for sophisticated film-editorial look
- Subtle 5% film grain for texture
- All typography uses solid flat colors with correct spelling mandatory
- Scene must feel authentic and lived-in, like a real moment of gift preparation
- Only the scene is photographic — headline and CTA stay flat graphic overlays
- Emotional tone without cheesiness
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Gift-wrapped product with ribbon
2. Tag with handwritten message
3. Headline
4. Seasonal props (at least 2 visible)
5. CTA
6. Subheadline
7. Delivery micro-badge (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): Headline "{HEADLINE}" in elegant italic serif centered, dark on light
- Middle (20-75%): Overhead or tall vertical shot — gift-wrapped product centered, tag dangling, seasonal props gathered around the bottom edge, warm natural lighting
- Middle-lower (75-85%): Subheadline + optional short handwritten message
- Lower (85-92%): CTA full-width {CTA_COLOR} with white bold uppercase text
- Bottom (92-100%): Delivery micro-badge

Everything else (style, lighting, composition rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Kit Douravita Para Mãe"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"elegant gift box containing Douravita collagen jar and multivitamin bottle"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"gift-premium"` | `"gift-premium"` / `"rustic"` / `"minimalist"` |
| `OCCASION_NAME` | sim | — | `"Dia das Mães"` |
| `OCCASION_TYPE` | sim | — | `"mothers-day"` (mothers-day/fathers-day/christmas/birthday/valentines) |
| `SCENE_DESCRIPTION` | sim | — | `"linen fabric surface in warm morning light, ceramic mug of tea in the background blur"` |
| `WRAP_MATERIAL` | sim | — | `"natural kraft paper"` |
| `RIBBON_STYLE` | sim | — | `"wide satin bow"` |
| `RIBBON_COLOR` | sim | — | `"blush pink"` |
| `SEASONAL_PROPS` | sim | — | `"dried pink flowers, small greenery sprig, handwritten envelope"` |
| `TAG_MESSAGE` | sim | — | `"Feliz Dia das Mães"` |
| `HEADLINE` | sim | — | `"O PRESENTE QUE ELA VAI LEMBRAR"` |
| `SUBHEADLINE` | sim | — | `"Dia das Mães Douravita"` |
| `CTA_TEXT` | não | `"VER PRESENTES"` | `"PRESENTEAR"` / `"ESCOLHER KIT"` |
| `CTA_COLOR` | não | `"#0A0A0A"` | cor que combine com a paleta da ocasião |
| `DELIVERY_MICRO` | não | — | `"Entrega até 10 Mai"` |
| `TONE` | sim | `"emotional-warm"` | `"emotional-warm"` / `"rustic"` / `"elegant"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (emocional):**
```
Sua mãe passou 30, 40, 50 anos cuidando de todo mundo. 💗

Esse Dia das Mães, tenta algo diferente: dá pra ela o que você queria que ela se desse — tempo, cuidado e saúde.

Kit Douravita Para Mãe: colágeno + multivitamínico em embalagem presente.

Entregamos até 10 de maio.
```

**Primary Text — Variação B (prática):**
```
Dia das Mães em 2 semanas. Já sabe o que vai dar? 🎁

Criamos um kit Douravita já embalado e cartonado — você escolhe a mensagem, a gente entrega.

Chega até 10 de maio com entrega expressa.
```

**Primary Text — Variação C (curta):**
```
Para quem sempre cuidou de você. 💐

Kit Douravita Dia das Mães — pronto pra presentear.
```

**Título do anúncio (headline):**
- A: `Dia das Mães Douravita`
- B: `O presente que ela vai lembrar`
- C: `Kit presente até 10 Mai`

## Variações A/B do Formato

1. **V1 — Flat Lay Overhead:** câmera direto de cima, produto + props em arranjo geométrico editorial sobre mesa. Mais "Pinterest", forte em audiência feminina.
2. **V2 — Presente com Mão:** incluir mão humana segurando ou entregando o presente. Ativa espelho emocional mais forte, melhor em audiência quente.
3. **V3 — Cartão em Close-Up:** foco principal na tag manuscrita com produto desfocado atrás. Enfatiza a mensagem emocional, menos o produto — use quando o appeal é 100% emocional.

## Compliance (BR)

- **CDC + Art. 37:** prazo de entrega exibido deve ser realista. Prometer "entrega até 10 Mai" e não cumprir = propaganda enganosa.
- **Meta Ads:** campanhas sazonais são bem aceitas; evitar apelos emocionais exagerados que possam ser considerados manipulativos.
- **Conar:** evitar estereótipos da mãe/pai (apenas dona de casa, apenas provedor) — retratar diversidade.
- **Produto saúde (Douravita):** cuidado para não sugerir que o presente "cura" algo — manter tom 100% emocional/cuidado, sem claim terapêutico.

## Export Specs

- Formato: PNG (preferido para qualidade fotográfica) ou JPG 90% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F132-{ocasiao-slug}-{produto-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Caligrafia manuscrita do tag (IA gera texto manuscrito ilegível)
- Seta/ícone dentro do botão CTA
- QR code
- Logo da marca em miniatura (rodapé)
- Termos legais em fonte pequena ("*prazo de entrega sujeito a disponibilidade")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Embalagem fake/cafona:** se o wrap parece plástico CGI ou a fita tá torta/artificial, o efeito emocional quebra. Exigir embalagem foto-realista com textura de papel/tecido verdadeira.
2. **Ocasião errada para o produto:** suplemento de energia para Dia das Mães em paleta rosa + florzinhas parece forçado. Cada ocasião tem produtos-match naturais — respeitar.
3. **Texto de tag ilegível ou errado:** a mensagem do tag é elemento emocional principal. Se está borrado ou com erro de escrita, o anúncio perde a alma. Sempre adicionar tag em pós-processamento com tipografia script controlada.
