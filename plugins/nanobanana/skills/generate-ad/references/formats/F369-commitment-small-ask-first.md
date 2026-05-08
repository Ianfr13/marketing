---
id: F369
template_version: 2.0
name: Commitment / Small Ask First
category: Psychology, Viral & Trends
subcategory: Foot-in-the-Door
industry: multi
ad_type: static
angles:
- micro-commitment
- lead-gen
- low-friction
- foot-in-the-door
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- trial-offer
- quiz-cta
- first-touch-cold
avoid_for:
- bofu-conversao-imediata
- high-ticket-direct
- retargeting-quente
event_tags: []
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
  - id: taboola_feed_thumbnail
    name: Taboola Feed Thumb
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_midarticle
    name: Taboola Mid-Article
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: yt_masthead
    reason: 16:9 funciona mas headline ficaria muito pequena em masthead
  - id: gdn_leaderboard
    reason: 728x90 — texto de pergunta não lê
  - id: gdn_mobile_banner
    reason: 320x50 — pergunta + CTA não cabem
  - id: fb_right_column
    reason: Low-res desktop — micro-commitment quebra
template_color_defaults:
  BG_PRIMARY: '#FAF6F0'
  ACCENT: '#F57B51'
  TEXT_PRIMARY: '#1E3A5F'
  BORDER: '#FFFFFF'
  BORDER_2: '#D1D5DB'
  TEXT_PRIMARY_2: '#F57B51'
  TEXT_MUTED: '#6B7280'
  CTA_TEXT: '#FFFFFF'
---

# Commitment / Small Ask First

Anúncio estático que pede ALGO PEQUENO antes da venda — uma resposta a pergunta, um quiz de 10s, um download grátis, um teste de 7 dias. Ativa foot-in-the-door: quem concorda com pedido pequeno tem 2-4x mais chance de concordar com pedido grande depois.

## Psicologia

- **Foot-in-the-Door (Freedman-Fraser):** compromisso pequeno cria identidade de "pessoa que disse sim" — próximo sim vem por consistência.
- **Self-Perception (Bem):** respondendo a pergunta sobre o problema, o usuário se convence sozinho de que precisa da solução.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white quente (#FAF6F0) ou azul muito claro (#EAF2FB) — low-threat, amigável
- Texto principal: azul-marinho (#1E3A5F) ou grafite (#2A2A2A)
- Destaque da pergunta: coral suave (#F57B51) ou verde menta (#3BB273)
- CTA: cor primária sólida, bordas arredondadas generosas (12-16px radius)
- Opções (se for quiz): cards com borda 1px cinza #D1D5DB + check/radio indicator

**Tipografia:**
- Pergunta (headline): serif friendly (Lora, Merriweather) ou humanista (Inter Display) — tom conversacional
- Opções de resposta: Inter Medium
- Body: Inter Regular
- CTA: Inter SemiBold

**Iluminação (se houver produto):** soft light difuso, overcast style — nada dramático. Key a 30° frontal. Sombra mínima.

**Fundo:** sólido sem gradiente, max 2% noise. Muito whitespace. Micro-ilustrações line-art opcionais em canto (25% opacidade).

**Saturação:** baixa-média. Apenas CTA e destaque da pergunta em saturação média. Produto (se houver) em tom natural.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Header (10%): brand tag pequena + "1 pergunta rápida" ou "Em 10 segundos"
2. Pergunta grande (25%) em fonte serif amigável, max 10 palavras, termina com "?"
3. 2-3 opções de resposta (40%) em cards selecionáveis visualmente (checkboxes/radios), cada um com ícone line-art minimal
4. CTA (15%): "Continuar" ou "Ver resultado" — promete descoberta, não venda
5. Microcopy (10%): "Resultado personalizado em 30 segundos · Sem compra obrigatória"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-15%: brand tag + "1 pergunta rápida"
- 15-35%: Pergunta
- 35-78%: Opções de resposta empilhadas
- 78-90%: CTA
- 90-100%: microcopy de garantia

**16:9:** PARCIALMENTE SUPORTADO (Taboola native). Layout muda: pergunta à esquerda 60%, opções verticais à direita 40%. Não recomendado para feed Meta — usa-se F204 (Quiz Card Horizontal).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a friendly low-threat Commitment / Small Ask ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (quiz-card approachable layout):
- Background: {BG_PRIMARY} solid color, 2% subtle paper texture, very calm, no gradient, no dramatic elements
- Top 10%: small brand mark and tiny all-caps microcopy "{TEASER_MICROCOPY}" (e.g., "1 PERGUNTA RÁPIDA") in {ACCENT}
- Headline area (15-40%): friendly serif question "{QUESTION}" in {TEXT_PRIMARY}, sentence case, ending with question mark, large but not overpowering
- Options area (40-78%): 2 or 3 horizontal answer cards stacked, each card {BORDER} with 1px border {BORDER_2}, rounded corners 12px, padding generous, each card contains: a small line-art icon on the left, answer text "{OPTION_N}" centered, a small radio/check indicator on the right
- CTA (78-90%): rounded rectangle button with coral fill {TEXT_PRIMARY_2}, bold white text "{CTA_TEXT}" (e.g., "CONTINUAR" or "VER RESULTADO"), 16px corner radius
- Bottom 10%: {TEXT_MUTED} microcopy "{REASSURANCE_MICROCOPY}" (e.g., "Resultado em 30 segundos — sem compra obrigatória")

STYLE:
- Inviting, approachable, editorial — feels like a low-stakes magazine quiz
- Minimal flat line-art icons, no 3D, no photography unless product is integrated small in corner
- All text with correct spelling mandatory
- High whitespace, breathable, uncluttered
- Mobile-first readability
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Question headline
2. Answer option cards
3. CTA
4. Teaser microcopy
5. Reassurance microcopy (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (0-15%): teaser microcopy in coral
- Middle-upper (15-35%): Question "{QUESTION}" centered
- Middle (35-78%): options stacked vertically, each full-width card
- Lower (78-90%): CTA button full-width
- Bottom (90-100%): reassurance microcopy

Everything else (palette, calm tone, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita Creatina"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"friendly"` | `"friendly"` / `"editorial"` / `"premium-soft"` |
| `TEASER_MICROCOPY` | sim | `"1 PERGUNTA RÁPIDA"` | `"EM 10 SEGUNDOS"` / `"DESCUBRA"` |
| `QUESTION` | sim | — | `"Qual é seu maior objetivo neste trimestre?"` |
| `OPTION_1` | sim | — | `"Mais energia no dia a dia"` |
| `OPTION_2` | sim | — | `"Recuperação pós-treino"` |
| `OPTION_3` | não | — | `"Ganhar massa muscular"` |
| `CTA_TEXT` | sim | `"VER RECOMENDAÇÃO"` | `"CONTINUAR"` / `"DESCOBRIR"` |
| `REASSURANCE_MICROCOPY` | sim | — | `"Resultado em 30s · sem compra obrigatória"` |
| `TONE` | sim | `"friendly"` | `"friendly"` / `"editorial"` / `"professional-warm"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (curiosidade suave):**
```
Uma pergunta rápida — a resposta muda tudo.

A Douravita montou um guia de 30 segundos que recomenda o suplemento certo pro seu momento, baseado em 3 perguntas.

Sem compra obrigatória. Só clareza.
```

**Primary Text — Variação B (personalização):**
```
Nem todo mundo precisa da mesma coisa depois dos 55.

Responde 3 perguntas e a gente mostra exatamente qual combinação faz sentido pro seu objetivo — energia, articulação ou memória.

É grátis, leva 30 segundos.
```

**Primary Text — Variação C (direta):**
```
Antes de comprar, descobre o que precisa.

Quiz de 30 segundos:
→ Qual seu objetivo?
→ Como está sua rotina?
→ O que já tentou?

A recomendação vem personalizada.
```

**Título do anúncio (headline):**
- A: `Descubra seu suplemento ideal em 30s`
- B: `Uma pergunta, resultado personalizado`
- C: `Responde 3 perguntas. A gente indica.`

## Variações A/B do Formato

1. **V1 — Apenas 2 opções (binary):** simplifica decisão, converte melhor em cold ultra-frio. Menos dados coletados.
2. **V2 — Checkbox múltiplo:** em vez de radio (1 resposta), permitir múltipla seleção. Coleta mais signal pra ML, mas atrito sobe ligeiramente.
3. **V3 — Pergunta de problema (não objetivo):** trocar "qual seu objetivo?" por "qual seu maior desafio?" — framing de dor cresce CTR em público warm 35-55.

## Compliance (BR)

- **LGPD:** se coleta email/telefone após resposta, precisa consent explícito no formulário de destino — a imagem promete resultado, a landing precisa entregar sem forçar cadastro excessivo.
- **Meta Ads:** quizzes disparam revisão manual frequente — manter pergunta neutra, sem atributos pessoais sensíveis (saúde mental, orientação, status financeiro).
- **Produto saúde (Douravita):** recomendação de suplemento a partir de quiz NÃO pode assumir papel de diagnóstico clínico — incluir microcopy "não substitui orientação médica" na landing.

## Export Specs

- Formato: PNG (preferido — texto e bordas crisp) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F369-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay:
- Seta/ícone dentro do CTA
- QR code
- Logo da marca em miniatura
- Termos legais em fonte pequena
- URL / short link
- Selos LGPD / políticas de privacidade

## Erros Comuns

1. **Pergunta que parece venda:** "Você quer comprar X?" não é commitment — tem que ser sobre o problema/objetivo do usuário.
2. **4+ opções:** volta ao paradox of choice — manter em 2 ou 3 sempre.
3. **CTA prometendo venda direta:** "Comprar" destrói o foot-in-the-door — usar "Ver resultado", "Continuar", "Descobrir".
