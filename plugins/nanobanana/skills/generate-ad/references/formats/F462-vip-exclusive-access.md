---
id: F462
template_version: 2.0
name: VIP / Exclusive Access
category: E-Commerce & DTC
subcategory: Retargeting & Remarketing
industry: multi
ad_type: static
angles:
- exclusividade
- status
- recompensa-lealdade
- acesso-antecipado
funnel_stages:
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: false
generation_steps: 1
best_for:
- fidelizacao
- reativacao-premium
- pre-lancamento
- clientes-recorrentes
avoid_for:
- cold-audience
- liquidacao-massa
- funil-aquisicao
event_tags:
- pre-launch
- black-card
- early-access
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — estética premium-exclusiva destoa do feed editorial
  - id: taboola_midarticle
    reason: Native — selo VIP é lido como spam
  - id: yt_masthead
    reason: 16:9 — composição é vertical-first por causa do cartão
  - id: gdn_leaderboard
    reason: 728x90 — sem altura para cartão VIP
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res — detalhes metalizados do cartão se perdem
template_color_defaults:
  BG_PRIMARY: '#0A0A0A'
  BG_SECONDARY: '#1F1F1F'
  TEXT_PRIMARY: '#F5F5F5'
  TEXT_MUTED: '#9CA3AF'
  CTA_BG: '#D4AF37'
  CTA_TEXT: '#FFFFFF'
---

# VIP / Exclusive Access

Anúncio estático premium que concede acesso antecipado ou exclusivo a um grupo seleto de clientes — pré-lançamento, coleção limitada, clube fechado. Estética cartão preto com foil dourado, tipografia serifada moderna, pouquíssimo texto. Usar em listas de clientes recorrentes e top 10% de LTV.

## Psicologia

- **Status signaling:** ser "um dos poucos" ativa dopamina pré-consumo; o usuário compra o pertencimento antes do produto.
- **Escassez social (não numérica):** "apenas membros VIP" sugere seleção curada; poderoso em audiência warm que já confia na marca.

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto carvão profundo (#0A0A0A) com sutil gradiente radial mais claro no centro (#1F1F1F)
- Destaques: dourado metalizado (#D4AF37) com leve specular
- Texto principal: branco off (#F5F5F5)
- Texto secundário: cinza platina (#9CA3AF)
- Selo: dourado sobre preto, borda fina

**Tipografia:**
- Headline curta ("VIP", "ACESSO EXCLUSIVO"): serifa display — Didot ou Bodoni 64pt, tracking amplo
- Subheadline: Inter Regular 20pt all-caps, tracking +200
- Nome/ID do cliente: monospace dourado (opcional)
- CTA: Montserrat Medium 20pt caixa alta, letra espaçada

**Iluminação do produto:** rim light dourado atrás do produto (hair-light 135°), fill frontal muito baixo para manter sombras dramáticas. Reflexo sutil no produto simulando ambiente escuro de boutique. Drop shadow profunda: ângulo 90°, blur 40px, preto 60%.

**Fundo:** preto com 2% grain fino, vinheta radial (centro 10% mais claro). Opcional: textura de couro ou veludo com 8% opacidade.

**Saturação:** zero nas cores neutras; dourado é o único ponto quente.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 15%: pequeno selo circular dourado "VIP MEMBER" ou monograma
2. 15-35%: headline dominante em serifa ("ACESSO ANTECIPADO" / "EXCLUSIVO")
3. 35-65%: produto hero ou cartão VIP ilustrado (cartão preto com foil), levemente inclinado
4. 65-80%: subheadline curta contextualizando o privilégio
5. 80-92%: CTA retangular fino com borda dourada (não preenchido)
6. 92-100%: detalhe fino "Por convite" ou data de acesso

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: selo dourado + headline em serifa centralizada
- 25-65%: cartão VIP ou produto hero dominante no centro
- 65-80%: subheadline
- 80-90%: CTA com borda dourada
- 90-100%: detalhe "Por convite"

**16:9:** NÃO SUPORTADO. Composição depende de verticalidade para o cartão ganhar presença. Usar F248 (Landing Page Reveal Banner) em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium VIP exclusive access ad in {ASPECT_RATIO} aspect ratio.

COMPOSITION (horizontal layout, luxury boutique aesthetic):
- Background: deep charcoal {BG_PRIMARY} with subtle radial gradient to {BG_SECONDARY} at center, very fine 2% film grain, subtle radial vignette darker at edges
- Top 15%: small circular gold foil emblem reading "{EMBLEM_TEXT}" with thin metallic border, subtle specular shimmer on the gold
- 15-35%: headline "{HEADLINE}" in large display serif (Didot / Bodoni style), {TEXT_PRIMARY}, wide letter tracking, elegant kerning, centered
- 35-65%: photorealistic hero of {PRODUCT_HERO_VISUAL} lit with dramatic rim light gold-tinted 135 degrees behind subject, low frontal fill, deep shadows, pristine specular highlights, subject slightly tilted for dynamism, rich drop shadow beneath at 90 degrees 60% opacity 40px blur
- 65-80%: subheadline "{SUBHEADLINE}" in Inter Regular uppercase wide tracking, platinum {TEXT_MUTED}
- 80-92%: rectangular CTA button with thin {CTA_BG} border, transparent fill, white text "{CTA_TEXT}" in Montserrat Medium uppercase
- Bottom 92-100%: tiny serif italic gold text "{FOOTER_NOTE}"

STYLE:
- Luxury boutique print-ad aesthetic, Cartier/Chanel/Rolex-level restraint
- Zero aggressive marketing language, no prices, no discounts
- Gold is the only warm accent, everything else monochrome
- Generous negative space, serif typography, dramatic chiaroscuro lighting
- Correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Headline serif
3. Gold emblem
4. CTA
5. Subheadline
6. Footer note

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): gold emblem + serif headline centered
- Middle (25-65%): hero product or VIP card dominant centered, dramatic rim lighting
- Lower-middle (65-80%): subheadline uppercase tracked
- Lower (80-90%): CTA with gold border
- Bottom (90-100%): footer note in small italic gold

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `HEADLINE` | sim | `"ACESSO EXCLUSIVO"` | `"ANTES DE TODOS"` / `"SÓ PARA MEMBROS"` |
| `SUBHEADLINE` | sim | — | `"A nova linha chega 72h antes para você"` |
| `EMBLEM_TEXT` | sim | `"VIP"` | `"VIP"` / `"MEMBRO"` / `"FOUNDING"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black supplement jar with gold foil label, premium bottle"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"luxury"` / `"premium"` |
| `CTA_TEXT` | sim | `"ACESSAR AGORA"` | `"RESGATAR CONVITE"` / `"ENTRAR" ` |
| `FOOTER_NOTE` | não | `"Por convite — não transferível"` | `"Acesso válido por 48h"` |
| `TONE` | sim | `"refined"` | `"refined"` / `"minimal-luxury"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_METAL_OVERRIDE` | não | `"#D4AF37"` (dourado) | `"#C0C0C0"` (prata) / `"#B76E79"` (rose gold) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (convite sóbrio):**
```
Você está entre os primeiros.

A nova linha Creatina Douravita Pro abre para clientes VIP 72h antes do lançamento público. Sem fila, sem estoque dividido, sem dependência de promoção.

O link é pessoal. Use uma vez.
```

**Primary Text — Variação B (status + contexto):**
```
Clientes que já compraram 3 vezes ou mais recebem isto antes.

Novo pote, novo processo de pureza (99,7%), mesmo compromisso. Acesso liberado até sexta 18h.
```

**Primary Text — Variação C (direta minimal):**
```
VIP. Antes de todos. Até sexta.
Creatina Douravita Pro — acesso antecipado.
```

**Título do anúncio (headline):**
- A: `Acesso antecipado liberado`
- B: `Antes de todos`
- C: `Só para membros`

## Variações A/B do Formato

1. **V1 — Cartão Preto em Destaque:** cartão VIP ilustrado dominando o centro (como Black Card da American Express), produto em segundo plano desfocado. Máxima sensação de pertencimento a clube.
2. **V2 — Envelope Lacrado:** ilustração de envelope com lacre dourado no centro, headline "SEU CONVITE CHEGOU". Abre para drill-down em landing page.
3. **V3 — Monograma Emboss:** sem produto visível, apenas monograma grande do cliente (iniciais) em emboss dourado sobre preto. Hiper-personalizado, alto impacto em audiência <500.

## Compliance (BR)

- **CDC Art. 31:** se oferta "VIP" implica preço ou vantagem diferenciada, precisa estar documentada em programa de fidelidade com regras públicas. Evitar "exclusivo" sem base real.
- **Meta Ads:** reprovação comum quando "VIP" sugere alegação de resultado ("você é especial" → personal attribute). Usar como status de programa, nunca como descritor pessoal.
- **Produto saúde (Douravita):** estética premium não pode se traduzir em alegação terapêutica. Manter headline focada em acesso/exclusividade, nunca em resultado clínico.

## Export Specs

- Formato: PNG (essencial — compressão JPG degrada o gradiente e o grain fino) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F462-vip-{colecao-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Ícone/seta no CTA (modelo pode exagerar na metalização)
- QR code dourado
- Logo da marca em miniatura (rodapé)
- Termos legais ("*acesso individual, não acumulativo")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Excesso de elementos:** formato luxury exige restraint. Se há 4+ blocos de texto, perdeu a estética. Cortar até sobrar apenas headline + produto + CTA.
2. **Dourado chapado:** gold sem specular ou grain vira "plástico Canva". Sempre aplicar leve variação de tom (#D4AF37 → #B8860B) e 3% grain para parecer foil real.
3. **CTA agressivo ("COMPRAR AGORA"):** quebra o tom. Usar "Acessar", "Resgatar convite", "Entrar" — verbos de clube, não de checkout.
