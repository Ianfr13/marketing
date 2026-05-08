---
id: F373
template_version: 2.0
name: Mere Exposure / Familiarity Building
category: Psychology, Viral & Trends
subcategory: Brand Recognition
industry: multi
ad_type: static
angles: [brand-recall, familiarity, repeat-exposure, aesthetic-anchor]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, recall-building, nurture, seasonal-consistency]
avoid_for: [conversao-direta-bofu, lead-gen-agressivo, oferta-limitada]
event_tags: []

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
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — brand-only sem hook editorial não performa" }
    - { id: taboola_midarticle,     reason: "Native — sem info útil para contexto editorial" }
    - { id: gdn_leaderboard,        reason: "728x90 — estreito para elemento icônico central" }
    - { id: gdn_mobile_banner,      reason: "320x50 — pequeno demais para signature visual" }
    - { id: fb_right_column,        reason: "Low-res desktop — detalhe da marca se perde" }
funnel_stage_primary: tofu
---

# Mere Exposure / Familiarity Building

Anúncio estático construído para ser reconhecido instantaneamente em exposições repetidas. Usa um ÚNICO signature visual (cor, tipografia, composição) consistente em toda a campanha — o objetivo não é vender no clique, é construir "eu conheço essa marca" no 5º-8º touchpoint. Usar em campanhas always-on, sazonais recorrentes, brand-awareness de longo prazo.

## Psicologia

- **Mere Exposure Effect (Zajonc):** estímulos repetidos são percebidos como mais confiáveis, belos e escolhíveis — sem precisar processar consciente.
- **Perceptual Fluency:** quanto mais fácil de processar visualmente, mais a marca é avaliada positivamente (heurística de familiaridade).

## Visual DNA

**Paleta (uso exato):**
- Fundo: uma única signature color forte da marca (ex: Douravita dourado #C9A568, ou azul marca) — consistência total entre peças
- Texto: branco ou preto em alto contraste com o fundo — apenas 1-2 elementos textuais
- Sem gradientes, sem paletas mistas — "mono" da marca é a regra

**Tipografia:**
- Apenas a wordmark/logotipo da marca em tamanho dominante
- Eventualmente 1 linha de tagline em tipografia signature
- Zero body copy

**Iluminação do produto (se houver):** mesma direção, mesma intensidade em todas as peças (ex: key light 45° top-left SEMPRE) — consistência fotográfica que a audiência memoriza.

**Fundo:** cor signature sólida, sem decoração. OU textura signature (grain, marble, abstract wave) que se repete em toda a campanha.

**Saturação:** exatamente o mesmo HSV em toda campanha — não variar.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Signature color fill (100% do frame)
2. Logo/wordmark centralizado, tamanho dominante (25-35% da altura)
3. Opcional: produto hero minimalista abaixo/ao lado (10-20% da área)
4. Tagline 1 linha (opcional, mesma fonte em todas as peças)
5. Zero CTA explícito — o anúncio é brand, não converte imediatamente

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Layout idêntico ao 1:1 mas com mais whitespace superior/inferior
- Logo/wordmark ocupa centro 40%
- Produto hero (se houver) no terço inferior
- Tagline opcional no topo

**16:9 (yt_masthead):** SUPORTADO. Logo à esquerda 50%, produto ou padrão signature à direita 50%. Manter mesma paleta e mesma tipografia.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a brand-signature Mere Exposure ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (signature minimal layout):
- Background: solid signature brand color {SIGNATURE_COLOR} filling 100% of the frame, or signature texture {SIGNATURE_TEXTURE}, zero gradient variation, zero decorative elements
- Center-upper (25-55%): brand wordmark "{BRAND_WORDMARK}" rendered in signature typeface "{BRAND_TYPEFACE}", color {WORDMARK_COLOR} for maximum contrast, occupying 25-35% of canvas height, centered horizontally
- Optional lower-center (55-75%): photorealistic minimalist hero shot of {PRODUCT_HERO_VISUAL}, same 45-degree key light top-left used across ALL brand campaigns (consistency is the asset), small drop shadow with same specs as other brand pieces
- Optional bottom (80-90%): single tagline line "{TAGLINE}" in the same signature typeface, smaller, same contrasting color
- NO CTA button, NO badges, NO offer elements, NO decorative accents

STYLE:
- Radically minimal, identity-first, museum-poster calm
- Exactly the same palette, typography, and lighting used in every other piece of this brand's campaign — consistency is the MAIN deliverable
- All text correct spelling mandatory
- Reads at Instagram thumbnail and still shows the brand silhouette
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Signature color fill
2. Wordmark
3. Product hero (if present)
4. Tagline (can be cropped without loss)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack, same minimalism:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-30%): tagline in signature typeface (optional)
- Middle (30-70%): wordmark centered, dominant
- Lower (70-90%): product hero centered (if present)
- Zero additional elements

Everything else (signature color, typography, lighting) identical to base.
```

### Override 16:9 (yt_masthead)

```
Replace COMPOSITION with side-by-side:
- Left 50%: wordmark centered vertically
- Right 50%: product hero OR signature pattern/texture
- Tagline (if present) below wordmark on left
- Same signature color, same typography
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `BRAND_WORDMARK` | sim | — | `"DOURAVITA"` (all caps, serif) |
| `BRAND_TYPEFACE` | sim | — | `"custom serif with refined terminals, similar to Playfair Display"` |
| `SIGNATURE_COLOR` | sim | — | `"#C9A568 aged gold"` |
| `WORDMARK_COLOR` | sim | `"#FFFFFF"` | `"#0A0A0A"` |
| `SIGNATURE_TEXTURE` | não | — | `"subtle marbled gold texture"` |
| `PRODUCT_HERO_VISUAL` | não | — | `"creatine jar centered, minimal style"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"luxury"` / `"editorial"` |
| `TAGLINE` | não | — | `"Longevidade começa hoje."` |
| `TONE` | sim | `"signature"` | `"signature"` / `"luxury"` / `"calm-confident"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (signature statement):**
```
Longevidade começa hoje.

Douravita.
```

**Primary Text — Variação B (institucional):**
```
Feita no Brasil. Testada em laboratório independente.
Pensada para durar mais que uma temporada.

Douravita — ciência simples, rotina longa.
```

**Primary Text — Variação C (minimal storytelling):**
```
Há 3 anos acreditamos numa ideia:
longevidade não é luxo, é consistência.

Por isso cada frasco Douravita chega da mesma forma: puro, rastreável, simples.
```

**Título do anúncio (headline):**
- A: `Douravita`
- B: `Longevidade começa hoje`
- C: `Feita pra durar · Douravita`

## Variações A/B do Formato

1. **V1 — Dark signature:** fundo preto-carvão #0A0A0A com wordmark dourado. Percepção "noite/premium". Usar em campanhas premium ou sazonais de final de ano.
2. **V2 — Produto dominante:** trocar wordmark por produto hero gigante (60% do frame) e wordmark pequeno no canto. Funciona em Meta onde foto > tipografia.
3. **V3 — Padrão signature (sem produto, sem wordmark grande):** fundo com textura/padrão da marca repetido (pattern) e wordmark sutil no canto. Funciona em audiences já expostas 3+ vezes.

## Compliance (BR)

- **CDC:** anúncio institucional sem alegação de benefício específico — quase imune a questionamento. Mas se usa "Douravita" + imagem de saúde, está dentro de cadeia regulatória (ANVISA).
- **Meta Ads:** formatos "brand-only" ocasionalmente são rotulados como "low-quality" pelo algoritmo — alternar sempre com formatos mais informativos na mesma conta.
- **Produto saúde (Douravita):** mesmo sem alegação, embalagem com dizeres de suplemento precisa estar dentro de normas ANVISA RDC 243.

## Export Specs

- Formato: PNG (preferido — cor signature precisa precisão) ou JPG 95% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F373-{brand-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay:
- Logo fine-print / signature mark no rodapé (se não incluído pelo wordmark)
- QR code
- URL do site
- Selos regulatórios (ANVISA) em peças com produto
- Handle de redes sociais

## Erros Comuns

1. **Variar paleta entre peças:** destrói o ponto do mere exposure — a assinatura visual TEM que ser idêntica em 10+ peças.
2. **Usar brand-only em bofu:** aqui o formato converte mal — ele é topo/meio. Avaliar por métrica de brand lift, não CTR/CPA.
3. **Adicionar CTA/oferta:** polui a assinatura. Formato é puramente brand — para oferta, usar F121 ou F370.
