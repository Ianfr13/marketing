---
id: F156
template_version: 2.0
name: Before/After Workflow
category: SaaS & Services
subcategory: Transformacao de Processo
industry: multi
ad_type: static
angles:
- transformacao
- eficiencia
- before-after
- automacao
- produtividade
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
- saas
- automacao
- produtividade
- consultoria
- servicos-eficiencia
avoid_for:
- compra-impulso-fisica
- produto-sem-processo
- cold-audience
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
  unsupported:
  - id: ig_reels_cover
    reason: Layout racional de workflow nao combina com Reels
  - id: taboola_feed_thumbnail
    reason: Native — fluxograma violates editorial
  - id: taboola_feed_square
    reason: Native — densidade de workflow excessiva
  - id: taboola_midarticle
    reason: Native — before/after tecnico e reprovado
  - id: yt_masthead
    reason: 16:9 quebra hierarquia de dois fluxos lado a lado
  - id: gdn_leaderboard
    reason: 728x90 — sem espaco para workflow
  - id: gdn_mobile_banner
    reason: 320x50 — impossivel
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — passos do fluxo ilegiveis
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  BG_PRIMARY_2: '#FEE2E2'
  BG_SECONDARY: '#DC2626'
  TEXT_PRIMARY: '#EF4444'
  BG_PRIMARY_3: '#D1FAE5'
  BG_SECONDARY_2: '#065F46'
  TEXT_PRIMARY_2: '#10B981'
  CTA_BG: '#1E3A8A'
  CTA_TEXT: '#FFFFFF'
---

# Before/After Workflow

Anuncio estatico que mostra dois fluxogramas lado a lado: processo antigo (lento, com muitos passos, desorganizado) vs processo novo (com a solucao, rapido e simples). Usar para SaaS de automacao, servicos de consultoria ou qualquer solucao que resolve ineficiencia visivel.

## Psicologia

- **Contraste de esforco:** ver 8 passos virando 3 aciona imediatamente "quero isso" — o cerebro quantifica economia de esforco.
- **Legitimidade visual do problema:** antes de mostrar a solucao, a coluna "antes" confirma que a dor e real, nomeada e entendida — valida antes de vender.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white neutro (#F8F9FA) ou cinza-gelo (#F3F4F6)
- Coluna "antes": fundo rose-palido (#FEE2E2) ou cinza escuro (#D1D5DB) — tom negativo
- Caixas de passos "antes": vermelho/laranja (#EF4444 ou #F97316) com texto branco
- Setas "antes": linha tracejada cinza escura indicando complexidade
- Coluna "depois": fundo menta (#D1FAE5) ou verde-claro (#DCFCE7) — tom positivo
- Caixas de passos "depois": verde (#10B981) com texto branco
- Setas "depois": linha solida verde indicando fluidez
- Headings: preto (#1F2937)
- CTA: azul dark (#1E3A8A) com texto branco

**Tipografia:**
- Headline: Montserrat Bold 36pt caixa alta
- Label "ANTES"/"DEPOIS": Montserrat Black 24pt caixa alta letterspaced
- Caixas de passos: Inter SemiBold 16pt
- Numeros de passos: Inter Bold 14pt em circulo
- Metrica final: Montserrat Black 48pt (opcional)
- CTA: Montserrat Bold 20pt

**Iluminacao:** formato e UI/flat, nenhuma foto. Caixas de passos com sombra sutil (angulo 90°, blur 10px, opacidade 12%) para dar hierarquia.

**Fundo:** cor solida com 3% noise. Divisor vertical central 2px cinza claro ou gap de 40px entre as duas colunas.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline topo (max 8 palavras): "{HEADLINE_WORKFLOW}"
2. Duas colunas lado a lado separadas por gap visual:
   - Esquerda "ANTES": label topo + 5-7 caixas de passos empilhadas verticalmente com setas tracejadas entre elas + metrica final "N minutos" ou "N horas" em destaque vermelho
   - Direita "DEPOIS": label topo + 2-3 caixas de passos verdes com setas solidas fluidas + metrica final "N minutos" em destaque verde
3. Metrica agregada centralizada abaixo das colunas: "{SAVINGS_METRIC}" (ex: "-75% DE TEMPO")
4. CTA retangular base: "{CTA_TEXT}"

**9:16 (vertical — ig_stories, fb_stories):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: Headline
- 10-45%: Coluna "ANTES" empilhada verticalmente com passos vermelhos + metrica
- 45-80%: Coluna "DEPOIS" empilhada com passos verdes + metrica
- 80-90%: Metrica agregada de economia
- 90-100%: CTA full-width

**16:9:** NAO SUPORTADO. Dois fluxogramas verticais nao traduzem pra wide sem achatamento severo. Para wide, usar F157 (Workflow Horizontal Banner).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean Before/After Workflow Comparison ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, process-infographic style.

COMPOSITION (two-column flowchart):
- Background: clean {BG_PRIMARY} with 3% grain, no banding
- Top 10%: Headline "{HEADLINE_WORKFLOW}" centered in Montserrat Bold uppercase black, max 8 words
- Left column (45% width): pale rose {BG_PRIMARY_2} soft background area with 16px rounded corners, top label "ANTES" in Montserrat Black 24pt letterspaced {BG_SECONDARY}
- Inside left column: {BEFORE_STEPS_COUNT} stacked process boxes, each in red/{TEXT_PRIMARY} with white Inter SemiBold 16pt text describing each step "{BEFORE_STEP_N}", small numbered circle on each box showing step number, connected by dashed gray arrows between boxes indicating friction
- Bottom of left column: red metric "{BEFORE_METRIC}" in Montserrat Black 32pt (e.g., "45 min", "8 horas")
- Vertical gap or 2px gray divider between columns
- Right column (45% width): {BG_PRIMARY_3} soft background with 16px rounded corners, top label "DEPOIS" in Montserrat Black 24pt letterspaced {BG_SECONDARY_2}
- Inside right column: {AFTER_STEPS_COUNT} stacked process boxes (fewer than before), each in {TEXT_PRIMARY_2} with white text, connected by solid green arrows indicating fluidity
- Bottom of right column: green metric "{AFTER_METRIC}" in Montserrat Black 32pt
- Between or below columns: aggregate savings metric "{SAVINGS_METRIC}" (e.g., "-75% DE TEMPO") in large Montserrat Black 48pt dark green, centered, optional small icon
- Bottom 10%: {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}"

STYLE:
- Clean process-infographic design, SaaS/B2B aesthetic
- Color psychology: red/rose for friction, green/mint for efficiency
- Flat UI throughout, no photographic elements
- High legibility at thumbnail scale, all text with correct spelling mandatory
- Mobile-first, clear hierarchy
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. "ANTES" vs "DEPOIS" labels
2. Both metric totals (before vs after)
3. Aggregate savings metric
4. Process boxes (top 3 of each column)
5. Headline
6. CTA

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stacked workflow:
- Safe zones: avoid top 250px and bottom 250px
- Top 10%: Headline centered
- 10-45%: "ANTES" column full-width with stacked red boxes, dashed arrows, red metric
- 45-80%: "DEPOIS" column full-width with stacked green boxes, solid arrows, green metric
- 80-90%: aggregate savings metric centered
- 90-100%: full-width CTA

Everything else (style, palette, color psychology, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Plataforma Douravita Labs"` |
| `HEADLINE_WORKFLOW` | sim | — | `"DE 7 PASSOS PARA 2. EM SEGUNDOS."` |
| `BEFORE_STEPS_COUNT` | sim | `"6"` | `"5"` / `"6"` / `"7"` |
| `BEFORE_STEP_1` | sim | — | `"Pesquisar suplemento certo"` |
| `BEFORE_STEP_2` | sim | — | `"Comparar 5 marcas diferentes"` |
| `BEFORE_STEP_3` | sim | — | `"Calcular dose por idade"` |
| `BEFORE_STEP_4` | sim | — | `"Agendar consulta nutri"` |
| `BEFORE_STEP_5` | sim | — | `"Comprar e testar por conta"` |
| `BEFORE_STEP_6` | nao | — | `"Ajustar apos 30 dias"` |
| `BEFORE_METRIC` | sim | — | `"45 dias"` |
| `AFTER_STEPS_COUNT` | sim | `"3"` | `"2"` / `"3"` |
| `AFTER_STEP_1` | sim | — | `"Responder quiz de 2 minutos"` |
| `AFTER_STEP_2` | sim | — | `"Receber recomendacao personalizada"` |
| `AFTER_STEP_3` | nao | — | `"Comprar com desconto de membro"` |
| `AFTER_METRIC` | sim | — | `"10 min"` |
| `SAVINGS_METRIC` | sim | — | `"-99% DE TEMPO"` |
| `CTA_TEXT` | sim | `"SIMPLIFICAR AGORA"` | `"FAZER O QUIZ"` |
| `TONE` | sim | `"rational-efficient"` | `"rational-efficient"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"premium"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-service"` / `"saas"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (frustracao comum):**
```
Escolher suplemento ja foi: pesquisar 5 marcas, descobrir dose, marcar consulta, comprar no escuro, ajustar dps. 45 dias de tentativa.

A gente encurtou pra 10 minutos. Quiz rapido, plano personalizado, desconto de membro.

Link na bio.
```

**Primary Text — Variação B (matematica):**
```
45 dias de pesquisa e tentativa versus 10 minutos de quiz com resposta personalizada.

Mesma certeza. Sem a consulta de R$250. Com desconto de membro na primeira compra.

Vale os 10 minutos.
```

**Primary Text — Variação C (direta):**
```
Voce compra suplemento depois de quanto tempo pesquisando? A media e 45 dias.

Nosso quiz resolve em 10 minutos: perfil -> plano -> compra com desconto.

Faz o quiz no link.
```

**Título do anuncio (headline):**
- A: `De 45 dias para 10 min`
- B: `Quiz resolve em minutos`
- C: `O jeito simples`

## Variações A/B do Formato

1. **V1 — Stopwatch Visual:** adicionar icone de cronometro nos dois metrics finais (ampulheta cheia no "antes", quase vazia no "depois"). Acelera compreensao do ganho de tempo.
2. **V2 — Cost vs Cost:** substituir minutos/dias por reais (R$250 consulta vs R$0 quiz). Foco em economia financeira.
3. **V3 — Collapsed Steps:** em vez de passos empilhados, mostrar no "antes" uma "caixa caotica" com varios icones sobrepostos e no "depois" uma unica linha clean. Mais visual, mais viral.

## Compliance (BR)

- **CDC Art. 37:** as metricas de antes/depois devem ser baseadas em dados reais. Inflar "antes" para exagerar o contraste e propaganda enganosa.
- **Meta Ads:** formato educativo de workflow tem aprovacao facil. Evitar "ZERO ESFORCO" — dispara politica de promessa absoluta.
- **Produto saude (Douravita):** "antes/depois" nao pode sugerir transformacao fisica. Manter em processo administrativo (tempo, passos, custo), nunca em resultado corporal.

## Export Specs

- Formato: PNG (preferido, boxes com bordas nitidas) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso max: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F156-{produto-slug}-workflow-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo nao deve tentar gerar estes elementos — adicionar em overlay via Figma:
- Seta/icone do botao CTA
- Logo da marca em miniatura
- Disclaimer de metricas
- URL / short link
- QR code
- Icones customizados dentro de cada box (se marca-especifico)

## Erros Comuns

1. **Numero de passos muito alto:** 10+ caixas no "antes" ficam ilegiveis. Limitar a 7 maximo, focar nos passos reais mais frustrantes.
2. **Cores invertidas por engano:** se o "antes" esta em verde e "depois" em vermelho, a narrativa se perde. Cores precisam carregar a historia (ruim=quente, bom=verde).
3. **Sem metrica final:** mostrar dois fluxos sem quantificar o ganho ("7 passos vs 3") nao converte. Metrica agregada (tempo, custo, esforco) e obrigatoria.
