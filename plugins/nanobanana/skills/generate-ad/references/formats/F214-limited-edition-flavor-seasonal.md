---
id: F214
template_version: 2.0
name: Limited Edition Flavor / Seasonal
category: Food & Beverage
subcategory: Promotion & Seasonal
industry: food
ad_type: static
angles: [escassez, novidade, sazonalidade, fomo, colecionismo]
funnel_stages: [tofu, mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [seasonal-launch, flash-sale, fomo-conversion, brand-excitement]
avoid_for: [produto-core-sempre-disponivel, b2b-enterprise, staple-basico]
event_tags: [natal, festa-junina, pascoa, halloween, black-friday, carnaval, dia-das-maes]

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
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
    - { id: gdn_medium_rectangle, name: "GDN Medium Rectangle",  aspect: "300x250", pixels: "300x250" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — ad promocional com selo EDIÇÃO LIMITADA viola tom editorial" }
    - { id: taboola_midarticle,  reason: "Native — idem" }
    - { id: gdn_leaderboard,     reason: "728x90 — selo + produto + data não cabem" }
    - { id: gdn_mobile_banner,   reason: "320x50 — sem espaço hierárquico" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem" }
    - { id: fb_right_column,     reason: "Low-res — detalhes sazonais perdem impacto" }
---

# Limited Edition Flavor / Seasonal

Anúncio estático de produto de edição limitada — sabor novo, embalagem especial de datacomemorativa, colaboração pontual. Combina produto em ambientação temática + selo "EDIÇÃO LIMITADA" + deadline ou unidades restantes. Usar em lançamentos sazonais, parcerias de marca, drops de coleção.

## Psicologia

- **Escassez temporal + colecionismo:** produto que "vai acabar" e "não volta" ativa FOMO e desejo de guardar (para usar, para colecionar, para exibir).
- **Novidade sensorial:** sabor/packaging diferente do usual promete experiência fresca — ativa dopamina exploratória mesmo em clientes fiéis ao produto regular.

## Visual DNA

**Paleta (uso exato):**
- Depende do tema sazonal. Padrões:
  - Natal: vermelho #DC2626 + verde #16A34A + dourado #EAB308
  - Festa Junina: amarelo #FACC15 + vermelho #DC2626 + xadrez bege/vermelho
  - Páscoa: pastéis — rosa #FBCFE8 + amarelo pálido #FEF3C7 + azul céu #BFDBFE
  - Halloween: laranja #F97316 + preto #000000 + roxo #6B21A8
  - Verão: turquesa #06B6D4 + coral #FB7185 + amarelo sol #FBBF24
- Selo "EDIÇÃO LIMITADA": sempre cor contrastante com o tema (frequentemente dourado, preto ou branco)
- Texto principal: legível sobre o fundo temático

**Tipografia:**
- Nome do sabor novo: Fonte display com personalidade (cursiva, script, ou bold decorativa) 44-60pt
- Selo "EDIÇÃO LIMITADA": Sans-serif Bold / Monospace 20-28pt, letter-spacing expandido
- Headline: Sans-serif Bold 36-48pt
- Deadline/counter: Sans-serif Bold 24-32pt
- CTA: Inter Bold 22-26pt

**Iluminação do produto:** iluminação editorial dramática — key light 45° com leve colored light secundário combinando o tema (ex: luz verde sutil para Natal). Produto brilha, embalagem especial tem realce.

**Shadow:** drop shadow colorido (cor do tema) atrás do produto — blur 32px, 25% opacidade. Efeito glow decorativo.

**Fundo:** elementos temáticos — confete, folhas, neve, bandeirinhas — dispostos como decoração orgânica (não excessivo). Textura papel ou gradient suave.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 8-15%: Selo "EDIÇÃO LIMITADA" + data ("ATÉ 31/12" ou "VERÃO 2026")
2. 15-30%: Nome do sabor especial ("Creatina Sabor Pitaya" ou "Bowl de Açaí Edição Festa Junina") em tipografia display
3. 30-65%: Produto hero centralizado com ambientação temática (confetes, folhas de natal, bandeirinhas, etc.) ao redor
4. 65-78%: Mini-descrição ("Disponível só em junho" ou "Últimas 500 unidades")
5. 78-88%: CTA full-width
6. 88-100%: Fine-print da oferta

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-18%: Selo EDIÇÃO LIMITADA
- 18-30%: Nome do sabor/edição
- 30-70%: Produto hero enlarged com ambientação
- 70-80%: Descrição de escassez
- 80-90%: CTA full-width

**16:9 (wide — yt_masthead, gdn):**
- Split: esquerda 45% = selo + nome + CTA empilhados; direita 55% = produto com ambientação
- Funciona porque produto sazonal se beneficia de composição tipo capa de revista

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a festive Limited Edition / Seasonal food ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: {THEME_BACKGROUND} — seasonal themed gradient or textured paper surface matching the theme color palette
- Theme accents scattered decoratively: {THEME_ELEMENTS} (e.g., pine needles + gold stars for Christmas, bandeirinhas + corn husks for Festa Junina, pastel eggs for Easter), placed organically not cluttered
- Top 8-15%: "EDIÇÃO LIMITADA" badge in rectangular container with contrasting accent color {BADGE_COLOR}, letterspaced uppercase 22pt, positioned top-center or top-left
- Below badge: date/deadline text "{DEADLINE_TEXT}" in smaller uppercase 16pt
- 15-30%: Product/flavor special name "{FLAVOR_NAME}" in display typography (script, brush, or decorative bold) 52pt, theme-appropriate color
- Main 30-65%: Product hero — {PRODUCT_HERO_VISUAL} — photographed with dramatic 45-degree key light plus secondary colored fill light matching theme (e.g., subtle green for Christmas, warm amber for Festa Junina), colored drop shadow beneath at 32px blur 25% opacity in theme color
- 65-78%: single-line scarcity description "{SCARCITY_TEXT}" in bold dark or light depending on background, Inter SemiBold 22pt
- CTA 78-88%: full-width pill button "{CTA_TEXT}" — contrasting solid color with readable text
- 88-100%: fine-print "{FINE_PRINT}" in 12pt muted

STYLE:
- Editorial food advertising, playful and festive but premium — think Starbucks seasonal, Krispy Kreme holiday, Oreo limited edition
- Warmth of theme dominates while product stays hero
- Custom photography feel, no stock elements
- All typography solid flat colors, correct spelling mandatory
- Mobile-first legibility despite decorative elements
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Flavor name / Special name
3. Limited Edition badge
4. CTA button
5. Theme accents
6. Deadline and scarcity text

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 10-18%: LIMITED EDITION badge top
- 18-30%: Flavor name in display type, centered
- 30-70%: Product hero enlarged and centered with theme accents framing
- 70-80%: Scarcity description
- 80-90%: Full-width CTA

Everything else (palette, lighting, decorative style) identical to base.
```

### Override 16:9 (YouTube Masthead / GDN)

```
Replace COMPOSITION with magazine-cover horizontal:
- Left 45%: LIMITED EDITION badge top, Flavor name below, Scarcity line, CTA button — stacked
- Right 55%: Product hero with theme accents
- Text area has subtle vertical gradient to improve legibility over decorative background

Lighting, palette, typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita Sabor Pitaya Verão 2026"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"300g matte-black jar with limited-edition pink label featuring tropical pitaya illustration"` |
| `PRODUCT_CATEGORY` | sim | — | `"supplement"` (food/drink/supplement/candy/cosmetic) |
| `PRODUCT_STYLE` | sim | `"festive-premium"` | `"festive-premium"` / `"playful-drop"` / `"cozy-holiday"` |
| `SEASONAL_THEME` | sim | — | `"summer-tropical"` / `"christmas"` / `"festa-junina"` / `"easter"` / `"halloween"` |
| `THEME_BACKGROUND` | sim | — | `"turquoise gradient #06B6D4 to coral #FB7185 with sandy beach textured paper"` |
| `THEME_ELEMENTS` | sim | — | `"tropical palm leaves, pink pitaya slices, scattered sand, tiny beach umbrella icons"` |
| `BADGE_COLOR` | sim | `"#FFFFFF"` | `"#FFFFFF"` branco / `"#EAB308"` dourado / `"#000000"` preto |
| `FLAVOR_NAME` | sim | — | `"Pitaya Tropical"` |
| `DEADLINE_TEXT` | sim | — | `"ATÉ 28/02/2026"` |
| `SCARCITY_TEXT` | sim | — | `"Só 2.000 potes — não volta"` |
| `CTA_TEXT` | sim | `"GARANTIR AGORA"` | `"COMPRAR EDIÇÃO"` |
| `FINE_PRINT` | não | — | `"Frete grátis acima de R$ 99. Enquanto durar o estoque."` |
| `TONE` | sim | `"festive-urgent"` | `"festive-urgent"` / `"playful"` / `"cozy"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (FOMO + estética):**
```
2.000 potes. Rótulo de verão. Não volta mais.

A Creatina Douravita ganhou edição especial pra fechar o verão — mesma fórmula premium, embalagem nova, só até 28/02.

Depois disso: só a versão clássica, sem o rótulo coral.

Pega sua edição antes que acabe.
```

**Primary Text — Variação B (colecionismo):**
```
Você que segue a Douravita há tempo já sabe: edição limitada aqui é pra colecionar mesmo.

2.000 potes. Design exclusivo de verão. R$ 89 o pote.

Depois de 28/02, sai de linha.
```

**Primary Text — Variação C (direta):**
```
Edição Verão 2026. 2.000 potes. R$ 89.

Garante o seu.
```

**Título do anúncio (headline):**
- A: `2.000 potes — edição verão`
- B: `Creatina que não volta`
- C: `Rótulo especial até 28/02`

## Variações A/B do Formato

1. **V1 — Drop Numerado:** cada pote tem um número "XXX/2000" impresso, criando efeito de colecionismo extremo. Visual mais minimalista, focar no número.
2. **V2 — Colaboração Bold:** badge "DOURAVITA x [ATLETA/MARCA PARCEIRA]" gigante no topo, produto secundário. Usar quando há parceria real com nome reconhecido.
3. **V3 — Calendar Countdown:** substitui "ATÉ 28/02" por um calendário visual com os dias riscados até a data. Mais urgente visualmente, funciona nos últimos 7 dias da campanha.

## Compliance (BR)

- **CDC + Art. 37:** se o produto é "limitado" mas depois volta com mesmo rótulo, é propaganda enganosa. Edição limitada precisa ser de verdade (mudar design/sabor ou sair de catálogo).
- **Meta Ads:** ok para uso. Se "últimas X unidades" for exibido, deve ter estoque real; Meta pode reprovar se campanha continua após o stock esgotar.
- **Produto saúde (Douravita):** sabor especial em suplemento requer atualização de registro ANVISA se mudar composição. Se só muda rótulo, ok sem nova aprovação. Comunicar claramente.

## Export Specs

- Formato: PNG (preferido pelos elementos decorativos) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F214-{produto-slug}-{tema}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo oficial da marca (modelo erra em edições especiais)
- Seta/ícone do CTA
- QR code para landing de edição
- URL / short link
- Selos de evento oficial (se parceria com festival, instituição, etc.)
- Disclaimer ANVISA se suplemento

## Erros Comuns

1. **Poluição decorativa:** excesso de elementos temáticos empilhados no fundo tira o produto do foco. Manter elementos ao redor (bordas), não por cima do produto.
2. **Selo sem urgência real:** "Edição Limitada" sem data ou quantidade específica perde força. Sempre combinar com "até X" ou "Y unidades".
3. **Tema errado para produto:** edição Halloween em suplemento saúde/fitness estranha. Tema deve fazer sentido com o ethos da marca — verão, volta-ao-ginásio, janeiro-saudável funcionam para saúde.
