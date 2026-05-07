---
id: F215
template_version: 2.0
name: Chef / Founder Portrait Card
category: Food & Beverage
subcategory: Brand Story & Authority
industry: food
ad_type: static
angles: [autoridade-humana, storytelling, autenticidade, personal-brand, heranca]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, storytelling, premium-positioning, community-building]
avoid_for: [flash-sale, bofu-urgencia, commodity, mass-market-generico]
event_tags: [dia-do-chef, aniversario-da-marca, founders-story, heritage-campaign]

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
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumb",  aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_midarticle,  name: "Taboola Mid-Article",    aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: fb_marketplace,      reason: "Marketplace é BOFU transacional — retrato editorial destoa" }
    - { id: meta_audience_network, reason: "Low-res — expressões faciais se perdem" }
    - { id: gdn_leaderboard,     reason: "728x90 — retrato não cabe" }
    - { id: gdn_mobile_banner,   reason: "320x50 — idem" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem" }
    - { id: gdn_medium_rectangle, reason: "300x250 — rosto fica pequeno demais" }
    - { id: fb_right_column,     reason: "Low-res — foto do rosto granulada" }
---

# Chef / Founder Portrait Card

Anúncio estático centrado em um retrato editorial do chef, fundador, ou artesão por trás do produto. Foto de meio-busto + citação pessoal + produto subtly presente. Tom de entrevista/perfil de revista. Usar para construir autoridade humana, storytelling de origem, e diferenciar marca de commodity genérica.

## Psicologia

- **Transferência de autoridade pessoal:** o rosto humano por trás do produto transfere credibilidade individual para o item — "quem faz isso sabe o que faz" é mais forte que "a marca X sabe o que faz".
- **Parasocial connection:** cliente conhecer "quem" cria o produto estabelece vínculo emocional que reduz sensibilidade a preço e aumenta retenção.

## Visual DNA

**Paleta (uso exato):**
- Tons editoriais — inspiração Kinfolk, Monocle, Cereal magazine
- Fundo neutro natural: creme #F5F0E8, cinza quente #D6CFC4, verde oliva escuro #4A5D41, ou off-black #1A1410
- Roupa do retratado: tons naturais (linho, denim, avental cru, jaleco branco limpo)
- Texto: branco #FFFFFF sobre fundo escuro, ou dark navy #1A1A2E sobre fundo claro
- Ausência de cores saturadas modernas — tudo em paleta sofisticada e contida

**Tipografia:**
- Citação principal: Serif editorial em itálico (Playfair Display, Canela, Didot) 32-44pt
- Nome + título: Serif Bold Regular 22-28pt
- Micro-copy (ano fundação, cidade): Small caps Sans 14-16pt
- CTA (minimal): Sans-serif fino (Inter Light ou Medium) 18-22pt

**Iluminação do retrato:** luz natural window light lateral, 80° side angle, soft mas definida. Rim light sutil. Rosto em luz dominante, fundo em sombra suave. Olhar para a câmera (confiança direta) ou ligeiramente fora (contemplativo).

**Shadow:** sombra natural do retrato, sem drop shadow artificial. Estética fotografia editorial real.

**Fundo:** contexto real do ofício — cozinha, ateliê, laboratório, padaria — em leve desfoque (f/2.8) para colocar pessoa em foco.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Retrato ocupa 60-70% da área — pessoa de meio-busto, olhar direto
2. Faixa lateral ou superior 30-40% dedicada a texto:
   - Citação em serif itálico (2-3 linhas)
   - Nome + título ("Chef Rita Lobo, fundadora")
   - Pequeno logo da marca
3. CTA opcional no rodapé ("Conheça a história") — pequeno e sutil

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Retrato ocupa top 55-70% — retrato vertical natural
- 70-88%: faixa inferior com gradient translúcido + citação + nome
- 88-92%: CTA minimal

**16:9 (wide — yt_masthead, taboola):**
- Split clássico magazine: pessoa à direita 55% (retrato vertical), texto à esquerda 45% (citação + nome stacked vertical)
- Funciona bem em Taboola (formato editorial real)

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial Chef/Founder Portrait ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

SUBJECT:
- Medium close-up portrait of {PERSON_DESCRIPTION} — detailed description of the person: age, professional context, clothing, posture
- Expression: {EXPRESSION} — e.g., confident direct gaze, contemplative looking slightly off-camera, warm soft smile
- Clothing: natural work attire — linen apron, clean chef coat, craftsperson shirt, no logos except subtle one if specified
- Hands visible partially (on counter, crossed, holding tool) to anchor the professional context

ENVIRONMENT:
- Background: {ENVIRONMENT_DESCRIPTION} — authentic workplace (their kitchen, laboratory, atelier, bakery) softly blurred f/2.8 aperture, recognizable but not distracting
- Subtle product presence: {PRODUCT_DETAIL} partly visible in scene (on counter beside them, held in hand, logo on chef coat) — not hero, just context

LIGHTING:
- Natural window light from 80-degree side angle, soft diffused
- Rim light subtle on hair/shoulder for depth
- Face in dominant light, background in gentle shadow
- Overall warm temperature (3800K-4200K), editorial magazine feel

PALETTE:
- Editorial neutrals: cream #F5F0E8, warm gray #D6CFC4, off-black #1A1410, deep olive #4A5D41
- No saturated modern colors — Kinfolk/Monocle/Cereal magazine aesthetic

COMPOSITION:
- Person occupies 60-70% of frame, medium close-up from chest-up
- Rule of thirds — person's eyes in upper third
- Shallow depth of field, precise focus on eyes

TEXT OVERLAY (elegant, integrated):
- Primary quote "{QUOTE}" in serif italic (Playfair Display or Canela style) 36pt, positioned in negative space (left or top area), white or cream color over darker background area
- Attribution "{NAME}, {TITLE}" in serif regular 22pt, placed just beneath or beside the quote
- Brand signature "{BRAND_NAME}" in small caps sans-serif 14pt, subtle corner placement
- Optional CTA "{CTA_TEXT}" small sans-serif 18pt, bottom-right

STYLE:
- Documentary photography, editorial portrait feel — NOT commercial headshot
- Authentic imperfection welcomed (flour on apron, slight blur of background)
- No stock-photo sterility
- Face is the hero, text supports
- Correct spelling mandatory on all overlay text
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Face and eyes of the person
2. Quote text
3. Name/title attribution
4. Environmental context
5. Product detail
6. Brand signature + CTA

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical editorial portrait:
- Safe zones: avoid top 250px and bottom 250px
- 5-65%: Portrait vertically framed, person's eyes at upper third
- 65-85%: Bottom gradient area with quote + name + brand
- 85-92%: Optional minimal CTA

Lighting, palette, typography identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola)

```
Replace COMPOSITION with magazine-cover horizontal split:
- Right 55%: Vertical portrait of person (eyes on upper third of frame)
- Left 45%: Negative space with stacked vertically —
  - Quote in serif italic 40pt
  - Attribution line
  - Brand signature small
  - Optional CTA at bottom

Subtle vertical divider subtle, tone of editorial typography layout.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Padaria São Jorge"` |
| `PRODUCT_CATEGORY` | sim | — | `"food-artisan"` (bakery/coffee/restaurant/supplement/craft-spirit) |
| `PRODUCT_STYLE` | sim | `"editorial-warm"` | `"editorial-warm"` / `"clinical-precise"` / `"rustic-traditional"` |
| `PERSON_DESCRIPTION` | sim | — | `"Brazilian man in his 50s, salt-and-pepper beard, wearing clean white chef coat with rolled sleeves"` |
| `EXPRESSION` | sim | — | `"confident direct gaze into camera, calm and warm"` |
| `ENVIRONMENT_DESCRIPTION` | sim | — | `"artisan bakery with copper oven in soft focus background, flour-dusted wooden counter"` |
| `PRODUCT_DETAIL` | sim | — | `"sourdough boule resting on counter beside him, subtle logo on apron"` |
| `QUOTE` | sim | — | `"Fermentação é tempo. Tempo não se acelera."` |
| `NAME` | sim | — | `"Chef Ricardo Mendes"` |
| `TITLE` | sim | — | `"Fundador — Padaria São Jorge, desde 2008"` |
| `CTA_TEXT` | não | `"Conheça a história"` | `"Ver linha completa"` / `"Receber receitas"` |
| `TONE` | sim | `"editorial-warm"` | `"editorial-warm"` / `"reflective"` / `"intense-focused"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (história pessoal):**
```
Ian Francio começou a Douravita depois de anos tentando entender por que o mercado brasileiro de suplementos era tão opaco.

A resposta veio virando fornecedor: a gente monta a marca do zero, em Fortaleza, com laudo lote a lote e preço honesto.

"Suplemento não é promessa. É rotina — e rotina precisa ser honesta."

Conhece a filosofia.
```

**Primary Text — Variação B (autoridade de ofício):**
```
Quem faz as marcas de suplemento que você compra?

Na maioria das vezes, ninguém. É um escritório terceirizando pra fábrica chinesa.

A Douravita é diferente: laboratório próprio, fundador ativo no dia a dia, lote testado antes de sair.

Vale a pena conhecer a pessoa por trás.
```

**Primary Text — Variação C (direta):**
```
"Suplemento não é promessa. É rotina."

— Ian Francio, fundador Douravita.
```

**Título do anúncio (headline):**
- A: `Conheça a Douravita por dentro`
- B: `A filosofia por trás da marca`
- C: `Suplemento honesto, feito em Fortaleza`

## Variações A/B do Formato

1. **V1 — Retrato em Ação:** em vez de pose estática, pessoa em movimento/trabalhando (mãos amassando, mexendo panela, operando máquina). Mais dinâmico, menos corporate.
2. **V2 — Dupla (Co-fundadores):** retrato com 2 pessoas juntas — fundador + chef, parceiros, pai/filho. Útil quando narrativa de parceria é forte.
3. **V3 — Retrato + Cena Produto:** split em 2 fotos — retrato à esquerda, foto do produto em uso à direita. Narrativa em 1 imagem. Ideal para bofu-edge.

## Compliance (BR)

- **Direito de imagem:** se o retratado é empregado, precisa de termo de autorização de uso de imagem. Se é fundador/público, costuma ser contrato simples. Nunca usar IA para gerar rosto realista atribuído a pessoa real sem autorização.
- **Meta Ads:** ok para uso. Ads com retrato humano bem executados tendem a ter CPC menor (algoritmo favorece).
- **Produto saúde (Douravita):** se o fundador é figura técnica (médico, nutricionista, farmacêutico), pode citar credencial mas não pode fazer claim médico específico ("fórmula que cura X"). Manter linguagem de filosofia/processo.

## Export Specs

- Formato: JPG 92% (fotos retrato comprimem bem em JPG) ou PNG se texto overlay proeminente
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F215-{marca-slug}-{retratado-slug}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Foto real do fundador/chef (modelo IA pode ser rejeitado por audiência que pesquisa — sempre substituir por foto autêntica na entrega final)
- Logo oficial da marca
- Assinatura manuscrita (se aplicável) — elevada sensação editorial
- QR code discreto
- URL / short link
- Selo de ano de fundação em fonte clássica

## Erros Comuns

1. **Rosto IA genérico/uncanny:** modelo gera rosto "genérico bonito" que audiência reconhece como AI-generated. Para entrega final, substituir pela foto real do fundador. Usar o prompt só para mockup de layout.
2. **Quote piegas:** "Seguir o sonho", "acreditar em você" → som genérico motivacional. Quote precisa ser específica ao ofício, com perspectiva real ("fermentação é tempo, tempo não se acelera").
3. **Produto muito vistoso:** se o produto ocupa 30%+ do frame, vira ad comercial. Manter produto subtle, como contexto — a pessoa é o herói.
