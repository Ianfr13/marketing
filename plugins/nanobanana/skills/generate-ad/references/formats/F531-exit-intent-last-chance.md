---
id: F531
template_version: 2.0
name: Exit Intent / Last Chance
category: E-Commerce & DTC
subcategory: Retargeting
industry: multi
ad_type: static
angles:
- ultima-chance
- retargeting
- recuperacao
- conversao
funnel_stages:
- bofu
funnel_stage_primary: bofu
audience_temp:
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- retargeting-carrinho
- recuperacao-intent
- conversao-final
- reativacao
avoid_for:
- cold-audience
- tofu
- premium-luxo
event_tags:
- cart-abandonment
- retargeting
- last-chance
- final-push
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
    reason: Native — estética de ultimato viola editorial
  - id: taboola_midarticle
    reason: Native — sem retargeting pixel, formato perde razão
  - id: yt_masthead
    reason: Formato 16:9 — narrativa de carrinho abandonado precisa contexto mobile
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para 'lembrete + oferta'
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — perde força do lembrete visual
template_color_defaults:
  BG_PRIMARY: '#FEF3C7'
  BG_SECONDARY: '#FDE68A'
  BADGE_BG: '#EF4444'
  TEXT_PRIMARY: '#0F172A'
  BORDER: '#FACC15'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
---

# Exit Intent / Last Chance

Anúncio estático de retargeting para usuários que visitaram o produto ou abandonaram carrinho — remetendo o que "ficou pra trás" com oferta final ou cupom extra. Estética de lembrete-cartão-postal + urgência suave. Usar exclusivamente em audiência quente (site visitors últimos 7-14 dias).

## Psicologia

- **Efeito Zeigarnik:** decisão incompleta (carrinho abandonado) gera tensão mental — o criativo "fecha o loop" mostrando exatamente o que ficou pendente.
- **Aversão a perda concreta:** o produto já foi considerado, já faz parte do "quase meu" — perder agora custa mais que perder algo novo (efeito dotação).

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente quente (#FEF3C7 → #FDE68A) amarelo-manteiga ou preto elegante (#0F172A)
- Texto principal: navy #0F172A sobre claro OU branco sobre escuro
- Accent "ÚLTIMA CHANCE": vermelho-coral (#EF4444)
- Cupom destacado: amarelo-flash (#FACC15) com borda tracejada
- CTA: preto sólido (#000000)

**Tipografia:**
- Headline: Inter Black caixa alta, 40pt
- Sub-headline emocional ("Você esqueceu"): Inter SemiBold 26pt
- Cupom-código: monospace Roboto Mono Bold 40pt
- CTA: Inter Bold caixa alta, 24pt

**Iluminação:** produto com key light suave 50-60% difusa — tom "lembrete gentil" ao invés de "alarme". Drop shadow ângulo 90°, blur 20px, 20% opacidade.

**Fundo:** amarelo-manteiga ou gradient, 5% noise. Opcional: padrão de estampa de envelope/carta (linhas diagonais 2% opacidade).

**Ícones:** envelope aberto, carrinho de compras, seta de retorno — outlines 2px coral. Badge circular "VOLTA ASSIM" ou ícone ⏰.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10%: badge coral "ÚLTIMA CHANCE" + ícone envelope
2. Headline (10-28%): "VOCÊ ESQUECEU ALGO" ou "VOLTOU PRA PEGAR?" em navy bold
3. Produto hero (28-60%): à esquerda-centro — mesmo produto que o usuário viu/abandonou
4. Cupom destacado (60-76%): caixa amarelo-flash com borda tracejada, exibindo código + % de desconto (ex: "VOLTA10 — 10% OFF EXTRA")
5. Subcopy: "Guardamos por mais 24h"
6. CTA (82-92%): full-width preto
7. Bottom 8%: microcopy "Cupom exclusivo retargeting"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-22%): badge + headline
- Middle-upper (22-55%): produto centralizado
- 55-72%: cupom em caixa amarela destacada
- 72-85%: subcopy
- 85-95%: CTA full-width

**16:9:** NÃO SUPORTADO. Narrativa de "esqueceu/voltou" funciona em feed vertical mobile. Usar F121 ou F529 para wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an Exit-Intent / Last Chance retargeting ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: warm butter-yellow gradient from {BG_PRIMARY} to {BG_SECONDARY} with 5% subtle paper noise, optional thin diagonal envelope-pattern lines at 2% opacity
- Top (6-14%): small {BADGE_BG} rounded pill badge with white bold uppercase "{URGENCY_LABEL}" and tiny envelope icon
- Headline (14-30%): "{HEADLINE}" in {TEXT_PRIMARY} Inter Black uppercase 40pt, max 2 lines, centered
- Product hero (30-62%): photographic shot of {PRODUCT_HERO_VISUAL} positioned center-left, soft natural lighting 55% diffused from upper-left, drop shadow 90 degrees 20px blur 20% opacity
- Coupon highlight box (62-78%): {BORDER} rounded rectangle with dashed navy border 3px, containing coupon code "{COUPON_CODE}" in Roboto Mono Bold 40pt navy, next to discount text "{DISCOUNT_TEXT}" in Inter Bold navy 28pt
- Subcopy (78-85%): "{SUB_COPY}" in navy Inter SemiBold 22pt centered
- CTA (85-94%): solid rectangular CTA full-width, {CTA_BG} with white bold uppercase text "{CTA_TEXT}", 16px rounded corners
- Bottom (94-98%): microcopy "{EXCLUSIVITY_NOTE}" in small navy Inter Medium 14pt

STYLE:
- Warm reminder postcard aesthetic with soft urgency
- All text uses solid flat colors with correct spelling mandatory
- Product still clearly visible — the item the user remembers
- Dashed coupon border signals "cut out / redeem" metaphor
- Not alarm-urgent, more "we held this for you"
- Scroll-stopping: warm yellow stands out from typical blue/white feeds
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Coupon highlight box
3. Headline
4. CTA
5. Subcopy and badge

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-22%): coral badge + headline in 2 lines navy bold
- Middle-upper (22-55%): product hero centered
- 55-72%: coupon highlight box centered, yellow with dashed border
- 72-85%: subcopy in navy
- 85-95%: full-width black CTA

Everything else (style, palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar of creatine with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"warm"` | `"warm"` / `"premium"` / `"playful"` |
| `URGENCY_LABEL` | sim | `"ÚLTIMA CHANCE"` | `"VOLTA ASSIM"` / `"PRA VOCÊ"` |
| `HEADLINE` | sim | — | `"VOCÊ ESQUECEU ALGO"` |
| `COUPON_CODE` | sim | — | `"VOLTA10"` |
| `DISCOUNT_TEXT` | sim | — | `"10% OFF EXTRA"` |
| `SUB_COPY` | sim | — | `"Guardamos seu carrinho por mais 24h"` |
| `EXCLUSIVITY_NOTE` | sim | — | `"Cupom exclusivo pra quem já visitou"` |
| `TONE` | sim | `"warm-reminder"` | `"warm-reminder"` / `"urgent"` / `"empathetic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"VOLTAR AO CARRINHO"` | `"USAR CUPOM AGORA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (lembrete gentil):**
```
Você deu uma olhada na creatina. Quase fechou.

A gente guardou por mais 24h — e de bônus, cupom VOLTA10 pra 10% OFF extra.

Volta lá e termina. Dura 30 segundos.
```

**Primary Text — Variação B (urgência):**
```
Seu carrinho expira em 24h.

Usa VOLTA10 e leva 10% extra. Só pra quem abandonou.

Depois disso, o cupom some.
```

**Primary Text — Variação C (direto):**
```
Carrinho aberto + cupom VOLTA10 = 10% extra.

24h pra decidir.
```

**Título do anúncio (headline):**
- A: `Seu carrinho te espera`
- B: `Cupom VOLTA10 = 10% extra`
- C: `Volta em 24h ou some`

## Variações A/B do Formato

1. **V1 — Postcard Escuro:** fundo navy #0F172A + cupom em amarelo-flash. Premium feel, reduz percepção "desesperado por venda".
2. **V2 — Sem Cupom:** remove cupom, mostra apenas lembrete + produto + CTA. Usado para marcas premium que não querem descontar.
3. **V3 — Mensagem Manuscrita:** headline renderizado em fonte manuscrita casual (Caveat ou similar) simulando bilhete. Aumenta afeto e personalização.

## Compliance (BR)

- **CDC + Art. 37:** o cupom mostrado DEVE funcionar na landing. Criativo anunciando cupom inválido é enganoso.
- **Meta Ads:** retargeting com mensagem agressiva demais ("você ABANDONOU") pode ser reprovado. Manter tom gentil/lembrete.
- **Produto saúde (Douravita):** o retorno ao carrinho não pode culpabilizar saúde do usuário ("se você esqueceu a creatina, sua saúde piora"). Manter tom comercial.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F531-{produto-slug}-retarget-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicionar em overlay via Figma/Canva:
- Seta/ícone CTA
- QR code pro checkout
- Logo Douravita miniatura
- Disclaimer "Válido 24h a partir do envio"
- URL / short link
- Selos ANVISA/ABNT

## Erros Comuns

1. **Cupom sem diferencial:** se o cupom VOLTA10 é o mesmo que já roda pra audiência fria, o retargeting perde poder. Usar cupom exclusivo.
2. **Tom culpabilizador:** "Por que você abandonou?" soa mal. Preferir "Guardamos pra você" ou "Volta quando quiser".
3. **Produto diferente do visitado:** se o criativo mostra produto diferente do que o usuário viu, perde o gancho de recuperação. Usar feed dinâmico com mesmo SKU.
