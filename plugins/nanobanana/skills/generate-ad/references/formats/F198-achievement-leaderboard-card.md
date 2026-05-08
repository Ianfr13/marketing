---
id: F198
template_version: 2.0
name: Achievement / Leaderboard Card
category: App, Mobile & Games
subcategory: Gamification & Status
invocation_note: Achievement card for gamified apps
industry: tech
ad_type: static
angles:
- status
- competicao
- gamificacao
- conquista
- ranking
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- reativacao
- engajamento
- community-building
- retencao
avoid_for:
- premium-luxo
- b2b-enterprise-serio
event_tags:
- season-end
- leaderboard-reset
- anniversary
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — gamificação visual agressiva viola diretrizes
  - id: taboola_midarticle
    reason: Idem
  - id: yt_masthead
    reason: 16:9 — ranking list vertical não escala wide
  - id: gdn_leaderboard
    reason: 728x90 — medalha + ranking não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: fb_right_column
    reason: Low-res — nomes de usuário e posições ilegíveis
  - id: fb_marketplace
    reason: Shopping context não fit com gamificação
template_color_defaults:
  BADGE_BG: '#FFD60A'
  BG_PRIMARY: '#FFD60A'
  BG_SECONDARY: '#C0C0C0'
  BG_SECONDARY_2: '#CD7F32'
  CTA_TEXT: '#FFFFFF'
---

# Achievement / Leaderboard Card

Anúncio estático com medalha/troféu gigante + mini-leaderboard (top 3 ou top 5) mostrando progresso/ranking do app. Usar para reativar usuários competitivos, celebrar milestones, ou atrair novos ao provar que existe uma comunidade ativa.

## Psicologia

- **Status social visível:** leaderboard + medalha ativam desejo de subir no ranking e de ser visto — gatilho forte em apps de fitness, hábito, aprendizado.
- **Prova de comunidade viva:** ver outros nomes no ranking mostra que o app tem base ativa; reduz medo de aderir a "app morto".

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul escuro premium (#1E1B4B → #0F172A) ou roxo (#581C87 → #1E1B4B)
- Medalha/troféu: dourado (#FBBF24) ou platina (#E5E7EB) com 3D render, glow radial
- Ranking cards: branco translúcido (15% opacidade) + texto branco
- Gold/Silver/Bronze para top 3: #FFD60A / #C0C0C0 / #CD7F32
- Texto principal: branco puro (#FFFFFF)
- CTA: accent color (geralmente dourado ou cor da marca)

**Tipografia:**
- Número da conquista ("#1" / "TOP 3"): Montserrat Black 64-80pt
- Headline: Montserrat ExtraBold 36-44pt
- Nomes do leaderboard: Inter SemiBold 18-22pt
- Pontos/XP: Inter Bold 20-24pt tabular
- CTA: Inter ExtraBold 22pt caixa alta

**Iluminação:** medalha/troféu com render 3D realista — key light 45° topo-esquerda, reflexo metálico, glow dourado radial 40% opacidade ao redor. Drop shadow sob medalha ângulo 90° blur 40px preto 40%.

**Fundo:** gradiente com **8% noise** + opcional elementos decorativos (raios de luz, confetti dourado, partículas). Mood "conquista solene".

**Saturação:** média no fundo (sério), alta na medalha e accents de ranking (celebratório).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Headline top-center ("Você entrou no top 1%")
2. Medalha/troféu hero centralizado ocupando 40% da altura
3. Abaixo da medalha: label de conquista ("LENDA DOS LEMBRETES" / "14 DIAS SEGUIDOS")
4. Mini-leaderboard à direita ou abaixo: 3-5 linhas com posição + nome + pontos
5. CTA full-width na base ("Ver seu ranking")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px e bottom 250px
- Top 10-20%: Headline
- 20-50%: Medalha/troféu centralizado
- 50-60%: Label de conquista
- 60-85%: Leaderboard 5 linhas stacked
- 85-92%: CTA pill
- 92-100%: Logo (crop-safe)

**16:9:** NÃO SUPORTADO. Medalha grande + lista de ranking quebra em wide. Para wide usar F193.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium Achievement Leaderboard Card ad in {ASPECT_RATIO} aspect ratio for {APP_NAME}.

COMPOSITION:
- Background: deep gradient from {BG_TOP} to {BG_BOTTOM}, 8% film grain, radial spotlight glow at 30% opacity behind the trophy/medal, optional subtle confetti particles scattered 10% opacity
- Top-center (10-20%): headline "{HEADLINE}" in white Montserrat ExtraBold uppercase, max 2 lines, centered
- Upper-center: photorealistic 3D render of "{TROPHY_DESCRIPTION}" (trophy, medal, or badge), gold metallic material {BADGE_BG} with specular reflections, key light from top-left 45 degrees, radial gold glow 40% opacity around it, drop shadow beneath 90 degrees 40% opacity 40px blur
- Just below trophy: achievement label "{ACHIEVEMENT_LABEL}" in gold {GOLD_COLOR} ExtraBold uppercase wide tracking, single line
- Lower section: leaderboard list of 5 rows, each row translucent white bar with 15% opacity, containing:
 - Position number (1st with {BG_PRIMARY} background, 2nd {BG_SECONDARY}, 3rd {BG_SECONDARY_2}, 4th-5th white)
  - User avatar circle (small)
  - Username "{USERNAME_N}" in white SemiBold
  - Points "{POINTS_N}" aligned right in white Bold tabular
- Bottom-center: rectangular CTA button in {ACCENT_COLOR} solid with dark bold text "{CTA_TEXT}"

STYLE:
- Premium gamification aesthetic, dignified celebration tone
- Trophy is photorealistic rendered — the only 3D element
- All text and UI are flat solid colors with correct spelling mandatory
- Gold/silver/bronze hierarchy on leaderboard is load-bearing — respect the standard colors
- Mobile-first legibility, readable at Instagram thumbnail
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Trophy/medal hero
2. Achievement label
3. Top 3 of leaderboard
4. Headline
5. CTA
6. Positions 4-5 (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): headline centered
- 20-50%: trophy centered and enlarged
- 50-60%: achievement label
- 60-85%: leaderboard 5 rows stacked, full width
- Bottom-safe (85-92%): pill CTA
- Below safe (92-100%): logo (crop-safe)

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Douravita Lembrete"` |
| `HEADLINE` | sim | — | `"VOCÊ ENTROU NO TOP 1%"` |
| `TROPHY_DESCRIPTION` | sim | — | `"gold trophy cup with laurel detail, engraved '14 days streak'"` |
| `ACHIEVEMENT_LABEL` | sim | — | `"LENDA DOS LEMBRETES"` |
| `USERNAME_1` | sim | — | `"Ian F."` |
| `POINTS_1` | sim | — | `"1.240 XP"` |
| `USERNAME_2` | sim | — | `"Maria S."` |
| `POINTS_2` | sim | — | `"1.180 XP"` |
| `USERNAME_3` | sim | — | `"Pedro R."` |
| `POINTS_3` | sim | — | `"1.095 XP"` |
| `USERNAME_4` | sim | — | `"Juliana T."` |
| `POINTS_4` | sim | — | `"980 XP"` |
| `USERNAME_5` | sim | — | `"Carlos M."` |
| `POINTS_5` | sim | — | `"875 XP"` |
| `BG_TOP` | sim | `"#1E1B4B"` | hex |
| `BG_BOTTOM` | sim | `"#0F172A"` | hex |
| `GOLD_COLOR` | sim | `"#FBBF24"` | hex |
| `ACCENT_COLOR` | sim | `"#FBBF24"` | hex |
| `CTA_TEXT` | não | `"VER SEU RANKING"` | `"COMPETIR AGORA"` |
| `TONE` | sim | `"premium-gamified"` | `"premium-gamified"` / `"playful-gamified"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"playful"` |
| `PRODUCT_CATEGORY` | sim | `"app"` | `"app"` / `"game"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (comunidade ativa):**
```
Top 5 da semana no Douravita Lembrete 🏆

1º Ian F. — 14 dias seguidos
2º Maria S. — 13 dias
3º Pedro R. — 12 dias

A consistência aparece no pote — e no ranking.

Quer entrar na próxima lista? Baixa o app.
```

**Primary Text — Variação B (desafio):**
```
Quem aguenta 14 dias seguidos tomando todos os suplementos no horário?

Ian F. aguentou. Maria S. também.

Se você tá com disciplina sobrando essa semana, o Douravita te dá o palco (e o medalhão).
```

**Primary Text — Variação C (orgulho):**
```
Você pode achar chato ver ranking de app de lembrete.

Ou pode entender que a gente criou uma comunidade de gente que leva saúde a sério.

Douravita Lembrete — junta aí.
```

**Título do anúncio (headline):**
- A: `Top 5 da Semana`
- B: `Entre na Lista dos Mestres`
- C: `Ranking do App — Douravita`

## Variações A/B do Formato

1. **V1 — Solo Achievement:** remover leaderboard e focar APENAS na medalha + label da conquista pessoal ("14 DIAS SEGUIDOS — SEU RECORDE"). Para apps sem competição social, mantém gamificação individual.
2. **V2 — Streak Counter:** substituir leaderboard por heatmap visual de dias ("calendário streak" com dias marcados). Mais intimista, bom para apps de hábito.
3. **V3 — Duelo/Desafio:** dois avatares lado-a-lado com pontos comparados ("VOCÊ vs SEU AMIGO: 14 x 12"). Ativa modo 1v1 — usar para campanhas com referência social.

## Compliance (BR)

- **LGPD:** se mostrar username real de usuários, precisa de consentimento explícito para uso em mídia paga. Solução: usar iniciais + primeira letra do sobrenome ("Ian F.") e/ou avatares genéricos.
- **Meta Ads:** aprovado normalmente; evitar linguagem de aposta ("aposte no top") ou moeda real no ranking.
- **CDC Art. 37:** prêmios reais (se o ranking premiar dinheiro/produto) precisam de regulamento publicado. Usar apenas status/badge dentro do app é seguro.

## Export Specs

- Formato: PNG (trophy render + UI crisp)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F198-{app-slug}-{season}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma:
- Seta/ícone do CTA
- Logo da marca no rodapé
- Disclaimer sobre como entrar no ranking
- Badges App Store / Google Play
- URL / short link

## Erros Comuns

1. **Usernames falsos detectáveis:** usar nomes "genéricos demais" (João Silva, Maria Silva) que a audiência percebe ser mockup. Usar iniciais reais da base com consentimento, ou dataset autêntico.
2. **Ranking sem contexto:** "14 dias" sem explicar de QUE coisa são 14 dias deixa a audiência confusa. Sempre incluir a unidade visível ("dias seguidos", "XP", "pontos").
3. **Medalha genérica de estoque:** trophy 3D sem customização temática (sem referência ao produto/nicho) é esquecível. Gravar na base do trophy um ícone do produto aumenta memorabilidade.
