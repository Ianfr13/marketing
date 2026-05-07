---
id: F467
template_version: 2.0
name: Location-Based / Nearby Offer
category: Local Services
subcategory: Retargeting & Remarketing
industry: multi
ad_type: static
angles: [proximidade, urgencia-geografica, conveniencia, hiperlocal]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [geo-targeting, foot-traffic, drive-to-store, hiperlocal]
avoid_for: [e-commerce-nacional, cold-audience, b2b-enterprise]
event_tags: [geo-fenced, evento-local]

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
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — pin de mapa não comunica conteúdo editorial" }
    - { id: taboola_midarticle,     reason: "Native — hiperlocal confunde em artigo genérico" }
    - { id: yt_masthead,            reason: "16:9 — mapa+texto dissolve em wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem altura pro mapa" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — nome da cidade fica ilegível" }
---

# Location-Based / Nearby Offer

Anúncio estático geo-fenced que usa o nome do bairro/cidade do usuário no próprio creative ("Só pra quem está em Moema"). Composição com pino de mapa estilizado, distância até loja/ponto e oferta regional. Usar em campanhas hiperlocais de drive-to-store ou entrega rápida em raio específico.

## Psicologia

- **Relevância explícita:** ver o nome do próprio bairro em um anúncio gera parada imediata no scroll — o cérebro interpreta como mensagem direta, não publicidade.
- **Urgência geográfica:** "só hoje em [bairro]" combina escassez temporal + territorial, duplicando a percepção de exclusividade.

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde-azulado suave (#E6FAF7) ou bege claro (#F5EFE6) — tons de mapa
- Headings: azul escuro (#1A1A2E)
- Texto de apoio: cinza grafite (#4B5563)
- Pino de localização: vermelho vibrante (#E94560) com sombra
- CTA: preto sólido (#000000) com texto branco

**Tipografia:**
- Nome do bairro/cidade: serifa moderna — Playfair Display Bold 44pt (humaniza, personaliza)
- Headline: Montserrat Bold 28pt
- Distância/endereço: Inter Medium 20pt
- CTA: Montserrat Bold 22pt caixa alta

**Iluminação do produto:** se houver produto, iluminação natural suave, como se visto em loja física (luz fluorescente quente 45° topo). Drop shadow 45°, blur 20px, preto 20%.

**Fundo:** ilustração de mapa estilizada em 30-40% de opacidade (ruas, avenidas principais do bairro, sem ser Google Maps literal). Pino vermelho cravado marcando o ponto. 4% noise sobre tudo.

**Saturação:** baixa no mapa (tom sépia-claro), alta no pino e CTA.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10-20%: headline curta "OFERTA NO SEU BAIRRO" / "ENTREGA GRÁTIS AQUI"
2. 20-45%: nome do bairro/cidade GIGANTE em serifa ("MOEMA", "PINHEIROS")
3. 45-60%: mapa estilizado com pino vermelho cravado + distância ("A 1,2 km de você")
4. 60-78%: descrição da oferta + produto miniatura à direita
5. 78-90%: CTA retangular preto
6. 90-100%: horário e endereço pequeno

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-22%: headline
- 22-45%: nome do bairro gigante
- 45-62%: mapa com pino + distância
- 62-78%: oferta + produto
- 78-90%: CTA full-width
- 90-100%: endereço/horário

**16:9:** NÃO SUPORTADO. Nome do bairro em serifa + mapa + produto precisam de verticalidade. Usar F463 (referral) em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a hyperlocal neighborhood offer ad in {ASPECT_RATIO} aspect ratio.

COMPOSITION (horizontal layout, map-themed hyperlocal aesthetic):
- Background: soft teal #E6FAF7 or warm beige #F5EFE6 with stylized illustrated map of {NEIGHBORHOOD_NAME} at 30-40% opacity — main streets and avenues as thin gray lines, park blocks as soft green patches, not Google Maps literal, more like a handmade cartography with 4% grain texture over everything
- Top 10-20%: headline "{HEADLINE}" in Montserrat Bold navy #1A1A2E, centered, max two lines
- Middle-upper 20-45%: massive neighborhood name "{NEIGHBORHOOD_NAME}" in Playfair Display Bold or elegant modern serif, navy, centered, wide tracking, occupying 20% of image height
- Middle 45-60%: stylized red location pin #E94560 with shadow planted on the map below the text, with small distance label "{DISTANCE_LABEL}" next to the pin in Inter Medium
- Lower-middle 60-78%: offer description "{OFFER_LINE}" on the left in Inter Regular, and small photorealistic thumbnail of {PRODUCT_HERO_VISUAL} on the right with warm natural lighting, drop shadow 45 degrees 20% opacity 20px blur
- Lower 78-90%: rectangular black CTA button with white bold text "{CTA_TEXT}"
- Bottom 90-100%: small gray text "{ADDRESS_HOURS}" (address + opening hours)

STYLE:
- Handmade cartography meets local retail, boutique neighborhood vibe
- Neighborhood name is the undisputed hero
- Red pin is the only high-saturation element besides CTA
- Correct spelling mandatory (especially the neighborhood name)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Neighborhood name
2. Red pin + distance
3. Headline
4. CTA
5. Offer + product thumb
6. Address/hours

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-22%): headline centered
- Middle-upper (22-45%): neighborhood name massive centered
- Middle (45-62%): map background with red pin, distance label below
- Middle-lower (62-78%): offer line + product thumbnail
- Lower (78-90%): CTA full-width black button
- Bottom (90-100%): address + hours small

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `HEADLINE` | sim | `"OFERTA NO SEU BAIRRO"` | `"FRETE GRÁTIS HOJE AQUI"` |
| `NEIGHBORHOOD_NAME` | sim | — | `"MOEMA"` / `"PINHEIROS"` / `"BATEL"` |
| `DISTANCE_LABEL` | sim | — | `"A 1,2 km de você"` / `"Entrega em 40 min"` |
| `OFFER_LINE` | sim | — | `"Frete grátis em qualquer pedido acima de R$ 99"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black supplement jar"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium"` |
| `CTA_TEXT` | sim | `"APROVEITAR OFERTA"` | `"VER ENDEREÇO"` |
| `ADDRESS_HOURS` | sim | — | `"Rua Pamplona 1000 · Seg-Sex 9-19h"` |
| `TONE` | sim | `"neighborly"` | `"neighborly"` / `"urgent"` / `"warm"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `MAP_TINT_OVERRIDE` | não | `"#E6FAF7"` | `"#F5EFE6"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (hiperlocal friendly):**
```
Fala, Moema. 👋

Hoje tem entrega expressa da Creatina Douravita pro seu CEP — chega em até 90 minutos, com 10% OFF de bônus por estar perto.

Frete grátis em pedidos acima de R$ 99.
```

**Primary Text — Variação B (urgência geográfica):**
```
Só pra quem está em Moema: 10% OFF + entrega em 90 min.

É hiperlocal porque a gente testou só aqui — se der certo, expande. Aproveita enquanto é exclusivo do seu bairro.
```

**Primary Text — Variação C (conveniência direta):**
```
Creatina em 90 minutos na sua porta. Moema only.
10% OFF hoje. Clica e pede.
```

**Título do anúncio (headline):**
- A: `Entrega expressa em Moema`
- B: `Oferta especial Moema — hoje`
- C: `10% OFF + entrega 90min`

## Variações A/B do Formato

1. **V1 — Mapa Vazio + Pin Solo:** sem desenho das ruas, só fundo liso e pino isolado. Minimalista moderno, funciona em marcas premium.
2. **V2 — Foto Real do Local:** substitua o mapa ilustrado por foto real de ponto de referência do bairro (Parque Ibirapuera, Shopping Eldorado). Aumenta reconhecimento imediato.
3. **V3 — Tempo em vez de Distância:** em vez de "1,2 km", mostrar "40 min de entrega" como hero — mais relevante em cidades com trânsito caótico.

## Compliance (BR)

- **LGPD:** geo-segmentação é ok quando baseada em dados declarados (CEP cadastrado) ou IP. Não sugerir no creative que você "sabe a rua exata do usuário" — viola princípio de minimização.
- **Meta Ads:** evitar copy que parece rastreamento invasivo ("sabemos onde você está"). Usar linguagem inclusiva: "Oferta para quem está em [bairro]".
- **Produto saúde (Douravita):** nome do bairro não pode implicar alegação clínica regional ("pra gente de Moema treinar melhor"). Oferta é logística/preço, nunca terapêutica.

## Export Specs

- Formato: PNG (preferido — mapa com traços finos degrada em JPG baixo) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F467-geo-{bairro-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone no CTA
- QR code para rota no Waze/Google Maps
- Logo da marca em miniatura
- Termos legais ("*oferta válida no CEP listado")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Mapa genérico ou errado:** usar ruas de outra cidade ou mapa fictício quebra a confiança. Referência visual precisa evocar o bairro real, mesmo que estilizada.
2. **Nome do bairro pequeno:** formato vive da relevância geográfica. Se o nome não é o primeiro elemento lido, a taxa de parada cai 50%.
3. **Oferta não-exclusiva do bairro:** se o desconto mostrado também está disponível em campanha nacional, o ad perde credibilidade. Sempre incluir algo exclusivo (mesmo que marginal, como "frete grátis hoje").
