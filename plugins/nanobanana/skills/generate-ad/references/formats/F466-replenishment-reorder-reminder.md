---
id: F466
template_version: 2.0
name: Replenishment / Reorder Reminder
category: E-Commerce & DTC
subcategory: Retargeting & Remarketing
industry: multi
ad_type: static
audience_temp: [warm, hot]
angles: [recompra, conveniencia, habito, subscription-nudge]
funnel_stages: [bofu, pos-venda]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [recompra-consumivel, subscription, reducao-churn, conveniencia]
avoid_for: [cold-audience, produto-one-time, b2b-enterprise]
event_tags: [ciclo-consumo, subscription]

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
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — produto vazio é lido como retail, não editorial" }
    - { id: taboola_midarticle,     reason: "Native — contador de consumo fica out-of-context" }
    - { id: yt_masthead,            reason: "16:9 — composição vertical-first do pote vazio" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem altura para pote + texto" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — detalhe do pote vazio se perde" }
---

# Replenishment / Reorder Reminder

Anúncio estático que lembra o cliente de reabastecer um consumível antes que acabe. Visual dupla: pote vazio/quase vazio ao lado de pote cheio, com contador "acaba em 5 dias" baseado no ciclo de consumo. Usar em segmento de compradores recorrentes 21-30 dias após última compra.

## Psicologia

- **Prevenção de fricção:** o cérebro valoriza não ter de parar treino/rotina. Lembrete antecipado evita gap de consumo, que é o principal gatilho de churn em suplementos.
- **Ancoragem de hábito:** mostrar visualmente "seu pote está quase no fim" reforça o comportamento de consumo consistente — vira sinal de orgulho, não de pressão.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco quente (#FFFBF0) ou azul suave (#EFF6FF)
- Headings: azul escuro (#1A1A2E)
- Texto de apoio: cinza grafite (#4B5563)
- Indicador de nível: verde (#16A34A cheio → #FBBF24 meio → #EF4444 vazio)
- CTA: preto sólido (#000000) com texto branco

**Tipografia:**
- Headline: Montserrat Bold 36pt
- Contador de dias: Inter Black 56pt (dominante)
- Label do contador ("ACABA EM"): Inter Medium 18pt tracked
- CTA: Montserrat Bold 22pt caixa alta

**Iluminação do produto:** duas fontes distintas — produto vazio com iluminação mais fria/baixa (sensação de "fim"), produto cheio com key light normal quente. Ambos a 45° topo-esquerda. Drop shadow 45°, blur 25px, preto 20%.

**Fundo:** flat com 3% noise. Opcional: barra de progresso horizontal sutil mostrando o ciclo de consumo ("Dia 25 de 30").

**Saturação:** média-baixa no fundo; contrastre visual entre pote vazio (cores mais frias) e cheio (cores vibrantes).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10-22%: headline "SEU POTE ESTÁ ACABANDO" ou equivalente
2. 22-55%: dois potes lado a lado — esquerda vazio/quase vazio com leve desaturação, direita cheio e brilhante (o novo), seta sutil entre eles
3. 55-70%: contador "ACABA EM [X] DIAS" dominante
4. 70-82%: linha de contexto ("Já pedimos? Reenvio em 48h")
5. 82-92%: CTA preto
6. 92-100%: opção de assinatura em fonte pequena ("Ative o reenvio automático")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-22%: headline
- 22-50%: dois potes empilhados (vazio em cima, cheio embaixo) com seta vertical
- 50-65%: contador "ACABA EM"
- 65-78%: linha de contexto
- 78-90%: CTA full-width
- 90-100%: opção de assinatura

**16:9:** NÃO SUPORTADO. Dois potes + texto + contador perdem peso em wide; a dupla comparação exige verticalidade. Usar F459 (grid) para wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a helpful replenishment reminder ad in {ASPECT_RATIO} aspect ratio.

COMPOSITION (horizontal layout, practical and caring tone):
- Background: warm off-white #FFFBF0 with 3% grain texture, optional faint horizontal progress bar at 20% opacity at bottom showing consumption cycle "{CYCLE_LABEL}"
- Top 10-22%: headline "{HEADLINE}" in Montserrat Bold, navy #1A1A2E, left-aligned, max two lines
- Middle 22-55%: two product shots side by side with soft arrow or transition between them
  - Left pot: photorealistic {PRODUCT_HERO_VISUAL} shown nearly empty (visible empty portion through transparent label or labeled "quase acabando"), lit with slightly cooler desaturated light from 45 degrees top-left, drop shadow 45 degrees 20% opacity 25px blur
  - Right pot: photorealistic same product shown full and fresh, warm key lighting at 45 degrees top-left, vibrant label, matching drop shadow
- Middle 55-70%: days counter — small label "{COUNTER_LABEL}" in Inter Medium uppercase tracked gray, below it large bold "{DAYS_LEFT}" in Inter Black navy, occupying 20% of height
- Lower 70-82%: context line "{CONTEXT_LINE}" in graphite gray Inter Regular, centered
- Lower 82-92%: rectangular black CTA button with white bold text "{CTA_TEXT}"
- Bottom 92-100%: tiny gray link "{SUBSCRIPTION_HINT}"

STYLE:
- Clean lifestyle e-commerce aesthetic, helpful and practical not pushy
- Two-product comparison is the visual story — empty vs fresh
- Tone is concierge-friendly, like a proactive butler
- Correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Two pots comparison
2. Days counter
3. Headline
4. CTA
5. Context line
6. Subscription hint

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-22%): headline centered
- Middle-upper (22-50%): two pots stacked vertically (empty on top, full on bottom) with a down arrow
- Middle (50-65%): days counter centered
- Middle-lower (65-78%): context line centered
- Lower (78-90%): CTA full-width black button
- Bottom (90-100%): subscription hint link

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `HEADLINE` | sim | `"SEU POTE ESTÁ ACABANDO"` | `"HORA DE REABASTECER"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label reading DOURAVITA CREATINA 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium"` |
| `COUNTER_LABEL` | sim | `"ACABA EM"` | `"VAI DURAR MAIS"` |
| `DAYS_LEFT` | sim | — | `"5 DIAS"` / `"1 SEMANA"` |
| `CYCLE_LABEL` | não | `"Dia 25 de 30"` | `"Ciclo 2 de consumo"` |
| `CONTEXT_LINE` | sim | — | `"Pede agora, chega antes do próximo treino"` |
| `CTA_TEXT` | sim | `"PEDIR REPOSIÇÃO"` | `"REABASTECER AGORA"` |
| `SUBSCRIPTION_HINT` | não | `"Ou ative o reenvio automático (10% OFF)"` | `"Receba todo mês e poupe 15%"` |
| `TONE` | sim | `"helpful"` | `"helpful"` / `"playful"` / `"neutral"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (concierge helpful):**
```
Sua Creatina acaba em 5 dias. ⏱️

Pediu dia 30/03 — rendimento esperado: 30 dias. A gente fez a conta.

Se pedir hoje, chega em 48h e você não quebra o ciclo. Se quiser, ativa o reenvio automático e ganha 10% OFF recorrente.
```

**Primary Text — Variação B (hábito + economia):**
```
Creatina é compromisso com o ciclo. Quebrou o ciclo, perdeu 40% do ganho acumulado.

Separamos um pote novo já no seu endereço. Clica aqui pra confirmar — ou assina e a gente manda sozinho todo mês.
```

**Primary Text — Variação C (direta):**
```
Pote acabando. Reposição em 48h.
Pede agora ou ativa o reenvio automático (-10%).
```

**Título do anúncio (headline):**
- A: `Sua Creatina acaba em 5 dias`
- B: `Hora de reabastecer`
- C: `Reposição em 48h`

## Variações A/B do Formato

1. **V1 — Barra de Progresso:** em vez de dois potes, um único pote com barra de progresso vertical visível ao lado ("25 dias usados / 30"). Mais minimalista, visualmente rápido.
2. **V2 — Subscription-First:** hero é o selo "Assinatura Mensal -15%" com pote ao lado; contador de dias vira subtítulo. Melhor para migrar one-time em subscriber.
3. **V3 — Calendar Style:** pequeno calendário com dia atual marcado e dia "X" (fim do estoque) circulado em vermelho. Explicita quando o problema acontece.

## Compliance (BR)

- **CDC Art. 31:** cálculo do "acaba em X dias" deve ser baseado em rendimento real do produto (conforme rótulo). Se inflar o prazo, é informação enganosa.
- **Meta Ads:** reenvio automático exige comunicação clara de cancelamento — "cancele quando quiser" visível no ad ou landing (evitar revisões de subscription traps).
- **Produto saúde (Douravita):** não sugerir que parar o consumo causa dano ("sua saúde depende disso"). Manter foco em conveniência/ciclo de treino, não em risco clínico.

## Export Specs

- Formato: PNG (preferido para os dois potes nítidos) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F466-reorder-{produto-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do CTA
- QR code do checkout one-tap
- Logo da marca em miniatura
- Termos legais ("*cancelamento livre a qualquer momento")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Pote vazio idêntico ao cheio:** se não há diferenciação visual clara, a comparação falha. Mostrar nível baixo, label desaturado ou produto levemente inclinado com "fundo à vista".
2. **Contador genérico ("Em breve"):** tira toda a precisão. Usar número específico baseado em catálogo sales ("5 dias", "uma semana").
3. **Forçar assinatura:** se o CTA principal é "ASSINAR", audiência one-time resiste. CTA padrão deve ser "pedir reposição"; assinatura vira opção secundária.
