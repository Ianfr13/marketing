---
id: F184
template_version: 2.0
name: Download Counter / Social Proof
category: Mobile Apps & Games
subcategory: Social Proof & Momentum
industry: tech
ad_type: static
angles: [prova-social, escala, fomo, tendencia]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [app-install, social-proof-broad, authority-transfer, momentum-push]
avoid_for: [nicho-pequeno-b2b, premium-luxo-exclusive, hot-retargeting-direct]
event_tags: [milestone-downloads, trending, viral-push, launch-momentum]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: horizontal }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350" }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
    - { id: gdn_billboard,       name: "GDN Billboard",          aspect: "16:9", pixels: "970x250" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — número grande + app icon é ad-like" }
    - { id: taboola_feed_square,    reason: "Native — promo editorial rejeitada" }
    - { id: taboola_midarticle,     reason: "Native — editorial rejeita counter" }
    - { id: gdn_leaderboard,        reason: "728x90 — número + ícone não cabem" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: gdn_large_mobile,       reason: "320x100 — espaço insuficiente" }
    - { id: fb_right_column,        reason: "Low-res — contador perde pixels" }
---

# Download Counter / Social Proof

Anúncio estático com o contador de downloads como elemento dominante — "+1.000.000 downloads" ou "+500.000 instalações". Acompanha ícone do app e frase de social proof. Usar para milestones de downloads, campanhas de momentum, ou cold outreach onde escala é o argumento.

## Psicologia

- **Efeito bandwagon:** "1 milhão já baixou" sinaliza que baixar é a ação "normal" — reduz fricção de first-user syndrome.
- **Heurística do grande número:** números com muitos zeros são processados como autoridade antes do raciocínio explícito.

## Visual DNA

**Paleta (uso exato):**
- Fundo: brand color saturada OU gradient duotone (azul→roxo, verde→ciano) OU preto premium
- Contador: branco puro (#FFFFFF) ou gradient neon (#00D9FF → #7C3AED)
- Ícone do app: render fiel, floating
- Sublinha ("DOWNLOADS" / "INSTALAÇÕES"): branco 70% ou accent color
- CTA: brand color contrastante

**Tipografia:**
- Contador: Inter Display Black 180-240pt (elemento dominante absoluto)
- Unidade/sufixo (MI, K, +): mesma família 50% do tamanho
- Label: Inter Medium caixa alta 16pt tracking +6%
- Headline: Inter Bold 36pt
- CTA: Inter Semibold caixa alta 20pt

**Iluminação do ícone do app:** floating, soft shadow a 90°, blur 32px, opacity 15%. Ícone com squircle radius correto (iOS 22.37% / Android 17%).

**Fundo:** gradient duotone ou solid brand. Adicionar 3% grain. Pode ter leve glow radial atrás do contador (60px blur, 15% opacity) para dar peso tipográfico.

**Tratamento do número:** peso ultra-bold, tracking apertado (-1% a -2%). Se usar gradient, direção 135° do canto superior esquerdo.

## Layout por Aspect Ratio

**1:1 (horizontal — ig_explore, fb_marketplace) — RECOMMENDED:**
1. Topo (0-18%): Label pequena caixa alta ("JÁ INSTALARAM") + ícone do app pequeno à esquerda
2. Centro (18-70%): Contador gigante dominante ("1.000.000+")
3. 70-80%: Headline curta ("o app que virou hábito")
4. 80-92%: CTA pill
5. 92-100%: Disponibilidade ("iOS e Android")

**4:5 (horizontal — ig_feed, fb_feed):**
- Mesma estrutura do 1:1 com mais altura para o label/header no topo

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 15-25%: Ícone do app + label "JÁ INSTALARAM"
- 25-70%: Contador dominante centralizado
- 70-82%: Headline em 2 linhas
- 82-92%: CTA pill
- 92-100%: Disponibilidade

**16:9 (wide — yt_masthead, gdn_billboard):** SUPORTADO. Contador à esquerda (60%), ícone + headline + CTA empilhados à direita (40%). Ideal para billboards de momentum.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Download Counter / Social Proof ad in {ASPECT_RATIO} aspect ratio for {APP_NAME}.

COMPOSITION (counter-dominant layout):
- Background: smooth duotone gradient from {BG_COLOR_1} to {BG_COLOR_2} at 135 degrees, 3% film grain, no banding
- Top (8-18%): small uppercase label "{COUNTER_LABEL}" in Inter Medium with +6% tracking, color #FFFFFF 80% opacity, plus tiny app icon placeholder to its left at 48px size
- Center (20-70%): massive counter "{COUNTER_VALUE}{COUNTER_SUFFIX}" in Inter Display Black ultra-bold at 200pt, color #FFFFFF or linear gradient from {ACCENT_1} to {ACCENT_2} at 135 degrees, tracking -1%, perfectly centered, subtle radial glow behind at 15% opacity in {ACCENT_1}
- 72-82%: headline "{HEADLINE}" in Inter Bold 32pt, white, max 7 words, centered
- 84-92%: solid pill CTA "{CTA_TEXT}" with {CTA_FILL_COLOR} background, bold uppercase white text
- 93-100%: small availability "{AVAILABILITY}" in white 70% opacity centered

STYLE:
- Momentum/social-proof aesthetic, think Duolingo / Spotify milestone cards
- Counter is the hero; everything else subordinate
- Typography-first composition
- All text with correct spelling mandatory
- Mobile-first legibility, counter readable at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Hero counter
2. Counter label
3. Headline
4. CTA button
5. Availability

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-25%: App icon centered + label below
- 25-70%: Counter dominant, even larger proportionally (45% of height)
- 70-82%: Headline in 2 lines
- 82-92%: CTA pill full-width
- 92-100%: Availability

Keep duotone gradient, glow, typography identical to base.
```

### Override 16:9 (Masthead / Billboard)

```
Replace COMPOSITION with two-column wide layout:
- Left (0-60% width): Counter huge, vertical-centered
- Right (60-100% width): stacked — app icon (top), label, headline, CTA button, availability (bottom)
- Thin vertical divider line at 20% opacity in accent color between columns

Keep palette and typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"app"` (app / mobile-game / saas) |
| `PRODUCT_STYLE` | sim | `"modern"` | `"modern"` / `"premium"` / `"playful"` |
| `COUNTER_VALUE` | sim | — | `"500.000"` |
| `COUNTER_SUFFIX` | não | `"+"` | `"+"` / `"MI+"` / `"K+"` |
| `COUNTER_LABEL` | sim | — | `"PESSOAS 55+ JÁ USAM"` |
| `HEADLINE` | sim | — | `"O app de suplementos que virou hábito"` |
| `CTA_TEXT` | sim | `"BAIXAR GRÁTIS"` | `"BAIXAR AGORA"` |
| `AVAILABILITY` | não | `"iOS e Android — grátis"` | `"iOS e Android"` |
| `BG_COLOR_1` | não | `"#6366F1"` | brand primary |
| `BG_COLOR_2` | não | `"#EC4899"` | brand secondary |
| `ACCENT_1` | não | `"#00D9FF"` | `"#FBBF24"` |
| `ACCENT_2` | não | `"#7C3AED"` | `"#EC4899"` |
| `CTA_FILL_COLOR` | não | `"#FFFFFF"` | `"#0A0A0A"` |
| `TONE` | sim | `"proud"` | `"proud"` / `"confident"` / `"exciting"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (momentum):**
```
+500 mil brasileiros acima dos 55 já baixaram o app Douravita.

E não é pra virar tendência — é porque funciona: você pede a creatina, acompanha a entrega, e nunca mais fica sem.

Grátis. iOS e Android.
```

**Primary Text — Variação B (comunidade):**
```
Meio milhão de pessoas acima dos 55 no mesmo app.

Se você tá pensando em começar a tomar creatina e quer fazer do jeito fácil (receber em casa, ter assistência), o Douravita é onde elas estão.

Link.
```

**Primary Text — Variação C (conservadora):**
```
500 mil downloads. 12 mil avaliações. 4.9 de média.

A gente prefere falar com números. Se fizerem sentido pra você, tá lá pra baixar — grátis.
```

**Título do anúncio (headline):**
- A: `+500 mil downloads`
- B: `O app de longevidade 55+`
- C: `Grátis — iOS e Android`

## Variações A/B do Formato

1. **V1 — Vertical Neon:** fundo preto #0A0A0A, contador em neon #00D9FF com glow mais pronunciado. Estética "momentum startup".
2. **V2 — Ícone Hero:** trocar peso: ícone do app grande no topo e contador menor embaixo. Útil quando o brand icon é mais reconhecível que o número.
3. **V3 — Ticker Style:** contador com estética de painel digital (fonte monoespaçada, pequenos LEDs atrás). Traz sensação de tempo real, aumenta engajamento.

## Compliance (BR)

- **CDC Art. 37:** contador precisa ser verdadeiro. Publicar "1 MI" com 400 mil reais é propaganda enganosa.
- **Meta Ads:** contadores não batem em policy, mas claim de "o melhor" / "nº 1" exigem fonte comprovável.
- **Saúde (Douravita):** counter pode ser de usuários/downloads, mas NÃO de resultado clínico sem estudo.

## Export Specs

- Formato: PNG (contador crisp) preferível; JPG 90% aceitável (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F184-{app-slug}-counter-{valor}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo / ícone do app real em SVG
- Badges App Store / Google Play oficiais
- QR code
- Fine print de fonte ("*dados atualizados em Abr/2026")
- URL / short link
- Selos LGPD

## Erros Comuns

1. **Número pequeno percebido:** "5.000 downloads" num mercado onde concorrentes têm milhões parece fraco. Usar % ou comparação relativa ("crescimento 300%").
2. **Sem contexto:** "1.000.000" sozinho é abstrato. Contexto ("pessoas 55+", "usuários ativos diários") multiplica o efeito.
3. **Dado velho:** manter ad 6 meses com contador antigo queima credibilidade quando usuários vão baixar e virem número menor na store. Atualizar.
