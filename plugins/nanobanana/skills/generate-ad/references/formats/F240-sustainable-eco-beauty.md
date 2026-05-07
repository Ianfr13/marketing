---
id: F240
template_version: 2.0
name: Sustainable / Eco Beauty
category: Beauty & Personal Care
subcategory: Sustainability & Ethics
industry: health
ad_type: static
angles: [sustainability, ethics, brand-values, conscious-consumption]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [brand-positioning, values-aligned-audience, premium-natural, green-launch]
avoid_for: [pure-discount, fast-fashion, heavy-industrial-brands]
event_tags: [earth-day, world-environment, sustainability-week, refill-launch]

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
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumbnail", aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_midarticle,  name: "Taboola Mid-Article",    aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: gdn_leaderboard,        reason: "728x90 — estética eco precisa profundidade visual" }
    - { id: gdn_mobile_banner,      reason: "320x50 — selos e micro-texto ilegíveis" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res destrói textura natural da imagem" }
---

# Sustainable / Eco Beauty

Anúncio estático que comunica **compromisso ambiental do produto/marca** — embalagem reciclada, fórmula vegana, cruelty-free, refilável, certificação de origem sustentável. Estética minimalista natural, paleta botânica, props orgânicos (folhas, pedras, madeira bruta). Usado para posicionamento de marca consciente e captação de audiência values-driven.

## Psicologia

- **Congruência de valores:** consumidores 55+ com alto poder de compra valorizam ética ambiental; ao ver marca alinhada, transferem confiança e pagam premium.
- **Redução de culpa:** compra "verde" alivia dissonância cognitiva do consumismo — o ad permite ao cliente comprar sem culpa.

## Visual DNA

**Paleta (uso exato):**
- Fundo: creme natural (#F4E8D4) ou verde-sálvia (#A8B5A0) ou barro (#C9A877)
- Elementos naturais: verde-folha (#6B7F3F), marrom-madeira (#8B6B4A), branco-pedra (#E8E4DC)
- Accent: verde floresta (#2F4F3A) ou dourado-natural (#C9A574)
- Texto: grafite (#2A2A2A) ou verde-escuro (#1F3B2E)
- Selos/certificações: verde (#3F6B3F) ou preto puro (#1A1A1A)

**Tipografia:**
- Headline: serif natural (Cormorant, Crimson Pro) em caixa baixa — orgânica
- Subtexto: sans-serif humanista (Gotham Book, Inter Light)
- Labels de selo: sans-serif small-caps (Futura Book)
- Micro-legendas: mono leve (Plex Mono Light)

**Iluminação:** luz natural de janela, **soft diffused** como em foto de padaria artesanal. Sombras suaves, desfocadas — ângulo 60°, blur 35px, opacidade 20%. Zero specular agressivo. Vibes "morning light, slow living".

**Fundo:** superfície orgânica real — linho bruto amassado, madeira não-tratada, pedra lisa, barro, papel reciclado. Micro-partículas naturais (sementes, folhas secas, grãos de terra) em props discretos.

**Saturação:** baixa, paleta terrosa, +3 temperatura (levemente quente), levemente dessaturado (-5). Produto e natureza equilibrados; nenhum elemento gritante.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Produto à esquerda-centro (35% largura) — embalagem eco (vidro âmbar, kraft, alumínio fosco) sobre superfície natural
2. Elementos botânicos ao redor: folha fresca, galho, pedra, gota d'água — composição tipo still-life editorial
3. Headline à direita ("natureza nos guia" / "menos impacto, mais cuidado") — caixa baixa, serif orgânica
4. Selos eco-certificação em linha inferior: vegano, cruelty-free, reciclável, carbon-neutral (3-4 badges)
5. Tagline/subtexto em 1 linha abaixo da headline
6. Wordmark canto inferior discreto

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-20%: Headline centralizada em serif orgânica
- 20-65%: Produto centralizado sobre superfície natural, com botanicals ao redor (flat lay slight angle)
- 65-75%: Tagline/subtexto
- 75-88%: Fila horizontal de selos de certificação
- 88-95%: Wordmark

**16:9 (Masthead, Taboola):**
- Produto à esquerda 35%, composição botânica continuando até 60%, texto à direita 40%
- Atmosfera panorâmica de still-life natural

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a sustainable/eco beauty editorial static ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (still-life natural layout):
- Background: {BACKGROUND_SURFACE} (rough natural linen / untreated wood / smooth river stone / raw clay), natural soft diffused window light from 60 degrees, muted earthy palette
- Left-center (35% width): photorealistic {PRODUCT_HERO_VISUAL} (eco packaging: amber glass bottle / kraft paper jar / matte aluminum tin / refillable vessel), natural soft shadow at 60 degrees with 20% opacity 35px blur, product feels tactile and handmade
- Around the product: arranged botanical still-life props — a fresh {BOTANICAL_1} leaf or sprig, a small {BOTANICAL_2}, a small pebble or stone, a single water droplet, a folded natural fabric corner — all in natural earth tones, no plastic, composed like a slow-living flat-lay
- Right area: headline "{HEADLINE}" in Cormorant Serif italic or regular, lowercase, {TEXT_COLOR}, max 6 words, letter-spaced gently
- Just below headline: tagline "{TAGLINE}" in sans humanist light 18pt, same color, 1 line max
- Bottom horizontal row: 3-4 eco certification badges shown as small circular or shield-shape seals: "{CERT_1}", "{CERT_2}", "{CERT_3}", "{CERT_4}" — each in small-caps Futura Book label, {ACCENT_HEX} outline
- Bottom-right: {BRAND_NAME} wordmark small, elegant, {ACCENT_HEX}

STYLE:
- Slow-living morning-light editorial aesthetic, Kinfolk magazine feel
- Everything feels natural and tactile — zero shiny plastic, zero artificial gradient
- Lighting is soft directional from a window, warm but not golden-hour extreme
- Botanical props are fresh real plants, not clipart — their shadows blend with the product shadows
- Palette stays earthy — greens, browns, creams, stone grays
- All text solid flat color, crisp spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Headline
3. Certification badges row
4. Tagline
5. Botanical props
6. Brand wordmark

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical still-life:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): Headline centered in Cormorant lowercase
- Upper-middle (20-65%): Product centered on natural surface with botanical props arranged around (flat-lay slight angle), same lighting
- Mid (65-75%): Tagline centered in sans humanist light
- Lower (75-88%): Horizontal row of 3-4 certification badges centered
- Bottom (88-95%): Brand wordmark centered

Same palette, same organic still-life props, same soft window light.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Colágeno + Vitamina C Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"amber glass refillable jar with kraft-paper label, minimal embossed branding, natural cork lid"` |
| `PRODUCT_CATEGORY` | sim | — | `"beauty-supplement"` |
| `PRODUCT_STYLE` | sim | `"eco-editorial"` | `"eco-editorial"` / `"minimal-natural"` / `"handmade-artisan"` |
| `BACKGROUND_SURFACE` | sim | — | `"rough natural linen fabric in cream tone"` / `"untreated oak wood"` / `"raw clay slab"` |
| `BOTANICAL_1` | sim | — | `"eucalyptus"` / `"acerola leaf"` / `"sage sprig"` |
| `BOTANICAL_2` | sim | — | `"dried chamomile bud"` / `"small stone"` |
| `HEADLINE` | sim | — | `"natureza nos guia"` / `"menos impacto, mais cuidado"` |
| `TAGLINE` | sim | — | `"Embalagem refilável. Fórmula vegana. Zero desperdício."` |
| `CERT_1` | sim | — | `"VEGANO"` |
| `CERT_2` | sim | — | `"CRUELTY FREE"` |
| `CERT_3` | sim | — | `"EMBALAGEM RECICLÁVEL"` |
| `CERT_4` | não | — | `"CARBON NEUTRAL"` |
| `BACKGROUND_COLOR_HEX` | sim | `"#F4E8D4"` | `"#F4E8D4"` / `"#A8B5A0"` |
| `TEXT_COLOR` | sim | `"#1F3B2E"` | `"#1F3B2E"` / `"#2A2A2A"` |
| `ACCENT_HEX` | sim | `"#2F4F3A"` | `"#2F4F3A"` / `"#C9A574"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `TONE` | sim | `"slow-living-editorial"` | `"slow-living-editorial"` / `"minimal-scandi"` / `"handmade-warm"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (manifesto):**
```
A gente fez as contas:

Cada pote Douravita refil evita 38g de plástico que ia parar no mar.

Multiplica isso por 120 mil clientes e você entende por que a gente não vai voltar atrás.

Embalagem refilável. Fórmula vegana. Acerola 100% brasileira.
```

**Primary Text — Variação B (educativo):**
```
Suplemento "natural" em embalagem plástica é contrassenso.

Por isso o Colágeno Douravita vem em vidro âmbar refilável — você compra o pote uma vez e só repõe o conteúdo.

Menos lixo. Menos custo. Mesmo resultado.
```

**Primary Text — Variação C (convite):**
```
Refil chegou.

A partir de hoje, seu Colágeno Douravita vem em embalagem refilável. Economia no bolso, economia no planeta.

Quem já tem pote antigo: troca por refil com 20% OFF. Link na bio.
```

**Título do anúncio (headline):**
- A: `Colágeno refilável`
- B: `Beleza com menos plástico`
- C: `Natureza nos guia — Douravita`

## Variações A/B do Formato

1. **V1 — Flat-Lay Overhead:** câmera a 90° do topo, still-life completo em vista aérea. Produto central + botanicals em raios ao redor. Mais magazine-editorial, funciona super bem em 1:1.
2. **V2 — Embalagem Antes/Depois:** split mostrando pote antigo (plástico) → pote novo (refil/vidro). Narrativa de upgrade sustentável. Formato comparativo direto.
3. **V3 — Produto em Natureza Real:** produto fotografado em ambiente outdoor real (jardim, beira de rio, bosque), sem studio. Mais premium autêntico, exige produção de foto real ou prompt muito específico.

## Compliance (BR)

- **CDC Art. 37 + Greenwashing (CONAR 27/2011):** claims sustentáveis DEVEM ser verificáveis. "Vegano" exige certificação; "reciclável" exige infraestrutura de reciclagem local; "carbon neutral" exige compensação documentada.
- **Meta Ads:** alegações ambientais sem base aparecem em auditoria e podem ser pausadas. Ter documentação pronta.
- **ANVISA (Douravita):** embalagem eco não pode sugerir propriedade terapêutica extra ("mais natural = mais eficaz" é claim restrito).
- **Selos:** só usar selos de certificadores reais (Leaping Bunny, PETA Vegan, FSC, etc.). Selos inventados = propaganda enganosa.

## Export Specs

- Formato: JPG 92% (foto natural comprime bem) ou PNG se headline for muito tipográfica
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F240-{produto-slug}-eco-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos:
- Selos oficiais de certificação (Leaping Bunny, FSC, PETA) — inserir vetor oficial
- Números de registro ambiental / ANVISA
- Logo vetorial da marca
- URL / QR code para relatório de sustentabilidade
- Fine print ("*compensação via carbono CO2")
- CTA botão com ícone

## Erros Comuns

1. **Greenwashing visual sem backup:** mostrar selos sem ter certificação real é risco legal e reputacional. Só usar o que a marca comprovadamente tem.
2. **Estética estéril demais:** sustentabilidade que parece "branca limpa SaaS" perde a conexão natural. Precisa ter textura, imperfeição, vida — não plástico branco.
3. **Produto desalinhado:** fórmula com silicone e embalagem plástica dentro de uma campanha "eco" cria dissonância. Só fazer esse formato se o produto realmente encaixa no claim.
