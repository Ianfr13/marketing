---
id: F157
template_version: 2.0
name: Integration Ecosystem Card
category: SaaS & B2B
subcategory: Integracoes & Compatibilidade
industry: multi
ad_type: static
angles:
- compatibilidade
- ecosystem
- integracoes
- logos
- redes
funnel_stages:
- mofu
- bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: false
generation_steps: 1
best_for:
- saas
- b2b
- decisao-tecnica
- expansao-enterprise
avoid_for:
- b2c-commodity
- impulso-consumo
- cold-audience-broad
event_tags:
- product-launch
- integration-launch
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
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  - id: gdn_billboard
    name: GDN Billboard
    aspect: '16:9'
    pixels: 970x250
  - id: taboola_feed_square
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: ig_reels_cover
    reason: Grid tecnico nao combina com linguagem de Reels
  - id: gdn_leaderboard
    reason: 728x90 — impossivel exibir multiplos logos legiveis
  - id: gdn_mobile_banner
    reason: 320x50 — impossivel
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — logos de integracao viram borrao
  - id: taboola_midarticle
    reason: Native — logos terceiros violates editorial
template_color_defaults:
  BG_PRIMARY: '#0F172A'
  BG_SECONDARY: '#1E293B'
  BG_PRIMARY_2: '#3B82F6'
  BG_SECONDARY_2: '#8B5CF6'
  TEXT_MUTED: '#CBD5E1'
  CTA_BG: '#2563EB'
  CTA_TEXT: '#FFFFFF'
---

# Integration Ecosystem Card

Anuncio estatico que mostra o produto central cercado por logos de ferramentas, plataformas ou parceiros com quem ele integra — uma constelacao de compatibilidade. Usar para SaaS B2B onde compatibilidade com stack existente e fator decisivo de compra.

## Psicologia

- **Validacao por associacao:** estar lado a lado com marcas conhecidas (Google, Notion, Slack) transfere credibilidade — "se funciona com essas, e confiavel".
- **Reducao de friccao tecnica:** ver que a ferramenta se integra ao que o usuario ja usa elimina a duvida "e se quebrar meu fluxo?" — barreira #1 em decisao de SaaS.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente sofisticado (#0F172A → #1E293B) ou branco clean (#FFFFFF)
- Logo central da marca: em cor original, maior, dentro de circulo/caixa destacada
- Logos de integracao: em cores originais ou desaturados para nao competir (dependendo do fundo)
- Linhas conectoras: gradiente sutil (#3B82F6 → #8B5CF6) com particulas de glow
- Headings: branco (#FFFFFF) se fundo escuro, preto (#1F2937) se fundo claro
- CTA: azul royal (#2563EB) ou gradiente

**Tipografia:**
- Headline: Montserrat Bold 36pt caixa alta
- Numero de integracoes: Montserrat Black 64pt (elemento destacado)
- Labels: Inter Medium 16pt
- CTA: Montserrat Bold 22pt

**Iluminacao:** logos flat sem sombra forte. Efeito glow sutil no logo central (soft box shadow angulo 0°, blur 30px, cor azul royal 20% opacidade). Linhas conectoras com glow.

**Fundo:** gradiente ou cor solida com 5% noise. Efeito de grid sutil (linhas diagonais 10% opacidade) opcional para remeter a "rede".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline topo (max 7 palavras): "{HEADLINE_INTEGRATIONS}"
2. Layout radial central:
   - Logo principal da marca no centro absoluto (em circulo destacado 180px)
   - 6-10 logos de integracoes dispostos em circulo ao redor (6 para cantos, 10 para layout mais denso)
   - Linhas conectoras do logo central para cada integracao
   - Pontos de luz/particulas ao longo das linhas
3. Metrica "{INTEGRATION_COUNT}+ INTEGRACOES" em destaque lateral ou rodape
4. Subcopy: "{SUB_COPY}" (max 12 palavras)
5. CTA retangular base: "{CTA_TEXT}"

**9:16 (vertical — ig_stories, fb_stories):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: Headline
- 10-75%: Layout radial centralizado, logo central maior, integracoes em circulo mais espalhado verticalmente
- 75-85%: Metrica de integracoes + subcopy
- 85-100%: CTA full-width

**16:9 (wide — yt_masthead, gdn_billboard): SUPORTADO**
- Logo central a esquerda (30% largura) com 4-6 logos a direita em grid 2x3
- Linhas conectoras horizontais
- Headline + CTA na parte superior/inferior compacta
- Unica variante onde 16:9 funciona pois logos horizontais comportam grid

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a sophisticated Integration Ecosystem Card ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}, showcasing connectivity with {INTEGRATION_COUNT} partner platforms.

COMPOSITION (radial constellation):
- Background: deep gradient from midnight {BG_PRIMARY} to slate {BG_SECONDARY} with subtle diagonal grid lines at 10% opacity and 5% noise, creating a network/space aesthetic
- Top 10%: Headline "{HEADLINE_INTEGRATIONS}" centered in Montserrat Bold uppercase white, max 7 words
- Central 75% area: radial constellation layout
- Center: brand logo "{BRAND_NAME}" inside a rounded highlighted container (180px equivalent diameter), soft blue glow box-shadow, premium lift
- Surrounding center in a circular or orbital pattern: 6 to 10 integration partner logo slots (use generic logo placeholders if brands not specified), each in its own small rounded white card container at equal distances from center, representing partner platforms "{INTEGRATION_LOGOS_LIST}"
- Connecting lines: elegant thin gradient strokes from {BG_PRIMARY_2} to {BG_SECONDARY_2} running from the central brand to each integration card, with small glowing particles along each line suggesting data flow
- Bottom right or centered below: large metric "{INTEGRATION_COUNT}+" in Montserrat Black 64pt white with "INTEGRACOES" label in Inter Medium 16pt letterspaced below
- Subcopy below metric: "{SUB_COPY}" in Inter Regular 18pt {TEXT_MUTED}, max 12 words
- Bottom 8%: royal {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}"

STYLE:
- Premium SaaS aesthetic, network/ecosystem visualization
- Space/constellation feel without being sci-fi cliche
- Flat UI logos in their own small containers, no photographic elements
- All text with correct spelling mandatory, logos readable but not overly dominant
- Premium B2B sophistication, mobile-first legibility
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Central brand logo with glow
2. Top 4 most prominent integration logos
3. Integration count metric
4. Headline
5. CTA
6. Remaining integration logos
7. Subcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical expanded constellation:
- Safe zones: avoid top 250px and bottom 250px
- Top 10%: Headline centered, white Montserrat Bold
- 10-75%: central brand logo with glow at absolute center, integration logos arranged in vertical oval orbit around it with more spacing for mobile legibility
- 75-85%: integration count metric and subcopy centered
- 85-100%: full-width CTA

Everything else (style, palette, gradient connections, typography rules) identical to base.
```

### Override 16:9 (YouTube Masthead / GDN Billboard)

```
Replace COMPOSITION with horizontal linear layout:
- Left 30% width: large central brand logo in highlighted container with glow
- Center 10%: multiple horizontal gradient connecting lines flowing left to right
- Right 50% width: 4 to 6 integration logos arranged in a 2x3 or 3x2 grid with equal spacing
- Top-right or top-left: compact headline + small CTA button
- Bottom: integration count metric subtle

Adjust typography scale down proportionally. Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"DOURAVITA LABS"` |
| `HEADLINE_INTEGRATIONS` | sim | — | `"CONECTA COM O QUE VOCE JA USA"` |
| `INTEGRATION_COUNT` | sim | — | `"30"` |
| `INTEGRATION_LOGOS_LIST` | sim | — | `"Google Fit, Apple Health, Strava, MyFitnessPal, Garmin, Whoop"` |
| `SUB_COPY` | sim | — | `"Sincroniza treino, dieta e suplementacao em um so lugar."` |
| `CTA_TEXT` | sim | `"VER TODAS"` | `"CONECTAR AGORA"` / `"EXPLORAR INTEGRACOES"` |
| `TONE` | sim | `"premium-tech"` | `"premium-tech"` / `"clean-minimal"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | — | `"saas"` / `"health-tech"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (tecnica):**
```
Treino sincroniza do Strava. Dieta puxa do MyFitnessPal. Sono do Oura. Suplementacao da Douravita.

Tudo em um painel so, em tempo real. Sem planilha, sem exportar dados, sem quebrar cabeca.

30+ integracoes ativas.
```

**Primary Text — Variação B (beneficio):**
```
A melhor creatina do mundo nao faz nada sozinha. Ela entra num sistema: treino, alimentacao, sono, recuperacao.

Por isso conectamos Douravita Labs com as 30 ferramentas que voce ja usa — Apple Health, Strava, Oura, Garmin e mais.

Um painel, um plano.
```

**Primary Text — Variação C (direta):**
```
30+ ferramentas que falam com a Douravita Labs.

Apple Health, Google Fit, Strava, Whoop, Oura, MyFitnessPal...

Um painel so pra tudo. Explora ai.
```

**Título do anuncio (headline):**
- A: `30+ integracoes nativas`
- B: `Conecta com o que voce usa`
- C: `Sua stack, unificada`

## Variações A/B do Formato

1. **V1 — Fundo Claro Minimalista:** trocar gradiente escuro por branco puro, logos em suas cores originais, linhas conectoras em cinza claro. Mais clean, funciona em categorias design-aware.
2. **V2 — Logos em Destaque:** reduzir quantidade de logos de 10 para 5 e aumentar tamanho. Melhor para reconhecimento de marcas premium especificas.
3. **V3 — Tres Categorias:** agrupar integracoes em 3 clusters (treino, saude, rotina). Organizacao visual mais clara, funciona bem com audiencia tecnica.

## Compliance (BR)

- **Direito de imagem de marca:** uso de logos de terceiros requer compatibilidade com guidelines de cada marca (Google, Apple tem regras estritas). Antes de publicar, validar cada logo tem aprovacao de uso comercial ou esta em um programa de partners oficial.
- **Meta Ads:** aprovado. Evitar sugerir "endosso oficial" quando nao ha parceria formal ("recomendado pelo Google" e bloqueado se nao for verdade).
- **Produto saude (Douravita):** integracao com apps de saude nao pode sugerir diagnostico medico. Limitar a sincronia de dados e recomendacao de suplementacao, nao tratamento.

## Export Specs

- Formato: PNG (preferido, logos nitidos) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso max: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F157-{brand-slug}-ecosystem-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo nao deve tentar gerar estes elementos — adicionar em overlay via Figma:
- Logos reais de parceiros (vetorizados das fontes oficiais) — modelo gera logos distorcidos
- Logo da marca principal em alta resolucao
- Seta/icone do botao CTA
- Disclaimer "*algumas integracoes disponiveis em tiers premium"
- URL / short link
- QR code

## Erros Comuns

1. **Logos gerados pelo modelo:** Nano Banana distorce logos de marcas conhecidas em >70% dos casos. Sempre substituir logos por vetores oficiais em pos-processamento, nao gerar.
2. **Muitos logos no frame:** 15+ logos ficam ilegiveis no mobile. Limitar a 6-10 principais, destacar os mais reconhecidos.
3. **Logo central apagado:** se a marca propria nao esta claramente dominante, a mensagem vira "somos so mais um no ecossistema". Logo central precisa ser visivelmente maior e destacado.
