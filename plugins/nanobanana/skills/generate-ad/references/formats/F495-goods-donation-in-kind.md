---
id: F495
template_version: 2.0
name: Goods Donation / In-Kind
category: Nonprofit & Causes
subcategory: In-Kind & Goods Donation
industry: multi
ad_type: static
angles:
- tangible-impact
- simplicity
- low-barrier
- community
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
- community-activation
- brand-awareness
- lead-gen
- donor-retention
avoid_for:
- premium-luxo
- b2b-enterprise
- monetary-campaign
event_tags:
- winter-drive
- back-to-school
- disaster-response
- food-drive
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
  - id: taboola_feed_thumbnail
    reason: Native — 16:9 não enquadra lista de itens verticalmente
  - id: taboola_midarticle
    reason: Native — mid-article exige humildade; checklist é chamativa
  - id: yt_masthead
    reason: 16:9 quebra stack vertical dos itens
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para 4+ itens
  - id: gdn_mobile_banner
    reason: 320x50 — insuficiente
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop destrói legibilidade da lista
template_color_defaults:
  BG_PRIMARY: '#FEF3C7'
  TEXT_PRIMARY: '#F97316'
  TEXT_PRIMARY_2: '#1E3A8A'
  BORDER: '#10B981'
  BORDER_2: '#FBBF24'
  BORDER_3: '#EF4444'
  BORDER_4: '#3B82F6'
  BADGE_BG: '#FFFFFF'
  CTA_BG: '#1E3A8A'
  CTA_TEXT: '#FFFFFF'
---

# Goods Donation / In-Kind

Anúncio estático que lista itens específicos necessários para doação em espécie — cesta básica, agasalhos, material escolar, kits emergenciais. Visual friendly-infographic com ícones ilustrados e checklist claro. Usar em campanhas sazonais de arrecadação de bens e para comunidades locais engajadas com a causa.

## Psicologia

- **Concreto > abstrato:** listar itens físicos específicos (3 latas de leite, 1 cobertor) é 4x mais eficaz que pedir doação monetária aberta — o cérebro decide mais rápido sobre objetos palpáveis.
- **Baixa barreira de entrada:** "você já tem em casa" elimina a fricção de desembolso e transforma caridade em gesto próximo; ativa reciprocidade ("tenho sobrando") mais do que sacrifício.

## Visual DNA

**Paleta (uso exato):**
- Fundo: creme quente #FEF3C7 ou azul-céu claro #DBEAFE
- Texto primário: navy #1E3A8A ou carvão #1F2937
- Destaque: laranja warm #F97316 (urgência ainda acessível)
- Ícones ilustrados: flat-color linha grossa 4px, paleta secundária (verde #10B981, amarelo #FBBF24, vermelho #EF4444, azul #3B82F6)
- CTA: navy sólido #1E3A8A com texto creme

**Tipografia:**
- Headline: sans-serif friendly rounded (Poppins Bold, Nunito Black, DM Sans Bold)
- Lista de itens: sans-serif regular (Inter, Nunito Regular)
- CTA: sans-serif bold

**Iluminação:** flat-design, zero sombra nos ícones (ou sombra chapada única tipo paper-cut 2px offset).

**Fundo:** liso creme ou azul-céu com 3% grain suave. Opcional: confete geométrico pastel sutil nos cantos.

**Saturação:** média. Cores são alegres mas não neon — tom "Save the Children modernizado".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Topo: kicker em pill rounded "PRECISAMOS DE:" em laranja com texto branco
2. Headline bold em 2 linhas (ex: "Sua despensa pode virar abrigo.")
3. Lista de 4-6 itens em grid 2x2 ou 2x3, cada item com: ícone flat (40px) + nome + quantidade ("3 latas de leite")
4. Destaque: item mais urgente com badge "URGENTE" laranja
5. CTA retangular navy base-centro "Onde Entregar"
6. Linha pequena: "Pontos de coleta em SP, RJ, BH"
7. Logo da causa canto inferior-direito

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: pill kicker "PRECISAMOS DE:"
- 12-28%: headline bold centralizada
- 28-80%: lista vertical de 4-5 itens (ícone grande + nome + qty)
- 80-88%: CTA full-width
- 92%: linha de pontos de coleta
- 96%: logo pequeno

**16:9:** NÃO SUPORTADO. Formato vive da lista vertical. Para campanhas wide, usar carousel C-série.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a friendly in-kind donation checklist ad in {ASPECT_RATIO} aspect ratio for {CAUSE_NAME}'s "{CAMPAIGN_NAME}" drive.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with subtle 3 percent soft grain, flat cheerful feel
- Optional tiny pastel confetti dots scattered in corners at 25 percent opacity
- Top-center (10 percent): pill-shaped rounded kicker "PRECISAMOS DE:" in {TEXT_PRIMARY} with white bold text, small scale
- Upper area (15 percent): headline "{HEADLINE}" in friendly rounded bold sans-serif (Poppins Bold / Nunito Black style) {TEXT_PRIMARY_2}, 2 lines max, centered
- Middle (55 percent height): grid of {ITEM_COUNT} donation items arranged as 2x2 or 2x3 cells. Each cell contains:
 1. Flat-design illustrated icon (4px thick outline style) in a rotating secondary palette ({BORDER}, {BORDER_2}, {BORDER_3}, {BORDER_4})
  2. Item name in sans-serif bold navy
  3. Quantity in sans-serif regular smaller
  Example items: can of milk, warm blanket, notebook, rice bag, school pencil, canned beans
- Mark the most urgent item with a small {BADGE_BG} pill badge "URGENTE"
- Bottom (12 percent): {CTA_BG} rectangular CTA button with cream text "{CTA_TEXT}"
- Just above CTA: small regular line "{COLLECTION_POINTS_LINE}" in navy sans-serif
- Bottom-right corner: small wordmark logo of "{CAUSE_NAME}" in navy

STYLE:
- Flat illustration, modern infographic polish, approachable tone
- All text elements use solid flat colors with correct spelling mandatory
- Icons are the only illustrated elements; typography stays flat
- Feels like a community bulletin board designed by a kind designer
- Warm, never desperate; joyful, never frivolous
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Item grid (top 4 items)
3. CTA button
4. Collection points line
5. Pill kicker
6. Cause logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-18%): pill kicker "PRECISAMOS DE:" in orange centered
- 18-30%: headline "{HEADLINE}" centered navy bold
- 30-78%: vertical stack of {ITEM_COUNT} items (each row = icon left + item name + quantity), larger icons 60px
- 78-88%: full-width navy CTA button with cream text
- 91%: collection points line centered
- 96%: small cause logo centered

Everything else (palette, icons, flat style) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CAUSE_NAME` | sim | — | `"Instituto Douravita Vizinhos"` |
| `CAMPAIGN_NAME` | sim | — | `"Campanha Agasalho 2026"` |
| `HEADLINE` | sim | — | `"Seu armário pode aquecer alguém."` |
| `ITEM_COUNT` | sim | `"6"` | `"4"` / `"6"` |
| `ITEM_LIST` | sim | — | `"cobertor, agasalho adulto, meia térmica, touca, cachecol, luva"` |
| `URGENT_ITEM` | não | — | `"cobertor"` |
| `COLLECTION_POINTS_LINE` | sim | — | `"Pontos de coleta em SP, RJ e BH"` |
| `CTA_TEXT` | sim | `"Ver Ponto Mais Perto"` | `"Onde Entregar"` |
| `TONE` | sim | `"warm"` | `"warm"` / `"urgent-friendly"` / `"community"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-in-kind"` | `"nonprofit-in-kind"` |
| `PRODUCT_STYLE` | sim | `"friendly-flat"` | `"friendly-flat"` / `"bulletin"` / `"hand-drawn"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#DBEAFE"` (substitui creme por azul-céu) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (direto + prático):**
```
Inverno chegou e o cobertor que você não usa há 3 anos pode salvar uma noite gelada de um idoso vizinho.

Precisamos de:
✅ Cobertores
✅ Agasalhos adultos
✅ Meias térmicas
✅ Toucas, cachecóis e luvas

Pontos de coleta em SP, RJ, BH e POA — veja o mais perto de você.
```

**Primary Text — Variação B (história):**
```
Ano passado, a Dona Irene (77 anos) recebeu um cobertor doado e escreveu uma cartinha agradecendo.

Esse ano, precisamos de 8 mil cobertores pra chegar em 8 mil Dona Irenes.

Você tem um sobrando?
```

**Primary Text — Variação C (curto):**
```
Precisamos de cobertor. Você tem um sobrando?

Pontos de coleta em 4 cidades. Toque pra ver o mais perto.
```

**Título do anúncio (headline):**
- A: `Doe um Cobertor — Campanha Agasalho 55+`
- B: `Seu Armário Aquece Quem Precisa`
- C: `Pontos de Coleta em 4 Cidades`

## Variações A/B do Formato

1. **V1 — Fundo Azul-Céu:** troque creme por #DBEAFE. Sensação "inverno aconchegante", apropriado para campanhas de junho-agosto.
2. **V2 — Ilustração Hand-Drawn:** substitua ícones flat por traços sketchy com cores aquareladas. Mais humano, menos corporativo — ideal para ONGs pequenas.
3. **V3 — Antes/Depois:** divida o frame em duas colunas: esquerda = item no armário, direita = pessoa usando. Amplifica empatia concreta.

## Compliance (BR)

- **CDC Art. 37:** itens listados devem ser os realmente necessários — se a ONG tiver estoque grande de algo, não listar para não desviar doação.
- **Meta Ads:** "Social Issues" exige declaração de patrocinador. Lista de itens não é claim de desempenho, então não precisa de disclaimer financeiro.
- **Vigilância Sanitária (se alimentos):** só aceitar alimentos não perecíveis, lacrados e com validade >3 meses. Deixar claro na landing (não na imagem).

## Export Specs

- Formato: PNG (preserva ícones flat sem artefatos) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F495-{campanha-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve gerar estes elementos — adicione em overlay:
- Logo oficial da causa em vetor
- Logos de parceiros de coleta (mercados, farmácias) no rodapé
- QR code para mapa de pontos de coleta
- Fine print sobre validade/condições dos itens aceitos
- URL curta com cidade dinâmica
- Ícone/flecha do botão CTA

## Erros Comuns

1. **Lista genérica ("doe o que puder"):** perde o poder do formato. Sempre especificar item + quantidade.
2. **Ícones muito detalhados/realistas:** quebra a estética flat-friendly. Manter linha grossa 4px, sem sombra.
3. **Mais de 6 itens:** satura a imagem e derruba legibilidade mobile. Se houver mais, fazer carousel.
