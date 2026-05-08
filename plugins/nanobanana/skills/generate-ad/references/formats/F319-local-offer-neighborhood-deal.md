---
id: F319
template_version: 2.0
name: Local Offer / Neighborhood Deal
category: Local Services
subcategory: Geo-Exclusive Promotion
industry: multi
ad_type: static
angles:
- exclusividade-local
- relevancia-bairro
- escassez-geografica
- community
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
- geo-targeting
- foot-traffic
- first-purchase-local
- community-marketing
avoid_for:
- e-commerce-nacional
- premium-global
- cold-audience-brand
event_tags:
- oferta-bairro
- exclusive-local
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
    reason: Native — desconto local viola editorial
  - id: taboola_feed_square
    reason: Native — promoção direta é red flag
  - id: taboola_midarticle
    reason: Native — idem
  - id: yt_masthead
    reason: 16:9 — destaque do bairro perde impacto
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço
  - id: gdn_mobile_banner
    reason: 320x50 — impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — nome do bairro precisa destaque
template_color_defaults:
  BG_PRIMARY: '#F59E0B'
  BG_SECONDARY: '#DC2626'
  ACCENT: '#FBBF24'
  CTA_BG: '#0A0A0A'
  BADGE_BG: '#FBBF24'
  BADGE_TEXT: '#000000'
  CTA_TEXT: '#FFFFFF'
---

# Local Offer / Neighborhood Deal

Anúncio estático com oferta exclusiva para um bairro, cidade ou região específica. Destaca o nome do bairro como parte da headline ("PINHEIROS: 30% OFF SÓ PRA VOCÊ"), criando sensação de clube fechado. Combina com geo-targeting apertado no Meta. Usar pra ativação de bairro novo, lançamento regional, reaquecimento de base local.

## Psicologia

- **Exclusividade Percebida:** ver o próprio bairro no anúncio cria sensação de "isso foi feito pra gente daqui", aumentando CTR acima da média de geo-offers genéricos.
- **Pertencimento + Escassez Geográfica:** a oferta é boa e é "só pra quem mora aqui" — duplica a urgência por adicionar filtro social.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cor da marca ou gradiente quente (#F59E0B → #DC2626 para oferta) ou tons de comunidade local
- Nome do bairro em destaque: branco sobre faixa colorida
- Valor do desconto: amarelo (#FBBF24) ou branco
- Elementos locais: ícone ou silhueta de marco do bairro (ponte, edifício, árvore característica)
- CTA: contraste alto (preto sobre amarelo, branco sobre vermelho)
- Acento: cor local/regional (se o bairro tem identidade cromática conhecida, usar)

**Tipografia:**
- Nome do bairro: display ultra-bold condensed caixa alta (Bebas Neue, Anton, Impact)
- Valor/desconto: display tabular bold
- Body: Inter Medium
- CTA: Inter SemiBold caixa alta

**Iluminação do produto:** se houver foto do local/bairro, golden hour natural com aparência amigável. Se houver produto, iluminação studio frontal com drop shadow a 45°.

**Fundo:** gradiente colorido quente ou ilustração estilizada de um marco do bairro (skyline, paisagem urbana icônica). 5% noise pra evitar banding.

**Saturação:** média-alta — oferta promocional permite mais vibração, mas com elementos locais fotorrealistas.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10-22%: "EXCLUSIVO PARA" em faixa
2. 22-42%: Nome do bairro em escala gigante, caixa alta condensada, ocupando 25% da altura
3. 42-60%: Valor do desconto ou oferta em destaque ("30% OFF" / "R$ 50 NA PRIMEIRA COMPRA")
4. 60-75%: Silhueta/ilustração de marco local em opacidade 20% como backdrop
5. 75-85%: Linha de validade "ATÉ 30/04" + "APENAS MORADORES"
6. Base: CTA "VALIDAR MINHA RUA" ou "RESGATAR OFERTA"
7. Top-right: selo "EXCLUSIVO BAIRRO"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: 250px topo e base
- Top 10-22%: "EXCLUSIVO PARA"
- 22-45%: Nome do bairro massivo centralizado
- 45-65%: Valor do desconto
- 65-78%: Elemento local + validade
- 78-90%: CTA full-width
- 90-100%: Linha "apenas moradores"

**16:9:** NÃO SUPORTADO. A hierarquia vertical do nome do bairro perde impacto em wide. Usar F313 (grand opening wide) para banners horizontais locais.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a neighborhood-exclusive offer static ad in {ASPECT_RATIO} aspect ratio for {BUSINESS_NAME}.

COMPOSITION (horizontal layout):
- Background: warm gradient from {GRADIENT_START} to {GRADIENT_END} (default {BG_PRIMARY} to {BG_SECONDARY}) with 5% film grain, plus faint stylized silhouette illustration of {LOCAL_LANDMARK_DESCRIPTION} at 15-20% opacity as atmospheric backdrop
- Top strip (10-22% height): small pill chip with text "{EXCLUSIVITY_LABEL}" (default "EXCLUSIVO PARA") in white Inter SemiBold uppercase on a semi-transparent black rounded pill
- Upper-middle (22-44%): massive neighborhood name "{NEIGHBORHOOD_NAME}" in white Bebas Neue ultra-bold uppercase, occupying 25% of image height, slight shadow for legibility, letter-spacing tight
- Middle (45-62%): offer amount "{OFFER_VALUE}" in {ACCENT} Montserrat Black uppercase, e.g. "30% OFF" or "R$ 50 GRÁTIS", tabular numbers
- Middle-lower (65-76%): validity strip "{VALIDITY_LINE}" in white Inter Medium uppercase on semi-transparent black strip with 1px letter-spacing
- Bottom center (80-92%): rectangular CTA button with rounded 12px corners, {CTA_COLOR} fill (default {CTA_BG}), white bold uppercase text "{CTA_TEXT}"
- Top-right corner: circular {BADGE_BG} badge rotated -8 degrees with {BADGE_TEXT} bold text "{LOCAL_BADGE}" (default "SÓ PARA MORADORES")

STYLE:
- Warm community aesthetic with local authenticity
- All text uses solid flat colors with correct spelling mandatory
- Landmark silhouette is atmospheric, not dominant — should not compete with typography
- High contrast between neighborhood name and background
- Mobile-first, scroll-stopping at thumbnail
- Avoid generic "local business" cliché — tone is exclusive and curated
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Neighborhood name
2. Offer value
3. CTA
4. Exclusivity label
5. Validity line
6. Local badge
7. Landmark silhouette (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-22%): Exclusivity label pill
- Upper-middle (22-48%): Neighborhood name massive centered
- Middle (48-68%): Offer value prominent
- Lower-middle (68-80%): Validity line
- 80-92%: Full-width CTA button
- Bottom strip: Local badge

Everything else (palette, typography, landmark density) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BUSINESS_NAME` | sim | — | `"Douravita Natural"` |
| `PRODUCT_CATEGORY` | sim | — | `"local-retail-offer"` |
| `PRODUCT_STYLE` | sim | `"warm-community"` | `"warm-community"` / `"premium-local"` |
| `EXCLUSIVITY_LABEL` | sim | `"EXCLUSIVO PARA"` | `"EXCLUSIVO PARA"` / `"SÓ QUEM MORA EM"` |
| `NEIGHBORHOOD_NAME` | sim | — | `"PINHEIROS"` |
| `OFFER_VALUE` | sim | — | `"30% OFF"` |
| `LOCAL_LANDMARK_DESCRIPTION` | sim | — | `"simplified illustration of a tree-lined street and low-rise buildings in Pinheiros, São Paulo"` |
| `VALIDITY_LINE` | sim | — | `"VÁLIDO ATÉ 30/04 • APENAS MORADORES"` |
| `GRADIENT_START` | não | `"#F59E0B"` | `"#F59E0B"` |
| `GRADIENT_END` | não | `"#DC2626"` | `"#DC2626"` |
| `CTA_TEXT` | sim | `"VALIDAR MINHA RUA"` | `"RESGATAR OFERTA"` |
| `CTA_COLOR` | não | `"#0A0A0A"` | `"#0A0A0A"` / `"#FFFFFF"` |
| `LOCAL_BADGE` | sim | `"SÓ PARA MORADORES"` | `"EXCLUSIVO BAIRRO"` |
| `TONE` | sim | `"warm-exclusive"` | `"warm-exclusive"` / `"urgent-local"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (exclusividade + CEP):**
```
Pinheiros: esse desconto é só pra você.

30% OFF na primeira compra Douravita Natural — válido apenas pra CEPs da região até 30/05.

Clica no botão, valida seu endereço e a gente aplica o cupom na hora.
```

**Primary Text — Variação B (comunidade):**
```
Se você mora em Pinheiros, recebe 30% OFF.

Simples assim. É a nossa forma de dizer "obrigado por estar perto" — e testar a loja nova na região antes de escalar pra outros bairros.

Válido até 30/05. Só pra CEPs de Pinheiros.
```

**Primary Text — Variação C (curta/direta):**
```
Pinheiros + 30% OFF + primeira compra = agora.

Até 30/05. CEP verificado.
```

**Título do anúncio (headline):**
- A: `Pinheiros: 30% OFF Douravita`
- B: `Desconto exclusivo do bairro`
- C: `30% OFF só pra quem mora aqui`

## Variações A/B do Formato

1. **V1 — Mapa pequeno integrado:** adicionar mini-mapa do bairro no canto com pin "você está aqui". Reforça geo-exclusividade visualmente, bom pra retargeting.
2. **V2 — Testemunho de morador:** substituir linha de validade por aspa curta de cliente do próprio bairro ("Comprei mês passado, amei — Ana, Vila Madalena"). Adiciona social proof local.
3. **V3 — Contagem regressiva:** adicionar "FALTAM X DIAS" visível no topo. Aumenta FOMO, funciona bem em últimos 3 dias da oferta.

## Compliance (BR)

- **CDC Art. 31:** se diz "só pra moradores", o sistema precisa validar CEP no checkout — se qualquer pessoa fora do bairro pode usar, vira propaganda enganosa.
- **Meta Ads:** rodar com geo-targeting exato (bairros listados no Business Manager) — anunciar exclusividade regional e impactar fora do CEP gera ads fatigue + compliance risk.
- **LGPD:** validação de CEP gera dado de localização — declarar uso no termo de privacidade do site.

## Export Specs

- Formato: PNG ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F319-{marca-slug}-{bairro}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Não incluir no prompt — overlay via Figma/Canva:
- Seta/ícone do CTA
- QR code do validador de CEP
- Logo da marca em miniatura
- Disclaimer "*válido apenas para CEPs da região listada"
- URL/deep link
- Selos regulatórios se aplicável

## Erros Comuns

1. **Nome do bairro pequeno:** o bairro É o hook — se não é a palavra mais dominante da imagem, o formato não funciona. Dimensione pra ocupar 20-25% da altura.
2. **Geo-targeting aberto demais:** rodar este ad pra toda uma cidade desperdiça CTR — precisa estar travado no bairro/CEP específico no Business Manager.
3. **CTA genérico:** "Saiba mais" não casa com promessa local. Usar "Validar Minha Rua", "Resgatar Oferta", "Ver Se Meu CEP Entra".
