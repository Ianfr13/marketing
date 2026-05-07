---
id: F181
template_version: 2.0
name: App Store Badge / Rating Card
category: Mobile Apps & Games
subcategory: App Install & Rating Showcase
industry: tech
ad_type: static
angles: [prova-social, rating-autoridade, app-install, legitimidade]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [app-install, social-proof, rating-transfer, mobile-first]
avoid_for: [desktop-only-saas, b2b-enterprise, premium-luxo-sem-rating]
event_tags: [app-launch, rating-milestone, featured-by-apple]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical, recommended: true }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920", recommended: true }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — logos App Store/Google Play em ad violam editorial" }
    - { id: taboola_feed_square,    reason: "Native — CTA de download é reprovado" }
    - { id: taboola_midarticle,     reason: "Native — rating stars parecem overpromo" }
    - { id: yt_masthead,            reason: "Formato 16:9 — layout vertical do app ícone+rating não funciona" }
    - { id: gdn_leaderboard,        reason: "728x90 — ícone + rating + CTA não cabem" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: gdn_large_mobile,       reason: "320x100 — espaço insuficiente pra ícone + rating" }
    - { id: fb_right_column,        reason: "Low-res — detalhes do ícone perdem" }
---

# App Store Badge / Rating Card

Anúncio estático de app mostrando o ícone do app dominante, a nota média em estrelas (4.8 ou 4.9), contador de reviews, e os badges oficiais "Download on the App Store" + "Get it on Google Play". Usar para campanhas de app install, pós-lançamento, ou milestone de rating.

## Psicologia

- **Prova social por agregação:** ver "4.9 estrelas (12.000 reviews)" valida o app sem precisar ler reviews individuais.
- **Legitimidade via badge oficial:** logotipo "App Store" e "Google Play" sinalizam "app de verdade", reduzindo suspeita de scam.

## Visual DNA

**Paleta (uso exato):**
- Fundo: brand color do app OU gradient premium (#0F172A → #1E293B) OU branco limpo (#FFFFFF)
- Ícone do app: render hero do ícone, tamanho dominante, com drop shadow soft
- Estrelas: amarelo ouro (#FBBF24) sólido, zero gradiente
- Rating number: branco (#FFFFFF) em fundo escuro / preto (#0A0A0A) em claro
- Badges oficiais: pretos oficiais (não editar cor — termo de uso)

**Tipografia:**
- Rating grande: Inter Bold 120pt ("4.9")
- "de 5" ou "★★★★★": Inter Medium 40pt
- Reviews counter: Inter Medium 20pt
- Headline: Inter Bold 40pt
- CTA: Inter Semibold caixa alta

**Iluminação do ícone do app:** luz soft top-front a 30°, sem hard shadow. Drop shadow sob o ícone: ângulo 90°, blur 40px, preto 15% opacidade — parece "floating app icon". Ícone com radius 22.37% (iOS squircle) ou 17% (Material).

**Fundo:** solid color OU gradient radial do centro (onde está o ícone) para bordas. 3% grain para evitar banding.

**Tratamento dos badges:** usar os SVGs oficiais (App Store preto + Google Play preto). Modelo não deve tentar desenhar — marcar como placeholder pro pós.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Topo (0-15%): Nome do app em Inter Medium + small subtitle/tagline
2. Centro (15-55%): Ícone do app hero, grande, floating com shadow
3. 55-72%: Rating "4.9" gigante ao lado das 5 estrelas cheias + "(12.000 reviews)"
4. 72-82%: Headline curta ("O app mais amado dos treinadores")
5. 82-95%: Dois badges App Store + Google Play lado-a-lado
6. 95-100%: CTA opcional ou "Grátis para baixar"

**9:16 (vertical — ig_stories, fb_stories) — RECOMMENDED:**
- Safe zones: evitar top 250px e bottom 250px
- 15-25%: Nome do app + tagline
- 25-55%: Ícone hero enorme, centralizado
- 55-72%: Rating + estrelas + review counter empilhados
- 72-80%: Headline curta
- 80-92%: Badges App Store e Play Store empilhados ou lado a lado
- 92-100%: CTA micro

**16:9:** NÃO SUPORTADO. Hero vertical do ícone+rating+badges não adapta para wide sem esmagar. Usar formato dedicado de banner horizontal para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an App Store Badge / Rating Card ad in {ASPECT_RATIO} aspect ratio for {APP_NAME} mobile app.

COMPOSITION (icon-dominant layout):
- Background: {BG_COLOR} with subtle radial gradient centered (lighter at center), 3% film grain, no banding
- Top (6-16%): app name "{APP_NAME}" in Inter Medium 32pt + small tagline "{APP_TAGLINE}" below in Inter Regular 18pt, centered, color {TEXT_COLOR}
- Center (18-52%): photorealistic app icon render of "{APP_ICON_DESC}", iOS squircle shape (22.37% corner radius), 400px size, soft floating drop shadow at 90 degrees, 15% opacity, 40px blur, no harsh light
- 56-66%: massive rating number "{RATING_VALUE}" in Inter Bold 120pt, color {TEXT_COLOR}, centered, with five solid gold #FBBF24 star icons to its right, star icons clean vector flat style
- 68-74%: review counter "{REVIEWS_COUNT} reviews" in Inter Medium 20pt, muted gray #94A3B8, centered
- 74-82%: short headline "{HEADLINE}" in Inter Bold 28pt, max 6 words, centered
- 84-93%: two badge placeholders side by side with 24px gap, each styled as a dark rounded rectangle (170px x 56px) with subtle text "App Store" on left and "Google Play" on right — placeholder only, will be replaced in post-production with official SVG badges
- 94-100%: small text "{AVAILABILITY}" centered in muted gray

STYLE:
- Clean app-store-promo aesthetic, think Apple keynote slide
- App icon is the visual hero, everything else supports
- Flat gold stars, no gradient, no 3D stars
- All typography with correct spelling mandatory
- Mobile-first legibility, rating readable at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. App icon
2. Rating number with stars
3. App name
4. Headline
5. Store badges

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-25%: App name + tagline centered
- 25-55%: App icon centered, even larger (500px), same shadow spec
- 55-72%: Rating number + stars row + review counter stacked vertically
- 72-80%: Headline
- 80-92%: Two store badge placeholders stacked vertically with 16px gap, full-width
- 92-100%: Availability micro-copy

Keep palette, icon style, typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Douravita"` |
| `APP_TAGLINE` | sim | — | `"seu suplemento sem sair de casa"` |
| `PRODUCT_CATEGORY` | sim | — | `"app"` (app / health-app / fitness / fintech) |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"playful"` / `"minimalist"` |
| `APP_ICON_DESC` | sim | — | `"navy blue squircle with gold letter D and subtle leaf accent, premium minimalist app icon"` |
| `RATING_VALUE` | sim | `"4.9"` | `"4.8"` / `"4.9"` |
| `REVIEWS_COUNT` | sim | — | `"+12.000"` |
| `HEADLINE` | sim | — | `"O app favorito de quem treina depois dos 55"` |
| `AVAILABILITY` | não | `"Grátis para baixar"` | `"Disponível para iOS e Android"` |
| `BG_COLOR` | não | `"#0F172A"` | `"#FFFFFF"` / brand color |
| `TEXT_COLOR` | não | `"#FFFFFF"` | `"#0A0A0A"` (em fundo claro) |
| `TONE` | sim | `"authoritative"` | `"authoritative"` / `"friendly"` / `"proud"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (prova social):**
```
12 mil pessoas acima dos 55 já baixaram o app Douravita e deram nota 4.9.

No app você pede creatina, acompanha a entrega, e agenda a próxima reposição em 3 toques.

Grátis pra baixar, link nos botões.
```

**Primary Text — Variação B (direta):**
```
4.9 no app store. 12 mil avaliações. Zero scam.

O Douravita é o app de quem quer suplemento bom, entregue em casa, sem complicação.

Baixa aí — iOS e Android.
```

**Primary Text — Variação C (ângulo emocional):**
```
Tem 12 mil pessoas que deram 5 estrelas pro nosso app.

Mas o que a gente mais recebe é mensagem dizendo "nunca mais ficou sem creatina". Isso vale mais que qualquer review.

Baixa grátis.
```

**Título do anúncio (headline):**
- A: `4.9 estrelas · +12 mil reviews`
- B: `O app mais amado da categoria`
- C: `Grátis pra iOS e Android`

## Variações A/B do Formato

1. **V1 — Light Mode:** fundo branco, rating preto, ícone com sombra mais suave. Mais "clean", maior CTR em audiência feminina.
2. **V2 — Featured by Apple:** adicionar pill "FEATURED BY APPLE" ou "EDITOR'S CHOICE" acima do rating — dobra credibilidade. Usar só quando for real.
3. **V3 — Split Icon+Review:** ícone na metade esquerda, rating + review-quote curta na metade direita. Traz voz humana junto do número.

## Compliance (BR)

- **CDC Art. 37:** rating anunciado deve ser o atual ou com data ("em janeiro/2026"). Se cair depois, atualizar criativos.
- **Meta Ads:** App Store e Google Play badges têm termo de uso — usar SVG oficial SEM modificar cor/proporção. Caso contrário, reprova.
- **Saúde (Douravita):** se o app vende suplementos, não pode ter headline prometendo efeito terapêutico. Ficar em conveniência/logística.

## Export Specs

- Formato: PNG (ícone com alpha e detalhe) preferível; JPG 90% aceitável (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F181-{app-slug}-rating-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Badges oficiais do App Store e Google Play em SVG (substituir placeholders gerados)
- Ícone do app em render oficial se disponível
- QR code pros links diretos nas stores
- Termos legais ("*avaliação média em [data]")
- URL / link curto
- Selos LGPD / ANVISA

## Erros Comuns

1. **Badges desenhados pelo modelo:** Nano Banana erra tipografia do "App Store" frequentemente. Sempre substituir em pós com SVG oficial.
2. **Rating inflado:** publicar "5.0" quando é 4.6 é reprovação certa. Usar valor real.
3. **Ícone do app genérico:** se o ícone parecer "qualquer app", não ancora memória visual. Investir em render fiel do ícone oficial.
