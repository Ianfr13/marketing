---
id: F128
template_version: 2.0
name: Inventory Scarcity Alert
category: E-Commerce & DTC
subcategory: Urgency & Scarcity
industry: multi
ad_type: static
angles:
- escassez
- urgencia
- fomo
- conversao
- ultimo-estoque
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- retargeting
- flash-sale
- end-of-stock
avoid_for:
- premium-luxo
- cold-audience
- brand-awareness
event_tags:
- last-chance
- flash-sale
- liquidation
- end-of-stock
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
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — alerta agressivo de escassez viola diretrizes editoriais
  - id: taboola_feed_square
    reason: Native — urgência extrema reprovada
  - id: taboola_midarticle
    reason: Native — tom de alarme fora do contexto editorial
  - id: yt_masthead
    reason: 16:9 — barra de estoque vertical não traduz para wide
  - id: gdn_leaderboard
    reason: 728x90 — sem altura para alerta + produto + estoque
  - id: gdn_mobile_banner
    reason: 320x50 — alerta de estoque ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop — barra de estoque perde legibilidade
template_color_defaults:
  BG_PRIMARY: '#DC2626'
  BG_SECONDARY: '#991B1B'
  TEXT_MUTED: '#EF4444'
  TEXT_MUTED_2: '#FED7AA'
  BADGE_BG: '#FACC15'
  BADGE_TEXT: '#000000'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, hard studio lighting
  with key light from top-left at 45 degrees for dramatic contrast, subtle specular
  highlight, drop shadow beneath at 45 degrees 35% opacity 20px blur
template_text_defaults:
  BADGE_BG: '#F59E0B'
  BADGE_TEXT: '#1E3A8A'
  SOLD_PERCENT: '87'
  TEXT_MUTED: '#94A3B8'
  TEXT_MUTED_2: '#CBD5E1'
  TIMESTAMP_MICRO: atualizado há 2h
  UNITS_LEFT: '12'
---

# Inventory Scarcity Alert

Anúncio estático que mostra contagem regressiva de estoque (ex.: "Apenas 17 unidades restantes") com barra visual de inventário vazia em 80-95%. Usa escassez real para acelerar decisão de compra em audiência já aquecida — especialmente útil para retargeting de carrinho abandonado e produtos em fim de linha.

## Psicologia

- **Escassez ativa aversão à perda:** o cérebro valoriza mais o que está para acabar do que o que está disponível — "17 unidades" converte mais que "em estoque".
- **Urgência concreta (não arbitrária):** número específico de unidades é mais convincente que "últimos estoques" genérico, porque o cérebro processa dado preciso como verdade verificada.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente vermelho alerta (#DC2626 → #991B1B) ou fundo branco com alertas vermelhos pontuais
- Barra de estoque preenchida: vermelho alerta (#EF4444) — a parte "vendida"
- Barra de estoque restante: laranja tênue (#FED7AA) ou vazio — a parte "ainda disponível"
- Selo "ÚLTIMAS UNIDADES": amarelo piscante (#FACC15) com borda preta
- Texto destaque: branco sobre vermelho / preto sobre claro
- CTA: preto sólido (#0A0A0A) com texto amarelo, ou amarelo sólido com texto preto

**Tipografia:**
- Número de unidades ("17"): Montserrat Black ultra-bold, 72-96pt — maior elemento
- Label "UNIDADES RESTANTES": Inter SemiBold caixa alta, 20-24pt
- Headline: Montserrat Bold caixa alta
- CTA: Montserrat Bold caixa alta, 24pt

**Iluminação do produto:** key light a 45° do topo-esquerda, luz **hard** para dramatizar. Specular discreto. Drop shadow: ângulo 45°, blur 20px, preto 35% opacidade.

**Fundo:** gradiente vermelho com **5% noise** para evitar banding. Pode incluir leve vignette escuro nas bordas para reforçar tom de alerta.

**Saturação:** vermelho em alta saturação; produto mantém cor natural para contraste — ele é o prêmio contra o fundo de alerta.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline top-center em 1-2 linhas (max 5 palavras): "ÚLTIMAS UNIDADES"
2. Produto hero à esquerda (35% da largura)
3. À direita: número gigante "17" em ultra-bold, label "UNIDADES RESTANTES" abaixo
4. Abaixo do número: barra horizontal de estoque — 85% preenchida (vendido, vermelho) + 15% vazio (restante, laranja claro)
5. Micro-texto abaixo da barra: "85% já vendido"
6. Selo triangular top-right "ESTOQUE BAIXO" rotacionado -12°
7. CTA retangular na base: "GARANTIR UNIDADE"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-20%: Headline "ÚLTIMAS UNIDADES" centralizada
- 20-45%: Produto hero centralizado
- 45-62%: Número gigante "17" com label "UNIDADES" abaixo
- 62-75%: Barra horizontal de estoque full-width (85% vermelho, 15% claro) + micro-texto
- 75-90%: CTA full-width preto
- 90-100%: Micro-timestamp "Atualizado há 3 min" (ok perder)

**16:9:** NÃO SUPORTADO. Layout wide achata a barra de estoque e tira o peso emocional do número central. Usar F121 (Price-Drop) para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-urgency Inventory Scarcity Alert ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: diagonal gradient from deep alert {BG_PRIMARY} at top to darker {BG_SECONDARY} at bottom, with 5% film grain overlay and soft vignette at corners for alarm mood
- Top center: bold uppercase headline "{HEADLINE}" in white, Montserrat Bold, 2 lines maximum
- Left side (35% width): {HERO_SCENE}
- Right side: massive number "{UNITS_LEFT}" in ultra-bold Montserrat Black white, occupying 35% of image height, slight text-shadow for depth
- Directly below the number: uppercase label "UNIDADES RESTANTES" in Inter SemiBold white
- Below the label: horizontal inventory bar full-width, 20px height, rounded corners, filled {SOLD_PERCENT}% from left with bright alert {TEXT_MUTED} (the sold portion), remaining filled with light peach {TEXT_MUTED_2} (the available portion). Small text above the transition line
- Small white text below bar: "{SOLD_PERCENT}% já vendido"
- Top-right corner: triangular warning badge in {BADGE_BG} with {BADGE_TEXT} bold text "ESTOQUE BAIXO", rotated -12 degrees
- Bottom center: solid {CTA_BG} rectangular CTA button with yellow bold uppercase text "{CTA_TEXT}", clean typography only
- Optional small timestamp bottom corner: "{TIMESTAMP_MICRO}" in tiny white text (e.g., "atualizado agora")

STYLE:
- High-urgency commercial design, alarming but not cheap
- All typography uses solid flat colors with correct spelling mandatory
- Only the hero product has photographic lighting — all UI elements stay flat
- The massive number must dominate the right half of the image
- Scroll-stopping: readable at Instagram thumbnail size (~200px tall)
- Clear visual hierarchy: number → product → bar → CTA
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Units remaining number
2. Product hero
3. Stock bar
4. Warning badge
5. Headline
6. CTA
7. Timestamp (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): Headline "{HEADLINE}" centered, white bold uppercase
- Middle-upper (20-45%): Product hero centered and enlarged
- Middle (45-62%): Massive number "{UNITS_LEFT}" centered with label "UNIDADES" below
- Middle-lower (62-75%): Full-width horizontal inventory bar {SOLD_PERCENT}% red filled, small text "{SOLD_PERCENT}% já vendido"
- Lower (75-90%): CTA full-width solid black with yellow bold text
- Bottom (90-100%): Timestamp micro-text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, premium supplement, 300g size"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"urgent"` | `"urgent"` / `"premium-urgent"` |
| `UNITS_LEFT` | sim | — | `"17"` |
| `SOLD_PERCENT` | sim | — | `"85"` (entre 70-95) |
| `HEADLINE` | sim | — | `"ÚLTIMAS\nUNIDADES"` |
| `CTA_TEXT` | não | `"GARANTIR UNIDADE"` | `"PEGAR A MINHA"` / `"RESERVAR"` |
| `TIMESTAMP_MICRO` | não | `"Atualizado agora"` | `"Atualizado há 3 min"` |
| `TONE` | sim | `"urgent-alarm"` | `"urgent-alarm"` / `"premium-urgency"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#000000"` (substitui fundo vermelho por preto) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (escassez direta):**
```
17 unidades. Atualizado agora.

A Creatina Douravita 300g desse lote tá acabando. Quando zerar, próxima reposição é em 3 semanas.

Se tá no seu radar, pega antes de acabar.
```

**Primary Text — Variação B (educativa + urgência):**
```
A gente fabrica em lote. Cada lote dura 30-40 dias.

O lote atual da Creatina Douravita 300g já tá com 85% vendido. Restam 17 potes até a próxima produção (~3 semanas).

Garante o seu agora.
```

**Primary Text — Variação C (direto):**
```
Tá acabando.

17 potes. Depois só em 3 semanas.
```

**Título do anúncio (headline):**
- A: `Apenas 17 unidades`
- B: `85% já vendido`
- C: `Últimas unidades em estoque`

## Variações A/B do Formato

1. **V1 — Dark Premium:** fundo preto #0A0A0A + número em amarelo #FACC15 + barra de estoque em gradient amber. Percebido como "luxo escasso" — use para produtos premium.
2. **V2 — Countdown + Estoque:** adicione timer regressivo (HH:MM:SS) ao lado do número de unidades. Dupla pressão (tempo + estoque). Melhor em campanhas de flash sale.
3. **V3 — Lista de Pedidos Recentes:** substitua barra por lista vertical "Maria P. comprou há 2 min / João S. comprou há 5 min / Ana R. comprou há 8 min". Prova social + escassez combinadas.

## Compliance (BR)

- **CDC + Art. 37:** o número de unidades exibido deve ser real. Exibir "17 unidades" quando há 170 em estoque = propaganda enganosa (caso julgado pelo Procon SP em 2023 contra e-commerce).
- **Meta Ads:** anúncios com urgência extrema ("ACABA EM 5 MIN") podem ser reprovados por "pressão indevida". Manter tom de alerta sem intimidação.
- **Produto saúde (Douravita):** sem promessas terapêuticas — foco 100% em disponibilidade/estoque.

## Export Specs

- Formato: PNG (preferido, texto do número nítido) ou JPG 90% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F128-{produto-slug}-{units}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- QR code
- Logo da marca em miniatura (rodapé)
- Termos legais em fonte pequena ("*estoque atualizado em tempo real")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)
- Contador live de unidades (se for atualizável, usar integração API no post, não na imagem)

## Erros Comuns

1. **Número muito alto ("173 unidades"):** escassez não dispara acima de ~50 unidades. Se há muito estoque, usar F121 (Price-Drop) ou F123 (Free Shipping) em vez de forçar urgência falsa.
2. **Barra preenchida abaixo de 70%:** estoque com menos de 70% "vendido" não parece acabando — parece início de campanha. Ajustar para 80-95% preenchida.
3. **Fundo neutro/calmo:** se o fundo é branco ou azul claro, perde o tom de alerta. A paleta vermelha (ou preta com acentos vermelhos) é essencial para o formato funcionar.
