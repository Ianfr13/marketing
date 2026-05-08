---
id: F403
template_version: 2.0
name: Regiao Nordeste / Salvador-Recife
category: Brasil & LATAM
subcategory: Geo-Targeting Regional
industry: multi
ad_type: static
angles:
- geo-targeting
- identidade-cultural
- pertencimento-regional
- prova-local
funnel_stages:
- tofu
- mofu
- bofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- geo-campanha
- nordeste-targeting
- identidade-cultural
- performance-regional
avoid_for:
- campanha-nacional-genérica
- audiencia-fora-nordeste
- premium-minimalista
event_tags:
- sao-joao
- carnaval-salvador
- festas-juninas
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
    supported: true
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
  - id: taboola_feed_thumbnail
    name: Taboola Feed Thumb
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: taboola_feed_square
    reason: 1:1 Taboola — paisagem litorânea precisa wide
  - id: taboola_midarticle
    reason: Conflita com native feel do artigo
  - id: gdn_leaderboard
    reason: 728x90 — elementos culturais (cordel, xilogravura) exigem espaço
  - id: gdn_mobile_banner
    reason: 320x50 — insuficiente
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — ornamentos de cordel ilegíveis
template_color_defaults:
  BG_PRIMARY: '#D18B4A'
  BG_PRIMARY_2: '#0E4A85'
  BADGE_BG: '#C1272D'
  BADGE_TEXT: '#FFFFFF'
  CTA_BG: '#F7B801'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, small illustrated
  sun in radiating rays style behind it, hard warm key light from top-left at 45 degrees
  (4500K warm), specular highlight on surface, drop shadow at 45 degrees angle 18px
  soft blur 35% opacity
---

# Regiao Nordeste / Salvador-Recife

Estático com geo-targeting para o Nordeste (BA, PE, CE, MA, PB, AL, SE, RN, PI). Ancora identidade cultural forte — xilogravura de cordel, azulejo de Salvador, cores de São João, referência a Olinda/Recife. Usar para reduzir CPA em segmentos nordestinos e ativar orgulho regional como gatilho.

## Psicologia

- **Orgulho regional intenso:** Nordeste tem identidade cultural das mais fortes do país; referências locais geram compartilhamento orgânico e reduzem CPA em 30-50%.
- **Contraste cultural:** campanhas nacionais genéricas são filtradas por "isso é pra gente do Sudeste" — identidade explícita remove esse filtro.

## Visual DNA

**Paleta (uso exato):**
- Fundo: ocre-caatinga (#D18B4A) ou azul-azulejo Salvador (#0E4A85)
- Acento: vermelho-cordel (#C1272D), amarelo-sol (#F7B801), verde-bandeira BA (#007C3B)
- Texto principal: branco (#FFFFFF) ou preto cordel (#1A1A1A)
- CTA: preto sólido com texto amarelo

**Tipografia:**
- Headline: sans-serif ultra-bold com toque de xilogravura — bordas levemente irregulares (Alfa Slab One, Ultra, Rye)
- Secundário: Montserrat Bold
- Body/CTA: Inter SemiBold

**Iluminação do produto:** key light 45° top-left, luz hard + warm color temperature (4500K) para remeter a sol do Nordeste. Specular polido. Drop shadow 45°, blur 18px, preto 35% opacidade. Produto levemente inclinado.

**Fundo:** textura de papel kraft/cordel ou padrão de azulejo geometrizado. Ornamentos ilustrados em cantos (sol, cacto, caravela, pássaro) inspirados em xilogravura nordestina. 12% noise.

**Saturação:** cores quentes saturadas, contraste tipo folheto de cordel.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Borda ornamental inspirada em xilogravura (linha superior e inferior)
2. Headline nomeando região/cidade em tipografia com toque de cordel (top 25%)
3. Produto hero centro-esquerda (35% largura), com mini-sol ilustrado atrás
4. Selo circular "NORDESTE" top-right em vermelho-cordel
5. Padrão de azulejo em faixa lateral direita
6. CTA retangular preto na base com texto amarelo
7. Microcopy com prova regional ("+ 1.800 clientes no NE")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-20%: borda ornamental + headline regional
- 20-55%: Produto hero centralizado com sol ilustrado atrás
- 55-75%: padrão de azulejo ou cordel em faixa, selo regional
- 75-88%: CTA full-width preto com texto amarelo
- 88-100%: prova regional

**16:9:** SUPORTADO. Paisagem litorânea Salvador/Recife ao fundo, produto à direita, headline à esquerda em caixa de cordel. Bom para Taboola BA/PE e masthead.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Northeastern-Brazil geo-targeted ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} focused on {CITY_NAME}.

COMPOSITION (horizontal layout):
- Background: warm ocher {BG_PRIMARY} kraft-paper texture with subtle 12% grain, top and bottom edges bordered by decorative woodcut-style line art (cordel woodcut aesthetic, small illustrated motifs: sun, cactus, caravel, bird)
- Top area (25% height): headline "{HEADLINE_REGIONAL}" in black ultra-bold slab-serif with slight irregular edges mimicking woodcut print (Alfa Slab One / Ultra style), solid flat black
- Center-left (35% width): {HERO_SCENE}
- Right side vertical strip (20% width): geometric Bahian azulejo tile pattern in {BG_PRIMARY_2} and white, decorative repeating motif
- Top-right corner: circular red badge {BADGE_BG} with {BADGE_TEXT} bold text "{REGION_BADGE}" (e.g. "NORDESTE" / "BA" / "PE") rotated -8 degrees
- Bottom center: solid black rectangular CTA button with {CTA_BG} bold text "{CTA_TEXT}"
- Bottom-left micro-text: "{LOCAL_PROOF}" in dark brown Inter SemiBold

STYLE:
- Brazilian Northeast cultural poster vibe — blends cordel woodcut, azulejo tile, São João colors
- Warm sunlit atmosphere, scroll-stopping, culturally proud
- All text solid flat colors with correct spelling mandatory
- Only hero product has photographic lighting — ornaments and patterns flat/illustrated
- Custom editorial style with cordel and azulejo references, no stock-photo feel
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Regional headline typography
3. Region badge
4. Azulejo pattern strip
5. CTA
6. Ornamental border (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-20%): ornamental woodcut border + headline "{HEADLINE_REGIONAL}"
- Middle-upper (20-55%): product hero centered, illustrated sun rays radiating behind
- Middle-lower (55-75%): narrow azulejo tile strip + region badge
- Lower (75-88%): full-width black CTA button with yellow text
- Bottom (88-100%): local proof micro-text

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (Taboola / Masthead)

```
Wide layout:
- Background: subtle coastal Salvador/Recife colonial architecture silhouette, warm sunset tones
- Left half: giant slab-serif headline "{HEADLINE_REGIONAL}" with cordel edges
- Right half: product hero + azulejo tile strip behind
- Bottom edge: thin yellow CTA bar

Aspect ratio: 16:9, 1200x628 pixels.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, premium supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"cultural-regional"` (cultural-regional/minimalist/playful) |
| `CITY_NAME` | sim | — | `"Salvador"` / `"Recife"` / `"Fortaleza"` |
| `REGION_BADGE` | sim | — | `"NORDESTE"` / `"BA"` / `"PE"` |
| `HEADLINE_REGIONAL` | sim | — | `"SALVADOR, PRA QUEM NÃO PARA"` |
| `LOCAL_PROOF` | sim | — | `"+ de 1.800 clientes no NE"` |
| `TONE` | sim | `"regional-orgulhoso"` | `"regional-orgulhoso"` / `"coloquial"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"QUERO O MEU"` | `"GARANTIR"` / `"COMPRAR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BG_COLOR_OVERRIDE` | não | `"#D18B4A"` | `"#0E4A85"` (azul-azulejo) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (orgulho regional):**
```
Salvador, pra quem não para.

+ 1.800 baianos já trocaram a creatina genérica pela Creatina Douravita 300g.
Pureza testada. Frete grátis em toda a Bahia acima de R$ 99.
```

**Primary Text — Variação B (identificação):**
```
Se você treina em Salvador com 32 graus e suor de verdade, precisa de uma creatina que aguente o tranco.

Creatina Douravita 300g, pureza laboratorial, pote de 90 dias.
```

**Primary Text — Variação C (coloquial):**
```
Arretada a oferta, visse?

Creatina Douravita 300g com frete grátis pra Recife, Salvador, Fortaleza e região. Só essa semana.
```

**Título do anúncio (headline):**
- A: `Creatina pra quem é do NE`
- B: `Salvador treina diferente`
- C: `Exclusivo Nordeste`

## Variações A/B do Formato

1. **V1 — Fundo Azul-Azulejo:** inverter paleta para fundo azul Salvador #0E4A85 com tipografia branca; usar padrão de azulejo em moldura completa. Tom mais sofisticado e "arquitetura colonial".
2. **V2 — São João:** substitui ocre por bandeirolas coloridas e fogueira, tipografia ganha letras de madeira de festa junina. Sazonal para junho.
3. **V3 — Litoral/Porto:** fundo com silhueta de jangada/porto de Galinhas/Farol da Barra; reduz ornamento de cordel. Mais fotográfico, menos ilustrado.

## Compliance (BR)

- **CDC Art. 37:** "exclusivo Nordeste" só se produto tiver mesmo preço + condição exclusiva; caso contrário, usar "especial para o NE".
- **Meta Ads:** referências culturais nordestinas são ok; evitar estereótipos (ex: caipira extrema, fala distorcida) que podem ser lidos como discriminatórios pela moderação.
- **Produto saúde (Douravita):** ANVISA — não vincular efeito a clima regional ("creatina que aguenta o sol do NE" é ok como copy motivacional, não como promessa de eficácia).

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F403-{produto-slug}-{regiao}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo da marca em alta fidelidade
- Selos regulatórios (ANVISA, ABNT)
- QR code
- URL/short link
- Seta/ícone de CTA (modelo distorce)
- Termos legais ("*promoção válida para CEPs 40000-66000")

## Erros Comuns

1. **Estereótipo cafona:** usar clichês (vaca amarela, mandioca, personagem caricato) em vez de elementos culturais genuínos (xilogravura, azulejo) vira alvo de crítica nas redes.
2. **Ornamentação opaca:** se padrão de cordel/azulejo compete com produto, hierarquia se perde. Manter ornamentos em 15-20% da área total.
3. **Headline forçado em "dialeto":** copy escrito em "sotaque fonético" ("caba véi", "mah oxe") soa falso quando vem de marca não-local. Preferir tom direto com 1 expressão regional no máximo.
