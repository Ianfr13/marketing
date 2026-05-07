---
id: F423
template_version: 2.0
name: Countdown / Launch Timer
category: Product Launch
subcategory: Launch Urgency
industry: multi
ad_type: static
angles: [urgencia, escassez-temporal, fomo, lancamento]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, pre-lancamento-final, flash-drop, ultima-chance]
avoid_for: [cold-audience, premium-luxo, b2b-enterprise, brand-awareness]
event_tags: [launch-day, drop-day, flash-sale, black-friday-countdown]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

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
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — contador agressivo viola editorial" }
    - { id: taboola_midarticle,     reason: "Native — urgência cronometrada reprovada" }
    - { id: gdn_leaderboard,        reason: "728x90 não comporta 4 caixas do timer" }
    - { id: gdn_mobile_banner,      reason: "320x50 sem espaço para DD HH MM SS" }
    - { id: fb_right_column,        reason: "Low-res apaga os números do contador" }
---

# Countdown / Launch Timer

Anúncio estático que simula um contador regressivo estático (DIAS : HORAS : MIN : SEG) fixado no momento da criação. Usar nas 24-72h finais antes de um lançamento ou encerramento de oferta para maximizar urgência visual.

## Psicologia

- **Efeito deadline visual:** cronômetro ativa processamento pré-atencional de urgência — o cérebro detecta "tempo acabando" sem ler o texto.
- **Custo afundado reverso:** quanto mais perto o deadline visualmente, maior a aversão à perda — "tomar a decisão agora ou perder de vez".

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto #0A0A0A com vermelho pulsante #DC2626 ou roxo elétrico #7C3AED como accent
- Caixas do timer: pretas sólidas #0A0A0A com borda neon 2px em accent
- Números do timer: branco puro #FFFFFF (mudança de cor para vermelho nas últimas horas em variação)
- Headline: branco #FFFFFF
- CTA: accent color fill sólido com texto branco

**Tipografia:**
- Números do timer: fonte mono bold (Roboto Mono Bold, JetBrains Mono Bold, ou similar), 120-160pt
- Labels "DIAS / HORAS / MIN / SEG": Inter SemiBold 18pt caixa alta
- Headline: Montserrat Black caixa alta
- CTA: Montserrat Bold 24pt

**Iluminação:** efeito neon / tela LED — glow sutil nas bordas das caixas do timer (box-shadow 0 0 20px accent com opacidade 50%). Caixas como displays digitais.

**Sombras:** glow em vez de drop shadow tradicional. Em caixas pretas, o contorno neon é a "sombra". Se houver produto, sombra de 45° blur 24px opacidade 35%.

**Fundo:** preto profundo com 6% grain, opcional gradiente radial sutil do centro, scan lines horizontais muito discretas (2% opacity) pra dar aura de tela de cinema.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 15%: headline em 1-2 linhas "LANÇAMENTO EM" ou "ÚLTIMAS HORAS DE"
2. Center 40%: 4 caixas do timer lado a lado (DD : HH : MM : SS) com separadores ":" em accent color
3. Abaixo das caixas: labels "DIAS | HORAS | MIN | SEG" pequenos
4. Lower 25%: subheadline com benefício ("30% OFF APENAS AO VIVO")
5. Bottom: CTA grande em accent color
6. Top-right: logo da marca discreto

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: headline "ACABA EM"
- 25-60%: timer em 2x2 grid (DD HH em cima, MM SS embaixo) — melhor pra altura
- 60-75%: subheadline com benefício
- 75-88%: CTA full-width
- 88-100%: logo (pode ser cortado)

**16:9 (wide — yt_masthead):** SUPORTADO. Layout horizontal: headline à esquerda (30%), timer 4 caixas centralizado (50%), CTA à direita (20%). Aproveita o espaço horizontal pra alinhar tudo em uma linha.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-urgency countdown timer ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: deep black #0A0A0A with 6% subtle grain, faint radial gradient from center, very subtle horizontal scan lines at 2% opacity for cinematic display feel
- Top 15%: headline "{HEADLINE_PT}" (e.g., "LANÇAMENTO EM" or "ÚLTIMAS HORAS DE OFERTA") in pure white #FFFFFF, Montserrat Black uppercase, 1-2 lines, centered
- Center 40%: four countdown boxes displayed in a row: {TIMER_DAYS}, {TIMER_HOURS}, {TIMER_MINUTES}, {TIMER_SECONDS} — each box is solid black #0A0A0A with 2px glowing neon border in {ACCENT_COLOR}, displaying massive white numerals in Roboto Mono Bold, separated by ":" in accent color, soft outer glow (20px blur at 50% accent opacity)
- Just below each box: small label "DIAS", "HORAS", "MIN", "SEG" in Inter SemiBold uppercase at 60% white opacity
- Lower-middle (70-80%): subheadline "{SUBHEADLINE_PT}" (e.g., "30% OFF SOMENTE NO AO VIVO") in white Montserrat Bold, centered
- Bottom 12%: solid rectangular CTA button filled with {ACCENT_COLOR}, white bold text "{CTA_TEXT}" in Montserrat Bold uppercase, slight glow beneath
- Top-right corner: small "{BRAND_NAME}" logo in white at 75% opacity

STYLE:
- Cinematic LED-display / digital countdown aesthetic (hacker movie / rocket launch countdown)
- All text elements use solid flat colors with correct spelling mandatory
- Neon glow only on timer boxes and CTA — rest of composition is restrained
- No other decorative elements, pure focus on the numbers
- Mobile-first readability, timer numerals must be legible at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Timer boxes with numerals
2. Headline
3. CTA button
4. Subheadline
5. Timer labels (DIAS/HORAS/etc)
6. Logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): headline "{HEADLINE_PT}" centered, large scale
- Middle (25-60%): timer displayed in 2x2 grid — DAYS+HOURS on top row, MIN+SEC on bottom row, each box with neon border, massive numerals
- Middle-lower (60-75%): subheadline "{SUBHEADLINE_PT}"
- Lower (75-88%): CTA button full-width with neon glow
- Bottom: brand logo (can be cropped)

Everything else (palette, neon glow aesthetic, typography) identical to base.
```

### Override 16:9 (Masthead)

```
Replace COMPOSITION with wide horizontal layout:
- Left 30%: headline "{HEADLINE_PT}" stacked, left-aligned
- Center 50%: 4 timer boxes in a horizontal row, centered vertically
- Right 20%: CTA button stacked vertically with subheadline above
- Brand logo top-right corner

Everything else (palette, glow, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `HEADLINE_PT` | sim | — | `"LANÇAMENTO EM"` / `"ÚLTIMAS HORAS DE OFERTA"` |
| `TIMER_DAYS` | sim | — | `"02"` (sempre 2 dígitos) |
| `TIMER_HOURS` | sim | — | `"14"` |
| `TIMER_MINUTES` | sim | — | `"37"` |
| `TIMER_SECONDS` | sim | — | `"58"` |
| `SUBHEADLINE_PT` | sim | — | `"30% OFF SÓ NO LANÇAMENTO"` |
| `ACCENT_COLOR` | sim | `"#DC2626"` | `"#DC2626"` (vermelho) / `"#7C3AED"` (roxo) / `"#22D3EE"` (ciano) |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"digital-urgent"` (digital-urgent/premium-launch/tech) |
| `TONE` | sim | `"high-urgency"` | `"high-urgency"` / `"cinematic"` / `"tech-launch"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"GARANTIR AGORA"` | `"COMPRAR ANTES QUE ACABE"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (urgência pura):**
```
⏰ 48 HORAS. Depois acabou.

Pré-venda do novo Longevity Complex Douravita com 30% OFF encerra quando o contador zerar.

Depois disso, preço cheio.

Link na bio ou "Comprar agora" aqui embaixo.
```

**Primary Text — Variação B (aviso firme):**
```
Eu te avisei.

A pré-venda acaba em 48h e depois o preço sobe 30%.

Se você tá em cima do muro, essa é a hora.
Compra agora ou espera 6 meses pra próxima promo.
```

**Primary Text — Variação C (comando direto):**
```
Pré-venda Douravita encerrando.

48h : 14h : 37min.

Depois acabou o desconto — não vai ter reabertura.
Passa o cartão.
```

**Título do anúncio (headline):**
- A: `Pré-venda acaba em 48h`
- B: `30% OFF só até sexta`
- C: `Última chance — contador`

## Variações A/B do Formato

1. **V1 — Vermelho pulsante crítico:** quando o timer mostra < 6 horas, trocar accent por vermelho #DC2626 mais saturado com glow mais forte. Versão de "últimas horas" comunica visceralmente urgência máxima.
2. **V2 — Timer sobre produto:** produto hero ocupa 40% do fundo com leve blur, timer sobreposto no centro em caixas semi-transparentes. Melhor para audiência que já viu o teaser e quer lembrar do que se trata.
3. **V3 — Roxo tech (sem vermelho):** substitui accent vermelho por roxo elétrico #7C3AED. Menos "retail desesperado", mais "drop tech" — indicado pra produto premium ou audiência 18-34.

## Compliance (BR)

- **CDC:** o deadline anunciado deve ser cumprido. Se o timer zera mas a oferta continua, é propaganda enganosa. Programar desativação do ad sincronizada com fim real da oferta.
- **Meta Ads:** urgência excessiva é tolerada mas evitar claim de escassez falsa ("últimas unidades" sem estoque real = reprovação). Contador de tempo é ok se for real.
- **Produto saúde (Douravita):** contador não pode estar ligado a claim terapêutico ("oferta acaba antes de você perder seus 40s" = problemático). Manter urgência em preço/lançamento, não em efeito.

## Export Specs

- Formato: PNG (preferido pelo contraste alto) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F423-{campanha}-timer-{DDHHMM}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Ícone de relógio dentro da headline (modelo gera inconsistente)
- QR code
- Logo grande da marca
- Disclaimer "*contador estático, oferta encerra em {hora-real}"
- URL / short link
- Selos regulatórios (ANVISA se saúde)

## Erros Comuns

1. **Timer desatualizado visível:** se o ad mostra "02 dias" mas faltam 10 dias reais, a urgência é diluída. Atualizar criativo a cada 24h para refletir tempo real.
2. **Números pequenos:** timer precisa ocupar ≥25% da altura do frame. Abaixo disso, o cérebro não processa como "urgência" e o formato vira headline genérico.
3. **CTA sem transacionalidade:** "Saiba mais" em timer = desperdício. CTA precisa ser de ação imediata ("Comprar agora", "Garantir antes que acabe").
