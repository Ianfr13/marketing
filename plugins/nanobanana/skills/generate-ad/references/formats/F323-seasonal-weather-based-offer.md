---
id: F323
template_version: 2.0
name: Seasonal / Weather-Based Offer
category: E-Commerce & DTC
subcategory: Contextual Relevance
industry: multi
ad_type: static
angles: [relevancia, contexto, sazonalidade, urgencia-climatica]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, retargeting, seasonal-push, geo-targeted]
avoid_for: [produto-perene-sem-apelo-climatico, cold-audience-sem-contexto]
event_tags: [verao, inverno, chuva, calor-extremo, onda-frio, volta-as-aulas]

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
    - { id: taboola_feed_thumbnail, reason: "Native — call-out promocional sazonal viola tom editorial" }
    - { id: taboola_feed_square,    reason: "Native — CTA na imagem é reprovado" }
    - { id: taboola_midarticle,     reason: "Native — visual agressivo de sazonalidade destoa de conteúdo" }
    - { id: yt_masthead,            reason: "16:9 quebra hierarquia vertical do contexto climático" }
    - { id: gdn_leaderboard,        reason: "728x90 estreito demais para cena climática + oferta" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para contexto visual" }
    - { id: gdn_large_mobile,       reason: "320x100 — mesma limitação" }
---

# Seasonal / Weather-Based Offer

Anúncio estático que adapta visual, cor e mensagem ao clima ou estação do momento — usa a realidade imediata do prospect como amplificador de relevância. Ativado por regra de clima (API), calendário sazonal ou evento climático pontual (onda de calor, frio extremo).

## Psicologia

- **Relevância contextual:** o cérebro processa "isso é para mim, agora" 3x mais rápido que ofertas genéricas — o clima que o prospect está sentindo ao rolar o feed vira ponte direta para o produto.
- **Urgência natural:** estações e eventos climáticos têm janela finita — cria escassez temporal sem precisar fabricar timer artificial.

## Visual DNA

**Paleta (uso exato — varia por estação):**
- **Verão/calor:** fundo laranja-coral (#FF6B35) → amarelo sol (#FFD60A), texto branco puro
- **Inverno/frio:** fundo azul gelo (#0EA5E9) → azul profundo (#1E3A8A), texto branco ou dourado acento (#FBBF24)
- **Chuva:** fundo cinza-azulado (#475569) com gotas translúcidas, texto branco
- **Outono:** fundo terracota (#C2410C) → mostarda (#CA8A04)
- **CTA:** sempre cor complementar ao fundo — alto contraste mandatório

**Tipografia:**
- Headline: Montserrat Black, caixa alta, 48-72pt no hero
- Contexto climático ("37°C em SP", "frente fria"): Inter SemiBold com ícone meteorológico
- CTA: Montserrat Bold

**Iluminação do produto:** coerente com o clima — produto de verão com luz hard high-noon (sombra curta, 60° topo); produto de inverno com luz soft azulada (sombra longa, 30°).

**Shadow:** ângulo e intensidade ajustados ao clima — verão 60° blur 15px 40% preto, inverno 30° blur 30px 25% preto.

**Fundo:** textura atmosférica sutil — grãos de sol, partículas geladas, gotas — sempre a 5-8% de opacidade.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal):**
1. Top-left: chip com ícone climático + dado real ("☀ 38°C HOJE" ou "❄ SENSAÇÃO 4°C")
2. Headline principal logo abaixo do chip (2 linhas max)
3. Produto hero centro-direita (40% largura), iluminação alinhada ao clima
4. Preço ou benefício sazonal destacado à esquerda-meio
5. CTA bottom em cor complementar
6. Microcopy de geolocalização opcional ("Oferta para São Paulo")

**9:16 (vertical):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: Chip climático + Headline
- 25-55%: Produto hero centralizado, fundo atmosférico full-bleed
- 55-75%: Bloco de benefício sazonal + preço
- 75-88%: CTA full-width
- 88-95%: Microcopy geolocalização

**16:9:** NÃO SUPORTADO. Hierarquia vertical do chip climático + hero não sobrevive em wide. Usar banner dedicado com layout repensado (F325 adaptado).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Seasonal Weather-Based Offer ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, themed for {WEATHER_CONTEXT}.

COMPOSITION (horizontal layout):
- Background: atmospheric gradient matching {WEATHER_CONTEXT} — {PRIMARY_BG_HEX} to {SECONDARY_BG_HEX}, with 6% weather-appropriate particle texture ({PARTICLE_TYPE}: sun grain, ice crystals, rain streaks, autumn dust)
- Top-left chip: rounded rectangle with weather icon "{WEATHER_ICON_TEXT}" and live data "{WEATHER_DATA}" in white bold, chip background 40% black semi-transparent
- Headline "{HEADLINE}" top-left below chip, Montserrat Black uppercase white, 2 lines max
- Center-right (40% width): photorealistic hero of {PRODUCT_HERO_VISUAL} with lighting matching the season — {LIGHTING_DESCRIPTION}, drop shadow at {SHADOW_ANGLE} degrees, blur {SHADOW_BLUR}px, {SHADOW_OPACITY}% opacity
- Left-center: seasonal benefit block "{SEASONAL_BENEFIT}" in white bold, optional price "{PRICE_LINE}" below in {ACCENT_HEX}
- Bottom center: rectangular CTA button in {CTA_COLOR} with white bold text "{CTA_TEXT}"
- Optional bottom strip: geolocation microcopy "{GEO_MICROCOPY}" in 9pt white 70% opacity

STYLE:
- Immersive atmospheric commercial design, the weather context is felt visually
- Solid flat text colors, only product has photographic lighting
- Correct spelling mandatory, weather icons crisp and recognizable
- Scroll-stopping: the weather palette must contrast with Instagram feed blue-white chrome
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Weather chip with live data
2. Headline
3. Product hero
4. Seasonal benefit block
5. CTA
6. Geo microcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Weather chip + Headline stacked center-aligned
- Middle-upper (25-55%): Product hero centered with full-bleed atmospheric background
- Middle-lower (55-75%): Seasonal benefit + price block centered
- Lower (75-88%): CTA button full-width
- Bottom (88-95%): Geo microcopy

Everything else (palette per weather, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Multivitamínico Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"glass bottle with white cap, 60 capsules, clean-label aesthetic"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` / `"warm"` |
| `WEATHER_CONTEXT` | sim | — | `"summer heatwave"` / `"winter cold front"` / `"rainy season"` |
| `WEATHER_ICON_TEXT` | sim | — | `"☀"` / `"❄"` / `"🌧"` (pós-processamento recomendado) |
| `WEATHER_DATA` | sim | — | `"38°C HOJE EM SP"` |
| `PRIMARY_BG_HEX` | sim | — | `"#FF6B35"` |
| `SECONDARY_BG_HEX` | sim | — | `"#FFD60A"` |
| `ACCENT_HEX` | sim | — | `"#FFFFFF"` |
| `LIGHTING_DESCRIPTION` | sim | — | `"hard high-noon sunlight from above, short shadows, warm color temperature"` |
| `SHADOW_ANGLE` | sim | — | `"60"` |
| `SHADOW_BLUR` | sim | — | `"15"` |
| `SHADOW_OPACITY` | sim | — | `"40"` |
| `HEADLINE` | sim | — | `"CALOR DE 38° PEDE HIDRATAÇÃO INTELIGENTE"` |
| `SEASONAL_BENEFIT` | sim | — | `"+ELETRÓLITOS, -CANSAÇO"` |
| `PRICE_LINE` | não | — | `"A partir de R$ 89"` |
| `CTA_COLOR` | sim | — | `"#0EA5E9"` |
| `CTA_TEXT` | não | `"APROVEITAR"` | `"QUERO AGORA"` |
| `GEO_MICROCOPY` | não | — | `"Frete grátis para SP, RJ, MG"` |
| `TONE` | sim | `"urgent-relevant"` | `"urgent-relevant"` / `"comforting"` / `"energetic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (contextual / aqui e agora):**
```
Está 38° aí em São Paulo? O cansaço de calor não é só desidratação — é queda de micronutrientes.

O Multivitamínico Douravita repõe o que o suor leva embora:
✅ Magnésio + Zinco
✅ Complexo B
✅ Vitamina C e D

Clique e garanta o seu antes da próxima onda de calor.
```

**Primary Text — Variação B (comparação com o ambiente):**
```
Enquanto o termômetro marca 38° lá fora, sua energia despenca aqui dentro.

Não é preguiça — é bioquímica. Em dia quente, o corpo perde em horas o que levaria dias para repor só pela comida.

Multivitamínico Douravita. Cobertura diária em 1 cápsula.
```

**Primary Text — Variação C (direta):**
```
Calor de 38° exige vitaminas na veia. Do jeito certo.

Multivitamínico Douravita — fórmula 55+ completa.
Frete grátis para Sudeste esta semana.
```

**Título do anúncio (headline):**
- A: `Calor pede multivitamínico`
- B: `38° hoje? Repõe o que o suor leva`
- C: `Energia para aguentar o verão`

## Variações A/B do Formato

1. **V1 — Split Temperature:** divide frame em metade quente (laranja) e metade fria (azul) mostrando o mesmo produto em dois contextos. Útil para produto "todo clima".
2. **V2 — Live Data Live:** substitui dado fixo por forecast dinâmico (puxado via API no feed ad) — headline varia de "38° HOJE" para "CHUVA NO FIM DE SEMANA". Requer integração dinâmica no ad set.
3. **V3 — Cena Aspiracional:** fundo não é gradiente, é foto ambiental (praia, neve, poça de chuva) — produto entra como lifestyle. Mais premium, menos transacional.

## Compliance (BR)

- **CDC Art. 37:** se o anúncio vincula temperatura real, o dado precisa ser verificável (INMET) na região segmentada — não inventar "onda de calor" onde não há.
- **Meta Ads Geo-Targeting:** anúncio que menciona cidade específica ("São Paulo") precisa estar com targeting geográfico equivalente — senão cai em "discriminação de entrega".
- **Produto saúde (Douravita):** não prometer "combate ao calor" ou "protege do frio" como efeito medicinal — formular como suporte nutricional contextual.

## Export Specs

- Formato: JPG 90% (gradientes comprimem bem) — PNG se headline ultrabold
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F323-{produto-slug}-{estacao}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicionar em overlay via Figma/Canva:
- Ícone meteorológico vetorizado (modelo gera inconsistente)
- Seta/ícone do CTA
- Logo Douravita em miniatura
- Legal / disclaimer sazonal
- Widget dinâmico de temperatura (se ad dinâmico)
- Selos regulatórios (ANVISA)

## Erros Comuns

1. **Palette off-season:** usar fundo quente em dezembro no Sul (que está em festa junina? — piada, mas vários casos reais de time de criativo não checar hemisfério). Errar o mood climático mata o trigger de relevância.
2. **Headline sem conexão explícita ao clima:** se a manchete funciona em qualquer estação, o formato perde propósito — prefira outro. Aqui a manchete PRECISA mencionar clima/estação.
3. **Geo-targeting descasado do copy:** ad menciona "38° em SP" mas entrega para Brasília — insight fica dissonante para usuário de outra cidade, queda de CTR.
