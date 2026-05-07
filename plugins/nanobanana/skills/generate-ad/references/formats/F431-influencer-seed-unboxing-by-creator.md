---
id: F431
template_version: 2.0
name: Influencer Seed / Unboxing by Creator
category: Launches & Crowdfunding
subcategory: Creator Seeding & UGC
industry: multi
ad_type: static
angles: [prova-social, ugc, autoridade-creator, descoberta]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [social-proof, brand-awareness, launch, ugc-paid]
avoid_for: [b2b-enterprise, premium-luxo, flash-sale]
event_tags: [launch, seeding, pr-unboxing]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical, recommended: true }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920", recommended: true }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Estética UGC com rosto de creator parece engagement bait em native" }
    - { id: taboola_feed_square,    reason: "Native — identidade de creator fora do contexto editorial" }
    - { id: taboola_midarticle,     reason: "Native — unboxing parece publi, viola diretriz native" }
    - { id: yt_masthead,            reason: "Vertical-first format, wide corta cena" }
    - { id: gdn_leaderboard,        reason: "728x90 — rosto não lê em banner estreito" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para rosto + produto" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_marketplace,         reason: "Marketplace espera ativo comercial limpo, não UGC" }
---

# Influencer Seed / Unboxing by Creator

Anúncio estático em estilo UGC mostrando um criador/influenciador segurando o produto recém-recebido, com frame aparentemente feito no celular. Simula screenshot de Reels/Stories de creator. Usar para lançamento com seeding pago, construção de prova social e aquisição fria com CTR acima da média.

## Psicologia

- **Prova social horizontal:** a audiência confia mais em alguém "como ela" do que em marca falando de si — UGC converte 2-3x mais em cold.
- **Endorsement implícito + FOMO de descoberta:** "alguém que eu sigo já testou" ativa viés de bandwagon sem precisar de declaração explícita.

## Visual DNA

**Paleta (uso exato):**
- Ambiente doméstico: tons quentes bege/creme (#F5E9D4, #E8D5B7)
- Textura de luz natural: âmbar suave (#F9D28F) vindo de janela
- Acento de produto: conforme embalagem real
- Texto sobreposto (caption-style): branco #FFFFFF com sombra sutil
- Timestamp/interface de app: cinza médio #6B7280

**Tipografia:**
- Caption do creator: sans-serif humanizada (Inter, SF Pro), peso Medium, caixa baixa
- Micro-texto de interface: SF Pro Text 13pt
- Nenhum texto "publicitário" tipográfico — tudo parece caption orgânica

**Iluminação:** luz natural de janela, suave (soft box natural), contraste médio. Shadow facial gentil. Produto recebe key natural sem flash. Drop shadow do produto sobre mesa: ângulo 30°, blur 25px, opacidade 25%.

**Fundo:** ambiente doméstico plausível (cozinha, mesa de trabalho, sofá, quarto com luz natural). Leve desfoque (f/2.0-f/2.8) no fundo. Grão fotográfico de celular 3%.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Creator em close médio (cintura para cima) ocupando 60-70% do frame
2. Produto segurado à altura do peito, rótulo virado para câmera, mão esquerda sustenta
3. Expressão: sorriso natural, olhar para câmera (contato direto)
4. Headline-caption no rodapé em branco ("olha o que chegou 🎁") max 8 palavras
5. Ambiente doméstico com textura (planta, livro, xícara) no fundo desfocado
6. Pequena tag "@handle" no topo-esquerdo em branco opacity 80%

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px (profile bar) e bottom 250px
- Top 0-20%: tag de handle + pequeno timestamp
- 20-80%: creator em enquadramento vertical, produto no centro-alto, rosto no terço superior
- 80-90%: caption-headline
- 90-100%: mini-sticker "link na bio" (opcional)

**16:9:** NÃO SUPORTADO. Formato vertical-first, wide crop corta o produto ou o rosto.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a UGC-style Instagram screenshot ad in {ASPECT_RATIO} aspect ratio of a {CREATOR_ARCHETYPE} holding and presenting {PRODUCT_NAME}, as if captured on their phone.

COMPOSITION (horizontal layout):
- Centered: {CREATOR_ARCHETYPE} (describe: {CREATOR_VISUAL_DESC}) in medium close-up from waist up, occupying 65% of frame
- Creator holds {PRODUCT_NAME} at chest height with both hands, label clearly facing camera, natural slight tilt
- Creator expression: natural soft smile, direct eye contact with camera, relaxed and genuine (not posed-commercial)
- Background: authentic-looking home environment — {ENVIRONMENT_DETAIL} (kitchen counter / living room shelf / sunny window nook) with shallow f/2.0 depth of field, warm cream/beige tones (#F5E9D4, #E8D5B7)
- Lighting: soft natural window light from front-left, gentle face shadow on right, no harsh flash, warm amber rim light on hair
- Top-left corner: small white @handle label "{CREATOR_HANDLE}" at 80% opacity with subtle drop shadow
- Bottom 10%: short caption-style text "{CAPTION_TEXT}" in white lowercase Inter Medium with subtle shadow, max 8 words, natural human tone (no marketing language)
- Product label must be legible and cleanly photographed

STYLE:
- Shot on iPhone / casual UGC photography, not studio commercial
- 3% subtle phone-camera grain, natural skin tones, no heavy beauty retouch
- Creator must look genuine, approachable, and like an actual person the target audience would follow
- Product looks real and in-scale with the creator's hands
- All text in solid flat colors, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Creator's face + expression
2. Product label readable
3. Caption text
4. Handle tag
5. Environment details (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical UGC screenshot layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 0-20%: @handle top-left + small timestamp "2h" top-right in Stories-style interface
- Middle 20-80%: vertical crop of creator holding product, product centered, face in upper-third, hands in middle-third
- Lower 80-90%: caption "{CAPTION_TEXT}" in white Inter Medium
- Bottom 90-100%: optional small "link na bio" or swipe-up hint sticker

Everything else (lighting, environment, style, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"clean-modern"` | `"clean-modern"` / `"retro"` / `"minimalist"` |
| `CREATOR_ARCHETYPE` | sim | — | `"fitness-enthusiast woman in her 40s"` |
| `CREATOR_VISUAL_DESC` | sim | — | `"dark curly hair, olive skin, wearing a cream oversized t-shirt, minimal makeup, athletic build"` |
| `CREATOR_HANDLE` | sim | — | `"@mariasaude"` |
| `ENVIRONMENT_DETAIL` | sim | — | `"bright kitchen counter with a plant and a coffee mug in soft focus"` |
| `CAPTION_TEXT` | sim | — | `"olha o que chegou hoje"` |
| `TONE` | sim | `"genuine-warm"` | `"genuine-warm"` / `"excited-casual"` / `"expert-calm"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `CTA_TEXT` | não | `"link na bio"` | `"cupom MARIA10"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (endorsement sutil):**
```
"Eu testei antes de recomendar." — @carla.longevidade

A Creatina Douravita virou rotina aqui em casa faz 60 dias.
Sem sabor ruim, sem cólica, e o resultado apareceu.

Cupom CARLA15 pra quem quiser testar.
```

**Primary Text — Variação B (descoberta casual):**
```
Recebi um pote pra testar. Honestamente? Valeu cada grama.

3g por dia, dissolve fácil, e em 3 semanas senti diferença na força pra carregar sacola e subir escada.

Link na bio pra quem quiser entender.
```

**Primary Text — Variação C (direto ao ponto):**
```
Minha recomendação pra mulher 50+: creatina todo dia.

A Douravita é a que uso. Pote rende 3 meses, preço justo, e laboratório nacional com laudo.

Você merece testar.
```

**Título do anúncio (headline):**
- A: `A creatina que a @carla.longevidade usa`
- B: `Testado por criadora de saúde 50+`
- C: `A rotina de creatina pós-50`

## Variações A/B do Formato

1. **V1 — Flat-lay do Kit de PR:** em vez do creator segurando, imagem do kit de PR aberto sobre mesa (caixa personalizada, produto, cartão manuscrito, mimo). Remove rosto, foca no "unboxing moment".
2. **V2 — Split Creator + Produto Isolado:** metade esquerda = creator em close, metade direita = produto em bodegón branco limpo. Mescla UGC com product shot para duplo sinal.
3. **V3 — Duplo Creator (Antes/Depois de Testar):** dois quadros do mesmo creator — esquerda "dia 1 — recebi", direita "dia 30 — uso todo dia". Narrativa de consistência.

## Compliance (BR)

- **CDC + CONAR:** publicidade com influenciador DEVE ter identificação clara como "publi" ou "#ad" no copy do post. Não identificar = propaganda disfarçada (reprovada pelo CONAR).
- **Meta Ads:** ad com texto implicando endorsement ("eu uso", "recomendo") precisa ter direito de uso da imagem do creator formalizado em contrato — checar whitelist/Spark Ads.
- **ANVISA (suplemento Douravita):** o creator não pode prometer cura/tratamento/emagrecimento. Focar em "uso pessoal", "rotina", "preferência" — nunca em efeito terapêutico.

## Export Specs

- Formato: JPG 88% (estética UGC aceita compressão leve) ou PNG para edição final
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F431-{creator-slug}-{produto-slug}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Tag #publi / #ad obrigatória (rodapé do copy, não da imagem)
- Sticker "link na bio" (Stories only, Canva)
- QR code de cupom
- Watermark @handle do creator
- URL / short link
- Logo da marca em miniatura

## Erros Comuns

1. **Estética "modelo profissional":** iluminação de estúdio, maquiagem pesada, pose de catálogo — destrói a ilusão de UGC. Use luz natural, expressão relaxada, roupa do dia a dia.
2. **Produto escondido ou com rótulo ilegível:** se o espectador não consegue ler o nome do produto em 1 segundo, o anúncio construiu reconhecimento do creator, não da marca.
3. **Caption vendedora demais:** textos como "COMPRE AGORA 50% OFF" quebram a ilusão de post orgânico. Caption deve parecer que o creator escreveu, não a marca.
