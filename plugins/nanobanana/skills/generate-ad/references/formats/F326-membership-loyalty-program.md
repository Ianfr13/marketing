---
id: F326
template_version: 2.0
name: Membership / Loyalty Program
category: E-Commerce & DTC
subcategory: Retention & Community
industry: multi
ad_type: static
angles:
- pertencimento
- exclusividade
- beneficio-recorrente
- retention
funnel_stages:
- mofu
- bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- retention
- ltv
- recompra
- community-building
- cross-sell
avoid_for:
- cold-audience-sem-compra
- impulse-one-off
event_tags:
- lancamento-club
- aniversario-marca
- recompra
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
  - id: taboola_feed_square
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — cartão premium + call-out promocional viola tom editorial
  - id: taboola_midarticle
    reason: Native — visual de membership destoa de conteúdo
  - id: yt_masthead
    reason: 16:9 não acomoda cartão + lista de benefícios como hero
  - id: gdn_leaderboard
    reason: 728x90 — cartão não reduz com legibilidade
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para benefícios
  - id: gdn_large_mobile
    reason: 320x100 — mesma limitação
  - id: fb_right_column
    reason: Low-res desktop — textura premium do cartão perde impacto
template_color_defaults:
  BG_PRIMARY: '#0F172A'
  BG_SECONDARY: '#1E293B'
  ACCENT: '#E5E7EB'
  ACCENT_2: '#C9A227'
  CTA_BG: '#C9A227'
  TEXT_MUTED: '#9CA3AF'
  CTA_TEXT: '#FFFFFF'
---

# Membership / Loyalty Program

Anúncio estático centrado em um "cartão de membro" virtual que representa benefícios exclusivos, recorrentes ou tier-based. Usa gatilhos de pertencimento + economia recorrente para converter comprador único em recorrente. Ideal para DTC, clubes de assinatura e programas de fidelidade.

## Psicologia

- **Pertencimento + exclusividade:** a identidade "eu sou membro" ativa o viés de consistência — quem entra no clube compra de novo para reforçar identidade de grupo.
- **Reciprocidade recorrente:** o cliente recebe um benefício claro (desconto, frete grátis, brinde) — o retorno esperado da marca está tangível no cartão.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente dark premium (#0F172A → #1E293B) ou bege luxo (#F5F1E8 → #E8DFC9)
- Cartão: metalizado — dourado (#C9A227) com traço #8A6F17, ou preto liso com foil (#1F2937 + #E5E7EB)
- Texto no cartão: branco #FFFFFF ou dourado
- Texto de benefícios: branco ou #E5E7EB
- CTA: dourado (#C9A227) ou amarelo premium (#FBBF24)
- Acento: vermelho discreto (#DC2626) apenas para destaque numérico

**Tipografia:**
- Nome do programa no cartão: Playfair Display Bold (serif transmite clube)
- Nome do membro: Inter Medium
- Benefícios: Montserrat SemiBold
- Número / valor: Anton ou Impact para destaque

**Iluminação:** cartão com especular highlight na borda superior-esquerda (simula reflexo de luz sobre foil). Gradient subtle no próprio cartão para transmitir metal. Rotação 8-12° eixo Y — dinâmica, não plana.

**Shadow do cartão:** ângulo 135°, blur 25px, preto 40% opacidade — efeito de elevação, cartão "flutua" sobre fundo.

**Fundo:** textura sutil de grão (3%) + bokeh desfocado em tons do cartão.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal):**
1. Top: nome do programa (ex: "DOURAVITA CLUB") em caps + tagline em script
2. Centro-esquerda: cartão hero (60% largura) rotacionado 10° com nome do membro, número, tier
3. Centro-direita: lista de 3-4 benefícios com ícones minimalistas ("10% em toda compra", "Frete grátis sempre", "Acesso antecipado lançamentos", "Brinde mensal")
4. Bottom: CTA dourado + microcopy "Sem mensalidade. Cancele quando quiser."

**9:16 (vertical):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-25%): Nome do programa + tagline centralizado
- 25-55%: Cartão hero centralizado (75% largura), rotacionado 8° eixo Y
- 55-80%: Lista de 4 benefícios empilhados verticalmente, ícones à esquerda
- 80-90%: CTA full-width dourado
- 90-98%: Microcopy

**16:9:** NÃO SUPORTADO. Cartão + lista vertical de benefícios não traduz em wide. Usar F326H ou migrar para layout banner.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Membership Loyalty Program ad in {ASPECT_RATIO} aspect ratio for {PROGRAM_NAME}.

COMPOSITION (horizontal premium layout):
- Background: deep premium gradient from {BG_PRIMARY} to charcoal {BG_SECONDARY} with 3% grain and soft golden bokeh lights in upper corners
- Top area (10% height): program name "{PROGRAM_NAME}" in Playfair Display Bold white uppercase with letter-spacing, and tagline "{PROGRAM_TAGLINE}" in Inter Regular below in {ACCENT} 60% opacity
- Center-left (60% width): hero membership card — rectangular credit-card-sized, metallic {ACCENT_2} surface with darker edge traced, embossed program logo top-left, engraved member name "{MEMBER_NAME}" bottom-left in Inter Medium, card number "{CARD_NUMBER}" below in Roboto Mono, tier label "{TIER_NAME}" top-right in small caps, specular highlight on top-left edge simulating metallic reflection, card rotated 10 degrees on Y-axis for dynamism, drop shadow at 135 degrees 25px blur 40% opacity
- Center-right: vertical list of 4 benefit rows each with minimal line icon and text: "{BENEFIT_1}", "{BENEFIT_2}", "{BENEFIT_3}", "{BENEFIT_4}", icons white, text Montserrat SemiBold white
- Bottom center: rectangular CTA button in {CTA_BG} with dark navy bold text "{CTA_TEXT}"
- Below CTA: microcopy "{LEGAL_MICROCOPY}" in 9pt {TEXT_MUTED}

STYLE:
- Premium exclusive commercial design, club atmosphere, quiet luxury
- Solid flat text colors, only the card has photographic metallic rendering with specular highlight
- Correct spelling mandatory, member name and card number crisp and legible
- Scroll-stopping via the gold-on-navy contrast and the card rotation
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Membership card hero
2. Program name
3. Four benefits list
4. CTA
5. Legal microcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Program name + tagline centered
- Middle-upper (25-55%): Hero card centered, 75% canvas width, rotated 8 degrees Y-axis
- Middle-lower (55-80%): Four benefits stacked vertically with icons aligned left
- Lower (80-90%): CTA button full-width gold
- Bottom (90-98%): Legal microcopy

Everything else (palette, metallic rendering, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PROGRAM_NAME` | sim | — | `"DOURAVITA CLUB"` |
| `PROGRAM_TAGLINE` | sim | — | `"Benefícios que viram hábito"` |
| `MEMBER_NAME` | sim | `"SEU NOME AQUI"` | `"Ian Francio"` |
| `CARD_NUMBER` | sim | — | `"0042 • Fundador"` |
| `TIER_NAME` | sim | — | `"GOLD"` / `"PLATINUM"` / `"FUNDADOR"` |
| `BENEFIT_1` | sim | — | `"10% em toda compra, sempre"` |
| `BENEFIT_2` | sim | — | `"Frete grátis ilimitado"` |
| `BENEFIT_3` | sim | — | `"Acesso antecipado a lançamentos"` |
| `BENEFIT_4` | sim | — | `"Brinde mensal surpresa"` |
| `PRODUCT_CATEGORY` | sim | — | `"loyalty-program"` |
| `PRODUCT_STYLE` | sim | `"premium-dark"` | `"premium-dark"` / `"warm-beige"` / `"minimal"` |
| `CTA_TEXT` | não | `"QUERO SER MEMBRO"` | `"ENTRAR NO CLUBE"` |
| `LEGAL_MICROCOPY` | sim | — | `"Sem mensalidade. Cancele quando quiser."` |
| `TONE` | sim | `"exclusive-warm"` | `"exclusive-warm"` / `"clubby"` / `"executive"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (benefício recorrente):**
```
O Douravita Club é para quem já sabe que a gente faz parte da rotina.

15% OFF em toda compra. Para sempre.
Frete grátis ilimitado.
Lançamentos 7 dias antes de virarem público.
Brinde mensal surpresa.

Sem mensalidade. Cancele quando quiser. Você só perde deixando passar.
```

**Primary Text — Variação B (pertencimento):**
```
Algumas marcas fazem cartão fidelidade. Nós fizemos um clube.

Os primeiros 500 que entrarem são FUNDADORES — benefício vitalício. 15% pra sempre + tudo que vier depois.

Depois dos 500, tier Gold (10%). Ainda bom, mas não é a mesma coisa.
```

**Primary Text — Variação C (direta):**
```
Douravita Club.
15% sempre. Frete grátis. Brinde mensal.
Zero mensalidade.

Clica e entra.
```

**Título do anúncio (headline):**
- A: `Clube Douravita — 15% pra sempre`
- B: `Últimos lugares de Fundador`
- C: `Virar membro Douravita`

## Variações A/B do Formato

1. **V1 — Tier Ladder:** mostra 3 cartões em perspectiva (Bronze, Gold, Platinum) com benefícios crescentes. Ideal para programas tier-based ou upsell.
2. **V2 — Warm Beige:** substitui gradiente dark por bege #F5F1E8 + cartão branco off com foil dourado. Percebido como "premium acolhedor", bom para nichos feminino/beauty.
3. **V3 — Live Counter:** "Faltam 23 vagas para Fundador" substituindo tagline. Gatilho de escassez explícita. Aumenta CTR significativamente.

## Compliance (BR)

- **CDC Art. 30:** benefícios anunciados (15% sempre) viram obrigação contratual — não retirar depois sem aviso prévio de 30 dias.
- **Meta Ads:** programa com taxa oculta pode ser reprovado — se há mensalidade, declarar na imagem.
- **Privacidade (LGPD):** ao captar para o clube, a finalidade precisa estar no opt-in — não usar lista do clube para email marketing fora do escopo declarado.

## Export Specs

- Formato: PNG (foil e specular exigem sem compressão) ou JPG 95%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F326-{programa-slug}-{tier}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo oficial do programa em alta (modelo não renderiza logo consistente)
- Ícones dos 4 benefícios vetorizados
- Seta/ícone do CTA
- QR code de inscrição
- Legal full em rodapé
- Contador dinâmico (se vagas limitadas)

## Erros Comuns

1. **Benefícios vagos:** "descontos especiais" não converte — precisa ser quantificado (15%, R$ X, frete grátis explícito). Quanto mais concreto, maior CTR.
2. **Cartão parecendo cartão de crédito real:** design clone de Itaú/Nubank confunde e pode gerar report. Afastar o suficiente para ler como "card de membro" e não "cartão bancário".
3. **Sem escassez/urgência no programa:** sem gatilho de "agora vs depois", a decisão adia. Usar vaga limitada ("500 fundadores"), bônus por entrada antecipada, ou tier exclusivo com janela.
