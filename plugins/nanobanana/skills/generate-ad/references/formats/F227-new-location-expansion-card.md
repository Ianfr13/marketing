---
id: F227
template_version: 2.0
name: New Location / Expansion Card
category: Food & Beverage
subcategory: Retail Expansion / Local Awareness
industry: food
ad_type: static
angles:
- novidade
- local-awareness
- expansao
- comunidade
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- brand-awareness
- local-awareness
- trafego-loja
- inauguracao
avoid_for:
- e-commerce-only
- b2b-enterprise
- bofu-urgente-nacional
event_tags:
- grand-opening
- expansion
- anniversary
- relocation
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
  - id: taboola_feed_thumbnail
    name: Taboola Feed
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_midarticle
    name: Taboola Mid-article
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: yt_masthead
    reason: Anúncio local geotargeted não escala para masthead nacional
  - id: gdn_leaderboard
    reason: 728x90 — endereço + fachada ilegíveis
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — fachada da loja pixelada
template_color_defaults:
  BG_PRIMARY: '#F5F0E8'
  TEXT_PRIMARY: '#E63946'
  TEXT_PRIMARY_2: '#1A1A2E'
  ACCENT: '#C9A961'
  ACCENT_2: '#E63946'
  CTA_BG: '#0A0A0A'
  CTA_TEXT: '#FFFFFF'
---

# New Location / Expansion Card

Anúncio estático anunciando abertura de nova unidade física com foto da fachada, endereço destacado, data de inauguração e mapa/pin visual. Usar para geotargeting em raio 3-10km da nova loja, captura de buzz local no mês anterior à abertura e reforço de recall nas primeiras 2 semanas pós-inauguração.

## Psicologia

- **Gatilho de proximidade:** "ABRIU NO SEU BAIRRO" + endereço concreto ativa senso de pertencimento + curiosidade local ("já passei por lá").
- **Data como compromisso:** data de inauguração visível cria agenda mental — visitantes planejam ir, não apenas "vão ver quando passar".

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white quente (#F5F0E8) OU cor da marca se forte identidade visual
- Foto da fachada: cores naturais, preferencialmente golden hour
- Faixa "NOVO" diagonal: vermelho vibrante (#E63946) com texto branco
- Endereço: preto carvão (#1A1A2E)
- Data de abertura: dourado (#C9A961) ou verde accent (#10B981)
- Pin de mapa: vermelho (#E63946) ou cor da marca
- CTA: preto sólido com texto branco

**Tipografia:**
- Headline "ABRIMOS EM [BAIRRO]": Poppins SemiBold, 42pt
- Endereço: Playfair Display Regular, 32pt
- Data de inauguração: Anton condensed, 80pt
- Subtítulo/horário: Inter Medium, 20pt
- Badge "NOVO": Montserrat Black uppercase, 28pt

**Iluminação da fachada:** golden hour natural, key light lateral 45° quente 3800K. Sombras acolhedoras, vidraças refletindo luz amarela. Se foto noturna, usar luzes internas acesas (efeito "aconchegante/convidativo"). Contact ground shadow natural.

**Fundo:** foto da fachada ocupa 50-60% OU fundo sólido off-white com foto emoldurada. Mapa stilizado minimalista com pin no rodapé (não satélite realista).

**Saturação:** fachada natural; faixa "NOVO" saturada máximo para chamar atenção; mapa dessaturado para não competir.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top-right: faixa diagonal vermelha "NOVO" 25° rotação
2. Centro-topo (15%): Headline "ABRIMOS EM PINHEIROS"
3. Centro (45%): foto da fachada emoldurada com margem off-white (efeito polaroid leve)
4. Direita-meio: data de inauguração gigante em Anton condensed + "DIA DD/MM"
5. Esquerda-inferior: endereço completo em Playfair + horário de funcionamento
6. Base (15%): mapa estilizado minimalista da região com pin vermelho
7. Rodapé: CTA preto full-width "VEM CONHECER"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: Faixa vermelha "NOVO" diagonal + headline
- 10-50%: Foto da fachada centralizada
- 50-65%: Data de inauguração gigante centralizada
- 65-80%: Endereço + horário
- 80-90%: Mapa + pin
- 90-95%: CTA

**16:9 (SUPORTADO — taboola_feed_thumbnail, taboola_midarticle):**
- Layout horizontal: fachada à esquerda (55%), painel direito (40%) com headline + data + endereço + mapa + CTA empilhados

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a welcoming New Location / Expansion Card ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (storefront reveal layout):
- Background: {BG_PRIMARY} with subtle paper texture, no banding
- Top-right corner: diagonal {TEXT_PRIMARY} banner rotated 25 degrees with white bold uppercase text "{NEW_BADGE}" in Montserrat Black
- Top-center (10-22%): headline "{HEADLINE}" in Poppins SemiBold, dark charcoal {TEXT_PRIMARY_2}, max 2 lines
- Center (22-62%): photorealistic storefront photograph of {STOREFRONT_VISUAL}, captured in golden hour with warm 3800K natural side light, inviting atmosphere, framed with 30px off-white border (polaroid effect), soft natural ground shadow beneath the frame
- Right side (62-78% vertical band): massive opening date "{OPENING_DATE}" in Anton condensed, aged {ACCENT} or brand accent, prefix text "ABERTURA" in smaller caps
- Left side (62-78%): address "{STORE_ADDRESS}" in Playfair Display serif regular dark charcoal, hours "{STORE_HOURS}" in Inter Medium beneath
- Bottom area (78-92%): stylized minimalist map of the neighborhood with clean vector streets in light gray, large {ACCENT_2} pin marking the new location, smaller brand logo pin at center
- Bottom strip (92-98%): full-width rectangular CTA button in {CTA_BG} with white bold text "{CTA_TEXT}"

STYLE:
- Warm, neighborhood-welcoming aesthetic — a invitation, not a hard-sell
- Storefront photo should feel real, inhabited, slightly imperfect
- All text elements use solid flat colors with correct spelling mandatory
- Map is STYLIZED vector (not satellite realism), supports the pin
- Scroll-stopping via the date and the "NOVO" diagonal banner
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Storefront photograph
2. Opening date
3. Address
4. NEW badge diagonal
5. Headline
6. Map with pin
7. CTA button

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (8-15%): Diagonal red "{NEW_BADGE}" banner + headline "{HEADLINE}"
- Upper-middle (15-52%): Storefront photograph centered with polaroid frame
- Middle (52-68%): Opening date "{OPENING_DATE}" massive centered with "ABERTURA" prefix
- Lower-middle (68-82%): Address + hours stacked centered
- Lower (82-90%): Stylized map with pin
- Bottom (90-95%): CTA full-width black button

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (Taboola)

```
Replace COMPOSITION with horizontal two-panel layout:
- Left panel (55% width): Storefront photograph at full height with polaroid frame
- Right panel (40% width): Headline at top, opening date in Anton condensed middle, address + hours, stylized map with pin, CTA link at bottom — all stacked left-aligned
- Red "NEW" diagonal banner overlaps top-left corner spanning both panels

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita Café Saudável"` |
| `HEADLINE` | sim | — | `"ABRIMOS EM PINHEIROS"` |
| `STOREFRONT_VISUAL` | sim | — | `"glass-front café with wooden sign reading DOURAVITA, plants in window, warm amber interior lighting visible, sidewalk in foreground"` |
| `PRODUCT_CATEGORY` | sim | — | `"retail"` (food/retail/services) |
| `PRODUCT_STYLE` | sim | `"welcoming"` | `"welcoming"` / `"premium"` / `"modern"` |
| `NEW_BADGE` | sim | `"NOVO"` | `"NEW!"` / `"INAUGURAÇÃO"` |
| `OPENING_DATE` | sim | — | `"15 DE MAIO"` |
| `STORE_ADDRESS` | sim | — | `"Rua dos Pinheiros, 1200 · Pinheiros · SP"` |
| `STORE_HOURS` | sim | — | `"Seg a Sáb · 8h às 20h"` |
| `TONE` | sim | `"welcoming"` | `"welcoming"` / `"premium"` / `"celebratory"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | não | `"VEM CONHECER"` | `"COMO CHEGAR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BRAND_COLOR_OVERRIDE` | não | `"#E63946"` | `"#10B981"` (troca accent de pin) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (anúncio local):**
```
Pinheiros, a Douravita chegou. 🎉

Dia 22 de maio a gente abre as portas na Rua dos Pinheiros, 1200. Creatina, shakes pós-treino, suplementos funcionais e um cafezinho pra conversar.

Nos 3 primeiros dias: 20% OFF em toda linha de creatina.
```

**Primary Text — Variação B (convite):**
```
A gente abriu uma loja perto de você.

Douravita Pinheiros · Rua dos Pinheiros, 1200. A partir de 22/05.

Passa pra um shake pós-treino e leva o pote pra casa.
```

**Primary Text — Variação C (lista):**
```
Nova loja Douravita · Pinheiros SP

📍 Rua dos Pinheiros, 1200
📅 Abertura 22 de maio
⏰ Seg-Sáb, 9h às 21h
🎁 20% OFF nos 3 primeiros dias

Te esperamos.
```

**Título do anúncio (headline):**
- A: `Nova loja Douravita em Pinheiros`
- B: `Abertura 22/05 · Pinheiros`
- C: `Chegou no seu bairro`

## Variações A/B do Formato

1. **V1 — Fundo Preto Premium:** troca off-white por #0A0A0A + dourado + foto noturna da fachada. Visual "inauguração sofisticada".
2. **V2 — Sem Foto da Fachada (só mapa):** se fachada ainda não está pronta para foto, usar mapa grande estilizado ocupando centro + ilustração de porta aberta.
3. **V3 — Múltiplas Unidades:** grid de 3 fachadas (unidades existentes + nova) com pin na nova. Reforça percepção de rede/expansão consolidada.

## Compliance (BR)

- **CDC + Art. 37:** endereço deve ser real e completo. Se abertura é atrasada, atualizar criativo — data em ad expirada é reprovada pelo Meta.
- **Meta Ads:** geotargeting local em raio 5-10km da loja maximiza CPM. Ad sem geotarget em horário nacional queima orçamento.
- **Ofertas de inauguração:** "20% OFF" precisa ter prazo, regras e estoque declarados em texto secundário.

## Export Specs

- Formato: JPG 90% (foto de fachada comprime bem) ou PNG se tipografia densa
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F227-{bairro-slug}-{data}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo oficial do bairro/cidade (se parceria)
- Logo da marca em miniatura (rodapé)
- QR code para rota no Google Maps
- URL / short link
- Asterisco + disclaimer "*20% OFF válido 22-24/05, consulte regras"
- Selo "INAUGURAÇÃO" oficial se aplicável

## Erros Comuns

1. **Foto de fachada genérica/stock:** público local reconhece se é foto real da esquina. Stock "store front" mata a credibilidade da abertura.
2. **Data distante demais (mais de 30 dias):** interesse evapora. Rodar ad só nos 21 dias anteriores + 14 pós-abertura.
3. **Mapa satélite complexo:** Google Maps real no criativo é ilegível em thumbnail. Usar ilustração vetorial minimalista com pin dominante.
