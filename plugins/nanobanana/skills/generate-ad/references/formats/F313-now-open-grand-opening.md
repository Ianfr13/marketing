---
id: F313
template_version: 2.0
name: Now Open / Grand Opening
category: Local Services
subcategory: Local Retail & Service Launch
industry: multi
ad_type: static
angles: [novidade, curiosidade-local, oferta-inauguracao, buzz-bairro]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [foot-traffic, geo-targeting, brand-awareness-local, first-visit-offer]
avoid_for: [e-commerce-nacional, cold-audience-online-only, b2b-enterprise]
event_tags: [grand-opening, inauguracao, launch-week]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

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
    - { id: taboola_feed_thumbnail, name: "Taboola Feed",        aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: yt_masthead,            reason: "16:9 — banner wide não capta contexto local/geo" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para fachada + data + CTA" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — fachada perde detalhe" }
---

# Now Open / Grand Opening

Anúncio estático de inauguração de negócio local: nova loja, restaurante, clínica, academia, salão. Combina fachada/logo com selo "AGORA ABERTO", data, endereço e oferta especial de lançamento. Usar para geo-targeting em raio de 3-10km nas primeiras 2-4 semanas pós-abertura.

## Psicologia

- **Novidade + Pertencimento Local:** bairro novo abrindo ativa o instinto de "quero ser um dos primeiros a ir" — efeito pioneer que decresce exponencialmente após 30 dias.
- **Escassez Temporal Real:** a oferta de inauguração tem data limite crível (não é promoção forçada), o que aumenta aprovação no Meta e conversão real.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cor primária da marca ou branco com moldura colorida
- Selo "AGORA ABERTO": vermelho (#DC2626) ou preto (#0A0A0A) com bordas brancas
- Destaque da data: amarelo (#FBBF24) ou dourado (#EAB308)
- Texto principal: branco sobre fachada escura, ou preto sobre fundo claro
- CTA: cor de ação contrastante (#10B981 verde, #DC2626 vermelho)
- Confete/elementos festivos: multi-color em 3-5 cores coordenadas

**Tipografia:**
- Headline "NOVA LOJA" / "AGORA ABERTO": sans-serif display condensada bold (Bebas Neue, Anton, Impact)
- Data de inauguração: Montserrat Black tabular
- Endereço/body: Inter Medium
- CTA: Inter SemiBold caixa alta

**Iluminação do produto:** se houver foto de fachada, iluminação natural golden hour ou noturna com neon/letreiro aceso. Para composição ilustrada, luz ambiente brilhante simulando daylight com shadows suaves a 45°.

**Fundo:** combinação de fachada fotográfica (se disponível) ou ilustração estilizada do exterior do estabelecimento. Overlay semitransparente (#000 20%) em áreas onde texto é aplicado. Confete decorativo em layer top.

**Saturação:** alta — inauguração é celebração. Tolerar mais vibração que em formatos premium.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 12-20%: Selo grande "AGORA ABERTO" ou "NOVA LOJA" em faixa diagonal (-8°)
2. Meio 25-60%: Fachada/logo do estabelecimento centralizado
3. 60-72%: Data de inauguração em destaque "INAUGURAÇÃO 15 DE MAIO"
4. 72-82%: Linha de oferta "20% OFF NA PRIMEIRA VISITA"
5. 82-90%: Endereço em fonte clara
6. Base: CTA "COMO CHEGAR" ou "RESERVAR MESA"
7. Cantos: confete/balões decorativos, max 10% do frame

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: 250px topo e base
- Top 10-20%: Selo "AGORA ABERTO"
- 22-50%: Fachada/logo grande centralizado
- 50-62%: Data em destaque
- 62-75%: Oferta de inauguração
- 75-85%: Endereço
- 85-92%: CTA full-width
- 92-100%: Redes sociais/handle (fora da safe zone)

**16:9 (Taboola feed / banner wide):** SUPORTADO. Layout horizontal com fachada à esquerda, bloco de texto à direita (headline + data + CTA). Usar quando cliente tem ativo de banner wide ou vai rodar em Taboola local news.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a grand opening announcement static ad in {ASPECT_RATIO} aspect ratio for {BUSINESS_NAME}.

COMPOSITION (horizontal layout):
- Background: warm celebratory gradient or {BRAND_PRIMARY_COLOR} solid fill with subtle confetti pattern at 8% opacity in 4-5 coordinated colors, no banding
- Top area (10-22%): diagonal banner strip rotated -8 degrees in bold red #DC2626 with white thick border, containing text "{OPENING_BADGE}" in white Bebas Neue uppercase extra-bold
- Center (25-60% height): stylized illustration or photo of the storefront facade, signage visible with brand name "{BUSINESS_NAME}", clean front-on composition, warm golden hour lighting with soft shadows at 45 degrees, premium commercial photography aesthetic
- Mid-lower (62-74%): opening date "{OPENING_DATE}" in massive yellow #FBBF24 Montserrat Black uppercase, tabular numbers, slight drop shadow for legibility
- 74-84%: offer line "{OPENING_OFFER}" in white bold uppercase on semi-transparent black strip
- 84-90%: full address "{ADDRESS}" in white Inter Medium, readable mobile size
- Bottom center (90-96%): rectangular CTA button with rounded 12px corners, {CTA_COLOR} fill, white bold uppercase text "{CTA_TEXT}"
- Decorative corners: small confetti pieces, balloons, or celebratory shapes occupying max 10% of frame total

STYLE:
- Celebratory local business aesthetic, warm and inviting, never generic stock
- All text uses solid flat colors with correct spelling mandatory
- Only the storefront photo/illustration has photographic lighting — UI elements flat
- High saturation on decorative elements, balanced composition
- Mobile-first legibility, scroll-stopping at thumbnail
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Opening badge "AGORA ABERTO"
2. Business name / storefront
3. Opening date
4. CTA
5. Offer line
6. Address
7. Confetti decorative (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-22%): Opening badge diagonal strip
- Upper-middle (22-50%): Storefront illustration/photo centered, enlarged
- Middle (50-65%): Opening date in massive yellow text
- Lower-middle (65-78%): Offer line
- 78-86%: Address
- 86-94%: Full-width CTA button

Everything else (palette, typography, confetti density) identical to base.
```

### Override 16:9 (Taboola / Banner wide)

```
Replace COMPOSITION with horizontal split layout:
- Left 50%: Storefront photo/illustration full-height
- Right 50% stack: top "AGORA ABERTO" diagonal banner, middle "OPENING_DATE" massive, below offer + address, bottom CTA

Palette and typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BUSINESS_NAME` | sim | — | `"Padaria do Mercado"` |
| `BUSINESS_TYPE` | sim | — | `"padaria"` / `"restaurante"` / `"academia"` / `"clinica"` |
| `PRODUCT_CATEGORY` | sim | `"local-retail"` | `"local-retail"` / `"local-food"` / `"local-health"` |
| `PRODUCT_STYLE` | sim | `"warm-celebratory"` | `"warm-celebratory"` / `"premium-minimal"` / `"playful-pop"` |
| `OPENING_BADGE` | sim | `"AGORA ABERTO"` | `"AGORA ABERTO"` / `"NOVA LOJA"` / `"INAUGURAÇÃO"` |
| `OPENING_DATE` | sim | — | `"15 DE MAIO"` |
| `OPENING_OFFER` | sim | — | `"20% OFF NA PRIMEIRA VISITA"` |
| `ADDRESS` | sim | — | `"Rua das Flores, 234 — Pinheiros, SP"` |
| `BRAND_PRIMARY_COLOR` | não | `"#DC2626"` | `"#DC2626"` / `"#10B981"` |
| `CTA_TEXT` | sim | `"COMO CHEGAR"` | `"COMO CHEGAR"` / `"RESERVAR MESA"` / `"AGENDAR VISITA"` |
| `CTA_COLOR` | não | `"#10B981"` | `"#10B981"` / `"#DC2626"` / `"#FBBF24"` |
| `TONE` | sim | `"warm-celebratory"` | `"warm-celebratory"` / `"premium-minimal"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (celebração + oferta):**
```
Abriu! A Douravita Natural chegou em Pinheiros.

Até 30 de maio, toda primeira compra tem 30% de desconto — incluindo creatina, multivitamínico e colágeno.

Rua dos Pinheiros, 890. Tô esperando você na inauguração.
```

**Primary Text — Variação B (bairro próximo):**
```
Morador de Pinheiros ou Jardins?

A Douravita abriu loja física na região. Nutricionista presente, atendimento personalizado e toda a linha que vocês conhecem online, agora pra pegar na hora.

30% OFF na primeira visita até 30/05.
```

**Primary Text — Variação C (direto/simples):**
```
Pinheiros: agora tem Douravita perto de você.

Rua dos Pinheiros, 890 — de segunda a sábado, 9h às 20h.

Primeira visita sai com 30% OFF.
```

**Título do anúncio (headline):**
- A: `Douravita em Pinheiros — 30% OFF`
- B: `Nova loja Douravita Natural`
- C: `Inauguração — 1 de maio`

## Variações A/B do Formato

1. **V1 — Fachada fotografada:** usar foto real da loja no lugar da ilustração. Maior credibilidade e ancoragem geográfica — obrigatório se audiência é super-local (<3km).
2. **V2 — Countdown:** trocar data fixa por "FALTAM 3 DIAS" e rodar nas 72h pré-abertura. Duplica CTR, mas exige refresh a cada 24h.
3. **V3 — Sem oferta, só evento:** remover linha de desconto e enfatizar "evento de inauguração com brindes". Funciona melhor para negócios premium que evitam linguagem de desconto.

## Compliance (BR)

- **CDC Art. 37:** se declarar "% OFF na inauguração", precisa ter preço de referência real (não inflar tabela pra criar desconto).
- **Meta Ads:** negócio físico precisa ter endereço verificável no Business Manager; Meta pode pedir comprovante do ponto físico.
- **ANVISA (se Douravita):** loja que vende suplemento precisa ter registro sanitário do estabelecimento — mencionar no link, não na imagem.

## Export Specs

- Formato: JPG 90% (melhor para fachadas fotográficas) ou PNG se composição 100% vetorial
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F313-{negocio-slug}-{bairro}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Não incluir no prompt — overlay via Figma/Canva:
- Seta/ícone do CTA
- QR code do Google Maps
- Logo da marca em miniatura
- Disclaimer "*válido até 30/05" em fonte pequena
- URL/handle de redes sociais
- Selos regulatórios (ANVISA, ABNT se aplicável)
- Horário de funcionamento detalhado

## Erros Comuns

1. **Fachada genérica/stock:** cérebro local detecta em 200ms que não é a loja real — perda total de confiança. Sempre usar foto real ou ilustração fiel à fachada.
2. **Data sem ano ou sem mês claro:** "Abrindo dia 15" vira ambíguo; use "15 DE MAIO" ou "SÁBADO 15/05".
3. **CTA fraco ("Saiba mais"):** perde o potencial de foot-traffic. Usar "Como Chegar", "Reservar Mesa", "Agendar Visita" conforme o tipo de negócio.
