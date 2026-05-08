---
id: F183
template_version: 2.0
name: In-App Purchase / Premium Feature
category: Mobile Apps & Games
subcategory: Monetization & Upsell
industry: tech
ad_type: static
angles:
- upgrade
- unlock
- premium-value
- pro-tier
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
- upsell-free-user
- iap-conversion
- pro-tier-push
- retargeting-free
avoid_for:
- cold-audience-first-touch
- brand-awareness
- premium-luxo
event_tags:
- pro-launch
- iap-promo
- upgrade-push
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
    recommended: true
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
    recommended: true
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — IAP promo viola editorial
  - id: taboola_feed_square
    reason: Native — CTA de compra é reprovado
  - id: taboola_midarticle
    reason: Native — upgrade push é ad-like
  - id: yt_masthead
    reason: Formato 16:9 — IAP card vertical não adapta
  - id: gdn_leaderboard
    reason: 728x90 — features + preço não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — espaço insuficiente
  - id: fb_right_column
    reason: Low-res — detalhes perdem
template_color_defaults:
  BG_PRIMARY: '#0F172A'
  BG_SECONDARY: '#1E293B'
  ACCENT: '#D4AF37'
  TEXT_PRIMARY: '#D4AF37'
  CTA_TEXT: '#FFFFFF'
---

# In-App Purchase / Premium Feature

Anúncio estático de upgrade de tier — free → pro, basic → premium, assinatura standard → vitalícia. Mostra o "crown" ou lock dourado, lista 3-5 benefícios do tier premium, destaca preço do IAP. Usar para reengajar usuário free ativo ou converter trial para pago.

## Psicologia

- **Aversão à perda por exclusão:** ver features "bloqueadas" com lock/crown ativa desejo de "não ficar de fora".
- **Elevação percebida por atributos premium:** gold foil, crown icon, "PRO" label sinalizam status — útil para tier-up emocional além do funcional.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradient premium escuro (#0F172A → #1E293B) OU gold foil gradient (#D4AF37 → #F5E6A1)
- Crown/lock icon: gold (#D4AF37) com specular soft
- Headline: branco (#FFFFFF)
- Feature checklist: ✓ verde ou ✓ dourado
- Preço CTA: preto sólido em pill branca ou gold pill

**Tipografia:**
- Headline "PREMIUM" / "PRO": Inter Black 64pt com letter-spacing +2%
- Feature rows: Inter Medium 22pt
- Price: Inter Bold 48pt
- CTA: Inter Semibold caixa alta 20pt
- "desbloqueie agora": Inter Regular 16pt

**Iluminação do crown/lock:** metallic gold, specular highlight top-left a 30°, subtle depth shadow. Drop shadow sob o ícone: ângulo 90°, blur 24px, gold glow 20% opacity.

**Fundo:** gradient escuro com sutil mesh de partículas douradas (10% opacity) OU solid premium navy. 3% grain.

**Tratamento de feature list:** cada row com ✓ dourado + texto branco + (se aplicável) mini-label "SÓ NO PRO" em vermelho minúsculo caixa alta.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Topo (0-18%): Crown icon dourado grande + label "PREMIUM" em tipografia grande
2. 18-28%: Headline ("Desbloqueie tudo")
3. 28-68%: Lista de 4-5 features com ✓ dourado
4. 68-80%: Preço destacado em pill dourada ("R$ 19,90/mês")
5. 80-92%: CTA "ASSINAR PREMIUM"
6. 92-100%: Risk reversal ("cancele em 1 toque")

**9:16 (vertical — ig_stories, fb_stories) — RECOMMENDED:**
- Safe zones: evitar top 250px e bottom 250px
- 15-25%: Crown icon + "PREMIUM"
- 25-35%: Headline
- 35-75%: Lista de 4-5 features empilhada
- 75-85%: Pill de preço
- 85-93%: CTA pill
- 93-100%: Risk reversal

**16:9:** NÃO SUPORTADO. Lista vertical + crown é hero portrait. Usar formato horizontal de "feature comparison table" para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an In-App Purchase / Premium Feature ad in {ASPECT_RATIO} aspect ratio for {APP_NAME} Pro/Premium tier.

COMPOSITION (premium upgrade layout):
- Background: dark navy gradient from {BG_PRIMARY} to {BG_SECONDARY}, subtle gold particle mesh at 10% opacity, 3% film grain, no banding
- Top (5-20%): large metallic gold crown icon ({ACCENT}) centered, 180px, with specular highlight from top-left at 30 degrees, gold soft glow behind (24px blur, 20% opacity)
- 20-30%: label "{TIER_LABEL}" in Inter Black 64pt with +2% letter-spacing, {ACCENT} color
- 30-36%: headline "{HEADLINE}" in Inter Bold 32pt, white, centered
- 38-70%: vertical list of 4 feature rows, each row:
  - Gold checkmark icon on left
  - Feature text "{FEATURE_N}" in Inter Medium 22pt, white
  - 24px vertical spacing between rows, subtle 1px gold divider at 20% opacity
- 72-82%: price pill centered with {TEXT_PRIMARY} fill, black Inter Bold 40pt text "{PRICE_DISPLAY}", 16px padding
- 84-92%: solid white pill CTA "{CTA_TEXT}" centered, black bold uppercase text
- 93-100%: small risk reversal "{RISK_REVERSAL}" in white 70% opacity centered

STYLE:
- Premium app upgrade aesthetic, think Spotify Premium or Apple One cards
- Gold accents signal status, dark navy premium base
- Vector-clean icons, no 3D crown models
- All text with correct spelling mandatory
- Mobile-first legibility
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Crown icon + PREMIUM label
2. Feature list
3. Price pill
4. CTA button
5. Risk reversal

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-25%: Crown icon + tier label centered
- 25-35%: Headline
- 35-75%: Feature list stacked, 5 rows with gold checkmarks
- 75-85%: Gold price pill centered
- 85-93%: White pill CTA full-width
- 93-100%: Risk reversal micro-copy

Keep palette, typography, gold accents identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"app"` (app / saas / mobile-game) |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"luxury"` / `"modern"` |
| `TIER_LABEL` | sim | — | `"CLUBE PRO"` / `"PREMIUM"` |
| `HEADLINE` | sim | — | `"Desbloqueie tudo que o Clube entrega"` |
| `FEATURE_1` | sim | — | `"Entrega expressa em 24h"` |
| `FEATURE_2` | sim | — | `"Segunda opinião nutricional"` |
| `FEATURE_3` | sim | — | `"Pausar sem perder preço"` |
| `FEATURE_4` | sim | — | `"Early-access a novos produtos"` |
| `PRICE_DISPLAY` | sim | — | `"R$ 19,90/mês"` |
| `CTA_TEXT` | sim | `"VIRAR PRO"` | `"ASSINAR PREMIUM"` |
| `RISK_REVERSAL` | não | `"Cancele em 1 toque, sem multa"` | `"7 dias grátis"` |
| `TONE` | sim | `"elevated"` | `"elevated"` / `"exclusive"` / `"confident"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BG_OVERRIDE` | não | — | `"#D4AF37"` (gold full) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (upgrade direto):**
```
Virou Clube Pro e liberou 4 coisas que assinante básico não tem:

✓ Entrega em 24h
✓ Nutricionista todo mês
✓ Pausa sem perder preço travado
✓ Produto novo antes de todo mundo

R$ 19,90/mês. Cancela quando quiser.
```

**Primary Text — Variação B (proposta de valor):**
```
A assinatura básica resolve a logística. O Pro resolve o resto.

Se você usa creatina todo dia e quer que ela funcione ainda melhor — com orientação de nutricionista e acesso a lançamento em 1ª mão — o Pro é pra você.

R$ 19,90/mês, 7 dias pra testar.
```

**Primary Text — Variação C (sem pressão):**
```
A gente não força ninguém a mudar de plano. Mas se você pediu pra ter contato com nutri, pausar sem stress e receber rápido — o Pro existe exatamente por isso.

R$ 19,90/mês. Link pra ativar.
```

**Título do anúncio (headline):**
- A: `Clube Pro — R$ 19,90/mês`
- B: `Tudo que o Clube entrega`
- C: `Upgrade pra Pro`

## Variações A/B do Formato

1. **V1 — Gold Full:** fundo gold-foil completo, texto preto. Estética "luxury tier" para audiência premium/maduro.
2. **V2 — Lock Unlocked:** trocar crown por cadeado abrindo. Foca em "desbloqueio", bom para features de privacidade/dados.
3. **V3 — Comparison Pro vs Free:** adicionar mini tabelinha embaixo mostrando free (3 ✓) vs Pro (8 ✓). Mais honesto sobre o que é premium vs gratuito.

## Compliance (BR)

- **CDC Art. 37:** preço anunciado deve ser o preço total sem trial (ou trial claramente marcado). "R$ 19,90/mês" sem asterisco de período de cobrança pode ser enganoso.
- **Meta Ads:** cobranças recorrentes exigem "cancele quando quiser" no copy ou no visual. Omissão pode reprovar.
- **Saúde (Douravita):** features "consulta nutricional" devem estar bem descritas (é real ou é chat?). Não confundir com consulta médica formal.

## Export Specs

- Formato: PNG (texto crisp) preferível; JPG 90% aceitável (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F183-{app-slug}-{tier-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Crown icon real em render premium se necessário
- Logo da marca em alta-fidelidade
- QR code pra deep-link do upgrade
- Termos legais ("*R$ 19,90 cobrados mensalmente, cancele quando quiser")
- URL / short link
- Selos LGPD, badges de pagamento

## Erros Comuns

1. **Features vagas:** "Benefícios exclusivos" não ativa desejo. Cada feature precisa ser concreta e verificável.
2. **Crown/Gold exagerado:** excesso de dourado vira cafona. Usar gold como acento — base navy mantém sobriedade.
3. **Preço escondido:** esconder o preço pra fazer clicar queima confiança. Mostrar preço visível é mais honesto e converte melhor no BOFU.
