---
id: F203
template_version: 2.0
name: Language / Localization Card
category: SaaS & Apps
subcategory: Feature Showcase
industry: tech
ad_type: static
angles: [inclusao, expansao-global, acessibilidade, feature-awareness]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [market-expansion, app-install, localization-launch, inclusive-brand]
avoid_for: [premium-luxo-regional, b2b-enterprise-nichado, produto-regional-exclusivo]
event_tags: [language-launch, hispanic-heritage, international-expansion, localization-announcement]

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
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumb",  aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
    - { id: gdn_medium_rectangle, name: "GDN Medium Rectangle",  aspect: "300x250", pixels: "300x250" }
    - { id: gdn_large_rectangle,  name: "GDN Large Rectangle",    aspect: "336x280", pixels: "336x280" }
  unsupported:
    - { id: gdn_leaderboard,     reason: "728x90 — bandeiras/alfabetos ilegíveis em altura baixa" }
    - { id: gdn_mobile_banner,   reason: "320x50 — sem espaço para grid de idiomas" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem" }
    - { id: fb_right_column,     reason: "Low-res — bandeiras e caracteres asiáticos perdem nitidez" }
    - { id: taboola_midarticle,  reason: "Native — anúncio de feature específica quebra tom editorial" }
---

# Language / Localization Card

Anúncio estático que celebra o suporte a múltiplos idiomas (ou o lançamento de um novo). Normalmente exibe um grid de bandeiras, "Hello" em várias línguas, ou um mockup do app com dropdown de idiomas aberto. Usar em expansão de mercado, campanhas de inclusão, ou para aumentar instalação em audiências que achavam o produto "só em inglês".

## Psicologia

- **Reconhecimento próprio:** quando o prospect vê sua bandeira/idioma explicitamente, ativa o viés "é feito pra mim" e remove a barreira cognitiva de "vou precisar lidar em inglês".
- **Prova de escala:** grid com 20+ idiomas sinaliza maturidade global do produto — "outros milhões usam, então funciona".

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente colorido suave — pode ser azul (#2563EB → #7C3AED roxo) ou multicolor prismático sutil
- Alternativa minimalista: off-white (#F8FAFC) com elementos coloridos como destaque
- Texto principal: branco #FFFFFF (fundo escuro) ou azul-escuro #1A1A2E (fundo claro)
- Bandeiras/ícones: cores nativas de cada bandeira, alta saturação
- CTA: amarelo #FBBF24 com texto preto, ou azul #2563EB com texto branco

**Tipografia:**
- Headline: Inter Bold / Montserrat Bold 42-56pt (precisa suportar caracteres latinos+acentos BR+CJK se exemplo mostrar)
- Palavras "Hello" nos vários idiomas: Inter SemiBold 28-36pt, cada uma em peso/cor ligeiramente variada
- CTA: Inter Bold 22-26pt
- Contador ("40+ idiomas"): Inter Black 64-80pt destaque

**Iluminação:** flat UI colorido, leve glow multi-color no grid de bandeiras central (outer glow 10px 30% opacidade). Cada bandeira mantém cores originais sem filtro.

**Shadow:** cada card/bandeira flutua com drop shadow sutil vertical 8px blur, 10% preto opacidade.

**Fundo:** gradiente OU sólido + padrão de linhas diagonais finas 0.05 opacidade (estilo passaporte).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 10-20%: Headline ("Agora em português e +39 idiomas")
2. 20-35%: Número grande destaque ("40+" em tipografia extra-bold) + label "IDIOMAS"
3. 35-70%: Grid de bandeiras 6x4 ou 5x5 — bandeiras circulares/quadradas com cantos arredondados, espaçamento uniforme
4. 70-82%: Mini-descrição ("Escolha seu idioma no app — troca em 1 clique")
5. 82-92%: CTA full-width
6. 92-100%: Social proof line opcional

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12-22%: Headline
- 22-40%: Número grande "40+" centralizado
- 40-75%: Grid de bandeiras 4x6 (mais vertical que em 4:5)
- 75-85%: Descrição
- 85-92%: CTA

**16:9 (wide — yt_masthead, taboola, gdn):**
- Split horizontal: esquerda 40% = headline + número + CTA empilhados; direita 60% = grid de bandeiras horizontal 10x2 ou 8x3
- Funciona bem porque bandeiras são retangulares e se agrupam em linhas

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a celebratory Language/Localization ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: smooth diagonal gradient from blue #2563EB to purple #7C3AED with subtle diagonal line pattern at 5% opacity (passport-inspired)
- Top 10-20%: Headline "{HEADLINE}" in white Inter Bold, max 2 lines, centered
- Upper middle 20-35%: massive number "{LANGUAGE_COUNT}" in white Inter Black, 96pt, with small label "IDIOMAS" below in expanded letterspacing 20pt
- Main grid 35-70%: grid of {GRID_SIZE} country flag icons arranged in clean rows — flags as rounded squares 80x80px with 16px border radius, soft white glow behind each at 30% opacity, authentic flag colors maintained (no filters), uniform spacing 20px gap
- Include flags for: {FLAGS_LIST}
- Description 70-82%: "{DESCRIPTION}" in white Inter Medium 20pt, centered, max 2 lines
- Bottom 82-92%: full-width CTA "{CTA_TEXT}" — solid yellow #FBBF24 pill button with black bold text OR solid white pill with navy text per PRODUCT_STYLE
- Very bottom (optional): social proof line "{SOCIAL_PROOF}" in 14pt white at 70% opacity

STYLE:
- Inclusive, global, celebratory aesthetic — think Duolingo, Google Translate, Airbnb global campaigns
- Flat UI with subtle depth on flag tiles
- All typography solid flat colors, correct spelling mandatory across all language samples shown
- High contrast for mobile legibility
- Flags are the visual hero — respect authentic flag colors
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Flag grid
2. Large LANGUAGE_COUNT number
3. Headline
4. CTA button
5. Description
6. Social proof

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 12-22%: Headline centered
- 22-40%: LANGUAGE_COUNT number dominant center, larger than base (128pt)
- 40-75%: Flag grid in 4 columns x 6 rows, flags slightly larger (96px), same styling
- 75-85%: Description
- 85-92%: Full-width CTA button

Everything else identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola)

```
Replace COMPOSITION with horizontal split:
- Left 40%: Headline top, LANGUAGE_COUNT number center, CTA bottom — vertically stacked
- Right 60%: Flag grid in wide format, 10 columns x 2-3 rows
- Vertical subtle divider line at 20% opacity

Palette and typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Duolingo"` |
| `PRODUCT_CATEGORY` | sim | — | `"saas-app"` (saas/education/ecommerce/fintech) |
| `PRODUCT_STYLE` | sim | `"friendly"` | `"friendly"` / `"enterprise"` / `"playful"` |
| `HEADLINE` | sim | — | `"AGORA EM PORTUGUÊS\nE +39 IDIOMAS"` |
| `LANGUAGE_COUNT` | sim | — | `"40+"` (mínimo 10 para o formato fazer sentido) |
| `GRID_SIZE` | sim | `"5x4"` | `"5x4"` / `"6x4"` / `"4x5"` |
| `FLAGS_LIST` | sim | — | `"Brazil, US, Spain, France, Germany, Japan, Korea, China, Italy, Portugal, Mexico, Argentina, Russia, India, UK, Netherlands, Sweden, Poland, Turkey, Vietnam"` |
| `DESCRIPTION` | sim | — | `"Troca de idioma em 1 clique dentro do app"` |
| `CTA_TEXT` | sim | `"BAIXAR GRÁTIS"` | `"EXPERIMENTAR"` |
| `SOCIAL_PROOF` | não | — | `"Usado em 180 países"` |
| `TONE` | sim | `"celebratory"` | `"celebratory"` / `"informative"` / `"inclusive"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (inclusão):**
```
Saúde em sua língua de origem. Literalmente.

O app Douravita agora está disponível em 12 idiomas — para atender brasileiros vivendo fora, imigrantes, e famílias multilíngues que querem cuidar da saúde com clareza.

🇧🇷 🇵🇹 🇲🇿 🇦🇴 🇪🇸 🇦🇷 🇲🇽 🇺🇸 🇩🇪 🇫🇷 🇮🇹 🇯🇵

Baixe grátis e escolha seu idioma.
```

**Primary Text — Variação B (comunidade brasileira no exterior):**
```
Você mora fora mas quer cuidar da saúde "do jeito brasileiro"?

O app Douravita agora atende brasileiros em 12 países — com lembretes, protocolos e acompanhamento em português e mais 11 idiomas.

Sem pagar nada. Baixe e configure em 2 minutos.
```

**Primary Text — Variação C (direta):**
```
12 idiomas. 1 app. Sua saúde, sua língua.

Baixe o Douravita grátis.
```

**Título do anúncio (headline):**
- A: `Agora em 12 idiomas`
- B: `Saúde na sua língua`
- C: `Para brasileiros no mundo todo`

## Variações A/B do Formato

1. **V1 — "Hello" Wall:** substitui grid de bandeiras por uma parede de palavras "Olá / Hello / Hola / Bonjour / 你好 / こんにちは" em várias línguas, cada uma em fonte e cor diferente. Mais caloroso, menos técnico.
2. **V2 — Dropdown Mockup:** mostra um smartphone com a tela de configuração de idioma aberta, com checkmark no idioma nativo do anúncio. Foco em "é fácil trocar". Ideal para retargeting.
3. **V3 — Mapa Mundi:** usa um mapa do mundo com pins coloridos nos países suportados. Tom mais "global enterprise". Melhor para B2B e SaaS.

## Compliance (BR)

- **CDC + Art. 37:** não afirmar suporte a idioma que o produto não tem de fato. Se "português" aparece mas traduções são pobres/incompletas → reclamação de consumidor legítima.
- **Meta Ads:** bandeiras de países em conflito podem gerar denúncia (ex: Rússia/Ucrânia juntas). Evitar pares politicamente sensíveis no mesmo grid ou revisar para o território de veiculação.
- **Produto saúde (Douravita):** se "traduzido" incluir claims médicos, cada tradução precisa passar pela mesma revisão regulatória da versão PT — não fazer "tradução leve" de claim controlado.

## Export Specs

- Formato: PNG (preferido pela nitidez das bandeiras) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F203-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Bandeiras oficiais (vector SVG) — modelo IA erra detalhes de bandeiras complexas (ex: bandeira do Brasil escrita errada, USA com faixas erradas)
- App store badges oficiais
- Logo da marca
- QR code para download
- URL / short link
- Seta do CTA

## Erros Comuns

1. **Bandeiras desenhadas erradas:** modelo IA frequentemente erra estrelas, número de faixas, ou brasões. SEMPRE substituir bandeiras geradas por SVG oficial em pós-produção.
2. **Escrita dos "Hello" errada:** caracteres CJK (chinês/japonês/coreano), árabe e cirílico são geradas com erros frequentes. Em vez de arriscar, preferir V1 com bandeiras ou revisar cada palavra manualmente.
3. **Over-claiming de idiomas:** colocar 40 bandeiras no card mas só suportar 10 idiomas é propaganda enganosa. Manter 1:1 entre bandeiras mostradas e idiomas suportados.
