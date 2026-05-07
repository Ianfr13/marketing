---
id: F489
template_version: 2.0
name: Fundraising Goal / Progress Bar
category: Nonprofit & Social Impact
subcategory: Fundraising Campaign
industry: multi
ad_type: static
angles: [meta, progresso, prova-social, mobilizacao]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [campaign-fundraising, crowdfunding, giving-tuesday, year-end-drive]
avoid_for: [cold-audience-primeira-visita, ecom-transacional, b2b-enterprise]
event_tags: [giving-tuesday, year-end-campaign, crowdfunding-push]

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
    - { id: taboola_feed_thumbnail, reason: "Native — barra de progresso vira promocional e viola editorial" }
    - { id: taboola_feed_square,    reason: "Native — CTA de doação no criativo é reprovado" }
    - { id: taboola_midarticle,     reason: "Native — interrompe leitura editorial" }
    - { id: gdn_leaderboard,        reason: "728x90 — barra de progresso não respira" }
    - { id: gdn_mobile_banner,      reason: "320x50 — estreito demais" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: yt_shorts_cover,        reason: "Exige leitura da cifra e da barra — 0.5s do Shorts não basta" }
    - { id: fb_right_column,        reason: "Low-res — números pixelam" }
---

# Fundraising Goal / Progress Bar

Anúncio estático que mostra o progresso de uma campanha de captação — barra grande preenchida, cifra arrecadada vs meta, prazo restante + CTA de doação. Funciona em campanhas específicas (giving-tuesday, year-end, emergência contínua). Combina goal-gradient (quanto mais cheia, mais converte) com prova social acumulada.

## Psicologia

- **Goal-gradient effect:** progresso visível acelera doações — barra em 70% converte 2-3x mais que em 20%. Quanto mais perto do fim, maior a urgência percebida.
- **Prova social acumulada:** cifra grande arrecadada sinaliza "muita gente já doou, é legítimo" — reduz ceticismo do novo doador.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cor da causa saturada (verde #059669, azul #1E40AF, ou roxo #7C3AED)
- Barra preenchida: amarelo #FBBF24 (alta saturação)
- Barra track (vazio): branco 20% opacidade sobre fundo, ou cinza #E5E7EB em fundo claro
- Texto principal: branco #FFFFFF
- CTA: amarelo sobre fundo escuro, ou escuro sobre amarelo

**Tipografia:**
- Cifra arrecadada: Montserrat Black 44-56pt monospace
- Meta: Montserrat Bold 28-36pt
- Headline: Montserrat Bold 32-40pt
- Body: Inter Regular 18-22pt
- CTA: Inter SemiBold 20-24pt

**Iluminação:** flat-design predominante. Barra com stroke fino 2px branco para definição. Se houver mini-foto de beneficiário, golden hour soft como F483.

**Fundo:** cor sólida + 3% noise. Opcional: foto desfocada de contexto (cena do programa financiado) em 15% opacity.

**Saturação:** fundo saturado, barra amarela em contraste máximo, cifra em branco puro.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10%: label "{CAMPAIGN_NAME}"
2. Headline: "Já arrecadamos R$ X" em caixa alta
3. Centro: cifra GIGANTE "R$ 1.240.000" com "de R$ 2.000.000" menor abaixo
4. Barra de progresso horizontal full-width, preenchida 62% em amarelo
5. Micro-linha: "{DAYS_LEFT} dias restantes — {DONORS_COUNT} pessoas já doaram"
6. CTA base "DOAR AGORA"
7. Micro-footer: organização + propósito da campanha

**9:16 (vertical — ig_stories, fb_stories, ig_reels_cover):**
- Safe zones: top 250px, bottom 250px
- 12-22%: Label da campanha + headline
- 22-45%: Cifra grande arrecadada + "de {META}" abaixo
- 45-62%: Barra de progresso full-width
- 62-78%: "{DAYS_LEFT} dias — {DONORS_COUNT} já doaram"
- 78-92%: CTA full-width

**16:9 (wide — yt_masthead):**
- Split: barra + cifras à esquerda (60%), headline + CTA empilhados à direita (40%)

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Fundraising Goal / Progress Bar campaign ad in {ASPECT_RATIO} aspect ratio for {ORGANIZATION_NAME}.

COMPOSITION (horizontal-stacked layout):
- Background: solid saturated {CAUSE_COLOR} (forest green #059669, royal blue #1E40AF, or purple #7C3AED) with subtle 3% film grain, optional 15% opacity blurred context photo of the program behind, no banding
- Top area (8-15%): small uppercase label "{CAMPAIGN_NAME}" in Inter SemiBold white with wide letter tracking
- Below label (15-25%): short headline "{HEADLINE}" in Montserrat Bold uppercase white, 1 line
- Center-upper (25-48%): huge raised-amount figure "{CURRENCY_SYMBOL}{RAISED_AMOUNT}" in Montserrat Black monospace, solid flat white #FFFFFF, centered, with smaller "de {CURRENCY_SYMBOL}{GOAL_AMOUNT}" line directly below in Inter SemiBold at approximately half the size
- Center-middle (50-62%): horizontal progress bar occupying 90% of image width, rounded ends, track in white #FFFFFF at 20% opacity, filled portion in vivid saturated yellow #FBBF24 covering {PROGRESS_PERCENT}% from left, with thin 2px white stroke around entire bar
- Below bar (63-75%): social-proof line "{DAYS_LEFT} dias restantes — {DONORS_COUNT} pessoas já doaram" in Inter Regular 18-22pt white
- Bottom (78-92%): full-width rectangular CTA button in solid saturated yellow #FBBF24 with bold dark text "{CTA_TEXT}" in Inter SemiBold, clean typography only, no icons inside button
- Tiny footer: "{ORGANIZATION_NAME}" in small white at 80% opacity

STYLE:
- Energetic campaign momentum aesthetic, live-feeling progress
- All text elements use solid flat colors with correct spelling mandatory
- Flat design for all UI elements — bar, button, text
- Motivating but trustworthy — progress bar is factual, not manipulative
- Scroll-stopping via large raised figure + visible progress
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Raised amount figure
2. Progress bar with fill percent
3. CTA
4. Headline
5. Days-left and donor-count line
6. Campaign label and footer (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- 12-22%: Campaign label "{CAMPAIGN_NAME}" + headline "{HEADLINE}" centered
- 22-45%: Large raised amount "{CURRENCY_SYMBOL}{RAISED_AMOUNT}" centered + "de {CURRENCY_SYMBOL}{GOAL_AMOUNT}" below
- 45-62%: Progress bar full-width
- 62-78%: "{DAYS_LEFT} dias — {DONORS_COUNT} doadores" centered
- 78-92%: Full-width yellow CTA button "{CTA_TEXT}"

Everything else (style, palette, typography rules) identical to base.
```

### Override 16:9 (yt_masthead)

```
Replace COMPOSITION with horizontal split:
- Left 60% of width: "{CURRENCY_SYMBOL}{RAISED_AMOUNT}" large figure + "de {CURRENCY_SYMBOL}{GOAL_AMOUNT}" subtext + progress bar below, all vertically stacked and centered
- Right 40% of width: stacked — campaign label at top, "{HEADLINE}" headline bold, "{DAYS_LEFT} dias / {DONORS_COUNT} doadores" line, yellow CTA button at bottom

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `ORGANIZATION_NAME` | sim | — | `"Instituto Douravita"` |
| `CAMPAIGN_NAME` | sim | — | `"CAMPANHA LONGEVIDADE 55+"` |
| `HEADLINE` | sim | — | `"JUNTOS ESTAMOS QUASE LÁ"` |
| `RAISED_AMOUNT` | sim | — | `"1.240.000"` |
| `GOAL_AMOUNT` | sim | — | `"2.000.000"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `PROGRESS_PERCENT` | sim | — | `"62"` |
| `DAYS_LEFT` | sim | — | `"12"` |
| `DONORS_COUNT` | sim | — | `"3.847"` |
| `CAUSE_COLOR` | sim | `"#059669"` | `"#059669"` / `"#1E40AF"` / `"#7C3AED"` |
| `TONE` | sim | `"motivational"` | `"motivational"` / `"urgent"` / `"celebratory"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"DOAR AGORA"` | `"AJUDAR A FECHAR"` / `"ENTRAR NA META"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-cause"` | `"nonprofit-cause"` |
| `PRODUCT_STYLE` | sim | `"campaign"` | `"campaign"` / `"institutional"` / `"editorial"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (progresso explícito):**
```
R$ 1,24 mi arrecadados. 62% da meta. 12 dias restantes.

Se 3.847 pessoas já entraram na Campanha Longevidade 55+, falta só você pra fechar os 38% que restam.

Qualquer valor conta. Doar leva 1 minuto.
```

**Primary Text — Variação B (urgência):**
```
12 dias. R$ 760 mil faltando.

A Campanha Longevidade 55+ do Instituto Douravita precisa desse empurrão final pra garantir mais um ano de programas direto pra idosos.

Link na bio.
```

**Primary Text — Variação C (prova social):**
```
3.847 pessoas já estão nessa.

Falta você pra gente fechar a meta da Campanha Longevidade 55+ e garantir consultoria gratuita de suplementação pra mais 12 mil idosos em 2026.

R$ 30, R$ 50, R$ 100 — o que der.
```

**Título do anúncio (headline):**
- A: `Estamos em 62% — ajude a fechar`
- B: `12 dias pra meta — entre agora`
- C: `3.847 já doaram — falta você`

## Variações A/B do Formato

1. **V1 — Tema escuro dramático:** fundo #0F172A, barra amarela super-saturada, cifra em branco com glow. Mais cinematic, melhor para campanhas de alto ticket.
2. **V2 — Sem cifras (só barra):** remove números, mostra só barra + "Estamos quase lá!" + CTA. Menos técnico, mais emocional. Bom para audiências jovens.
3. **V3 — Foto de beneficiário ao fundo:** foto desfocada de beneficiário em 25% opacity atrás dos números. Mais emocional + contexto.

## Compliance (BR)

- **CDC + MP-OSCIP:** cifra arrecadada deve ser auditável e atualizada. Barra estagnada em 62% há semanas quebra confiança.
- **Meta Ads:** campanha de doação exige página categorizada como Non-Profit com CNPJ OSCIP/OS verificado.
- **LGPD:** contador de doadores ("3.847 pessoas") não pode identificar nominalmente sem consentimento.

## Export Specs

- Formato: PNG (preserva nitidez da barra e cifra) ou JPG 94% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F489-{org-slug}-{campanha-slug}-{percent}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Ícone/seta dentro do botão CTA
- QR code para página de doação
- Logo da organização em miniatura
- Termos legais / dedutibilidade fiscal em fonte pequena
- URL / short link
- Selos OSCIP / GuideStar
- Barra dinâmica (render via JS/API na LP — imagem estática precisa ser atualizada diariamente)

## Erros Comuns

1. **Barra estagnada por dias:** audiência percebe que "nada move" e ad vira anti-conversão. Atualizar imagem a cada 48-72h com cifra nova.
2. **Meta baixa e já atingida:** mostrar 98% ou 105% reduz urgência — ninguém doa para algo que "já foi". Definir metas ambiciosas ou abrir nova meta.
3. **CTA de descoberta em BOFU:** "Saiba mais" quebra a lógica da barra prestes a fechar. Usar verbos de fechamento: "Ajudar a fechar", "Doar agora", "Entrar na meta".
