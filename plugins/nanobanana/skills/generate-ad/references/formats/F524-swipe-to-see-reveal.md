---
id: F524
template_version: 2.0
name: Swipe-to-See / Reveal
category: Engagement
subcategory: Curiosity Gap
industry: multi
ad_type: static
angles: [curiosity, reveal, engagement, tease]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [engajamento, cliques, awareness, curiosity-driven]
avoid_for: [bofu-direto, premium-luxo, b2b-enterprise]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical, recommended: true }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920", recommended: true }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — estética de reveal/tease viola editorial" }
    - { id: taboola_midarticle,     reason: "Native — CTA gestual não traduz em content passivo" }
    - { id: yt_masthead,            reason: "Formato 16:9 — reveal de metade não escala" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para split reveal" }
    - { id: gdn_mobile_banner,      reason: "320x50 — ilegível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — reveal perde impacto" }
---

# Swipe-to-See / Reveal

Anúncio estático que simula uma revelação parcial — metade visível, metade coberta por overlay com call "arraste para ver" ou "toca pra revelar". Usar em Stories/Reels principalmente, para gerar engajamento gestual e curiosidade de feed.

## Psicologia

- **Curiosity gap de Loewenstein:** mostrar metade cria gap informacional — cérebro precisa preencher, força o clique/swipe.
- **Affordance gestual:** UI com seta/dedo simulado ensina o movimento que aumenta tempo de permanência no criativo.

## Visual DNA

**Paleta (uso exato):**
- Lado revelado: dependendo do nicho — pode ser foto colorida do produto
- Overlay coberto: blur pesado + gradient escuro (#0F172A 80% + gradient translúcido)
- Acento de revelação: amarelo-neon (#FDE047) ou ciano-elétrico (#06B6D4)
- Texto principal: branco puro (#FFFFFF)
- Texto "ARRASTE": amarelo-neon

**Tipografia:**
- Headline: Inter Black caixa alta, 38pt
- Instrução "ARRASTE >>": Inter Bold 28pt + seta animada (flat)
- Preview do que está coberto: caixa borrada + ícone "👁‍🗨" ou lock

**Iluminação:** lado revelado com iluminação natural/produto. Lado coberto com blur gaussian 40px + dark overlay. Linha divisória em amarelo-neon com glow sutil 4px.

**Fundo:** depende do lado — lado visível é fotografia real; lado coberto é gradiente escuro #0F172A → #1E293B com textura blur.

**Ícones:** dedo ☝ deslizando, seta chevron >>> animada visualmente, emoji de olho ou cadeado sobre a zona oculta.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Divisão vertical 50/50 (esquerda revela, direita cobre) OU horizontal 50/50 (topo revela, base cobre)
2. Lado revelado: produto/resultado/antes-depois em foto real
3. Lado coberto: blur + dark overlay + emoji olho/lock no centro
4. Sobre a linha divisória: headline curto "METADE VOCÊ JÁ VIU"
5. No lado coberto, texto vertical: "ARRASTE" com seta chevron
6. CTA inferior full-width: "VER RESULTADO"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover — RECOMMENDED):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-20%): headline em 2 linhas "O que ninguém conta sobre X"
- Middle (20-75%): reveal vertical — top 40% revelado (foto), bottom 60% coberto com blur + "ARRASTE PARA VER"
- Linha divisória horizontal amarelo-neon com chevrons apontando pra baixo
- Lower (75-88%): microcopy "Resposta completa no link"
- Bottom (88-95%): CTA full-width

**16:9:** NÃO SUPORTADO. Mecânica de reveal depende do formato vertical/quadrado. Usar formato alternativo para placements wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Swipe-to-See Reveal ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal 50/50 reveal, vertical divider):
- Left side (0-50% width): fully photographic image of {REVEAL_CONTENT} with natural lighting, sharp focus, editorial polish
- Right side (50-100% width): same content but heavily blurred with gaussian 40px + dark navy #0F172A overlay at 70% opacity, with subtle texture
- Vertical divider line at 50% width: 4px thick bright neon yellow #FDE047 with 4px outer glow
- Overlay on right side (centered): large lock icon or eye-closed emoji 120px, white with soft shadow
- Right side below icon: vertical text "ARRASTE >>" in Inter Bold 28pt neon yellow, with chevron arrows pointing right
- Top area (10-20%): headline "{HEADLINE}" spanning full width in white Inter Black uppercase 38pt, with soft dark background strip for legibility
- Bottom (88-98%): solid CTA button full-width with rounded corners, black background, white bold text "{CTA_TEXT}"

STYLE:
- High contrast between revealed photo side and obscured blurred side
- All text uses solid flat colors with correct spelling mandatory
- The revealed photo must look authentic, not stock
- Blurred side must feel mysterious but still readable as "content hidden"
- Scroll-stopping: neon divider + partial reveal create thumb-stop
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Revealed photo side
2. Neon divider line
3. Headline
4. Swipe instruction + icon
5. CTA

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical horizontal-split reveal:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-22%): headline "{HEADLINE}" in white bold uppercase, 2 lines
- Upper-middle (22-55%): fully revealed photograph of {REVEAL_CONTENT}
- Horizontal divider at ~55% height: 4px neon yellow #FDE047 with glow, with chevrons pointing down
- Lower-middle (55-85%): blurred dark-overlay version of same scene, centered eye/lock icon, text "ARRASTE PARA VER" in neon yellow
- Bottom (88-95%): full-width CTA button, black with white bold text

Everything else (style, palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `REVEAL_CONTENT` | sim | — | `"antes/depois de 3 meses de creatina"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"clinical"` / `"lifestyle"` |
| `HEADLINE` | sim | — | `"VOCÊ JÁ VIU METADE"` |
| `TONE` | sim | `"intriguing"` | `"intriguing"` / `"playful"` / `"serious"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"VER RESULTADO"` | `"DESCOBRIR AGORA"` |
| `ASPECT_RATIO` | sim | `"9:16"` | `"9:16"` / `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (mistério):**
```
A gente só mostra METADE no criativo — a outra metade tá no link.

Se você quer ver o antes e depois completo de 3 meses de creatina, só arrastar e clicar.
```

**Primary Text — Variação B (gancho):**
```
O que está coberto no criativo? A parte que a maioria não quer acreditar.

Força aos 58. Sono melhor. Recuperação rápida. 

Revela no link.
```

**Primary Text — Variação C (direto):**
```
Metade visível. Metade oculta.

Clica pra ver a parte que interessa.
```

**Título do anúncio (headline):**
- A: `Arraste para ver`
- B: `Você viu só metade`
- C: `Revelar resultado`

## Variações A/B do Formato

1. **V1 — Scratch-Off:** substitui blur por efeito "raspadinha" de loteria — parece cartão a ser raspado. Engaja mais em Stories Gen X.
2. **V2 — Split Horizontal:** reveal é topo/base (não esquerda/direita). Melhor para 9:16 porque respeita swipe-up instinct.
3. **V3 — Pixel Censor:** cobre com pixel-blur retrô tipo TV anos 90 ao invés de gaussian. Estética nostálgica — funciona para nichos lifestyle.

## Compliance (BR)

- **CDC + Art. 37:** a "parte oculta" não pode prometer nada que a landing não entregue — se a landing revela promessa exagerada, é propaganda enganosa.
- **Meta Ads:** criativos com estética de "clickbait puro" têm reprovação alta. Manter headline claro, reveal justificado.
- **Produto saúde (Douravita):** não ocultar resultado milagroso — ANVISA restringe promessa de transformação. Revelar conteúdo educativo, não "cura mágica".

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F524-{produto-slug}-{reveal-tipo}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicionar em overlay via Figma/Canva:
- Seta/chevron animado (GIF opcional)
- QR code
- Logo Douravita miniatura
- Disclaimer legal
- URL / short link
- Selos ANVISA

## Erros Comuns

1. **Blur fraco:** se a parte "coberta" ainda é legível, quebra o gap informacional. Blur mínimo 40px gaussian + overlay 60%+.
2. **Reveal irrelevante:** se o que está coberto não vale a curiosidade, o clique decepciona e piora CTR futuro. Mostrar SEMPRE payoff real.
3. **Sem instrução gestual:** usuários não sabem o que fazer. "ARRASTE" ou "TOCA" precisa estar explícito + ícone.
