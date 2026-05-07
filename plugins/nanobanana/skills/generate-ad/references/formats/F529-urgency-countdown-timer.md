---
id: F529
template_version: 2.0
name: Urgency / Countdown Timer
category: E-Commerce & DTC
subcategory: Urgency & Scarcity
industry: multi
ad_type: static
angles: [urgencia, conversao, escassez-temporal, deadline]
funnel_stages: [bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, flash-sale, retargeting-quente, oferta-prazo]
avoid_for: [cold-audience, premium-luxo, sempre-verde]
event_tags: [flash-sale, black-friday, cyber-monday, relaunch, expiring-offer]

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
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — timer agressivo viola editorial" }
    - { id: taboola_midarticle,     reason: "Native — urgência explícita reprovada" }
    - { id: yt_masthead,            reason: "Formato 16:9 — timer grande não ancora em wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para timer + CTA" }
    - { id: gdn_mobile_banner,      reason: "320x50 — ilegível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — timer perde impacto" }
---

# Urgency / Countdown Timer

Anúncio estático com timer visual de contagem regressiva (ex: 23:47:12) + oferta atrelada ao deadline. Timer é elemento dominante + produto + CTA transacional. Usar em BOFU quando há prazo real de oferta.

## Psicologia

- **Escassez temporal (Cialdini):** prazo visível trava a decisão — a aversão à perda do "preço baixo" supera a inércia.
- **Fixação em números decrescentes:** o cérebro não ignora dígitos em contagem — aumenta fixação e probabilidade de clique.

## Visual DNA

**Paleta (uso exato):**
- Fundo: vermelho-alarme (#DC2626) ou preto #0A0A0A para versão premium
- Timer: dígitos brancos #FFFFFF sobre blocos pretos #000000 (estilo flip-clock)
- Texto de urgência: amarelo-flash #FDE047
- Produto: cores naturais (sobre fundo vermelho/preto destaca)
- CTA: preto sólido com texto branco, ou amarelo-flash com texto preto

**Tipografia:**
- Dígitos do timer: font monospace digital (Oswald, Roboto Mono Bold, ou Impact) — estilo relógio, 120-140pt
- Separadores ":" entre HH:MM:SS — mesma fonte
- Labels (HORAS, MIN, SEG) abaixo de cada bloco: Inter Bold caixa alta 14pt
- Headline: Montserrat Black caixa alta, 38pt
- CTA: Inter Bold caixa alta, 24pt

**Iluminação:** produto com key light 45°, hard shadow dramática — coerente com urgência. Blocos do timer com inner shadow simulando placa de relógio. Drop shadow ângulo 90°, blur 16px, 40% opacidade.

**Fundo:** sólido vermelho/preto com 5% noise. Opcional: linhas radiais do centro (5% opacidade) para reforçar urgência ou estilo "alarme".

**Ícones:** relógio outline 2px branco ao lado do timer, ícone de alerta ⚠ opcional.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10%: badge "OFERTA ACABA EM" amarelo-flash pequeno
2. TIMER GIGANTE (10-40%): 3 blocos retangulares pretos lado a lado exibindo "HH : MM : SS" — elemento visual dominante
3. Labels embaixo de cada bloco (HORAS, MIN, SEG) em amarelo
4. Headline (40-52%): "ÚLTIMAS HORAS" ou "SÓ ATÉ MEIA-NOITE" em branco bold
5. Produto hero (52-80%): à esquerda-centro, oferta riscada ao lado (opcional)
6. CTA (82-92%): full-width preto ou amarelo
7. Bottom 8%: microcopy ("Enquanto durar o estoque")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-22%): badge + headline
- Middle-upper (22-45%): TIMER empilhado (3 blocos verticais ou horizontais)
- Middle-lower (45-75%): produto centralizado
- 75-85%: oferta/preço
- 85-95%: CTA full-width

**16:9:** NÃO SUPORTADO. Timer em formato wide achata e perde peso. Usar F121 (Price-Drop) para wide promocional.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an Urgency Countdown Timer ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: solid alarm red #DC2626 with 5% noise texture, optional faint radial lines from center at 5% opacity white
- Top (6-14%): small yellow #FDE047 rounded pill badge with uppercase black bold text "{TIMER_LABEL}" like "OFERTA ACABA EM"
- Timer block (14-42%): three large black #000000 rectangular blocks side by side, each with 16px rounded corners, displaying "{HOURS}" and "{MINUTES}" and "{SECONDS}" in massive white digital-style Oswald or Roboto Mono Bold 120-140pt inside each block, separated by large white colons ":"; small yellow uppercase labels "HORAS" "MIN" "SEG" below each block in Inter Bold 14pt
- Headline (42-54%): "{HEADLINE}" in white Montserrat Black uppercase 38pt, max 2 lines, centered
- Middle-right (54-80%): photographic hero of {PRODUCT_HERO_VISUAL} with hard key light from top-left at 45 degrees, dramatic shadow, product slightly tilted 10 degrees
- Optional left of product: old price "{OLD_PRICE}" struck-through + new price "{NEW_PRICE}" in yellow big text
- CTA (82-94%): solid rectangular CTA button full-width, pure black with yellow or white bold text "{CTA_TEXT}", 16px rounded
- Bottom (94-98%): microcopy "{STOCK_NOTE}" in small white Inter Medium

STYLE:
- High-urgency BOFU aesthetic, alarm/flash-sale vibe
- All text uses solid flat colors with correct spelling mandatory
- Timer blocks feel like a real digital clock, high contrast
- Product retains premium finish despite aggressive context
- Scroll-stopping: red + timer + digits catch attention instantly
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Timer digits
2. Product hero
3. Headline
4. CTA
5. Labels and microcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-22%): badge + headline in 2 lines, white bold
- Middle-upper (22-45%): timer blocks, full-width, 3 blocks with digits
- Middle-lower (45-75%): product hero centered, price info nearby
- 75-85%: offer/price highlight
- 85-95%: full-width black CTA

Everything else (style, palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with gold foil label, premium supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"aggressive"` / `"playful"` |
| `HOURS` | sim | — | `"23"` |
| `MINUTES` | sim | — | `"47"` |
| `SECONDS` | sim | — | `"12"` |
| `TIMER_LABEL` | sim | `"OFERTA ACABA EM"` | `"ÚLTIMAS HORAS"` |
| `HEADLINE` | sim | — | `"ÚLTIMAS HORAS DE CREATINA COM 40% OFF"` |
| `OLD_PRICE` | não | — | `"R$ 149"` |
| `NEW_PRICE` | não | — | `"R$ 89"` |
| `STOCK_NOTE` | sim | — | `"Enquanto durar o estoque"` |
| `TONE` | sim | `"urgent"` | `"urgent"` / `"alarm"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"COMPRAR AGORA"` | `"GARANTIR OFERTA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (urgência pura):**
```
Timer rodando: ~24h pra garantir creatina 300g com 40% OFF.

R$ 149 por R$ 89. 

Depois volta ao preço normal.
```

**Primary Text — Variação B (prova + prazo):**
```
+14 mil brasileiros já levaram essa creatina esse mês.

Até meia-noite, 40% OFF.
Depois, preço normal.

Decide rápido.
```

**Primary Text — Variação C (direto):**
```
24h. R$ 60 de desconto. Creatina 300g.

Depois volta pro preço cheio.
```

**Título do anúncio (headline):**
- A: `Últimas 24h — 40% OFF`
- B: `Timer rodando`
- C: `Termina à meia-noite`

## Variações A/B do Formato

1. **V1 — Preto Premium:** substitui fundo vermelho por preto #0A0A0A, timer em amarelo-flash. Percepção "flash-sale premium" ao invés de "alarme barato". Ideal para marcas com ticket maior.
2. **V2 — Sem Preço:** remove old/new price do criativo, mantém apenas timer + produto + CTA. Usa quando preço é sensível de mostrar (marca premium) mas urgência existe.
3. **V3 — Timer Vertical:** blocos do timer empilhados (HH acima, MM meio, SS baixo). Funciona em 9:16 e dá mais peso visual ao "tempo passando".

## Compliance (BR)

- **CDC + Art. 37:** o timer DEVE corresponder a prazo real. Timer falso que "reinicia" após clique é propaganda enganosa. Usar deadline verificável.
- **Meta Ads:** criativos com timer explícito têm aprovação normal, mas timer "rodando em tempo real" simulado pode gerar review. Manter timer como snapshot.
- **Produto saúde (Douravita):** manter headline focado em preço/oferta, não em efeito do suplemento com urgência médica.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F529-{produto-slug}-timer-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicionar em overlay via Figma/Canva:
- Seta/ícone CTA
- QR code
- Logo Douravita miniatura
- Disclaimer "Sujeito a estoque"
- URL / short link
- Selos ANVISA/ABNT

## Erros Comuns

1. **Timer pequeno:** se não ocupa 25%+ da altura, perde o motivo do formato. Timer precisa ser o elemento dominante.
2. **Prazo longo (>72h):** urgência dilui — 24-48h ideal. Acima de 72h, use F527 (Evergreen) ou F128.
3. **CTA genérico:** "Saiba mais" não casa com urgência. Sempre verbo transacional ("Comprar Agora", "Garantir Oferta").
