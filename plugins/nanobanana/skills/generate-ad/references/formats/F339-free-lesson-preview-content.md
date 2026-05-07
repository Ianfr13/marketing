---
id: F339
template_version: 2.0
name: Free Lesson / Preview Content
category: Educação
subcategory: EdTech, Courses & Coaching
industry: education
ad_type: static
audience_temp:
- cold
- warm
angles:
- lead-magnet
- try-before-buy
- curiosidade
- valor-gratuito
funnel_stages:
- tofu
- mofu
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- tofu-cold
- list-building
- webinar-signup
avoid_for:
- bofu-urgencia-flash
- premium-ticket-alto
- hard-sell
event_tags:
- launch
- evergreen
- webinar
- mini-class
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
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  - id: taboola_feed_square
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: 16:9 — mockup de video + texto não acomoda em wide
  - id: taboola_midarticle
    reason: 16:9 — perde hierarquia do play button
  - id: yt_masthead
    reason: 16:9 — layout retrato não escala
  - id: gdn_leaderboard
    reason: 728x90 — play button + headline não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — thumbnail + CTA ilegíveis
template_color_defaults:
  BG_PRIMARY: '#1A1A2E'
  BG_SECONDARY: '#0F172A'
  BG_PRIMARY_2: '#FFFFFF'
  ACCENT: '#FF0000'
  BADGE_BG: '#FFD60A'
  BADGE_TEXT: '#000000'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
---

# Free Lesson / Preview Content

Anúncio estático com mockup de uma aula ou capítulo gratuito — thumbnail de vídeo com play button grande, headline do conteúdo oferecido e CTA de captura. É a porta de entrada clássica para o funil de curso: reduz risco ("try before you buy"), capta lead e aquece para a oferta principal.

## Psicologia

- **Reciprocidade (Cialdini):** receber algo de valor gratuitamente cria obrigação implícita de retribuir (virar aluno pago depois).
- **Redução de risco percebido + curiosidade:** o prospect quer ver "como é" antes de comprar — o play button visível dispara o loop de abertura.

## Visual DNA

**Paleta (uso exato):**
- Fundo: degradê diagonal azul profundo (#1A1A2E → #16213E) ou sólido grafite #0F172A
- Card de thumbnail: branco puro #FFFFFF com sombra
- Play button: vermelho YouTube #FF0000 ou coral #E94560 (círculo sólido grande)
- Selo "GRÁTIS" / "FREE": amarelo impacto #FFD60A com texto preto
- Headline principal: branco #FFFFFF
- CTA: coral #E94560 ou verde #10B981 sólido com texto branco
- Destaque de duração ("18 min"): verde #10B981

**Tipografia:**
- Selo "GRÁTIS": Montserrat Black 48-64pt rotacionado -8°
- Headline da aula: Montserrat Bold caixa alta 44-56pt
- Duração + número de aulas: Inter SemiBold 22-26pt
- CTA: Montserrat Bold caixa alta 28pt

**Iluminação do mockup:** o thumbnail da aula aparece como card flutuante com sombra dropped (angle 45°, blur 32px, preto 35% opacidade). Dentro do thumbnail: imagem real do instrutor falando ou slide de aula renderizada. Brilho sutil no play button (glow suave 8px laranja/vermelho).

**Fundo:** gradient azul escuro com **4% noise/grain**. Opcional: elementos geométricos sutis (linhas finas) atrás do card para dar profundidade.

**Saturação:** fundo dessaturado; thumbnail em cores naturais; CTA e selo em saturação máxima.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Card mockup da aula (laptop ou player browser) à direita, 55% da largura, levemente rotacionado -4° em Z
2. Play button círculo grande (20% largura do card) no centro do mockup
3. Selo "GRÁTIS" circular rotacionado -8° no canto top-left do card
4. Headline à esquerda em 2-3 linhas caixa alta ("APRENDA X EM 18 MIN — AULA GRÁTIS")
5. Sub-info abaixo da headline: "18 min • sem cadastro longo • acesso imediato"
6. CTA full-width na base
7. Logo do curso bottom-left 8%

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: selo "AULA GRÁTIS" + headline do conteúdo
- 15-60%: card mockup centralizado grande com play button dominante
- 60-80%: sub-info (duração + formato)
- 80-90%: CTA full-width

**16:9:** NÃO SUPORTADO. Thumbnail + headline + CTA empilhados perdem em wide; para 16:9 use F103 (Landing Page Preview Banner).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Free Lesson Preview ad in {ASPECT_RATIO} aspect ratio for {COURSE_NAME}.

COMPOSITION (horizontal layout):
- Background: diagonal gradient from {BG_PRIMARY} to graphite {BG_SECONDARY} with 4% film grain, subtle thin geometric lines in corners for depth
- Right 55% width: floating mockup card of {LESSON_MOCKUP_VISUAL} shown inside a laptop or browser video player frame, white card background {BG_PRIMARY_2}, drop shadow at 45 degrees 35% opacity 32px blur, card rotated -4 degrees on Z-axis
- Dead center of the mockup: large round {ACCENT} play button (20% of card width) with white triangle play icon, soft 8px orange glow behind
- Top-left corner of the mockup card: circular {BADGE_BG} badge with {BADGE_TEXT} bold text "{FREE_BADGE_TEXT}", rotated -8 degrees
- Left 45%: headline "{LESSON_HEADLINE}" in white bold uppercase, Montserrat Bold 44-56pt, 2-3 lines max
- Below headline: sub-info line "{LESSON_META}" in Inter SemiBold white, smaller, for example "18 min • acesso imediato • sem cadastro longo"
- Bottom strip: full-width {CTA_BG} rectangular CTA button with white uppercase text "{CTA_TEXT}"
- Bottom-left: small course logo at 8% width

STYLE:
- Clean modern EdTech aesthetic, high contrast, premium "free lesson" feel (not spammy)
- All text solid flat colors with correct spelling mandatory
- Mockup has realistic depth and lighting — all UI elements flat vector
- Play button is visually dominant (scroll-stopping)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Mockup card with play button
2. FREE badge
3. Headline
4. CTA
5. Sub-info line
6. Logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 15%: yellow "{FREE_BADGE_TEXT}" pill + headline "{LESSON_HEADLINE}" centered white uppercase
- Middle (15-60%): enlarged mockup card centered with massive play button, same lighting specs
- Middle-lower (60-80%): sub-info "{LESSON_META}" centered white
- Bottom (80-90%): full-width coral CTA button

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `COURSE_NAME` | sim | — | `"Protocolo 55+ Douravita"` |
| `LESSON_HEADLINE` | sim | — | `"COMO USAR CREATINA\nAOS 55+ SEM ERRAR"` |
| `LESSON_MOCKUP_VISUAL` | sim | — | `"online lesson player showing a male doctor presenter speaking to camera with subtitle bar and chapter markers"` |
| `FREE_BADGE_TEXT` | sim | `"GRÁTIS"` | `"GRÁTIS"` / `"FREE"` / `"100% GRÁTIS"` |
| `LESSON_META` | sim | — | `"18 min • acesso imediato • sem cadastro longo"` |
| `CTA_TEXT` | sim | `"ASSISTIR AULA GRÁTIS"` | `"QUERO A AULA"` / `"BAIXAR AULA"` |
| `TONE` | sim | `"helpful-direct"` | `"helpful-direct"` / `"expert"` / `"friendly"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_CATEGORY` | sim | `"online-course"` | `"online-course"` / `"webinar"` / `"mini-class"` |
| `PRODUCT_STYLE` | sim | `"edtech-modern"` | `"edtech-modern"` / `"academic"` / `"casual"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `ACCENT_COLOR_OVERRIDE` | não | — | `"#10B981"` (troca coral do CTA) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (valor direto):**
```
Liberei uma aula grátis de 18 minutos ensinando como usar creatina depois dos 55 sem os 3 erros que a maioria comete.

Sem cadastro chato. Sem upsell no meio. Só a aula.

👆 Link aí em cima.
```

**Primary Text — Variação B (objeção + gancho):**
```
Tomar creatina "por conta própria" depois dos 55 pode fazer MAIS mal que bem se você pular 2 detalhes.

Gravei uma aula de 18 min mostrando exatamente quais são — e como fazer do jeito certo.

É grátis. Dá pra ver agora mesmo.
```

**Primary Text — Variação C (curiosidade):**
```
Tem uma coisa que NINGUÉM fala sobre creatina depois dos 55.

Explico nessa aula grátis de 18 minutos.

👆 Assistir agora
```

**Título do anúncio (headline):**
- A: `Aula grátis: creatina 55+`
- B: `18 min que mudam sua rotina`
- C: `Aula liberada — assista grátis`

## Variações A/B do Formato

1. **V1 — Mockup Mobile:** substitua o laptop por um iPhone mockup vertical (bom para reforçar "assiste no celular em 18 min"). Mantém play button dominante.
2. **V2 — Split com Instrutor:** metade esquerda = retrato do instrutor explicando; metade direita = mockup com play. Funciona como "você vai aprender com o Dr. X".
3. **V3 — Sem Mockup, Só Texto Gigante:** remova o laptop, deixe headline "AULA GRÁTIS / 18 MIN" em tipografia monstro (80-120pt) com play button como único elemento visual. Estilo "cartaz minimalista".

## Compliance (BR)

- **CDC + Art. 37:** se anuncia "grátis", a aula deve ser realmente gratuita sem pedágio inesperado (cartão, assinatura trial). Se pede cadastro, avisar antes.
- **Meta Ads:** lead magnets de saúde não podem prometer cura/tratamento na headline. Use verbos de aprendizado ("entender", "aprender", "evitar"), nunca "curar" / "eliminar".
- **LGPD:** formulário de captura deve deixar claro o uso do e-mail. Texto do opt-in fica na landing, não no ad.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F339-{aula-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- URL / short link da landing
- Logo do curso em alta-resolução no rodapé
- Selos de imprensa (se houver)
- Disclaimer "*conteúdo educativo, não substitui orientação médica"
- QR code

## Erros Comuns

1. **Play button pequeno:** se não ocupar ≥15% do card do mockup, o cérebro não lê como "vídeo". Play button tem que ser o elemento mais escaneável.
2. **Sem selo GRÁTIS visível:** o gancho principal é o preço zero — sem o selo o ad parece promoção paga e cai o CTR.
3. **Headline vaga tipo "Aprenda mais sobre X":** ad de lead magnet precisa de promessa específica + tempo ("Como usar creatina em 18 min"). Genérico não capta.
