---
id: F217
template_version: 2.0
name: Customer Photo / UGC Food
category: Food & Beverage
subcategory: Social Proof & UGC
industry: food
ad_type: static
angles: [prova-social, autenticidade, relatable, community]
funnel_stages: [mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [social-proof-conversion, community-building, cold-audience-warm-up, retargeting]
avoid_for: [enterprise-b2b, premium-luxo-aspirational, formatos-editoriais-puros]
event_tags: [aniversario-marca, campanha-repost, mes-do-cliente, review-push]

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
    - { id: gdn_medium_rectangle, name: "GDN Medium Rectangle",  aspect: "300x250", pixels: "300x250" }
    - { id: gdn_large_rectangle,  name: "GDN Large Rectangle",    aspect: "336x280", pixels: "336x280" }
  unsupported:
    - { id: yt_masthead,         reason: "16:9 wide não combina com estética vertical UGC de celular" }
    - { id: taboola_feed_thumbnail, reason: "Native — UGC parece ad demais pra tom editorial" }
    - { id: taboola_midarticle,  reason: "Native — idem" }
    - { id: gdn_leaderboard,     reason: "728x90 — foto + depoimento não cabem" }
    - { id: gdn_mobile_banner,   reason: "320x50 — sem espaço" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem" }
    - { id: fb_right_column,     reason: "Low-res — foto UGC já tem baixa qualidade, low-res piora" }
---

# Customer Photo / UGC Food

Anúncio estático que replica estética de post real de cliente no Instagram/TikTok — foto "imperfeita" de celular, mão segurando produto, cenário real (mesa de café da manhã, academia, casa), depoimento em texto manuscrito ou chat-style. A peça parece UGC genuíno, não ad polido. Usar para social proof em cold audience, retargeting com autenticidade, e construir community feel.

## Psicologia

- **Similar-to-me effect:** cliente vê outro cliente "igual a ele" usando o produto — identificação imediata. Quebra a suspeita de "foto profissional = vendem qualquer coisa".
- **Autenticidade imperfeita:** foto de celular com iluminação real, enquadramento torto, dedos na moldura — sinaliza "não é ad", aumentando confiança mesmo quando o ad é pago.

## Visual DNA

**Paleta (uso exato):**
- Cores naturais/realistas — sem correção de cor excessiva, paleta "celular sem edição"
- Tons warm-ish (3800K-4500K) típicos de iPhone em ambiente doméstico
- Texto overlay: simples — preto #000 ou branco #FFF dependendo do fundo
- Acento de "repost" / aspas: cor neutra ou da marca, subtle

**Tipografia:**
- Depoimento/quote: Fonte "handwritten" (Patrick Hand, Caveat, Shadows Into Light) 28-36pt OU fonte iMessage/chat-style (SF Pro Regular 22pt)
- Nome do cliente: Inter SemiBold 18-22pt
- @handle: Inter Regular 16pt
- Mínimo de texto — a foto é o herói

**Iluminação:** luz natural imperfeita de celular — window light, mixed lighting, pode ter leve sombra dura. NÃO usar iluminação editorial. Intencionalmente "amadora polida".

**Shadow:** nenhum drop shadow artificial — apenas sombras naturais da cena. Depoimento pode ter caixa branca com shadow suave para legibilidade.

**Fundo:** cenário real — cozinha doméstica, mesa de café, academia, banheiro (prateleira de beleza). Nada de studio.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Foto UGC ocupa 70-80% — cliente segurando produto, tirando selfie com produto, ou produto em uso
2. Caixa branca arredondada com depoimento — "Isso mudou minha rotina" + nome + @handle (como se fosse print de comment/reply)
3. Selo subtle "POST DE CLIENTE" ou "@clienterepostado" no canto
4. Opcional: estrelas de review no rodapé

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Foto vertical ocupa full frame
- Caixa de depoimento no rodapé em área translúcida
- Stickers estilo Stories (setas, círculos) adicionados sutilmente — reforça estética de Story real

**16:9:** NÃO SUPORTADO. UGC é vertical/quadrado por natureza — formato wide quebra a autenticidade de "post de celular". Usar F215 (retrato editorial) ou F212 (processo food) para wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an authentic-looking Customer UGC photo ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

SCENE:
- Subject: {CUSTOMER_DESCRIPTION} — real-looking person of appropriate demographic for brand, holding or using {PRODUCT_NAME} in everyday setting
- Scene context: {SCENE_CONTEXT} — kitchen counter with morning coffee, gym setting, home bathroom shelf, living room couch, office desk
- Pose: candid — could be mid-action (pouring, scooping, smiling at product), selfie angle, or just a framed snapshot — not posed professionally
- Product visibility: {PRODUCT_VISIBILITY} — clearly visible but integrated into scene, not isolated or studio-shot

PHOTOGRAPHIC STYLE:
- Intentionally smartphone-photography feel, iPhone-like quality
- Natural indoor lighting with visible window source, possibly slightly uneven exposure
- Color temperature warm-to-neutral (3800K-4500K), no professional color grading
- Slight imperfection: not perfectly composed, thumb could be in frame corner, minor motion blur acceptable
- Resolution feels like social post export — sharp but not studio-crisp

ENVIRONMENT:
- Authentic home/gym/cafe setting visible in background, slightly blurred
- Everyday objects visible: mug, plate, dumbbell, plant, laptop, real-life clutter (tasteful)
- No staged commercial setup

OVERLAY ELEMENTS (authentic social repost style):
- Testimonial quote bubble: white rounded rectangle with 20px padding, subtle drop shadow, positioned upper or lower third
  - Inside bubble: "{TESTIMONIAL_QUOTE}" in handwritten-style font (Caveat or Patrick Hand) 32pt, OR in iMessage-style SF Pro Regular 22pt
  - Below quote: "— {CUSTOMER_NAME} (@{CUSTOMER_HANDLE})" in smaller sans-serif 16pt
- Subtle repost label: small top-corner tag "POST DE CLIENTE" or "@{CUSTOMER_HANDLE}" in brand accent color, 14pt
- Optional: 5-star emoji rating row beneath testimonial in yellow #FBBF24

STYLE:
- Feels like an authentic Instagram repost — NOT a polished ad
- The imperfection is intentional and features the authenticity
- Text overlays are minimal, integrated, not aggressive
- Correct spelling mandatory on all overlay text
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Customer and product in scene
2. Testimonial quote
3. Customer name + handle
4. Repost label tag
5. Star rating

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical smartphone-native framing:
- Safe zones: avoid top 250px and bottom 250px
- Full frame: customer in vertical scene, looks like a Story screenshot
- Testimonial bubble in bottom 20-30%, semi-translucent white background
- Optional Story-style sticker elements (round arrows, circled areas) in brand color

Photographic style, lighting, authenticity cues identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"supplement"` (food/supplement/drink/cosmetic) |
| `PRODUCT_STYLE` | sim | `"authentic-ugc"` | `"authentic-ugc"` / `"influencer-mid"` / `"everyday-customer"` |
| `CUSTOMER_DESCRIPTION` | sim | — | `"Brazilian woman in her 50s, natural morning look, warm smile, in kitchen"` |
| `SCENE_CONTEXT` | sim | — | `"sunny kitchen counter with morning coffee cup, shaker bottle, laptop in soft focus behind"` |
| `PRODUCT_VISIBILITY` | sim | — | `"300g creatine jar held at chest level, label facing camera, her hand around the jar"` |
| `TESTIMONIAL_QUOTE` | sim | — | `"Depois de 3 meses usando, minha disposição de manhã mudou completamente"` |
| `CUSTOMER_NAME` | sim | — | `"Marcia, 58"` |
| `CUSTOMER_HANDLE` | sim | — | `"@marcia.vida55"` |
| `STAR_RATING` | não | `"5"` | `"5"` (sempre 5 para ads) |
| `TONE` | sim | `"authentic-warm"` | `"authentic-warm"` / `"enthusiastic"` / `"reflective"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (destaque de cliente):**
```
"Comecei aos 57. Três meses depois, acordo diferente. Sério." — Marcia, 58

Depoimento que recebemos semana passada. Sem filtro, sem combinar.

A Creatina Douravita foi feita pensando em gente como a Marcia: 55+, que quer manter a massa muscular, a energia e a disposição sem complicar.

R$ 89 o pote de 300g (dura 60 dias).
```

**Primary Text — Variação B (comunidade):**
```
Nossa comunidade tem mais de 8.000 pessoas acima de 50 tomando Creatina Douravita todo dia.

A Marcia é uma delas. 57 anos, começou por curiosidade. Hoje: "acordo diferente. Sério."

Se você é dessa geração e ainda tá em dúvida se creatina é pra você — esse depoimento vale mais que qualquer estudo.
```

**Primary Text — Variação C (direta):**
```
Marcia, 58. Três meses de Creatina Douravita. Depoimento dela no print.

R$ 89/pote. 60 doses. Frete grátis acima de R$ 99.
```

**Título do anúncio (headline):**
- A: `"Acordo diferente. Sério." — Marcia, 58`
- B: `Depoimento real de cliente 55+`
- C: `Creatina aos 50+? Sim — veja a Marcia`

## Variações A/B do Formato

1. **V1 — Print de Story:** replica 100% a estética de print de Story (topo com header de perfil, barrinha de progresso, swipe up fake) — UGC ultra-autêntico. Atenção com políticas Meta de "parece conteúdo orgânico".
2. **V2 — Grid de 4 Clientes:** em vez de 1 cliente, mostra 4 fotos quadradas em grid 2x2 com 4 depoimentos curtos. Escala a prova social, ideal para cold audience.
3. **V3 — Review Star-Heavy:** a foto fica menor (40%) e o depoimento + 5 estrelas ocupa 60%, com rating overall ("4.9 de 2.387 avaliações"). Bom para audiência ROI-driven que busca números.

## Compliance (BR)

- **CDC + Art. 37:** depoimento precisa ser real — testemunhos inventados são propaganda enganosa grave (multa até R$ 10M). Se o texto é real mas a foto é "representativa" (modelo/ator), precisa rotular "Depoimento real. Imagem ilustrativa."
- **Meta Ads:** ok se o depoimento é claramente marcado como cliente. NUNCA falsificar print de Instagram (template de UI do IG replicado pode violar trademark e criar confusão). Usar estilo inspirado, não cópia exata.
- **Produto saúde (Douravita):** depoimento de saúde é categoria sensível. NUNCA afirmar cura/tratamento ("curou minha dor", "me livrou da artrite"). Usar linguagem de rotina/bem-estar ("acordo melhor", "mais disposição", "rotina melhorou").
- **Direito de imagem + depoimento:** sempre com autorização por escrito do cliente real. Contrato de cessão de imagem é mandatório para uso em ad pago.

## Export Specs

- Formato: JPG 88% (UGC tem naturally lower quality feel — over-compressing chega a ajudar autenticidade) ou PNG se texto crítico
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F217-{produto-slug}-{cliente-slug}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Foto real do cliente (SUBSTITUIR foto IA pela foto real na entrega final — essencial para compliance)
- Texto do depoimento real (não usar texto gerado por IA)
- Logo da marca mínima
- Selo "DEPOIMENTO REAL" se usar atriz/modelo
- QR code (subtle)
- URL / short link

## Erros Comuns

1. **Foto "too perfect":** iluminação e composição profissional demais quebra a ilusão de UGC. Especificar "smartphone feel, slight imperfection" no prompt.
2. **Depoimento feito por IA:** texto perfeitinho ("Este produto mudou minha vida de forma significativa") parece robótico. Depoimento real tem erros, gírias, quebras ("mudou. sério. acordo melhor").
3. **Cliente fora do demográfico:** ad para 55+ com cliente de 25 anos. Match exato entre cliente retratado e audiência-alvo é crítico para identificação.
