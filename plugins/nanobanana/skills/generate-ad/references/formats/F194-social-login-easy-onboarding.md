---
id: F194
template_version: 2.0
name: Social Login / Easy Onboarding
category: App, Mobile & Games
subcategory: Friction Removal & Onboarding
industry: tech
ad_type: static
angles: [friccao-zero, conveniencia, onboarding-rapido, conversao-instalacao]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [app-install, cadastro-rapido, conversao-lead, cold-to-install]
avoid_for: [premium-luxo, b2b-enterprise, privacy-first-audience]
event_tags: [launch, onboarding-campaign, signup-push]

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
    - { id: taboola_feed_thumbnail, reason: "Native — logos de terceiros Google/Apple podem violar guidelines" }
    - { id: taboola_midarticle,     reason: "Idem" }
    - { id: yt_masthead,            reason: "16:9 — stack de botões de login vertical não funciona wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para 3 botões sociais + headline" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: fb_right_column,        reason: "Low-res — logos pequenos ilegíveis" }
    - { id: fb_marketplace,         reason: "Contexto não casa com onboarding de app" }
---

# Social Login / Easy Onboarding

Anúncio estático que mostra a tela de login social do app (Google / Apple / Facebook) como hero — comunica "entre em 1 toque" e mata a objeção de formulário longo. Ideal para apps onde o cadastro é maior barreira de instalação.

## Psicologia

- **Fricção zero percebida:** ver o botão "Continuar com Google" já disponível elimina antecipadamente a dor do formulário; usuário instala sabendo que pode começar em 5 segundos.
- **Endosso por associação:** botões Google/Apple emprestam autoridade — "se os grandes confiam nele pra autenticar, o app é sério".

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente suave ou cor da marca dessaturada (#F8F9FA base, ou cor da marca com 15% opacidade)
- Device mockup: moldura de celular pode ser presente (realista) ou apenas a screen
- Botões sociais: cores oficiais de cada plataforma (preto Apple, branco/azul Google, azul Facebook)
- Texto principal: #111827 (quase preto) sobre fundo claro
- CTA/headline: cor da marca em bold

**Tipografia:**
- Headline: Montserrat Bold 36-44pt
- "Continuar com X": SF Pro Semibold (iOS) ou Roboto Medium (Android) — dentro dos botões
- Subtítulo: Inter Regular 18-20pt

**Iluminação:** mockup do celular com key light suave 45° topo-esquerda; drop shadow sob o device ângulo 90° blur 30px preto 20% opacidade. Tela do celular com highlight sutil (reflexo de luz ambiente).

**Fundo:** limpo flat ou gradiente sutil (<8% variação). Opcional: elementos geométricos muito suaves no fundo (círculos grandes 10% opacidade) para dar movimento sem competir.

**Saturação:** baixa no fundo; botões sociais nas cores oficiais (alta saturação); headline em contraste forte.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Headline top-center (1-2 linhas) — "Entra em 1 toque"
2. Mockup do celular centralizado ou à direita, rotação 8° Y, mostrando a tela de login
3. Na tela do mockup: logo do app no topo + 3 botões sociais empilhados
4. Subtítulo abaixo do mockup: "Sem cadastro. Sem senha."
5. CTA full-width na base

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px e bottom 250px
- Top 10-18%: Headline
- 18-78%: Mockup do celular verticalmente centralizado (escala maior), tela completa visível com os 3 botões sociais
- 78-88%: Subtítulo + CTA pill
- 88-100%: Logo (crop-safe)

**16:9:** NÃO SUPORTADO. Mockup vertical não funciona em wide. Para 16:9 usar F188 (tutorial 3 steps).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean Social Login Easy Onboarding ad in {ASPECT_RATIO} aspect ratio for {APP_NAME}.

COMPOSITION:
- Background: soft off-white #F8F9FA with subtle {BRAND_COLOR} tint at 10% opacity, optional two large soft-blurred circles in {BRAND_COLOR} at 8% opacity for gentle depth
- Top-center (10-20%): headline "{HEADLINE}" in dark navy #111827 Montserrat Bold, max 2 lines, centered
- Center-right or center (depending on aspect): photorealistic 3D mockup of modern smartphone, rotated 8 degrees on Y-axis, showing the app login screen:
  - App logo "{APP_LOGO_DESCRIPTION}" at top of mockup screen
  - Welcome text "{WELCOME_TEXT}" below logo, small
  - Three social login buttons stacked vertically with 12px gap:
    - Black button with white Apple logo and "Continuar com Apple" in SF Pro Semibold
    - White button with multicolor Google logo and "Continuar com Google" in Roboto Medium
    - Blue {FACEBOOK_BLUE} button with white Facebook logo and "Continuar com Facebook" in system font
  - Small "ou cadastre-se com email" link in gray below the social buttons
- Phone lighting: soft key light top-left 45 degrees, subtle screen reflection highlight, drop shadow beneath 90 degrees 20% opacity 30px blur
- Below or beside mockup: subtitle "{SUBTITLE}" in dark gray Inter Regular
- Bottom-center: rectangular CTA button in {ACCENT_COLOR} solid with white bold text "{CTA_TEXT}"

STYLE:
- Clean friction-free aesthetic, trust-first
- Mockup is the hero, everything else supporting
- Social buttons follow OFFICIAL brand colors (Apple black, Google white/multicolor logo, Facebook blue #1877F2)
- All text elements use solid flat colors with correct spelling mandatory
- Mobile-first legibility
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Phone mockup with login buttons
2. Headline
3. CTA
4. Subtitle (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical centered mockup:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-18%): headline centered
- Middle (18-78%): phone mockup enlarged and centered, full login screen visible
- Lower (78-88%): subtitle + pill CTA
- Below safe (88-100%): logo or URL (crop-safe)

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Douravita Lembrete"` |
| `APP_LOGO_DESCRIPTION` | sim | — | `"emerald green D icon with supplement pill symbol"` |
| `HEADLINE` | sim | — | `"ENTRA EM 1 TOQUE"` |
| `WELCOME_TEXT` | sim | `"Bem-vindo"` | `"Vamos começar"` |
| `SUBTITLE` | sim | — | `"Sem cadastro. Sem senha. Sem lerdeza."` |
| `BRAND_COLOR` | sim | `"#10B981"` | hex |
| `ACCENT_COLOR` | sim | `"#10B981"` | hex |
| `FACEBOOK_BLUE` | sim | `"#1877F2"` | `"#1877F2"` (oficial) |
| `CTA_TEXT` | não | `"BAIXAR APP"` | `"INSTALAR GRÁTIS"` |
| `TONE` | sim | `"friction-free"` | `"friction-free"` / `"professional"` |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"playful"` |
| `PRODUCT_CATEGORY` | sim | `"app"` | `"app"` / `"saas"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (direta):**
```
Cadastro em app de saúde costuma ser chato. No Douravita, a gente resolveu.

1 toque com sua conta Apple, Google ou Facebook e pronto — tá lá dentro, configurando seus lembretes.

Baixa grátis na loja.
```

**Primary Text — Variação B (dor específica):**
```
Sabe quando você baixa um app e já precisa:
- criar senha nova
- confirmar email
- passar por OTP

A gente pulou tudo isso. 1 toque e você tá dentro.

Douravita Lembrete — grátis.
```

**Primary Text — Variação C (curto):**
```
1 toque. Sem senha. Sem espera.

Douravita Lembrete — o app que lembra seu suplemento.
Grátis na App Store e Play Store.
```

**Título do anúncio (headline):**
- A: `Entra em 1 Toque`
- B: `Sem Cadastro — Só Usar`
- C: `Login Social — Começa Agora`

## Variações A/B do Formato

1. **V1 — Timer de Onboarding:** acima do mockup, cronômetro "00:05" mostrando "tempo médio do primeiro uso". Quantifica a promessa de rapidez. Bom para comparação com concorrente pesado.
2. **V2 — Split UI Comparativa:** esquerda com formulário antigo (10 campos, cinza) + direita com tela de login social (3 botões). "Antes vs Agora". Mais persuasivo para audiência que teme onboarding complicado.
3. **V3 — Privacy-First:** em vez de Apple/Google/Facebook, mostrar botão "Continuar anônimo" + "Criar conta depois". Para audiência preocupada com dados. Muda o ângulo de conveniência para privacidade.

## Compliance (BR)

- **LGPD:** se o app coleta dado via login social, deve informar (landing/app onboarding) quais dados são pegos. O anúncio em si está ok mostrando só a UI.
- **Meta Ads:** uso dos logos Google/Apple/Facebook nos botões é permitido quando usa o app para autenticação real. Distorcer logos → reprovação.
- **Apple/Google Branding Guidelines:** botões devem respeitar tamanho mínimo dos logos e cores oficiais; Apple exige botão "Continuar com Apple" em apps iOS que tenham login social (se não tiver, anúncio enganoso).

## Export Specs

- Formato: PNG (logos sociais crisp)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F194-{app-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma:
- Seta/ícone do CTA
- Logos oficiais App Store / Play Store vetoriais
- Disclaimer de privacidade ("seus dados ficam seus")
- URL / short link

## Erros Comuns

1. **Logos sociais mal renderizados:** Google Sign-In tem 4 cores oficiais específicas — renderizar em monocromático quebra diretriz do Google e reprova no Meta. Usar versões oficiais.
2. **Mockup com app não-relacionado:** se o mockup mostra uma tela de login genérica sem branding do APP anunciado, o usuário não associa. SEMPRE colocar o logo do app no topo da tela do mockup.
3. **Headline longa demais:** mais de 6 palavras dilui a promessa de "1 toque". Manter headline curta e assertiva; toda a mensagem é "é rápido".
