---
id: F263
template_version: 2.0
name: Progress Tracker / Check-In
category: Saúde
subcategory: Fitness & Wellness Tracking
industry: health
ad_type: static
angles:
- accountability
- progresso
- transformacao
- dados-pessoais
- habito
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
- app-install
- retencao
- conversao-direta
- engajamento-feature
avoid_for:
- premium-luxo
- b2b-enterprise
- cold-audience
event_tags:
- new-year
- back-to-gym
- summer-body
- january-reset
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
    reason: Native — mockup de app parece promocional, viola diretrizes editoriais
  - id: taboola_feed_square
    reason: Native — CTA direto em feature de produto não passa como content
  - id: taboola_midarticle
    reason: Native — densidade de dados do tracker não funciona em mid-article
  - id: yt_masthead
    reason: 16:9 — layout vertical do tracker quebra em wide, usar variante F264
  - id: gdn_leaderboard
    reason: 728x90 — estreito demais para UI mockup + dados
  - id: gdn_mobile_banner
    reason: 320x50 — impossível ler métricas do tracker
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop — mockup de tela do app perde nitidez
template_color_defaults:
  BG_PRIMARY: '#F5F6F8'
  TEXT_PRIMARY: '#111827'
  ACCENT: '#10B981'
  ACCENT_2: '#3B82F6'
  ACCENT_3: '#FFFFFF'
  BADGE_TEXT: '#FFFFFF'
  CTA_BG: '#10B981'
  CTA_TEXT: '#FFFFFF'
---

# Progress Tracker / Check-In

Anúncio estático que mostra um mockup de app (ou card de check-in) com métricas pessoais de progresso: peso, medidas, dias consecutivos, séries de treino. Usar para conversão de usuário que já conhece o produto e precisa do empurrão do "accountability visual" — o tracker é a prova de que o método funciona porque os dados não mentem.

## Psicologia

- **Accountability por visualização de dados:** o cérebro interpreta gráfico de progresso como compromisso público consigo mesmo — viés de coerência (Cialdini) trava o comportamento.
- **Efeito Goal-Gradient:** quanto mais perto da meta visível, mais esforço o usuário investe; mostrar 70% de uma barra é mais converter que 10%.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white neutro (#F5F6F8) ou azul-escuro profundo (#0F172A) em versão dark mode
- UI/Cards: branco puro (#FFFFFF) com sombra suave
- Accent primário (progresso/check): verde vitalidade (#10B981)
- Accent secundário (métrica destaque): azul confiança (#3B82F6)
- Texto principal: grafite (#111827)
- Texto secundário: cinza médio (#6B7280)
- Alerta/streak: laranja energia (#F97316)

**Tipografia:**
- Headline: Inter Bold ou SF Pro Display Bold, 42-48pt caixa baixa
- Métricas grandes (peso, dias): Inter ExtraBold tabular, 60-80pt
- Labels de métrica: Inter Medium, 14-16pt caixa alta tracking amplo
- CTA: Inter SemiBold, 20pt

**Iluminação do mockup:** o device/card flutua com sombra ambiente difusa — ângulo 90° (direto abaixo), blur 40px, preto 15% opacidade. Sem reflexos duros (evita aparência de render 3D barato). Gradiente sutil no card (+3% white overlay no topo) simulando luz ambiente.

**Fundo:** sólido ou gradiente radial muito suave (#F5F6F8 centro → #E5E7EB bordas). Sem ruído heavy — clareza da UI é prioridade.

**Saturação:** paleta dessaturada exceto o accent de progresso (verde vivo) — cria hierarquia visual forte sobre a métrica-chave.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 15%: Headline em 1-2 linhas caixa baixa, alinhado à esquerda ("Dia 47. Você não parou.")
2. Centro-esquerda (45% da largura): mockup de smartphone em ângulo -8° mostrando tela do tracker, com barra de progresso verde e streak counter
3. Centro-direita (40% largura): stack de 2-3 cards flutuantes ampliados — "Peso: -4.2kg", "Streak: 47 dias", "Próxima meta: 3 dias"
4. Badge circular no topo-direita do mockup: "DIA 47" com rotação -5°
5. Base 15%: CTA button full-width verde "VER MEU PROGRESSO"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px (profile bar) e bottom 250px (nav/swipe)
- Top 15-25%: Headline emocional ("Olha onde você está hoje")
- 25-70%: mockup de smartphone ocupando largura quase total, mostrando dashboard completo com streak, peso, gráfico de linhas ascendente
- 70-85%: Card flutuante destacado com métrica-chave única ("-4.2kg em 47 dias")
- 85-95%: CTA button verde full-width
- 95-100%: micro-copy "Grátis por 7 dias" (ok perder em safe zone)

**16:9:** NÃO SUPORTADO. Layout horizontal wide distorce proporções de mockup mobile. Para placements 16:9 usar formato dashboard horizontal (ver F264).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean progress-tracking fitness app ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with very subtle radial gradient lighter at center, no heavy noise
- Top-left area: headline "{HEADLINE}" in Inter Bold lowercase {TEXT_PRIMARY}, two lines maximum, clean typography
- Left-center (45% width): photorealistic smartphone mockup tilted -8 degrees on Z-axis, screen showing the {PRODUCT_NAME} tracker interface with a large circular progress ring in {ACCENT} at 70% completion, streak counter "{STREAK_DAYS} DAYS" below the ring in bold tabular numerals, a thin line chart ascending diagonally in {ACCENT_2}
- Device has soft ambient drop shadow directly beneath at 90 degrees, 40px blur, 15% opacity black, no hard reflections
- Right-center (40% width): stack of 2 floating metric cards in {ACCENT_3} with soft shadow, each showing a single big-number metric with small uppercase label — "-{WEIGHT_DELTA}KG" and "{WORKOUTS_COUNT} TREINOS"
- Top-right of the phone screen: small circular badge rotated -5 degrees in green with {BADGE_TEXT} text "DIA {STREAK_DAYS}"
- Bottom (15% height): full-width rounded-corner CTA button in {CTA_BG} with white Inter SemiBold text "{CTA_TEXT}"

STYLE:
- Modern SaaS fitness app aesthetic, clean minimalist UI, iOS-style flat design
- All data elements use solid flat colors with correct spelling mandatory
- Only the smartphone device has photographic lighting — all UI cards are flat
- Editorial polish, no stock-photo feel
- Scroll-stopping: readable at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Smartphone with tracker screen
2. Primary metric card (weight delta)
3. Headline
4. CTA button
5. Secondary metric card
6. Streak badge

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Headline "{HEADLINE}" centered, Inter Bold, lowercase
- Middle (25-70%): Smartphone mockup centered and enlarged nearly full-width, screen showing full tracker dashboard with circular progress ring, streak counter, ascending line chart, same color specs as base
- Lower-mid (70-85%): Single floating white metric card with hero number "-{WEIGHT_DELTA}KG EM {STREAK_DAYS} DIAS"
- Lower (85-95%): Full-width green CTA button "{CTA_TEXT}"
- Bottom strip (95-100%): micro-copy "Grátis por 7 dias" small gray text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita Tracker"` |
| `PRODUCT_CATEGORY` | sim | `"health-supplement"` | `"fitness-app"` / `"wellness-habit"` |
| `PRODUCT_STYLE` | sim | `"clean-saas"` | `"clean-saas"` / `"premium"` / `"playful"` |
| `HEADLINE` | sim | — | `"Dia 47. Você não parou."` |
| `STREAK_DAYS` | sim | — | `"47"` |
| `WEIGHT_DELTA` | sim | — | `"4.2"` (kg perdidos, sem sinal) |
| `WORKOUTS_COUNT` | sim | — | `"23"` |
| `PRIMARY_METRIC_LABEL` | sim | `"PESO"` | `"PESO"` / `"MEDIDAS"` / `"ENERGIA"` |
| `TONE` | sim | `"motivational"` | `"motivational"` / `"celebratory"` / `"data-driven"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"VER MEU PROGRESSO"` | `"CONTINUAR A JORNADA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_ACCENT_OVERRIDE` | não | `"#10B981"` | `"#F97316"` (laranja energia) |
| `DARK_MODE` | não | `false` | `true` (fundo #0F172A) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (accountability):**
```
47 dias. Sem falhar um.

É isso que 3g de creatina todo dia constrói — não só massa muscular, mas o hábito de aparecer pra si mesmo.

✅ Dose medida (sem peso extra no shake)
✅ Sem sabor (entra no café, suco, água)
✅ Frasco de 300g rende 100 dias

Clica pra ver onde você pode estar no dia 47.
```

**Primary Text — Variação B (dados + prova):**
```
A ciência diz: creatina só funciona se você tomar TODO dia.

Por isso criamos o tracker gratuito — já tem +8 mil brasileiros 55+ marcando o streak.

Depois de 4 semanas seguidas, 89% relatam mais disposição pra subir escada.

Começa hoje. Dia 1 é só apertar o botão.
```

**Primary Text — Variação C (transformação):**
```
Ontem ele marcou dia 47.

Há 48 dias, subia escada ofegando. Hoje, faz musculação 3x por semana.

Creatina Douravita + 1 minuto por dia marcando o check-in.

É isso. Sem fórmula mágica.
```

**Título do anúncio (headline):**
- A: `47 dias sem falhar`
- B: `Seu músculo tem memória`
- C: `Check-in diário grátis`

## Variações A/B do Formato

1. **V1 — Dark Mode:** fundo #0F172A + cards em #1E293B, accent verde #34D399 mais vivo. Percepção "premium tech" / smartwatch. Use quando audiência é tech-savvy ou produto mira athletes performance.
2. **V2 — Antes/Depois split:** divida o card em 2 colunas — esquerda "Dia 1: 75kg" com gráfico flat; direita "Dia 47: 70.8kg" com gráfico descendente. Comparação explícita.
3. **V3 — Gráfico Hero:** remova o smartphone e transforme o gráfico de linhas em elemento principal que ocupa 60% do frame. Headline embutido dentro do gráfico. Mais clean, menos "app ad" — bom para audiência cética de promessa digital.

## Compliance (BR)

- **CDC Art. 37:** dados de progresso mostrados (peso, streak) devem ser plausíveis e representativos de usuários reais — inventar "-10kg em 7 dias" é propaganda enganosa.
- **Meta Ads:** política de saúde proíbe "before/after" explícito com zoom em corpo. Manter visualização em dados/números, não fotos de corpo com perda de peso.
- **ANVISA (suplementos):** nunca prometer emagrecimento ou cura pela imagem — creatina/multi não emagrecem. Focar em "energia", "disposição", "força", termos permitidos.

## Export Specs

- Formato: PNG (preferido, UI crisp sem compressão) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F263-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Ícones de status bar (bateria, sinal, hora) no topo do mockup — adicione overlay em Figma
- Logo Douravita pequeno no rodapé
- QR code de app store
- Termos legais em fonte pequena ("resultados variam")
- Selo ANVISA / RD
- Asterisco de disclaimer

## Erros Comuns

1. **Gráfico com números implausíveis:** streak de 300 dias ou -15kg em 30 dias ativa ceticismo e Meta reprova. Mantenha valores realistas (30-90 dias, -2 a -5kg).
2. **UI genérica sem branding:** o tracker precisa parecer especificamente do seu produto (cor, fonte, micro-label). Mockup "generic app" não converte porque não ancora marca.
3. **Métrica secundária competindo com principal:** se o peso e o streak têm o mesmo tamanho tipográfico, o olho perde o foco. Hierarquia: 1 métrica hero + 2 satélites menores.
