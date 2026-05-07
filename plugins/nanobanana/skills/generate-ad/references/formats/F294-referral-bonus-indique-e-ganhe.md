---
id: F294
template_version: 2.0
name: Referral Bonus / Indique e Ganhe
category: Fintech, Crypto & Invest
subcategory: Growth Loop & Referral
industry: finance
ad_type: static
angles: [indicacao, growth-loop, bonus-duplo, social-proof]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, reativacao-base, growth-viral, lead-gen]
avoid_for: [premium-luxo, b2b-enterprise, cold-audience]
event_tags: []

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
    - { id: taboola_feed_thumbnail, reason: "Native — bonus/reward não se encaixa em editorial" }
    - { id: taboola_feed_square,    reason: "Native — CTA transacional viola diretrizes" }
    - { id: taboola_midarticle,     reason: "Native — formato parece promocional, não content" }
    - { id: yt_masthead,            reason: "16:9 — hierarquia de bonus quebra em wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — estreito para dois valores + CTA" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para mecânica dupla" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res — valores de bônus perdem leitura" }
---

# Referral Bonus / Indique e Ganhe

Anúncio estático que comunica a mecânica de indicação com bônus duplo: quem indica ganha X, quem é indicado ganha Y. Usar para growth loops em fintechs, apps de investimento e contas digitais onde o CAC é amortizado pela rede do próprio cliente.

## Psicologia

- **Reciprocidade + Ganho Duplo:** o cérebro processa "nós dois ganhamos" como menos exploratório que desconto unilateral — reduz atrito social de compartilhar.
- **Prova Social Embutida:** o ato de indicar pressupõe aprovação prévia do produto — transfere autoridade do indicador para o indicado sem custo de mídia.

## Visual DNA

**Paleta (uso exato):**
- Fundo: roxo profundo (#1A1A2E) ou gradiente navy→violet (#0F172A → #4C1D95)
- Destaque/CTA: verde sinal (#10B981) ou magenta energético (#E94560)
- Valores do bônus: branco puro (#FFFFFF) em caixa alta
- Texto secundário: cinza claro (#D1D5DB)
- Acento: dourado (#FBBF24) para o valor total somado

**Tipografia:**
- Valores numéricos: sans-serif display tabular (Montserrat Black, Space Grotesk Bold)
- Headline: Montserrat Bold caixa alta
- Body: Inter Regular
- CTA: Inter SemiBold caixa alta

**Iluminação do produto:** soft ambient — este formato é UI-first, sem produto físico dominante. Se houver ícone de app/cartão, iluminação frontal difusa, sombra sob o objeto a 60° com blur 30px opacidade 25%.

**Fundo:** roxo/navy com partículas geométricas sutis (círculos concêntricos, pontos em grid 8px) com 4% opacidade. Evitar banding via noise 3%.

**Saturação:** média-alta no destaque verde/magenta; fundo mantém saturação baixa para criar profundidade.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top-center: headline "INDIQUE E GANHE" em branco, 1-2 linhas
2. Meio-esquerdo: bloco "VOCÊ GANHA R$X" com ícone de usuário
3. Meio-direito: bloco "SEU AMIGO GANHA R$Y" com ícone de dois usuários
4. Conector visual entre os blocos (seta horizontal ou sinal "+")
5. Somatório dourado abaixo: "TOTAL R$Z PRA VOCÊS"
6. CTA retangular verde/magenta na base "CONVIDAR AGORA"
7. Selo de prazo top-right se houver (ex.: "ATÉ 30/04")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: topo 250px e base 250px livres
- Top 15%: Headline "INDIQUE E GANHE"
- 20-45%: Bloco "VOCÊ GANHA R$X" grande, centralizado
- 45-70%: Bloco "SEU AMIGO GANHA R$Y" centralizado, com conector vertical "+"
- 70-82%: Total dourado
- 82-92%: CTA
- 92-100%: Selo de prazo (fora da safe zone)

**16:9:** NÃO SUPORTADO. Os dois blocos simétricos de bônus perdem hierarquia em wide. Redirecionar para F125 (banner horizontal promocional).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a fintech referral bonus static ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: deep purple gradient from #0F172A to #4C1D95, with subtle 4% concentric circle pattern overlay and 3% film grain, no banding
- Top-center (10-22% height): headline "{HEADLINE}" in white bold uppercase Montserrat Black, max 2 lines, solid flat white
- Middle-left (30-65% width area): rectangular card with rounded 16px corners, semi-transparent white fill #FFFFFF at 10% opacity, containing icon of single user silhouette in white on top, label "VOCÊ GANHA" in uppercase, and massive value "{CURRENCY_SYMBOL}{REFERRER_BONUS}" in white Space Grotesk Bold
- Middle-right: mirrored card with two-user silhouette icon, label "SEU AMIGO GANHA", and value "{CURRENCY_SYMBOL}{REFEREE_BONUS}"
- Between the two cards: large plus sign "+" in gold #FBBF24, bold, acting as visual connector
- Below both cards: gold #FBBF24 strip with black text "TOTAL {CURRENCY_SYMBOL}{TOTAL_BONUS} PARA VOCÊS"
- Bottom center: green {CTA_COLOR} rectangular CTA button with rounded corners and white bold text "{CTA_TEXT}", clean typography only
- Top-right corner: thin pill badge with text "{DEADLINE_TAG}" in white on dark

STYLE:
- Modern fintech aesthetic, clean geometric, Nubank/Revolut inspired
- All UI text uses solid flat colors with correct spelling mandatory
- Icons are flat line-art style, 2px stroke, rounded corners
- No photographic elements required, fully illustrated UI composition
- Scroll-stopping at mobile thumbnail size
- High contrast between gold accent and dark purple background
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Two bonus value cards
3. Gold total strip
4. CTA
5. Deadline tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-22%): Headline centered, white bold uppercase
- Upper-middle (22-47%): "VOCÊ GANHA {CURRENCY_SYMBOL}{REFERRER_BONUS}" card, full-width centered
- Middle (47-52%): Large gold plus sign "+"
- Lower-middle (52-75%): "SEU AMIGO GANHA {CURRENCY_SYMBOL}{REFEREE_BONUS}" card, full-width centered
- 75-85%: Gold total strip
- 85-92%: CTA button full-width
- Bottom strip: deadline tag

Everything else (palette, typography, icons) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita Club"` |
| `PRODUCT_CATEGORY` | sim | — | `"fintech-rewards"` |
| `PRODUCT_STYLE` | sim | `"modern-fintech"` | `"modern-fintech"` / `"playful"` / `"premium"` |
| `HEADLINE` | sim | — | `"INDIQUE UM AMIGO\nE GANHE JUNTO"` |
| `REFERRER_BONUS` | sim | — | `"50"` |
| `REFEREE_BONUS` | sim | — | `"50"` |
| `TOTAL_BONUS` | sim | — | `"100"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `CTA_TEXT` | sim | `"CONVIDAR AGORA"` | `"COPIAR MEU LINK"` |
| `CTA_COLOR` | não | `"#10B981"` | `"#10B981"` / `"#E94560"` |
| `DEADLINE_TAG` | não | `"VÁLIDO ATÉ 30/04"` | `"SÓ ESTE MÊS"` |
| `TONE` | sim | `"friendly-direct"` | `"friendly-direct"` / `"energetic"` / `"premium-discreet"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (ganho mútuo):**
```
Indicou, ganhou. O amigo também.

Chame alguém pro Douravita Club e cada um de vocês leva R$ 50 de crédito. Sem letra miúda, sem mínimo de compra: o crédito cai quando o convite for aceito.

Válido até 30/04. Seu link está na área do cliente.
```

**Primary Text — Variação B (escassez social):**
```
Seu melhor amigo já virou cliente Douravita?

Enquanto ele não recebe seu convite, vocês estão deixando R$ 100 na mesa (R$ 50 pra cada).

Copia o link, cola no WhatsApp, pronto.
```

**Primary Text — Variação C (direta/playful):**
```
R$ 50 pra você. R$ 50 pro seu amigo. Só por indicar.

Leva menos de 30 segundos. Link no perfil.
```

**Título do anúncio (headline):**
- A: `R$ 50 pra cada por indicar`
- B: `Indique e ganhe — juntos`
- C: `R$ 100 em créditos por convite`

## Variações A/B do Formato

1. **V1 — Fundo claro:** inverter para fundo branco (#FFFFFF) com cards roxos (#4C1D95) sobre papel. Percepção mais corporativa/confiável — testar em fintechs mais sóbrias.
2. **V2 — Só um valor:** remover o bloco "seu amigo ganha" e apostar só em "VOCÊ GANHA R$X por cada indicação". Mais direto, menor CTR mas CPA pode melhorar em audiência fria.
3. **V3 — Com rosto humano:** adicionar foto de dois amigos trocando sorriso, sobreposta ao card central. Humaniza a mecânica — funciona melhor para marcas de lifestyle que para fintechs puras.

## Compliance (BR)

- **CDC + Art. 31:** o bônus divulgado deve ser efetivamente creditado ao indicador e ao indicado; condições (tempo mínimo de conta, compra mínima) precisam estar visíveis no material ou no link.
- **Meta Ads:** fintechs precisam declarar natureza do serviço; "ganhe dinheiro" sem contexto pode ser classificado como financial products e exigir verificação de anunciante.
- **BACEN/CVM:** se o bônus é em reais credenciado em conta, não em criptoativo, segue regra de publicidade de instituição autorizada — incluir razão social no link.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F294-{marca-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Não incluir no prompt — aplicar em overlay via Figma/Canva:
- Seta/ícone do CTA (modelo gera torto)
- QR code do convite
- Logo da marca em rodapé
- Termos legais ("*consulte regras no app")
- URL/short link
- Selos regulatórios (BACEN, FDIC equivalente)

## Erros Comuns

1. **Valores desequilibrados:** bônus do indicador muito maior que do indicado quebra reciprocidade — manter paridade ou justificar visualmente.
2. **Mecânica confusa:** se o usuário precisa ler mais de 6 palavras pra entender a regra, a oferta não existe no feed. Simplifique.
3. **CTA genérico ("Saiba mais"):** formato é BOFU/MOFU, CTA precisa ser ação ("Copiar Link", "Convidar Agora", "Gerar Meu Link").
