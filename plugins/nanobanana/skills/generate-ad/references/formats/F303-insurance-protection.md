---
id: F303
template_version: 2.0
name: Insurance / Protection
category: Finance
subcategory: Insurance
industry: finance
ad_type: static
angles:
- reducao-risco
- protecao
- familia
- tranquilidade
funnel_stages:
- tofu
- mofu
funnel_stage_primary: bofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- conversao-direta
- retargeting
avoid_for:
- hype-audience
- premium-luxo
event_tags:
- tax-season
- new-year-planning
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
  - id: taboola_feed_thumbnail
    name: Taboola Feed
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1920x1080
  unsupported:
  - id: gdn_mobile_banner
    reason: 320x50 sem espaço para hierarquia proteção + valor
template_color_defaults:
  BG_PRIMARY: '#1E3A8A'
  BG_SECONDARY: '#3B82F6'
  ACCENT: '#22C55E'
  CTA_TEXT: '#FFFFFF'
---

# Insurance / Protection

Anúncio estático de seguro (vida, residencial, auto, saúde) com foco em proteção tangível. Objeto protegido (casa, família, carro) + escudo/guarda-chuva + valor de cobertura. TOFU/MOFU para captura de lead de seguros.

## Psicologia

- **Aversão à perda:** mostrar o que pode ser perdido (casa, família) ativa resposta emocional mais forte que mostrar benefício.
- **Escudo/guarda-chuva como metáfora universal:** símbolo visual reconhecido pré-atenção — valor institucional sem precisar ler.

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul-confiança (#1E3A8A) ou gradiente (#1E3A8A → #3B82F6)
- Destaque: verde-proteção (#22C55E) para valor coberto
- Texto: branco puro (#FFFFFF)
- Accent-escudo: dourado (#F59E0B) ou branco
- Cinza-subtexto: #CBD5E1

**Tipografia:**
- Headline: Montserrat Bold 40pt caixa alta
- Valor cobertura: Anton Black numérico
- Body: Inter Regular 18pt
- CTA: Montserrat SemiBold 22pt

**Iluminação:** ilustração semi-realista da família/casa com luz suave morning-key 45°. Escudo/guarda-chuva como overlay vetorial com leve glow branco.

**Fundo:** gradiente suave + noise 3%. Pattern de linhas concêntricas 5% opacity simulando "ondas de proteção".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**
1. Centro: ilustração/foto semi-realista do objeto protegido (família, casa, carro)
2. Overlay: escudo vetorial branco com checkmark verde no centro (50% width, 40% opacity ao redor do objeto)
3. Top-left: headline "{HEADLINE}" 2 linhas
4. Top-right: valor cobertura "{CURRENCY}{COVERAGE_VALUE}" em verde
5. Rodapé: CTA + "a partir de {MONTHLY_PRICE}/mês"
6. Tag: "{INSURER_NAME} - SUSEP {SUSEP_CODE}"

**9:16 (vertical — ig_stories, fb_stories):**
- Top 15-25%: headline
- 25-60%: objeto protegido + escudo overlay
- 60-75%: valor + monthly price
- 75-90%: CTA
- 90-100%: SUSEP tag

**16:9 (yt_masthead, taboola):** SUPORTADO. Objeto protegido + escudo à esquerda; headline + valor + CTA à direita. Funciona em native (Taboola) por ter feel institucional.

## Prompt Template Nano Banana Pro

### Base (1:1 e 4:5)

```nano-banana-template
Create an insurance protection ad in {ASPECT_RATIO} aspect ratio for {INSURER_NAME}.

COMPOSITION (horizontal layout):
- Background: deep trust blue gradient from {BG_PRIMARY} to {BG_SECONDARY}, concentric wave lines at 5% opacity suggesting protective ripples, 3% noise
- Center: semi-realistic warm illustration of {PROTECTED_OBJECT} (e.g. a family of four smiling, a cozy house, a car), soft morning key light at 45 degrees
- Overlay on top of object: translucent white shield vector with subtle glow, green checkmark {ACCENT} inside shield, shield at 40% opacity so object is visible through it
- Top-left: headline "{HEADLINE}" in white Montserrat Bold uppercase, 2 lines max
- Top-right: coverage value "{CURRENCY_SYMBOL}{COVERAGE_VALUE}" in {ACCENT} bold numerals, with small white label "coberto" below
- Bottom strip: white CTA button with navy text "{CTA_TEXT}", below it small text "a partir de {CURRENCY_SYMBOL}{MONTHLY_PRICE}/mês"
- Bottom-right small tag: "{INSURER_NAME} - SUSEP {SUSEP_CODE}"

STYLE:
- Reassuring institutional aesthetic, warm but sober, family-safe imagery
- Shield is semi-transparent overlay, not cartoonish
- All text solid flat, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Protected object (family/home/car)
2. Shield overlay
3. Headline
4. Coverage value
5. CTA
6. SUSEP tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 15-25%: Headline centered
- 25-60%: Protected object illustration + shield overlay centered
- 60-75%: Coverage value + monthly price
- 75-90%: White CTA button
- 90-100%: SUSEP tag

Everything else (style, palette, lighting) identical to base.
```

### Override 16:9 (Masthead/Taboola)

```
Replace COMPOSITION with landscape layout:
- Left 50%: Protected object + shield overlay centered
- Right 50%: Headline + coverage value stacked + CTA below
- Keep blue gradient, institutional feel
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `INSURER_NAME` | sim | — | `"Porto Seguro"` / `"Bradesco Vida"` |
| `PRODUCT_STYLE` | sim | `"institutional-warm"` | `"institutional-warm"` / `"modern-insurance"` |
| `PRODUCT_CATEGORY` | sim | `"insurance"` | `"insurance"` |
| `PROTECTED_OBJECT` | sim | — | `"family of four in cozy living room"` |
| `HEADLINE` | sim | — | `"PROTEJA QUEM\nVOCÊ AMA"` |
| `COVERAGE_VALUE` | sim | — | `"500.000"` |
| `MONTHLY_PRICE` | sim | — | `"49,90"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` |
| `SUSEP_CODE` | sim | — | `"15414.900123/2023-45"` |
| `CTA_TEXT` | não | `"FAZER UMA COTAÇÃO"` | `"CALCULAR MEU SEGURO"` |
| `TONE` | sim | `"reassuring"` | `"reassuring"` / `"urgent"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (emocional):**
```
Ninguém gosta de pensar nisso. Mas ter um seguro de vida é o presente mais silencioso que você pode deixar pra sua família.

R$ 500.000 de cobertura a partir de R$ 49,90/mês.

Cotação em 2 minutos, sem corretora.
```

**Primary Text — Variação B (racional):**
```
49,90 por mês. 500 mil em caso de sinistro.

Sem carência para morte acidental. Sem exame médico até R$ 300 mil.

Autorizado pela SUSEP.
```

**Primary Text — Variação C (direta):**
```
O seguro de vida mais simples do Brasil.

Sem letra miúda. Sem pegadinha. Cotação online.
```

**Título do anúncio (headline):**
- A: `R$ 500 mil por R$ 49,90/mês`
- B: `Seguro de vida sem burocracia`
- C: `Proteção que cabe no orçamento`

## Variações A/B do Formato

1. **V1 — Foto realista:** substitui ilustração por foto real da família (mais emocional mas custo de produção maior). CTR +25% mas CPA inconsistente.
2. **V2 — Sem escudo overlay:** escudo pode parecer genérico; versão sem escudo, apenas objeto protegido + coverage grande e sunflower accent dourado. Mais clean.
3. **V3 — Auto em vez de Vida:** carro moderno + escudo + "bateu? a gente resolve" headline. Foco em auto insurance (mercado maior no BR).

## Compliance (BR)

- **SUSEP Circular 621:** obrigatório exibir número de processo SUSEP em toda peça publicitária.
- **Meta Ads:** categoria "Seguros" exige verificação e disclosure de CNPJ da seguradora.
- **CDC:** "cobertura" deve refletir valor real na apólice — sem letra miúda nas exclusões.

## Export Specs

- Formato: PNG (preferido) ou JPG 90%, <1MB
- Color space: sRGB
- DPI: 72
- Nome do arquivo: `F303-{insurer-slug}-{type}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo da seguradora (alta resolução)
- Número SUSEP em fine print
- Disclaimer de exclusões de cobertura
- CNPJ da seguradora
- URL + WhatsApp oficial

## Erros Comuns

1. **Imagem com mortos/caixão:** trigger instantâneo de rejeição no Meta. Sempre mostrar família viva e feliz, nunca consequência do sinistro.
2. **Valor coberto sem monthly price:** "R$ 500k" sem "R$ 49/mês" assusta; sempre parear os dois.
3. **Headline medroso:** "E se você morrer?" reprova no Meta + desengaja emocionalmente. Usar linguagem protetora não catastrófica.
