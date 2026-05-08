---
id: F299
template_version: 2.0
name: Financial Goal / Dream Tracker
category: Finance
subcategory: Personal Finance & Goals
industry: finance
ad_type: static
angles:
- aspiracao
- progresso
- visualizacao
- metas
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: false
generation_steps: 1
best_for:
- lead-gen
- app-install
- brand-awareness
avoid_for:
- premium-luxo
- b2b-enterprise
event_tags:
- new-year
- tax-season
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
  - id: taboola_feed_thumbnail
    name: Taboola Feed
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: yt_masthead
    reason: Formato portrait-first, hierarquia quebra em wide
  - id: gdn_mobile_banner
    reason: 320x50 sem espaço para progress bar + ícone-sonho
  - id: gdn_large_mobile
    reason: 320x100 idem
template_color_defaults:
  BG_PRIMARY: '#0EA5E9'
  BG_SECONDARY: '#8B5CF6'
  ACCENT: '#FFD60A'
  ACCENT_2: '#22C55E'
  CTA_TEXT: '#FFFFFF'
---

# Financial Goal / Dream Tracker

Anúncio estático que visualiza o sonho financeiro (viagem, casa, carro) com barra de progresso. Converte em fintech/investimento mostrando que o usuário já está "a X% do objetivo". TOFU/MOFU para captação de novo usuário ou reativação.

## Psicologia

- **Visualização concreta do objetivo:** ver o sonho ilustrado ativa recompensa cerebral (fMRI studies) — decisão de abrir conta aumenta.
- **Goal gradient:** barra de progresso 30-40% já preenchida cria sensação de "quase lá" mesmo no primeiro contato.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente pastel — teal (#0EA5E9) → violeta (#8B5CF6) ou sunset (#F59E0B → #EC4899)
- Destaque: amarelo-otimismo (#FFD60A) ou verde-progresso (#22C55E)
- Texto principal: branco puro (#FFFFFF)
- Ícone do sonho: ilustração flat colorida
- CTA: preto sólido (#0A0A0A) com texto branco

**Tipografia:**
- Headline: Montserrat Bold 42pt caixa alta
- Valor meta: Anton Black numérico
- Progress label: Inter Medium 20pt
- CTA: Montserrat SemiBold 22pt

**Iluminação:** ilustração flat sem fotografia. Suave glow (blur 30px, 15% opacity) na barra de progresso — sensação de avanço.

**Fundo:** gradiente smooth com 3% noise para evitar banding. Opcional: pattern circular muito sutil (3% opacity).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**
1. Top-center: headline curta "{HEADLINE}" (ex.: "SUA VIAGEM / ESTÁ MAIS PERTO")
2. Centro-esquerda: ilustração flat do sonho (avião, casa, carro, Torre Eiffel) 40% width
3. Centro-direita: barra de progresso horizontal 70% preenchida com "{PROGRESS_PERCENT}%" em rótulo
4. Acima da barra: valor atual "{CURRENCY}{CURRENT_VALUE}" / meta "{CURRENCY}{TARGET_VALUE}"
5. Rodapé: CTA full-width

**9:16 (vertical — ig_stories, fb_stories):**
- Top 15-25%: headline
- 25-55%: ilustração do sonho centralizada, maior
- 55-75%: barra de progresso centralizada + valor atual/meta abaixo
- 75-90%: CTA
- 90-100%: tag app/marca

**16:9:** NÃO SUPORTADO. A hierarquia vertical sonho → progresso → CTA quebra em wide; redirecionar para F330 (Video Testimonial) ou banner horizontal dedicado.

## Prompt Template Nano Banana Pro

### Base (1:1 e 4:5)

```nano-banana-template
Create an aspirational personal-finance goal tracker ad in {ASPECT_RATIO} aspect ratio for {APP_NAME}.

COMPOSITION (horizontal layout):
- Background: smooth gradient from {BG_PRIMARY} to {BG_SECONDARY} with 3% film grain, subtle circular pattern at 3% opacity
- Top-center: headline "{HEADLINE}" in white Montserrat Bold uppercase, 2 lines, max 6 words
- Center-left (40% width): flat-design colorful illustration of {DREAM_ICON} (e.g. airplane, house, car, Eiffel Tower), playful style, bold outlines, saturated fill colors
- Center-right: horizontal progress bar 70% filled with {ACCENT} or {ACCENT_2} gradient, soft glow beneath, percentage label "{PROGRESS_PERCENT}%" in bold white above the bar
- Just above progress bar: two-line text "R$ {CURRENT_VALUE} / R$ {TARGET_VALUE}" in white Inter Medium, current in larger weight
- Bottom strip (20% height): full-width black CTA button with white bold text "{CTA_TEXT}"
- Below CTA small label: "{APP_NAME}"

STYLE:
- Optimistic, aspirational, clean flat-design ads aesthetic
- All text solid flat, correct spelling mandatory
- Dream illustration is the only colorful element besides gradient — rest is white and black
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Dream illustration
2. Progress bar with percentage
3. Headline
4. Current/target values
5. CTA
6. App tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 15-25%: Headline centered
- 25-55%: Dream illustration centered and enlarged
- 55-75%: Progress bar centered horizontally with percentage + values below
- 75-90%: Full-width black CTA
- 90-100%: App tag

Everything else (style, palette, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Nubank Caixinhas"` / `"Inter"` |
| `PRODUCT_STYLE` | sim | `"playful-fintech"` | `"playful-fintech"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | `"fintech"` | `"fintech"` / `"investment"` |
| `DREAM_ICON` | sim | — | `"airplane with ticket"` / `"small beach house"` |
| `HEADLINE` | sim | — | `"SUA VIAGEM\nESTÁ MAIS PERTO"` |
| `PROGRESS_PERCENT` | sim | — | `"67"` |
| `CURRENT_VALUE` | sim | — | `"3.350"` |
| `TARGET_VALUE` | sim | — | `"5.000"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` |
| `CTA_TEXT` | não | `"COMEÇAR MINHA META"` | `"CRIAR CAIXINHA"` |
| `TONE` | sim | `"aspirational"` | `"aspirational"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (sonho tangível):**
```
R$ 5.000 parece longe? Não é.

Começa guardando R$ 50 por semana e em 2 anos sua viagem pra Europa tá paga.

As Caixinhas do Nubank fazem a matemática sozinhas — você só escolhe o sonho.
```

**Primary Text — Variação B (progresso como motor):**
```
A maior parte de quem começa uma Caixinha já tá em 30% da meta em 3 meses.

Porque ver o progresso crescendo é viciante — de um jeito bom.
```

**Primary Text — Variação C (direta):**
```
Uma meta. Uma caixinha. Juros acima do CDI.

Simples assim. Começa em 1 minuto.
```

**Título do anúncio (headline):**
- A: `Realize seu sonho em 2026`
- B: `Meta clara, juros altos`
- C: `Guarde com propósito`

## Variações A/B do Formato

1. **V1 — Progress Bar Vertical:** em vez de horizontal, barra sobe do chão como termômetro. Mais visceral no 9:16.
2. **V2 — Split Antes/Depois:** lado esquerdo mostra "R$ 0" e ilustração apagada; lado direito "R$ 5.000" e ilustração viva. Narrativa de transformação.
3. **V3 — Ícone em Frasco:** sonho dentro de um frasco tipo "pot de épargne" que enche. Maior identificação emocional, funciona melhor em cold audience.

## Compliance (BR)

- **CDC:** não prometer rentabilidade específica ("juros garantidos de X%") sem disclosure de variação CDI.
- **Meta Ads:** categoria fintech exige domínio verificado + disclosure "Serviços financeiros".
- **CVM Inst. 555:** se for investimento (não poupança) exige "Rentabilidade passada não garante futura".

## Export Specs

- Formato: PNG (preferido — gradiente sem banding) ou JPG 90%, <1MB
- Color space: sRGB
- DPI: 72
- Nome do arquivo: `F299-{app-slug}-{dream-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo do app em alta resolução
- Disclaimer CDI/rentabilidade
- QR code e deep-link do app
- Badges Google Play + App Store
- Selo verificado fintech (se aplicável)

## Erros Comuns

1. **Barra de progresso muito cheia (>90%):** perde o efeito goal gradient — usuário sente que "acabou" em vez de "falta pouco". Manter 60-75%.
2. **Ilustração genérica:** avião genérico converte menos que "avião com etiqueta Paris". Especificidade do sonho dobra CTR.
3. **Valor da meta irrealista:** R$ 100.000 em TOFU desengaja; usar metas aspiracionais mas plausíveis (R$ 5-15k).
