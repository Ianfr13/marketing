---
id: F202
template_version: 2.0
name: Storage / Space Saver Card
category: SaaS & Apps
subcategory: Feature Showcase
industry: tech
ad_type: static
angles:
- economia-recursos
- feature-benefit
- antes-depois
- performance
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- app-install
- feature-awareness
- upgrade-conversion
avoid_for:
- cold-audience-branding
- premium-luxo
- fashion-beauty
event_tags:
- app-update-launch
- phone-release
- storage-cleanup-month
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
  - id: gdn_medium_rectangle
    name: GDN Medium Rectangle
    aspect: 300x250
    pixels: 300x250
  - id: gdn_large_rectangle
    name: GDN Large Rectangle
    aspect: 336x280
    pixels: 336x280
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native editorial — visual de app UI não cabe em tom editorial
  - id: taboola_midarticle
    reason: Native — idem
  - id: gdn_leaderboard
    reason: 728x90 — antes/depois ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para barra + métrica
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — números de GB perdem impacto
template_color_defaults:
  BG_PRIMARY: '#0F172A'
  BG_PRIMARY_2: '#EF4444'
  BG_SECONDARY: '#F97316'
  ACCENT: '#CBD5E1'
  ACCENT_2: '#10B981'
  TEXT_MUTED: '#CBD5E1'
  CTA_BG: '#10B981'
  CTA_TEXT: '#FFFFFF'
---

# Storage / Space Saver Card

Anúncio estático que visualiza economia de espaço/armazenamento com barra "antes/depois" ou comparação de GB. Ideal para apps que compactam arquivos, limpam cache, comprimem fotos, ou para produtos que substituem múltiplos outros ("um app que faz o trabalho de 5"). Funciona por métrica concreta: ver "8GB liberados" dispara ação.

## Psicologia

- **Ganho concreto e mensurável:** número de GB liberados é um ganho tangível — o cérebro processa economia de espaço como "dinheiro de volta".
- **Ancoragem antes/depois:** barra cheia (vermelho) vs barra limpa (verde) gera contraste visual pré-atencional que para o scroll.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cinza grafite escuro (#1E293B) ou preto quase-puro (#0F172A) — estética de dashboard
- Barra "antes" (cheia): gradiente vermelho-laranja (#EF4444 → #F97316) preenchendo 85-95%
- Barra "depois" (limpa): verde vibrante (#10B981) preenchendo 25-40%
- Texto principal (números de GB): branco puro #FFFFFF em peso extra-bold
- Texto de label: cinza claro #CBD5E1
- CTA: verde #10B981 com texto branco ou branco com texto grafite

**Tipografia:**
- Números (GB livres/usados): Inter Black / SF Pro Black 72-96pt — maior elemento
- Headline: Inter Bold caixa alta 32-42pt
- Labels "ANTES/DEPOIS": Inter SemiBold 18-22pt, letter-spacing expandido
- CTA: Inter Bold 22-26pt

**Iluminação:** flat UI + leve glow em torno da barra verde "depois" (outer glow 12px, #10B981 50% opacidade) — sugere alívio/liberação. Barra vermelha fica sem glow, estática.

**Shadow:** barras flutuam com drop shadow vertical 12px blur, 20% preto opacidade. CTA com shadow mais pronunciada.

**Fundo:** sólido grafite + ruído digital muito sutil + gridlines horizontais estilo dashboard 0.08 opacidade.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 12-20%: Headline ("LIBERE 8GB NO SEU CELULAR")
2. 20-35%: Bloco "ANTES" — ícone de celular pequeno + barra horizontal vermelha preenchida 90% + número "128GB" à direita
3. 35-45%: Ícone de seta para baixo ou ícone "→" central
4. 45-65%: Bloco "DEPOIS" — mesmo celular + barra verde preenchida 30% + número "8GB LIVRES" grande
5. 65-80%: Mini-descrição ("IA que identifica arquivos duplicados e cache")
6. 80-92%: CTA full-width

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12-22%: Headline
- 22-45%: Bloco ANTES (barra vermelha + número)
- 45-55%: Seta/transição central animada-style
- 55-78%: Bloco DEPOIS (barra verde + número grande dominante)
- 78-90%: CTA full-width

**16:9 (wide — yt_masthead, gdn_medium_rectangle):**
- Split horizontal: esquerda = bloco ANTES; direita = bloco DEPOIS com seta entre eles
- Headline no topo em linha única
- CTA à direita da barra DEPOIS ou rodapé
- Suportado porque comparação horizontal é legível em wide

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean Storage/Space-Saver comparison ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: dark graphite {BG_PRIMARY} with very subtle horizontal dashboard gridlines at 8% opacity
- Top 12-20%: Headline "{HEADLINE}" in white Inter Bold uppercase, max 2 lines
- Upper middle 20-35% — BEFORE section:
  - Left: minimalist smartphone icon outline in medium gray
  - Center: horizontal capsule storage bar, 85-95% filled with gradient from {BG_PRIMARY_2} to {BG_SECONDARY} (red to orange), 15px height
  - Right: large number "{BEFORE_VALUE}" in white Inter Black, 56pt
  - Small label "ANTES" above in expanded-letterspacing {ACCENT} 18pt
- Middle 35-45%: centered downward arrow icon or "→" in emerald {ACCENT_2}, 48px, subtle pulse suggestion
- Lower middle 45-65% — AFTER section:
  - Same smartphone icon
  - Storage bar 25-40% filled with emerald {ACCENT_2}, outer glow 12px at 50% opacity
  - Right: massive number "{AFTER_VALUE}" in white Inter Black, 80pt — largest text element
  - Label "DEPOIS" above in expanded-letterspacing {ACCENT_2} 18pt
- 65-80%: single-line description "{DESCRIPTION}" in {TEXT_MUTED}, Inter Regular 20pt
- Bottom 80-92%: full-width CTA button "{CTA_TEXT}" — emerald {CTA_BG} solid pill with white bold text, drop shadow

STYLE:
- SaaS dashboard aesthetic, clean data visualization, mobile-first legibility
- Flat UI, no photographic elements, no 3D
- All typography solid flat colors, correct spelling mandatory
- Numbers are the heroes — everything supports the contrast between BEFORE red and AFTER green
- Subtle glow only on AFTER elements (liberation metaphor)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. AFTER block (green bar + large number)
2. BEFORE block (red bar + number)
3. Headline
4. CTA button
5. Arrow/transition
6. Description

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 12-22%: Headline centered
- 22-45%: BEFORE block — phone icon, red/orange horizontal bar, BEFORE_VALUE number large
- 45-55%: Central transition arrow (larger than base, 72px)
- 55-78%: AFTER block — phone icon, emerald bar, AFTER_VALUE number dominant (largest element)
- 78-90%: Full-width CTA button

Everything else identical to base.
```

### Override 16:9 (YouTube Masthead / GDN Rectangle)

```
Replace COMPOSITION with side-by-side horizontal comparison:
- Top 15%: Headline single-line
- Left 42%: BEFORE block vertically centered (phone + red bar + BEFORE number)
- Center 16%: large arrow ">>>" or "→" pointing right, emerald, pulsing-style
- Right 42%: AFTER block vertically centered (phone + emerald bar + AFTER number)
- Bottom-right: compact CTA button

Palette and typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"CleanMaster Pro"` |
| `PRODUCT_CATEGORY` | sim | — | `"utility-app"` (utility/cloud-storage/photo-app) |
| `PRODUCT_STYLE` | sim | `"techy"` | `"techy"` / `"friendly"` / `"enterprise"` |
| `HEADLINE` | sim | — | `"LIBERE 8GB\nNO SEU CELULAR"` |
| `BEFORE_VALUE` | sim | — | `"128GB"` (ocupado) |
| `AFTER_VALUE` | sim | — | `"+8GB livres"` |
| `DESCRIPTION` | sim | — | `"IA identifica duplicatas, cache e apps zumbi"` |
| `CTA_TEXT` | sim | `"BAIXAR GRÁTIS"` | `"LIMPAR AGORA"` |
| `BEFORE_LABEL` | não | `"ANTES"` | `"CHEIO"` / `"ANTES"` |
| `AFTER_LABEL` | não | `"DEPOIS"` | `"LIMPO"` / `"DEPOIS"` |
| `TONE` | sim | `"techy"` | `"techy"` / `"urgent"` / `"educational"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (foco em simplificação):**
```
Você usa 4 apps diferentes pra lembrar da sua suplementação?

O Calendário Douravita faz tudo:
✅ Alarme com horário certo
✅ Registro do que tomou (ou esqueceu)
✅ Diário de como você está se sentindo
✅ Histórico pro seu médico

1 app. Zero mensalidade.
```

**Primary Text — Variação B (ganho mensurável):**
```
8 GB liberados no celular. E 15 minutos por dia economizados.

Juntar alarme, calendário, diário e histórico num app só parece óbvio — mas ninguém tinha feito direito pra quem suplementa todo dia.

A gente fez.
```

**Primary Text — Variação C (playful):**
```
Deleta aí: alarme 1, alarme 2, alarme 3, bloco de notas, planilha do Google Keep...

Calendário Douravita: 1 app, todos esses problemas resolvidos.
```

**Título do anúncio (headline):**
- A: `4 apps em 1 — grátis`
- B: `Libere 8GB + organize sua saúde`
- C: `Um app, zero esquecimento`

## Variações A/B do Formato

1. **V1 — Gráfico Donut:** substitui as duas barras horizontais por dois gráficos donut (pie charts) lado a lado — ANTES vermelho 90%, DEPOIS verde 30%. Mais "infográfico", funciona bem em carrosséis e enterprise.
2. **V2 — Stack Vertical de Apps:** em vez de GB, mostra icons de 4 apps (ANTES) → 1 app (DEPOIS). Ideal quando o produto é substituto de múltiplos apps, não limpeza de espaço.
3. **V3 — Cronômetro de Tempo:** substitui a métrica de espaço por tempo ("2h/semana → 10min/semana"). Bom para apps de produtividade/automação.

## Compliance (BR)

- **CDC + Art. 37:** o valor "antes/depois" precisa ser realista e verificável. Se o app "libera em média 8GB", use mediana — evitar maior outlier como promessa ("até 50GB!" é enganoso).
- **Meta Ads:** tradução literal de claims médicos é proibida (ex: "economize 10kg de peso em 30 dias" com mesmo formato visual). Este formato é seguro para app/saas; não adaptar para claims de emagrecimento.
- **Produto saúde (Douravita):** se mostrar barra de "sintomas", não implicar cura. Usar termos como "acompanhamento", "organização", "histórico".

## Export Specs

- Formato: PNG (preferido por nitidez tipográfica dos números) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F202-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- App Store / Google Play badges oficiais
- Seta animada do CTA (versão estática no prompt, animação fora)
- Logo da marca em miniatura no canto
- QR code para download direto
- URL / short link
- Disclaimer técnico fine print ("*resultado médio, varia por dispositivo")

## Erros Comuns

1. **Números genéricos:** "mais espaço" sem número destrói o formato. A métrica é o herói — sempre dar quantidade específica.
2. **Barras proporcionais erradas:** se a barra ANTES mostra 85% cheio e a DEPOIS mostra 75% cheio, o contraste desaparece. Target: DEPOIS ≤ 40% para contraste visual claro.
3. **CTA descolado do benefício:** "Saiba mais" não fecha o loop. Usar verbo que replica a ação visual ("Limpar Agora", "Liberar Espaço").
