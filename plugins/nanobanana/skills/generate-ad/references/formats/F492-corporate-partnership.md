---
id: F492
template_version: 2.0
name: Corporate Partnership
category: Nonprofit & Causes
subcategory: B2B Partnership & Sponsorship
industry: multi
ad_type: static
angles:
- authority
- credibility
- b2b
- partnership
- social-proof
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- b2b-outreach
- brand-credibility
- partnership-acquisition
avoid_for:
- cold-audience
- flash-sale
- impulse-buy
- consumer-retail
event_tags:
- csr-month
- esg-launch
- annual-report
- partnership-summit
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
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_feed_thumbnail
    name: Taboola Thumbnail
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_feed_square
    name: Taboola Square Native
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_midarticle
    name: Taboola Mid-Article
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1920x1080
  - id: gdn_billboard
    name: GDN Billboard
    aspect: '16:9'
    pixels: 970x250
  unsupported:
  - id: ig_stories
    reason: Formato B2B corporativo perde credibilidade em 9:16 stories
  - id: fb_stories
    reason: Stories são consumer-first, partnership é B2B
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para logo duplo + mensagem
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop perde a paridade dos logos
template_color_defaults:
  BG_PRIMARY: '#FFFFFF'
  ACCENT: '#0F2C4A'
  ACCENT_2: '#D4A84B'
  TEXT_PRIMARY: '#0F2C4A'
  TEXT_PRIMARY_2: '#D4A84B'
  CTA_BG: '#0F2C4A'
  CTA_TEXT: '#FFFFFF'
---

# Corporate Partnership

Anúncio estático que celebra parceria entre uma causa e uma marca corporativa — layout co-branded com logos lado a lado, estatística de impacto e selo ESG. Usar para gerar leads B2B (novas empresas interessadas em patrocínio) e para comunicar credibilidade institucional a grandes doadores.

## Psicologia

- **Endosso transitivo:** quando uma marca respeitada está ao lado da causa, a confiança institucional da empresa é transferida para a ONG — e vice-versa para stakeholders ESG.
- **Prova de escala:** estatística em destaque ("2M de pessoas impactadas") transforma o abstrato em concreto, ativando o viés de completude que decisores B2B precisam para aprovar patrocínio.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco puro #FFFFFF ou navy corporativo #0F2C4A
- Texto primário: navy #0F2C4A (em branco) ou branco (em navy)
- Destaque numérico: dourado corporativo #D4A84B ou verde ESG #2F855A
- Divisor central: linha fina cinza #D1D5DB ou dourado #D4A84B
- CTA: navy sólido com texto branco

**Tipografia:**
- Headline: sans-serif corporativa moderna (Inter Bold, Manrope, DM Sans)
- Nome da parceria: serifa editorial (Lora, Source Serif)
- Número grande: sans-serif ultra-bold condensada (Anton, Barlow Condensed)
- Body/CTA: sans-serif humanista (Inter, Source Sans Pro)

**Iluminação do elemento visual:** se houver foto documental (equipe corporativa + beneficiário), luz natural de janela, 45° topo-esquerda. Sombra suave (blur 30px, 20%).

**Fundo:** liso clean, sem grain agressivo. Opcional: 3% noise corporativo para evitar banding.

**Saturação:** neutra. Logos mantêm cores originais; todo resto é navy/branco/dourado.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Topo: kicker small-caps "EM PARCERIA COM" centralizado
2. Logos co-branded lado a lado, divisor "×" dourado entre eles (25% da altura)
3. Centro: headline bold 3 linhas com promessa da parceria
4. Número gigante de impacto + unit ("2M pessoas impactadas") abaixo da headline
5. Foto documental opcional na direita (beneficiário ou team) — ou fundo navy cheio
6. Selo ESG/CSR canto superior-direito pequeno
7. CTA retangular navy na base

**9:16 (vertical — adaptação):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: kicker "EM PARCERIA COM"
- 15-30%: logos empilhados verticalmente com "×" dourado entre
- 30-55%: headline bold centralizada
- 55-75%: número gigante de impacto centralizado
- 75-88%: CTA full-width
- 95%: selo ESG pequeno

**16:9 (wide — yt_masthead, taboola, gdn_billboard):**
- SUPORTADO. Layout horizontal amplo.
- Esquerda: logos co-branded verticalmente empilhados com divisor dourado
- Centro-direita: headline + número de impacto alinhados à esquerda
- Canto inferior-direito: CTA rectangular pequeno
- Selo ESG canto superior-direito

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a corporate-partnership co-branded nonprofit ad in {ASPECT_RATIO} aspect ratio announcing the alliance between {CAUSE_NAME} and {CORPORATE_PARTNER}.

COMPOSITION (horizontal layout):
- Background: clean {BG_PRIMARY} with subtle 3 percent corporate noise texture to avoid banding
- Top-center area (10 percent): small-caps kicker "{PARTNERSHIP_INTRO}" in {ACCENT} tracked-out sans-serif
- Upper-center (25 percent height): two co-branded logos side by side — left logo {CAUSE_LOGO_DESC}, right logo {PARTNER_LOGO_DESC}, with a thin {ACCENT_2} multiplication symbol "x" between them, perfectly aligned, equal visual weight
- Middle (30 percent): headline "{HEADLINE}" in bold corporate sans-serif (Inter Bold style) {TEXT_PRIMARY}, 3 lines max, centered
- Below headline: massive impact number "{IMPACT_NUMBER}" in ultra-bold condensed sans-serif (Anton style) {TEXT_PRIMARY_2}, followed by unit label "{IMPACT_UNIT}" in smaller navy sans-serif regular
- Top-right corner: small ESG/CSR seal "{ESG_SEAL}" with minimal geometric icon
- Bottom-center: rectangular CTA button {CTA_BG} with white text "{CTA_TEXT}"

STYLE:
- Institutional, annual-report polish, credible B2B tone
- Clean symmetry and generous whitespace, no decorative clutter
- All text elements use solid flat colors with correct spelling mandatory
- Logos maintain their original brand colors; everything else stays navy/white/gold
- Feels like a Fortune 500 CSR report cover, not a consumer retail ad
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Co-branded logos with gold x divider
2. Impact number
3. Headline
4. CTA button
5. ESG seal
6. Partnership intro kicker

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (12-20%): small-caps kicker "{PARTNERSHIP_INTRO}" centered navy
- 20-38%: co-branded logos stacked vertically with gold "x" divider between them
- 38-62%: headline "{HEADLINE}" centered navy bold
- 62-80%: impact number "{IMPACT_NUMBER}" in gold ultra-bold, centered, with "{IMPACT_UNIT}" below in smaller navy
- 80-92%: full-width navy CTA button with white text "{CTA_TEXT}"
- 96%: small ESG seal centered

Everything else (palette, lighting, corporate polish) identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola / GDN Billboard)

```
Wide horizontal layout:
- Left third: co-branded logos stacked vertically with gold "x" divider between them
- Center-right: headline "{HEADLINE}" left-aligned navy bold + impact number "{IMPACT_NUMBER}" in gold below
- Bottom-right corner: small rectangular CTA button
- Top-right corner: ESG seal

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CAUSE_NAME` | sim | — | `"Instituto Douravita"` |
| `CORPORATE_PARTNER` | sim | — | `"Natura"` |
| `CAUSE_LOGO_DESC` | sim | — | `"circular wordmark, navy"` |
| `PARTNER_LOGO_DESC` | sim | — | `"sans-serif wordmark in orange"` |
| `PARTNERSHIP_INTRO` | sim | `"EM PARCERIA COM"` | `"UNIDOS POR"` / `"ALIANÇA COM"` |
| `HEADLINE` | sim | — | `"Juntos por mais anos de saúde no Brasil."` |
| `IMPACT_NUMBER` | sim | — | `"2M"` |
| `IMPACT_UNIT` | sim | — | `"brasileiros 55+ impactados"` |
| `ESG_SEAL` | não | `"B Corp Certified"` | `"ESG 2026"` / `"Pacto Global ONU"` |
| `CTA_TEXT` | sim | `"Seja Nosso Parceiro"` | `"Ver Relatório de Impacto"` |
| `TONE` | sim | `"institutional"` | `"institutional"` / `"celebratory"` / `"formal"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-b2b"` | `"nonprofit-b2b"` |
| `PRODUCT_STYLE` | sim | `"corporate"` | `"corporate"` / `"modern"` / `"classic"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (anúncio de parceria):**
```
Duas marcas, um propósito.

A Douravita e a Natura estão unidas para levar pesquisa em longevidade saudável a 2 milhões de brasileiros acima dos 55 anos até 2028.

Conheça o plano de impacto completo no nosso relatório anual.
```

**Primary Text — Variação B (convite a outras empresas):**
```
A Natura já está conosco.
Sua empresa pode ser a próxima.

Criamos um programa de patrocínio modular para marcas que querem associar o próprio nome à longevidade saudável no Brasil — com métricas auditáveis e comunicação co-branded.

Converse com nosso time de parcerias corporativas.
```

**Primary Text — Variação C (prova de impacto):**
```
2 milhões de brasileiros impactados.
Uma parceria que começou há 3 anos.

Veja como a Natura transformou verba de CSR em ciência aplicada à longevidade — e como sua empresa pode fazer o mesmo.
```

**Título do anúncio (headline):**
- A: `Douravita x Natura: Longevidade para 2M`
- B: `Parceria ESG que vira ciência`
- C: `Anuncie sua Marca ao Lado da Longevidade`

## Variações A/B do Formato

1. **V1 — Fundo Navy:** inverta para #0F2C4A com texto branco e número em dourado. Mais premium/institucional, funciona em campanhas de patrocínio-ouro.
2. **V2 — Foto Documental:** substitua fundo liso por foto 50/50 (equipe corporativa + beneficiário) dessaturada, com overlay navy 70%. Humaniza a parceria.
3. **V3 — Triplo Logo:** três logos horizontais com dois "×" dourados. Usar quando há co-patrocínio (cause + empresa + governo/universidade).

## Compliance (BR)

- **Lei 9.790/99 (OSCIP):** divulgação de parceria corporativa deve respeitar a autonomia da causa — não parecer que a marca patrocinadora dita a agenda.
- **Meta Ads:** "Social Issues" exige declaração de patrocinador. Parceria B2B em si não precisa declarar, mas o conteúdo da causa sim.
- **Direito de Uso de Marca:** garantir que o logo do parceiro corporativo esteja aprovado por contrato de cessão — erro comum é usar versão desatualizada da marca.

## Export Specs

- Formato: PNG (logos precisam de alpha channel limpo) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F492-{causa-slug}-x-{partner-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve gerar estes elementos — adicione em overlay:
- Logos oficiais em SVG/AI (nunca confiar no modelo para reproduzir marca)
- Selos regulatórios (B Corp, Pacto Global, ESG ratings)
- QR code para landing de parcerias
- Fine print sobre termos de parceria
- URL curta com UTM B2B
- Ícone/flecha do botão CTA

## Erros Comuns

1. **Logos em escalas desiguais:** quebra paridade da parceria. O corporate partner sempre exige igualdade visual — revise proporção antes de exportar.
2. **Usar logo pixelado ou versão legacy:** B2B decisors identificam em segundos. Sempre usar vetor oficial pós-geração.
3. **Headline promocional:** "GANHE DOAÇÃO DE 10%" destrói a credibilidade institucional. Headlines devem falar de impacto compartilhado, não oferta.
