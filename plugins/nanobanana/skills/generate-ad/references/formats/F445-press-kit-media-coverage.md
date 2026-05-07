---
id: F445
template_version: 2.0
name: Press Kit / Media Coverage
category: Social Proof & Authority
subcategory: PR & Media
industry: multi
ad_type: static
angles: [autoridade, social-proof, endosso-midia, credibilidade]
funnel_stages: [mofu, bofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [brand-awareness, authority-building, objection-handling, mofu-conversion]
avoid_for: [impulse-buyers, cold-product, premium-luxo-extremo]
event_tags: [pr-feature, media-push, milestone]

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
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumb",  aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_midarticle,  name: "Taboola Mid-Article",    aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
  unsupported:
    - { id: gdn_leaderboard,        reason: "728x90 — logos dos veículos ficam ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para logos + citação" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — logos de mídia borram" }
    - { id: taboola_feed_square,    reason: "1:1 native redunda com feed, baixo ROI" }
---

# Press Kit / Media Coverage

Anúncio estático que expõe uma citação editorial + logos dos veículos de imprensa que cobriram a marca (Exame, Forbes, G1, Veja, etc.). Usa autoridade emprestada da mídia para validar credibilidade. Usar para brand awareness com comprovação, reduzir objeção de audiência cold, celebrar milestone de PR.

## Psicologia

- **Autoridade transferida:** o cérebro atribui à marca a credibilidade dos veículos conhecidos (halo effect).
- **Prova de consenso:** múltiplos logos criam "todo mundo está falando" — reduz percepção de novidade arriscada.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco puro (#FFFFFF) ou cinza-jornal (#F3F4F6) — tom editorial
- Texto principal: preto absoluto (#000000)
- Destaque/aspas: cor-marca (para Douravita: #0A2540 azul-noite)
- Logos da imprensa: monocromáticos preto (#000000) a 100% opacidade
- CTA: preto sólido com texto branco ou cor-marca

**Tipografia:**
- Citação: serif editorial (Playfair Display / Canela / Tiempos Headline) itálico 32-40pt
- Atribuição: Inter Medium 18-20pt
- Headline secundária: Montserrat Bold
- CTA: Inter Bold

**Iluminação do produto (se houver):** key light soft 45° top, fill 50%, **editorial shadow** suave (blur 30px, 20% opacidade). Produto usado como elemento secundário, não hero.

**Fundo:** solid color chapado, zero noise, para comunicar "artigo impresso / tear-sheet de revista".

**Saturação:** tudo em preto e branco exceto aspas gigantes ou elemento-marca — reforça tom "jornalístico sério".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Aspas gigantes decorativas top-left em cor-marca (2x o tamanho do texto)
2. Citação editorial em serif itálico, centralizada, max 20 palavras
3. Atribuição abaixo da citação: "— {SOURCE_NAME}, {DATE}"
4. Linha divisória fina horizontal
5. Grid de 4-6 logos de veículos de imprensa em escala de cinza, igualmente espaçados
6. Headline "COMO VISTO EM" acima do grid de logos em Inter Bold pequeno caixa alta
7. CTA retangular base-central (opcional — alguns PR ads não usam CTA)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: Aspas gigantes + começo da citação
- 25-55%: Citação editorial completa centralizada
- 55-65%: Atribuição + linha divisória
- 65-85%: Grid de logos 2 colunas x 3 linhas
- 85-95%: CTA (opcional)

**16:9 (wide — taboola, yt_masthead):**
- Esquerda 50%: Citação + atribuição em serif editorial
- Direita 50%: Grid horizontal de logos 3 colunas x 2 linhas
- Funciona bem em masthead por ser low-key e editorial

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial Press Kit / Media Coverage ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: pure white #FFFFFF (or subtle newsprint gray #F3F4F6 if premium tone), completely flat, zero noise, editorial feel
- Top-left: oversized decorative opening quotation mark in {BRAND_ACCENT_COLOR}, approximately 200pt size, serif style
- Center: editorial quote "{QUOTE_TEXT}" in Playfair Display italic black, centered alignment, max 20 words, tight leading, hierarchy clear
- Just below quote: attribution "— {SOURCE_NAME}, {PUBLICATION_DATE}" in Inter Medium dark gray, normal case
- Thin horizontal black 1px divider line, centered, 60% width
- Above divider: small uppercase label "COMO VISTO EM" in Inter Bold dark gray, letter-spacing wide
- Below divider: grid of {LOGO_COUNT} recognizable Brazilian media outlet logos (e.g. "Exame, G1, Forbes Brasil, Veja, Folha, Época"), rendered in solid black 100% opacity, equal size and spacing, arranged in single row or 2×3 grid
- Bottom center (optional): solid black CTA button with white Inter Bold text "{CTA_TEXT}"

STYLE:
- Editorial tear-sheet aesthetic, newspaper / magazine spread quality, restrained and credible
- Zero photographic elements — this is a pure typographic + logo composition
- All text and logos use solid flat colors with correct spelling mandatory
- Feels like a pull-quote box from a serious publication, not a banner ad
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Editorial quote
2. Attribution
3. "COMO VISTO EM" label + logo grid
4. Decorative quotation mark
5. CTA

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-30%): Oversized quotation mark + opening line of quote
- Middle-upper (30-55%): Rest of quote in Playfair Display italic, centered
- Middle (55-65%): Attribution line + horizontal divider
- Middle-lower (65-85%): "COMO VISTO EM" label + logo grid in 2 columns × 3 rows
- Lower (85-95%): CTA button (optional)

Everything else (style, palette, typography rules) identical to base.
```

### Override 16:9 (Wide — Taboola, YT Masthead)

```
Replace COMPOSITION with horizontal editorial split:
- Left 50%: Oversized quote mark + quote + attribution, left-aligned, serif italic
- Right 50%: Logo grid in 3 columns × 2 rows, horizontal arrangement
- Top-right: "COMO VISTO EM" label
- Bottom-right: CTA button (small, minimal)

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/tech/finance/beauty) |
| `PRODUCT_STYLE` | sim | — | `"editorial-authority"` (editorial-authority/minimalist-premium) |
| `QUOTE_TEXT` | sim | — | `"A Douravita está redefinindo suplementação premium para a longevidade brasileira."` |
| `SOURCE_NAME` | sim | — | `"Exame"` / `"Forbes Brasil"` |
| `PUBLICATION_DATE` | sim | — | `"Março 2026"` |
| `LOGO_COUNT` | sim | `"5"` | `"4"` / `"5"` / `"6"` |
| `BRAND_ACCENT_COLOR` | sim | `"#0A2540"` | `"#0A2540"` / `"#E94560"` |
| `CTA_TEXT` | não | `"LEIA NA ÍNTEGRA"` | `"CONHECER A MARCA"` / `"SAIBA MAIS"` |
| `TONE` | sim | `"editorial-authority"` | `"editorial-authority"` / `"newsroom"` / `"magazine"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (orgulho + chamado):**
```
A Exame falou sobre a gente. 📰

"A Douravita está redefinindo suplementação premium para a longevidade brasileira."

Este é o jeito Douravita: suplementos testados, formulados por médicos brasileiros, pensados para quem passou dos 55 e quer viver melhor — não só mais.

Leia a matéria completa no nosso site.
```

**Primary Text — Variação B (social proof direto):**
```
Exame, G1, Forbes Brasil, Veja Saúde.

Quando a imprensa começa a falar, é porque a gente está fazendo algo certo.

Conheça a Douravita.
```

**Primary Text — Variação C (curto / editorial):**
```
Quando Exame escreve sobre longevidade no Brasil, Douravita está na matéria.

Saiba por quê.
```

**Título do anúncio (headline):**
- A: `Douravita na Exame`
- B: `Como visto em Exame, G1, Forbes`
- C: `A marca que a imprensa premia`

## Variações A/B do Formato

1. **V1 — Tear-Sheet Real:** em vez de citação isolada, mostre um screenshot estilizado da matéria real (coluna de texto borrada + headline da publicação visível). Mais autêntico, mas exige permissão de uso.
2. **V2 — Dark Editorial:** fundo preto + texto branco + logos dos veículos em tom dourado. Percepção "premium magazine" (Monocle / Bloomberg). Menos legível, mais prestígio.
3. **V3 — Logo Stack Only:** remova a citação e use apenas "COMO VISTO EM" + grid grande de 8-10 logos. Mais punch visual, menos contexto narrativo — funciona melhor em retargeting warm.

## Compliance (BR)

- **Direito de uso de logo:** usar logo de veículo de imprensa só com cobertura real documentada. Inventar = risco jurídico + reprovação de ad.
- **Citação textual:** deve reproduzir fielmente o que foi publicado. Modificar a frase = propaganda enganosa.
- **Meta Ads:** logos de veículos reais são revisados com rigor — guardar link da matéria original para disputa.
- **Produto saúde (Douravita):** citações não podem afirmar eficácia terapêutica ainda que citadas pela imprensa — preferir citações sobre a marca, não sobre resultado clínico.

## Export Specs

- Formato: PNG obrigatório (logos precisam de bordas nítidas, sem compressão JPG)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F445-{brand-slug}-press-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logos reais dos veículos (Nano Banana geralmente gera logos imprecisos — SEMPRE substituir por SVG oficial)
- Seta/ícone do botão CTA
- QR code para matéria
- URL curto
- Logo da marca no rodapé
- Data e número da matéria

## Erros Comuns

1. **Logos de imprensa gerados pelo modelo com erro de grafia:** o Nano Banana quase sempre erra logos famosos. Deixe placeholders retangulares no prompt e substitua em pós.
2. **Citação longa demais:** >25 palavras vira ilegível em thumb. Condensar para punch-line editorial.
3. **Sem atribuição clara:** citação sem "— Exame, março 2026" parece inventada. Atribuição é o que dá a autoridade.
