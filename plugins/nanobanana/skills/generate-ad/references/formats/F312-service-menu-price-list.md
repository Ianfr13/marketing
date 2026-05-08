---
id: F312
template_version: 2.0
name: Service Menu / Price List
category: Local Services
subcategory: Pricing & Menus
industry: multi
ad_type: static
angles:
- transparencia
- clareza
- comparacao
- decisao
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
- lead-gen
- conversao-direta
- local-reach
avoid_for:
- premium-luxo
- brand-awareness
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
    reason: Native — menu de preços parece retail, reprova
  - id: yt_masthead
    reason: Lista de serviços ilegível em 16:9
  - id: gdn_mobile_banner
    reason: 320x50 incompatível com lista
template_color_defaults:
  BG_PRIMARY: '#FEF9E7'
  BG_SECONDARY: '#7C1D1D'
  CTA_TEXT: '#FFFFFF'
---

# Service Menu / Price List

Anúncio estático que lista serviços + preços em formato de menu (estilo cardápio / lista). Transparência como vantagem competitiva — ideal para clínica, estética, pet shop, barbershop. BOFU alto.

## Psicologia

- **Transparência reduz fricção:** ver preço antes de ligar elimina a ansiedade do "quanto custa?" e acelera decisão.
- **Decoy effect:** 3 serviços com preços decrescentes fazem o serviço do meio parecer a melhor escolha.

## Visual DNA

**Paleta:** Fundo creme-papel (#FEF9E7) ou branco limpo com header da marca; destaque burgundy (#7C1D1D) ou verde-mata (#1F5F4A); texto charcoal (#1F2937); CTA preto sólido.

**Tipografia:** Headline serif elegante (Playfair Display, Cormorant) 36pt; Item Inter Medium 20pt; Preço Inter Bold; CTA Montserrat SemiBold 20pt.

**Iluminação:** flat-layout sem sombra fotográfica; leve textura de papel no fundo (4% opacity). Ícone ou foto pequena por serviço (opcional).

**Fundo:** creme ou branco; textura de papel kraft 5% opacity; border decorativa sutil.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal):**
1. Top: logo + nome do business + tagline curta
2. Headline central "{HEADLINE}" em serif
3. Lista vertical 3-5 itens: cada linha com nome do serviço à esquerda + pontilhado + preço à direita (estilo cardápio)
4. Destaque em 1 item (fundo colorido ou badge "mais pedido")
5. Rodapé: CTA + telefone/WhatsApp

**9:16 (vertical):**
- Top 15%: logo + headline
- 15-75%: lista de serviços (mais espaço, até 6 itens)
- 75-90%: CTA
- 90-100%: contato

**16:9:** NÃO SUPORTADO. Lista vertical quebra em wide; usar F316 (Service Area Map) ou 1-serviço hero para masthead.

## Prompt Template Nano Banana Pro

### Base (1:1 e 4:5)

```nano-banana-template
Create a service menu price list ad in {ASPECT_RATIO} aspect ratio for {BUSINESS_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with subtle kraft paper texture at 5% opacity, thin decorative border in burgundy {BG_SECONDARY} at edges
- Top 15%: small business logo placeholder centered + business name "{BUSINESS_NAME}" in serif + tagline "{TAGLINE}" in italic below
- Center 10%: headline "{HEADLINE}" in Playfair Display serif 36pt, burgundy color, centered
- Center 55%: vertical list of {SERVICE_COUNT} service items, each row with:
  - Service name left-aligned in Inter Medium 22pt
  - Dotted leader line connecting
  - Price "{CURRENCY_SYMBOL} {PRICE}" right-aligned in Inter Bold 22pt
  - Thin divider line between items
- Highlighted row: one item in burgundy background with white text and small "MAIS PEDIDO" label
- Bottom 20%: CTA button black with white bold text "{CTA_TEXT}" + phone/WhatsApp text "{CONTACT}"

STYLE:
- Elegant menu aesthetic, reminiscent of a printed restaurant menu or spa price list
- Clean legibility, proper alignment, typographic restraint
- All text solid flat, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Service list with prices
2. Business name
3. Headline
4. Highlighted item
5. CTA
6. Contact

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack:
- Top 15%: Logo + headline
- 15-75%: Service list vertical, can fit 6 items
- 75-90%: CTA full-width
- 90-100%: Contact line

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BUSINESS_NAME` | sim | — | `"Spa Douravita"` / `"Barbearia Norte"` |
| `PRODUCT_STYLE` | sim | `"elegant-menu"` | `"elegant-menu"` / `"clean-modern"` |
| `PRODUCT_CATEGORY` | sim | — | `"spa"` / `"clinic"` / `"barber"` |
| `TAGLINE` | não | — | `"Bem-estar desde 2015"` |
| `HEADLINE` | sim | — | `"Nossos Tratamentos"` |
| `SERVICE_COUNT` | sim | `"5"` | `"5"` |
| `SERVICE_LIST` | sim | — | lista de items com nome+preço |
| `HIGHLIGHTED_ITEM` | não | — | `"Terapia IV Longevidade"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` |
| `CTA_TEXT` | não | `"AGENDAR"` | `"RESERVAR HORÁRIO"` |
| `CONTACT` | sim | — | `"(11) 9 9999-9999 - WhatsApp"` |
| `TONE` | sim | `"elegant"` | `"elegant"` / `"casual"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (transparente):**
```
Todos os nossos tratamentos com preço aberto.

Sem "consulte valores na recepção". Sem surpresa no final.

Escolha o seu e agende pelo WhatsApp.
```

**Primary Text — Variação B (curadoria):**
```
Nosso mais pedido esse mês: Terapia IV Longevidade — R$ 680.

Hidratação, vitaminas lipossolúveis e antioxidantes em 45 minutos.

Agende antes que a agenda feche pra abril.
```

**Primary Text — Variação C (curta):**
```
Tratamentos de R$ 180 a R$ 890.
Agenda aberta pra maio.

Fala com a gente.
```

**Título do anúncio (headline):**
- A: `Tabela de preços`
- B: `Agende direto pelo valor`
- C: `Sem pegadinha no orçamento`

## Variações A/B do Formato

1. **V1 — Blackboard:** fundo preto estilo quadro-negro + giz branco. Mais café/bistrô, menos spa premium.
2. **V2 — Cards separados:** cada serviço em card individual (grid 2x3). Mais visual, menos "menu clássico".
3. **V3 — Photo-left Price-right:** cada item com foto pequena à esquerda + preço à direita. Útil quando imagem do serviço é vendedora (estética, comida).

## Compliance (BR)

- **CDC Art. 31:** preço anunciado deve ser cumprido. Sem "a partir de" sem justificar a variação.
- **Meta Ads:** negócio local deve ter endereço verificado no perfil.
- **Saúde:** se for clínica/procedimento médico, incluir CRM/CRO/CRN do responsável em pós-processamento.

## Export Specs

- Formato: PNG (nitidez em texto pequeno) <1MB
- Color space: sRGB
- DPI: 72
- Nome do arquivo: `F312-{business-slug}-menu-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo do business em alta resolução
- Registro profissional (CRM/CRO/CRN)
- QR code para WhatsApp
- Selo "Valores atualizados em MM/AAAA"
- Endereço completo + CEP

## Erros Comuns

1. **Mais de 7 itens:** decisão paralisa; manter 3-5 serviços no anúncio, restante no site.
2. **Preços sem destacar um:** sem "mais pedido" o olho bate em todos iguais — CTR cai.
3. **"A partir de" sem teto:** CDC ruim + audiência desconfiada; sempre colocar preço fixo ou faixa (R$ 180-R$ 890).
