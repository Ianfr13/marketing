---
id: F433
template_version: 2.0
name: Founding Member / First 100
category: Launches & Crowdfunding
subcategory: Early-Access & Charter Launch
industry: multi
ad_type: static
angles: [exclusividade, pertencimento, early-bird, escassez-numero]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [launch, conversao-direta, community-building, prelaunch]
avoid_for: [cold-audience-impulse, flash-sale, commodity]
event_tags: [launch, early-access, charter-member, pre-sale]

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
    - { id: taboola_feed_thumbnail, reason: "Native — exclusividade promocional viola diretriz" }
    - { id: taboola_feed_square,    reason: "Native — emblema e número parecem promo, não editorial" }
    - { id: taboola_midarticle,     reason: "Native — violação idem" }
    - { id: yt_masthead,            reason: "Vertical-first, wide crop quebra layout do emblema" }
    - { id: gdn_leaderboard,        reason: "728x90 — emblema + copy não lêem em banner estreito" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res perde nuance do emblema foil" }
---

# Founding Member / First 100

Anúncio estático que convida a audiência a se tornar um dos primeiros 100 (ou N) clientes de um produto em lançamento, com benefício vitalício ou acesso antecipado. Emblema destacado com numeração escassa. Usar para lançamentos com estratégia de comunidade, programas de membro fundador e product launches com narrativa de tribo.

## Psicologia

- **Escassez numérica + status:** "primeiros 100" cria tribo fechada — pertencer confere identidade, não só produto. Mais poderoso que desconto porque compra é identitária.
- **Reciprocidade antecipada:** founding member implica que a marca reconhecerá quem entrou cedo — ativa gratidão e loyalty de longo prazo (LTV mais alto que comprador comum).

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white cremoso (#FAF7F0) ou preto sofisticado (#0D0D0D)
- Emblema/selo: dourado metálico (#C9A15C) com linhas finas em foil
- Texto principal: preto grafite (#1A1A1A) ou dourado em fundo preto
- Número "100" destacado: dourado ou bronze (#B7804A) em serif editorial
- Acento secundário: verde musgo (#4B5D3E) ou bordô (#7C2D2D) para selo alternativo

**Tipografia:**
- "FOUNDING MEMBER" tag: Caslon / Playfair Display SemiBold em small-caps letter-spacing +300
- Número "100": Didot Bold ou Playfair Italic — editorial, elegante, grande
- Body: Inter Regular
- Tag suplementar "CLUB" ou "CHARTER": DM Mono Bold uppercase

**Iluminação do produto:** soft key light a 30° vindo de cima-esquerda, iluminação editorial (estética de Vogue / Kinfolk). Shadow longa e suave: ângulo 20°, blur 50px, opacidade 20%. Efeito foil no emblema: highlight linear diagonal simulando reflexo de luz em folha dourada.

**Fundo:** textura de papel cotton sutil (noise 6%) para estética de certificado/convite. Opcional: borda dupla-linha fina emoldurando a composição (estética de convite impresso).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Emblema circular dourado no topo-centro (25% da largura) com "FOUNDING MEMBER" em arco
2. Número "100" gigante no centro em tipografia serif editorial (25% da altura)
3. Subheadline "primeiros 100 membros" logo abaixo
4. Produto hero no terço inferior, em bodegón limpo, 30% da largura
5. Benefícios em 3 linhas (ícones minimalistas + texto): "acesso vitalício", "edição numerada", "preço fundador"
6. CTA retangular dourado outline ("RESERVAR VAGA") na base
7. Contador "X / 100 restantes" pequeno abaixo do CTA

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-20%: emblema "FOUNDING MEMBER" centralizado
- 20-45%: número "100" em destaque editorial
- 45-70%: produto hero + nome do programa
- 70-85%: benefícios empilhados em 3 linhas
- 85-95%: CTA dourado
- 95-100%: contador restante

**16:9:** NÃO SUPORTADO. Emblema + número dominante exigem composição vertical/quadrada. Para exposição wide, usar F130 Gift-With-Purchase Card com recorte lateral do programa.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an elegant Founding Member launch ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, with the visual language of a charter club invitation or certificate.

COMPOSITION (horizontal layout):
- Background: {BACKGROUND_TONE} (off-white cream #FAF7F0 OR sophisticated black #0D0D0D) with subtle cotton-paper texture, 6% fine grain
- Top 15-25%: circular medallion emblem in metallic gold foil #C9A15C, diameter 25% of image width, with "FOUNDING MEMBER" text curved along the upper arc in Playfair Display SemiBold small-caps, letter-spacing +300, a central ornamental element (laurel / shield / crest), and "{BRAND_NAME}" curved along the lower arc. Emblem has a diagonal linear highlight simulating foil reflection.
- Center 25-50%: massive numeral "{MEMBER_LIMIT}" (e.g. "100") in Didot Bold or Playfair Italic, metallic gold or bronze #B7804A, occupying 25% of image height, centered, with a thin tagline below in small-caps "{MEMBER_TAGLINE}" (e.g. "primeiros 100 membros")
- Middle-lower 50-75%: photorealistic hero of {PRODUCT_HERO_VISUAL} on a soft shadow, editorial styling, single soft key light from upper-left at 30 degrees, long soft drop shadow at 20 degrees, 20% opacity, 50px blur
- Lower 75-90%: three benefit lines stacked horizontally with tiny minimalist line icons + text: "{BENEFIT_1}", "{BENEFIT_2}", "{BENEFIT_3}" — all in Inter Regular, dark text on light OR gold text on dark
- Bottom 10%: rectangular CTA button with thin gold outline (no fill), gold text "{CTA_TEXT}", and below in tiny DM Mono: "{COUNTER_TEXT}" (e.g. "37 / 100 restantes")
- Optional: double-line thin decorative border framing the whole composition

STYLE:
- Editorial invitation aesthetic — treat as a charter certificate, not a promo flyer
- Metallic foil emblem must read as real gold leaf, not flat yellow
- Product looks premium and photographed with editorial restraint (Kinfolk / Vogue)
- All text in solid flat colors, correct spelling mandatory
- Sophisticated, slow-feeling composition — opposite of a flash sale
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Gold medallion emblem
2. Numeral "{MEMBER_LIMIT}"
3. Product hero
4. Benefit lines
5. CTA button
6. Counter text (can be cropped)
7. Decorative border (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 0-20%: gold medallion emblem centered
- Middle-upper 20-45%: numeral "{MEMBER_LIMIT}" with tagline below
- Middle 45-70%: product hero centered, editorial lighting
- Lower 70-85%: three benefit lines stacked vertically
- Lower 85-95%: CTA button with gold outline
- Bottom 95-100%: counter text

Everything else (palette, lighting, typography, foil effect) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Programa Douravita Fundadores"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black creatine jar with gold foil FOUNDING MEMBER seal and embossed serial number on lid"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"luxury"` / `"minimalist"` |
| `BRAND_NAME` | sim | — | `"DOURAVITA"` |
| `MEMBER_LIMIT` | sim | `"100"` | `"100"` / `"250"` / `"500"` |
| `MEMBER_TAGLINE` | sim | `"primeiros 100 membros"` | `"charter members"` |
| `BENEFIT_1` | sim | — | `"Acesso vitalício à fórmula"` |
| `BENEFIT_2` | sim | — | `"Pote numerado e assinado"` |
| `BENEFIT_3` | sim | — | `"Preço fundador bloqueado"` |
| `BACKGROUND_TONE` | sim | `"cream"` | `"cream"` / `"sophisticated-black"` |
| `CTA_TEXT` | sim | `"RESERVAR VAGA"` | `"ENTRAR NO CLUBE"` |
| `COUNTER_TEXT` | sim | — | `"37 / 100 restantes"` |
| `TONE` | sim | `"editorial-charter"` | `"editorial-charter"` / `"founders-warm"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (charter / pertencimento):**
```
Estamos abrindo 100 vagas para Membros Fundadores da Douravita.

O que você recebe:
🏅 Pote numerado da edição zero
🔒 Preço fundador bloqueado pra sempre
📬 Acesso antecipado a todos os próximos lançamentos

Quando chegar nos 100, fecha.
```

**Primary Text — Variação B (direct / autoridade):**
```
Antes do lançamento público, 100 pessoas entram como Fundadoras.

Essas 100 pessoas vão ter um preço que ninguém mais terá, um pote que ninguém mais vai ter, e minha atenção direta no WhatsApp.

Se fizer sentido pra você, aceite o convite.
```

**Primary Text — Variação C (escassez calma):**
```
Não é promoção. É convite.

Primeiros 100 membros da Douravita entram com nome gravado na história da marca — e preço que nunca mais sobe.

37 vagas restantes.
```

**Título do anúncio (headline):**
- A: `Primeiros 100 Fundadores`
- B: `Vaga de membro fundador`
- C: `100 pessoas. Preço vitalício.`

## Variações A/B do Formato

1. **V1 — Fundo Preto Luxury:** trocar cream por preto #0D0D0D, emblema dourado mais brilhante, tipografia em off-white. Transfere para vertical luxury (joias, whisky, high-ticket).
2. **V2 — Certificado Horizontal:** layout de certificado com emblema à esquerda, número grande à direita, produto em terço inferior. Estética de diploma/patente — melhor para info-product / serviço.
3. **V3 — Membro Numerado Pessoal:** inclui espaço para nome do cliente renderizado ("Membro No. 037 — [NOME]"). Requer pós-processamento com merge de CSV, mas converte 2x em retargeting warm.

## Compliance (BR)

- **CDC + Art. 37:** "primeiros 100" precisa ser real — se vender 200 com o mesmo benefício, é enganosa. Travar estoque ou mudar benefício após os 100.
- **Meta Ads:** contador de escassez estático é aprovado; contador dinâmico que se movimenta requer video/lead ads específicos.
- **ANVISA (suplemento Douravita):** emblema "fundador" não pode implicar eficácia superior do produto — refere-se a benefício comercial (preço, acesso), não a fórmula diferenciada.

## Export Specs

- Formato: PNG (preserva detalhe do foil dourado) ou JPG 94% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F433-{produto-slug}-{member-limit}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code
- Logo da marca pequeno (rodapé)
- Legal fine print ("*consulte regulamento do programa")
- URL / short link
- Selos regulatórios (ANVISA)
- Merge dinâmico de nome do cliente (variação V3)

## Erros Comuns

1. **Emblema dourado amador:** se o foil parecer amarelo flat sem highlights, vira estética de cupom de desconto. Precisa do reflexo linear simulando foil stamping.
2. **Número pequeno:** "100" precisa dominar — se o produto é maior que o número, a proposta de valor vira "produto", não "clube exclusivo".
3. **Benefícios genéricos:** "desconto", "frete grátis", "brinde" são retail. Benefícios de fundador devem ser identitários: vitalício, numerado, acesso direto.
