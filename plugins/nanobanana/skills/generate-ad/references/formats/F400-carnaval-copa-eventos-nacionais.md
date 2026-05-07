---
id: F400
template_version: 2.0
name: Carnaval / Copa / Eventos Nacionais
category: Brasil & LATAM
subcategory: National Events / Cultural Moments
industry: multi
ad_type: static
angles: [contextualizacao-cultural, relevancia-sazonal, identificacao, urgencia-evento]
funnel_stages: [tofu, mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [campanha-sazonal, audiencia-brasileira, pico-cultural, brand-awareness]
avoid_for: [audiencia-internacional, b2b-enterprise, produto-desconexo-cultural]
event_tags: [carnaval, copa-do-mundo, copa-america, olimpiadas, festa-junina, sao-joao, independencia-brasil]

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
    - { id: taboola_feed_thumbnail, reason: "Native — temática festiva agressiva viola editorial" }
    - { id: taboola_midarticle,     reason: "Native — parece promocional de evento, não content" }
    - { id: yt_masthead,            reason: "16:9 — decoração cultural + produto não equilibram" }
    - { id: gdn_leaderboard,        reason: "728x90 — ornamentos culturais não cabem" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: fb_right_column,        reason: "Low-res — detalhes culturais ilegíveis" }
---

# Carnaval / Copa / Eventos Nacionais

Anúncio estático vinculado a eventos culturais brasileiros específicos (Carnaval, Copa do Mundo/América, Olimpíadas, Festa Junina, 7 de Setembro), com decoração visual temática e copy que conecta o produto ao momento cultural. Usar para pico de relevância em momentos nacionais, brand awareness sazonal e afinidade cultural.

## Psicologia

- **Saliência contextual:** durante um evento nacional, o cérebro do consumidor está em modo "alerta cultural" — ads que se encaixam no tema têm atenção amplificada.
- **Pertencimento tribal:** cores de time, decoração de Carnaval ou bandeirinhas juninas sinalizam "fazemos parte da mesma tribo" — gera afinidade imediata.

## Visual DNA

**Paleta (uso exato — varia por evento):**
- **Carnaval:** multicolor vibrante — roxo (#A855F7) + magenta (#EC4899) + amarelo (#FACC15) + verde (#10B981) + laranja (#F97316)
- **Copa do Mundo / Seleção:** amarelo canário (#FFDF00) + verde Brasil (#009C3B) + azul marinho (#002776) + branco
- **Olimpíadas:** multicolor olímpico (azul #0085C7, amarelo #F4C300, preto, verde #009E52, vermelho #DF0024)
- **Festa Junina:** vermelho (#DC2626) + branco (#FFFFFF) + madeira (#78350F) + amarelo forte (#EAB308)
- **7 de Setembro:** verde-amarelo nacional + azul-marinho
- Texto principal: branco ou preto antracite conforme contraste com paleta do evento

**Tipografia:**
- Headline: Montserrat Black caixa alta, frequentemente com rotação leve para energia festiva
- Destaque evento: tipografia temática (script para Carnaval, display bold para Copa)
- Body/CTA: Inter SemiBold

**Iluminação do produto:** key light hard a 45° com rim light saturado na cor do evento (rim roxo para Carnaval, rim verde-amarelo para Copa). Drop shadow: ângulo 45°, blur 30px, preto 35%.

**Fundo:** decoração temática flat espalhada — confetes coloridos (Carnaval), bandeirinhas (Festa Junina/Copa), contornos de bola de futebol (Copa), máscaras (Carnaval). 6% noise. Pode incluir elemento de arquitetura tropical (sambódromo estilizado, arco de São João).

**Saturação:** alta — eventos nacionais pedem energia visual.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top (12%): nome do evento "CARNAVAL 2026" ou "VAI BRASIL!" em tipografia temática
2. Centro-esquerda: produto hero (35% da largura) com rim light temático
3. Centro-direita: copy conectando produto ao evento ("Energia pra aguentar os 4 dias de folia")
4. Ornamentos flat do evento espalhados nos cantos (confetes, bandeirinhas, etc.)
5. Selo temático opcional (ex: "ESPECIAL COPA")
6. CTA base: "VER OFERTA" ou "GARANTIR O MEU"
7. Micro-texto: "Disponível durante [evento]"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px / bottom 250px
- Top (10-20%): Nome do evento + ornamentos laterais
- 20-55%: Produto hero centralizado com rim light temático
- 55-78%: Copy de conexão ao evento dominante
- 78-90%: CTA full-width
- 90-100%: Disponibilidade + ornamentos

**16:9:** NÃO SUPORTADO. Decoração temática + produto + copy precisam de formato quadrado/vertical. Usar F396 (Sazonal BR) adaptado para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Brazilian national event themed ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} themed for {EVENT_NAME}.

COMPOSITION (horizontal layout):
- Background: saturated {PRIMARY_COLOR} gradient themed for {EVENT_NAME} (see palette per event) with 6% film grain texture, decorative flat cultural ornaments scattered: {EVENT_ORNAMENTS} (e.g. colorful confetti and carnival masks for Carnaval, yellow-and-green flag streamers and soccer ball silhouettes for Copa, red-and-white paper bunting flags and corn illustrations for Festa Junina, Olympic rings silhouette for Olimpíadas), ornaments positioned in corners at 40% opacity
- Top strip (12% of image height): bold event banner "{EVENT_DISPLAY_NAME}" (e.g. "CARNAVAL 2026 DOURAVITA" / "BRASIL NA COPA") in massive ultra-bold display type, {ACCENT_COLOR} with contrasting text, slight rotation for festive energy
- Center-left (35% width): photorealistic hero shot of {PRODUCT_HERO_VISUAL}, studio lighting with hard key light from top-left at 45 degrees, rim light in {ACCENT_COLOR} on the opposite side reinforcing the event mood, drop shadow beneath at 45 degrees with 35% opacity blur
- Center-right: connecting copy "{EVENT_COPY}" (e.g. "ENERGIA PRA AGUENTAR\nOS 4 DIAS DE FOLIA" for Carnaval, "FORÇA PARA TORCER\nE TREINAR" for Copa) in bold white or {TEXT_COLOR} uppercase, Montserrat Black, 2-3 stacked lines, occupying 30% of image height
- Optional event-specific decorative icon near the product (small soccer ball, carnival mask, tiny Brazilian flag, paper lantern) rendered flat
- Top-left: small event badge "{EVENT_BADGE}" (e.g. "ESPECIAL CARNAVAL" / "EDIÇÃO COPA")
- Bottom center: {CTA_COLOR} rectangular CTA button with bold white text "{CTA_TEXT}" (e.g. GARANTIR O MEU / VER OFERTA CARNAVAL)
- Thin bottom strip: small text "Disponível até {EVENT_END_DATE}"

STYLE:
- Vibrant, festive, culturally Brazilian aesthetic, scroll-stopping energy
- All text elements use solid flat colors with correct spelling mandatory
- Only the product has photographic lighting — all UI elements are flat
- Decorative ornaments are flat illustrations, not photorealistic
- Palette and ornaments strictly follow the event theme
- Feels authentically Brazilian, high energy, context-relevant
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Event banner + theme
2. Product hero
3. Connecting copy
4. CTA
5. Event badge
6. Decorative ornaments (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): event banner + badge
- Middle-upper (20-55%): product hero centered with rim light themed to event
- Middle-lower (55-78%): connecting copy dominant centered
- Lower (78-90%): CTA button full-width
- Bottom strip: availability microtext
- Ornaments scattered in margins at low opacity

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"everyday"` |
| `EVENT_NAME` | sim | — | `"carnaval"` / `"copa-do-mundo"` / `"festa-junina"` |
| `EVENT_DISPLAY_NAME` | sim | — | `"CARNAVAL 2026"` / `"BRASIL NA COPA"` |
| `EVENT_BADGE` | sim | — | `"ESPECIAL CARNAVAL"` / `"EDIÇÃO COPA"` |
| `EVENT_ORNAMENTS` | sim | — | `"confetti e máscaras coloridas"` / `"bandeirinhas verde-amarelas"` |
| `EVENT_COPY` | sim | — | `"ENERGIA PRA\nFOLIA DE 4 DIAS"` |
| `EVENT_END_DATE` | sim | — | `"17/02"` |
| `PRIMARY_COLOR` | sim | — | `"#A855F7"` (Carnaval) / `"#FFDF00"` (Copa) |
| `ACCENT_COLOR` | sim | — | `"#FACC15"` / `"#009C3B"` |
| `TEXT_COLOR` | sim | — | `"#FFFFFF"` / `"#111111"` |
| `CTA_COLOR` | sim | — | `"#000000"` / `"#009C3B"` |
| `TONE` | sim | `"festive"` | `"festive"` / `"energetic"` / `"proud"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"GARANTIR O MEU"` | `"VER OFERTA CARNAVAL"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (Copa):**
```
Brasil na Copa. Douravita no seu treino. 🇧🇷

Enquanto a Seleção briga pelo hexa, você cuida do seu corpo pra chegar no próximo Mundial do seu lado.

✅ Creatina 300g com 15% OFF Edição Copa
✅ Frete grátis
✅ Válido até 18/07
```

**Primary Text — Variação B (Carnaval):**
```
4 dias de folia exigem energia de verdade. 💃🏽

Nosso combo Carnaval:
🔥 Creatina 300g
💊 Multivitamínico 60 caps
💧 Eletrólito 20 sachês

Tudo por R$ 179 (de R$ 267) até 17/02.

Curta a folia, cuide do corpo.
```

**Primary Text — Variação C (Festa Junina):**
```
Quadrilha, forró, canjica e... creatina?

Sim. Porque cuidar do corpo não tira a graça do São João.

Douravita com 15% OFF durante a Festa Junina. Cupom SAOJOAO15.
```

**Título do anúncio (headline):**
- A: `15% OFF Edição Copa do Mundo`
- B: `Combo Carnaval Douravita R$ 179`
- C: `Cupom SAOJOAO15 — válido até 30/06`

## Variações A/B do Formato

1. **V1 — Seleção Tricolor (Copa específico):** troque fundo amarelo por split vertical verde-amarelo-azul (cores da bandeira) com bola de futebol como elemento hero ao lado do produto.
2. **V2 — Bloco de Carnaval (tipográfico):** fundo predominantemente roxo/magenta com tipografia manuscrita grande simulando "bloquinho" tradicional. Usar para warm audience jovem.
3. **V3 — Brasileirão/Regional:** adapte para eventos regionais (Festas de Parintins, Oktoberfest Blumenau) substituindo paleta e ornamentos mas mantendo o layout. Serve pra campanhas geolocalizadas.

## Compliance (BR)

- **FIFA / CBF:** uso não-autorizado de logos (mascote, copa, seleção) gera notificação jurídica. Usar apenas "cores do Brasil" genéricas, não marcas registradas da FIFA/CBF.
- **INPI:** palavras como "Copa do Mundo", "Carnaval de Salvador", "São João de Campina Grande" podem ter proteção marcária — consultar antes de campanha grande.
- **CDC Art. 37:** promoção sazonal com desconto real. "Edição Copa" sem diferenciar nada no produto é inócuo; usar com desconto/kit real.
- **Meta Ads:** aprovação estável desde que não use marcas de esporte registradas sem autorização.
- **Produto saúde (Douravita):** claim no evento/promoção, nunca combinar efeito terapêutico com tema festivo ("te dá energia de atleta" é off-limits).

## Export Specs

- Formato: PNG (preferido) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F400-{produto-slug}-{evento}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Decorações culturais precisas (bandeirinhas de São João, máscara carnavalesca) — IA frequentemente faz "versão simplificada" imprecisa
- Logo da marca em miniatura
- Ícone dentro do CTA
- Cupom code em destaque
- Termos legais ("*válido de DD/MM a DD/MM ou enquanto durar estoque")
- URL / short link
- Selos ANVISA / ABNT

## Erros Comuns

1. **Uso de marcas protegidas FIFA/CBF:** inserir mascote oficial ou taça da copa sem licença = notificação extrajudicial. Ficar em "cores do Brasil" e ornamentos genéricos.
2. **Conexão forçada entre produto e evento:** vender planilha de Excel com tema de Carnaval soa ridículo. Só usar este formato se existe vínculo natural (energia/folia, torcida/esforço, rotina/feriado).
3. **Rodar depois do evento acabar:** ad "Especial Copa" rodando em agosto quebra credibilidade — sempre pausar a campanha no dia final do evento.
