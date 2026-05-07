---
id: F483
template_version: 2.0
name: Monthly Giving / Recurring Donation
category: Nonprofit & Social Impact
subcategory: Recurring Donation Acquisition
industry: multi
ad_type: static
angles: [impacto-sustentado, compromisso, causa, pertencimento]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [lead-gen, recurring-revenue, nonprofit-fundraising, community-building]
avoid_for: [cold-audience, ecom-transacional, b2b-enterprise, humor-playful]
event_tags: [giving-tuesday, year-end-giving, monthly-donor-drive]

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
    - { id: taboola_feed_thumbnail, reason: "Pedido explícito de doação quebra tom editorial" }
    - { id: taboola_midarticle,     reason: "Native — CTA no criativo é reprovado" }
    - { id: yt_masthead,            reason: "16:9 dilui foco humano vertical" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para foto + valor + CTA" }
    - { id: gdn_mobile_banner,      reason: "320x50 — estreito" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: yt_shorts_cover,        reason: "Doação exige leitura > 2s, Shorts cover tem < 1s" }
    - { id: fb_right_column,        reason: "Low-res — rosto humano pixela" }
---

# Monthly Giving / Recurring Donation

Anúncio estático que recruta doadores recorrentes mensais — apresenta o valor da contribuição ("R$ 30/mês"), o impacto concreto que ela gera ("alimenta 1 criança por mês") e um CTA de assinatura de doação. Foco em compromisso sustentável, não em campanha one-shot.

## Psicologia

- **Consistência e compromisso:** assinaturas mensais acionam o viés de consistência — uma vez acordado, manter é mais fácil que cancelar.
- **Impacto tangível ancorado:** converter R$ em unidade concreta ("1 criança alimentada") reduz abstração e aumenta conversão em 3x (research de behavioral giving).

## Visual DNA

**Paleta (uso exato):**
- Fundo: cor calorosa da causa — laranja-terra #EA580C, verde-oliva #65A30D ou azul-confiança #1E40AF
- Texto principal: branco #FFFFFF
- Valor da doação destacado: amarelo #FBBF24 ou branco sobre retângulo de destaque
- CTA: branco sobre cor saturada, ou cor-accent sobre fundo neutro

**Tipografia:**
- Valor "R$ 30/mês": Montserrat Black 48-60pt
- Headline: Montserrat Bold 32-40pt
- Body/impacto: Inter Regular 18-22pt
- CTA: Inter SemiBold 20-24pt

**Iluminação do hero humano (se presente):** golden hour natural light, soft diffused, calor humano. Drop shadow mínimo (15px, 20% opacity). Rostos reais > ilustração para conversão.

**Fundo:** cor sólida da causa + 3% noise. Opcional: sobreposição sutil de foto desfocada 20% opacity para contexto da causa.

**Saturação:** fundo saturado, valor em alta contraste, rosto humano com tons naturais (sem filtro excessivo).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10%: micro-label "SEJA DOADOR MENSAL" em caixa alta
2. Hero humano/criança/beneficiário à esquerda (40% da largura), golden hour light
3. Direita-centro: valor GIGANTE "R$ 30/mês" em amarelo ou branco destacado
4. Abaixo do valor: frase de impacto "alimenta 1 criança por mês"
5. Headline curta acima ou abaixo: "Seu compromisso muda uma vida"
6. Base: CTA retangular "SER DOADOR MENSAL"
7. Micro-footer: logo da organização + selo de transparência

**9:16 (vertical — ig_stories, fb_stories, ig_reels_cover):**
- Safe zones: top 250px, bottom 250px
- 12-22%: Micro-label
- 22-55%: Hero humano/beneficiário centralizado
- 55-72%: Valor grande + frase de impacto
- 72-82%: Headline compromisso
- 82-92%: CTA full-width

**16:9:** NÃO SUPORTADO. Formato depende de verticalidade humana + valor. Usar F488 (Transparency Horizontal) para wide institucional.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Monthly Giving / Recurring Donation ad in {ASPECT_RATIO} aspect ratio for {ORGANIZATION_NAME}.

COMPOSITION (horizontal layout):
- Background: solid warm saturated {CAUSE_COLOR} (earthy orange #EA580C, olive green #65A30D, or trust blue #1E40AF) with subtle 3% film grain, optional 20% opacity desaturated cause-context photo overlay, no banding
- Top area (8-15%): small uppercase micro-label "{RECRUITMENT_LABEL}" in Inter SemiBold with wide letter tracking, white #FFFFFF
- Left-center (40% width): photorealistic portrait of {BENEFICIARY_HERO_VISUAL}, golden hour natural lighting with soft diffused warmth, authentic non-staged expression, minimal drop shadow 15px 20% opacity, genuine humanitarian documentary aesthetic
- Right-center upper: huge donation value "{CURRENCY_SYMBOL}{MONTHLY_AMOUNT}/mês" in Montserrat Black, solid saturated yellow #FBBF24 text or white text on a highlighted rectangle, occupying ~35% of image height
- Right-center lower: impact statement "{IMPACT_STATEMENT}" in Inter Regular 18-22pt white, explaining what the amount funds
- Bottom center: rectangular CTA button in white #FFFFFF (on colored bg) or solid cause color (on white bg) with contrasting bold text "{CTA_TEXT}" in Inter SemiBold, clean typography only, no icons inside button
- Tiny footer: "{ORGANIZATION_NAME}" logo text small in white at 80% opacity

STYLE:
- Authentic documentary humanitarian aesthetic, warm and honest
- All text elements use solid flat colors with correct spelling mandatory
- Only the human portrait has natural lighting — all UI elements are flat
- Dignified portrayal — no exploitative "poverty porn" imagery, subject must look empowered
- Scroll-stopping via human connection + concrete value
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Monthly value
2. Beneficiary portrait
3. Impact statement
4. CTA
5. Recruitment label
6. Organization footer (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- 12-22%: Recruitment label "{RECRUITMENT_LABEL}" centered uppercase
- 22-55%: Beneficiary portrait centered and enlarged with golden hour lighting
- 55-72%: Large monthly value "{CURRENCY_SYMBOL}{MONTHLY_AMOUNT}/mês" centered + impact statement below
- 72-82%: Commitment headline "{HEADLINE}" centered
- 82-92%: Full-width CTA button "{CTA_TEXT}"

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `ORGANIZATION_NAME` | sim | — | `"Instituto Douravita"` |
| `BENEFICIARY_HERO_VISUAL` | sim | — | `"elderly Brazilian woman 65+, warm smile, natural background, documentary portrait"` |
| `MONTHLY_AMOUNT` | sim | — | `"30"` / `"50"` / `"100"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `IMPACT_STATEMENT` | sim | — | `"Financia 3 horas de consultoria de longevidade para 1 idoso por mês"` |
| `RECRUITMENT_LABEL` | sim | `"SEJA DOADOR MENSAL"` | `"VIRE DOADOR RECORRENTE"` |
| `HEADLINE` | sim | — | `"SEU COMPROMISSO MUDA\nUMA VIDA TODO MÊS"` |
| `CAUSE_COLOR` | sim | `"#EA580C"` | `"#EA580C"` / `"#65A30D"` / `"#1E40AF"` |
| `TONE` | sim | `"warm"` | `"warm"` / `"urgent"` / `"dignified"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"SER DOADOR MENSAL"` | `"ASSINAR DOAÇÃO"` / `"COMEÇAR HOJE"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-cause"` | `"nonprofit-cause"` |
| `PRODUCT_STYLE` | sim | `"documentary"` | `"documentary"` / `"editorial"` / `"modern"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (impacto concreto):**
```
R$ 30 por mês = 1 consultoria de longevidade gratuita para 1 idoso 55+.

Não é doação única que resolve — é o compromisso mensal que muda vidas todo mês.

Vira doador recorrente do Instituto Douravita.
```

**Primary Text — Variação B (pertencimento):**
```
Maria, 65 anos. Descobriu o papel da creatina na saúde dela graças a uma consulta gratuita do nosso instituto.

R$ 30/mês mantém uma consulta como a dela acontecendo pra mais gente.

Bora junto?
```

**Primary Text — Variação C (urgência sustentada):**
```
Toda doação única acaba. Todo doador mensal muda o jogo.

R$ 30/mês. 3 minutos pra assinar. Impacto real enquanto você assina o Netflix.
```

**Título do anúncio (headline):**
- A: `R$ 30/mês muda uma vida`
- B: `Seja doador mensal`
- C: `Compromisso que transforma`

## Variações A/B do Formato

1. **V1 — Sem rosto (mais neutro):** substitui portrait por ilustração flat da cena (casa, mãos, planta). Menos emocional, melhor para audiências cínicas/jovens.
2. **V2 — Múltiplos tiers:** mostra 3 valores (R$ 30 / R$ 50 / R$ 100) com impacto escalonado. Bom em campanhas de ponta-a-ponta.
3. **V3 — Fundo escuro sóbrio:** fundo #0F172A, hero com luz dramática, tipografia clara elegante. Tom "premium cause" — funciona bem para doadores com maior ticket.

## Compliance (BR)

- **Lei 9.790 (OSCIP) + MP 2.200-2:** doação mensal requer meio de pagamento autenticado (cartão recorrente, débito autorizado). Incluir nota rodapé "cancelável a qualquer momento".
- **Meta Ads:** conta da página deve estar na categoria "Non-Profit" com comprovação de CNPJ OSCIP/OS para aprovação de campanhas de doação.
- **Uso de imagem de beneficiário:** consentimento assinado obrigatório; evitar retratos de menores sem autorização dos pais.

## Export Specs

- Formato: PNG (preserva nitidez de retrato) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F483-{org-slug}-{valor}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Ícone/seta dentro do botão CTA
- QR code para doação recorrente
- Logo OSCIP / selos de transparência (GuideStar, IDIS)
- Termos de cancelamento em fonte pequena
- URL / short link
- CNPJ + selo de imposto de renda dedutível

## Erros Comuns

1. **Retrato exploratório:** imagem de beneficiário em sofrimento visível reduz conversão atual (-40% em BR) e viola ética. Mostrar dignidade + empoderamento.
2. **Valor alto por default:** "R$ 100/mês" assusta cold. Começar com R$ 30 e oferecer upgrade pós-conversão.
3. **CTA genérico "Doe":** formato é recorrente, não one-shot. Usar "Ser doador mensal", "Assinar doação" para setar expectativa.
