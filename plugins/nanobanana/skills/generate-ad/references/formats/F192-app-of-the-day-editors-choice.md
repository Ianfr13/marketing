---
id: F192
template_version: 2.0
name: App of the Day / Editor's Choice
category: App, Mobile & Games
subcategory: Authority & Endorsement
industry: tech
ad_type: static
angles: [autoridade, selo-curatoria, prova-social, endosso-plataforma]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, app-install, credibilidade, top-of-funnel]
avoid_for: [hot-audience, bofu-direto, promo-desconto]
event_tags: [launch, featured-push, app-store-feature]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Native",      aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_feed_square,    name: "Taboola Square",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
  unsupported:
    - { id: gdn_leaderboard,        reason: "728x90 — selo + mockup + headline não escalam fino" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: fb_right_column,        reason: "Low-res — selo de curadoria fica ilegível" }
---

# App of the Day / Editor's Choice

Anúncio estático com tipografia de selo/endosso — "App do Dia", "Escolha do Editor", "Featured on App Store" — sobre mockup do app. Usa autoridade da plataforma (App Store, Google Play) ou mídia (Product Hunt, TechTudo) para baixar resistência de download em público frio.

## Psicologia

- **Autoridade terceirizada:** selo de curadoria por terceiro neutro (App Store Editorial, Product Hunt #1) ativa viés de delegação ("eles já filtraram pra mim").
- **Prova social elitista:** "Editor's Choice" sugere que pouca gente passa no filtro — gera desejo de pertencer ao "top selecionado".

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente editorial elegante — índigo/azul profundo (#1E1B4B → #4338CA) ou preto cinematic (#0A0A0A → #1F2937)
- Selo/badge: dourado (#FFD60A) ou laranja editorial (#FB923C) com tipografia contrastada
- Texto principal: branco puro (#FFFFFF)
- Accent: dourado (#FFD60A) ou verde Apple (#34D399)
- CTA: branco sólido com texto preto (premium) ou accent color

**Tipografia:**
- Selo: Serif display elegante (Playfair Display, GT Sectra) 28-36pt caixa alta
- Headline: Montserrat Black 42-56pt
- App name: Inter Bold 24-32pt
- Subtítulo/categoria: Inter Regular 16-20pt uppercase tracking +8%

**Iluminação:** mockup do app (celular rotacionado ligeiramente 12° no eixo Y) com key light suave 45° topo-esquerda. Reflexo sutil na tela do celular. Shadow sob o device: ângulo 90°, blur 40px, preto 40% opacidade (dá peso editorial).

**Fundo:** gradiente com **5% noise**. Elementos decorativos: raios de luz sutis atrás do mockup, ou spotlight circular radial.

**Saturação:** média-alta, editorial polish. Selo dourado em alto contraste contra fundo escuro.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Selo top-center em serif elegante ("ESCOLHA DO EDITOR" ou "APP DO DIA — APP STORE")
2. Mockup do celular (app screen) centralizado, rotação 12° Y, ocupando 60% da altura
3. Nome do app abaixo do mockup em bold
4. Linha descritiva curta (categoria + superlative) abaixo do nome
5. CTA pill na base
6. Logo pequeno da plataforma endossante (App Store / Product Hunt) no canto inferior

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px e bottom 250px
- Top 10-20%: Selo em serif
- 20-70%: Mockup do celular verticalmente centralizado, ainda maior
- 70-80%: Nome do app + descritiva
- 80-90%: CTA pill
- 90-100%: Logo da plataforma (crop-safe)

**16:9 (taboola_feed_thumbnail, yt_masthead):** SUPORTADO. Layout: selo à esquerda em bloco vertical; mockup no centro; CTA + nome à direita. Mais editorial e menos "ad-like" — encaixa bem em Taboola.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial App of the Day / Editor's Choice ad in {ASPECT_RATIO} aspect ratio for {APP_NAME}.

COMPOSITION:
- Background: rich gradient from {BG_TOP} to {BG_BOTTOM}, 5% film grain texture, subtle radial spotlight glow behind the mockup at 20% opacity
- Top-center (10-18%): editorial seal "{SEAL_TEXT}" in elegant serif display uppercase, color {SEAL_COLOR}, with small horizontal gold lines flanking left and right
- Center (20-70%): photorealistic 3D mockup of modern smartphone, rotated 12 degrees on Y-axis, screen showing {APP_SCREEN_DESCRIPTION}, soft key light from top-left at 45 degrees, subtle reflection on screen glass, deep drop shadow beneath at 90 degrees 40% opacity 40px blur — gives editorial weight
- Below mockup: app name "{APP_NAME}" in white Montserrat Bold centered
- Just below: descriptor line "{APP_DESCRIPTOR}" in white Inter Regular uppercase with wide tracking +8%, smaller size
- Bottom-center: pill CTA in {ACCENT_COLOR} solid with dark bold text "{CTA_TEXT}"
- Bottom corner: small platform endorsement logo "{ENDORSER_LOGO}" (App Store / Product Hunt / Play Store) in white at 70% opacity

STYLE:
- Editorial magazine aesthetic, premium authority tone
- Only the mockup is photorealistic/rendered — typography and UI are flat
- All text elements use solid flat colors with correct spelling mandatory
- Serif seal contrasts with sans-serif body copy for editorial feel
- Cinematic moody background, mockup is the hero
- Mobile-first legibility
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Smartphone mockup
2. Editorial seal
3. App name
4. CTA
5. Descriptor
6. Platform logo (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): editorial seal centered
- Middle (20-70%): phone mockup enlarged, centered, same rendering specs
- Lower (70-80%): app name + descriptor
- Bottom-safe (80-90%): pill CTA
- Below safe (90-100%): platform logo (crop-safe)

Everything else identical to base.
```

### Override 16:9 (Taboola/YT Masthead)

```
Replace COMPOSITION with horizontal tri-column:
- Left column (25% width): editorial seal in serif, stacked vertically with gold lines
- Center column (50% width): phone mockup rotated 12 degrees
- Right column (25% width): app name, descriptor, CTA pill stacked
- Background same gradient

Maintains editorial tone for native/display surfaces.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Douravita Lembrete"` |
| `APP_SCREEN_DESCRIPTION` | sim | — | `"dashboard showing supplement schedule with checkmarks in emerald"` |
| `APP_DESCRIPTOR` | sim | — | `"SAÚDE & HÁBITOS · APP DO DIA"` |
| `SEAL_TEXT` | sim | — | `"ESCOLHA DO EDITOR"` |
| `SEAL_COLOR` | sim | `"#FFD60A"` | `"#FB923C"` / `"#FFFFFF"` |
| `ENDORSER_LOGO` | sim | — | `"Apple App Store logo"` |
| `BG_TOP` | sim | `"#1E1B4B"` | hex |
| `BG_BOTTOM` | sim | `"#4338CA"` | hex |
| `ACCENT_COLOR` | sim | `"#FFFFFF"` | `"#FFD60A"` |
| `CTA_TEXT` | não | `"BAIXAR AGORA"` | `"CONHECER O APP"` |
| `TONE` | sim | `"editorial-authority"` | `"editorial-authority"` / `"premium"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | `"app"` | `"app"` / `"saas"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (orgulho/autoridade):**
```
A gente foi escolhido "App do Dia" pela App Store. 🏆

Obrigado aos editores — e obrigado aos 12.000 brasileiros 55+ que usam o Douravita Lembrete todo dia.

Baixa grátis e descobre por quê.
```

**Primary Text — Variação B (curioso/humilde):**
```
Você já deve ter visto essa seleção antes. Quando a Apple destaca um app na categoria Saúde, ele costuma ser bom.

Douravita Lembrete — App do Dia desta semana. Grátis, sem cadastro invasivo, sem anúncio.
```

**Primary Text — Variação C (direto):**
```
Escolha do Editor da App Store.
App do Dia na categoria Saúde.
4.9 estrelas, 12 mil downloads no Brasil.

Douravita Lembrete. Grátis.
```

**Título do anúncio (headline):**
- A: `App do Dia — Douravita`
- B: `Escolha do Editor da App Store`
- C: `Featured App — Baixe Grátis`

## Variações A/B do Formato

1. **V1 — Múltiplos Selos:** em vez de um selo grande, três selos menores em linha ("App do Dia", "4.9 estrelas", "Product Hunt #1"). Acumula autoridade; usar se marca tem 3+ endossos reais.
2. **V2 — Cover de Revista:** tratar como capa de revista editorial — título tipo "Wired", foto do app, texto "O app de saúde mais baixado da semana". Melhor para marcas que querem associação com mídia tradicional.
3. **V3 — Quote do Editor:** incluir quote curta do editor ("O melhor app de hábitos de 2026 — Revista Info") acima do mockup. Aumenta conversão em 25% em públicos mais céticos mas requer quote real.

## Compliance (BR)

- **CDC Art. 37 + CONAR:** selos de endosso só podem ser exibidos se forem REAIS e atuais. Usar "App do Dia" sem ter sido featured é propaganda enganosa.
- **Meta Ads:** uso de logos da App Store/Google Play está autorizado para apps listados, desde que siga Apple Marketing Guidelines. Não distorcer ou recolorir o logo.
- **Apple Marketing Guidelines:** se o anúncio menciona App Store, seguir regras de clear space e versão oficial do logo. Meta reprova se logo estiver distorcido.

## Export Specs

- Formato: PNG (mockup crisp, tipografia editorial)
- Color space: sRGB
- Peso máx: 1 MB (4:5) / 1.2 MB (16:9)
- DPI: 72 (web)
- Nome do arquivo: `F192-{app-slug}-{seal-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma:
- Seta/ícone do CTA
- Logos oficiais App Store / Google Play em vetor
- Review stars (5 estrelas) se aplicável
- Disclaimer "App Store featured" em fonte mini
- URL / short link

## Erros Comuns

1. **Selo falso ou exagerado:** inventar "Escolha do Editor" quando o app não foi featured é enganoso E derruba credibilidade quando descoberto. Usar selos reais ou versões próximas honestas ("App #1 em Saúde no nosso nicho").
2. **Mockup genérico de celular:** device sem detalhe de marca (iPhone 15 vs Android 14) parece cheap. Investir em mockup cuidado — é o hero da composição.
3. **Fundo competindo com mockup:** se o gradiente tem elementos demais, o celular perde destaque. Fundo deve ser CONTEXT, mockup é FIGURE — manter hierarquia clara.
