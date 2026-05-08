---
id: F186
template_version: 2.0
name: Level / Progress Showcase
category: Mobile Apps & Games
subcategory: Progress & Achievement Hook
industry: tech
ad_type: static
angles:
- progresso
- achievement
- dopamina
- pertencimento
funnel_stages:
- mofu
- bofu
funnel_stage_primary: tofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- retention-push
- reengagement
- achievement-flex
- re-install
avoid_for:
- cold-audience-broad
- first-touch-awareness
- premium-luxo
event_tags:
- seasonal-event
- level-up
- tournament
- reengage-dormant
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: horizontal
    recommended: true
  '4:5':
    pixels: 1080x1350
    layout: horizontal
  '9:16':
    pixels: 1080x1920
    layout: vertical
    recommended: true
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
  - id: ig_stories
    name: Instagram Stories
    aspect: '9:16'
    pixels: 1080x1920
    recommended: true
  - id: ig_reels_cover
    name: Instagram Reels Cover
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
    recommended: true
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
    reason: Native — UI de progresso parece game-ad
  - id: taboola_feed_square
    reason: Native — CTA reprovado
  - id: taboola_midarticle
    reason: Native — UI gaming rejeitada
  - id: yt_masthead
    reason: Formato 16:9 — progress bar vertical quebra
  - id: gdn_leaderboard
    reason: 728x90 — UI ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — espaço insuficiente
  - id: fb_right_column
    reason: Low-res — detalhes de UI perdem
template_color_defaults:
  BG_PRIMARY: '#0F172A'
  ACCENT: '#94A3B8'
  ACCENT_2: '#D4AF37'
  ACCENT_3: '#1E293B'
  ACCENT_4: '#1E40AF'
  ACCENT_5: '#00D9FF'
  CTA_TEXT: '#FFFFFF'
---

# Level / Progress Showcase

Anúncio estático que mostra a "tela de progresso" do app — XP bar, nível atual, next reward, achievements desbloqueados. Usar para reengajamento de usuário dormente (ex: "você tá no nível 23, volta pra não perder") ou para atrair novo usuário mostrando trajetória aspiracional.

## Psicologia

- **Endowed progress:** ver uma barra parcialmente preenchida ativa desejo de completar — mesmo em usuário novo.
- **Achievement flex:** mostrar emblemas/medalhas desperta ambição social-comparativa ("se ele conseguiu, eu quero também").

## Visual DNA

**Paleta (uso exato):**
- Fundo: dark premium (#0F172A) ou brand color do game/app
- XP bar: gradient brilhante (azul→ciano #1E40AF→#00D9FF, ou roxo→rosa #7C3AED→#EC4899)
- Nível: gold foil (#D4AF37) ou accent neon
- Medalhas/badges: gold, silver, bronze em estilo metalizado
- Texto: branco (#FFFFFF)
- CTA: brand vivid

**Tipografia:**
- Número do nível: Inter Display Black 120-180pt
- "NÍVEL" label: Inter Medium caixa alta 20pt tracking +6%
- XP percent / "PRÓXIMO": Orbitron ou JetBrains Mono 18pt
- Achievement names: Inter Semibold 18pt
- CTA: Inter Bold caixa alta 22pt

**Iluminação:** sem objeto físico. Badges/medalhas com metallic shading. XP bar com soft glow (12px blur, 40% opacity) na cor do progresso.

**Fundo:** dark solid com mesh de partículas sutis + um leve gradient radial atrás do número do nível (glow acolhedor). 3% grain.

**Tratamento de progress bar:** barra principal com rounded ends (20px radius), preenchida parcialmente (ex: 67%), com marcação de percent ou "850/1000 XP" dentro ou logo abaixo. Tick marks em pequenos pontos do caminho indicando milestones.

## Layout por Aspect Ratio

**1:1 (horizontal — ig_explore, fb_marketplace) — RECOMMENDED:**
1. Topo (0-18%): Avatar circular + "VOCÊ ESTÁ NO"
2. Centro (18-50%): Número do nível gigante ("23") em gold
3. 50-65%: XP bar horizontal com 67% preenchido + label "850 / 1000 XP pra nível 24"
4. 65-82%: Linha de 3-4 achievement badges mini
5. 82-92%: CTA "CONTINUAR JORNADA"
6. 92-100%: Headline curto ("sua jornada não acabou")

**4:5 (horizontal — ig_feed, fb_feed):**
- Mesma estrutura com maior altura pra acomodar badges em 2 linhas

**9:16 (vertical — ig_stories, fb_stories) — RECOMMENDED:**
- Safe zones: evitar top 250px e bottom 250px
- 15-25%: Avatar + "VOCÊ ESTÁ NO"
- 25-50%: Número do nível dominante
- 50-65%: XP bar full-width
- 65-80%: Stack vertical de 3 achievement badges
- 80-90%: CTA pill
- 90-100%: Headline

**16:9:** NÃO SUPORTADO. Layout vertical/quadrado é essencial pra hierarquia. Em wide, o nível perde peso.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Level / Progress Showcase ad in {ASPECT_RATIO} aspect ratio for {APP_NAME}, reactivating users with their progress.

COMPOSITION (progress-hero layout):
- Background: {BG_PRIMARY} solid with mesh particle texture at 10% opacity, subtle radial gradient brighter at center, 3% film grain, no banding
- Top (5-18%): circular avatar placeholder (120px) centered with soft glow, below it small label "{PROGRESS_LABEL}" in Inter Medium uppercase tracking +6%, color {ACCENT}
- Center (20-50%): massive level number "{LEVEL_NUMBER}" in Inter Display Black 180pt, metallic {ACCENT_2} color with subtle specular highlight top-left, perfectly centered, gold soft glow radial behind at 20% opacity
- 52-62%: horizontal XP progress bar full-width minus 15% padding, rounded ends 20px radius, dark track {ACCENT_3} fill behind, filled portion from left to 67% width using linear gradient from {ACCENT_4} to {ACCENT_5} with 12px blur soft glow
- 62-68%: XP counter "{XP_CURRENT} / {XP_NEXT} XP" in Orbitron or JetBrains Mono style monospace 18pt, {ACCENT_5}, centered
- 70-82%: row of {BADGE_COUNT} achievement badges, each 80px, metallic gold/silver shading, circular medals with tiny icon in center (trophy, star, medal, flame), centered horizontally, 16px gap between badges
- 84-92%: solid CTA pill "{CTA_TEXT}" in {CTA_COLOR} with white bold uppercase text, centered
- 93-100%: small headline "{HEADLINE}" in Inter Medium 18pt, white 80% opacity, centered

STYLE:
- Gamified progress aesthetic, think Duolingo streak card or Xbox achievement screen
- Level number is hero, XP bar is the engagement hook
- Metallic finishes on gold elements, flat dark UI base
- All text with correct spelling mandatory
- Mobile-first legibility
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Level number
2. XP progress bar
3. Avatar + progress label
4. Achievement badges
5. CTA + headline

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-25%: Avatar + "VOCÊ ESTÁ NO" label centered
- 25-50%: Level number dominant, centered, even larger (200pt)
- 50-65%: XP bar full-width, XP counter below
- 65-80%: Three achievement badges stacked vertically with 24px gap
- 80-90%: CTA pill full-width
- 90-100%: Headline micro-copy

Keep palette, metallic finish, glow specs identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Longevity Quest"` |
| `PRODUCT_CATEGORY` | sim | — | `"gamified-fitness"` (game / gamified-app / edtech) |
| `PRODUCT_STYLE` | sim | `"modern-gaming"` | `"modern-gaming"` / `"retro-arcade"` / `"premium"` |
| `PROGRESS_LABEL` | sim | — | `"VOCÊ ESTÁ NO NÍVEL"` |
| `LEVEL_NUMBER` | sim | — | `"23"` |
| `XP_CURRENT` | sim | — | `"850"` |
| `XP_NEXT` | sim | — | `"1000"` |
| `BADGE_COUNT` | sim | `3` | `3` / `4` |
| `HEADLINE` | sim | — | `"sua jornada ainda não acabou"` |
| `CTA_TEXT` | sim | `"CONTINUAR JORNADA"` | `"VOLTAR AO JOGO"` |
| `CTA_COLOR` | não | `"#E94560"` | `"#10B981"` |
| `AVATAR_DESC` | não | — | `"mature character silhouette"` |
| `TONE` | sim | `"motivational"` | `"motivational"` / `"epic"` / `"friendly"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"9:16"` | `"9:16"` / `"1:1"` / `"4:5"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (FOMO direto):**
```
Você estava no nível 23 do Longevity Quest.

Faltavam 150 XP pro nível 24. A gente deixou tua conta guardada — basta voltar.

Sessão continua exatamente de onde parou.
```

**Primary Text — Variação B (aspiracional):**
```
Maria, 62 anos, já tá no nível 47. Começou há 4 meses, não pulou nenhum treino, não esqueceu nenhuma dose.

Seu progresso tá te esperando. Volta pro Longevity Quest.
```

**Primary Text — Variação C (motivacional):**
```
Seu corpo esqueceu o treino. O app não esqueceu seu nível.

Longevity Quest — volta em 5 minutos e retoma do 23.
```

**Título do anúncio (headline):**
- A: `Você parou no nível 23`
- B: `Falta pouco pra 24`
- C: `Seu progresso está salvo`

## Variações A/B do Formato

1. **V1 — Gold Epic:** paleta completa em dourado + preto, medalhas maiores, tipografia serifada épica (Cinzel). Mais "RPG premium", atinge core gamers.
2. **V2 — Dashboard Flat:** estética clean app-dashboard (Apple Fitness rings vibe) ao invés de game. Bom pra apps de saúde não-gaming.
3. **V3 — Streak-Led:** trocar nível por "X dias seguidos" + streak fire icon. Foca em hábito em vez de nível, útil pra apps de saúde/educação.

## Compliance (BR)

- **CDC Art. 37:** dados de progresso mostrados devem corresponder à realidade se for ad personalizado. Se for genérico, indicar que é exemplo.
- **Meta Ads:** ads personalizados com dados do usuário (via Meta API) exigem consentimento LGPD. Verificar antes de subir dinâmico.
- **Saúde (Douravita):** não prometer resultado clínico por nível/XP. Posicionar como incentivo à rotina, não como efeito terapêutico.

## Export Specs

- Formato: PNG (UI com elementos brilhantes crisp) preferível; JPG 90% aceitável (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F186-{app-slug}-level-{num}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Avatar real do usuário (ads personalizados) via Meta Dynamic Creative
- Logo do app em vetor
- Badges App Store + Google Play
- QR code pro deep-link de retomada
- Termos legais ("*progresso ilustrativo" quando ad é genérico)
- URL / short link
- Selos LGPD

## Erros Comuns

1. **XP bar cheio ou vazio:** 100% ou 0% não ativa o endowed progress. Melhor ponto psicológico: 60-80% preenchido.
2. **Badges abstratos:** medalha "achievement misterioso" não gera desejo. Cada badge precisa ter ícone e nome reconhecíveis.
3. **Nível sem contexto:** "Nível 47" sozinho não significa nada pro não-user. Label ("de 100") ou comparação ("top 10%") multiplica o efeito.
