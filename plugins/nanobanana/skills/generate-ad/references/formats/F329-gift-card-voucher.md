---
id: F329
template_version: 2.0
name: Gift Card / Voucher
category: E-Commerce & DTC
subcategory: Gifting & Vouchers
industry: multi
ad_type: static
angles: [presente, gifting, ticket-valor, sazonalidade-festiva]
funnel_stages: [tofu, mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [gifting, dia-das-maes, natal, aniversario, b2b-incentivos]
avoid_for: [urgencia-extrema, commodity-baixo-ticket]
event_tags: [natal, dia-das-maes, dia-dos-pais, black-friday, casamento, aniversario]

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
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native 16:9 — vale-presente com preço explícito parece retail" }
    - { id: taboola_midarticle,     reason: "Native — CTA forte quebra o tom editorial" }
    - { id: yt_masthead,            reason: "16:9 não acomoda o vale-presente como hero vertical" }
    - { id: gdn_leaderboard,        reason: "728x90 — vale não reduz com legibilidade do valor" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — mesma limitação" }
---

# Gift Card / Voucher

Anúncio estático que apresenta um vale-presente digital ou físico como produto principal — usa o gatilho de "presente certo para quem você não sabe o que dar". Ideal para datas comemorativas, B2B (incentivos corporativos) e extensão de ticket para comprador recorrente.

## Psicologia

- **Solução para indecisão:** o vale resolve a ansiedade de "e se ela não gostar?" — transfere a escolha final para o destinatário sem perder o gesto.
- **Ancoragem de valor explícita:** o valor impresso no cartão (R$ 100, R$ 250) comunica "este é o preço do presente" — serve como referência mental de generosidade.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente festivo — bordô (#7F1D1D) → dourado (#C9A227) para Natal; rosa (#EC4899) → coral (#F97316) para Dia das Mães; bege cálido (#F5E6D3) → crema (#E8DFC9) para gifting neutro
- Vale: dourado metalizado (#C9A227) com traço escuro (#8A6F17), ou preto foil (#1F2937) com dourado embossed
- Texto no vale: branco #FFFFFF ou dourado
- Valor (R$): branco ultra-bold ou dourado realçado
- CTA: preto sólido ou dourado, dependendo do fundo
- Acento festivo: branco neve, estrela dourada, fitas

**Tipografia:**
- Valor (R$): Anton ou Impact ultra-bold condensado
- "VALE-PRESENTE": Playfair Display Bold (serif transmite presente formal)
- Nome da marca no vale: Playfair Display Black
- Body: Inter SemiBold

**Iluminação:** vale com especular highlight sutil borda superior-esquerda (foil metálico). Rotação 10-12° eixo Y — dinâmica. Pode haver elementos de confete/neve/pétalas ao redor a 30% blur simulando profundidade de campo.

**Shadow do vale:** ângulo 135°, blur 25px, preto 35% — vale "flutua" sobre fundo festivo.

**Fundo:** textura sutil (3-5% noise) + bokeh festivo em tons do gradiente.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal):**
1. Top: ocasião em tagline elegante ("PARA QUEM IMPORTA NO NATAL")
2. Centro: vale hero rotacionado 10° (60% largura) com "VALE-PRESENTE DOURAVITA" + valor + validade
3. Elementos festivos flutuantes: confete, folhas, presentes pequenos, estrelas (a depender da ocasião)
4. Right: 2-3 bullets de features ("Envio por email", "Sem prazo curto de validade", "Trocável por qualquer produto")
5. Bottom: CTA + microcopy legal

**9:16 (vertical):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-25%): Ocasião + headline
- 25-60%: Vale hero centralizado gigante (75% largura), rotacionado 8° eixo Y
- 60-80%: Bullets empilhados + valor dominante
- 80-90%: CTA full-width
- 90-100%: Microcopy

**16:9:** NÃO SUPORTADO. Vale como hero verticalizado não traduz em wide. Usar layout banner dedicado se precisar 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Gift Card Voucher ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}, occasion "{OCCASION_LABEL}".

COMPOSITION (horizontal festive layout):
- Background: rich gradient from {PRIMARY_BG_HEX} to {SECONDARY_BG_HEX} with soft festive bokeh lights in upper corners, 4% grain, subtle {FESTIVE_PARTICLE_DESCRIPTION} floating across frame (e.g., falling snow, rose petals, confetti) at 30% blur simulating depth of field
- Top 15% area: occasion tagline "{OCCASION_TAGLINE}" in Playfair Display Italic, {TAGLINE_COLOR_HEX}, centered
- Center (60% width): hero gift card — credit-card-sized rectangle with metallic gold #C9A227 surface and darker gold #8A6F17 trace, embossed brand name "{BRAND_NAME}" in Playfair Display Black top-left, massive value "{VOUCHER_VALUE}" in Anton ultra-bold white centered on the card (occupying 45% of card height), small text "VALE-PRESENTE" below in Montserrat SemiBold white, validity line "{VALIDITY_TEXT}" bottom-right in small caps white 70% opacity, specular highlight on top-left edge simulating metal foil reflection, card rotated 10 degrees Y-axis, drop shadow at 135 degrees 25px blur 35% opacity
- Center-right: vertical list of 3 feature rows "{FEATURE_1}", "{FEATURE_2}", "{FEATURE_3}" in Inter SemiBold white with minimal icons
- Bottom: rectangular CTA button in {CTA_COLOR} with {CTA_TEXT_COLOR} bold text "{CTA_TEXT}"
- Below CTA: microcopy "{LEGAL_MICROCOPY}" in 9pt {MICROCOPY_COLOR}

STYLE:
- Warm festive premium commercial design, gifting atmosphere
- Solid flat text except for the card which has metallic rendering with specular highlight
- Correct spelling mandatory, value number ultra-crisp and prominent
- Scroll-stopping via the gold card against festive gradient backdrop
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Gift card with value
2. Occasion tagline
3. Three feature bullets
4. CTA
5. Festive particles (can be cropped)
6. Legal microcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Occasion tagline + headline centered
- Middle-upper (25-60%): Gift card hero centered, 75% canvas width, rotated 8 degrees Y-axis
- Middle-lower (60-80%): Three features stacked vertically, value prominent
- Lower (80-90%): CTA button full-width
- Bottom (90-100%): Legal microcopy

Everything else (palette, metallic card rendering, festive particles) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"DOURAVITA"` |
| `OCCASION_LABEL` | sim | — | `"Natal"` / `"Dia das Mães"` / `"Aniversário"` |
| `OCCASION_TAGLINE` | sim | — | `"Para quem importa neste Natal"` |
| `VOUCHER_VALUE` | sim | — | `"R$ 250"` |
| `VALIDITY_TEXT` | sim | `"Validade 12 meses"` | `"Sem prazo apertado"` |
| `PRIMARY_BG_HEX` | sim | — | `"#7F1D1D"` (bordô natal) |
| `SECONDARY_BG_HEX` | sim | — | `"#C9A227"` (dourado) |
| `FESTIVE_PARTICLE_DESCRIPTION` | sim | — | `"soft snow flakes"` / `"rose petals"` / `"gold confetti"` |
| `TAGLINE_COLOR_HEX` | sim | — | `"#FFFFFF"` |
| `FEATURE_1` | sim | — | `"Envio por email em minutos"` |
| `FEATURE_2` | sim | — | `"Válido para qualquer produto"` |
| `FEATURE_3` | sim | — | `"Destinatário escolhe quando usar"` |
| `CTA_COLOR` | sim | `"#C9A227"` | `"#000000"` |
| `CTA_TEXT_COLOR` | sim | — | `"#000000"` / `"#FFFFFF"` |
| `CTA_TEXT` | não | `"PRESENTEAR AGORA"` | `"ENVIAR VALE"` |
| `LEGAL_MICROCOPY` | sim | — | `"Validade 12 meses. Envio instantâneo por email."` |
| `MICROCOPY_COLOR` | sim | — | `"#FEF3C7"` |
| `PRODUCT_CATEGORY` | sim | — | `"gift-card"` |
| `PRODUCT_STYLE` | sim | `"festive-premium"` | `"festive-premium"` / `"neutral-warm"` / `"corporate"` |
| `TONE` | sim | `"warm-festive"` | `"warm-festive"` / `"elegant"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (emocional):**
```
Ela cuidou da saúde de todo mundo por décadas. Agora é a vez dela escolher o que faz bem pra ela.

Vale-presente Douravita — R$ 250, válido pra qualquer produto da linha. Ela monta a rotina que quiser.

Envio por email. Chega na hora certa.
```

**Primary Text — Variação B (praticidade):**
```
Não sabe o que dar? O vale-presente Douravita resolve.

R$ 250 de crédito, sem pressa pra usar (validade 12 meses), para qualquer produto da linha: multivitamínico, creatina, colágeno, magnésio.

Ela escolhe. Você acerta.
```

**Primary Text — Variação C (direta):**
```
Vale-presente Douravita — R$ 250.
Envio por email, validade de 12 meses.
Ela escolhe o que faz bem pra ela.

Clica e presenteia.
```

**Título do anúncio (headline):**
- A: `R$ 250 de Douravita para ela`
- B: `Vale-presente que não erra`
- C: `O presente que ela vai usar`

## Variações A/B do Formato

1. **V1 — Multi-Valor:** mostra 3 cartões lado a lado com valores diferentes (R$ 100, R$ 250, R$ 500). Ancora de valor + flexibilidade para bolso do comprador.
2. **V2 — Personalizável:** cartão com espaço para nome do destinatário e mensagem customizada. Aumenta conversão em data comemorativa em +30%.
3. **V3 — Dark Corporate:** fundo navy #0F172A + vale preto foil. Percebido como "incentivo corporativo" — ideal para B2B gifting.

## Compliance (BR)

- **CDC Art. 30-35:** validade do vale deve estar clara — prazos inferiores a 30 dias podem ser questionados. Mínimo recomendado: 6 meses, preferível 12.
- **Regulação SPB (pagamentos):** vale-presente ≥ R$ 1.000 pode ser enquadrado como "instrumento de pagamento" — cuidado com valores altos sem estrutura formal.
- **Meta Ads:** imagens de cartão com aparência de cartão de crédito/débito bancário podem ser reprovadas — manter design que leia claramente como "vale" ou "gift card".
- **Tributário:** vale-presente gera obrigação fiscal no momento do resgate, não da venda — conversar com contador antes de lançar formalmente.

## Export Specs

- Formato: PNG (foil metalizado + texto fino exige sem compressão)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F329-{marca}-vale-{valor}-{ocasiao}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Ícones vetorizados dos features
- Logo Douravita em alta
- QR code para comprar direto
- URL curta de presente
- Legal completo
- Caixa de presente ou embalagem física (se houver versão física)

## Erros Comuns

1. **Valor discreto demais no cartão:** o valor é o produto — precisa ocupar 40%+ da altura do cartão. Valor pequeno é "presente genérico", valor grande é "presente generoso".
2. **Sem ocasião clara:** vale-presente genérico sem data/motivação tem CTR 40% menor que voucher com ocasião específica. Amarrar a uma data.
3. **Validade curta ou ambígua:** "use logo" mata o trigger emocional do gifting — o destinatário precisa sentir que tem espaço pra usar quando quiser. Mínimo 12 meses.
