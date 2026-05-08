---
id: F293
template_version: 2.0
name: Investment Portfolio / Allocation
category: Finance
subcategory: Investimento — Alocação & Portfólio
industry: finance
ad_type: static
angles:
- diversificacao
- autoridade
- planejamento
- controle
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- captacao-assessoria
- migracao-corretora
- retargeting-premium
avoid_for:
- cold-audience-sem-literacy
- b2b-enterprise
- cliente-nao-bancarizado
event_tags:
- fim-de-ano-ir
- bull-run
- bear-market-hedge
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
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_feed_thumbnail
    name: Taboola Feed
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: fb_marketplace
    reason: Marketplace inadequado para produto financeiro complexo
  - id: gdn_leaderboard
    reason: 728x90 — gráfico de pizza ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — alocação impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — perde legibilidade dos %
template_color_defaults:
  BG_PRIMARY: '#FAF3E8'
  TEXT_PRIMARY: '#1A1A1A'
  ACCENT: '#1E3A8A'
  ACCENT_2: '#2F9E6B'
  TEXT_PRIMARY_2: '#E0B14F'
  ACCENT_3: '#6B3FA0'
  ACCENT_4: '#F7931A'
  TEXT_PRIMARY_3: '#9CA3AF'
  TEXT_MUTED: '#6B7280'
  CTA_TEXT: '#FFFFFF'
---

# Investment Portfolio / Allocation

Anúncio estático com gráfico de pizza ou donut de alocação de portfólio (ex: 40% RF / 30% Ações / 20% Multimercado / 10% Cripto) + legenda de cada fatia com %. Tom de assessoria/autoridade. Usar para captação de cliente para corretora/assessoria, promoção de carteira recomendada ou conteúdo educativo em topo-de-funil qualificado.

## Psicologia

- **Controle via visualização:** gráfico de alocação transforma "investir parece caótico" em "projeto com partes claras" — reduz ansiedade decisória.
- **Autoridade do planejamento:** mostrar carteira estruturada sinaliza "temos método, não palpite de Twitter" — diferencial em mercado saturado de influencer.

## Visual DNA

**Paleta (uso exato):**
- Fundo: creme editorial (#FAF3E8) ou preto sofisticado (#0E1B2E) para linha premium
- Gráfico donut — cores por classe de ativo:
  - Renda Fixa: azul-marinho (#1E3A8A)
  - Ações: verde-floresta (#2F9E6B)
  - Multimercado: âmbar (#E0B14F)
  - Internacional/ETF: roxo (#6B3FA0)
  - Cripto: laranja Bitcoin (#F7931A)
  - Caixa: cinza (#9CA3AF)
- Tipografia principal: grafite (#1A1A1A) sobre claro; branco (#FFFFFF) sobre escuro
- CTA: preto sólido (#000000) ou verde-floresta

**Tipografia:**
- Headline: serif editorial (Söhne Breit, Tiempos Headline) — 34-42pt
- Percentuais no gráfico: Inter ExtraBold — 24-32pt
- Labels das fatias: Inter SemiBold — 18-22pt
- Corpo/disclaimer: Inter Regular — 14-18pt
- CTA: Inter Bold caixa alta

**Iluminação:** totalmente flat/editorial. Gráfico donut com soft shadow bem sutil para separar do fundo (45°, blur 20px, 8% opacidade).

**Sombra:** mínima, elegante. Sem neon.

**Fundo:** creme ou dark com 2% noise. Opcional: grid sutil de colunas editoriais de fundo em opacity 4% (estética revista financeira).

**Saturação:** média. Cada fatia do donut saturada o suficiente pra distinguir; fundo neutro.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top-left: headline em 2 linhas + sub-headline pequena abaixo
2. Centro-esquerda (45% largura): gráfico donut grande com fatias coloridas e % dentro de cada fatia
3. Direita (45% largura): legenda vertical — 5-6 linhas, cada uma com quadradinho da cor + classe de ativo + %
4. Centro do donut: "Portfólio Moderado" ou valor "R$ 100k" (total simulado)
5. Bottom-right: CTA pílula
6. Bottom-left: disclaimer CVM/fonte

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: headline centralizada
- 15-60%: donut centralizado grande com % em cada fatia
- 60-80%: legenda em 2 colunas (3 itens cada) com cor + classe + %
- 80-90%: CTA pílula full-width
- 90-100%: disclaimer

**16:9 (wide — yt_masthead, taboola):** SUPORTADO. Layout horizontal: donut à esquerda (30%), headline + legenda em colunas à direita + CTA.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial Investment Portfolio Allocation ad in {ASPECT_RATIO} aspect ratio for {FIRM_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with 2% film grain, optional very low opacity 4% column grid suggesting editorial magazine, no banding
- Top-left (0-20%): headline "{HEADLINE}" in editorial serif (Söhne Breit / Tiempos Headline), graphite {TEXT_PRIMARY}, 2 lines, plus small subheadline "{SUBHEADLINE}" in Inter Regular warm gray below
- Center-left (20-85%, 45% width): large donut chart with 5 to 6 distinct slices in canonical financial colors:
 - Renda Fixa slice: {ACCENT} with "{ALLOC_1_PERCENT}%" white bold inside
 - Ações slice: forest {ACCENT_2} with "{ALLOC_2_PERCENT}%" white bold inside
 - Multimercado slice: {TEXT_PRIMARY_2} with "{ALLOC_3_PERCENT}%" dark text inside
 - Internacional/ETF slice: {ACCENT_3} with "{ALLOC_4_PERCENT}%" white bold inside
 - Cripto slice: Bitcoin {ACCENT_4} with "{ALLOC_5_PERCENT}%" white bold inside
 - Caixa slice (optional): {TEXT_PRIMARY_3} with "{ALLOC_6_PERCENT}%" dark text inside
- Center of donut: portfolio label "{PORTFOLIO_LABEL}" in Inter Bold centered (e.g. "Moderado")
- Right 45% of frame: vertical legend with colored square swatch + asset class name + % per line:
  - "{ALLOC_1_LABEL} — {ALLOC_1_PERCENT}%"
  - "{ALLOC_2_LABEL} — {ALLOC_2_PERCENT}%"
  - etc. for all slices, each in Inter SemiBold graphite
- Bottom-right: rounded pill CTA button in black with white bold text "{CTA_TEXT}"
- Bottom-left: tiny disclaimer "{DISCLAIMER_LINE}" in {TEXT_MUTED} small type

STYLE:
- Editorial financial magazine aesthetic — Bloomberg / Exame / Valor visual language
- Donut chart is the emotional anchor — feels planned, not speculative
- Entirely flat typography; donut has very subtle ambient shadow
- Percentages render precisely and sum to 100%
- All text uses solid flat colors, correct spelling mandatory
- Scannable — each slice color distinguishable at thumbnail
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Donut chart
2. Headline + subheadline
3. Legend with percentages
4. CTA button
5. Portfolio label in center
6. Disclaimer (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (12-22%): Headline "{HEADLINE}" centered, editorial serif graphite
- Middle (22-60%): Large donut chart centered, all slices with inline percentages, portfolio label in center
- Lower-middle (60-80%): Legend arranged in 2 columns (3 items each), each row: colored swatch + asset class + %
- Lower (80-90%): Full-width black rounded pill CTA with white text
- Bottom (90-98%): Disclaimer line

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola)

```
Replace COMPOSITION with wide horizontal layout:
- Left 30%: donut chart with inline percentages
- Center 40%: headline + subheadline (top), legend in 2 columns (bottom)
- Right 25%: portfolio label callout (top), CTA pill (bottom)
- Disclaimer along bottom edge

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `FIRM_NAME` | sim | — | `"XP Investimentos"` / `"Avenue"` |
| `PRODUCT_STYLE` | sim | `"editorial-financeiro"` | `"editorial-financeiro"` / `"premium-black"` / `"clean-modern"` |
| `PRODUCT_CATEGORY` | sim | `"carteira-recomendada"` | `"carteira-recomendada"` / `"assessoria"` / `"robo-advisor"` |
| `HEADLINE` | sim | — | `"Sua carteira,\ndiversificada."` |
| `SUBHEADLINE` | sim | — | `"Alocação sugerida para perfil moderado, revisada trimestralmente."` |
| `PORTFOLIO_LABEL` | sim | `"Moderado"` | `"Moderado"` / `"Agressivo"` / `"Conservador"` |
| `ALLOC_1_LABEL` | sim | `"Renda Fixa"` | `"Renda Fixa"` |
| `ALLOC_1_PERCENT` | sim | — | `"40"` |
| `ALLOC_2_LABEL` | sim | `"Ações BR"` | `"Ações BR"` |
| `ALLOC_2_PERCENT` | sim | — | `"25"` |
| `ALLOC_3_LABEL` | sim | `"Multimercado"` | `"Multimercado"` |
| `ALLOC_3_PERCENT` | sim | — | `"15"` |
| `ALLOC_4_LABEL` | sim | `"Internacional/ETF"` | `"Internacional"` |
| `ALLOC_4_PERCENT` | sim | — | `"10"` |
| `ALLOC_5_LABEL` | sim | `"Cripto"` | `"Cripto"` |
| `ALLOC_5_PERCENT` | sim | — | `"5"` |
| `ALLOC_6_LABEL` | não | `"Caixa"` | `"Caixa"` |
| `ALLOC_6_PERCENT` | não | `"5"` | `"5"` |
| `TONE` | sim | `"autoridade-editorial"` | `"autoridade-editorial"` / `"conservador-tradicional"` / `"moderno-minimalista"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"Falar com Assessor"` | `"Ver Carteira Completa"` / `"Abrir Conta"` |
| `DISCLAIMER_LINE` | sim | `"*Sugestão de alocação. Rentabilidade passada não garante futura. Consulte assessor credenciado."` | `"*Não é recomendação de investimento"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#0E1B2E"` (fundo preto premium) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoridade / método):**
```
Carteira moderada, revisada a cada trimestre:

- 40% Renda Fixa (Tesouro + CDBs 110%+ CDI)
- 25% Ações BR (dividendos + crescimento)
- 15% Multimercado
- 10% Internacional (ETF S&P500)
- 5% Cripto
- 5% Caixa

Não é palpite. É método.
Fale com um assessor pra adaptar ao seu perfil.
```

**Primary Text — Variação B (educativo / comparação):**
```
Todo dinheiro na poupança? Perde para inflação.
Tudo em cripto? Volatilidade te tira o sono.

A carteira moderada reúne 6 classes — cada uma com função. Essa é a base que um assessor recomendaria se você entrasse hoje.

Quer personalizar pro seu perfil?
```

**Primary Text — Variação C (direta / captação):**
```
Carteira completa. Alocação profissional.

30 min com um assessor. Sem custo.
```

**Título do anúncio (headline):**
- A: `Carteira moderada diversificada`
- B: `Veja a alocação recomendada`
- C: `Fale com assessor — sem custo`

## Variações A/B do Formato

1. **V1 — Fundo preto premium:** substitua creme por preto #0E1B2E com tipografia branca. Percebido como private banking — bom para público 45+ de ticket alto.
2. **V2 — Barras horizontais em vez de donut:** substitua gráfico pizza por barras horizontais empilhadas (stacked bar), cada segmento = classe. Mais moderno; funciona em 9:16 porque escala melhor na vertical.
3. **V3 — Versão com performance histórica:** adicione mini-linha acima do donut mostrando "carteira rende X% a.a. vs CDI Y%". Dá prova quantitativa, mas puxa compliance mais rigoroso.

## Compliance (BR)

- **CVM Resolução 30/2021 + 39/2021:** recomendação de alocação só pode ser publicada por analista CNPI ou assessor. Se o anunciante não é certificado, usar "alocação ilustrativa" ou "sugestão educacional", nunca "recomendação".
- **ANBIMA:** código de autorregulação exige que % históricos tenham nota de disclaimer de performance. Inclua na LEGAL_LINE.
- **CDC Art. 37:** claims de retorno baseados na carteira devem vir com "rentabilidade passada não garante futura" visível.
- **Meta Ads — política financeira:** produtos de assessoria/investimento exigem autorização de anunciante financeiro. Landing precisa ter CVM number + CNPI do responsável.

## Export Specs

- Formato: PNG (preferido para nitidez do donut e %) ou JPG 92% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F293-{firm-slug}-{perfil}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da assessoria/corretora
- Número CVM / CNPI do responsável técnico
- Selos ANBIMA
- QR code para agendar assessor
- Seta do CTA
- Disclaimers legais completos (longos)
- URL / short link
- Timestamp da alocação (mês/ano)

## Erros Comuns

1. **Soma ≠ 100%:** gerar carteira que soma 95% ou 103% é erro clássico do modelo. Sempre validar soma antes de aprovar — pedir regeneração se não bater.
2. **Cores parecidas em fatias vizinhas:** dois tons de azul lado a lado confundem. Usar as 6 cores canônicas e alternar para máximo contraste entre fatias adjacentes.
3. **"Recomendação" sem certificação:** headline "nossa recomendação" sem CNPI/CVM = violação regulatória. Usar "alocação ilustrativa", "carteira de exemplo", "sugestão educacional" quando apropriado.
