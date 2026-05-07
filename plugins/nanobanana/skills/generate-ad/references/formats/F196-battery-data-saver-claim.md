---
id: F196
template_version: 2.0
name: Battery/Data Saver Claim
category: App, Mobile & Games
subcategory: Feature Differentiation
industry: tech
ad_type: static
angles: [eficiencia, economia-recursos, performance-claim, conservacao]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [feature-awareness, audiencia-emergente, paises-dados-caros, android-value]
avoid_for: [premium-luxo, wifi-unlimited-audience]
event_tags: [launch, feature-release]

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
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_square, name: "Taboola Square",         aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native 16:9 — mockup vertical + bateria não escalam wide" }
    - { id: yt_masthead,            reason: "16:9 — composição vertical do celular quebra" }
    - { id: gdn_leaderboard,        reason: "728x90 — bateria + % + headline não cabem" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: fb_right_column,        reason: "Low-res — % de economia fica ilegível" }
---

# Battery/Data Saver Claim

Anúncio estático que afirma economia de bateria ou dados móveis em % grande + ícone de bateria/dados visível. Usar em mercados onde dado móvel é caro (Brasil interior, pre-pago), smartphones de bateria fraca, ou quando o diferencial contra concorrente é eficiência.

## Psicologia

- **Economia tangível:** número concreto (-80% de bateria) ativa cálculo mental de ganho — mais horas de uso, menos recargas, conta de dados menor.
- **Percepção de engenharia limpa:** app "leve" é percebido como bem construído, competente. Inverso: app pesado = desleixado.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente verde-limão moderno (#84CC16 → #65A30D) ou azul tech (#0EA5E9 → #0369A1)
- Ícone de bateria: silhueta grande em branco ou preto com preenchimento percentual visível
- Número do % de economia: ultra-bold gigante em accent (amarelo #FBBF24 ou branco)
- Texto principal: branco puro (#FFFFFF)
- CTA: accent color com texto escuro

**Tipografia:**
- Percentual (-80%): Montserrat Black 80-100pt — hero element
- Headline: Montserrat Bold 32-40pt
- Label ("MENOS BATERIA" / "MENOS DADOS"): Inter ExtraBold 22-26pt uppercase tracking +8%
- Bullets/subtítulo: Inter Regular 16-20pt

**Iluminação:** ícone de bateria pode ser flat ou 3D com leve volume (gradient sutil). Drop shadow no número grande: ângulo 45° blur 15px preto 20% opacidade — dá peso mas mantém flat.

**Fundo:** gradiente com **5% noise** — opcional pequenas partículas ou raios de luz flat. Ícone de bateria grande e visível como elemento central.

**Saturação:** alta — é feature ad de performance, precisa pop. Contraste forte entre fundo saturado e tipografia branca.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Headline top-center (curta, max 5 palavras)
2. Ícone de bateria grande à esquerda-centro (ou dados: antena + barras)
3. Número gigante do percentual à direita-centro ("-80%")
4. Label abaixo do número ("MENOS BATERIA" ou "MENOS DADOS")
5. Mini comparativo opcional: "concorrente X% / você Y%" em chips
6. CTA full-width na base

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px e bottom 250px
- Top 10-20%: Headline
- 20-45%: Ícone de bateria grande centralizado
- 45-70%: Número gigante "-80%" centralizado
- 70-80%: Label "MENOS BATERIA" + subtítulo curto
- 80-90%: CTA pill
- 90-100%: Logo (crop-safe)

**16:9:** NÃO SUPORTADO. % + ícone quebra em wide. Para horizontal usar F193 (update card wide).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a bold Battery/Data Saver Claim ad in {ASPECT_RATIO} aspect ratio for {APP_NAME}.

COMPOSITION:
- Background: vibrant gradient from {BG_TOP} to {BG_BOTTOM}, 5% film grain, optional subtle radial light burst behind main number at 20% opacity
- Top-center (10-20%): headline "{HEADLINE}" in white Montserrat Bold uppercase, short and punchy, max 5 words, centered
- Left-center: large iconic "{RESOURCE_ICON}" (battery silhouette or mobile-data antenna) in white flat with strong contrast, occupying 35% of width
- Right-center: massive percentage "{SAVING_PERCENT}" in {ACCENT_COLOR} Montserrat Black occupying 40% of image height, hero visual element, slight drop shadow 45 degrees 20% opacity 15px blur
- Just below percentage: uppercase label "{RESOURCE_LABEL}" in white ExtraBold tracked wide, single line
- Below label (optional): small comparison chips "{COMPARISON_TEXT}" in translucent white pill
- Bottom-center: rectangular CTA button in {ACCENT_COLOR} solid with dark bold text "{CTA_TEXT}"

STYLE:
- Bold claim-focused aesthetic, performance-first tone
- Number is the hero — dominate the composition
- All text elements use solid flat colors with correct spelling mandatory
- Icon is flat (not photorealistic) to keep "data visualization" feel
- High contrast, scroll-stopping, readable at Instagram thumbnail
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Percentage number
2. Resource icon (battery/data)
3. Label
4. Headline
5. CTA
6. Comparison chips (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): headline centered
- 20-45%: resource icon centered, enlarged
- 45-70%: percentage number centered, massive
- 70-80%: label + optional subtitle
- Bottom-safe (80-90%): pill CTA
- Below safe (90-100%): logo or URL (crop-safe)

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Douravita Lembrete"` |
| `HEADLINE` | sim | — | `"GASTA MENOS BATERIA"` |
| `RESOURCE_ICON` | sim | — | `"simplified battery silhouette with 80% green fill"` |
| `RESOURCE_LABEL` | sim | — | `"MENOS BATERIA"` |
| `SAVING_PERCENT` | sim | — | `"-80%"` |
| `COMPARISON_TEXT` | não | — | `"vs. apps concorrentes"` |
| `BG_TOP` | sim | `"#84CC16"` | hex |
| `BG_BOTTOM` | sim | `"#65A30D"` | hex |
| `ACCENT_COLOR` | sim | `"#FBBF24"` | hex |
| `CTA_TEXT` | não | `"BAIXAR APP"` | `"INSTALAR GRÁTIS"` |
| `TONE` | sim | `"performance-claim"` | `"performance-claim"` / `"technical"` |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"professional"` |
| `PRODUCT_CATEGORY` | sim | `"app"` | `"app"` / `"saas"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (benchmark técnico):**
```
A gente mediu. O Douravita Lembrete gasta 80% menos bateria que os concorrentes. 🔋

Por que? Porque roda localmente, sem polling de servidor, sem notificação push pesada, sem analytics invasivo.

Seu celular agradece.
```

**Primary Text — Variação B (dor do usuário):**
```
Bateria do celular some no meio do dia por causa dos apps ligados?

O Douravita Lembrete roda com menos de 2MB e usa 80% menos energia que um app comum.

Instala e percebe a diferença em 1 dia.
```

**Primary Text — Variação C (dados móveis):**
```
Plano pré-pago? Dado escasso?

Douravita Lembrete consome ~200KB/mês. Sério. Quase nada.

O lembrete mais leve da loja.
```

**Título do anúncio (headline):**
- A: `80% Menos Bateria`
- B: `App Leve — 2MB Só`
- C: `Consome Quase Nada de Dados`

## Variações A/B do Formato

1. **V1 — Dupla Claim:** dois números lado-a-lado ("-80% bateria" + "-95% dados"). Comunica duplo diferencial, ideal para apps ultra-leves.
2. **V2 — Comparação com Concorrente Anônimo:** dois ícones de bateria com % ("App A: 40% / Douravita: 8%"). Comparativo é mais persuasivo mas risco de Meta reprovar se concorrente for nomeado.
3. **V3 — Lifestyle Shot:** trocar fundo gradiente por foto de dia no interior/viagem com sinal fraco, celular na mão com bateria cheia. Comunica contexto real, reduz aparência "tech specs".

## Compliance (BR)

- **CDC Art. 37:** claim de "80% menos" exige base comparativa honesta. Landing deve detalhar teste (qual dispositivo, qual concorrente, qual protocolo). Meta pode exigir prova se reportado.
- **Meta Ads:** claims quantitativos precisam ser verificáveis; se for estimativa de engenheiro interno, usar linguagem "até 80%" é mais seguro que "80%" absoluto.
- **CONAR:** claims de performance de app/saúde devem ter sustentação técnica documentada.

## Export Specs

- Formato: PNG (número grande crisp)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F196-{app-slug}-{claim-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma:
- Seta/ícone do CTA
- Logos App Store / Google Play
- Disclaimer da medição ("baseado em teste interno X device")
- Link para whitepaper/metodologia
- Logo da marca
- URL / short link

## Erros Comuns

1. **% absurdo sem justificativa:** "-99% bateria" soa como exagero; audiência desliga. Usar números críveis (40-80% em relação a benchmark honesto).
2. **Ícone de bateria genérico:** bateria vazia vermelha comunica o OPOSTO (problema). Usar bateria cheia verde ou com raio + % visível para comunicar "economizada".
3. **Claim sem contexto:** "-80%" isolado no ar não diz o que — precisa de label claro ("MENOS BATERIA" / "vs. concorrentes"). Sem isso o cérebro fica em dúvida e pula.
