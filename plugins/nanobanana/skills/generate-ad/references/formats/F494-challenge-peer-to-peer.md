---
id: F494
template_version: 2.0
name: Challenge / Peer-to-Peer
category: Nonprofit & Causes
subcategory: Peer-to-Peer Fundraising
industry: multi
ad_type: static
angles: [engagement, community, gamification, social-proof, challenge]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [community-activation, brand-awareness, lead-gen, viral-loop]
avoid_for: [premium-luxo, black-tie-audience, b2b-enterprise]
event_tags: [awareness-month, running-event, ice-bucket-style, giving-day]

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
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — challenge é ação social, não editorial" }
    - { id: taboola_feed_square,    reason: "Native — visual gamificado não casa com artigos" }
    - { id: taboola_midarticle,     reason: "Native — mid-article pede sobriedade" }
    - { id: yt_masthead,            reason: "16:9 quebra stack da meta de progresso" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para barra de progresso + CTA" }
    - { id: gdn_mobile_banner,      reason: "320x50 — insuficiente" }
    - { id: fb_right_column,        reason: "Low-res desktop perde detalhe do progress bar" }
---

# Challenge / Peer-to-Peer

Anúncio estático que convoca a audiência a criar sua própria campanha de arrecadação — corrida, desafio físico, aniversário beneficente. Visual energético com barra de progresso, meta coletiva e elementos gamificados. Usar em meses de awareness (outubro rosa, novembro azul) e campanhas de ativação comunitária de larga escala.

## Psicologia

- **Gamificação + progresso visível:** barra de progresso dispara o viés de completude — doadores e líderes P2P contribuem mais quando veem a meta quase batida.
- **Identidade de grupo:** convidar a pessoa a "criar sua página" transforma ela de doadora em embaixadora; o ego protagonista ativa viralidade natural na rede social dela.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente energético (ciano → roxo #06B6D4 → #7C3AED) ou laranja → magenta (#FB923C → #EC4899)
- Texto primário: branco puro #FFFFFF
- Destaque numérico: amarelo vibrante #FDE047 ou verde lime #84CC16
- Barra de progresso: contorno branco + fill amarelo vibrante
- CTA: branco sólido com texto roxo escuro #1E1B4B

**Tipografia:**
- Headline: sans-serif ultra-bold condensada (Anton, Bebas Neue, Montserrat Black)
- Meta numérica: sans-serif ultra-bold com stroke/outline branco
- Body/CTA: sans-serif moderna (Inter Bold, DM Sans Bold)

**Iluminação:** luz flat de stage com spot central, drop shadows fortes nos números (blur 10px, opacidade 50%, offset 4px). Se houver elemento de equipe/participantes, luz natural de evento outdoor.

**Fundo:** gradiente vibrante com 5% grain energético. Opcional: elementos decorativos (confete, setas, ícones de energia) em branco translúcido 40%.

**Saturação:** alta +15%. Cores são a assinatura do formato — pedir "vibrant, energetic, saturated".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Topo: kicker all-caps "#DESAFIO" ou nome do movimento
2. Headline ultra-bold em 2-3 linhas (35% da altura) — convocatória direta ("CRIE SUA CAMPANHA")
3. Meta coletiva em número gigante ("R$ 1M" ou "10.000 doadores")
4. Barra de progresso horizontal abaixo com % atual visível
5. Pequeno texto: "X pessoas já entraram" (prova social)
6. CTA branco sólido base-centro
7. Logo da causa canto inferior-direito pequeno

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: kicker #DESAFIO
- 12-45%: headline ultra-bold centralizada (3 linhas)
- 45-62%: meta gigante
- 62-75%: barra de progresso horizontal + % atual
- 75-82%: prova social "X pessoas já entraram"
- 82-92%: CTA full-width
- 96%: logo pequeno

**16:9:** NÃO SUPORTADO. Formato depende de stack vertical para o progresso e a meta. Para banners wide, adaptar para F492 (Corporate Partnership) com nome do desafio.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an energetic peer-to-peer fundraising challenge ad in {ASPECT_RATIO} aspect ratio for the "{CHALLENGE_NAME}" campaign by {CAUSE_NAME}.

COMPOSITION (horizontal layout):
- Background: vibrant saturated gradient from cyan #06B6D4 to purple #7C3AED with subtle 5 percent energetic grain, diagonal direction from top-left to bottom-right
- Optional: faint white 40 percent opacity decorative shapes (arrows, confetti, lightning bolts) scattered across background
- Top-center (10 percent): all-caps tracked kicker "#{CHALLENGE_HASHTAG}" in bright yellow #FDE047 sans-serif bold
- Upper-middle (35 percent height): headline "{HEADLINE}" in ultra-bold condensed sans-serif (Anton / Bebas Neue style) solid white, 2 to 3 lines, centered, dramatic scale
- Center (20 percent): massive collective goal number "{GOAL_NUMBER}" in ultra-bold white with subtle drop shadow blur 10px opacity 50 percent offset 4px
- Just below goal: horizontal progress bar, thin white outline 3px, filled to {PROGRESS_PERCENT} percent with bright yellow #FDE047, rounded corners
- Below bar: small text "{SOCIAL_PROOF}" (e.g. "12.843 pessoas já entraram") in white sans-serif regular
- Bottom (15 percent): rectangular solid white CTA button with deep purple #1E1B4B bold text "{CTA_TEXT}"
- Bottom-right corner: small cause wordmark logo in white

STYLE:
- Vibrant, energetic, festival-poster polish, gamified feel
- All text elements use solid flat colors with correct spelling mandatory
- The gradient and progress bar are the only "rich" visual elements; typography stays flat
- Feels like a running-app achievement screen crossed with a concert poster
- Scroll-stopping through saturation and scale, not subtlety
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Goal number
3. Progress bar
4. CTA button
5. Challenge hashtag kicker
6. Social proof line

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-18%): hashtag kicker "#{CHALLENGE_HASHTAG}" centered yellow bold
- 18-50%: headline "{HEADLINE}" in massive white ultra-bold condensed, 3 lines centered
- 50-65%: massive goal number "{GOAL_NUMBER}" in white with drop shadow
- 65-75%: full-width horizontal progress bar with yellow fill at {PROGRESS_PERCENT} percent
- 75-82%: social proof text "{SOCIAL_PROOF}" centered
- 82-92%: full-width white CTA button with purple bold text
- 96%: small cause logo centered

Everything else (gradient, decorative shapes, saturation) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CAUSE_NAME` | sim | — | `"Instituto Douravita"` |
| `CHALLENGE_NAME` | sim | — | `"Desafio 10 Mil Passos pela Longevidade"` |
| `CHALLENGE_HASHTAG` | sim | — | `"DESAFIO10MIL"` |
| `HEADLINE` | sim | — | `"CRIE SUA CAMPANHA E MOBILIZE SEU TIME."` |
| `GOAL_NUMBER` | sim | — | `"R$ 1M"` |
| `PROGRESS_PERCENT` | sim | `"30"` | `"30"` / `"65"` / `"87"` |
| `SOCIAL_PROOF` | sim | — | `"12.843 pessoas já entraram"` |
| `CTA_TEXT` | sim | `"Criar Minha Página"` | `"Entrar no Desafio"` |
| `TONE` | sim | `"energetic"` | `"energetic"` / `"competitive"` / `"celebratory"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-p2p"` | `"nonprofit-p2p"` |
| `PRODUCT_STYLE` | sim | `"vibrant"` | `"vibrant"` / `"sporty"` / `"festival"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#FB923C"` (troca gradiente) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (convocatória):**
```
10 mil passos por dia, 30 dias, uma causa.

O Desafio 10 Mil reúne pessoas que querem viver mais — e ainda por cima financiar pesquisa em longevidade saudável no Brasil.

Crie sua página, convide seus amigos e acompanhe a meta coletiva. Já passamos dos 40%.
```

**Primary Text — Variação B (storytelling P2P):**
```
A Marta criou a página dela e levantou R$ 4.200 só convidando o grupo de caminhada do bairro.

Você pode fazer o mesmo — sem expertise, sem custo, sem pressa.

Crie a sua em 2 minutos.
```

**Primary Text — Variação C (curto):**
```
Sua caminhada pode virar pesquisa científica.

Entra no Desafio 10 Mil. R$ 1 milhão coletivos, 30 dias.
```

**Título do anúncio (headline):**
- A: `Desafio 10 Mil Passos — Entre Agora`
- B: `Crie Sua Campanha · 30 Dias`
- C: `R$ 1M Coletivos — 42% já batido`

## Variações A/B do Formato

1. **V1 — Gradiente Laranja-Magenta:** troque ciano-roxo por #FB923C → #EC4899. Mais quente, energia "verão" — ideal para desafios de novembro-fevereiro.
2. **V2 — Foto do Participante:** substitua fundo gradiente por foto de atleta/participante com overlay gradient 70%. Humaniza e funciona em retargeting.
3. **V3 — Top 3 Líderes:** adicione mini-ranking de 3 arrecadadores P2P com avatares circulares acima da barra de progresso. Ativa competição e prova social específica.

## Compliance (BR)

- **CDC Art. 37:** barra de progresso deve refletir arrecadação real e atualizada. Se a % for estática ou fake, é propaganda enganosa.
- **Meta Ads:** "Social Issues" exige declaração de patrocinador. Challenge usa UGC das páginas P2P — cada página precisa de termo de cessão de imagem/dados.
- **LGPD:** cadastro de embaixadores P2P coleta dados pessoais em massa; base legal deve ser consentimento explícito + política de comunicação futura.

## Export Specs

- Formato: PNG (preserva gradiente vibrante sem banding) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F494-{desafio-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve gerar estes elementos — adicione em overlay:
- Logo oficial da causa em vetor
- Logos de patrocinadores do desafio (rodapé)
- QR code para landing de criação de página P2P
- Fine print sobre regras do desafio e dedutibilidade
- URL curta com tracking P2P
- Ícone/flecha do botão CTA

## Erros Comuns

1. **Barra de progresso acima de 95%:** parece que já acabou, desmobiliza ao invés de convocar. Manter entre 30-75% para gerar urgência sem desistência.
2. **Headline abstrata ("Faça a Diferença"):** formato é convocatório, precisa de comando direto ("CRIE SUA PÁGINA", "ENTRE NO DESAFIO").
3. **Gradiente pálido/dessaturado:** perde o tom festival. Saturar +15% e pedir "vibrant, energetic" no prompt.
