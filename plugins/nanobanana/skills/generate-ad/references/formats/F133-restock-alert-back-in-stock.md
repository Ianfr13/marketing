---
id: F133
template_version: 2.0
name: Restock Alert / Back in Stock
category: E-Commerce & DTC
subcategory: Urgency & Re-engagement
industry: multi
ad_type: static
angles: [restock, fomo, desejo-reprimido, urgencia, retargeting]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [retargeting, waitlist-conversion, reativacao-base, flash-restock]
avoid_for: [cold-audience, never-sold-out-products, b2b-enterprise]
event_tags: [restock, wait-list, back-in-stock, limited-run]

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
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — selo RESTOCK parece promocional em editorial" }
    - { id: taboola_feed_square,    reason: "Native — tom de urgência reprova CTR" }
    - { id: taboola_midarticle,     reason: "Native — contexto de estoque fora do editorial hard news" }
    - { id: yt_masthead,            reason: "16:9 — stamp de restock não traduz bem em banner horizontal" }
    - { id: gdn_leaderboard,        reason: "728x90 — selo VOLTOU e produto ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para stamp + produto + CTA" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res desktop — stamp de restock perde impacto" }
---

# Restock Alert / Back in Stock

Anúncio estático que comunica o retorno de um produto esgotado com stamp/carimbo visual "VOLTOU" ou "BACK IN STOCK", urgência sutil ("dessa vez não durou muito"), e informação de waitlist. Usado para converter clientes que se inscreveram em waitlist e para reaquecer audiência que tentou comprar e não conseguiu.

## Psicologia

- **Desejo reprimido + alívio:** quem esperou sente recompensa emocional ao ver o produto disponível — converte muito rápido porque a intenção já estava formada.
- **Escassez comprovada:** "esgotou antes e voltou" funciona como prova indireta de popularidade — dispara o bandwagon effect mesmo em novos compradores.

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde vibrante (#10B981) ou azul confiança (#2563EB) para tom "boa notícia", OU fundo off-white #FAFAFA com stamp vermelho para tom vintage
- Stamp "VOLTOU": vermelho tinta #DC2626 ou preto carbon (#0A0A0A), aparência de carimbo de borracha com bordas irregulares
- Texto destaque: branco (#FFFFFF) sobre cor vibrante, ou preto sobre claro
- Acentos: amarelo (#FACC15) em badges secundários
- CTA: preto sólido com texto branco, ou branco com texto preto

**Tipografia:**
- Stamp "VOLTOU": fonte display com textura de carimbo (Rubber Stamp, Impact com distorção), 48-72pt, leve rotação
- Headline ("JÁ TÁ DE VOLTA"): Montserrat Black caixa alta, 32-40pt
- Sub-headline ("Dessa vez não durou muito"): Inter Medium italic, 20-22pt
- CTA: Montserrat Bold caixa alta, 24pt

**Iluminação do produto:** key light suave a 45°, luz **soft** para tom "boas notícias", sem drama. Specular discreto. Drop shadow: ângulo 45°, blur 18px, preto 25% opacidade.

**Fundo:** cor chapada com **3% noise**. Pode incluir halo/glow sutil atrás do produto. Stamp aplicado com opacidade 85-90% e textura de carimbo (bordas irregulares, tinta não uniforme) para parecer real.

**Saturação:** cor de fundo em alta saturação para transmitir energia positiva; produto em tom natural.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Stamp "VOLTOU" ou "RESTOCK" top-right, rotacionado -12°, com textura de carimbo
2. Produto hero centralizado-esquerda, com leve halo radial atrás
3. Headline top-left em 2 linhas: "JÁ TÁ DE VOLTA NO ESTOQUE"
4. Sub-headline: "Dessa vez esperamos você avisar primeiro"
5. Micro-badge opcional "Esgotou em 4h da última vez" com ícone de relógio
6. CTA retangular na base: "COMPRAR AGORA"
7. Opcional: "Você estava na waitlist" se audiência for waitlist-específica

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-25%: Headline + stamp "VOLTOU" sobreposto em cima da headline ou ao lado
- 25-65%: Produto hero centralizado, com glow/halo
- 65-80%: Sub-headline + micro-badge de scarcity histórica
- 80-92%: CTA full-width preto
- 92-100%: Mensagem waitlist (ok perder)

**16:9:** NÃO SUPORTADO. Layout wide distrai do foco emocional do "voltou" — estampa/stamp perde peso. Usar F121 ou outros formatos horizontais para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a confident Restock Alert ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} returning to stock.

COMPOSITION (horizontal layout):
- Background: vibrant solid color {BG_COLOR} (default green #10B981 for "good news" or white #FAFAFA for stamp vintage feel), with 3% subtle noise overlay, soft radial halo behind the product position
- Top-right corner: rubber-stamp style "VOLTOU" (or "{STAMP_TEXT}") in distressed display typography, ink color {STAMP_COLOR} (default deep red #DC2626), with authentic stamp texture — irregular edges, uneven ink coverage, 85% opacity, rotated -12 degrees, size covering 25% of image width
- Left-center (40% width): photorealistic hero shot of {PRODUCT_HERO_VISUAL}, soft studio lighting with key light from top-left at 45 degrees, subtle specular highlights, drop shadow beneath at 45 degrees 25% opacity 18px blur
- Top-left: bold uppercase headline "{HEADLINE}" in white (or dark on light background), Montserrat Black, 2 lines maximum
- Below headline: italic sub-headline "{SUBHEADLINE}" in Inter Medium Italic, white at 85% opacity
- Small badge below sub-headline: clock icon + text "{HISTORICAL_SCARCITY}" (e.g., "Esgotou em 4h da última vez") in Inter SemiBold, subtle border
- Bottom center: solid black (or white on green background) rectangular CTA button with white/black uppercase bold text "{CTA_TEXT}", clean typography only
- Optional top-left micro-strip: "{WAITLIST_NOTE}" (e.g., "Você estava na waitlist") in tiny italic white text

STYLE:
- Confident "good news" commercial design
- Energy through color saturation (green/yellow background), not through aggression
- All typography uses solid flat colors with correct spelling mandatory
- The "VOLTOU" stamp must look authentic — rubber stamp texture, not perfect vector
- Only the hero product has photographic lighting — stamp and UI elements stay flat with texture
- Scroll-stopping: readable at Instagram thumbnail size (~200px tall)
- Clear visual hierarchy: headline → product → stamp → CTA
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Stamp "VOLTOU"
3. Headline
4. CTA
5. Sub-headline
6. Historical scarcity badge
7. Waitlist note (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-25%): Headline "{HEADLINE}" centered + stamp "VOLTOU" overlapping at an angle on top of or beside the headline
- Middle (25-65%): Product hero centered with soft radial halo behind
- Middle-lower (65-80%): Sub-headline + historical scarcity badge
- Lower (80-92%): CTA full-width solid black with white bold text
- Bottom (92-100%): Waitlist note micro-text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, premium supplement, 300g size"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"confident"` | `"confident"` / `"premium"` / `"vintage"` |
| `BG_COLOR` | sim | `"#10B981"` | `"#10B981"` (verde) / `"#2563EB"` (azul) / `"#FAFAFA"` (off-white) |
| `STAMP_TEXT` | sim | `"VOLTOU"` | `"VOLTOU"` / `"RESTOCK"` / `"DE VOLTA"` |
| `STAMP_COLOR` | sim | `"#DC2626"` | `"#DC2626"` (vermelho) / `"#0A0A0A"` (preto) |
| `HEADLINE` | sim | — | `"JÁ TÁ DE VOLTA\nNO ESTOQUE"` |
| `SUBHEADLINE` | sim | — | `"Dessa vez não durou muito"` |
| `HISTORICAL_SCARCITY` | sim | — | `"Esgotou em 4h da última vez"` |
| `CTA_TEXT` | não | `"COMPRAR AGORA"` | `"GARANTIR UNIDADE"` / `"PEGAR O MEU"` |
| `WAITLIST_NOTE` | não | — | `"Você estava na waitlist"` |
| `TONE` | sim | `"confident-good-news"` | `"confident-good-news"` / `"urgent"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (direto p/ waitlist):**
```
Alerta pra quem se inscreveu na waitlist: 🚨

A Creatina Douravita 300g voltou pro estoque agora. Avisamos antes de liberar pro público geral porque vocês pediram.

Lote novo é pequeno. Última vez esgotou em 4 horas.
```

**Primary Text — Variação B (social proof histórico):**
```
VOLTOU. 🎉

A Creatina Douravita 300g esgotou em 4 horas na última reposição. Fizemos um lote maior dessa vez — mas se a demanda continuar, dura pouco.

Se você tentou comprar antes e não conseguiu, agora é o momento.
```

**Primary Text — Variação C (playful):**
```
Tchau, waitlist. 👋

A Creatina Douravita 300g tá de volta. Já tá no carrinho?
```

**Título do anúncio (headline):**
- A: `Creatina 300g voltou`
- B: `De volta ao estoque`
- C: `Alerta de restock`

## Variações A/B do Formato

1. **V1 — Fundo Preto + Stamp Amarelo:** substitua fundo verde por preto #0A0A0A com stamp "VOLTOU" amarelo #FACC15. Percebido como "premium/hype" — use para produtos com lista de espera longa.
2. **V2 — Timer de Urgência:** adicione contador regressivo visual (HH:MM) mostrando "Liberado há 12 min" para reforçar que tá acabando. Mais agressivo, melhor em audiência já quente.
3. **V3 — Before/After Estoque:** divida o frame com "Estava esgotado" à esquerda (produto em cinza com X vermelho) e "Voltou" à direita (produto colorido + stamp). Narrativa visual de retorno.

## Compliance (BR)

- **CDC + Art. 37:** "Voltou ao estoque" deve ser verdade — se o produto nunca esgotou, é bait enganoso.
- **Meta Ads:** Restock é bem aceito. Evitar combinar com escassez artificial ("voltou e JÁ tá acabando"), pode ser reprovado por pressão indevida.
- **LGPD:** se usar o dado "você estava na waitlist", confirmar que o usuário se inscreveu efetivamente e deu consentimento.
- **Produto saúde (Douravita):** sem claim terapêutico — focar 100% em disponibilidade/estoque.

## Export Specs

- Formato: PNG (preferido, textura do stamp) ou JPG 90% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F133-{produto-slug}-restock-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Stamp perfeitamente autêntico (se IA gerar com textura fake, substituir por asset SVG com filtro de ruído)
- Seta/ícone dentro do botão CTA
- QR code
- Logo da marca em miniatura (rodapé)
- Termos legais em fonte pequena ("*enquanto durar o estoque")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)
- Timer live se for flash restock (integração, não imagem)

## Erros Comuns

1. **Stamp genérico tipo "NEW":** o formato depende da palavra específica "VOLTOU" / "RESTOCK" / "BACK IN STOCK" — sem ela, vira um drop card qualquer. Sempre manter a linguagem do retorno explícita.
2. **Sem prova histórica de esgotamento:** se não tem "esgotou em X h" ou "Nx pessoas na waitlist", falta legitimidade. O formato pede a história do esgotamento anterior.
3. **Fundo triste/neutro:** restock é boa notícia. Fundo cinza ou pastel morno não transmite a energia positiva. Cores vivas (verde, azul, amarelo) ou preto premium funcionam; cores apagadas não.
