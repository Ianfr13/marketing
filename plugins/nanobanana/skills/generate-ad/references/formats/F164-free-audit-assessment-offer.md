---
id: F164
template_version: 2.0
name: Free Audit / Assessment Offer
category: B2B, SaaS & Lead Gen
subcategory: Consultive Lead-Gen
industry: multi
ad_type: static
angles:
- lead-magnet
- consultive
- authority
- high-ticket-warming
funnel_stages:
- tofu
- mofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- sales-call-booking
- high-ticket-b2b
- enterprise-prospecting
avoid_for:
- impulse-purchase
- flash-sale
- ecommerce-direto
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
  - id: ig_stories
    name: Instagram Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_feed_thumbnail
    name: Taboola Native
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: taboola_midarticle
    reason: Native editorial — oferta direta não encaixa em contexto
  - id: fb_marketplace
    reason: Marketplace — formato B2B não encaixa no consumer
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para descrição da auditoria
  - id: gdn_mobile_banner
    reason: 320x50 — inviável
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — detalhes ilegíveis
template_color_defaults:
  BG_PRIMARY: '#000000'
  BG_SECONDARY: '#111827'
  ACCENT: '#F59E0B'
  TEXT_PRIMARY: '#F59E0B'
  BG_PRIMARY_2: '#FFFFFF'
  TEXT_MUTED: '#F59E0B'
  BADGE_BG: '#DC2626'
  CTA_BG: '#F59E0B'
  CTA_TEXT: '#FFFFFF'
---

# Free Audit / Assessment Offer

Anúncio estático oferecendo auditoria/assessment gratuito do negócio do prospect (análise de anúncios, review de estoque, diagnóstico de saúde metabólica, etc.). Usar para alto ticket B2B ou produtos consultivos onde a venda exige call, não checkout.

## Psicologia

- **Reciprocidade alta-intensidade:** uma auditoria personalizada (vs. e-book genérico) é percebida como "hora de especialista" — cria obrigação de retribuir com atenção/reunião.
- **Status de VIP:** oferta limitada ("só 10 auditorias esta semana") posiciona o lead como selecionado, não commodity.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente sofisticado — preto #000000 → azul-profundo #111827, ou off-white #F8F9FA com accents
- Card central: branco #FFFFFF ou dark #1F2937
- Texto primário: branco (em fundo escuro) ou #0F172A
- Destaque "GRÁTIS": dourado #F59E0B ou verde-premium #059669
- CTA: preto sólido ou cor accent saturada

**Tipografia:**
- Label "AUDITORIA GRATUITA": Inter SemiBold 18-22pt letter-spacing amplo
- Headline: Montserrat Bold 44-52pt em 2-3 linhas
- Bullets de entregáveis: Inter Regular 20pt com checkmarks dourados
- Destaque "VALOR R$ 497 → GRÁTIS": Montserrat Black com valor riscado
- CTA: Montserrat Bold caixa alta 22pt

**Iluminação:** visual editorial/premium — fundo escuro com spotlight sutil concentrando atenção no card central. Drop shadow profundo (0px 20px 50px opacity 25%) elevando o card sobre o fundo.

**Fundo:** gradiente escuro vertical com partículas de luz (bokeh dourado/azulado) em 20% opacidade. Noise 3%.

**Saturação:** contida — estética premium, não promocional. Apenas "GRÁTIS" e o CTA têm saturação alta.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top-center: label "AUDITORIA GRATUITA" em pill dourada pequena
2. Headline bold em 2-3 linhas ocupando 30% da altura
3. Card central branco/dark com lista de entregáveis (3-4 bullets com check dourado):
   - "Análise completa de 30 min"
   - "Relatório em PDF personalizado"
   - "Plano de ação por prioridade"
4. Valor riscado: "R$ 497" cruzado + "GRÁTIS" em destaque dourado
5. Scarcity tag: "Só 10 vagas esta semana" em faixa lateral
6. Bottom: CTA full-width

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 5-12%: Label pill dourada
- 12-35%: Headline bold grande
- 35-75%: Card central com entregáveis empilhados verticalmente
- 75-82%: Valor riscado + GRÁTIS
- 82-92%: CTA pill
- 92-95%: Scarcity tag

**16:9 (suportado — taboola, yt_masthead):**
- Split 40/60: esquerda = label + headline + scarcity; direita = card com entregáveis + valor + CTA.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium Free Audit Offer card in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: dark gradient from {BG_PRIMARY} to {BG_SECONDARY}, with golden bokeh light particles at 20% opacity scattered, subtle 3% noise, no banding
- Top-center (5-12%): pill-shaped label "{OFFER_LABEL}" in Inter SemiBold uppercase with wide letter-spacing, dark navy text on golden {ACCENT} pill
- Upper area (12-40%): headline "{HEADLINE}" in Montserrat Bold 48pt white, max 3 lines, centered, one emphasis word in golden {TEXT_PRIMARY}
- Center (40-75%): floating white card {BG_PRIMARY_2} with 16px rounded corners, elevated with soft drop shadow 0px 20px 50px opacity 25%, padding 60px
  - Inside card title: "O que você recebe:" in Montserrat SemiBold 24pt dark navy
  - Three-four deliverable bullets, each with small golden checkmark icon and text in Inter Regular 20pt dark gray: "{DELIVERABLE_1}", "{DELIVERABLE_2}", "{DELIVERABLE_3}", "{DELIVERABLE_4}"
  - Bottom of card: value anchor line "{ORIGINAL_VALUE}" with diagonal strike-through in medium gray, followed by bold "GRÁTIS" in golden {TEXT_MUTED} Montserrat Black 40pt
- Right side of card (vertical ribbon): scarcity tag "{SCARCITY_TEXT}" in white Inter SemiBold 16pt on {BADGE_BG} rotated vertical ribbon
- Bottom (85-95%): solid golden {CTA_BG} pill-shaped CTA button "{CTA_TEXT}" with black bold text, full-width 70%, centered

STYLE:
- Premium consultative B2B aesthetic, executive tone
- No photography — purely typographic composition with a highlighted UI card
- All text solid flat color with correct spelling mandatory
- Dark background + white card creates focal contrast
- Scroll-stopping in feed but elegant, not pushy
- Readable at Instagram thumbnail size (~200px)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Central white card with deliverables
2. Headline
3. GRÁTIS highlight
4. CTA
5. Label pill
6. Scarcity ribbon

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (5-12%): Label pill
- 12-35%: Headline larger
- 35-75%: Central card with stacked deliverables
- 75-82%: Value + GRÁTIS emphasis
- 82-92%: CTA pill full-width
- 92-95%: Scarcity line instead of ribbon
- Everything else identical to base
```

### Override 16:9 (Taboola/Masthead)

```
Replace COMPOSITION with split:
- Left 40%: label, headline, scarcity text stacked
- Right 60%: white card with deliverables + value + CTA
- Everything else identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita B2B"` |
| `PRODUCT_STYLE` | sim | — | `"premium-consultative"` |
| `PRODUCT_CATEGORY` | sim | — | `"free-audit"` |
| `OFFER_LABEL` | sim | `"AUDITORIA GRATUITA"` | `"DIAGNÓSTICO GRÁTIS"` / `"ASSESSMENT EXECUTIVO"` |
| `HEADLINE` | sim | — | `"Auditoria gratuita do protocolo de suplementação da sua clínica."` |
| `DELIVERABLE_1` | sim | — | `"Análise de 30 min com nossa nutricionista sênior"` |
| `DELIVERABLE_2` | sim | — | `"Relatório PDF com benchmarks do setor"` |
| `DELIVERABLE_3` | sim | — | `"Plano de ação por prioridade (3 passos)"` |
| `DELIVERABLE_4` | não | — | `"Acesso à biblioteca de estudos"` |
| `ORIGINAL_VALUE` | sim | `"Valor normal: R$ 497"` | — |
| `SCARCITY_TEXT` | sim | — | `"10 vagas esta semana"` |
| `CTA_TEXT` | sim | `"Agendar auditoria"` | `"Reservar análise"` / `"Quero minha auditoria"` |
| `TONE` | sim | `"executive-warm"` | — |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | — |
| `ASPECT_RATIO` | sim | `"4:5"` | — |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (oferta + entregáveis):**
```
Abrimos 10 auditorias gratuitas esta semana para clínicas que atendem pacientes 55+.

Você recebe:
✅ 30 min com nossa nutricionista sênior
✅ Relatório PDF com benchmarks do setor
✅ Plano de ação por prioridade
✅ Acesso à biblioteca de estudos 2024

Valor normal: R$ 497. Esta semana: grátis.

Reserva antes das vagas acabarem.
```

**Primary Text — Variação B (dor + caminho):**
```
Se você dirige uma clínica e tem dúvida se seu protocolo de suplementação está desatualizado, a gente te ajuda a descobrir em 30 minutos.

Auditoria gratuita com nossa nutricionista sênior. 10 vagas esta semana.

Sem pitch. Sem compromisso. Só diagnóstico.
```

**Primary Text — Variação C (autoridade):**
```
Nossa nutricionista sênior atende 4 auditorias por semana. Nunca cobramos.

Por quê? Porque 40% das clínicas que fazem a auditoria viram clientes nos 90 dias seguintes — e isso compensa nossa hora.

Se quer entrar na fila, reserva aqui:
```

**Título do anúncio (headline):**
- A: `Auditoria gratuita para clínicas`
- B: `10 vagas — diagnóstico grátis`
- C: `30 min com especialista sênior`

## Variações A/B do Formato

1. **V1 — Foto do especialista:** substitua o card branco central por retrato do auditor + entregáveis ao lado. Aumenta trust, reduz escalabilidade.
2. **V2 — Formato calendly embed:** mockup de calendário com slots disponíveis em destaque ("Seg 14h ✅ / Qua 10h ✅"). Reduz fricção de "clicar pra agendar".
3. **V3 — Progresso visual:** adicione barra "Vagas esta semana: 6/10 preenchidas" com barra de progresso colorida. Scarcity visual aumenta conversão 15-25%.

## Compliance (BR)

- **CDC:** "valor normal R$ 497" precisa corresponder a preço efetivamente praticado em auditoria paga, não número inventado para ancoragem.
- **Meta Ads:** ofertas "gratuitas" não podem ter custos ocultos — checkout/agendamento deve ser 100% sem cobrança.
- **LGPD:** auditoria coleta dados sensíveis da empresa — contrato/termo de confidencialidade visível na landing.
- **Produto saúde (Douravita):** auditoria de protocolo clínico só pode ser feita por profissional habilitado (CRN/CRM). Exibir registro no material.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F164-{auditoria-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Logo Douravita B2B
- Foto real do especialista (variação V1)
- Calendly embed screenshot (variação V2)
- Barra de progresso de vagas (variação V3)
- Selo LGPD/confidencialidade
- URL curta de agendamento
- Termos legais pequenos

## Erros Comuns

1. **Auditoria muito ampla:** "Auditoria completa do seu negócio" soa vago e genérico. Sempre escopar: "Auditoria do protocolo de suplementação" ou "Auditoria de aderência".
2. **Valor inflado ao riscar:** riscar "R$ 4.997 → grátis" vira implausível; manter âncora plausível (R$ 297-R$ 997).
3. **Scarcity falsa:** "só 10 vagas" sem atualização real destrói confiança no retarget. Configurar counter real no landing.
