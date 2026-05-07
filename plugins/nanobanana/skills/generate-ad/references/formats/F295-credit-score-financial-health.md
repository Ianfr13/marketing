---
id: F295
template_version: 2.0
name: Credit Score / Financial Health
category: Fintech, Crypto & Invest
subcategory: Lead Gen & Onboarding
industry: finance
ad_type: static
angles:
- curiosidade
- lead-gen
- gamificacao
- diagnostico-gratis
funnel_stages:
- tofu
- mofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- onboarding
- app-install
- curiosidade-gap
avoid_for:
- premium-luxo
- b2b-enterprise
- hot-audience-final-check
event_tags: []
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
    supported: false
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — score é dado sensível, precisa contexto
  - id: taboola_feed_square
    reason: Native — medidor de score viola estética editorial
  - id: taboola_midarticle
    reason: Native — número grande parece clickbait
  - id: yt_masthead
    reason: 16:9 — gauge radial quebra em wide
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para medidor + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — gauge perde nitidez
template_color_defaults:
  BG_PRIMARY: '#0B1026'
  BG_SECONDARY: '#1E293B'
  BG_PRIMARY_2: '#10B981'
  BG_SECONDARY_2: '#F59E0B'
  BG_SECONDARY_3: '#EF4444'
  BG_SECONDARY_4: '#374151'
  BADGE_BG: '#10B981'
  BADGE_TEXT: '#FFFFFF'
  TEXT_MUTED: '#D1D5DB'
  BADGE_BG_2: '#FBBF24'
  CTA_TEXT: '#FFFFFF'
---

# Credit Score / Financial Health

Anúncio estático que oferece consulta gratuita de score de crédito ou score de saúde financeira como isca de lead. Um medidor radial (gauge) com ponteiro e número grande ancora a imagem; o CTA convida para descobrir o score próprio. Usar para onboarding de apps financeiros, Serasa, bancos digitais e credit monitoring.

## Psicologia

- **Curiosity Gap + Quantificação do Eu:** todo mundo quer saber um número que representa sua reputação — o cérebro não resiste a um diagnóstico grátis sobre si mesmo.
- **Framing de Ganho sem Risco:** "consulta grátis" elimina fricção de entrada; o dado do score vira moeda de troca para o cadastro.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente navy/preto (#0B1026 → #1E293B) ou branco clínico (#F8FAFC)
- Medidor radial: arco de verde (#10B981) → amarelo (#F59E0B) → vermelho (#EF4444) da esquerda pra direita
- Ponteiro/número: branco (#FFFFFF) sobre fundo dark; preto (#0F172A) sobre fundo light
- CTA: azul fintech (#2563EB) ou verde (#10B981)
- Destaque "GRÁTIS": amarelo (#FBBF24)

**Tipografia:**
- Número do score: sans-serif display ultra-bold tabular (Space Grotesk Bold, Montserrat Black) — 140px+
- Headline: Inter Bold caixa alta
- Label "SEU SCORE": Inter Medium caixa alta letter-spacing 2px
- CTA: Inter SemiBold caixa alta

**Iluminação do produto:** sem produto físico — composição UI-first. Ícones flat. Se houver mockup de app, inclinação 12° no eixo Y, drop shadow a 45° blur 25px opacidade 20%.

**Fundo:** gradiente dark com partículas de grid (linhas horizontais 1px opacidade 8%) ou círculos concêntricos sutis ao redor do gauge.

**Saturação:** alta no arco do medidor (cores precisam ser imediatas); fundo baixa saturação.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10-20%: Headline "DESCUBRA SEU SCORE" em branco
2. Centro: gauge radial semi-circular (270°) ocupando 55% da largura, com ponteiro visível na faixa verde
3. Dentro do gauge: número grande "750" em branco ultra-bold
4. Abaixo do número: label "SEU SCORE" ou "SAÚDE FINANCEIRA"
5. Etiqueta "BOM" em verde ao lado do número (badge)
6. Linha de texto: "Consulta GRÁTIS em 30 segundos"
7. CTA retangular azul/verde na base: "CONSULTAR AGORA"
8. Selo "100% GRÁTIS" top-right rotacionado -8°

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: 250px topo e base
- Top 12-22%: Headline
- 25-60%: Gauge radial maior, ocupando 70% da largura
- 60-72%: Linha de benefício "Consulta GRÁTIS em 30s"
- 72-85%: CTA full-width
- 85-95%: Selo/disclaimer

**16:9:** NÃO SUPORTADO. Medidor radial circular perde centro visual em wide. Usar F125 para banners horizontais de lead-gen.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a fintech credit score ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal UI-first layout):
- Background: deep navy gradient from {BG_PRIMARY} to {BG_SECONDARY} with 3% film grain and subtle 1px horizontal line pattern at 8% opacity, no banding
- Top-center (10-20% height): headline "{HEADLINE}" in white bold uppercase Inter Bold, max 2 lines, solid flat white
- Center (25-70% height): large semi-circular radial gauge meter, 270 degrees arc, rendered clean and flat with gradient from {BG_PRIMARY_2} (left) through {BG_SECONDARY_2} (middle) to {BG_SECONDARY_3} (right), arc thickness 30px, background arc in {BG_SECONDARY_4}, indicator needle positioned at {SCORE_POSITION_PERCENT}% of arc pointing toward the number
- Inside the gauge: massive score number "{SCORE_EXAMPLE}" in white Space Grotesk Bold, occupying 25% of image height, tabular digits
- Below the number inside the gauge: uppercase label "{SCORE_LABEL}" in white Inter Medium with 2px letter-spacing
- Small pill badge to the right of the number: "{SCORE_RATING}" in green background {BADGE_BG} with {BADGE_TEXT} text ("BOM", "ÓTIMO", "ALTO")
- Below the gauge (72-82%): supporting line "{BENEFIT_LINE}" in {TEXT_MUTED} Inter Regular
- Bottom center (82-92%): rectangular CTA button with rounded 12px corners, {CTA_COLOR} fill, white bold uppercase text "{CTA_TEXT}", clean typography only
- Top-right corner: circular {BADGE_BG_2} badge rotated -8 degrees, black bold text "100% GRÁTIS"

STYLE:
- Modern fintech dashboard aesthetic, Nubank/C6/PicPay inspired
- All UI elements are flat, no photographic lighting except optional product mockup
- All text uses solid flat colors with correct spelling mandatory
- High contrast between gauge colors and dark background
- Scroll-stopping at mobile thumbnail size
- Premium digital product look, zero cheap stock imagery
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Score number inside gauge
2. Gauge arc with needle
3. Headline
4. CTA
5. Free badge
6. Benefit line

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (12-22%): Headline centered, white bold uppercase
- Middle (25-62%): Enlarged semi-circular gauge, centered, number "{SCORE_EXAMPLE}" inside with label below
- Lower-middle (62-75%): Benefit line
- 75-88%: Full-width CTA button
- Bottom strip (88-95%): Free badge pill

Everything else (palette, typography, gauge color logic) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Serasa Score"` |
| `PRODUCT_CATEGORY` | sim | `"fintech-credit"` | `"fintech-credit"` / `"financial-health-app"` |
| `PRODUCT_STYLE` | sim | `"modern-fintech"` | `"modern-fintech"` / `"corporate"` / `"friendly"` |
| `HEADLINE` | sim | — | `"DESCUBRA SEU SCORE\nDE GRAÇA"` |
| `SCORE_EXAMPLE` | sim | `"750"` | `"750"` (300-1000 range) |
| `SCORE_POSITION_PERCENT` | sim | `"70"` | `"70"` (onde o ponteiro aponta no arco) |
| `SCORE_LABEL` | sim | `"SEU SCORE"` | `"SEU SCORE"` / `"SAÚDE FINANCEIRA"` |
| `SCORE_RATING` | sim | `"BOM"` | `"BOM"` / `"ÓTIMO"` / `"ALTO"` |
| `BENEFIT_LINE` | sim | — | `"Consulta GRÁTIS em 30 segundos, sem afetar seu score"` |
| `CTA_TEXT` | sim | `"CONSULTAR AGORA"` | `"VER MEU SCORE"` |
| `CTA_COLOR` | não | `"#2563EB"` | `"#2563EB"` / `"#10B981"` |
| `TONE` | sim | `"confident-clinical"` | `"confident-clinical"` / `"friendly-direct"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (curiosidade direta):**
```
Qual é o seu score de saúde financeira hoje?

Em 30 segundos você vê seu número e o que ele significa — sem consulta no CPF, sem pegadinha.

Clique no botão e descubra.
```

**Primary Text — Variação B (gamificação):**
```
600? 750? 900?

Seu score financeiro conta uma história. Veja a sua em menos de 1 minuto e receba 3 dicas personalizadas pra subir o número na próxima semana.

100% grátis.
```

**Primary Text — Variação C (ansiedade suave):**
```
8 em cada 10 brasileiros não sabem o próprio score financeiro.

Não porque não importa — é porque ninguém mostra de graça. A gente mostra. Em 30 segundos.
```

**Título do anúncio (headline):**
- A: `Seu score grátis em 30s`
- B: `Descubra sua saúde financeira`
- C: `Consulte seu score agora`

## Variações A/B do Formato

1. **V1 — Fundo claro clínico:** inverter pra fundo branco (#F8FAFC) com gauge destacado. Sensação de dashboard hospitalar/diagnóstico — aumenta percepção de autoridade.
2. **V2 — Score mascarado:** exibir "XXX" no lugar do número com CTA "DESCOBRIR MEU NÚMERO". Intensifica curiosity gap, CTR maior mas qualidade de lead menor.
3. **V3 — Comparativo social:** adicionar "Média BR: 620" ao lado do gauge. Ativa comparação social e aumenta engajamento em audiência fria.

## Compliance (BR)

- **LGPD:** consulta de score de crédito real (Serasa/SPC) exige consentimento explícito — anúncio não pode prometer dado que exige autenticação sem sinalizar isso no link.
- **Meta Ads:** categoria "financial products" exige verificação de anunciante no BR; score simulado vs. real precisa ser diferenciado em copy.
- **CDC Art. 43:** o cidadão tem direito à consulta gratuita ao próprio score — não cobrar pela primeira consulta. Deixar isso visível no anúncio aumenta compliance.

## Export Specs

- Formato: PNG (preferido — gauge tem muitos detalhes finos) ou JPG 95% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F295-{marca-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Não incluir no prompt — overlay via Figma/Canva:
- Seta/ícone do CTA
- QR code do app store
- Logo da marca em miniatura
- Disclaimer legal "*score simulado para fins ilustrativos"
- URL/deep link
- Selos regulatórios (BACEN, Serasa Experian)

## Erros Comuns

1. **Número do score pequeno:** se não ocupa 20-25% da altura do frame, a curiosidade não dispara. Aumente o número tipograficamente.
2. **Gauge sem cores graduais:** arco monocromático apaga o sinal. As 3 zonas (verde/amarelo/vermelho) são essenciais pra leitura pré-consciente.
3. **CTA genérico ("Saiba mais"):** perde a promessa central. Usar "Ver Meu Score", "Consultar Agora", "Descobrir Meu Número".
