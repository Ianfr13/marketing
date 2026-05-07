---
id: F428
template_version: 2.0
name: Product Hunt / Tech Launch
category: SaaS & Tech
subcategory: Tech Launch Day
industry: tech
ad_type: static
angles: [launch, validacao-tech, upvote, community-tech]
funnel_stages: [tofu, mofu]
audience_temp: [warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [launch-day, community-mobilization, tech-awareness, upvote-drive]
avoid_for: [audiencia-cold-nao-tech, produto-fisico-tradicional, b2c-saude]
event_tags: [product-hunt-launch, indie-launch, tech-drop]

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
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Feed",        aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: taboola_midarticle,     reason: "Native — CTA de upvote não parece editorial" }
    - { id: fb_marketplace,         reason: "Marketplace é produto físico, tech launch descoordenado" }
    - { id: gdn_leaderboard,        reason: "728x90 não comporta kitty mascot + metrics" }
    - { id: gdn_mobile_banner,      reason: "320x50 sem espaço pra upvote arrow + nome" }
    - { id: fb_right_column,        reason: "Low-res apaga o visual Product Hunt" }
---

# Product Hunt / Tech Launch

Anúncio estático estilizado como "card do Product Hunt" — seta de upvote grande, contador de upvotes, ranking do dia e descrição curta em tom tech. Usar no dia do lançamento no Product Hunt ou plataformas indie para mobilizar comunidade e gerar UVs.

## Psicologia

- **Visual signal tribal:** código visual do Product Hunt (seta laranja de upvote, card estruturado) é reconhecido instantaneamente pela comunidade tech — identifica quem "é da tribo".
- **Rank como prova:** "#1 Product of the Day" aciona efeito carona — o produto foi validado por milhares, eu também quero ver.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white #FAFAFA (estética PH-like) ou preto tech #0A0A0A com accent
- Upvote arrow: laranja Product Hunt #DA552F (ou accent da marca se customizado)
- Texto principal: preto #0A0A0A sobre claro, branco #FFFFFF sobre escuro
- Ranking/badge "#1 of the day": gradiente dourado #F59E0B → #FBBF24
- CTA: preto sólido ou accent da marca

**Tipografia:**
- Nome do produto: Inter Bold 40pt (estilo sans geométrico tech)
- Tagline: Inter Regular 20pt
- Contador de upvotes: Inter Bold 48pt
- Badge "#1 Product of the Day": Inter SemiBold 18pt
- CTA: Inter Bold 22pt caixa alta

**Iluminação:** flat/vetorial. Card com leve sombra para separar do fundo. Seta de upvote com subtle elevação. Se houver screenshot de app, studio renderizado (não foto real).

**Sombras:** card com drop shadow (angle 90°, blur 24px, opacity 12%). Upvote arrow com leve elevação ao passar o mouse (representado estaticamente como borda suave). Badge de ranking com elevação dourada.

**Fundo:** off-white com 1% grain muito sutil, OU pattern de grid tech muito leve (linhas a 4% opacidade). Estética de website SaaS / GitHub.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 12%: badge dourado "#1 PRODUCT OF THE DAY" rotação -3°
2. Center-upper 45%: card estilo Product Hunt contendo:
   - Upvote arrow grande à esquerda (25% do card)
   - Contador de upvotes abaixo da seta (ex: "1.847")
   - Nome do produto em bold no centro
   - Tagline 1 linha abaixo
   - Maker (foto circular pequena) + "by {CREATOR}"
3. Center-lower 25%: 3 comentários simulados de upvoters (avatar + nome + "🎉 Amazing!")
4. Bottom: CTA preto "VER NO PRODUCT HUNT" + link
5. Logo do Product Hunt ou ícone pequeno no rodapé

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: badge dourado "#1 of the day"
- 25-60%: card vertical com upvote/contador em cima, nome e tagline embaixo
- 60-78%: 3 comentários empilhados
- 78-90%: CTA full-width
- 90-100%: PH logo (pode ser cortado)

**16:9 (wide — yt_masthead, taboola):** SUPORTADO. Layout horizontal: card PH completo à esquerda (60%), screenshot do produto/dashboard à direita (35%), CTA abaixo. Aproveita pra mostrar o que o produto faz.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Product Hunt launch day card-style ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} by {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: off-white #FAFAFA with 1% subtle grain and very faint grid pattern at 3% opacity
- Top 12%: golden gradient badge "#1 PRODUCT OF THE DAY" in Inter SemiBold white text, rotated -3 degrees, with small trophy icon placeholder, centered
- Center-upper (18-55%): Product Hunt style card — white background with 1px light gray border, soft drop shadow (24px blur 12% opacity), containing:
   * LEFT 25%: large orange #DA552F triangular upvote arrow pointing up (clean geometric, no gradient), with bold upvote count "{UPVOTE_COUNT}" in Inter Bold 48pt below the arrow
   * RIGHT 75%: product name "{PRODUCT_NAME}" in Inter Bold 40pt black, tagline "{TAGLINE}" in Inter Regular 20pt medium gray beneath, and at bottom "by {CREATOR_NAME}" with a small circular avatar placeholder
- Center-lower (58-75%): three simulated upvoter rows stacked — each with small circular avatar, name "{COMMENTER_1/2/3}", and short celebratory text "{COMMENT_1/2/3}" (e.g., "🎉 Long-time waiter. Congrats!")
- Lower (80-90%): solid rectangular CTA button filled with black #0A0A0A, white Inter Bold uppercase text "{CTA_TEXT}", centered
- Bottom-right: small Product Hunt logo text "PRODUCT HUNT" in gray Inter SemiBold (actual logo added in post-processing)

STYLE:
- Clean tech / SaaS landing page aesthetic (Linear / Vercel / Raycast screenshot energy)
- All text elements use solid flat colors with correct spelling mandatory
- Card feels pulled directly from Product Hunt homepage — authentic structure
- Orange upvote arrow is the visual anchor
- Sans-serif only (Inter throughout), no serif or display fonts
- Mobile-first readability
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. PH card (upvote + product name + tagline)
2. #1 badge
3. CTA button
4. Upvoter comments
5. PH logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): "#1 PRODUCT OF THE DAY" golden badge centered
- Middle-upper (25-60%): product card vertically arranged — upvote arrow + count on top, product name + tagline + maker beneath
- Middle (60-78%): three upvoter rows stacked
- Lower (80-90%): CTA button full-width
- Bottom: PH logo (can be cropped)

Everything else (palette, card aesthetic, typography) identical to base.
```

### Override 16:9 (Masthead/Taboola Wide)

```
Replace COMPOSITION with horizontal layout:
- Left 60%: full PH card (upvote + product name + tagline + comments below card)
- Right 35%: product screenshot or app interface mockup
- Bottom center: CTA button horizontal
- Top-right: #1 badge small

Everything else (palette, card aesthetic, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita Pages"` |
| `PRODUCT_NAME` | sim | — | `"Douravita Pages"` |
| `TAGLINE` | sim | — | `"Longevity tracking for founders over 40"` |
| `CREATOR_NAME` | sim | — | `"Ian Francio"` |
| `UPVOTE_COUNT` | sim | — | `"1.847"` |
| `COMMENTER_1` | sim | — | `"Sarah Chen"` |
| `COMMENT_1` | sim | — | `"🎉 Long-time waiter. Amazing!"` |
| `COMMENTER_2` | sim | — | `"@indiemakeroz"` |
| `COMMENT_2` | sim | — | `"Exactly what I needed. Upvoted!"` |
| `COMMENTER_3` | sim | — | `"Marcos L."` |
| `COMMENT_3` | sim | — | `"Parabéns pelo launch 🇧🇷"` |
| `PRODUCT_CATEGORY` | sim | — | `"saas-tech"` |
| `PRODUCT_STYLE` | sim | — | `"indie-tech"` (indie-tech/enterprise-saas/devtool) |
| `TONE` | sim | `"launch-excited"` | `"launch-excited"` / `"indie-confident"` / `"community-grateful"` |
| `LANGUAGE` | sim | `"English (US)"` | `"English (US)"` / `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"UPVOTE ON PRODUCT HUNT"` | `"VER NO PRODUCT HUNT"` / `"DAR UPVOTE"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (launch day excited):**
```
Hoje é o dia 🚀

Douravita Pages está live no Product Hunt — um dashboard de longevidade pra fundadores 40+.

Se achar que faz sentido, só um upvote já ajuda MUITO:
👉 producthunt.com/posts/douravita-pages

Valeu pela força, Brasil 🇧🇷
```

**Primary Text — Variação B (indie confident):**
```
Passei 8 meses construindo isso. Hoje lança no Product Hunt.

Douravita Pages — o dashboard que eu queria pra acompanhar minha saúde sem virar hipocondríaco.

Se você é founder 40+ ou conhece alguém que é, dá uma olhada (e upvote se curtir).
```

**Primary Text — Variação C (community grateful):**
```
1.847 upvotes em 6 horas. Obrigado.

O Douravita Pages tá em #1 no Product Hunt hoje — se ainda não viu, vale conferir.

Build público, construído por um brasileiro, pra founders que querem longevidade sem virar otaku de biohacking.
```

**Título do anúncio (headline):**
- A: `#1 no Product Hunt hoje`
- B: `Douravita Pages — launch day`
- C: `1.847 upvotes em 6h`

## Variações A/B do Formato

1. **V1 — Dark mode tech:** substitui fundo off-white por preto #0A0A0A, card em #1F1F1F, upvote arrow verde neon #10B981 ou accent da marca. Estética "Linear / Raycast" — melhor para devtools e audiência 100% tech.
2. **V2 — Screenshot destacado:** remove os comentários de upvoters, amplia o card principal e insere screenshot do produto/dashboard ao lado. Funciona melhor para produtos visuais (design tools, dashboards).
3. **V3 — Mobile PH screenshot:** simula print de tela do Product Hunt mobile app, com status bar, navigation bar e card real — estética de UGC print. Alta identificação em audiência heavy-user de PH.

## Compliance (BR)

- **CDC + CONAR:** se anuncia "#1 no PH", o produto precisa ter realmente alcançado essa posição. Print real ou aguardar confirmação antes de rodar. Claims falsos = propaganda enganosa.
- **Meta Ads:** ads que pedem ação fora da Meta (upvote no PH) são permitidos mas a landing deve ser a página do PH real. Bait-and-switch para landing própria = reprovado.
- **Produto saúde (se aplicável):** SaaS de wellness/longevidade não pode prometer efeito terapêutico ("trata diabetes"). Manter linguagem em "acompanhar / rastrear / organizar", não em "curar / tratar".

## Export Specs

- Formato: PNG (preferido — mantém a precisão dos elementos UI) ou JPG 94% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F428-{produto}-producthunt-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Logo oficial do Product Hunt (gatinho laranja) — usar SVG oficial
- Avatares reais dos upvoters ou generated via Dicebear
- QR code para página do PH
- Confetti animado (se for versão motion)
- URL / short link
- Selos (caso produto health-adjacent)

## Erros Comuns

1. **Upvote count desatualizado:** número fixo na peça mas PH real muda em tempo real. Usar range ("mais de 1.500") ou atualizar o criativo a cada 3-4h no dia do launch.
2. **Tagline vaga ("o futuro da produtividade"):** PH premia especificidade. Tagline precisa ser nicho-claro ("longevity tracking for founders 40+"), não abstração.
3. **CTA para landing própria:** anúncio de PH precisa levar pro PH. Levar pra landing da marca quebra o ritual da plataforma e perde upvotes.
