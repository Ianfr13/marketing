---
id: F514
template_version: 2.0
name: Augmented Reality / Try-On
category: Lead Generation & Interactive
subcategory: AR Experience & Virtual Try-On
industry: multi
ad_type: static
angles: [experiencia, reducao-de-incerteza, novidade-tech, personalizacao, sensorial]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [ecom-beauty, ecom-eyewear, ecom-furniture, ecom-apparel, high-consideration]
avoid_for: [audiencia-55-plus-tech-averse, produto-commodity, b2b]
event_tags: [launch-ar, tech-campaign, beauty-week, back-to-school]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical, recommended: true }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350" }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920", recommended: true }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — estética selfie AR não performa como editorial" }
    - { id: taboola_midarticle,     reason: "Native — formato AR fora do contexto" }
    - { id: yt_masthead,            reason: "Formato 16:9 incompatível com selfie vertical" }
    - { id: gdn_leaderboard,        reason: "728x90 — face humana + UI não cabe" }
    - { id: gdn_mobile_banner,      reason: "320x50 inviável" }
    - { id: fb_right_column,        reason: "Low-res desktop destrói detalhe de try-on" }
---

# Augmented Reality / Try-On

Anúncio estático que simula uma tela de realidade aumentada — selfie do usuário com produto sobreposto (óculos, maquiagem, móvel na sala) + overlays de UI do AR (pontos de tracking, botões, reticle) + CTA "experimentar agora". Usar para reduzir incerteza de compra online em verticais beauty, eyewear, apparel e furniture.

## Psicologia

- **Redução da incerteza visual:** ver o produto "em mim/no meu ambiente" antes de comprar elimina a aposta cognitiva — reduz devolução e aumenta ticket.
- **Novidade tecnológica + prova de diferencial:** AR ainda surpreende (2026 não é ubíquo) — o próprio formato sinaliza marca moderna e reduz objeção "marca genérica".

## Visual DNA

**Paleta (uso exato):**
- Fundo: ambiente real em foto (cena de sala/rosto humano/banheiro), levemente desfocado
- Overlay UI AR: branco #FFFFFF com bordas de 2px, glow sutil (box-shadow amarelo-esverdeado #A3E635 com blur 8px)
- Pontos de tracking: pontos brancos pequenos em grid semi-visível
- Reticle/alvo central: círculo branco outline + cruz central
- CTA: cor vibrante de marca (ex: rosa #EC4899 para beauty, azul #2563EB para tech) com texto branco
- Label "AR" badge: branco sobre preto arredondado

**Tipografia:**
- Labels AR: sans-serif condensada tech (Inter Medium, IBM Plex Sans Medium)
- Nome do produto: Inter Bold
- Preço: tabular bold
- CTA: Inter Bold caixa alta

**Iluminação:** luz natural do ambiente (selfie) ou mockup de celular em mão. Produto AR deve parecer renderizado em tempo real — leve halo/glow em torno dele.

**Fundo:** ambiente fotográfico autêntico (bathroom mirror, living room, face close-up), com DOF sutil. Nunca fundo de estúdio chapado.

**Saturação:** cena real em saturação natural, overlays UI em alto contraste branco.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Cena AR (selfie com produto sobreposto OU sala com móvel sobreposto) ocupa 100% do fundo
2. Badge "AR" top-left em preto
3. Reticle/crosshair central (sutil, não dominante)
4. Pontos de tracking visíveis em torno do produto AR
5. Painel flutuante bottom com nome do produto + preço + mini-swatches de variantes
6. CTA "EXPERIMENTAR" em botão flutuante na base

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover) — RECOMMENDED:**
- Safe zones: evitar top 250px e bottom 250px
- Top 8-15%: badge "AR EM USO" + logo marca + ícone câmera/swap
- 15-80%: scene full-frame vertical (selfie com produto OU ambiente com móvel inserido)
- Pontos de tracking e reticle sobrepostos à cena
- 80-90%: painel bottom com produto + preço + 3 swatches
- 90-95%: CTA full-width "EXPERIMENTAR AGORA"

**16:9:** NÃO SUPORTADO. AR try-on é intrinsecamente vertical (selfie, retrato). Para 16:9, redirecionar a F514b (AR Room/Environment variant horizontal) ou F517 (AI-Powered Smart Recommendation).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an Augmented Reality try-on interface static ad in {ASPECT_RATIO} aspect ratio for "{PRODUCT_NAME}".

COMPOSITION (horizontal layout):
- Full-frame background: photorealistic scene of "{AR_SCENE_DESCRIPTION}" (e.g. a person's face in a bathroom mirror, or a living room) in natural ambient lighting, subtle depth-of-field blur in surrounding areas
- Virtual product overlay: "{VIRTUAL_PRODUCT_RENDER}" rendered on top of the scene with soft glow edge (8px blur, warm yellow-green #A3E635 at 30% opacity), photorealistic integration but slightly "AR-enhanced" feel
- Faint tracking dots pattern around the product area (small white dots in loose grid)
- Central subtle reticle: thin white circle outline with small crosshair, not dominant
- Top-left corner: small rounded badge solid black with white "AR" text, plus optional camera-swap icon
- Top-right corner: brand logo or wordmark in white
- Bottom (75-92%): floating white #FFFFFF rounded panel (16px corners) containing:
  - Left: small thumbnail of product
  - Center: "{PRODUCT_NAME}" in bold + price "{PRICE}" tabular below
  - Right: row of 3 small color/variant swatches
- Bottom (92-98%): floating rectangular CTA button in "{BRAND_ACCENT_COLOR}" with white bold uppercase text "{CTA_TEXT}"

STYLE:
- Authentic AR interface aesthetic, real environment photo + UI overlay
- Product has slight digital glow suggesting augmented render
- All UI elements (badges, panels, reticle) are flat white with subtle shadows
- All text is solid flat colors with correct spelling mandatory
- Feels like a real AR try-on screenshot the user could replicate
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. AR scene with virtual product on user/space
2. Product info panel
3. CTA button
4. AR badge
5. Tracking dots and reticle
6. Brand logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts — RECOMMENDED)

```
Replace COMPOSITION with vertical full-frame layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (8-15%): small badge "AR EM USO" on left + brand logo on right
- Middle (15-80%): full-vertical scene of "{AR_SCENE_DESCRIPTION}" with "{VIRTUAL_PRODUCT_RENDER}" overlaid, soft glow around product, faint tracking dots, subtle centered reticle
- Lower (80-90%): floating white product info panel full-width with thumbnail + name + price + 3 swatches
- Bottom (90-95%): full-width rounded CTA button in brand accent color with white bold uppercase text "{CTA_TEXT}"

Everything else (palette, product glow, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Batom Matte Douravita Beauty"` |
| `AR_SCENE_DESCRIPTION` | sim | — | `"woman 30s looking into bathroom mirror, warm morning light, neutral walls"` |
| `VIRTUAL_PRODUCT_RENDER` | sim | — | `"deep berry matte lipstick applied on lips, slightly glossy AR render"` |
| `PRICE` | sim | — | `"R$ 89"` |
| `BRAND_ACCENT_COLOR` | sim | — | `"#EC4899"` (rosa beauty) |
| `CTA_TEXT` | sim | `"EXPERIMENTAR AGORA"` | `"VER NO MEU ROSTO"` |
| `TONE` | sim | `"tech-confident"` | `"tech-confident"` / `"playful"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | — | `"beauty"` / `"eyewear"` / `"furniture"` / `"apparel"` |
| `PRODUCT_STYLE` | sim | `"ar-modern"` | `"ar-modern"` / `"ar-minimalist"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"9:16"` | `"9:16"` / `"4:5"` / `"1:1"` |
| `AR_ELEMENT_TYPE` | sim | `"face-try-on"` | `"face-try-on"` / `"room-place"` / `"body-try-on"` |
| `GLOW_COLOR` | não | `"#A3E635"` | `"#A3E635"` / `"#38BDF8"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (tech/novidade):**
```
Abra o link. Aponte a câmera. Veja o sérum fazendo efeito na SUA pele em 10 segundos.

A gente não quer que você compre no escuro. Quer que você VEJA.
Experimentar é grátis e não precisa cadastro.
```

**Primary Text — Variação B (redução de incerteza):**
```
"Será que combina comigo?"

A pergunta que toda mulher 55+ faz antes de testar um sérum novo — e a que a gente resolveu em 10 segundos com nossa experiência AR.

Abre o link. Testa. Depois decide.
```

**Primary Text — Variação C (direto):**
```
AR = Realidade Aumentada = você testa sem sair de casa.
Link abre a câmera e mostra como fica. 100% gratuito.
```

**Título do anúncio (headline):**
- A: `Teste AR em 10 segundos`
- B: `Veja no seu rosto antes de comprar`
- C: `Experiência AR — grátis`

## Variações A/B do Formato

1. **V1 — AR de Ambiente (furniture/room):** trocar selfie por foto de sala do usuário com produto flutuando/posicionado. Categoria móveis/decor. Glow pode ser azul #38BDF8.
2. **V2 — Split Before/After:** frame dividido vertical — esquerda sem AR, direita com AR aplicado. Comunica o valor sem precisar abrir app. Funciona em IG Feed.
3. **V3 — Face AR Com Swatches em Linha Horizontal:** 3 variantes do produto aplicadas em 3 mini-previews abaixo da cena principal (ex: 3 tons de batom). Valor de escolha explícito.

## Compliance (BR)

- **Meta Ads — Disclosure AR:** se o anúncio usa AR Meta (Spark AR), deve estar vinculado como Branded Effect. Se é terceirizado, landing deve entregar a experiência ou = anúncio enganoso.
- **CDC + Disclosure:** incluir "*imagem ilustrativa do efeito AR; resultado real pode variar com iluminação/câmera" em fine print.
- **LGPD + câmera:** ao abrir AR, app deve pedir permissão de câmera com texto claro e não armazenar imagem sem opt-in.

## Export Specs

- Formato: PNG (preservar overlays flat) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F514-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay (Figma/Canva):
- Seta/ícone dentro do CTA
- Ícone "abrir câmera" no CTA
- Logo da marca em miniatura
- Fine print ("*imagem ilustrativa do efeito AR")
- URL curto / deep link para AR
- Selo "Powered by [Spark AR / Lens Studio]"

## Erros Comuns

1. **Produto AR obviamente "colado":** integração ruim (sombra errada, escala errada) mata credibilidade. Produto deve ter sombra/iluminação coerente com a cena.
2. **Sem pontos de tracking/reticle:** sem os elementos de UI AR, a imagem parece só fotomontagem — perde o gancho "é AR real". Manter ao menos 1 elemento visual AR (badge + tracking dots ou reticle).
3. **CTA "comprar":** quebra a promessa. CTA deve ser "experimentar", "ver no meu rosto", "colocar na minha sala" — consistente com a experiência interativa prometida.
