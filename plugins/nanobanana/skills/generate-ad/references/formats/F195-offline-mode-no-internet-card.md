---
id: F195
template_version: 2.0
name: Offline Mode / No Internet Card
category: App, Mobile & Games
subcategory: Feature Differentiation
industry: tech
ad_type: static
angles:
- confiabilidade
- diferencial-feature
- liberdade-uso
- contexto-real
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
- feature-awareness
- diferencial-concorrente
- travelers
- rural-users
avoid_for:
- apps-que-dependem-de-servidor
- real-time-features
event_tags:
- launch
- feature-release
- travel-season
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
  - id: taboola_feed_square
    name: Taboola Square
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native 16:9 — mockup vertical não escala
  - id: yt_masthead
    reason: 16:9 — composição centrada em device vertical
  - id: gdn_leaderboard
    reason: 728x90 — device + checkmark não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: fb_right_column
    reason: Low-res — detalhe de UI offline ilegível
  - id: fb_marketplace
    reason: Marketplace shopping context não fit
template_color_defaults:
  BG_PRIMARY: '#1F2937'
  BG_SECONDARY: '#0F172A'
  BADGE_BG: '#FFFFFF'
  ACCENT: '#10B981'
  CTA_TEXT: '#FFFFFF'
---

# Offline Mode / No Internet Card

Anúncio estático que mostra o app funcionando sem internet (ícone de wifi cortado + checkmark "tudo funcionando") como diferencial. Para apps onde concorrentes dependem 100% de conexão e o seu roda offline — usar em público de viajantes, zona rural, ambientes corporativos restritos.

## Psicologia

- **Alívio de ansiedade situacional:** cérebro de usuário de app moderno carrega preocupação com "o que acontece sem sinal"; mostrar que o app continua funcionando ativa alívio imediato.
- **Diferencial percebido como qualidade:** feature offline é leitura de "app bem construído, engenharia cuidada" — mesmo usuário que nunca ficará offline valoriza a robustez.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cinza grafite escuro (#1F2937 → #0F172A) para sugerir "modo avião/sem sinal"
- Mockup: tela do app visível e colorida (contraste — o app continua "vivo")
- Ícone de wifi cortado: vermelho alerta (#EF4444) com tracinho diagonal
- Checkmark de "tudo ok": verde (#10B981)
- Texto principal: branco puro (#FFFFFF)
- CTA: verde (#10B981) ou cor da marca

**Tipografia:**
- Headline: Montserrat ExtraBold 38-48pt caixa alta
- Checkmark label ("FUNCIONA OFFLINE"): Inter ExtraBold 22-28pt uppercase tracking +8%
- Subtítulo: Inter Regular 18-20pt

**Iluminação:** device com key light suave 45° topo-esquerda, mas fundo escuro deliberadamente para simular "low light / avião / metrô". Drop shadow sob device: ângulo 90° blur 30px preto 50% opacidade.

**Fundo:** gradiente com **8% noise** — opcional textura de mapa do mundo borrado em branco 5% opacidade, ou avião/mala/metrô sugerido no plano muito atrás (desfocado).

**Saturação:** baixa no fundo (dramático), normal no app (funcionando), alta no checkmark verde (destaque da promessa).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Headline top-center ("Funciona sem internet")
2. Mockup do celular centralizado, rotação 8° Y
3. Sobre a tela do mockup: overlay do ícone de wifi cortado (top-right da tela, badge vermelho)
4. Abaixo do mockup: checkmark verde gigante + label "FUNCIONA OFFLINE"
5. Subtítulo curto ("Criado pra viagem, bloqueio de wifi, modo avião")
6. CTA full-width na base

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px e bottom 250px
- Top 10-20%: Headline
- 20-65%: Mockup centralizado (mais alto)
- 65-78%: Checkmark + label "FUNCIONA OFFLINE"
- 78-88%: Subtítulo + CTA
- 88-100%: Logo (crop-safe)

**16:9:** NÃO SUPORTADO. Composição device-vertical + selo. Para 16:9 usar F193 ou F192.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Offline Mode No Internet feature ad in {ASPECT_RATIO} aspect ratio for {APP_NAME}.

COMPOSITION:
- Background: dark graphite gradient from {BG_PRIMARY} top to {BG_SECONDARY} bottom, 8% film grain texture, optional very faint world map pattern in white at 5% opacity, or subtle blurred hint of airplane window or metro tunnel in far background
- Top-center (10-20%): headline "{HEADLINE}" in white Montserrat ExtraBold uppercase, max 2 lines, centered
- Center: photorealistic 3D mockup of smartphone rotated 8 degrees on Y-axis, app screen showing "{APP_SCREEN_DESCRIPTION}" with vibrant colors indicating full functionality
- Overlay on mockup (top-right of phone screen): {BADGE_BG} alert badge circle with white wifi-with-diagonal-strike icon "{WIFI_OFF_ICON_TEXT}", subtle glow in red
- Below mockup: large green checkmark circle icon in {ACCENT} solid fill (48px diameter minimum) with wide label "{OFFLINE_LABEL}" in white ExtraBold uppercase tracking +8%
- Below label: subtitle "{SUBTITLE}" in white Inter Regular, centered, lighter weight
- Bottom-center: rectangular CTA button in {ACCENT_COLOR} solid with white bold text "{CTA_TEXT}"
- Device lighting: soft key light top-left 45 degrees, drop shadow beneath 90 degrees 50% opacity 30px blur

STYLE:
- Feature-focused, trust-building tech aesthetic
- The contrast of "disconnected environment" (dark background) + "app working" (bright screen) is the visual punch
- All text elements use solid flat colors with correct spelling mandatory
- Only the device screen is photorealistic-rendered; UI overlays are flat
- Mobile-first legibility, readable at thumbnail
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Phone mockup with wifi-off badge
2. Green checkmark + offline label
3. Headline
4. CTA
5. Subtitle (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): headline centered
- Middle (20-65%): phone mockup enlarged and centered with wifi-off badge on top-right of screen
- 65-78%: green checkmark + "FUNCIONA OFFLINE" label stacked below mockup
- 78-88%: subtitle + pill CTA
- Below safe (88-100%): logo (crop-safe)

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Douravita Lembrete"` |
| `APP_SCREEN_DESCRIPTION` | sim | — | `"vibrant daily supplement schedule with 3 items checked, streak counter visible"` |
| `HEADLINE` | sim | — | `"FUNCIONA SEM\nINTERNET"` |
| `WIFI_OFF_ICON_TEXT` | sim | `"SEM SINAL"` | `"OFFLINE"` / `"MODO AVIÃO"` |
| `OFFLINE_LABEL` | sim | `"FUNCIONA OFFLINE"` | `"100% OFFLINE"` |
| `SUBTITLE` | sim | — | `"No avião, no metrô, no interior. Teu lembrete não falha."` |
| `ACCENT_COLOR` | sim | `"#10B981"` | hex |
| `CTA_TEXT` | não | `"BAIXAR APP"` | `"INSTALAR GRÁTIS"` |
| `TONE` | sim | `"reliable-tech"` | `"reliable-tech"` / `"travel-ready"` |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"professional"` |
| `PRODUCT_CATEGORY` | sim | `"app"` | `"app"` / `"saas"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (contexto concreto):**
```
Tá no avião. No metrô. No sítio dos seus pais.

Sem sinal.

O Douravita Lembrete continua funcionando normalmente — seus alarmes disparam no horário, seu histórico está lá, tudo sincronizado quando o sinal voltar.

Grátis. Confiável. Offline-first.
```

**Primary Text — Variação B (diferencial):**
```
A maioria dos apps de saúde trava sem wifi. A gente fez diferente.

Douravita Lembrete guarda TUDO no celular — você pode usar 100% offline por semanas. Sincroniza silenciosamente quando voltar online.

Por que? Porque seu suplemento não espera seu 4G.
```

**Primary Text — Variação C (viagem):**
```
Vai viajar? Teu lembrete vai junto.

Douravita Lembrete funciona 100% offline. Modo avião, zona rural, sem dados — tanto faz. O app continua.

Baixa grátis antes da próxima trip.
```

**Título do anúncio (headline):**
- A: `App Funciona Offline`
- B: `100% Offline — Nunca Trava`
- C: `No Avião, Continua Funcionando`

## Variações A/B do Formato

1. **V1 — Viagem Lifestyle:** substitui fundo escuro por foto de janela de avião ou paisagem rural. Muda ângulo de "técnico" para "lifestyle travel" — usar para audiência 35-55 viajante.
2. **V2 — Comparação Lado-a-Lado:** esquerda = app concorrente em tela de erro "sem conexão"; direita = seu app funcionando. Comparação explícita, aumenta CTR em 20-30% mas requer tom mais agressivo.
3. **V3 — Feature Stack:** lista 3 situações específicas ("avião", "metrô", "zona rural") com ícones ao invés do único checkmark grande. Comunica robustez em múltiplos contextos.

## Compliance (BR)

- **CDC Art. 30:** se anunciado "funciona offline" mas uma feature crítica precisa de internet (ex: login inicial, sync obrigatório a cada 7 dias), deve deixar claro na landing ou no próprio anúncio.
- **Meta Ads:** ad de feature é normalmente aprovado; evitar comparação direta nominativa com concorrente ("ao contrário do App X") que pode violar políticas.
- **Anúncio honesto:** se offline não cobre TODAS as features, subtítulo deve qualificar ("lembretes funcionam offline" em vez de "100% offline" genérico).

## Export Specs

- Formato: PNG (mockup + UI overlay crisp)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F195-{app-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma:
- Seta/ícone do CTA
- Logos App Store / Google Play
- Disclaimer de qualificação ("sync ao reconectar")
- Logo da marca
- URL / short link

## Erros Comuns

1. **Fundo preto sem contraste do device:** se o fundo é escuro demais E o app na tela também é dark mode, o mockup desaparece. Device deve ter tela clara e vibrante para contrastar com ambiente "sem sinal".
2. **Ícone de wifi ambíguo:** usar só ícone sem texto ("OFFLINE") ou sem o traço diagonal vermelho gera dúvida. A comunicação é "SEM CONEXÃO" → sinal visual inequívoco.
3. **Subtítulo fraco:** "Funciona offline" isolado é genérico. Especificar contextos ("avião, metrô, interior") torna a feature tangível e ativa imagens mentais que sustentam a promessa.
