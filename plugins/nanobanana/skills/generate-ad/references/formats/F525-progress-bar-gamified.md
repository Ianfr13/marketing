---
id: F525
template_version: 2.0
name: Progress Bar / Gamified
category: Engagement
subcategory: Gamification
industry: multi
ad_type: static
angles:
- gamification
- completion
- curiosity
- status
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- engajamento
- retargeting
- reativacao
- lead-gen
avoid_for:
- cold-audience-pura
- premium-luxo
- b2b-enterprise
event_tags: []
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
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — UI gamificada viola editorial
  - id: taboola_midarticle
    reason: Native — CTA de progresso não combina com content passivo
  - id: yt_masthead
    reason: Formato 16:9 — progress bar longa perde tensão visual
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para headline + bar + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — progresso visual perde peso
template_color_defaults:
  BG_PRIMARY: '#0F172A'
  BG_SECONDARY: '#1E293B'
  ACCENT: '#22C55E'
  BG_PRIMARY_2: '#334155'
  BG_SECONDARY_2: '#22C55E'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
---

# Progress Bar / Gamified

Anúncio estático que exibe uma barra de progresso (75%, 90%, quase completa) com call-to-action gamificado — "Complete seu perfil", "Falta 1 etapa", "Desbloqueie o próximo nível". Usar para retargeting e reativação em listas mornas/quentes.

## Psicologia

- **Efeito de dotação de progresso (Nunes & Dreze):** uma barra já parcialmente cheia motiva completar mais do que uma barra vazia — o usuário "não quer perder" o progresso acumulado.
- **Efeito Zeigarnik:** tarefas incompletas ocupam memória — ver "75% completo" cria tensão cognitiva que só fecha com o clique.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente escuro gamified (#0F172A → #1E293B)
- Barra de progresso fundo: cinza-azulado (#334155)
- Barra de progresso preenchida: gradient verde-neon (#22C55E → #10B981) ou dourado (#FACC15 → #F59E0B)
- Texto principal: branco puro (#FFFFFF)
- Acento percentual: mesma cor do preenchimento (destaque numérico)
- CTA: preto puro (#000000) ou verde-neon sólido

**Tipografia:**
- Percentual gigante ("75%"): Inter Black ou Archivo Black 120pt — elemento visual dominante
- Headline: Inter Bold caixa alta, 38pt
- Status label ("Falta só 1 etapa"): Inter SemiBold 22pt
- CTA: Inter Bold 24pt

**Iluminação:** UI gamificada flat + glow. Barra preenchida com glow externo 8px da mesma cor (verde ou dourado). Shadow na barra total ângulo 90°, blur 20px, preto 30% opacidade.

**Fundo:** gradiente escuro com noise 4%. Partículas discretas (dots 2-4px) em verde-neon espalhadas 20% opacidade — reforça estética "achievement unlocked".

**Ícones:** troféu, medalha, ou check circle ao lado do percentual. Estilo outline 3px em verde-neon.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 12%: badge "SEU PROGRESSO" ou "QUASE LÁ" em pill verde-neon pequeno
2. Headline (12-28%): "Falta só 1 etapa" ou "Você completou 75%" — branco bold caixa alta
3. Centro (28-58%): percentual GIGANTE "75%" em Inter Black — elemento mais forte, cor verde-neon
4. Abaixo do percentual (58-72%): barra de progresso horizontal largura 80%, 24px altura, barra base cinza + preenchimento verde-neon até 75%
5. Ícone troféu ao lado do preenchimento (na extremidade direita do preenchido)
6. Status microcopy (72-82%): "Complete para desbloquear [benefício]"
7. Bottom 15%: CTA full-width preto com texto verde ou branco

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-22%): badge + headline em 2 linhas
- Middle-upper (22-50%): percentual gigante centralizado
- Middle-lower (50-65%): barra de progresso horizontal
- 65-80%: status microcopy
- 80-92%: CTA full-width
- Partículas de fundo decorativas

**16:9:** NÃO SUPORTADO. Progresso visual longo e estreito perde tensão dramática. Usar formato alternativo.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a gamified Progress Bar ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: dark gradient from {BG_PRIMARY} to slate {BG_SECONDARY}, with 4% noise and scattered small neon green dots at 20% opacity
- Top (8-16%): small rounded pill badge with bright neon green background and dark bold text "{BADGE_LABEL}" uppercase
- Headline (16-28%): "{HEADLINE}" in white Inter Bold uppercase 38pt, max 2 lines
- Center hero (28-56%): MASSIVE percentage number "{PERCENT}%" in neon {ACCENT} Inter Black 120pt, centered, with subtle 8px outer glow
- Below percentage (56-72%): horizontal progress bar, 80% width of image, 24px tall, {BG_PRIMARY_2} rounded full background, bright neon {BG_SECONDARY_2} gradient fill reaching {PERCENT}% width, soft outer glow on fill
- Trophy outline icon 40px in neon green at the end of the fill
- Microcopy row (72-82%): "{STATUS_LABEL}" in white Inter SemiBold 22pt centered
- Bottom (85-98%): solid CTA button full-width, {CTA_BG} background with white Inter Bold uppercase text "{CTA_TEXT}", 16px rounded corners

STYLE:
- Modern gamified/SaaS/app-UI aesthetic, dark mode
- All text uses solid flat colors with correct spelling mandatory
- Progress bar must feel interactive and celebratory
- Green glow communicates achievement without being cheesy
- Scroll-stopping: huge percentage number is the anchor
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Percentage number
2. Progress bar
3. Headline
4. CTA
5. Status microcopy and badge

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-22%): badge + headline in 2 lines, white bold
- Middle-upper (22-50%): massive "{PERCENT}%" centered, neon green
- Middle-lower (50-65%): horizontal progress bar, narrower
- 65-80%: status microcopy centered
- 80-92%: full-width black CTA with white bold text

Everything else (style, palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita — Plano de Suplementação"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"gamified"` | `"gamified"` / `"corporate"` / `"playful"` |
| `HEADLINE` | sim | — | `"FALTA SÓ 1 ETAPA"` |
| `BADGE_LABEL` | sim | `"SEU PROGRESSO"` | `"QUASE LÁ"` / `"FALTA POUCO"` |
| `PERCENT` | sim | `"75"` | `"75"` / `"90"` / `"66"` (ideal 65-90) |
| `STATUS_LABEL` | sim | — | `"Complete e desbloqueie seu plano gratuito"` |
| `TONE` | sim | `"motivating"` | `"motivating"` / `"urgent"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"COMPLETAR AGORA"` | `"DESBLOQUEAR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (progresso salvo):**
```
Seu perfil de suplementação está em 75%.

Falta só 1 passo pra gente te mandar o plano personalizado + brinde.

Não perde o que já fez — clica e finaliza.
```

**Primary Text — Variação B (status):**
```
90% das pessoas que começam o cadastro abandonam antes do fim.

Você já fez o mais difícil (75%). Faltam só 30 segundos.

Termina aí e garante o plano grátis.
```

**Primary Text — Variação C (direto):**
```
75% completo. Falta 1 etapa.

Clica, responde, recebe o plano.
```

**Título do anúncio (headline):**
- A: `75% completo`
- B: `Falta 1 etapa`
- C: `Termine seu plano`

## Variações A/B do Formato

1. **V1 — Achievement Unlock:** percentual é trocado por selo "LEVEL 4/5 UNLOCKED" estilo jogo. Funciona em nichos lifestyle/fitness jovens.
2. **V2 — Dourado Premium:** barra em gradient dourado #F59E0B → #FBBF24 sobre fundo preto. Estética "recompensa premium", reduz sensação gamer infantil.
3. **V3 — Segmented Bar:** ao invés de preenchimento contínuo, barra dividida em 5 segmentos, 4 acesos + 1 apagado. Percepção mais clara de "quantos passos faltam".

## Compliance (BR)

- **CDC + Art. 37:** o "progresso" precisa ser real — se o usuário não tem de fato progresso salvo, é propaganda enganosa. Usar retargeting com pessoas que realmente iniciaram.
- **Meta Ads:** criativos que simulam UI do próprio Meta (copiam botões nativos) são reprovados. Manter UI claramente própria da marca.
- **Produto saúde (Douravita):** a "recompensa final" não pode prometer cura/emagrecimento. Oferecer plano educativo ou desconto.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F525-{produto-slug}-{percent}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicionar em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- QR code
- Logo Douravita miniatura rodapé
- Disclaimer legal
- URL / short link
- Selos ANVISA/ABNT

## Erros Comuns

1. **Percentual baixo (<50%):** abaixo da metade, o prospect sente "ainda tem muito" e abandona. Ideal: 65-90% para maximizar endowment effect.
2. **Barra 100%:** se já está completa não há tensão — o CTA perde motivo. Nunca passar de 95%.
3. **CTA genérico:** "Saiba mais" não encaixa com UI de progresso. Sempre usar verbo de conclusão ("Completar", "Finalizar", "Desbloquear").
