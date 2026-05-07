---
id: F321
template_version: 2.0
name: Portfolio / Past Work Gallery
category: Local Services
subcategory: Proof of Craftsmanship
industry: multi
ad_type: static
angles: [autoridade-execucao, prova-visual, curadoria, craftsmanship]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, trust-building, creative-services, reform-contractor]
avoid_for: [flash-sale, price-driven, cold-audience-direct-response]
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
    - { id: taboola_feed_thumbnail, name: "Taboola Feed",        aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_midarticle,    name: "Taboola Mid-article",  aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: yt_masthead,            reason: "16:9 — grid 2x2 quebra em wide; usar variação 16:9 específica" }
    - { id: gdn_leaderboard,        reason: "728x90 — múltiplas fotos ficam ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — detalhes dos trabalhos perdem" }
---

# Portfolio / Past Work Gallery

Anúncio estático que apresenta grid curado de 3-6 trabalhos anteriores: obras concluídas, designs entregues, eventos realizados, reformas feitas, bolos decorados, tatuagens, cortes de cabelo. Combina autoridade visual e prova de capacidade. Usar para arquitetos, designers, fotógrafos, profissionais de estética, construtoras, empresas de eventos.

## Psicologia

- **Autoridade Visual por Volume:** ver 4-6 trabalhos diferentes em um só frame comunica experiência imediata — o cérebro infere "esse profissional já resolveu caso parecido com o meu".
- **Identificação por Diversidade:** espectador escaneia as peças e fica na que lembra o próprio caso — esse momento de identificação é o que gera o clique.

## Visual DNA

**Paleta (uso exato):**
- Fundo: neutro sofisticado — off-white (#FAFAF8), cinza claro (#E5E7EB) ou preto premium (#0A0A0A)
- Grid separador: linhas finas (1-2px) brancas ou cinza claro
- Texto: cinza escuro (#111827) sobre fundo claro, branco sobre fundo dark
- Label do tipo de trabalho: cor de marca
- CTA: minimalista, cor de marca ou preto

**Tipografia:**
- Headline: serif editorial (Playfair Display, Fraunces) ou sans display (Manrope Bold)
- Labels sob cada peça: Inter Medium caixa alta small letter-spacing 1.5px
- CTA: Inter SemiBold caixa alta
- Tagline: Inter Regular italic

**Iluminação do produto:** fotos das peças com lighting natural ou editorial — consistência entre as 4-6 imagens é crítica. Mesma temperatura de cor, mesma saturação, mesmo nível de contraste.

**Fundo:** neutro claro ou escuro, fotos preenchem quase todo o frame. Margem branca de 40-60px ao redor do grid (passe-partout de galeria).

**Saturação:** controlada — portfólio é sobre curadoria, não vibração. Cores reais dos trabalhos, fundo dessaturado.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 8-15%: Headline "ALGUNS DOS NOSSOS TRABALHOS" ou "+50 PROJETOS ENTREGUES"
2. Meio 18-75%: Grid 2x2 (4 trabalhos, recomendado) ou 2x3 (6 trabalhos) de fotos de projetos
3. Sob cada foto: label pequena ("Apto Jardins • 85m²", "Casamento SP • 2024")
4. 78-88%: Tagline "PROJETADO PARA DURAR" ou "CADA CASO É ÚNICO"
5. Base 90-96%: CTA sutil "VER PORTFÓLIO COMPLETO"
6. Top-right: selo "+50 TRABALHOS" ou "DESDE 2015"
7. Logo pequeno no canto

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: 250px topo e base
- Top 8-15%: Headline
- 18-82%: Grid vertical 1x4 ou 2x3 com fotos maiores
- Cada foto: label pequena embaixo
- 82-90%: Tagline
- 90-96%: CTA full-width

**16:9 (Taboola / banner wide):** SUPORTADO. Linha horizontal com 4-5 fotos alinhadas + headline à esquerda ou no topo sobrepondo levemente. Ideal para formato editorial "nossos trabalhos" em Taboola.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a curated portfolio gallery static ad in {ASPECT_RATIO} aspect ratio for {BUSINESS_NAME}.

COMPOSITION (horizontal layout):
- Background: clean neutral {BG_COLOR} (default off-white #FAFAF8 or premium black #0A0A0A) with 40-60px margin around the grid simulating gallery passe-partout, subtle 3% paper texture
- Top-center (8-15% height): headline "{HEADLINE}" in serif typography (Playfair Display Bold) at dark gray #111827 or white if dark background, max 2 lines, elegant editorial feel
- Main middle grid area (18-75%): {GRID_CONFIG} grid of portfolio images
  For "2x2": 4 images in 2 rows 2 columns, each image 45% × 30% of frame, separated by 4px thin lines
  For "2x3": 6 images, each 30% × 22%, same spacing
  Each image: realistic photo of {PIECE_N_DESCRIPTION}, consistent color grading across all pieces, natural editorial lighting, rounded 8px corners
- Below each image: small label "{PIECE_N_LABEL}" in Inter Medium uppercase small with 1.5px letter-spacing, in muted gray
- Lower area (78-88%): italic tagline "{TAGLINE}" in Inter Regular italic, centered, muted color
- Bottom center (90-96%): subtle rectangular CTA button with rounded 8px corners, minimal border style with {CTA_COLOR} text on transparent background OR solid fill in brand color, clean uppercase text "{CTA_TEXT}"
- Top-right corner: small pill badge "{EXPERIENCE_BADGE}" in dark on semi-transparent white, or neutral pill

STYLE:
- Editorial magazine portfolio aesthetic, gallery curation feel
- All images have consistent photographic treatment — same color grading, same lighting mood
- All text uses solid flat colors with correct spelling mandatory
- Generous white space around grid — the gaps ARE the design
- Never cluttered, never aggressive promotional
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Portfolio grid (faces/focal points of works must be preserved)
2. Headline
3. CTA
4. Piece labels (first 2 visible)
5. Tagline
6. Experience badge

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (8-15%): Headline centered
- Main area (18-82%): Grid adapted to vertical — 2 columns x 3 rows or 1 column x 4 rows of portfolio images with labels beneath each
- 82-90%: Tagline italic centered
- 90-96%: Full-width CTA button

Everything else (palette, typography, photo treatment) identical to base.
```

### Override 16:9 (Taboola / banner wide)

```
Replace COMPOSITION with horizontal alignment:
- Left 25-30%: Headline + tagline + CTA stacked
- Right 70-75%: Horizontal row of 4-5 portfolio images side by side with labels below

Palette and typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BUSINESS_NAME` | sim | — | `"Ateliê Arquitetura Silva"` |
| `PRODUCT_CATEGORY` | sim | — | `"creative-service-portfolio"` |
| `PRODUCT_STYLE` | sim | `"editorial-gallery"` | `"editorial-gallery"` / `"minimal-premium"` / `"warm-craft"` |
| `HEADLINE` | sim | — | `"ALGUNS DOS NOSSOS\nÚLTIMOS PROJETOS"` |
| `GRID_CONFIG` | sim | `"2x2"` | `"2x2"` / `"2x3"` |
| `PIECE_1_DESCRIPTION` | sim | — | `"modern minimalist living room renovation with warm wood and matte black accents"` |
| `PIECE_1_LABEL` | sim | — | `"SALA • PINHEIROS • 2024"` |
| `PIECE_2_DESCRIPTION` | sim | — | `"cozy kitchen with stone backsplash and brass fixtures"` |
| `PIECE_2_LABEL` | sim | — | `"COZINHA • MOEMA • 2024"` |
| `PIECE_3_DESCRIPTION` | sim | — | `"bathroom with terrazzo floor and freestanding tub"` |
| `PIECE_3_LABEL` | sim | — | `"BANHEIRO • VILA MADALENA • 2023"` |
| `PIECE_4_DESCRIPTION` | sim | — | `"home office with built-in shelving and natural light"` |
| `PIECE_4_LABEL` | sim | — | `"HOME OFFICE • PERDIZES • 2024"` |
| `TAGLINE` | sim | — | `"Cada ambiente é pensado do zero para quem vai viver nele"` |
| `EXPERIENCE_BADGE` | sim | — | `"+50 PROJETOS DESDE 2015"` |
| `BG_COLOR` | não | `"#FAFAF8"` | `"#FAFAF8"` / `"#0A0A0A"` |
| `CTA_TEXT` | sim | `"VER PORTFÓLIO COMPLETO"` | `"CONVERSAR COM A GENTE"` |
| `CTA_COLOR` | não | `"#111827"` | `"#111827"` / `"#1A5D3A"` |
| `TONE` | sim | `"editorial-refined"` | `"editorial-refined"` / `"warm-craft"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (narrativa curadoria):**
```
Carlos, 62, voltou a caminhar trilha. Maria, 58, faz yoga três vezes por semana. Sílvia e Paulo correm juntos no parque. Roberto cozinha as próprias refeições.

Nada disso é sobre suplemento. É sobre plano personalizado por quem entende de envelhecer bem.

Mais de 5.000 histórias. Conheça algumas.
```

**Primary Text — Variação B (autoridade silenciosa):**
```
Em 9 anos, mais de 5.000 brasileiros acima dos 55 passaram pela Douravita.

Cada caso tem uma história — e um plano feito sob medida, nunca protocolo genérico.

Quer ler algumas histórias antes de falar com a gente?
```

**Primary Text — Variação C (curta/editorial):**
```
Quatro histórias. Uma só filosofia: suplementação feita do jeito certo.

Conheça o trabalho.
```

**Título do anúncio (headline):**
- A: `Conheça histórias 55+ reais`
- B: `+5.000 casos cuidados pela Douravita`
- C: `Nosso trabalho em 4 histórias`

## Variações A/B do Formato

1. **V1 — Preto e branco:** converter todas as fotos pra P&B. Aparência editorial magazine — intensifica autoridade, funciona pra marca premium/serious.
2. **V2 — Um caso por destaque + 3 thumbnails:** 1 foto grande à esquerda (caso hero) + 3 fotos pequenas em coluna à direita. Profundidade narrativa — bom pra retargeting.
3. **V3 — Com números de resultado:** adicionar métrica em cada peça ("Reforma 45 dias", "Investimento R$ 120k"). Quantificação de capacidade — bom pra B2B de serviços.

## Compliance (BR)

- **LGPD:** fotos de clientes/obras precisam autorização de uso de imagem. Fotos do próprio profissional não exigem.
- **Meta Ads:** portfólio funciona em quase todas as categorias; se for saúde/estética, evitar qualquer antes/depois corporal (política Meta Health).
- **Profissões reguladas:** arquitetos (CAU), advogados (OAB), designers (ABD) têm regras sobre uso de peças entregues em publicidade — respeitar NDAs contratuais.

## Export Specs

- Formato: JPG 90% (otimização de múltiplas fotos) ou PNG se composição tiver elementos vetoriais grandes
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F321-{negocio-slug}-portfolio-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Não incluir no prompt — overlay via Figma/Canva:
- Seta/ícone do CTA
- Logo da marca em miniatura
- Disclaimer "*imagens com autorização de uso" se aplicável
- URL/link do portfólio completo
- Selos profissionais (CAU, OAB, ABD)
- Número de projetos/anos em fonte pequena

## Erros Comuns

1. **Fotos inconsistentes:** mistura de iluminações, saturações e estilos destrói a sensação de curadoria. Unificar tratamento visual antes de compor o grid.
2. **Excesso de peças:** grids 3x3 ou 4x4 viram ilegíveis no thumbnail — o olho não processa. Manter em 4 (2x2) ou 6 (2x3) no máximo.
3. **CTA agressivo ("COMPRAR AGORA"):** desalinha com o tom editorial do formato. Usar CTA contemplativo: "Ver Portfólio", "Conversar com a Gente", "Conhecer o Trabalho".
