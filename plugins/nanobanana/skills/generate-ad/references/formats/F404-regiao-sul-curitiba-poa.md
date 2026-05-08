---
id: F404
template_version: 2.0
name: Regiao Sul / Curitiba-POA
category: Brasil & LATAM
subcategory: Geo-Targeting Regional
industry: multi
ad_type: static
angles:
- geo-targeting
- pertencimento-local
- sobriedade-visual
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
- sul-targeting
- performance-regional
- publico-exigente
avoid_for:
- campanha-nacional-genérica
- audiencia-fora-sul
- tom-coloquial-exagerado
event_tags:
- inverno-sul
- festa-da-uva
- semana-farroupilha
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
    reason: 1:1 Taboola — paisagem de serra pede wide
  - id: taboola_midarticle
    reason: Conflita com native
  - id: gdn_leaderboard
    reason: 728x90 — elementos de pinhão/serra ilegíveis
  - id: gdn_mobile_banner
    reason: 320x50 — insuficiente
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res
template_color_defaults:
  BG_PRIMARY: '#1F3B2E'
  TEXT_PRIMARY: '#F4F4F0'
  BADGE_BG: '#A02C2C'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, soft cool key light
  from top-left at 45 degrees (6500K cool), subtle specular highlight, drop shadow
  at 45 degrees angle 24px soft blur 30% opacity, product upright with minimal tilt
---

# Regiao Sul / Curitiba-POA

Estático com geo-targeting para o Sul (PR, SC, RS) — Curitiba, Porto Alegre, Florianópolis e interior. Estética mais sóbria e tipográfica, paleta fria (pinheiro, névoa, granito), referência sutil a arquitetura europeia do Sul e tradição gaúcha. Audiência sulista valoriza clareza, dados e sobriedade.

## Psicologia

- **Pertencimento regional exigente:** público do Sul responde mal a apelo emocional excessivo — prefere dado e clareza; geo-identificação reduz filtro de "isso é pra Sudeste/NE".
- **Sobriedade como sinal de confiança:** paleta fria + tipografia grotesque sinaliza "marca séria", alinhada ao DNA cultural do Sul; aumenta conversão em ticket médio.

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde-pinheiro profundo (#1F3B2E) ou cinza-granito (#3A3F44)
- Acento: vermelho-pinhão (#A02C2C) ou laranja-chimarrão (#D4751A)
- Texto principal: branco quebrado (#F4F4F0) ou creme (#E8DFC8)
- CTA: creme sobre preto ou laranja-chimarrão

**Tipografia:**
- Headline: sans-serif grotesque moderna e sóbria (Inter Bold, Archivo Black, Söhne)
- Secundário: Inter Regular
- Body/CTA: Inter SemiBold
- (evitar fontes decorativas — Sul não responde a slab-ornamental)

**Iluminação do produto:** key light 45° top-left, luz soft em vez de hard (névoa), specular sutil. Color temperature fria (6500K). Drop shadow 45°, blur 24px, preto 30% opacidade. Produto reto, sem inclinação exagerada.

**Fundo:** cor chapada profunda, opcional leve textura de névoa no rodapé (3-5% gradiente branco) ou silhueta discreta de pinheiros araucária / arquitetura de Curitiba / paredes de pedra POA. 8% noise sutil.

**Saturação:** média-baixa, tom editorial sóbrio.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Topo com headline nomeando região em grotesque bold (20%)
2. Produto hero centro-esquerda (35% largura), iluminação fria
3. Silhueta discreta de araucária/skyline Curitiba no terço inferior
4. Selo retangular (não circular) "SUL" ou "PR/SC/RS" top-right em vermelho-pinhão
5. Linha horizontal fina dividindo seções (nota editorial)
6. CTA retangular preto ou laranja-chimarrão na base
7. Microcopy com dado regional ("+ 2.100 clientes em POA/CWB")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-20%: headline regional
- 20-55%: Produto hero centralizado, névoa sutil no fundo
- 55-75%: silhueta araucária + selo regional + linha horizontal
- 75-88%: CTA full-width
- 88-100%: prova regional + microtexto

**16:9:** SUPORTADO. Layout horizontal com silhueta panorâmica da Serra Gaúcha ou Curitiba ao fundo, produto à direita, headline sóbrio à esquerda. Recomendado para Taboola SC/PR/RS.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Southern-Brazil geo-targeted ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} focused on {CITY_NAME}.

COMPOSITION (horizontal layout):
- Background: deep pine-{BG_PRIMARY} flat color with subtle 8% noise, lower third has faint silhouette of araucaria pine trees or {CITY_LANDMARK}, very low contrast dark silhouette, light cool morning mist gradient at horizon line
- Top (20% height): headline "{HEADLINE_REGIONAL}" in broken-{TEXT_PRIMARY} grotesque sans-serif bold (Archivo Black / Söhne style), solid flat, sober editorial weight, no decoration
- Center-left (35% width): {HERO_SCENE}
- Top-right corner: rectangular (not circular) red-pinhão badge {BADGE_BG} with cream bold text "{REGION_BADGE}" (e.g. "SUL" / "RS" / "PR")
- Mid-frame horizontal: thin 2px cream line dividing headline from product area (editorial note style)
- Bottom center: solid {CTA_BG} rectangular CTA button with cream bold text "{CTA_TEXT}"
- Bottom micro-text: "{LOCAL_PROOF}" (e.g. "+ 2.100 clientes em Porto Alegre e Curitiba") in cream Inter SemiBold

STYLE:
- Sober Southern-Brazil editorial vibe — clean, cool, data-forward
- No decorative type, no ornament — grotesque typography only
- Cool color temperature, misty atmosphere, northern-European hint
- All text solid flat colors with correct spelling mandatory
- Only hero product has photographic lighting — ornaments/landmarks are flat silhouette
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Regional headline
3. Region badge rectangle
4. Araucaria/city silhouette
5. Editorial divider line
6. CTA
7. Local proof

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-20%): regional headline "{HEADLINE_REGIONAL}"
- Middle-upper (20-55%): product hero centered with cool soft lighting
- Middle-lower (55-75%): faint araucaria silhouette + region badge + editorial divider
- Lower (75-88%): full-width CTA button black with cream text
- Bottom (88-100%): local proof micro-text

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (Taboola / Masthead)

```
Wide layout:
- Background: panoramic Serra Gaúcha silhouette or Curitiba Opera de Arame silhouette, cool misty morning
- Left half: sober grotesque headline "{HEADLINE_REGIONAL}"
- Right half: product hero + rectangular region badge
- Bottom edge: thin CTA bar

Aspect ratio: 16:9, 1200x628 pixels.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, premium supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"sober-editorial"` (sober-editorial/premium/minimalist) |
| `CITY_NAME` | sim | — | `"Curitiba"` / `"Porto Alegre"` / `"Florianópolis"` |
| `CITY_LANDMARK` | sim | — | `"araucaria pines"` / `"Opera de Arame silhouette"` |
| `REGION_BADGE` | sim | — | `"SUL"` / `"RS"` / `"PR"` / `"SC"` |
| `HEADLINE_REGIONAL` | sim | — | `"POA, PEDE DADO, NÃO PEDE PROMESSA"` |
| `LOCAL_PROOF` | sim | — | `"+ de 2.100 clientes em POA e CWB"` |
| `TONE` | sim | `"sobrio-direto"` | `"sobrio-direto"` / `"tecnico"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"VER DETALHES"` | `"GARANTIR"` / `"COMPRAR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BG_COLOR_OVERRIDE` | não | `"#1F3B2E"` | `"#3A3F44"` (cinza-granito) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (dado-direto):**
```
Porto Alegre pede dado, não promessa.

Creatina Douravita 300g — 99,9% de pureza laboratorial (laudo ISO 17025 disponível).
+ 2.100 clientes no RS e PR já confirmaram.
```

**Primary Text — Variação B (identificação sóbria):**
```
Treino sério no frio do Sul exige creatina que não dependa da estação.

Creatina Douravita 300g, pote de 90 dias, laudo técnico incluso.
Frete grátis para CEPs do RS, SC e PR acima de R$ 99.
```

**Primary Text — Variação C (tradição):**
```
Gaúcho não gosta de conversa mole. Então vamos ao ponto:

Creatina 300g por R$ 89, pureza testada, entrega em 48h para POA.
```

**Título do anúncio (headline):**
- A: `Creatina com laudo`
- B: `Dado, não promessa`
- C: `Exclusivo Sul`

## Variações A/B do Formato

1. **V1 — Fundo Granito:** troca verde-pinheiro por cinza-granito #3A3F44 com acento laranja-chimarrão. Mais urbano, puxa para POA capital em vez de serra.
2. **V2 — Tradição Gaúcha:** adiciona elemento sutil de cuia/bomba de chimarrão em silhueta no rodapé + tipografia ganha leve toque slab. Sazonal para Semana Farroupilha (setembro).
3. **V3 — Europeu-Curitiba:** remove araucária, adiciona silhueta de Jardim Botânico/arquitetura curitibana, paleta ganha tom mais "norte-europeu" (creme + verde-musgo).

## Compliance (BR)

- **CDC Art. 37:** "exclusivo Sul" precisa ser verdadeiro; "especial para o Sul" é mais seguro juridicamente se oferta roda nacional.
- **Meta Ads:** público sulista responde mal a urgência falsa e exclamações; prefira copy declarativo. Evitar headlines em caps-lock integral.
- **Produto saúde (Douravita):** ANVISA — laudo técnico (99,9% pureza) pode ser mencionado se existe documento; nunca inventar número.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F404-{produto-slug}-{regiao}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo da marca em alta fidelidade
- Selos regulatórios (ANVISA, ABNT, ISO)
- QR code
- URL/short link
- Seta/ícone de CTA
- Termos legais ("*válido para CEPs 80000-99999")

## Erros Comuns

1. **Caricatura gaúcha:** clichês (bombachas, pilcha exagerada, sotaque fonético escrito) são lidos como ridicularização. Usar referências discretas (cuia, araucária, arquitetura) sem caricatura.
2. **Paleta quente demais:** fundo laranja/amarelo no Sul sinaliza "marca nacional sem adaptação" — perde relevância. Manter tom frio.
3. **Copy emocional exagerado:** "CORRE!!!!" ou excesso de emoji reduz confiança no público sulista. Preferir declarativo com 1 dado.
