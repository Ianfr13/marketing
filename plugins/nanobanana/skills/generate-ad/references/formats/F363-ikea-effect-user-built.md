---
id: F363
template_version: 2.0
name: IKEA Effect / User Built
category: Cognitive Triggers & Psychology
subcategory: Co-Creation & Ownership
industry: multi
ad_type: static
angles:
- engajamento
- co-criacao
- ownership
- personalizacao
funnel_stages:
- tofu
- mofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- engajamento
- personalizacao
- quiz-funnel
avoid_for:
- urgencia-pura
- bofu-direto
- premium-luxo-ready-made
event_tags:
- launch
- customization-campaign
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
  - id: ig_reels_cover
    name: Instagram Reels Cover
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
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_feed_thumbnail
    name: Taboola Feed Thumbnail
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: taboola_feed_square
    reason: Native — opções customizáveis confundem no thumbnail quadrado
  - id: taboola_midarticle
    reason: Native — viola fluxo editorial
  - id: yt_masthead
    reason: 16:9 — layout de montagem vertical não aproveita wide
  - id: gdn_leaderboard
    reason: 728x90 — opções não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_marketplace
    reason: Marketplace é pronto-para-comprar — formato de montagem soa trabalhoso
  - id: fb_right_column
    reason: Low-res — opções embaralham
template_color_defaults:
  BG_PRIMARY: '#F5F1E8'
  BG_PRIMARY_2: '#10B981'
  TEXT_PRIMARY: '#111827'
  BG_PRIMARY_3: '#FFFFFF'
  BORDER: '#D1D5DB'
  BORDER_2: '#10B981'
  BORDER_3: '#D1FAE5'
  CTA_BG: '#000000'
  CTA_TEXT: '#10B981'
---

# IKEA Effect / User Built

Anúncio estático que mostra o prospect escolhendo/montando/customizando o produto — cards de opções marcáveis, steps de configuração, "monte seu kit". Cria sensação de ownership antecipada pelo esforço cognitivo do prospect. Usar para kits customizáveis, bundles, planos personalizáveis.

## Psicologia

- **Efeito IKEA:** o que ajudamos a construir, valorizamos mais — mesmo que seja só marcar 3 checkboxes, o cérebro registra "isso é meu" e aumenta disposição a pagar em 30-50%.
- **Fricção positiva:** envolver o prospect na criação transforma "ato passivo de comprar" em "ato ativo de criar" — reduz arrependimento pós-compra.

## Visual DNA

**Paleta (uso exato):**
- Fundo: creme suave (#F5F1E8) ou branco-off (#FAFAFA) — papel de montagem
- Cards de opção: branco puro (#FFFFFF) com borda fina cinza (#D1D5DB, 1.5px)
- Card selecionado: borda verde (#10B981, 2.5px) + fundo verde bem claro (#D1FAE5)
- Ícone de check: verde vivo (#10B981) — dentro do card selecionado no canto superior direito
- Headline: preto carvão (#111827)
- CTA: preto (#000000) com texto branco OU verde (#10B981) com texto branco

**Tipografia:**
- Headline: Montserrat Bold caixa alta, 2 linhas
- Step number ("PASSO 1 DE 3"): Inter Bold uppercase 16pt com letter-spacing
- Nome da opção: Inter Bold 20-24pt
- Descrição da opção: Inter Regular 14-16pt
- CTA: Montserrat Bold

**Iluminação:** cards são flat design 2D. Se houver mockup de produto dentro do card (mini-imagem), key light 45° soft, sombra mínima. Os cards têm leve drop shadow (10% opacidade blur 8px) pra sensação de "papel físico".

**Fundo:** papel texturizado leve (3% grain warm). Opcional: guia de pontilhado ou linhas finas ao fundo sugerindo "caderno de montagem".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 10%: step indicator "PASSO 2 DE 3" em pill + barra de progresso
2. Headline 15%: "MONTE SEU KIT"
3. Grid de 3 cards horizontais (1 linha de 3) ou 4 cards (2x2) ocupando 55% do frame
4. Cada card: ícone/mockup + nome da opção + descrição curta + checkbox canto superior direito
5. 1 ou 2 cards "pré-selecionados" (borda verde, check) para mostrar o padrão
6. Micro-legenda "Escolha 2 opções"
7. CTA base 10%: "CONTINUAR" (com indicação de avanço para próximo step)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: avoid top 250px and bottom 250px
- Top 10%: Step indicator + barra de progresso
- 10-20%: Headline
- 20-85%: 3-4 cards empilhados verticalmente (full-width)
- 85-95%: CTA full-width

**16:9:** NÃO SUPORTADO. Formato de montagem é portrait/square-first — layout vertical dos cards é essencial. Usar F354 (Quiz) para lead-gen em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an interactive IKEA-Effect customization ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal card-selection layout):
- Background: {BG_PRIMARY} with 3% paper grain texture, optional subtle dotted/grid line pattern in 10% opacity darker tone
- Top 8% area: step indicator pill "{STEP_LABEL}" (ex: "PASSO 2 DE 3") in dark text on light gray pill background, paired with a thin progress bar in {BG_PRIMARY_2} showing 66% filled
- Top 15% below step: headline "{HEADLINE}" in {TEXT_PRIMARY} Montserrat Bold uppercase, 2 lines max, centered
- Center 55-60% of image: grid of {OPTION_COUNT} option cards arranged in {CARD_GRID} (1x3 horizontal OR 2x2 square), each card is a rounded rectangle with:
 - {BG_PRIMARY_3} background
 - Thin 1.5px {BORDER} border (or 2.5px {BORDER_2} border + light green fill {BORDER_3} if preselected)
  - Subtle drop shadow 10% opacity blur 8px for paper feel
  - Inside card: small flat icon or mini product mockup at top (representing the option), then option name in Inter Bold 20-24pt, then 1-line description in Inter Regular 14pt
  - Top-right corner of card: circle checkbox (empty circle for unselected, green filled with white checkmark for selected)
- Mark {PRESELECTED_COUNT} cards as preselected (green border + check) to demonstrate the pattern
- Below card grid: micro-caption "{INSTRUCTION}" (ex: "Escolha 2 opções abaixo") in medium gray Inter Medium italic
- Bottom 10%: CTA button "{CTA_TEXT}" in {CTA_BG} with white bold text or {CTA_TEXT}, rectangular rounded corners

OPTIONS (list {OPTION_COUNT}):
- Option 1: "{OPTION_1_NAME}" — "{OPTION_1_DESC}"
- Option 2: "{OPTION_2_NAME}" — "{OPTION_2_DESC}"
- Option 3: "{OPTION_3_NAME}" — "{OPTION_3_DESC}"
- Option 4 (if OPTION_COUNT=4): "{OPTION_4_NAME}" — "{OPTION_4_DESC}"

STYLE:
- Warm craft-editorial feel, light interactive energy
- Cards are flat 2D with subtle paper shadow
- All text elements solid flat colors, correct spelling mandatory
- Icons inside cards are simple flat line art or single-color solid
- Scroll-stopping: step indicator + cards visible at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Option cards (at least 3 visible)
2. Headline
3. Step indicator + progress bar
4. CTA
5. Instruction caption
6. Card descriptions (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical card stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 8%: Step indicator + progress bar centered
- 8-22%: Headline centered
- 22-85%: 3-4 option cards stacked vertically, each full-width
- 85-95%: CTA full-width

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Kit Suplementos Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement-kit"` / `"digital-course-track"` / `"subscription-box"` |
| `PRODUCT_STYLE` | sim | `"warm-craft"` | `"warm-craft"` / `"modern-clean"` / `"editorial-paper"` |
| `STEP_LABEL` | sim | — | `"PASSO 2 DE 3"` |
| `HEADLINE` | sim | — | `"MONTE SEU KIT\nDE LONGEVIDADE"` |
| `OPTION_COUNT` | sim | `"4"` | `"3"` / `"4"` |
| `CARD_GRID` | sim | `"2x2"` | `"1x3"` / `"2x2"` |
| `OPTION_1_NAME` | sim | — | `"Creatina 300g"` |
| `OPTION_1_DESC` | sim | — | `"Mais força + disposição"` |
| `OPTION_2_NAME` | sim | — | `"Colágeno + Vit C"` |
| `OPTION_2_DESC` | sim | — | `"Pele e articulações"` |
| `OPTION_3_NAME` | sim | — | `"Magnésio + Zinco"` |
| `OPTION_3_DESC` | sim | — | `"Sono e imunidade"` |
| `OPTION_4_NAME` | não | — | `"Multivitamínico 55+"` |
| `OPTION_4_DESC` | não | — | `"Base diária completa"` |
| `PRESELECTED_COUNT` | sim | `"2"` | `"1"` / `"2"` |
| `INSTRUCTION` | sim | `"Escolha 2 opções"` | `"Selecione até 3"` |
| `CTA_TEXT` | não | `"CONTINUAR"` | `"MONTAR MEU KIT"` |
| `TONE` | sim | `"warm-playful"` | `"warm-playful"` / `"clinical-choice"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (personalização):**
```
Kit pronto é pra todo mundo.
Kit montado por você é só seu.

Monte seu kit Douravita em 3 passos.
Recebe na sua casa todo mês.
```

**Primary Text — Variação B (escolha):**
```
Creatina? Colágeno? Magnésio? Multi?
Você conhece melhor o seu corpo.

Escolha 2 ou 3 suplementos e monte seu kit personalizado.
Ajustamos a dose conforme sua idade e rotina.
```

**Primary Text — Variação C (direta):**
```
3 passos. 2 minutos. Seu kit pronto.
Sem assinatura obrigatória. Cancela quando quiser.

Monte o seu na bio.
```

**Título do anúncio (headline):**
- A: `Monte seu kit Douravita`
- B: `3 passos pro kit ideal`
- C: `Personalize seu próprio kit`

## Variações A/B do Formato

1. **V1 — Layout em Linha Horizontal:** em vez de 2x2, usar 1x3 com cards menores. Estilo "dashboard de configurador" — mais clean, melhor para audiência tech/moderna.
2. **V2 — Cards com Foto Real do Produto:** substitua ícones flat por fotos pequenas dos potes/embalagens. Converte melhor em retargeting; requer mockups em alta.
3. **V3 — Barra de Progresso Dominante:** aumente o step indicator (ex.: "PASSO 2 DE 3" gigante no topo) para enfatizar jornada. Funciona quando a sequência é longa (5+ passos).

## Compliance (BR)

- **CDC Art. 37:** se o prospect escolhe 2 opções e recebe kit idêntico independente da escolha, vira propaganda enganosa. O sistema deve realmente respeitar a escolha.
- **LGPD:** se cada passo captura dado (idade, objetivo, etc.) antes de fazer a oferta, obrigatório consentimento e política transparente.
- **ANVISA (suplementos):** cada opção de suplemento tem regras próprias de rotulagem. No ad, manter descrição genérica ("sono e imunidade") e deixar claims específicas na landing com amparo técnico.

## Export Specs

- Formato: PNG (preferido — legibilidade dos cards) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F363-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- UI perfeita de checkbox (adicione em Figma)
- QR code
- Logo da marca em miniatura
- Seta dentro do CTA (indicação de "próximo passo")
- Ícones complexos dentro dos cards (use flat simple)
- URL do configurador

## Erros Comuns

1. **Cards sem pré-seleção:** se nenhum card aparece marcado, o prospect não entende que pode selecionar. Sempre pré-selecionar 1-2 como exemplo visual.
2. **Opções vagas:** "Kit Premium" vs "Kit Básico" não engaja. Cada opção precisa de benefício concreto ("força + disposição", não "bem-estar geral").
3. **Muitas opções (6+):** paralisa a escolha, reduz conversão 40%+. Máximo 4 cards visíveis por tela.
