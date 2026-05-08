---
id: F377
template_version: 2.0
name: Rhyme as Reason / Earworm Copy
category: Psychology, Viral & Trends
subcategory: Memorable Copy & Jingle
industry: multi
ad_type: static
angles:
- rhyme
- earworm
- memorability
- mnemonic
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- brand-awareness
- recall-building
- viral-reach
- repetition-campaign
avoid_for:
- b2b-enterprise
- premium-luxo
- mensagem-seria-medica
event_tags: []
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
    supported: true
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
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1920x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — rima/jingle não casa com contexto editorial
  - id: taboola_midarticle
    reason: Native — tom lúdico destoa do artigo
  - id: gdn_leaderboard
    reason: 728x90 — rima precisa respiro tipográfico
  - id: gdn_mobile_banner
    reason: 320x50 — texto em duas linhas não cabe
  - id: fb_right_column
    reason: Low-res desktop — tipografia da rima perde ritmo
template_color_defaults:
  BG_PRIMARY: '#FFE26D'
  BG_SECONDARY: '#FF8C6B'
  BG_SECONDARY_2: '#8FD6B4'
  BORDER: '#1A1A1A'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
---

# Rhyme as Reason / Earworm Copy

Anúncio estático cujo core é uma FRASE que RIMA ou tem ritmo mnemônico — "Se é Douravita, a rotina solidifica", "Creatina ajuda, vitamina também — Douravita tem, ninguém." Explora o Rhyme-as-Reason effect: frases rimadas são percebidas como mais verdadeiras e são lembradas 3x mais. Usar para brand awareness, campanhas de repetição, jingles visuais.

## Psicologia

- **Rhyme-as-Reason Effect (McGlone-Tofighbakhsh):** frases rimadas são julgadas mais verdadeiras e precisas que frases equivalentes sem rima — o cérebro confunde fluência com verdade.
- **Processing Fluency + Memória:** rimas têm retenção ~3x maior que prose equivalente — earworm instalado após 2-3 exposições.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cor vibrante mas amigável — amarelo sol (#FFE26D), coral (#FF8C6B) ou verde menta (#8FD6B4); visual "pôster/zine"
- Texto principal: preto grafite (#1A1A1A) ou navy (#0F1B2D)
- Destaque de palavras-chave rimadas: cor secundária viva ou highlight amarelo/rosa atrás
- CTA: preto ou cor complementar, texto branco

**Tipografia:**
- Headline-rima: display bold (Playfair Display Black, Anton) ou typewriter-bold — tipografia que dá PESO à rima
- Palavras que rimam: mesma cor/peso (destaque visual igual → reforça que rimam)
- Body: Inter Regular
- CTA: Inter Bold caixa alta

**Iluminação do produto (se houver):** natural light friendly, overcast. Nada sofisticado — pôster DIY casual.

**Fundo:** cor sólida com 3% grain (estética zine/pôster). Opcional: formas geométricas bem simples (círculo, triângulo) em cor secundária no canto.

**Saturação:** média-alta no fundo. Destaque rimado em saturação máxima.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 5%: wordmark pequeno da marca
2. Headline-rima (10-65%) em 2 linhas: linha 1 termina com palavra-alfa, linha 2 termina com palavra-beta que rima. Palavras rimadas no final de cada linha são destacadas (cor ou marcador)
3. Produto hero pequeno (65-80%) ao lado ou abaixo da rima — não é o foco
4. CTA (80-90%): "VER"/"CONHECER"/"QUERO"
5. Microcopy (90-98%): tagline brand ou indicação simples

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-8%: wordmark
- 8-65%: rima dominante, 2-3 linhas, palavras rimadas destacadas
- 65-80%: produto pequeno
- 80-90%: CTA
- 90-100%: microcopy

**16:9 (yt_masthead):** SUPORTADO. Rima à esquerda 60%, produto+CTA à direita 40%. Manter rimas visualmente pareadas.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a memorable Rhyme-as-Reason earworm ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (poster/zine layout):
- Background: vibrant but friendly solid color {POSTER_COLOR} (e.g., sun {BG_PRIMARY}, {BG_SECONDARY}, or {BG_SECONDARY_2}) with 3% grain texture giving DIY zine/poster feel, no gradient, maybe ONE simple geometric shape (circle or triangle) in secondary color {ACCENT_COLOR} at one corner at 70% opacity
- Top 5%: small brand wordmark "{BRAND_WORDMARK}" centered or left-aligned
- Headline area (10-65%): the rhyming couplet "{RHYME_LINE_1}" / "{RHYME_LINE_2}" in large bold display typography (Playfair Display Black or Anton), grafite {BORDER}, each line on its own row, the final rhyming words "{RHYME_WORD_1}" and "{RHYME_WORD_2}" get the SAME visual treatment (either both underlined with a marker stroke in {ACCENT_COLOR}, or both with a highlighter rectangle behind them) to visually link the rhyme
- Side or below (65-80%): small photorealistic product {PRODUCT_HERO_VISUAL} — casual, natural light, not studio-perfect, DIY poster feel
- Bottom (80-90%): bold {CTA_BG} rectangular CTA button with white caps "{CTA_TEXT}" (e.g., "CONHECER", "QUERO")
- Bottom (90-98%): small microcopy "{BRAND_TAGLINE}" (e.g., "Suplemento do jeito certo — {BRAND_NAME}")

STYLE:
- Zine / poster aesthetic, tactile, playful, memorable
- Typography is the star — rhyme words visually paired
- All text correct spelling mandatory, rhyme scheme preserved exactly
- Natural-light amateur-intentional product photography
- Readable at thumbnail size with rhyme still perceivable
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Rhyme line 1 + highlighted rhyme word
2. Rhyme line 2 + highlighted rhyme word
3. Product hero
4. CTA
5. Brand wordmark (top)
6. Tagline microcopy (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (0-8%): brand wordmark
- 8-65%: rhyme couplet dominant, 2 lines stacked, rhyme words highlighted equally
- 65-80%: product hero small, centered
- 80-90%: CTA full-width
- 90-100%: tagline microcopy

Everything else (poster palette, typography, grain) identical to base.
```

### Override 16:9 (yt_masthead)

```
Replace COMPOSITION with side-by-side:
- Left 60%: rhyme couplet dominant, 2 lines stacked vertically, rhyme words highlighted
- Right 40%: product hero and CTA stacked
- Brand wordmark small top-left

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"creatine jar natural light DIY style"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"poster"` | `"poster"` / `"zine"` / `"playful"` |
| `BRAND_WORDMARK` | sim | — | `"DOURAVITA"` |
| `POSTER_COLOR` | sim | `"sun yellow #FFE26D"` | `"coral #FF8C6B"` / `"mint #8FD6B4"` |
| `ACCENT_COLOR` | sim | — | `"coral #FF8C6B"` |
| `RHYME_LINE_1` | sim | — | `"Se é Douravita,"` |
| `RHYME_LINE_2` | sim | — | `"a rotina fica bonita."` |
| `RHYME_WORD_1` | sim | — | `"Douravita"` |
| `RHYME_WORD_2` | sim | — | `"bonita"` |
| `CTA_TEXT` | sim | `"CONHECER"` | `"QUERO"` / `"VER"` |
| `BRAND_TAGLINE` | sim | — | `"Suplemento do jeito certo"` |
| `TONE` | sim | `"playful-memorable"` | `"playful-memorable"` / `"poster-bold"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (jingle direto):**
```
"Se é Douravita, a rotina fica bonita."

Rimou porque funciona: suplemento simples, feito certo, que você lembra e toma.
Creatina, multivitamínico, colágeno.

Experimenta — o resto a gente combina.
```

**Primary Text — Variação B (explicativa):**
```
A gente podia fazer um anúncio sério. Mas a rima gruda mais.

"Se é Douravita, a rotina fica bonita."

Agora que tá na sua cabeça, aproveita e conhece os produtos. 😉
```

**Primary Text — Variação C (convite playful):**
```
Vou deixar aqui e seguir meu dia:

👉 Se é Douravita, a rotina fica bonita.

(Você vai cantarolar isso daqui 1 hora. Aceita.)
```

**Título do anúncio (headline):**
- A: `Se é Douravita, a rotina fica bonita`
- B: `Suplemento que a gente lembra`
- C: `Douravita — a rima que fica`

## Variações A/B do Formato

1. **V1 — Coral:** troque amarelo por coral #FF8C6B — percepção mais cálida, feminina. Funciona melhor para colágeno e beleza.
2. **V2 — Rima interna (não final):** rima no meio das linhas ("Douravita, a vida fica mais bonita") — mais sofisticada mas menos earworm.
3. **V3 — Rhyming list (3 linhas rimando):** trocar couplet por trio rimado — ocupa mais frame, funciona em Stories/9:16 principalmente.

## Compliance (BR)

- **CDC Art. 37:** rima criativa ok, mas não pode sugerir benefício não comprovado ("cura direitinho, sem médico, sozinho" seria enganoso).
- **Meta Ads:** jingles visuais são bem aceitos; evitar rima que minimiza problema sério de saúde.
- **Produto saúde (Douravita):** rima brand ok; rima de efeito ("toma Douravita, febre evita") = alegação terapêutica proibida pela ANVISA.

## Export Specs

- Formato: PNG (preferido — texto rimado precisa crisp) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F377-{produto-slug}-{rima-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay:
- Seta dentro do CTA
- QR code
- Logo da marca em miniatura adicional (se o wordmark já não cobrir)
- Termos legais
- URL / short link
- Selos regulatórios (ANVISA)

## Erros Comuns

1. **Rima forçada/ruim:** rima fraca ("Douravita / muita") parece amadora — testar a rima lendo em voz alta antes de produzir.
2. **Destaque visual desigual nas palavras rimadas:** se uma palavra tem marker amarelo e outra fica preta, o cérebro não pareia — mesmo destaque obrigatório.
3. **Rima que afirma efeito terapêutico:** "toma Douravita, dor sumita" = propaganda enganosa e ANVISA — manter rima em branding/atitude, não em efeito clínico.
