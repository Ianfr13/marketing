---
id: F398
template_version: 2.0
name: Influencer BR / Digital Creator
category: Brasil & LATAM
subcategory: Influencer Marketing / UGC-Like
industry: multi
ad_type: static
angles: [prova-social, autoridade-informal, identificacao, brasilidade]
funnel_stages: [tofu, mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [social-proof, cold-audience, descoberta-produto, storytelling-pessoal]
avoid_for: [b2b-enterprise, audiencia-cetica-de-influencer, nicho-regulado-estrito]
event_tags: []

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
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — look UGC + influencer quebra diretriz editorial" }
    - { id: taboola_midarticle,     reason: "Native — endorsement não é content" }
    - { id: yt_masthead,            reason: "16:9 — formato de selfie/vertical não serve" }
    - { id: gdn_leaderboard,        reason: "728x90 — rosto humano não aparece legível" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: fb_right_column,        reason: "Low-res — rosto fica granulado" }
---

# Influencer BR / Digital Creator

Anúncio estático com estética UGC de criador brasileiro segurando/usando o produto, com texto em estilo "selfie com overlay" e handle do creator visível. Usar para aproveitar a credibilidade do influenciador, aumentar CTR com cold audience e gerar "efeito indicação" em contraste com ads brandeados.

## Psicologia

- **Autoridade pessoal > autoridade institucional:** público 55+ confia em "gente como eu" mais do que em anúncio de empresa — o influencer vira ponte.
- **Prova social vívida:** rosto real + uso real quebra a barreira do "será que funciona pra mim?".

## Visual DNA

**Paleta (uso exato):**
- Fundo: varia — ambiente natural do creator (casa, academia, cozinha), NÃO studio
- Texto overlay: branco puro (#FFFFFF) com outline preto #000000 (estilo meme/UGC) ou fundo semitransparente preto
- Handle @creator: branco ou cor de destaque (amarelo Instagram #FACC15)
- Emoji/iconografia: usados livremente (estilo rede social)
- CTA: roxo/magenta Instagram (#E1306C) ou preto

**Tipografia:**
- Overlay headline: Helvetica Neue Bold / Inter Black com stroke preto de 3-5px
- Handle: Inter Medium
- Quote do creator: script humanizada (Caveat) opcional
- CTA: Inter SemiBold caixa alta

**Iluminação do creator:** natural, preferencialmente janela lateral — evitar iluminação de studio profissional. Ambiente natural do creator (não-cenografado). Produto na mão com grip casual, não "product shot".

**Fundo:** ambiente real do creator (cozinha, home gym, quarto, academia). Granulado natural da câmera do celular (sim, simular). Levemente subexposto ou com highlight de window light.

**Saturação:** naturalista a ligeiramente boosted (estilo filtro Instagram).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Foto do creator ocupando 100% da imagem como base (retrato ou meio-corpo com produto na mão)
2. Top-left: handle @creator em branco com ícone verificado opcional
3. Centro-bottom: quote curto do creator em texto overlay branco com outline preto (estilo UGC/meme)
4. Bottom-right: CTA pill-button rosa/roxo Instagram
5. Emoji decorativo opcional no canto (❤️🔥✨) para parecer comentário

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover) — RECOMENDADO:**
- Foto vertical do creator (corpo inteiro ou retrato) 100% da imagem
- Safe zones: evitar top 250px (profile bar) e bottom 250px
- Top (10-20%): handle + badge "PATROCINADO" pequeno
- Centro-meio: quote dominante do creator
- 78-90%: CTA full-width
- Elementos decorativos distribuídos

**16:9:** NÃO SUPORTADO. Formato selfie/retrato é inerentemente vertical/quadrado. Usar F131 (Best Seller Social Proof) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Brazilian influencer-style UGC ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (creator portrait layout):
- Background: realistic photo of a {CREATOR_AGE}-year-old {CREATOR_GENDER} Brazilian content creator in their natural environment ({CREATOR_ENVIRONMENT}, e.g. home kitchen with morning window light, home gym with exposed brick, living room with plants), holding {PRODUCT_HERO_VISUAL} in their hand casually at chest level, looking slightly off-camera or smiling at camera, natural lighting from window (soft side light), shot on a phone camera aesthetic with very slight grain and slightly boosted saturation, NOT studio lit
- Creator description: {CREATOR_APPEARANCE} (e.g. "Brazilian woman 58 years old with curly gray-brown hair, light makeup, wearing a casual linen blouse"), approachable and relatable, not fitness-model perfect
- Top-left: overlay text showing a small circular profile pic crop + handle "{CREATOR_HANDLE}" (e.g. @marcia.cuida) in white Inter Medium with tiny verified blue check icon next to it
- Below handle: small text "Patrocinado" or "#publi" in white semi-transparent, signifies sponsored content
- Center-bottom area: bold quote overlay "{CREATOR_QUOTE}" (e.g. "Faço uso há 3 meses e já sinto diferença no treino") in white Inter Black or Helvetica Neue Bold with 4px black stroke outline (meme/UGC style), 3-4 lines, occupies 35% of image height
- Optional small emoji decoration in corner: "❤️" or "🔥" or "✨"
- Bottom-right corner: pill-shaped CTA button in Instagram magenta #E1306C with white bold text "{CTA_TEXT}" (e.g. QUERO TAMBÉM)
- NO studio artificial polish — must feel like an authentic phone-taken photo with overlay

STYLE:
- UGC authentic feel, creator-made aesthetic, phone-camera grain
- All text elements use solid flat colors with correct spelling mandatory
- Creator appears real and approachable, not airbrushed
- Environment feels lived-in, not staged
- The product is held casually, not posed as a hero shot
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Creator face + product in hand
2. Creator quote overlay
3. @handle top-left
4. CTA button
5. Emoji decorations (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts) — RECOMENDADO

```
Replace COMPOSITION with vertical full-body creator layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): @handle + patrocinado micro-tag overlay
- Middle (15-75%): creator vertically framed, product held visibly, natural environment, phone-camera aesthetic
- Middle-lower (55-75%): creator quote overlay, large, white with black stroke
- Lower (75-90%): CTA button full-width Instagram magenta
- Emojis scattered decoratively

Everything else (creator realism, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"everyday"` | `"everyday"` / `"premium"` |
| `CREATOR_AGE` | sim | — | `"58"` |
| `CREATOR_GENDER` | sim | — | `"woman"` / `"man"` |
| `CREATOR_APPEARANCE` | sim | — | `"Brazilian woman with curly gray-brown hair, light makeup, linen blouse"` |
| `CREATOR_ENVIRONMENT` | sim | — | `"home kitchen with morning window light"` |
| `CREATOR_HANDLE` | sim | — | `"@marcia.cuida"` |
| `CREATOR_QUOTE` | sim | — | `"Faço uso há 3 meses e já sinto diferença no treino"` |
| `HEADLINE` | não | — | `"O que a Márcia está tomando"` |
| `TONE` | sim | `"authentic"` | `"authentic"` / `"casual"` / `"enthusiastic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"QUERO TAMBÉM"` | `"CONHECER A CREATINA"` |
| `ASPECT_RATIO` | sim | `"9:16"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoridade pessoal):**
```
"Comecei a Creatina Douravita há 3 meses por recomendação da minha médica.

Na primeira semana, zero. Na terceira, já tava subindo escada sem ficar ofegante. Hoje treino pesado e me recupero rápido.

Não é milagre. É rotina. E faz diferença." — Márcia, 58 anos
```

**Primary Text — Variação B (storytelling casual):**
```
Gente, acho que nunca falei disso aqui.

Há 3 meses estou tomando creatina — a da Douravita. Nunca fui adepta de suplemento, mas depois dos 55 o corpo muda e você precisa de uma ajudinha.

Tô mais disposta, treinando melhor, dormindo melhor. Recomendo.
```

**Primary Text — Variação C (indicação direta):**
```
Muita gente me perguntou qual creatina uso.

É a Douravita 300g. R$ 89 no site (link na bio). Tô há 3 meses e aprovo.

Quem for comprar, cupom MARCIA15 dá 15% off.
```

**Título do anúncio (headline):**
- A: `3 meses usando — Márcia, 58 anos`
- B: `O que a @marcia.cuida está tomando`
- C: `Indicação de quem usa`

## Variações A/B do Formato

1. **V1 — Split Before/After do Creator:** duas metades da imagem mostrando o creator antes (cansado, sem produto) e depois (disposto, com produto). Mais agressivo pra resultado.
2. **V2 — Trio de Creators:** 3 mini-fotos de diferentes creators recomendando o mesmo produto. Prova social cumulativa, ideal pra reforço de warm audience.
3. **V3 — Creator + Testimonial Card:** foto do creator à esquerda + card branco à direita com quote formal + estrelas 5/5. Mistura UGC com social proof estruturado.

## Compliance (BR)

- **CONAR Código de Ética:** posts patrocinados precisam sinalizar #publi, #patrocinado ou "em parceria com". Ausente = infração (Anúncio 5/2018).
- **LGPD:** uso de imagem e depoimento do creator exige contrato com direitos de uso explícitos.
- **CDC Art. 37:** quote do creator não pode prometer resultado não-verificável ("vai emagrecer 10kg"). Deve ser experiência pessoal genuína.
- **Meta Ads:** creators em saúde (Douravita) passam por revisão mais rigorosa — evitar claim terapêutico no quote.
- **Produto saúde:** creator NÃO pode fazer papel de profissional de saúde nem diagnosticar. Se for profissional (nutri, médico), sinalizar CRN/CRM.

## Export Specs

- Formato: JPG 90% (UGC authentic feel combina com JPG comprimido) ou PNG
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F398-{creator-handle}-{produto-slug}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Badge #publi obrigatório do CONAR (se ad pago com criador real)
- Foto real do creator (substituir render AI por foto autorizada)
- Logo da marca mini
- Ícone dentro do CTA
- URL / short link com tracking do creator
- Termos legais
- Selos ANVISA / ABNT

## Erros Comuns

1. **Ausência de #publi:** post patrocinado sem disclosure é infração CONAR e pode levar processo — sempre visível.
2. **Creator irreconhecível:** se o render gera rosto "genérico AI" sem vínculo com perfil real, perde a credibilidade. Usar foto real autorizada do creator.
3. **Quote sensacionalista:** "mudou minha vida em 7 dias" vira red flag. Preferir relatos realistas e temporais ("3 meses de uso").
