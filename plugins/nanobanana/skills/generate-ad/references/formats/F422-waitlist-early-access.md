---
id: F422
template_version: 2.0
name: Waitlist / Early Access
category: Product Launch
subcategory: Pre-Launch Lead Capture
industry: multi
ad_type: static
angles: [exclusividade, escassez, fomo, pertencimento]
funnel_stages: [tofu, mofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [lead-capture, pre-lancamento, beta-testing, lista-vip]
avoid_for: [bofu-comoditizado, bottom-urgency-agressivo]
event_tags: [beta-launch, waitlist-open, early-access-week]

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
    - { id: taboola_feed_thumbnail, reason: "Native — lista VIP é CTA direto, reprovado" }
    - { id: taboola_midarticle,     reason: "Native — hierarquia promocional quebra editorial" }
    - { id: yt_masthead,            reason: "16:9 não acomoda contador + CTA verticais" }
    - { id: gdn_leaderboard,        reason: "728x90 não comporta contador + lista" }
    - { id: gdn_mobile_banner,      reason: "320x50 sem espaço para posição na fila" }
    - { id: fb_right_column,        reason: "Low-res apaga o contador de vagas" }
---

# Waitlist / Early Access

Anúncio estático para captura de lista de espera — benefício exclusivo (desconto, brinde, acesso antecipado), contador de vagas/pessoas na fila e CTA para entrar. Usar em fase de pré-lançamento logo após o teaser inicial, quando já existe hype base.

## Psicologia

- **Escassez + exclusividade:** "X vagas restantes" ou "entrada limitada" cria urgência sem precisar de desconto agressivo — o valor percebido vem da seleção.
- **Prova social de demanda:** mostrar número de pessoas já na fila ("+2.847 já entraram") valida que vale a pena — o cérebro imita comportamento de grupo.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente suave roxo-azul #1E1B4B → #312E81 (premium-tech) ou branco #FFFFFF com accent
- Destaque principal: dourado #F59E0B ou ciano neon #22D3EE
- Heading: branco #FFFFFF sobre escuro, ou azul-noite #1E1B4B sobre branco
- CTA: fill sólido em accent color com texto contrastante
- Contador: caixa destacada com borda + fundo leve

**Tipografia:**
- Headline: Montserrat Bold caixa alta, 44-56pt
- Número de vagas: Montserrat Black, 72-96pt
- "EARLY ACCESS" / "LISTA VIP": Inter SemiBold com letter-spacing +0.1em
- CTA: Montserrat Bold 22pt caixa alta

**Iluminação:** se houver produto, rim light suave + key difusa. Mood aspiracional premium. Glow discreto atrás do CTA (box-shadow 0 0 40px accent com opacidade 30%).

**Sombras:** cards com drop shadow (angle 90°, blur 32px, opacidade 25%). Contador de vagas com leve elevação visual.

**Fundo:** gradiente suave sem noise visível, OU cor chapada com padrão geométrico leve (dots 2% opacity). Evitar ruído — estética clean tech.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 15%: label "LISTA VIP" / "EARLY ACCESS" em caps amplo
2. Center-upper: headline 2 linhas "ENTRE ANTES DE TODO MUNDO / ECONOMIZE 30%"
3. Center: card contador com "+{N} JÁ NA FILA" OU "RESTAM {N} VAGAS"
4. Center-lower: 3 bullets de benefícios exclusivos (ícone + texto curto)
5. Bottom: CTA sólido em accent color com texto contrastante
6. Logo da marca top-right

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-20%: label "LISTA VIP"
- 20-40%: headline em 2-3 linhas, centralizado
- 40-60%: card contador grande
- 60-80%: 3 bullets empilhados
- 80-90%: CTA full-width
- 90-100%: logo + disclaimer (pode ser cortado)

**16:9:** NÃO SUPORTADO. Layout precisa de stack vertical para hierarquia (label → headline → contador → bullets → CTA). Wide comprime demais e quebra a sequência de leitura. Usar F421 (Coming Soon) para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium waitlist / early-access ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: smooth diagonal gradient from deep indigo #1E1B4B (top-left) to rich purple #312E81 (bottom-right), no visible grain, clean premium feel
- Top 15%: label "{ACCESS_LABEL}" (e.g., "LISTA VIP" / "EARLY ACCESS") in golden {ACCENT_COLOR}, Inter SemiBold uppercase with wide letter-spacing, centered
- Upper-center (20-35%): headline "{HEADLINE_PT}" in pure white #FFFFFF, Montserrat Bold, 2-3 lines, centered, bold scale
- Center (40-55%): elevated counter card with subtle dark background, soft white inner glow, displaying "{COUNTER_DISPLAY}" (e.g., "+2.847 JÁ NA FILA" or "RESTAM 153 VAGAS") in Montserrat Black white, massive numerals
- Lower-middle (60-75%): three benefit bullets stacked, each with small {ACCENT_COLOR} flat icon + short white text in Inter SemiBold
- Bottom (80-92%): solid rectangular CTA button filled with golden {ACCENT_COLOR}, navy text "{CTA_TEXT}" in Montserrat Bold uppercase, soft glow shadow beneath (40px blur, 30% opacity)
- Top-right corner: small {BRAND_NAME} logo in white at 80% opacity

STYLE:
- Premium tech / luxury beta aesthetic (Apple pre-order / Linear waitlist)
- All text elements use solid flat colors with correct spelling mandatory
- Clean, minimalist, high-end — restraint over decoration
- No photographic elements (or very minimal product ghost), all typography-driven
- Mobile-first readability, high contrast between white text and dark gradient
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Counter card
3. CTA button
4. Access label
5. Benefit bullets
6. Logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-20%): "{ACCESS_LABEL}" in accent color uppercase
- Middle-upper (20-40%): "{HEADLINE_PT}" centered, larger scale
- Middle (40-60%): counter card "{COUNTER_DISPLAY}" centered, massive typography
- Middle-lower (60-78%): three benefit bullets stacked vertically
- Lower (80-90%): CTA button full-width
- Bottom: brand logo (can be cropped)

Everything else (palette, gradient, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `ACCESS_LABEL` | sim | `"LISTA VIP"` | `"LISTA VIP"` / `"EARLY ACCESS"` / `"BETA EXCLUSIVO"` |
| `HEADLINE_PT` | sim | — | `"ENTRE ANTES DE\nTODO MUNDO.\nECONOMIZE 30%."` |
| `COUNTER_DISPLAY` | sim | — | `"+2.847 JÁ NA FILA"` / `"RESTAM 153 VAGAS"` |
| `BENEFIT_1` | sim | — | `"30% off exclusivo no lançamento"` |
| `BENEFIT_2` | sim | — | `"Brinde surpresa no primeiro pedido"` |
| `BENEFIT_3` | sim | — | `"Acesso 7 dias antes do público"` |
| `ACCENT_COLOR` | sim | `"#F59E0B"` | `"#F59E0B"` / `"#22D3EE"` / `"#E94560"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium-tech"` (premium-tech/luxury/minimal) |
| `TONE` | sim | `"premium-exclusive"` | `"premium-exclusive"` / `"tech-beta"` / `"aspirational"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"ENTRAR NA LISTA"` | `"GARANTIR VAGA"` / `"QUERO FAZER PARTE"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (escassez direta):**
```
2.847 pessoas já entraram na lista VIP do próximo lançamento Douravita.

Quem entra ganha:
✅ 30% off no lançamento
✅ Brinde surpresa no primeiro pedido
✅ Acesso 7 dias antes do público

Lista fecha em 48h. Entra aí.
```

**Primary Text — Variação B (pertencimento):**
```
Antes de a gente lançar pro público, a gente libera pra lista VIP.

Você recebe o link antes, compra mais barato e ganha brinde.

Zero compromisso — só um e-mail pra receber o aviso.
Entra na lista no link abaixo.
```

**Primary Text — Variação C (tech/curiosidade):**
```
Produto novo. Beta fechado.

Os primeiros 500 da lista ganham 30% off vitalício + kit de lançamento.

Quer uma vaga? → link na bio.
```

**Título do anúncio (headline):**
- A: `Lista VIP Douravita`
- B: `Early Access — 30% off`
- C: `Entre antes de todo mundo`

## Variações A/B do Formato

1. **V1 — Fundo claro premium:** troque gradiente escuro por branco #FFFFFF + accent dourado, texto em azul-noite. Estética editorial feminina, melhor para beleza/longevidade.
2. **V2 — Progress bar:** substitui contador numérico por barra de progresso visual ("87% das vagas preenchidas") com preenchimento em accent color. Converte melhor quando fila já está cheia.
3. **V3 — Foto do produto fantasma:** adiciona silhueta muito sutil do produto de fundo (20% opacidade) — dá contexto pro que está sendo esperado sem spoiler total.

## Compliance (BR)

- **CDC:** contador precisa ser real — se "2.847 na fila" for fictício, é propaganda enganosa. Conectar ao CRM/Mailchimp real ou usar ranges ("mais de 2.000").
- **Meta Ads:** promessa de "acesso exclusivo" exige que a lista realmente tenha diferenciação do público geral — política de bait-and-switch rejeita ads que prometem VIP e dão nada.
- **Produto saúde (Douravita):** "30% off no lançamento" = ok. "Tratamento exclusivo pra longevidade" = claim terapêutico proibido em imagem.

## Export Specs

- Formato: PNG (preferido pelos gradientes limpos) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F422-{produto-slug}-waitlist-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Ícones dos bullets de benefício (modelo gera inconsistente)
- Seta no CTA
- QR code para link da lista
- Logo grande da marca (manter pequeno no template)
- URL / short link
- Disclaimer legal ("*benefícios sujeitos à disponibilidade")

## Erros Comuns

1. **Contador estático ou falso:** "1.000 já entraram" sem atualização perde credibilidade. Atualizar o ad a cada 500 novos leads ou usar range ("mais de 2k").
2. **Benefícios vagos ("benefícios exclusivos"):** precisa listar concretamente (desconto, brinde, acesso X dias antes) — especificidade aumenta conversão 40%.
3. **CTA transacional ("Comprar"):** formato é captura de lead, não venda. Usar verbos de pertencimento ("Entrar na lista", "Garantir vaga", "Quero fazer parte").
