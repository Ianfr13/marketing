---
id: F199
template_version: 2.0
name: Exclusive Content / Drop Card
category: App, Mobile & Games
subcategory: Exclusivity & Scarcity
industry: multi
ad_type: static
angles: [exclusividade, fomo, drop-limitado, acesso-restrito]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [lancamento, collab-drop, member-only, colecionismo]
avoid_for: [cold-audience, b2b-basic, public-mass-market]
event_tags: [launch, drop, collab, anniversary, vip-release]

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
    - { id: taboola_feed_thumbnail, reason: "Native — linguagem de drop/exclusividade destoa editorial" }
    - { id: taboola_midarticle,     reason: "Idem" }
    - { id: yt_masthead,            reason: "16:9 — composição vertical hero + scarcity tag não escala" }
    - { id: gdn_leaderboard,        reason: "728x90 — drop visual + exclusivity tag não cabem" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para hero" }
    - { id: fb_right_column,        reason: "Low-res — detalhe do drop fica borrado" }
---

# Exclusive Content / Drop Card

Anúncio estático com estética de "drop" — produto/conteúdo hero sobre fundo moody + tag "EXCLUSIVO" / "MEMBERS ONLY" + contagem limitada ("500 unidades"). Usado para lançamentos raros, collabs, edições limitadas e conteúdo fechado (VIP, paywall).

## Psicologia

- **Exclusividade como status:** acesso restrito ativa desejo de pertencer ao grupo "que teve" — não é só o produto, é o status de ter conseguido.
- **Escassez numérica explícita:** "500 unidades" é cognitivamente mais poderoso que "estoque limitado" — cria janela de decisão mensurável e urgência real.

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto cinematic (#0A0A0A → #18181B) ou gradiente moody escuro
- Produto/hero: luz dramática tipo spotlight, alta saturação contra fundo escuro
- Tag "EXCLUSIVE" / "DROP": dourado (#FBBF24) ou vermelho blood (#DC2626) em caixa alta
- Contagem limitada: branco ou amarelo em tipografia bold
- Texto principal: branco puro (#FFFFFF)
- CTA: dourado sólido ou cor do accent

**Tipografia:**
- Tag "DROP" / "EXCLUSIVE": Display display Serif or aggressive Sans (Bebas Neue / Anton) 44-56pt caixa alta
- Headline/nome do produto: Montserrat ExtraBold 32-40pt
- Contagem ("500 UNIDADES"): Inter ExtraBold 22-26pt tracking +8%
- CTA: Inter ExtraBold 22pt caixa alta

**Iluminação:** hero iluminado com spotlight focado (key light top-center 0°, fall-off rápido); resto do frame em shadow quase total. Rim light sutil atrás do hero da cor do accent (dourado). Drop shadow sob hero: ângulo 90° blur 50px preto 70% opacidade (dramático).

**Fundo:** quase preto com **10% noise** + opcional raios de luz radial atrás do hero (spotlight feel). Partículas de poeira/vapor dourado flutuando (15% opacidade, 5-8 partículas).

**Saturação:** ultra-baixa no ambiente, alta no hero e no accent — contraste máximo para simular vitrine de joalheria/exclusive drop.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Tag "DROP" ou "EXCLUSIVO" top-center em display font
2. Hero (produto/conteúdo/avatar) centralizado, spotlight dramático, ocupando 55% da altura
3. Headline abaixo do hero
4. Chip de escassez ("500 UNIDADES" / "MEMBERS ONLY") em linha abaixo da headline
5. Data/hora de lançamento (opcional): "23.04.2026 · 20:00"
6. CTA na base

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px e bottom 250px
- Top 10-18%: Tag "DROP"
- 18-65%: Hero centralizado, spotlight dramático
- 65-75%: Headline + chip escassez
- 75-88%: Data de lançamento + CTA pill
- 88-100%: Logo (crop-safe)

**16:9:** NÃO SUPORTADO. Drop vertical + spotlight não escala wide. Para 16:9 usar F125.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cinematic Exclusive Content Drop Card ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION:
- Background: near-black gradient from #0A0A0A top to #18181B bottom, 10% film grain, dramatic radial spotlight glow behind hero at 35% opacity in {ACCENT_COLOR}, 5-8 suspended dust or vapor particles in {ACCENT_COLOR} at 15% opacity floating in upper third
- Top-center (8-18%): tag "{DROP_TAG}" in large display font "{TAG_FONT_STYLE}" uppercase, {ACCENT_COLOR} fill with subtle letter-spacing, optional horizontal divider lines flanking
- Center (18-65%): photorealistic hero render of "{HERO_DESCRIPTION}", lit by single top-center spotlight from 0 degrees with fast fall-off, deep shadows on sides, {ACCENT_COLOR} rim light from behind at 40% intensity, dramatic drop shadow beneath at 90 degrees 70% opacity 50px blur, premium cinematic staging
- Below hero (65-72%): product/drop name "{HEADLINE}" in white Montserrat ExtraBold uppercase, max 2 lines centered
- Just below headline: scarcity chip "{SCARCITY_TEXT}" in translucent white pill rounded 99px, with white ExtraBold text tracking +8%
- Optional (72-78%): release date line "{RELEASE_DATE}" in white Inter Regular with widely spaced dots separating elements
- Bottom-center (78-90%): rectangular CTA button in {ACCENT_COLOR} solid with dark bold text "{CTA_TEXT}"

STYLE:
- Cinematic exclusive-release aesthetic, premium drop culture tone
- Only the hero is photorealistic — everything else flat typography
- All text elements use solid flat colors with correct spelling mandatory
- Deep shadows and rim lighting evoke luxury jewelry/hypebeast drop feel
- Mobile-first legibility despite moody background
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Hero product
2. Drop tag
3. Headline
4. Scarcity chip
5. CTA
6. Release date (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-18%): drop tag centered
- Middle (18-65%): hero enlarged and centered with same spotlight and rim light
- 65-75%: headline + scarcity chip stacked
- 75-88%: release date + pill CTA
- Below safe (88-100%): logo (crop-safe)

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita Black Edition"` |
| `HERO_DESCRIPTION` | sim | — | `"matte-black numbered jar of creatine with gold foil label and wax seal"` |
| `DROP_TAG` | sim | `"DROP EXCLUSIVO"` | `"MEMBERS ONLY"` / `"LIMITED EDITION"` |
| `TAG_FONT_STYLE` | sim | — | `"display serif bold"` / `"aggressive sans condensed"` |
| `HEADLINE` | sim | — | `"BLACK EDITION"` |
| `SCARCITY_TEXT` | sim | — | `"500 UNIDADES · NUMERADAS"` |
| `RELEASE_DATE` | não | — | `"23.04.2026 · 20:00"` |
| `ACCENT_COLOR` | sim | `"#FBBF24"` | `"#DC2626"` / `"#10B981"` |
| `CTA_TEXT` | não | `"ENTRAR NA LISTA"` | `"GARANTIR UNIDADE"` |
| `TONE` | sim | `"cinematic-exclusive"` | `"cinematic-exclusive"` / `"hypebeast-drop"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"luxury"` |
| `PRODUCT_CATEGORY` | sim | `"health-supplement"` | `"health"` / `"fashion"` / `"app"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (drop culture):**
```
Douravita Black Edition 🖤

500 unidades. Cada pote numerado à mão, de 1 a 500.
Mesma creatina premium que você conhece — embalagem de colecionador.

Lançamento: segunda-feira, 20h.
Entra na lista pra não perder.
```

**Primary Text — Variação B (escassez pura):**
```
500 potes. É isso.

Quando acabar, não refazemos esse rótulo.

Black Edition — Douravita.
Entra na lista agora. O link fica aberto só 24h.
```

**Primary Text — Variação C (orgulho de colecionador):**
```
Essa edição aqui a gente fez pra quem coleciona.

Rótulo fosco preto, selagem em cera, número gravado na base.
O suplemento premium que vira objeto de desejo.

500 unidades. Segunda às 20h.
```

**Título do anúncio (headline):**
- A: `Black Edition — 500 Unidades`
- B: `Drop Exclusivo — Segunda 20h`
- C: `Edição Numerada — Lista Aberta`

## Variações A/B do Formato

1. **V1 — Countdown Ativo:** adicionar timer grande "03d 12h 45m" logo abaixo do release_date. Boost massivo de CTR nas últimas 48h — ideal para push de lista de espera.
2. **V2 — Collab Dual-Logo:** dois logos lado-a-lado no topo ("Douravita × [Parceiro]") + produto hero com branding combinado. Mecânica de hype quando o drop envolve collab real.
3. **V3 — Reveal Half-Hidden:** produto parcialmente visível (50% fora do frame ou coberto por sombra). Aumenta curiosidade, gera clique por "querer ver completo". Bom para audiência já aquecida na marca.

## Compliance (BR)

- **CDC Art. 30 + 31:** se anunciar "500 unidades numeradas", deve entregar numeração real. Landing deve permitir verificação ("veja seu número em ordem de compra").
- **Meta Ads:** aprovado normalmente, mas evitar linguagem de "venda privada" que sugira exclusão social. Tom "drop" é ok; tom "só pra os ricos" não.
- **ANVISA (saúde):** edição limitada de suplemento ainda precisa de registro completo. Rótulo pode mudar cor/design, mas composição e claims regulados.

## Export Specs

- Formato: PNG (hero render + texto crisp)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F199-{produto-slug}-{drop-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma:
- Seta/ícone do CTA
- Logo da marca rodapé
- Countdown real se ativo
- Disclaimer ("*sujeito à disponibilidade, máx 2 por CPF")
- URL / short link

## Erros Comuns

1. **Hero mal iluminado:** se o spotlight não "isola" o produto do fundo, o efeito drop se perde. Shadow profunda no fundo é obrigatória — é o que transforma "anúncio" em "cerimônia de drop".
2. **Escassez inflacionada:** anunciar "500 unidades" quando na verdade tem 5.000 destrói confiança permanentemente. Exclusividade real > marketing de escassez falso.
3. **CTA genérico:** "Comprar agora" em drop é errado. Drop opera em lista de espera ou momento específico — CTA deve ser "Entrar na lista", "Avisar no lançamento", "Reservar" ou similar.
