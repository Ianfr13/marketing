---
id: F193
template_version: 2.0
name: Update / New Version Card
category: App, Mobile & Games
subcategory: Product Update & Re-engagement
industry: tech
ad_type: static
angles: [novidade, reativacao, progresso-produto, feature-launch]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [reativacao, feature-awareness, retargeting-instalados, lancamento]
avoid_for: [cold-audience-nunca-ouviu, b2b-enterprise-conservador]
event_tags: [version-release, feature-launch, changelog-push]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — changelog técnico não é contexto editorial" }
    - { id: taboola_midarticle,     reason: "Idem" }
    - { id: yt_masthead,            reason: "16:9 — bullet list de features não escala wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para features" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: fb_right_column,        reason: "Low-res — version number e features ilegíveis" }
    - { id: fb_marketplace,         reason: "Marketplace é shopping, update tech não fit" }
---

# Update / New Version Card

Anúncio estático que comunica lançamento de nova versão do app com badge "v2.0 / NEW" + bullet list das features principais. Usar para reativar usuários dormentes, gerar curiosidade sobre evolução do produto e trazer de volta quem desinstalou por versão antiga.

## Psicologia

- **Novidade como permissão para reavaliar:** usuários que saíram por alguma limitação reabrem a decisão quando a marca sinaliza "resolvemos X" — viés de atualização de crença.
- **Progresso percebido = vida do produto:** app que lança updates frequentes é visto como "vivo e cuidado"; app silencioso é visto como "abandonado". Sinal forte de confiança.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente tech moderno — roxo (#7C3AED → #4C1D95) ou azul elétrico (#0EA5E9 → #1E3A8A)
- Badge "NEW": amarelo neon (#FBBF24) ou verde-menta (#34D399) com texto preto
- Version number: branco puro em bold grande
- Texto principal: branco (#FFFFFF)
- Feature bullets: checkmarks em accent color
- CTA: accent color sólido com texto escuro

**Tipografia:**
- Version number (v2.0): Montserrat Black 64-80pt (hero element)
- Badge "NEW": Inter ExtraBold 16pt uppercase tracking +10%
- Headline: Montserrat Bold 32-40pt
- Feature bullets: Inter SemiBold 20-24pt

**Iluminação:** plano flat para UI, mas mockup do app opcional com luz 45° topo-esquerda. Badge "NEW" tem glow sutil 8px ao redor na cor do badge (opacidade 40%).

**Fundo:** gradiente com **5% noise** + opcional "tech texture" sutil (linhas de circuito muito desfocadas, 10% opacidade) ou partículas hexagonais. Ou limpo flat.

**Saturação:** média-alta, tech-forward. Version number em branco puro para máximo pop; bullets em branco também.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Badge "NEW" ou "NOVA VERSÃO" top-left (chip arredondado)
2. Version number GIGANTE top-center ou center-left ("v2.0") — maior elemento
3. Nome do app + "está no ar" ou subtítulo abaixo do version number
4. Bullet list de 3 features com checkmarks no lado direito/inferior
5. Mockup pequeno do app (opcional) à direita
6. CTA full-width na base ("Atualizar agora" / "Ver o que mudou")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px e bottom 250px
- Top 10-20%: Badge "NEW" centralizado
- 20-45%: Version number gigante centralizado
- 45-55%: Nome do app + subtítulo
- 55-80%: 3 features com checkmarks empilhadas
- 80-90%: CTA pill
- 90-100%: Logo (crop-safe)

**16:9:** NÃO SUPORTADO. Version card funciona em vertical/quadrado. Para anúncio wide usar F194 (changelog horizontal banner).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a modern Update New Version Card ad in {ASPECT_RATIO} aspect ratio for {APP_NAME} version {VERSION_NUMBER}.

COMPOSITION:
- Background: tech gradient from {BG_TOP} to {BG_BOTTOM}, 5% film grain texture, optional subtle hexagonal or circuit pattern at 10% opacity for depth
- Top-left: rounded chip badge "{BADGE_TEXT}" in {ACCENT_COLOR} solid fill with small dark bold text, subtle 8px glow in same color at 40% opacity around the badge
- Upper-center or center-left: massive version number "{VERSION_NUMBER}" in white Montserrat Black, occupying 30% of image height, hero element, flat solid
- Just below version: app name "{APP_NAME}" + tagline "{TAGLINE}" in white bold medium, 1 line each
- Right side or below (depending on aspect): three feature bullets stacked vertically
  - Each bullet: checkmark circle in {ACCENT_COLOR} + feature text "{FEATURE_1}" / "{FEATURE_2}" / "{FEATURE_3}" in white Inter SemiBold
- Bottom-center: rectangular or pill CTA button in {ACCENT_COLOR} solid with dark bold text "{CTA_TEXT}"

STYLE:
- Tech-forward modern aesthetic, clean flat UI design
- Version number is the visual hero — dominant scale
- All text elements use solid flat colors with correct spelling mandatory
- Zero photography unless app mockup included (small, supporting)
- Slight celebratory mood without being juvenile
- Mobile-first legibility
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Version number
2. Badge "NEW"
3. Three features
4. CTA
5. Tagline (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical center-stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): badge "NEW" centered
- 20-45%: version number enlarged, centered
- 45-55%: app name + tagline
- 55-80%: three feature bullets stacked vertically, aligned left
- Bottom-safe (80-90%): pill CTA
- Below safe (90-100%): logo or URL (crop-safe)

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Douravita Lembrete"` |
| `VERSION_NUMBER` | sim | — | `"v2.0"` |
| `BADGE_TEXT` | sim | `"NOVA VERSÃO"` | `"NEW"` / `"ATUALIZADO"` |
| `TAGLINE` | sim | — | `"Mais rápido. Mais bonito."` |
| `FEATURE_1` | sim | — | `"Tema escuro nativo"` |
| `FEATURE_2` | sim | — | `"Integração Apple Health"` |
| `FEATURE_3` | sim | — | `"Widget de streak"` |
| `BG_TOP` | sim | `"#7C3AED"` | hex |
| `BG_BOTTOM` | sim | `"#4C1D95"` | hex |
| `ACCENT_COLOR` | sim | `"#FBBF24"` | `"#34D399"` |
| `CTA_TEXT` | não | `"ATUALIZAR AGORA"` | `"VER O QUE MUDOU"` |
| `TONE` | sim | `"tech-celebratory"` | `"tech-celebratory"` / `"professional"` |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"premium"` |
| `PRODUCT_CATEGORY` | sim | `"app"` | `"app"` / `"saas"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (orgulho tech):**
```
Douravita Lembrete v2.0 tá no ar. 🚀

O que chegou:
✅ Tema escuro (finalmente)
✅ Integração com Apple Health e Google Fit
✅ Widget de streak — olha seu progresso sem abrir o app

Abre a App Store ou Play Store e atualiza.
```

**Primary Text — Variação B (reativação):**
```
Faz tempo que você não abre o Douravita Lembrete?

A gente escutou os feedbacks e lançou a v2.0 com 3 updates que você pediu:
- Tema escuro
- Sync com Apple Health
- Widget de streak

Vem dar uma olhada.
```

**Primary Text — Variação C (direto):**
```
v2.0 liberada.

3 novidades que valem o update de 20MB.
Atualiza pela loja.
```

**Título do anúncio (headline):**
- A: `Douravita v2.0 Disponível`
- B: `Nova Versão — 3 Updates Importantes`
- C: `O App Ficou Melhor — Atualiza`

## Variações A/B do Formato

1. **V1 — Before/After Screens:** mockup do app versão antiga à esquerda (dessaturada) + versão nova à direita (vibrante). Comunica evolução visual direto; melhor para redesign major.
2. **V2 — Changelog Tipográfico:** sem version number gigante; substitui por lista de 5 features numeradas ("1. Tema escuro / 2. Sync / 3. Widget ..."). Vira "release notes" editorial. Para updates com muitas features.
3. **V3 — Single Feature Highlight:** descarta os 3 bullets e foca em UMA feature killer (ex: "TEMA ESCURO CHEGOU") em hero tipográfico. Para quando a feature é o pedido #1 da base.

## Compliance (BR)

- **CDC Art. 30:** features anunciadas devem estar efetivamente disponíveis no momento do anúncio. Lançar "em breve" como se fosse disponível é propaganda enganosa.
- **Meta Ads:** Meta aceita ad de update sem fricção; manter linguagem honest (evitar "v10.0" quando é patch pequeno — queima credibilidade).
- **App Stores Guidelines:** se mencionar App Store / Play Store, seguir naming e versioning oficial (Apple recomenda "Available on the App Store").

## Export Specs

- Formato: PNG (version number crisp)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F193-{app-slug}-{version}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma:
- Seta/ícone do CTA
- Logos oficiais App Store / Google Play
- QR code para deep link de update
- Link para changelog completo
- Logo da marca no rodapé

## Erros Comuns

1. **Versão numeração confusa:** pular de "v1.2" para "v5.0" sem razão queima confiança. Semver real ou naming consistente (v2.0 só se for major update).
2. **Features genéricas:** "Performance improvements" e "Bug fixes" não convertem. Feature bullet precisa ser concreto + benefício ("Tema escuro" + "reduz cansaço visual 40%").
3. **CTA errado para audiência:** para usuários ativos use "Atualizar agora"; para churned use "Ver o que mudou" (não assuma que ainda têm o app instalado).
