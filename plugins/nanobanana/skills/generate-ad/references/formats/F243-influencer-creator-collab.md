---
id: F243
template_version: 2.0
name: Influencer / Creator Collab
category: E-Commerce & DTC
subcategory: Creator Partnerships
industry: multi
ad_type: static
angles: [social-proof, authority, parasocial-trust, launch]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [creator-launch, brand-awareness, community-activation, niche-penetration]
avoid_for: [b2b-enterprise, ultra-premium-silent-brands, mass-mainstream]
event_tags: [creator-launch, collab-drop, content-partnership]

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
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Foto de pessoa com branding viola Taboola native" }
    - { id: taboola_feed_square,    reason: "Idem" }
    - { id: taboola_midarticle,     reason: "Idem" }
    - { id: yt_masthead,            reason: "16:9 não encaixa retrato vertical do creator" }
    - { id: fb_marketplace,         reason: "Marketplace é transacional puro, não partnerships" }
    - { id: fb_right_column,        reason: "Low-res destrói rosto do creator" }
    - { id: gdn_leaderboard,        reason: "728x90 — retrato + produto + texto impossível" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
---

# Influencer / Creator Collab

Anúncio estático que anuncia **parceria/colaboração entre marca e creator** — o creator segura, usa ou recomenda o produto, com seu @handle e marca dupla visíveis. Transfere credibilidade parasocial do creator para a marca. Usado em drops de produto co-assinado, seeding de campanha, ou endorsement em categoria de nicho (fitness, skincare, saúde 55+).

## Psicologia

- **Transferência de credibilidade parasocial:** seguidor confia no creator como "amigo", e compra a recomendação com muito menos atrito que ad tradicional.
- **Status + Autoridade:** ao se associar a um creator respeitado no nicho, a marca herda o ethos — "se X usa, deve ser bom".

## Visual DNA

**Paleta (uso exato):**
- Fundo: neutro quente (#F4E8D4 creme) ou escuro editorial (#1A1A1A) — depende do branding do creator
- Retrato do creator: cor natural preservada, pele natural visível
- Accent: cor da marca (#D4A574 dourado) ou cor de destaque do creator
- Texto principal: branco (#FFFFFF) sobre escuro / grafite (#2A2A2A) sobre claro
- Selo de colab: pill preto (#1A1A1A) com texto branco OU duplo selo com cores das duas marcas

**Tipografia:**
- Nome do creator (@handle): sans-serif bold (Inter Bold, SF Pro Bold) — feel nativo de rede social
- Headline/quote: serif editorial (Cormorant, Playfair) em italic — feel de depoimento
- Tag "COLAB": sans-serif caps bold (Montserrat Black)
- Credits/disclaimer: Inter Regular small

**Iluminação:** retrato do creator com **natural editorial light** — lateral a 30-45°, soft fill. Feel cinematográfico mas não glamour-glossy. Sombras projetadas no produto (quando separado do creator): ângulo 45°, blur 25px, opacidade 30%.

**Fundo:** ambiente natural (casa do creator, estúdio, espaço de trabalho) OU backdrop neutro editorial. Props mínimos — o creator É o prop principal.

**Saturação:** pele natural, roupa do creator em cor fiel (importante pro fit com brand do creator), fundo levemente dessaturado -5.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Retrato do creator à esquerda-centro (50% largura) — meio-corpo, segurando ou ao lado do produto
2. Texto à direita (50% largura):
   - Tag "COLAB" ou "EM PARCERIA COM" no topo
   - @handle + nome do creator em bold grande
   - Quote curta do creator em italic (1-2 linhas)
   - Linha horizontal fina separadora
   - Logo da marca pequeno no rodapé direito
3. Produto visível nas mãos do creator OU ao lado
4. Signature/assinatura manuscrita do creator sobreposta (opcional, vibe íntima)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-15%: Tag "COLAB" + @handle
- 15-75%: Retrato do creator em corpo inteiro ou 3/4, segurando o produto, luz editorial
- 75-85%: Quote italic + nome completo
- 85-95%: Duplo logo (creator × marca) + tag de drop

**16:9:** NÃO SUPORTADO. Retrato do creator precisa verticalidade. Wide distorce enquadramento e reduz impacto do rosto. Usar F244 (Press/As Seen In) para endossos em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial influencer-collab static ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME} × {CREATOR_HANDLE}, featuring {CREATOR_DESCRIPTION} with {PRODUCT_NAME}.

COMPOSITION (horizontal creator + text layout):
- Background: {BACKGROUND_SETTING} ({BACKGROUND_COLOR_HEX}) with {BACKGROUND_TEXTURE_DETAIL}, natural editorial lighting
- Left half (50% width): photorealistic portrait of {CREATOR_DESCRIPTION}, half-body or 3/4 framing, natural editorial side light from 30-45 degrees, {CREATOR_POSE} holding or near {PRODUCT_HERO_VISUAL}, genuine expression (confident warm smile / focused / reflective), skin natural with visible pores, wardrobe: {CREATOR_WARDROBE}
- Product placement: in creator's hands / on table beside them / displayed naturally, soft shadow below product (45 deg, blur 25px, 30% opacity)
- Right half (50% width): text block aligned with creator's gaze level:
  - Top: small tag "COLAB" or "EM PARCERIA COM" in Montserrat Black caps 14pt, {ACCENT_HEX}
  - Large: "@{CREATOR_HANDLE}" in Inter Bold 48pt, {TEXT_COLOR}
  - Below handle: creator's full name "{CREATOR_FULL_NAME}" in Inter Regular 18pt, gray #6B6B6B
  - Thin horizontal separator line 1px {ACCENT_HEX}
  - Pull quote: "{CREATOR_QUOTE}" in Cormorant Italic 26pt, {TEXT_COLOR}, 2 lines max, with open and close quote marks
  - Optional: handwritten-style signature of creator below quote, {ACCENT_HEX}
- Bottom-right: {BRAND_NAME} wordmark small × creator's personal mark (if any) — dual branding
- Bottom edge: tiny micro-tag "#{COLLAB_TAG}" in mono small

STYLE:
- Editorial creator-collab aesthetic, premium magazine partnership feel
- Portrait has natural cinematic light — NOT influencer-glamour-glossy
- Creator looks authentic, not stiff — captured in a candid aware moment
- Typography balances trust (creator's name bold) with authority (brand wordmark)
- All text solid flat color, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Creator portrait
2. Product in frame
3. Creator handle (@) large
4. Quote
5. Brand wordmark
6. Collab tag
7. Signature (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical creator portrait:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-15%): "COLAB" tag + "@{CREATOR_HANDLE}" small
- Main (15-75%): Full vertical 3/4 or full-body portrait of creator with product, natural editorial light
- Mid (75-85%): Pull quote centered italic + creator full name below
- Bottom (85-95%): Dual branding (brand wordmark × creator mark) + collab tag

Everything else (light, typography, style) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `CREATOR_HANDLE` | sim | — | `"drasandrapanizza"` |
| `CREATOR_FULL_NAME` | sim | — | `"Dra. Sandra Panizza"` |
| `CREATOR_DESCRIPTION` | sim | — | `"Brazilian woman doctor age 58, natural gray-streaked hair, professional but warm expression"` |
| `CREATOR_POSE` | sim | — | `"seated casually, holding the supplement jar in one hand, relaxed confident posture"` |
| `CREATOR_WARDROBE` | sim | — | `"soft cream cashmere sweater, minimal gold chain"` |
| `CREATOR_QUOTE` | sim | — | `"Depois dos 50, creatina é o suplemento que eu não abro mão — e a da Douravita é a que recomendo."` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, premium supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"natural"` / `"editorial"` |
| `BACKGROUND_SETTING` | sim | — | `"soft editorial cream studio backdrop"` / `"creator's home office with warm natural window light"` |
| `BACKGROUND_COLOR_HEX` | sim | `"#F4E8D4"` | `"#F4E8D4"` / `"#1A1A1A"` |
| `BACKGROUND_TEXTURE_DETAIL` | sim | — | `"seamless paper with subtle 3% grain"` / `"blurred bookshelves in background"` |
| `TEXT_COLOR` | sim | `"#2A2A2A"` | `"#2A2A2A"` / `"#FFFFFF"` |
| `ACCENT_HEX` | sim | `"#D4A574"` | `"#D4A574"` / `"#2F4F3A"` |
| `COLLAB_TAG` | sim | — | `"DOURAVITAxSANDRA"` |
| `TONE` | sim | `"trust-editorial"` | `"trust-editorial"` / `"warm-candid"` / `"premium-endorsement"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (endorsement direto):**
```
Colab que a gente queria há tempo. 🤎

A Dra. Sandra Panizza (@drasandrapanizza) — geriatra referência em envelhecimento ativo — agora assina a recomendação da nossa linha Douravita Creatina.

"Depois dos 50, creatina é o suplemento que eu não abro mão."

Link na bio pra linha recomendada por ela.
```

**Primary Text — Variação B (educativa):**
```
Quem trabalha com pacientes 55+ sabe: sarcopenia e perda de massa muscular viram assunto cedo.

A Dra. Sandra explica por que creatina é o 1º suplemento a entrar na rotina — e escolheu a Douravita pela pureza Creapure® e dose correta.

Assiste o vídeo dela completo na bio.
```

**Primary Text — Variação C (lançamento):**
```
Hoje marca um antes e depois: Douravita × @drasandrapanizza. 

Uma das maiores referências em longevidade ativa do Brasil agora está oficialmente no nosso time de curadoria.

Linha selecionada por ela: creatina + multivitamínico + magnésio. 15% OFF no kit.
```

**Título do anúncio (headline):**
- A: `Dra. Sandra × Douravita`
- B: `Colab oficial com Dra. Sandra`
- C: `A creatina que a geriatra recomenda`

## Variações A/B do Formato

1. **V1 — Tweet/Quote Card:** substituir retrato fotográfico por card tipo tweet com foto circular do creator + quote destacado grande + assinatura manuscrita. Menos produção, replica formato Twitter.
2. **V2 — Dual Portrait (Creator + Fundador):** dividir imagem em duas colunas com retrato do creator e retrato do CEO/fundador da marca lado-a-lado, como parceria de iguais. Ótimo para launch de colab profunda.
3. **V3 — Ação/Bastidor:** creator capturado em ação real (cozinhando, treinando, atendendo paciente) usando o produto — menos retrato posado, mais documentário. Feel mais autêntico.

## Compliance (BR)

- **CDC + CONAR Dec. 103/2021 (publicidade digital):** ad com creator DEVE sinalizar claramente que é publicidade — tag "publi" ou "colab paga" na legenda, NUNCA só na imagem. Sem isso, CONAR pune.
- **Meta Ads:** parcerias precisam ser declaradas via "Paid Partnership" no IG (tag oficial). Ad sem tag pode ser pausado.
- **ANVISA (Douravita):** se creator é profissional de saúde (médico, nutri), recomendação precisa seguir CFM/CFN — evitar claim direto de prescrição, preferir "incluo na minha rotina".
- **LGPD + Direito de imagem:** contrato escrito com creator especificando uso, período, plataformas. Sem isso, risco jurídico alto.

## Export Specs

- Formato: PNG (preserva detalhe de pele do retrato + tipografia fina) ou JPG 95%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F243-{marca-slug}-x-{creator-handle}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos:
- Logo vetorial da marca + logo/marca do creator (inserir vetores oficiais)
- Tag "Paid Partnership" do IG (tag de plataforma, não design)
- Assinatura manuscrita real do creator (scan real ou vetorizar — modelo inventa)
- Registro profissional (CRM, CRN) se for profissional de saúde
- URL / landing page
- CTA button com seta/ícone

## Erros Comuns

1. **Creator genérico/sem personalidade:** se o retrato poderia ser de qualquer "mulher 50+", o ad perde o efeito parasocial. Wardrobe, expressão, ambiente devem refletir quem o creator É.
2. **Quote vaga ou exagerada:** "Mudou minha vida" soa pago e falso. Quote específica, técnica, com texto de profissional, converte muito mais.
3. **Brand domina creator:** logo/wordmark da marca maior que o creator no layout inverte a hierarquia. O creator é o herói no collab — senão não há transferência de confiança.
