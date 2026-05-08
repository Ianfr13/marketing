---
id: C75
template_version: 2.0
name: A Day in the Life Carousel
category: E-Commerce & DTC
subcategory: Lifestyle Carousel
industry: multi
ad_type: carousel
angles:
- identificacao
- rotina
- lifestyle
- storytelling
- use-case
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: false
generation_steps: 1
best_for:
- brand-awareness
- conexao-emocional
- educacao-uso
- retargeting
- lifestyle
avoid_for:
- flash-sale
- bofu-puro
- b2b-enterprise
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
    supported: false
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
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  unsupported:
  - id: ig_stories
    reason: Carousel nativo não existe em Stories — usar sequência de Stories
  - id: ig_reels_cover
    reason: Reels é vídeo — converter em vídeo-rotina
  - id: fb_stories
    reason: Idem IG Stories
  - id: ig_explore
    reason: Explore prioriza imagem única e Reels
  - id: fb_marketplace
    reason: Marketplace aceita apenas imagem única
  - id: yt_shorts_cover
    reason: Shorts é vídeo vertical
  - id: yt_masthead
    reason: Formato 16:9 wide não comporta sequência
  - id: taboola_feed_thumbnail
    reason: Native single-image, não aceita carousel
  - id: gdn_leaderboard
    reason: Banners estáticos, não suportam swipe
  - id: gdn_mobile_banner
    reason: Idem GDN
template_color_defaults:
  BG_PRIMARY: '#F5EFE6'
  ACCENT: '#E94560'
  TEXT_PRIMARY: '#1A1A2E'
  TEXT_MUTED: '#6B6258'
---

# A Day in the Life Carousel

Carrossel lifestyle que acompanha um personagem-alvo ao longo de um dia real, destacando os momentos em que o produto aparece naturalmente. Cada slide é uma cena temporal (06h, 08h, 12h, 18h, 22h) fotografada como diário visual. Ideal para produtos de uso rotineiro (suplementos, skincare, café, eletrodomésticos, app de produtividade) porque ensina uso sem soar publicitário.

## Psicologia

- **Identificação projetiva:** o espectador se vê no personagem e imagina o produto na própria rotina. Reduz a distância psicológica entre "produto" e "minha vida".
- **Priming de uso:** mostrar o produto em 4-5 momentos do dia ensina implicitamente o ritual de consumo — aumenta retenção pós-compra em até 30%.
- **Efeito diário/voyeur:** feed digital premia conteúdo que parece "espiado", não produzido. Fotografia lifestyle em luz natural tem CTR 25-40% maior que foto de estúdio em tofu.

## Visual DNA

**Paleta (uso exato):**
- Fundo/ambiente: tons quentes naturais — creme (#F5EFE6), beige (#E8DFD0), verde-oliva suave (#9CAF88)
- Headings: navy profundo (#1A1A2E) ou marrom café (#3D2F1F)
- Texto secundário: cinza quente (#6B6258)
- Accent de horário/CTA: coral suave (#E94560) ou mostarda (#D4A24C)
- Slide capa/CTA: fundo creme quente, texto navy

**Tipografia:**
- Timestamp (etiqueta do momento): Inter Bold uppercase 22pt, letter-spacing +3, em accent coral/mostarda
- Título da cena: Playfair Display SemiBold 34-40pt (serif editorial dá sensação de diário)
- Legenda/descrição: Inter Regular 20-22pt, line-height 1.5, max 3 linhas
- Headline de capa: Playfair Display Bold 52pt
- CTA: Montserrat Bold uppercase 22pt

**Iluminação da cena:** luz natural dominante — janela lateral pela manhã (key light 45° leste), luz de escritório difusa ao meio-dia, luz de abajur/dourada ao fim do dia. Evitar flash direto. Shadows suaves, blur 25px, opacidade 20%. Aparência de iPhone-editorial, não stock genérico.

**Fundo/ambiente:** cenários reais do cotidiano — cozinha com café, mesa de home office com laptop, academia de bairro, sofá de sala, banheiro com azulejo claro. Cada slide em ambiente diferente, mas com paleta de cores consistente (filtro warm unificado em pós).

**Consistência entre slides:** header fixo no topo — nome do personagem + horário do dia à esquerda ("Carla, 06h47"), slide counter à direita. Rodapé com timeline horizontal do dia ("●——●——●——○——○") marcando o slide atual.

## Sequência de Slides

**Total: 7 slides (flexível 6-8).** Estrutura padrão lifestyle diário:

- **Slide 1 — Capa/Promessa:** headline "UM DIA COM CREATINA DOURAVITA" + subtítulo "A rotina de quem treina depois dos 55" + retrato lifestyle do personagem em plano médio.
- **Slide 2 — Momento 1 (manhã cedo):** "06h47 — DESPERTAR" + cena do personagem na cozinha medindo a dose na xícara de café. Legenda curta: "5g antes do treino. Virou ritual."
- **Slide 3 — Momento 2 (pós-treino):** "07h52 — PÓS-TREINO" + cena na academia/parque tomando água, ombros ativos.
- **Slide 4 — Momento 3 (trabalho/foco):** "11h15 — HOME OFFICE" + cena de energia para o dia, pote no canto do enquadramento.
- **Slide 5 — Momento 4 (tarde ativa):** "16h30 — CAMINHADA" + cena ao ar livre, marcando a disposição que antes não tinha.
- **Slide 6 — Momento 5 (fim do dia/prova):** "22h10 — DORMIU BEM" + cena de descanso com reflexão curta em primeira pessoa: "Depois de 3 meses, acordo sem dor no joelho."
- **Slide 7 — CTA Final:** "COMECE SEU PRÓPRIO DIA" + botão CTA + social proof + logo.

Cada slide intermediário carrega uma micro-emoção sensorial ("cheiro de café", "música do treino", "sol no rosto") — é o que separa um diário visual de um catálogo.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de momento (2-6):
1. Header superior (8% altura): "{NOME}, {HORA}" esquerda, slide counter direita
2. Foto lifestyle full-bleed ocupa 65% superior do frame (plano médio, luz natural, produto presente mas não centralizado)
3. Faixa inferior creme (27% altura) com:
   - Timestamp accent pequeno uppercase ("06h47 — DESPERTAR")
   - Título da cena em serif (1-2 linhas)
   - Legenda Inter Regular (2-3 linhas, tom primeira pessoa ou observacional)
4. Rodapé (5% altura): timeline horizontal de pontos mostrando avanço do dia + "{BRAND_NAME}" canto

Slide capa (1): retrato vertical do personagem lado esquerdo, headline + subtítulo lado direito em fundo creme. Seta "deslize" coral.
Slide CTA (final): fundo creme quente, headline serif grande, botão CTA coral retangular, social proof em Inter SemiBold, logo canto inferior.

**9:16 (vertical):** NÃO SUPORTADO — carousel nativo Meta apenas em Feed. Para Stories, converter em sequência vertical (um Story por momento).

**16:9:** NÃO SUPORTADO. Wide horizontal destrói o senso de "página de diário".

## Prompt Template Nano Banana Pro

**Contexto geral para TODOS os slides:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Consistent 80px safe-zone, header "{CHARACTER_NAME}, {TIMESTAMP}" top-left, brand "{BRAND_NAME}" footer
- Style: editorial lifestyle diary, warm natural light, iPhone-cinematic, correct spelling mandatory, no shadows behind text

### Slide 1 (Capa)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a "Day in the Life" lifestyle carousel about {LIFESTYLE_TOPIC} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Left half (45% width): medium portrait of "{CHARACTER_DESCRIPTION}" in natural morning light near a window, soft shadows, warm color grading, documentary lifestyle feel, no direct camera stare (gaze slightly off-camera)
- Right half (55% width): warm cream background {BG_PRIMARY} with subtle 3% film grain
- Small label top-right "UM DIA COM {BRAND_SHORT}" in Inter Bold uppercase 20pt {ACCENT}, letter-spacing +3
- Main headline "{COVER_HEADLINE}" Playfair Display Bold 52pt {TEXT_PRIMARY}, max 3 lines, left-aligned below label
- Subheadline "{COVER_SUBHEADLINE}" Inter Regular 22pt {TEXT_MUTED}, max 2 lines
- Bottom-right: small coral arrow "←" with caption "deslize" Inter Medium 18pt
- Top-right corner: slide counter "1/{TOTAL_SLIDES}" Inter Medium navy 60% opacity
- Bottom-left: "{BRAND_NAME}" brand mark Inter Regular 16pt navy 70% opacity

STYLE: editorial lifestyle magazine cover, warm diary aesthetic, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Character portrait
2. Cover headline
3. Subheadline
4. Swipe indicator
5. Brand/counter
```

### Slide 2-N (Momento do Dia)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for "Day in the Life" carousel about {LIFESTYLE_TOPIC} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Top header strip (8% height): "{CHARACTER_NAME}, {TIMESTAMP}" in Inter Bold 20pt navy #1A1A2E left-aligned, slide counter "{SLIDE_NUMBER}/{TOTAL_SLIDES}" right-aligned navy 60%
- Upper 65% of frame: full-bleed lifestyle photograph "{SCENE_DESCRIPTION}" showing {CHARACTER_NAME} in {LOCATION} with {PRODUCT_PRESENCE}, natural {LIGHT_MOOD} lighting from {LIGHT_DIRECTION}, medium shot, warm color grading, documentary iPhone-cinematic feel, no over-retouching
- Lower 27% of frame: flat cream background #F5EFE6 with subtle 3% grain, containing:
  - Small uppercase label "{TIMESTAMP_LABEL} — {MOMENT_TAG}" in coral #E94560 Inter Bold 20pt letter-spacing +3
  - Scene title "{SCENE_TITLE}" Playfair Display SemiBold 36pt navy #1A1A2E, max 2 lines
  - Caption "{SCENE_CAPTION}" Inter Regular 20pt warm gray #6B6258, max 3 lines, first-person or observational voice
- Bottom footer (5% height): horizontal timeline of {TOTAL_STEPS} dots showing current position filled coral, "{BRAND_NAME}" Inter Regular 14pt left-bottom navy 60%

STYLE: editorial lifestyle diary, warm natural light, real-life candid feel, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Lifestyle photograph
2. Scene title
3. Caption
4. Timestamp label
5. Header + timeline
```

### Slide Final (CTA)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for "Day in the Life" carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed warm cream background #F5EFE6 with 3% grain, matches diary aesthetic
- Top-center small label "{CLOSING_LABEL}" Inter Bold uppercase 20pt coral #E94560 letter-spacing +3
- Center headline "{CTA_HEADLINE}" Playfair Display Bold 48pt navy #1A1A2E, max 3 lines, center-aligned
- Below headline: rectangular coral #E94560 CTA button with white Montserrat Bold 22pt text "{CTA_TEXT}", 40% width, 8px rounded corners
- Below CTA: social proof line "{SOCIAL_PROOF_LINE}" Inter SemiBold 22pt navy 80%, max 2 lines
- Small lifestyle product shot bottom-right corner (25% width) of "{PRODUCT_FINAL_VISUAL}" on a clean surface with morning light
- Bottom-left: "{BRAND_NAME}" brand mark Inter Regular 16pt navy 70%
- Top-right: counter "{TOTAL_SLIDES}/{TOTAL_SLIDES}" navy 60%

STYLE: warm editorial closing, high-contrast CTA, Output text in {LANGUAGE}

LAYER PRIORITY:
1. CTA button
2. CTA headline
3. Social proof
4. Product shot
5. Brand mark
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `LIFESTYLE_TOPIC` | sim | — | `"A rotina de quem toma creatina aos 60"` |
| `CHARACTER_NAME` | sim | — | `"Carla"` |
| `CHARACTER_DESCRIPTION` | sim | — | `"Brazilian woman 58, short gray hair, casual linen shirt, warm smile"` |
| `BRAND_SHORT` | sim | — | `"DOURAVITA"` |
| `COVER_HEADLINE` | sim | — | `"Um dia com creatina aos 58"` |
| `COVER_SUBHEADLINE` | sim | — | `"A rotina real de quem treina depois dos 55"` |
| `TOTAL_SLIDES` | sim | `"7"` | `"6"` / `"7"` / `"8"` |
| `TOTAL_STEPS` | sim | `"5"` | total slides - 2 de moldura |
| `SLIDE_NUMBER` | sim | — | `"3"` |
| `TIMESTAMP` | sim | — | `"06h47"` |
| `TIMESTAMP_LABEL` | sim | — | `"06h47"` |
| `MOMENT_TAG` | sim | — | `"DESPERTAR"` / `"PÓS-TREINO"` / `"HOME OFFICE"` |
| `SCENE_DESCRIPTION` | sim | — | `"Carla in her kitchen scooping creatine powder into morning coffee, hands visible"` |
| `LOCATION` | sim | — | `"her kitchen"` / `"neighborhood park"` / `"home office desk"` |
| `PRODUCT_PRESENCE` | sim | — | `"matte-black Douravita creatine jar next to her coffee cup, natural placement"` |
| `LIGHT_MOOD` | sim | — | `"warm morning"` / `"bright midday"` / `"golden hour"` / `"soft evening"` |
| `LIGHT_DIRECTION` | sim | — | `"left window"` / `"overhead diffuse"` / `"right side low angle"` |
| `SCENE_TITLE` | sim | — | `"5g antes do treino"` |
| `SCENE_CAPTION` | sim | — | `"Virou ritual. Mesmo antes de acordar, a xícara já tem a dose."` |
| `CTA_HEADLINE` | sim | — | `"E SE HOJE FOSSE O SEU DIA?"` |
| `CTA_TEXT` | sim | `"COMEÇAR AGORA"` | `"COMEÇAR AGORA"` / `"CONHECER"` |
| `CLOSING_LABEL` | não | `"A SUA ROTINA"` | `"A SUA ROTINA"` |
| `SOCIAL_PROOF_LINE` | sim | — | `"+12 mil brasileiros 55+ já fizeram do seu pote uma rotina"` |
| `PRODUCT_FINAL_VISUAL` | sim | — | `"matte-black Douravita creatine 300g jar on linen napkin, morning light"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"lifestyle-editorial"` | `"lifestyle-editorial"` / `"intimista"` / `"aspiracional"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"casual"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (identificação):**
```
Um dia da Carla, 58 anos, depois que ela virou rotina o pote de creatina.

Sem discurso. Só as 5 cenas que ela mandou pra gente.

👉 Deslize e veja o dia dela
☕ Spoiler: começa antes do café
```

**Primary Text — Variação B (curiosidade narrativa):**
```
06h47. Cozinha. Xícara. Uma colher medidora.

Assim começa o dia da Carla — e talvez faça sentido pro seu.

5 cenas de uma rotina real de quem treina depois dos 55.

👆 Deslize
```

**Primary Text — Variação C (conexão direta):**
```
Você já pensou como seria o seu dia com creatina na rotina?

A Carla registrou o dela em 5 cenas.
Manhã, treino, trabalho, caminhada, noite.

Deslize e veja → talvez seja o mesmo seu.
```

**Título do anúncio (headline):**
- A: `Um dia com creatina aos 58`
- B: `A rotina da Carla em 5 cenas`
- C: `Como é um dia depois dos 55`

## Variações A/B do Formato

1. **V1 — Fotografia Amador (iPhone real):** abrir mão de produção e pedir ao próprio cliente real fotos do dia. Mais autêntico, mais UGC, conversão maior em audiências frias e público 55+.
2. **V2 — Ilustração Editorial:** trocar fotos por ilustrações vetoriais warm (estilo The New Yorker digital). Bom para marcas minimalistas/premium; perde identificação mas ganha distinção no feed.
3. **V3 — Cenas em Split (antes/depois do uso):** cada slide mostra dois mini-frames — a cena sem o produto (antes) e com o produto (depois). Mais didático, funciona em categorias novas (cliente não sabe quando usar).

## Compliance (BR)

- **CDC + Art. 37:** cenas e falas atribuídas a pessoa real precisam ter consentimento escrito. Se o personagem é ator/modelo, rodapé deve dizer "imagem ilustrativa".
- **Meta Ads:** claims de resultado ("sem dor no joelho", "levantei 8kg") precisam ser baseados em experiência real da pessoa retratada e não podem ser apresentados como promessa universal.
- **ANVISA (suplementos Douravita):** cenas de uso podem mostrar a dose e o horário. Não pode associar creatina a "cura de osteoartrite" ou qualquer claim médico — restringir a "força", "disposição", "rotina ativa".

## Export Specs

- Formato: PNG (preferido) ou JPG 90%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo aspect ratio, mesmo filtro warm unificado em todos os slides do set
- Nome do arquivo: `C75-{character-slug}-slide-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Timeline horizontal de pontos do rodapé (mais limpa em vetor)
- Logo/selos reais da marca
- Seta "deslize" do slide 1 (ajuste fino de posição)
- QR code / short link no slide CTA
- Legenda de "imagem ilustrativa" se o personagem for ator contratado
- Ajuste final de color grading warm unificado em LUT (todos os slides idênticos em temperatura)

## Erros Comuns

1. **Fotos de stock genéricas:** cena de "senhora sorrindo com copo d'água" matadora por imediatamente parecer catálogo. Se não tem acesso a cliente real, investe em produção lifestyle local — não em stock.
2. **Ausência de timestamp:** sem hora explícita, o carrossel vira álbum de fotos sem narrativa. O "06h47" ancora o espectador na linha do tempo.
3. **Produto no centro de toda cena:** "Day in the Life" funciona quando o produto é coadjuvante, não protagonista. Se o pote aparece gigante em 5 slides, vira catálogo — cai a identificação.
