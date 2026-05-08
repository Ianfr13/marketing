---
id: F268
template_version: 2.0
name: Wearable / Tracker Feature
category: Saúde
subcategory: Wearables & Biometric Tech
industry: health
ad_type: static
angles:
- tecnologia
- dados-biometricos
- feature-showcase
- quantified-self
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- feature-launch
- retargeting-warm
- app-install
avoid_for:
- cold-audience
- brand-awareness-puro
- premium-fashion
event_tags:
- new-year
- back-to-gym
- tech-launch
- black-friday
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
  - id: taboola_feed_thumbnail
    name: Taboola Feed Thumbnail
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_feed_square
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: taboola_midarticle
    reason: 16:9 suportado em masthead mas mid-article pede tom editorial, não product
  - id: gdn_leaderboard
    reason: 728x90 — display de métricas do tracker não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para device + dados
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — UI do wearable fica ilegível
template_color_defaults:
  BG_PRIMARY: '#0A0A0B'
  BG_SECONDARY: '#1C1C1E'
  TEXT_PRIMARY: '#FFFFFF'
  CTA_TEXT: '#FFFFFF'
---

# Wearable / Tracker Feature

Anúncio estático que destaca uma feature específica de um wearable (heart rate, recovery score, HRV, sleep stages, VO2 max). Hero é o device em close com a tela ativa mostrando o dado, + callouts periféricos apontando para elementos-chave. Usar para retargeting de audiência que conhece a marca mas não conhece essa feature específica, ou para launch de nova versão/feature. A exatidão dos dados mostrados é o pilar da credibilidade.

## Psicologia

- **Quantified-Self & sensação de controle:** ver métrica pessoal numérica ativa ilusão de controle sobre saúde — apela ao perfil mofu que já decidiu "quero me cuidar" mas precisa de ferramenta.
- **Authority via tech-precision:** device bem renderizado com UI crível sinaliza que "a marca investiu em engenharia" — transferência de confiança técnica para decisão de compra.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente escuro grafite (#0A0A0B → #1C1C1E) ou off-white técnico (#F5F5F7 para branded Apple-style)
- Device: materiais reais (aço escovado, silicone preto, cerâmica)
- UI do wearable: accent vermelho-coral (#FF3B30) para alertas, verde (#30D158) para zonas saudáveis, azul (#0A84FF) para dados neutros
- Texto principal: branco puro (#FFFFFF) ou grafite (#1C1C1E) em versão light
- Texto secundário: cinza claro (#8E8E93)
- Callout lines: branco 60% opacidade

**Tipografia:**
- Headline: SF Pro Display Bold ou Inter Display Bold 38-44pt caixa baixa ou alta
- UI do wearable: SF Compact ou Roboto Medium pequeno (12-16pt) — replicando UI real
- Labels de callout: Inter Medium 14pt caixa alta tracking amplo
- CTA: Inter SemiBold 20pt

**Iluminação do device:** studio product shot profissional — key light 45° top-esquerda, fill light oposto em 30% intensidade, rim light atrás para separar do fundo. Screen glow do próprio device (backlit realista). Drop shadow: ângulo 90°, blur 60px, preto 35% opacidade, leve inclinação de perspectiva.

**Fundo:** gradiente sutil, pode ter reflexo abstrato da tela do device refletindo no "chão" (aspecto Apple keynote). Sem ruído heavy.

**Saturação:** device mantém cores naturais fiéis; UI do wearable com accent saturado para chamar atenção sobre a métrica. Resto da cena dessaturado (-20% vs normal).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 15%: Headline bold caixa baixa ("Seu coração, a cada 3 segundos.")
2. Centro (60% largura): device hero (smartwatch ou ring) em ângulo 3/4, tela ativa mostrando métrica em destaque
3. Callouts ao redor (2-3): linhas finas brancas saindo do device para labels curtos com métrica específica ("HRV 62ms", "RECOVERY 87%", "ZONA 3")
4. Topo-direita: badge sutil com nome da feature ("NOVO: READINESS SCORE") em caixa alta
5. Base 15%: CTA escuro/branco contrastante "CONHECER A FEATURE"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: Headline centralizado
- 25-65%: Device hero centralizado, maior, tela ativa claramente legível
- 65-80%: 3 callouts stackeados verticalmente, cada um com linha + label + métrica
- 80-90%: CTA full-width
- 90-100%: micro-copy "Disponível via app gratuito"

**16:9 (Taboola, YouTube masthead 1200x628):**
- Layout wide: device hero à esquerda (40%), callouts + texto à direita (60%)
- Headline compacto, 1-2 linhas
- 3 callouts em coluna vertical
- CTA no canto inferior direito
- Aspecto "Apple keynote feature page"

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium tech wearable feature-showcase ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: dark graphite gradient from {BG_PRIMARY} at edges to {BG_SECONDARY} at center, subtle reflection of device screen visible on the implied ground plane, no heavy noise
- Top (15% height): headline "{HEADLINE}" in SF Pro Display or Inter Display Bold lowercase, {TEXT_PRIMARY}, two lines maximum
- Center (60% width): photorealistic studio hero shot of {DEVICE_HERO_VISUAL}, shown at 3/4 angle, active screen clearly displaying {PRIMARY_METRIC_VALUE} and {PRIMARY_METRIC_LABEL}, key light 45 degrees top-left, fill light opposite at 30% intensity, rim light behind, realistic screen glow backlit, drop shadow at 90 degrees 60px blur 35% opacity with slight perspective tilt
- Three thin white callout lines at 60% opacity emerging from different points of the device, each ending at a short label: "{CALLOUT_1_LABEL}: {CALLOUT_1_VALUE}", "{CALLOUT_2_LABEL}: {CALLOUT_2_VALUE}", "{CALLOUT_3_LABEL}: {CALLOUT_3_VALUE}", labels in Inter Medium uppercase tracking wide
- Top-right corner: small pill-shaped badge with "{FEATURE_BADGE}" in caps, white text on dark translucent background
- Bottom (15% height): full-width rounded CTA button in bright accent {ACCENT_COLOR} with white Inter SemiBold text "{CTA_TEXT}"

STYLE:
- Apple-keynote product-photography aesthetic, premium tech positioning
- All typography solid flat colors with correct spelling mandatory
- Device has full studio photographic lighting — callout lines and text are flat
- High legibility of device screen at Instagram thumbnail size
- Editorial tech launch vibe
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Device hero with active screen
2. Primary metric value on screen
3. Headline
4. CTA button
5. Feature badge
6. Callouts (can drop one if needed)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Headline "{HEADLINE}" centered, SF Pro Display Bold
- Middle (25-65%): Device hero centered and larger, active screen readable
- Lower-mid (65-80%): Three callouts stacked vertically, each with thin line + short label + value
- Lower (80-90%): Full-width CTA button "{CTA_TEXT}"
- Bottom (90-100%): micro-copy "Disponível via app gratuito"

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (Taboola/YT wide)

```
Replace COMPOSITION with horizontal split:
- Left 40%: Device hero at 3/4 angle, same lighting
- Right 60%: Top — headline compact 1-2 lines; Middle — three vertical callouts; Bottom-right — CTA
- Same palette and lighting

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita Pulse Ring"` |
| `DEVICE_HERO_VISUAL` | sim | — | `"black titanium smart ring on white marble surface, premium finish"` |
| `PRODUCT_CATEGORY` | sim | `"wearable-tech"` | `"smartwatch"` / `"smart-ring"` / `"fitness-band"` |
| `PRODUCT_STYLE` | sim | `"premium-tech"` | `"premium-tech"` / `"athletic-sport"` / `"minimal-lifestyle"` |
| `HEADLINE` | sim | — | `"Seu coração, a cada 3 segundos."` |
| `PRIMARY_METRIC_LABEL` | sim | — | `"BPM"` / `"HRV"` / `"RECOVERY"` |
| `PRIMARY_METRIC_VALUE` | sim | — | `"68"` / `"87%"` |
| `CALLOUT_1_LABEL` | sim | — | `"HRV"` |
| `CALLOUT_1_VALUE` | sim | — | `"62ms"` |
| `CALLOUT_2_LABEL` | sim | — | `"RECOVERY"` |
| `CALLOUT_2_VALUE` | sim | — | `"87%"` |
| `CALLOUT_3_LABEL` | sim | — | `"ZONA"` |
| `CALLOUT_3_VALUE` | sim | — | `"3"` |
| `FEATURE_BADGE` | sim | — | `"NOVO: READINESS SCORE"` |
| `ACCENT_COLOR` | sim | `"#FF3B30"` | `"#FF3B30"` / `"#0A84FF"` |
| `TONE` | sim | `"tech-premium"` | `"tech-premium"` / `"athletic"` / `"medical-grade"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"CONHECER A FEATURE"` | `"VER TODOS OS DADOS"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (feature reveal):**
```
O Readiness Score já está no Douravita Pulse.

Todo amanhecer, o anel calcula — com base em HRV, sono profundo e temperatura corporal — se seu corpo tá pronto pra treinar forte hoje. Ou se é dia de recuperar.

✅ HRV medido a cada 3 segundos
✅ Bateria 7 dias
✅ Sem assinatura — dados no seu app
✅ Entrega 48h

Atualiza grátis se já tem o anel.
```

**Primary Text — Variação B (dado que surpreende):**
```
Você sabia que 58 BPM em repouso, aos 55 anos, é marcador de longevidade?

O Pulse Ring mede isso 24h. HRV, sono profundo, zonas de treino. Sem assinatura mensal.

R$ 1.490 à vista ou 12x de R$ 149. Entrega em 48h.
```

**Primary Text — Variação C (comparativa):**
```
Oura cobra R$ 800/ano de assinatura. Apple Watch precisa carregar todo dia.

O Pulse Ring da Douravita: 7 dias de bateria, zero mensalidade, e lê HRV com precisão médica.

R$ 1.490. Entrega 48h. Garantia 1 ano.
```

**Título do anúncio (headline):**
- A: `Readiness Score no anel`
- B: `HRV preciso, sem assinatura`
- C: `7 dias de bateria`

## Variações A/B do Formato

1. **V1 — Light Mode Apple-Style:** fundo off-white #F5F5F7, device escuro, texto grafite. Percepção "Apple keynote product page", premium clean. Use quando audiência é tech-affluent 40+.
2. **V2 — Feature-of-the-day:** remova callouts múltiplos, dê zoom em 1 única feature (ex: só HRV) com explicação curta ao lado. Mais dedicado, converte melhor para mofu qualificado.
3. **V3 — Braço humano:** device no pulso/dedo de pessoa real (não isolado), iluminação lifestyle natural. Menos "tech spec", mais "este é você usando". Performa melhor em cold audience.

## Compliance (BR)

- **CDC Art. 37:** dados mostrados (HRV, BPM) precisam ser plausíveis. "Ler HRV com precisão médica" só se o produto tem certificação (Anatel, INMETRO, CE médico).
- **Meta Ads:** wearable não é dispositivo médico salvo certificação. Evitar "diagnóstico", "arritmia", "risco cardíaco" — bloqueio de política de saúde.
- **ANVISA:** se reivindica "precisão médica" → precisa de registro como dispositivo médico classe I/II. Se é wellness-grade, deixar claro.
- **Garantia:** período declarado tem que constar nos termos de compra. 1 ano é padrão BR para eletrônicos.

## Export Specs

- Formato: PNG (preferido, device crisp + gradientes limpos) ou JPG 95% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F268-{produto-slug}-{feature-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Logo da marca miniatura no rodapé
- Selos Anatel / INMETRO / CE
- QR code para app download
- Termos legais ("resultados variam", "não é dispositivo médico")
- URL curta
- Ícones de store (adicionar em Figma)

## Erros Comuns

1. **UI do wearable ilegível:** se o número na tela do device não lê a 200px, o cérebro perde o ponto. Tela do device tem que ser o segundo hero.
2. **Callouts demais (5+):** mais de 3 callouts viram poluição e ninguém lê nenhum. Ficar em 2-3 no máximo, ranked por relevância.
3. **Métricas implausíveis:** "HRV 120ms" ou "BPM 35 em repouso" ativa desconfiança. Ficar em valores realistas (HRV 40-80ms, BPM 50-75).
