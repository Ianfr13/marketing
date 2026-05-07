---
id: F425
template_version: 2.0
name: Stretch Goal / Unlocked Feature
category: Product Launch
subcategory: Crowdfunding Milestone
industry: multi
ad_type: static
angles:
- celebracao
- bonus-extra
- comunidade
- conquista-coletiva
funnel_stages:
- mofu
- bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- backer-retention
- share-organico
- reactivation
- brand-love
avoid_for:
- cold-audience
- bottom-urgency-bofu
- commoditizado
event_tags:
- stretch-goal-unlocked
- milestone-celebration
- campaign-update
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — conquista requer contexto, não é editorial
  - id: taboola_midarticle
    reason: Native — selo UNLOCKED visualmente promo
  - id: yt_masthead
    reason: 16:9 não acomoda hierarquia bloqueado→desbloqueado
  - id: gdn_leaderboard
    reason: 728x90 corta o item desbloqueado
  - id: gdn_mobile_banner
    reason: 320x50 sem espaço para badge UNLOCKED
  - id: fb_right_column
    reason: Low-res apaga o item recém-liberado
template_color_defaults:
  BG_PRIMARY: '#F59E0B'
  BG_SECONDARY: '#FBBF24'
  BADGE_BG: '#FFFFFF'
  BADGE_TEXT: '#10B981'
  TEXT_PRIMARY: '#10B981'
  ACCENT: '#10B981'
  CTA_BG: '#0A0A0A'
  CTA_TEXT: '#FFFFFF'
---

# Stretch Goal / Unlocked Feature

Anúncio estático que celebra um stretch goal batido durante crowdfunding ou lançamento — item/feature "trancado" agora visualmente desbloqueado, com selo "UNLOCKED" e próximo goal na barra. Usar durante campanha para gerar share orgânico e reativar tráfego pago ao longo do ciclo.

## Psicologia

- **Conquista coletiva:** "nós batemos juntos" ativa pertencimento ao grupo — quem já é backer sente orgulho e compartilha; quem não é quer entrar no próximo goal.
- **Progressão gamificada:** estrutura de "nível desbloqueado" ativa sistema de dopamina dos jogos — cada milestone novo reforça engajamento com a campanha.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente celebrativo dourado #F59E0B → âmbar #FBBF24 (calor de conquista) OU preto #0A0A0A com explosão dourada central
- Item desbloqueado: em destaque, lighting premium
- Selo "UNLOCKED": verde sucesso #10B981 com texto branco ou dourado brilhante
- Riscado "LOCKED" (antes): cinza #6B7280 com ícone de cadeado aberto
- CTA: preto sólido #0A0A0A com texto branco

**Tipografia:**
- "UNLOCKED" / "DESBLOQUEADO": Montserrat Black caixa alta 72-96pt
- Nome do stretch goal: Montserrat Bold 36pt
- Descrição: Inter SemiBold 20pt
- Próxima meta: Montserrat Bold 28pt
- CTA: Montserrat Bold 22pt

**Iluminação:** spot light focado no item recém-desbloqueado (como exposição de museu), glow amarelo ao redor. Produto/feature renderizado com studio lighting, brilho extra nas bordas.

**Sombras:** item desbloqueado com drop shadow dourada (angle 90°, blur 40px, opacity 40% no tom do accent). Confetti/partículas douradas ao redor opcionais.

**Fundo:** gradiente com glow radial no centro (onde o item aparece), 4% grain pra evitar banding. Opcional: raios de luz sutis radiando do centro.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 15%: headline "STRETCH GOAL DESBLOQUEADO" com badge verde
2. Upper-center 35%: item desbloqueado ilustrado/fotografado em grande com glow dourado
3. Selo circular "UNLOCKED" rotacionado -10° no canto do item
4. Middle: nome do item + descrição curta em 2 linhas
5. Progress bar ao fundo mostrando goal alcançado (100%) + indicador do próximo goal
6. Bottom: "PRÓXIMA META: R$ X — DESBLOQUEIA {Y}"
7. CTA preto na base
8. Logo da marca top-right

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: headline "DESBLOQUEADO" com badge
- 25-55%: item em destaque central com glow
- 55-70%: nome + descrição + selo UNLOCKED
- 70-82%: progress bar + próxima meta
- 82-92%: CTA
- 92-100%: logo (pode ser cortado)

**16:9:** NÃO SUPORTADO. Formato precisa de elevação vertical (locked → unlocked) e stack do próximo goal. Wide descontextualiza. Usar F424 (Crowdfunding) com update na copy se precisar wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a celebratory stretch-goal-unlocked ad in {ASPECT_RATIO} aspect ratio for {PROJECT_NAME} by {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: warm golden gradient from {BG_PRIMARY} (edges) to {BG_SECONDARY} (center) with radial glow behind the unlocked item, 4% subtle grain texture, soft golden light rays radiating from center at 15% opacity
- Top 15%: headline "{HEADLINE_PT}" (e.g., "STRETCH GOAL DESBLOQUEADO") in {BADGE_BG} Montserrat Black uppercase, centered, with small {BADGE_TEXT} rectangular badge "UNLOCKED" beside it
- Upper-center (20-55%): feature/item "{UNLOCKED_ITEM_VISUAL}" rendered in hero scale with strong rim light, golden glow behind (80px blur at 60% opacity), subtle golden particles/confetti around
- On the item (top-right of item): circular "UNLOCKED" seal in {TEXT_PRIMARY} with white bold text, rotated -10 degrees, subtle inner shadow for depth
- Middle (58-70%): item name "{UNLOCKED_ITEM_NAME}" in white Montserrat Bold 36pt + description "{UNLOCKED_ITEM_DESCRIPTION}" in Inter SemiBold 20pt at 90% opacity, centered
- Lower-middle (72-80%): progress bar 80% wide with full fill in {ACCENT}, small flag icon at end of fill, with label "META ATUAL: {CURRENT_GOAL}" beneath
- Lower (80-88%): next goal teaser "PRÓXIMA META: {NEXT_GOAL_AMOUNT} — DESBLOQUEIA {NEXT_GOAL_ITEM}" in Montserrat Bold white
- Bottom 10%: solid rectangular CTA button filled with {CTA_BG}, white bold text "{CTA_TEXT}" Montserrat Bold uppercase
- Top-right corner: small {BRAND_NAME} logo in white at 80% opacity

STYLE:
- Gamified celebration aesthetic (game achievement unlock screen meets Kickstarter milestone)
- All text elements use solid flat colors with correct spelling mandatory
- Unlocked item feels hero-lit and valuable, not generic product shot
- Golden warmth throughout, but not kitsch — keep typography clean
- Mobile-first readability, UNLOCKED seal readable at thumbnail
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Unlocked item with glow
2. UNLOCKED seal
3. Headline
4. Item name + description
5. Progress bar + next goal
6. CTA
7. Brand logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): headline with UNLOCKED badge
- Middle-upper (25-55%): unlocked item hero centered with golden glow
- Middle (55-70%): item name + description stacked
- Middle-lower (70-82%): progress bar + next goal teaser
- Lower (82-92%): CTA button full-width
- Bottom: brand logo (can be cropped)

Everything else (palette, glow, celebratory aesthetic) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PROJECT_NAME` | sim | — | `"LONGEVITY COMPLEX"` |
| `HEADLINE_PT` | sim | — | `"STRETCH GOAL DESBLOQUEADO"` |
| `UNLOCKED_ITEM_VISUAL` | sim | — | `"an exclusive glass dropper bottle with numbered engraving, premium studio shot"` |
| `UNLOCKED_ITEM_NAME` | sim | — | `"PÔSTER NUMERADO + CARTA DO FUNDADOR"` |
| `UNLOCKED_ITEM_DESCRIPTION` | sim | — | `"Para os primeiros 500 backers"` |
| `CURRENT_GOAL` | sim | — | `"R$ 80K — 100% batida"` |
| `NEXT_GOAL_AMOUNT` | sim | — | `"R$ 120K"` |
| `NEXT_GOAL_ITEM` | sim | — | `"KIT VIAGEM (sachês individuais)"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"campaign-premium"` (campaign-premium/indie-tech/artisan) |
| `TONE` | sim | `"celebratory-grateful"` | `"celebratory-grateful"` / `"gamified-excited"` / `"indie-proud"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"CONTINUAR APOIANDO"` | `"VIRAR BACKER AGORA"` / `"RUMO À PRÓXIMA META"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (celebração comunidade):**
```
🎉 VOCÊS BATERAM R$ 80K.

Primeiros 500 backers agora recebem PÔSTER NUMERADO + carta do fundador — desbloqueado por vocês.

Próxima meta: R$ 120K desbloqueia KIT VIAGEM com sachês individuais.

Ainda dá tempo de virar backer → link na bio.
```

**Primary Text — Variação B (indie proud):**
```
A gente tava ansioso pra poder falar: pôster numerado e carta do fundador estão LIBERADOS.

Quem já virou backer vai receber automaticamente. Quem ainda não virou — ainda dá tempo, são só R$ 89 no tier básico.

Próxima parada: R$ 120K = kit viagem em sachês.
```

**Primary Text — Variação C (direto + próxima meta):**
```
Stretch goal #1: DESBLOQUEADO ✅
Stretch goal #2: R$ 120K — faltam R$ 37K

Quem vira backer agora garante o pôster numerado + entra na corrida pelo kit viagem.

Link na bio → Catarse.
```

**Título do anúncio (headline):**
- A: `Stretch goal desbloqueado`
- B: `Pôster numerado liberado`
- C: `Rumo à R$ 120K`

## Variações A/B do Formato

1. **V1 — Preto + dourado (premium reveal):** substitui fundo dourado por preto #0A0A0A com explosão radial dourada central. Mais "reveal premium", melhor para audiência 35+ e produtos de beleza/longevidade.
2. **V2 — Split locked/unlocked:** metade esquerda mostra item "antes" com cadeado + overlay cinza; metade direita mostra "agora desbloqueado" em cores vivas. Reforço visual do antes/depois.
3. **V3 — Lista de stretch goals:** em vez de 1 item desbloqueado, mostra lista de 4 goals com checkmarks nos primeiros + "?" no próximo. Melhor para updates cumulativos em campanha longa.

## Compliance (BR)

- **CDC:** stretch goal prometido precisa ser entregue a todos os backers elegíveis. Se "primeiros 500" ganham pôster, controlar e entregar. Não prometer e não cumprir = propaganda enganosa.
- **Meta Ads:** celebração de conquista é permitida, mas evitar claim inflado ("o maior crowdfunding do Brasil" sem fonte). Manter fatos verificáveis.
- **Produto saúde (Douravita):** stretch goals são itens físicos (pôster, carta, kit), não efeitos terapêuticos — não esbarra em claim. Se o goal for "acesso a consulta nutricional", pode esbarrar em regulação de profissionais de saúde.

## Export Specs

- Formato: PNG (preferido — mantém glow nítido) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F425-{projeto}-stretch-{goalN}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Confetti vetorial animado (se for versão vídeo)
- Logo oficial da plataforma de crowdfunding
- QR code para campanha
- URL / short link
- Disclaimer "*recompensa entregue após fim da campanha"
- Selos ANVISA/regulatórios

## Erros Comuns

1. **Stretch goal desconectado do produto:** se o "item desbloqueado" parece brinde aleatório (caneta, adesivo), reduz valor percebido. Deve ser algo que reforce o universo do produto (pôster artístico, carta, kit extra).
2. **Sem próximo goal visível:** ad deve sempre mostrar "o que vem depois" para manter momentum. "R$ 80K batido. Fim." é anti-climático — sempre teasing da próxima meta.
3. **Selo UNLOCKED pequeno:** se não ocupa espaço visual claro (≥12% da altura do item), cérebro não registra conquista. Manter destaque.
