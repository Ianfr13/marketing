---
id: F482
template_version: 2.0
name: Story of One / Individual Impact
category: Nonprofit & Causes
subcategory: Donor Acquisition
industry: multi
ad_type: static
angles:
- storytelling
- empathy
- social-proof
- transformation
funnel_stages:
- tofu
- mofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: false
generation_steps: 1
best_for:
- lead-gen
- brand-awareness
- donation-conversion
- cause-marketing
avoid_for:
- premium-luxo
- b2b-enterprise
- aggressive-promo
event_tags:
- giving-tuesday
- campanha-do-agasalho
- natal-solidario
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
    supported: false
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
  - id: taboola_feed_square
    name: Taboola Square Native
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: yt_masthead
    reason: 16:9 quebra o enquadramento vertical do rosto humano hero
  - id: gdn_leaderboard
    reason: 728x90 — rosto humano fica irreconhecível em banner estreito
  - id: gdn_mobile_banner
    reason: 320x50 sem espaço para retrato + copy
  - id: gdn_large_mobile
    reason: 320x100 idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop desvaloriza retrato emocional
template_color_defaults:
  BG_PRIMARY: '#1A1A2E'
  BG_PRIMARY_2: '#F4EFE6'
  BG_SECONDARY: '#1F2937'
  BG_SECONDARY_2: '#C9A961'
  BG_PRIMARY_3: '#E94560'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
---

# Story of One / Individual Impact

Anúncio estático de captação que coloca uma única pessoa beneficiada como protagonista — rosto, nome e história específica — em vez de estatísticas agregadas. Usar para doação one-off, recrutamento de apoiadores novos e reaquecimento de base fria em campanhas de causa.

## Psicologia

- **Identifiable Victim Effect:** o cérebro doa para "a Maria de 7 anos" 3x mais que para "1 milhão de crianças" — rosto individual destrava a empatia.
- **Narrativa transportadora:** história concreta ("antes/depois de X") suspende ceticismo e reduz a resistência típica do doador frio.

## Visual DNA

**Paleta (uso exato):**
- Fundo/tom dominante: azul profundo (#1A1A2E) ou creme documental (#F4EFE6)
- Acento primário: vermelho-coral de ação (#E94560) — CTA e nome
- Acento secundário: dourado fosco (#C9A961) — cotação de fala, aspas
- Texto: branco (#FFFFFF) sobre azul; grafite (#1F2937) sobre creme

**Tipografia:**
- Headline + nome da pessoa: Montserrat Bold, 40-48pt
- Quote/fala: Playfair Display Italic, 22-26pt entre aspas curvas
- Body/CTA: Open Sans SemiBold, 18-22pt

**Iluminação do retrato:** luz natural, janela 45° frontal-lateral, soft key, shadow falloff gentle. Fundo desfocado (f/2.8 lookalike). Drop shadow no card de citação: ângulo 90°, blur 18px, preto 20%.

**Fundo:** cor sólida com grão sutil 4% (aparência de impresso editorial) ou foto ambiente desaturada -30% atrás do retrato.

**Saturação:** pele mantém tom natural; ambiente dessaturado para não competir com o rosto.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Retrato da pessoa beneficiada ocupando 55% à esquerda (sangra para fora da borda superior)
2. Card creme de citação à direita com fala em Playfair Italic entre aspas dourado
3. Nome + idade + localização logo abaixo da citação, em Montserrat Bold vermelho
4. Headline em 2 linhas no topo direito (ex: "Antes ele não tinha escola.")
5. Logo da organização + CTA "DOAR AGORA" na base

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-15%: Headline curta (max 5 palavras)
- 15-65%: Retrato full-bleed centralizado
- 65-85%: Card de citação + nome
- 85-95%: CTA "DOAR AGORA"

**16:9:** NÃO SUPORTADO. O retrato vertical perde força em formato wide; o rosto fica pequeno demais para gerar empatia. Usar F488 (Transparency) para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial "Story of One" nonprofit ad in {ASPECT_RATIO} aspect ratio for {ORGANIZATION_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with subtle 4% film grain texture, no banding
- Left 55% of frame: photorealistic documentary portrait of {BENEFICIARY_DESCRIPTION}, natural window light from 45 degrees front-left, soft shadows, shallow depth of field with blurred environment behind, portrait bleeds out of top edge for editorial feel
- Right side: cream card {BG_PRIMARY_2} with rounded 12px corners, containing a quote in Playfair Display italic {BG_SECONDARY}, framed by large curly quotation marks in matte {BG_SECONDARY_2}
- Below quote inside card: beneficiary name, age, and city in Montserrat Bold {BG_PRIMARY_3}
- Top-right of frame: headline "{HEADLINE}" in white Montserrat Bold uppercase, max 2 lines, 42pt style
- Bottom center: small organization wordmark placeholder plus a rectangular CTA button in {CTA_BG} with white bold text "{CTA_TEXT}"

STYLE:
- Humanitarian documentary photography aesthetic, editorial polish
- Subject skin tones natural, environment desaturated minus 30 percent to keep focus on face
- All text elements are flat solid color with correct spelling mandatory
- Scroll-stopping yet respectful, never exploitative
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Beneficiary portrait
2. Quote card with quotation marks
3. Beneficiary name line
4. Headline
5. CTA button
6. Organization wordmark (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-18%): Headline "{HEADLINE}" centered, white bold uppercase
- Middle (18-65%): Beneficiary portrait centered and enlarged, full bleed sides, same lighting specs
- Lower middle (65-85%): Cream quote card centered, quote in italic with gold quotation marks, name in red-coral below
- Lower (85-95%): Red-coral CTA button full-width with white bold text

Everything else (palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `ORGANIZATION_NAME` | sim | — | `"Instituto Longevidade Brasil"` |
| `BENEFICIARY_DESCRIPTION` | sim | — | `"elderly Brazilian woman, 72, warm smile, head scarf, soft window light on face"` |
| `BENEFICIARY_NAME_LINE` | sim | — | `"DONA MARIA, 72 — Recife/PE"` |
| `QUOTE_TEXT` | sim | — | `"Hoje eu tomo meus remédios todo dia porque alguém se importou."` |
| `HEADLINE` | sim | — | `"UM NOME.\nUMA VIDA MUDADA."` |
| `PRODUCT_CATEGORY` | sim | — | `"nonprofit-cause"` (health/education/hunger/elderly/etc.) |
| `PRODUCT_STYLE` | sim | `"editorial-humanitarian"` | `"editorial-humanitarian"` / `"documentary"` / `"warm-hopeful"` |
| `TONE` | sim | `"empathic"` | `"empathic"` / `"urgent-caring"` / `"hopeful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | não | `"DOAR AGORA"` | `"APOIAR DONA MARIA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#006341"` (verde institucional) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (história pessoal):**
```
Dona Maria tem 72 anos e mora em Recife.

Até o ano passado, ela pulava doses do remédio porque o dinheiro não dava. Hoje toma todos os dias — porque alguém, que ela nunca vai conhecer, decidiu doar R$ 30 por mês.

Esse alguém pode ser você.
```

**Primary Text — Variação B (empatia + impacto):**
```
R$ 30 por mês não mudam a sua vida.

Mas mudam a da Dona Maria, que voltou a caminhar sem dor porque seus suplementos chegam em casa todo dia 1.

Conheça a história dela. Talvez você queira fazer parte.
```

**Primary Text — Variação C (convite suave):**
```
"Hoje eu tomo meus remédios todo dia porque alguém se importou."

A frase é da Dona Maria. O alguém ainda não tem nome.
```

**Título do anúncio (headline):**
- A: `A história da Dona Maria, 72`
- B: `Uma doação. Uma vida mudada.`
- C: `Conheça a pessoa que você pode ajudar`

## Variações A/B do Formato

1. **V1 — Fundo Creme Documental:** troque fundo azul por creme #F4EFE6 e retrato em preto-e-branco alto contraste. Vibe de reportagem Folha/Piauí, performa melhor em público 45+.
2. **V2 — Rosto em Close Extremo:** retrato ocupa 80% do frame (close de olhos e metade do rosto), citação flutua em texto branco sobre sobreposição escura. Mais emocional, menos informação.
3. **V3 — Split 50/50 com Antes/Depois:** esquerda retrato atual colorido; direita foto do "antes" desaturada. Headline transforma-se em timeline "Há 1 ano → hoje".

## Compliance (BR)

- **CDC + Lei Geral de Publicidade:** nomes e imagens só com termo de consentimento assinado; menores de idade exigem autorização de responsável legal.
- **Meta Ads:** campanhas de doação precisam da categoria "social issues, elections or politics" habilitada quando tocam em política; causas neutras (saúde, educação) passam normal.
- **LGPD:** dados pessoais do beneficiário (idade, cidade, quadro clínico) devem ter base legal documentada. Evitar diagnóstico médico visível na imagem.

## Export Specs

- Formato: PNG (retratos em texto limpo) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F482-{org-slug}-{beneficiary-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da organização em vetor nítido (modelo distorce marcas)
- Selo de transparência (GIFE, Instituto Doar, OSCIP)
- Termo legal "*CNPJ XX.XXX.XXX/0001-XX" no rodapé
- QR code para doação direta
- URL curta de landing
- Números de conta/Pix (devem ser precisos, não podem ser gerados)

## Erros Comuns

1. **Retrato genérico de banco de imagem:** rosto stock-photo zera a empatia — parece golpe. Sempre foto real do beneficiário autorizado.
2. **Citação longa demais:** frase acima de 14 palavras não é lida. Corte impiedosamente ou use reticências.
3. **CTA genérico "Saiba mais":** formato é para doação, CTA precisa ser transacional ("Doar R$ 30", "Apoiar Agora").
