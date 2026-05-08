---
id: F402
template_version: 2.0
name: Regiao Sudeste / SP-RJ Focus
category: Brasil & LATAM
subcategory: Geo-Targeting Regional
industry: multi
ad_type: static
angles:
- geo-targeting
- identificacao-local
- relevancia-regional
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
- sp-rj-targeting
- performance-regional
- pertencimento
avoid_for:
- campanha-nacional-genérica
- audiencia-fora-sudeste
- premium-nacional
event_tags:
- aniversario-sp
- carnaval-rj
- festa-junina-mg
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
    reason: Formato 1:1 Taboola — skyline precisa wide
  - id: taboola_midarticle
    reason: CTA de produto quebra native feel
  - id: gdn_leaderboard
    reason: 728x90 — estreito demais para skyline + copy
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para elemento regional
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res — elemento regional (skyline) some
template_color_defaults:
  BG_PRIMARY: '#0B1F3A'
  BADGE_BG: '#E63946'
  BADGE_TEXT: '#FFFFFF'
  CTA_BG: '#FFD60A'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, standing on skyline
  silhouette base, hard key light from top-left at 45 degrees, specular highlight
  on surface, drop shadow at 45 degrees angle 18px soft blur 35% opacity
---

# Regiao Sudeste / SP-RJ Focus

Anúncio estático com geo-targeting explícito para o Sudeste (São Paulo, Rio de Janeiro, Minas Gerais, ES). Elemento visual de ancoragem regional — skyline, ponto turístico, ou referência cultural local — combinado com headline que nomeia a cidade/estado. Usar para reduzir CPA em campanhas segmentadas por geo Meta.

## Psicologia

- **Pertencimento local:** menção explícita da cidade ("SP isso é pra você") ativa córtex pré-frontal de reconhecimento pessoal — CTR sobe 25-40% vs versão genérica.
- **Relevância percebida:** referência visual regional (skyline, Pão de Açúcar, Avenida Paulista) reduz filtro mental de "esse anúncio não é pra mim".

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul-noite Sudeste (#0B1F3A) ou cinza urbano (#2A2E38)
- Acento cidade: SP = cinza/preto urbano (#666B75); RJ = azul-mar + dourado (#F5B800)
- Texto principal: branco (#FFFFFF)
- CTA: amarelo impacto (#FFD60A) com texto preto
- Selo de cidade: vermelho (#E63946)

**Tipografia:**
- Nome da cidade: sans-serif ultra-bold condensada (Anton, Impact) caixa alta — maior elemento textual
- Headline: Montserrat Bold
- Body/CTA: Inter SemiBold

**Iluminação do produto:** key light 45° top-left, hard light para bordas definidas, specular polido. Drop shadow 45°, blur 18px, preto 35% opacidade. Skyline ao fundo em silhueta escura com halo de luz urbana.

**Fundo:** foto/ilustração de skyline da cidade em silhueta baixo contraste (não compete com produto); 10% noise para textura. Luzes urbanas pontuais em amarelo/laranja.

**Saturação:** fundo desaturado, produto e tipografia saturados — isola hierarquia.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Skyline da cidade em silhueta ocupa terço inferior (rodapé 30%)
2. Produto hero à esquerda-centro sobre o skyline (40% largura)
3. Headline top-right nomeando cidade em 2 linhas (ex: "SP,\nTÁ NA HORA")
4. Selo circular "EXCLUSIVO [SIGLA_CIDADE]" top-left rotação -8°
5. CTA retangular amarelo na base
6. Microcopy de prova ("+ de 2.500 clientes em SP")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-20%: selo de cidade + headline nomeando cidade
- 20-55%: Produto hero centralizado
- 55-75%: skyline em silhueta atrás com halo de luz urbana
- 75-88%: CTA full-width amarelo
- 88-100%: prova local (contagem de clientes da cidade)

**16:9:** SUPORTADO (raro). Layout split: skyline panorâmico ocupa fundo inteiro, produto à direita, nome da cidade à esquerda em tipografia gigante. Recomendado para Taboola e YouTube Masthead.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a geo-targeted Southeast-Brazil ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} focused on {CITY_NAME}.

COMPOSITION (horizontal layout):
- Background: deep night-{BG_PRIMARY} with subtle 10% noise, lower third shows silhouette skyline of {CITY_LANDMARK} (Avenida Paulista buildings for São Paulo / Pão de Açúcar + Corcovado for Rio / Praça da Liberdade for BH), low contrast dark silhouette with small glowing urban lights in warm yellow
- Left-center (40% width): {HERO_SCENE}
- Top-left corner: circular red badge {BADGE_BG} with {BADGE_TEXT} bold text "EXCLUSIVO {CITY_ABBREV}" rotated -8 degrees
- Top-right: headline "{CITY_NAME}," on line one and "{HEADLINE_LINE_2}" on line two in white ultra-bold condensed uppercase sans-serif (Anton / Impact style), city name at maximum size, second line smaller
- Bottom center: {CTA_BG} rectangular CTA button with black bold text "{CTA_TEXT}"
- Bottom-left micro-text: "{LOCAL_PROOF}" (e.g. "+ de 2.500 clientes em São Paulo") in white Inter SemiBold

STYLE:
- Cinematic night-city feel, urban editorial, scroll-stopping
- City name must be the dominant typographic element
- All text solid flat colors with correct spelling mandatory
- Only hero product and skyline have photographic/atmospheric lighting — text and badge flat
- Custom photography style, editorial polish, no stock-photo feel
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. City name typography
3. Exclusive city badge
4. Skyline silhouette
5. CTA
6. Local proof micro-text

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-20%): city badge + headline naming city
- Middle-upper (20-55%): product hero centered and enlarged
- Middle-lower (55-75%): skyline silhouette behind product, warm urban glow
- Lower (75-88%): full-width yellow CTA button
- Bottom (88-100%): local proof micro-text

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (Taboola / Masthead)

```
Panoramic split:
- Full-background: cinematic skyline panorama of {CITY_LANDMARK}, night blue, atmospheric
- Left third: giant city name typography "{CITY_NAME}" in white ultra-bold
- Right third: product hero photorealistic, same lighting specs
- Bottom edge: thin CTA bar with yellow background and black text

Aspect ratio: 16:9, 1200x628 pixels.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, premium supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"urban-premium"` (urban-premium/clean/retro/playful) |
| `CITY_NAME` | sim | — | `"SP"` / `"RIO"` / `"BH"` |
| `CITY_ABBREV` | sim | — | `"SP"` / `"RJ"` / `"MG"` |
| `CITY_LANDMARK` | sim | — | `"Avenida Paulista skyline"` / `"Pão de Açúcar"` |
| `HEADLINE_LINE_2` | sim | — | `"TÁ NA HORA DE TREINAR"` |
| `LOCAL_PROOF` | sim | — | `"+ de 2.500 clientes em SP"` |
| `TONE` | sim | `"regional-direto"` | `"regional-direto"` / `"orgulhoso"` / `"coloquial"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"GARANTIR AGORA"` | `"QUERO O MEU"` / `"COMPRAR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BG_COLOR_OVERRIDE` | não | — | `"#2A2E38"` (cinza urbano) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (orgulho regional):**
```
SP, tá na hora de treinar de verdade.

+ de 2.500 paulistanos já trocaram a creatina cara da academia pela Creatina Douravita 300g.

Pureza testada. Frete grátis em SP capital acima de R$ 99.
```

**Primary Text — Variação B (identificação):**
```
Se você mora em São Paulo e treina na hora do almoço, essa é pra você.

Creatina Douravita 300g — pote de 90 dias, pureza laboratorial.
Entrega em 24h na capital.
```

**Primary Text — Variação C (local + oferta):**
```
Exclusivo pra quem mora em SP e região: condição especial essa semana.

Creatina Douravita 300g com frete grátis no CEP 01000-09999.
```

**Título do anúncio (headline):**
- A: `SP, Creatina pra valer`
- B: `Exclusivo São Paulo`
- C: `Quem é de SP, sabe`

## Variações A/B do Formato

1. **V1 — Rio:** substitui skyline por Pão de Açúcar + paleta azul-mar #1E5F8E + dourado #F5B800. Tom mais quente e praieiro, headline "RIO," com CTA "É NOSSO".
2. **V2 — BH/Minas:** substitui por Praça da Liberdade ou Serra do Curral + paleta ocre/verde-montanha. Tom mineiro ("Uai, BH"), CTA mais acolhedor.
3. **V3 — Split SP+RJ:** metade esquerda SP, metade direita RJ, mesmo produto, mesmo preço — ativa rivalidade regional como gancho de engajamento.

## Compliance (BR)

- **CDC Art. 37:** oferta "exclusiva [cidade]" precisa ser verdadeira — se produto vende em todo Brasil com mesmo preço, não use "exclusivo"; use "condição especial".
- **Meta Ads:** geo-targeting por cidade é suportado; combinar com headline que nomeia cidade para CTR melhor. Não use termos de discriminação regional ("só pra gente de SP, o resto não merece").
- **Produto saúde (Douravita):** ANVISA — suplementos não podem vincular efeito a clima/região. Manter headline no terreno de identidade, não de efeito fisiológico.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F402-{produto-slug}-{cidade}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo da marca em alta fidelidade
- Selos regulatórios (ANVISA, ABNT) se aplicável
- QR code
- URL/short link
- Seta/ícone de CTA (modelo distorce glifos)
- Termos legais ("*válido apenas para CEPs 01000-09999")

## Erros Comuns

1. **Skyline genérico:** usar silhueta que pode ser qualquer cidade anula o gancho regional. Incluir landmark reconhecível (Masp, Pão de Açúcar) mesmo estilizado.
2. **Cidade pequena demais:** nome da cidade precisa dominar a hierarquia tipográfica. Se está menor que o headline secundário, o gatilho de pertencimento não dispara.
3. **Prova local falsa:** "+ de X clientes em SP" sem dado real viola CDC e é reprovado por moderação Meta. Usar apenas números auditáveis.
