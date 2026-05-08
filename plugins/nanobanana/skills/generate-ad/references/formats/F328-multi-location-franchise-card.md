---
id: F328
template_version: 2.0
name: Multi-Location / Franchise Card
category: Local Services
subcategory: Presence & Reach
industry: multi
ad_type: static
audience_temp:
- cold
- warm
angles:
- alcance
- conveniencia
- credibilidade
- ubiquidade
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- brand-awareness
- local-lead-gen
- proximidade
- credibilidade-escala
avoid_for:
- dtc-puro-online
- premium-boutique-unica
event_tags:
- inauguracao
- expansao
- nova-unidade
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
    name: Taboola Feed Thumb
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_feed_square
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  - id: gdn_billboard
    name: GDN Billboard
    aspect: '16:9'
    pixels: 970x250
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 — mapa + pins não reduzem
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para mapa
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — pins do mapa borram
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  TEXT_PRIMARY: '#1A1A2E'
  TEXT_PRIMARY_2: '#C9A227'
  TEXT_MUTED: '#D1D5DB'
  TEXT_MUTED_2: '#9CA3AF'
  ACCENT: '#DC2626'
  TEXT_MUTED_3: '#6B7280'
  CTA_TEXT: '#FFFFFF'
---

# Multi-Location / Franchise Card

Anúncio estático que exibe mapa estilizado com pins das múltiplas unidades, número total de lojas e cobertura geográfica — usa escala + proximidade como sinais de solidez e conveniência. Ideal para redes, franquias e operações com ≥5 pontos físicos.

## Psicologia

- **Prova social por ubiquidade:** "tem em todo lugar" dispara heurística de credibilidade — rede com 40 unidades não é improvisada.
- **Conveniência geográfica:** prospect enxerga unidade perto da casa/trabalho — reduz fricção perceptual de "chegar até a marca".

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco off (#F8F9FA) ou azul institucional (#1E3A8A) — transmitem clareza de informação
- Mapa: linhas de ruas em cinza claro (#D1D5DB) com contorno de bairro/cidade em cinza médio (#9CA3AF)
- Pins: cor primária da marca ou vermelho localizador (#DC2626) — alta saturação para emergir
- Texto: navy #1A1A2E ou branco sobre fundo escuro
- Acento de número: amarelo (#FBBF24) ou dourado (#C9A227) para "40 UNIDADES"
- CTA: cor complementar de alto contraste

**Tipografia:**
- Número de unidades: Anton ou Impact ultra-bold
- Headline: Montserrat Black caixa alta
- Nome das cidades: Inter SemiBold
- Body: Inter Regular

**Iluminação:** mapa é ilustração flat — sem lighting fotográfico. Se houver foto de fachada como inset, luz soft diurna a 30° (ar leve, receptivo).

**Shadow:** pins com sombra suave 135°, blur 8px, 20% preto — fazem o pin "saltar" do mapa.

**Fundo:** mapa flat vetorial estilizado, não foto de satélite — limpo, legível a 200px thumbnail.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal):**
1. Top: headline grande com número de unidades destacado ("40 UNIDADES NO BRASIL")
2. Centro (60% altura): mapa estilizado do Brasil/região com pins vermelhos concentrados
3. Top-right ou Bottom-right: chip "NOVA UNIDADE" ou "EXPANSÃO 2025" se aplicável
4. Bottom: lista compacta de 4-6 cidades principais em grid + CTA
5. Microcopy: "Encontre a unidade mais perto de você"

**9:16 (vertical):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-25%): Headline + número de unidades
- 25-65%: Mapa alongado (estado/região em vertical) com pins
- 65-82%: Grid de 2 colunas com nomes de cidades
- 82-92%: CTA full-width
- 92-98%: Microcopy

**16:9 (wide — Taboola/YT Masthead):**
- Layout 3 colunas: [esquerda: headline + número] | [centro: mapa horizontal] | [direita: CTA + cidades compactas]
- Versão SUPORTADA — formato acomoda bem a horizontalidade do mapa
- Pixels: 1200x628 para Taboola, 970x250 para GDN Billboard (mapa bem estilizado)

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Multi-Location Franchise Card ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal map-centric layout):
- Background: {BG_PRIMARY} solid with 3% grain
- Top 20% area: headline "{HEADLINE}" in {TEXT_PRIMARY} Montserrat Black uppercase with massive unit count "{UNIT_COUNT}" in Anton ultra-bold {TEXT_PRIMARY_2} highlighted inline, centered
- Center (60% height): stylized flat-vector map of {GEO_REGION} with clean pale gray street lines {TEXT_MUTED} and darker gray region outlines {TEXT_MUTED_2}, scattered red location pins {ACCENT} each with tiny shadow at 135 degrees 8px blur 20% opacity, pin density clustering around "{MAJOR_CITIES}"
- Top-right corner: optional chip "{EXPANSION_TAG}" in {TEXT_PRIMARY_2} pill with navy text
- Bottom 20%: horizontal grid of 6 city name labels "{CITIES_LIST}" in Inter SemiBold navy small caps
- Bottom CTA: rectangular button in {TEXT_PRIMARY} with white bold text "{CTA_TEXT}"
- Below CTA: microcopy "{MICROCOPY}" in 10pt {TEXT_MUTED_3}

STYLE:
- Institutional clean commercial design, conveys operational scale and local reach
- Flat vector map, solid flat typography, no photographic elements unless inset fachada
- Correct spelling mandatory, unit count number ultra-crisp and prominent
- Scroll-stopping via the contrast of red pins against the pale map
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Unit count headline
2. Map with pins
3. Cities list
4. CTA
5. Expansion tag
6. Microcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Headline + unit count centered
- Middle (25-65%): Vertical map of region with pins, elongated aspect
- Middle-lower (65-82%): 2-column grid of city names
- Lower (82-92%): CTA button full-width
- Bottom (92-98%): Microcopy

Everything else (palette, flat vector aesthetic, typography) identical to base.
```

### Override 16:9 (Wide — Taboola/YT)

```
Replace COMPOSITION with 3-column layout:
- Left column (30%): Headline + massive unit count stacked
- Center column (50%): Horizontal stylized map with pins
- Right column (20%): CTA button + compact city list below

All styling (palette, vector map, pin rendering) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `UNIT_COUNT` | sim | — | `"40"` |
| `HEADLINE` | sim | — | `"40 UNIDADES EM 18 ESTADOS"` |
| `GEO_REGION` | sim | — | `"Brazil"` / `"São Paulo state"` / `"Northeast region"` |
| `MAJOR_CITIES` | sim | — | `"São Paulo, Rio de Janeiro, Belo Horizonte, Curitiba, Porto Alegre"` |
| `CITIES_LIST` | sim | — | `"SP | RJ | BH | CTBA | POA | REC"` |
| `PRODUCT_CATEGORY` | sim | — | `"retail-franchise"` / `"health-clinic"` / `"food-chain"` |
| `PRODUCT_STYLE` | sim | `"institutional"` | `"institutional"` / `"modern"` / `"bold"` |
| `EXPANSION_TAG` | não | — | `"+5 EM 2025"` / `"NOVA UNIDADE SP"` |
| `CTA_TEXT` | não | `"ENCONTRAR MAIS PERTO"` | `"VER UNIDADES"` |
| `MICROCOPY` | sim | — | `"Horários e endereços em douravita.com.br/lojas"` |
| `TONE` | sim | `"solid-institutional"` | `"solid-institutional"` / `"proud"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (escala):**
```
40 clínicas parceiras. 18 estados. Uma fórmula só.

A avaliação nutricional Douravita é assinada por nutricionistas credenciados em toda a rede. Mesmo protocolo, mesma pureza, em qualquer lugar do Brasil.

Encontre a unidade mais perto de você.
```

**Primary Text — Variação B (proximidade):**
```
Tem 10 minutos hoje? Tem provavelmente uma clínica Douravita perto.

40 pontos pelo Brasil, avaliação sem custo, suplementação desenhada pelo nutricionista.

Digita sua cidade e confere.
```

**Primary Text — Variação C (direta):**
```
40 clínicas. 18 estados.
Sua avaliação Douravita está a poucos minutos.

Encontre a mais perto aqui.
```

**Título do anúncio (headline):**
- A: `40 clínicas no Brasil inteiro`
- B: `Tem Douravita perto de você`
- C: `Onde a Douravita está`

## Variações A/B do Formato

1. **V1 — Expansão Animada:** mostra "pins crescendo" com chip "40 → 50 em 2025" — reforça trajetória e momentum.
2. **V2 — Fachada Featured:** insert de foto real de uma fachada de unidade no canto, mostrando "como é a experiência física". Gera confiança adicional.
3. **V3 — Regional Zoom:** zoom no estado do prospect (via dynamic ad) — "8 unidades no seu estado, 3 na sua cidade". Hiper-relevante via segmentação.

## Compliance (BR)

- **CDC Art. 30:** número de unidades na imagem deve corresponder à realidade operacional — se fechou unidade, atualizar o criativo.
- **Meta Ads:** mapas estilizados sem pretensão cartográfica real são ok — mas não usar logo/marca do Google Maps sem licença.
- **Marca registrada:** se é franquia, deve respeitar diretrizes da franqueadora no uso visual.

## Export Specs

- Formato: PNG (mapa vetorial preserva melhor) ou JPG 92%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F328-{marca-slug}-{num-unidades}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Pins vetorizados precisos (modelo gera pins inconsistentes)
- Logo Douravita
- QR code para localizador
- URL curta para "localizar unidade"
- Contador dinâmico de unidades (se ad dinâmico)
- Fotos reais de fachadas (se V2)

## Erros Comuns

1. **Mapa ilegível em thumbnail:** detalhamento excessivo de ruas deixa o mapa um borrão a 200px. Simplificar para contornos de estados + pins.
2. **Número inflado:** "100 unidades" quando real é 40 — assim que o prospect tentar achar a perto e falhar, vira reclamação. Precisão > marketing.
3. **Sem CTA localizador funcional:** se a imagem promete "ache a mais perto", o link tem que cair num localizador real. Landing genérica é UX quebrado.
