---
id: F189
template_version: 2.0
name: Referral / Invite Friends Card
category: App, Mobile & Games
subcategory: Growth & Viral Loop
industry: multi
ad_type: static
angles: [reciprocidade, social-proof, recompensa-mutua, viralizacao]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [growth-loop, cac-reducao, ativacao, user-referral]
avoid_for: [cold-audience, b2b-enterprise, premium-luxo]
event_tags: [launch, growth-push, holiday-referral]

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
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — recompensa monetária em imagem viola guidelines" }
    - { id: taboola_midarticle,     reason: "Native — linguagem 'ganhe X' não é editorial" }
    - { id: yt_masthead,            reason: "16:9 — formato dual-benefit (give/get) não escala wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para dois benefícios equivalentes" }
    - { id: gdn_mobile_banner,      reason: "320x50 — mesmo limite" }
    - { id: fb_right_column,        reason: "Low-res — micro-copy de reward ilegível" }
---

# Referral / Invite Friends Card

Anúncio estático com estrutura "give X → get Y" — você convida um amigo, ambos ganham recompensa. Usar para ativar loop de crescimento viral, baixar CAC ou recompensar base de usuários atual para trazer leads qualificados.

## Psicologia

- **Reciprocidade dupla:** oferecer algo ao amigo ativa norma social de dar primeiro; receber recompensa por indicar fecha o laço (Cialdini).
- **Prova social implícita:** ao ver o anúncio, usuário ativo entende "se eu indico, eu endosso" — barreira de recomendação desce porque o benefício ao amigo justifica a ação.

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul confiança (#3B82F6 → #1E40AF) ou verde dinheiro (#10B981 → #047857) gradiente suave
- Cards de "give/get": branco (#FFFFFF) com borda sutil
- Accent recompensa: amarelo (#FBBF24) ou verde-menta (#34D399)
- Texto principal: branco puro no fundo, #111827 nos cards
- CTA: accent recompensa sólido

**Tipografia:**
- Headline: Montserrat ExtraBold 38-48pt, caixa alta
- Valor da recompensa (R$ 30): Montserrat Black 56-72pt (maior elemento)
- Label "VOCÊ GANHA / AMIGO GANHA": Inter Bold 18pt uppercase com tracking +6%
- CTA: Montserrat Bold 22pt caixa alta

**Iluminação:** plano, flat, sem fotografia. Cards com drop shadow: ângulo 90°, blur 20px, preto 15% opacidade. Ícones simbólicos (presente, setas, handshake) em flat vector.

**Fundo:** gradiente suave com **3% noise** para evitar banding. Elementos decorativos opcionais: pequenas partículas ou confetti flat em amarelo (10% opacidade, 3-5 elementos máx).

**Saturação:** fundo médio, cards brancos puros para máximo contraste, recompensa em accent saturado.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Headline top-center (1-2 linhas)
2. Dois cards lado-a-lado no centro (50% cada, gap 24px):
   - Card esquerdo: label "VOCÊ GANHA" + valor grande + ícone
   - Card direito: label "SEU AMIGO GANHA" + valor grande + ícone
3. Seta dupla ou "&" conectando os dois cards
4. Subtítulo abaixo dos cards com regra ("Válido para primeira compra")
5. CTA full-width na base

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px e bottom 250px
- Top 10-20%: Headline
- 20-50%: Card "VOCÊ GANHA" (empilhado em cima)
- 50-80%: Card "SEU AMIGO GANHA" (empilhado embaixo) com seta down connector
- 80-90%: CTA pill
- 90-100%: Regra/disclaimer (crop-safe)

**16:9:** NÃO SUPORTADO. Estrutura give/get precisa de verticalidade ou quadrado. Para 16:9 usar F191 (horizontal banner com recompensa única).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean Referral Invite Friends Card ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION:
- Background: smooth gradient from {BG_COLOR_TOP} to {BG_COLOR_BOTTOM}, 3% film grain texture to prevent banding, optional 4-5 small flat confetti particles in {ACCENT_COLOR} at 15% opacity scattered
- Top-center (10-20%): headline "{HEADLINE}" in white ExtraBold uppercase, max 2 lines, drop shadow soft
- Middle-center: two equal white cards side by side with 24px gap, each card rounded 16px corners with 15% opacity soft drop shadow
  - Left card: top label "{LABEL_YOU}" in {BRAND_COLOR} Bold uppercase small with wide tracking, center giant reward "{REWARD_YOU}" in Montserrat Black dark navy, bottom flat icon "{ICON_YOU}" in {BRAND_COLOR}
  - Right card: top label "{LABEL_FRIEND}" same style, center reward "{REWARD_FRIEND}" same style, bottom flat icon "{ICON_FRIEND}" same style
- Connecting element between cards: thin horizontal double arrow or "&" symbol in {ACCENT_COLOR}, 32px
- Just below cards: subtitle "{RULE_TEXT}" in white regular small, centered
- Bottom: full-width rectangular CTA button in {ACCENT_COLOR} solid fill with white bold uppercase text "{CTA_TEXT}"

STYLE:
- Clean flat minimalist UI design, trust-first aesthetic
- All iconography vector flat single color, stroke 2-3px
- All text elements use solid flat colors with correct spelling mandatory
- Zero photography, pure flat design
- Friendly, trustworthy, slightly celebratory mood
- Mobile-first legibility
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Two reward cards (both rewards)
2. Headline
3. CTA button
4. Connecting element
5. Rule text (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical dual-stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): headline
- 20-50%: "VOCÊ GANHA" card stacked top, enlarged
- Between cards: downward arrow connector in {ACCENT_COLOR}
- 50-80%: "SEU AMIGO GANHA" card stacked below
- Bottom-safe (80-90%): pill CTA
- Below safe (90-100%): rule text (crop-safe)

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita"` |
| `HEADLINE` | sim | — | `"INDIQUE UM AMIGO\nE AMBOS GANHAM"` |
| `LABEL_YOU` | sim | `"VOCÊ GANHA"` | `"VOCÊ GANHA"` |
| `LABEL_FRIEND` | sim | `"SEU AMIGO GANHA"` | `"SEU AMIGO GANHA"` |
| `REWARD_YOU` | sim | — | `"R$ 30"` |
| `REWARD_FRIEND` | sim | — | `"R$ 30 OFF"` |
| `ICON_YOU` | sim | — | `"wallet with coins"` |
| `ICON_FRIEND` | sim | — | `"gift box with ribbon"` |
| `RULE_TEXT` | sim | — | `"Válido na primeira compra do indicado"` |
| `BG_COLOR_TOP` | sim | `"#3B82F6"` | `"#10B981"` (verde) |
| `BG_COLOR_BOTTOM` | sim | `"#1E40AF"` | `"#047857"` |
| `BRAND_COLOR` | sim | `"#1A1A2E"` | hex |
| `ACCENT_COLOR` | sim | `"#FBBF24"` | `"#34D399"` |
| `CTA_TEXT` | não | `"INDICAR AGORA"` | `"COMPARTILHAR"` |
| `TONE` | sim | `"friendly-trust"` | `"friendly-trust"` / `"celebratory"` |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"playful"` |
| `PRODUCT_CATEGORY` | sim | `"health-supplement"` | `"app"` / `"saas"` / `"health"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (reciprocidade direta):**
```
Vale a pena indicar a Douravita. 💚

Quando seu amigo faz a primeira compra acima de R$ 99:
✅ Ele ganha R$ 30 de desconto
✅ Você ganha R$ 30 de crédito

Pega seu link no app e manda no WhatsApp da família.
```

**Primary Text — Variação B (benefício do amigo):**
```
Aquele seu primo que fala que "quer começar a tomar creatina"?

Manda o link de indicação Douravita pra ele. Ele economiza R$ 30 na primeira compra.

Você também ganha R$ 30 quando ele comprar.

Fair deal.
```

**Primary Text — Variação C (curto/direto):**
```
R$ 30 pra você. R$ 30 pro seu amigo.

Basta ele fazer a primeira compra Douravita acima de R$ 99.

Link de indicação no app.
```

**Título do anúncio (headline):**
- A: `Indique e Ganhe R$ 30`
- B: `R$ 60 Divididos — Você + Amigo`
- C: `Indique um Amigo Douravita`

## Variações A/B do Formato

1. **V1 — Soma Total:** em vez de dois cards, um card grande central "R$ 60 DIVIDIDOS" e abaixo breakdown "R$ 30 você + R$ 30 seu amigo". Hierarquia mais direta ao valor total.
2. **V2 — Tiered Rewards:** 3 níveis de recompensa (1 indicação = R$ 30, 3 = R$ 120, 10 = frete grátis vitalício). Aumenta LTV do referrer, usar com base já grande.
3. **V3 — Prova Social:** inclui contador ao vivo ("Já pagamos R$ 47.320 em indicações este mês") em vez de rule text. Converte melhor em audiência fria do programa.

## Compliance (BR)

- **CDC + Art. 30:** oferta divulgada vincula a marca. Se o anúncio diz R$ 30, o landing deve honrar R$ 30 — inclusive se mudar a regra depois.
- **Meta Ads:** programa de indicação não pode parecer MLM/pirâmide; evitar termos como "ganhe sem limite" ou "renda residual". Meta reprova.
- **LGPD:** ao coletar contato do amigo para envio de link, precisa de consentimento do referrer. Manter texto do anúncio claro: "compartilhe SEU link" (não "cadastre o amigo").

## Export Specs

- Formato: PNG (cards brancos crisp)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F189-{produto-slug}-{reward-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay:
- Seta/ícone do CTA
- Logo da marca no rodapé
- QR code com link de indicação (para stories físicos)
- Regulamento completo em fonte mini
- URL / short link do programa

## Erros Comuns

1. **Recompensas assimétricas sem justificativa:** se você ganha R$ 50 e amigo ganha R$ 10, parece exploitativo. Manter paridade ou justificar ("amigo recebe mais porque é a primeira compra").
2. **Valor absoluto muito baixo:** R$ 5 ou 5% não justifica o ato de indicar. Benchmark: mínimo 10% do ticket médio, ou valor ≥ R$ 20.
3. **Fluxo de resgate opaco:** se o anúncio não indica como resgatar ("indicar agora" deve levar a fluxo claro), muitos usuários interessados caem no meio. Garantir que a landing já mostre o link pronto.
