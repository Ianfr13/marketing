---
id: F464
template_version: 2.0
name: Survey / Feedback Request
category: E-Commerce & DTC
subcategory: Retargeting & Remarketing
industry: multi
ad_type: static
angles:
- voz-cliente
- engajamento
- relacionamento
- prova-melhoria
funnel_stages:
- bofu
- pos-venda
funnel_stage_primary: bofu
audience_temp:
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- coleta-reviews
- nps
- melhoria-produto
- engajamento-pos-compra
avoid_for:
- cold-audience
- aquisicao
- funil-direto-venda
event_tags:
- pos-compra
- trimestral-nps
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
  unsupported:
  - id: taboola_midarticle
    reason: Pesquisa dentro de artigo confunde com conteúdo editorial
  - id: yt_masthead
    reason: 16:9 de alta visibilidade é caro demais para pesquisa de opinião
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para pergunta + escala
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res — escala/estrelas ficam ilegíveis
template_color_defaults:
  BG_PRIMARY: '#FAFAFA'
  BG_SECONDARY: '#EFF6FF'
  ACCENT: '#1A1A2E'
  TEXT_MUTED: '#374151'
  ACCENT_2: '#FBBF24'
  CTA_BG: '#2563EB'
  CTA_TEXT: '#FFFFFF'
---

# Survey / Feedback Request

Anúncio estático pós-venda que pede feedback em formato de pergunta visual — escala NPS (0-10), estrelas (1-5) ou emoji face scale. Objetivo duplo: coletar dados reais e reaquecer cliente para próxima compra. Usar 7-21 dias após entrega, quando a memória do produto ainda é recente.

## Psicologia

- **Consistência (Cialdini):** ao registrar opinião favorável, o cliente se compromete mentalmente com a marca e recompra mais fácil.
- **Reciprocidade inversa:** perguntar em vez de vender é raro em ads; quebra o padrão de scroll e gera gratidão.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white acolhedor (#FAFAFA) ou azul bebê suave (#EFF6FF)
- Headings: azul escuro (#1A1A2E)
- Pergunta principal: cinza escuro (#374151)
- Escala/estrelas: amarelo ouro vibrante (#FBBF24)
- CTA: azul brand (#2563EB) com texto branco

**Tipografia:**
- Pergunta: Montserrat Medium 36pt (tom conversacional, não imperativo)
- Escala/números: Inter Bold 48pt para os marcadores
- Subtexto ("Leva 30 segundos"): Inter Regular 18pt cinza
- CTA: Montserrat Bold 22pt caixa alta

**Iluminação do produto:** produto em miniatura no topo ou canto, iluminação soft-box uniforme (sem specular agressivo — o produto é secundário aqui). Drop shadow suave: 45°, blur 20px, preto 15%.

**Fundo:** plano com 3% noise. Opcional: bolhas de pensamento/diálogo esmaecidas (5% opacidade) sugerindo conversa.

**Saturação:** baixa no geral; apenas a escala/estrelas tem saturação alta (atrai atenção).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10-20%: mini headline "SUA OPINIÃO VALE" ou nome da marca + "quer ouvir"
2. 20-40%: pergunta dominante ("O que achou da Creatina Douravita?")
3. 40-65%: escala visual — 5 estrelas grandes OU NPS 0-10 em linha OU 5 emojis face
4. 65-78%: subtexto + incentivo ("Leva 30 segundos. Em troca: R$ 10 OFF na próxima.")
5. 78-90%: CTA retangular azul
6. 90-100%: privacidade pequena

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: headline + pergunta
- 25-50%: escala vertical ou estrelas grandes centralizadas
- 50-68%: subtexto + incentivo
- 68-80%: produto miniatura (opcional)
- 80-90%: CTA full-width
- 90-100%: privacidade

**16:9 (wide — taboola_feed_thumbnail):** SUPORTADO. Pergunta à esquerda (40% da largura), escala horizontal à direita (50%), CTA embaixo. Ideal para Taboola porque se parece com widget de pesquisa editorial.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a friendly post-purchase feedback request ad in {ASPECT_RATIO} aspect ratio.

COMPOSITION (horizontal layout, conversational tone):
- Background: {BG_PRIMARY} or {BG_SECONDARY}, with 3% subtle grain, optional faint speech-bubble shapes at 5% opacity in corners
- Top 10-20%: small label "{LABEL_TEXT}" in Inter Regular uppercase tracked, brand {ACCENT}
- 20-40%: main question "{QUESTION}" in Montserrat Medium, {TEXT_MUTED}, left-aligned or centered, max two lines
- 40-65%: visual scale depending on {SCALE_TYPE} — five large {ACCENT_2} stars evenly spaced, OR NPS 0-10 numbered buttons in a horizontal row, OR five emoji face scale (sad, meh, neutral, happy, love)
- 65-78%: supporting subtext "{SUPPORT_TEXT}" in Inter Regular gray and small incentive line "{INCENTIVE_LINE}" highlighted in brand blue
- 78-90%: rectangular CTA button in brand {CTA_BG} with white bold text "{CTA_TEXT}"
- Bottom 90-100%: tiny gray privacy note "{PRIVACY_NOTE}"

STYLE:
- Friendly survey card aesthetic, like Typeform / Google Forms polished
- No aggressive sales language, the tone is "we want to listen"
- Scale is the visual hero, everything else supports
- Optional small product thumbnail in top-right corner for context
- Correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Visual scale (stars/NPS/emoji)
2. Question
3. CTA
4. Incentive line
5. Label
6. Privacy note

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): label + question centered
- Middle-upper (25-50%): visual scale centered, larger
- Middle (50-68%): supporting subtext + incentive highlighted
- Lower-middle (68-80%): optional product thumbnail
- Lower (80-90%): CTA full-width blue button
- Bottom (90-100%): privacy note tiny

Everything else (palette, typography) identical to base.
```

### Override 16:9 (Taboola)

```
Replace COMPOSITION with wide horizontal layout:
- Left 40%: label + question stacked vertically, centered vertically
- Right 50%: visual scale horizontal
- Bottom 10%: CTA + incentive line in single row

Everything else identical to base. Muted saturation overall to match Taboola editorial feel.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `LABEL_TEXT` | sim | `"SUA OPINIÃO VALE"` | `"NPS DOURAVITA"` |
| `QUESTION` | sim | — | `"O que você achou da Creatina?"` |
| `SCALE_TYPE` | sim | `"stars"` | `"stars"` / `"nps"` / `"emoji"` |
| `SUPPORT_TEXT` | sim | `"Leva menos de 30 segundos"` | `"Só 3 perguntas rápidas"` |
| `INCENTIVE_LINE` | sim | — | `"Em troca: R$ 10 OFF na próxima"` |
| `CTA_TEXT` | sim | `"RESPONDER AGORA"` | `"AVALIAR EM 30s"` |
| `PRIVACY_NOTE` | sim | `"Sua resposta não é pública"` | `"Dados LGPD seguros"` |
| `PRODUCT_HERO_VISUAL` | não | — | `"matte-black supplement jar"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium"` |
| `TONE` | sim | `"warm"` | `"warm"` / `"neutral"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BRAND_ACCENT_OVERRIDE` | não | `"#2563EB"` | `"#16A34A"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (coleta + recompensa):**
```
30 dias usando a Creatina Douravita — dá pra sentir a diferença? ⭐

Queremos ouvir sua resposta honesta (vale 3 ou 5 estrelas, a gente aguenta).

Em troca: R$ 10 OFF na próxima recompra. Leva 30 segundos.
```

**Primary Text — Variação B (comunidade):**
```
A gente ajusta fórmula, rótulo, entrega — baseado no que você fala.

Sua avaliação da Creatina entra no próximo ciclo de decisão. Anônima, 30 segundos, R$ 10 de bônus.
```

**Primary Text — Variação C (direta):**
```
De 1 a 5 estrelas: como foi sua experiência com a Creatina? 🌟
Responde aí. R$ 10 OFF te esperando no fim.
```

**Título do anúncio (headline):**
- A: `Avalie a Creatina e ganhe R$ 10 OFF`
- B: `Sua opinião em 30 segundos`
- C: `Como foi sua experiência?`

## Variações A/B do Formato

1. **V1 — NPS 0-10 Grid:** escala NPS em vez de estrelas, gradiente vermelho→verde atrás dos números. Ideal para marcas que rodam NPS trimestral.
2. **V2 — Single Question Card:** apenas pergunta + CTA, sem escala pré-visível (a escala aparece depois do clique). Menor fricção visual, funciona em Stories rápidos.
3. **V3 — Pergunta Aberta:** headline é a pergunta em si grande ("O que mudaria na Creatina?") + CTA "Escrever resposta". Pouca gente responde, mas qualidade de resposta é alta.

## Compliance (BR)

- **LGPD:** deixar explícito se a resposta é anônima ou vinculada ao cadastro. Se vinculada, mencionar finalidade ("melhoria de produto") no campo de privacidade.
- **Meta Ads:** pesquisa com recompensa financeira é ok, mas manter valor simbólico (<R$ 50). Acima disso pode ser interpretado como "compra de review".
- **Produto saúde (Douravita):** pergunta não pode sugerir resultado terapêutico ("Você melhorou da dor?" é proibido). Manter neutra: "Como foi sua experiência?" ou "O que achou da textura/sabor?".

## Export Specs

- Formato: PNG (preferido — escala de estrelas pixeliza em JPG baixo) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F464-survey-{produto-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone no CTA
- QR code do formulário
- Logo da marca em miniatura
- Termos legais ("*oferta válida na próxima compra")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Escala desalinhada:** se as 5 estrelas têm espaçamento desigual ou tamanhos diferentes, o visual parece amador e a taxa de clique cai. Grid rigoroso.
2. **Incentivo agressivo demais:** R$ 50 OFF por responder pesquisa soa a suborno e Meta pode reprovar. Manter ≤ R$ 20 ou brinde pequeno.
3. **Pergunta longa (15+ palavras):** perde scroll. Formato funciona com pergunta curta e direta ("O que achou do produto?"), aprofundamento fica no formulário em si.
