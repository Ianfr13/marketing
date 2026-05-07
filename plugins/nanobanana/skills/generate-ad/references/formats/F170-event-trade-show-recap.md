---
id: F170
template_version: 2.0
name: Event / Trade Show Recap
category: B2B, SaaS & Lead Gen
subcategory: Events & Moments
industry: multi
ad_type: static
angles: [authority, social-proof, event-fomo, brand-presence]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [brand-awareness, post-event-followup, thought-leadership, community]
avoid_for: [flash-sale, cold-conversion, impulse-ecommerce]
event_tags: [trade-show, conference, summit, launch-event]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Native",      aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_midarticle,  name: "Taboola Midarticle",     aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: fb_marketplace,      reason: "Marketplace é consumer-ecommerce, não B2B events" }
    - { id: meta_audience_network, reason: "Formato complexo, baixa qualidade em AN" }
    - { id: gdn_leaderboard,     reason: "728x90 — foto do evento + stats perde detalhe" }
    - { id: gdn_mobile_banner,   reason: "320x50 — inviável" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem" }
    - { id: fb_right_column,     reason: "Low-res desktop — números e foto ilegíveis" }
---

# Event / Trade Show Recap

Anúncio estático pós-evento mostrando a presença da marca em feira, conferência ou summit, com foto do stand/palco, métricas do evento e CTA para conectar. Usar como reforço de autoridade pós-feira ou para aquecer audiência de "já viu nossa marca no setor".

## Psicologia

- **Validação por presença física:** ver a marca em evento setorial ativa heurística "se estão na feira, são sérios" — transferência de autoridade do evento para a marca.
- **FOMO retrospectivo:** "visitamos 2.300 pessoas no Arnold Classic" faz quem não foi sentir que perdeu — induz a querer estar na próxima interação.

## Visual DNA

**Paleta (uso exato):**
- Fundo: fotográfico (foto do evento) com overlay escuro gradiente 50%, ou #0F172A sólido
- Sobreposição de texto: branco #FFFFFF
- Métricas destaque: amarelo #FBBF24, verde-neon #10B981 ou cor de marca
- Nome do evento: caixa alta em cor de marca
- CTA: branco sólido com texto preto, ou accent neon

**Tipografia:**
- Label "EVENTO / RECAP": Bebas Neue ou Oswald 24-30pt caixa alta letter-spacing amplo
- Headline: Montserrat Bold 42-48pt em 2 linhas
- Números/métricas: Montserrat Black 48-64pt
- Nome do evento: Montserrat Bold 28pt
- CTA: Montserrat Bold caixa alta 22pt

**Iluminação da foto do evento:** foto autêntica com iluminação de ambiente (flash de palco, luz de pavilhão, bandeirolas). Sem retoque "stock". Color grading cinematográfico leve (teal-orange suave) para coesão entre fotos diferentes.

**Fundo:** foto ocupa 60-80% do frame com overlay escuro gradiente (do topo para o meio) permitindo legibilidade do texto. Noise 3%.

**Saturação:** moderada — a foto do evento é o atmosférico; texto dominante em branco limpo.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Foto full-bleed do evento (stand, palestra, público) como fundo
2. Overlay escuro gradiente do topo (60% opacidade no topo, 20% no centro, 60% no bottom)
3. Top-left: Label "RECAP" pequeno + nome do evento
4. Centro/meio: Headline em 2 linhas ocupando 25% vertical
5. Caixa horizontal inferior com 3 métricas destaque lado a lado ("3 dias", "2.300 visitantes", "47 parcerias")
6. Bottom: CTA pill + data do evento

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 5-45%: Foto full-bleed vertical com overlay gradiente
- 45-55%: Label RECAP + nome do evento
- 55-75%: Headline + 3 métricas empilhadas verticalmente
- 75-88%: CTA pill
- 88-95%: Data do evento

**16:9 (suportado — taboola, yt_masthead):**
- Split 50/50 OU fullbleed com overlay. Modo split: esquerda = foto do evento; direita = label + headline + métricas + CTA.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cinematic Event / Trade Show Recap Card in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout, photo-led):
- Background: full-bleed photograph of {EVENT_SCENE_DESCRIPTION}, authentic event atmosphere, stage lighting or convention hall ambient light, cinematic color grading with subtle teal-orange tones, slight motion blur for realism
- Overlay: dark gradient from top (60% opacity black) fading to 20% at center, back to 55% opacity at bottom, 3% noise texture
- Top-left (5-15%): small pill-shaped label "{EVENT_LABEL}" in Bebas Neue uppercase 24pt with wide letter-spacing, white color on transparent
- Just below label: event name "{EVENT_NAME}" in Montserrat Bold 28pt white
- Center-upper (20-45%): headline "{HEADLINE}" in Montserrat Bold 46pt white, max 2 lines, left-aligned
- Center-lower (55-75%): horizontal row of 3 metric boxes, each on a transparent 15% white background rounded rectangle:
  - Box 1: large number "{METRIC_1_NUMBER}" in Montserrat Black 52pt {ACCENT_COLOR}, label "{METRIC_1_LABEL}" in Inter Regular 18pt white below
  - Box 2: "{METRIC_2_NUMBER}" in {ACCENT_COLOR}, "{METRIC_2_LABEL}" below
  - Box 3: "{METRIC_3_NUMBER}" in {ACCENT_COLOR}, "{METRIC_3_LABEL}" below
- Bottom (80-92%): pill-shaped CTA button "{CTA_TEXT}" in solid white #FFFFFF with black bold text, 60% width centered
- Bottom strip (92-98%): event date "{EVENT_DATE}" in Inter Regular 18pt white at 80% opacity, centered

STYLE:
- Cinematic event-recap aesthetic, like a conference highlight reel
- Photography realistic, authentic event atmosphere (not studio-shot)
- All text typography flat solid color with correct spelling mandatory
- Overlay gradient crucial for text legibility over photo
- Metrics must read immediately — large numbers dominant
- Readable at Instagram thumbnail size (~200px)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Three metric boxes
3. Event name
4. CTA button
5. Event recap label
6. Event date strip

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical:
- Safe zones: avoid top 250px and bottom 250px
- Top (5-45%): Event photo full-bleed, vertical crop, overlay gradient
- 45-55%: Event label + event name
- 55-75%: Headline + 3 metric boxes stacked vertically (one per row, each full-width)
- 75-88%: CTA pill full-width
- 88-95%: Event date centered
- Everything else identical to base
```

### Override 16:9 (Taboola/Masthead)

```
Replace COMPOSITION with split:
- Left 50%: event photograph
- Right 50%: dark solid background with label, event name, headline, metrics horizontal row, CTA, date — all stacked
- Everything else identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_STYLE` | sim | — | `"cinematic-event"` |
| `PRODUCT_CATEGORY` | sim | — | `"event-recap"` |
| `EVENT_LABEL` | sim | `"RECAP"` | `"COBERTURA"` / `"EVENTO"` / `"EM REVIEW"` |
| `EVENT_NAME` | sim | — | `"Arnold Classic South America 2026"` |
| `EVENT_SCENE_DESCRIPTION` | sim | — | `"modern exhibition booth with Douravita brand, crowd of fitness enthusiasts 40-60 engaging with staff, product display visible, warm stage lighting"` |
| `EVENT_DATE` | sim | — | `"Abril 2026 • São Paulo"` |
| `HEADLINE` | sim | — | `"Levamos a ciência da creatina 55+ para 2.300 pessoas."` |
| `METRIC_1_NUMBER` | sim | — | `"3"` |
| `METRIC_1_LABEL` | sim | — | `"dias de evento"` |
| `METRIC_2_NUMBER` | sim | — | `"2.300"` |
| `METRIC_2_LABEL` | sim | — | `"visitantes no stand"` |
| `METRIC_3_NUMBER` | sim | — | `"47"` |
| `METRIC_3_LABEL` | sim | — | `"novas parcerias"` |
| `ACCENT_COLOR` | sim | `"#FBBF24"` | `"#FBBF24"` / `"#10B981"` |
| `CTA_TEXT` | sim | `"Ver cobertura completa"` | `"Quero a próxima"` / `"Ler o recap"` |
| `TONE` | sim | `"authoritative-celebratory"` | — |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | — |
| `ASPECT_RATIO` | sim | `"4:5"` | — |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (recap + convite):**
```
3 dias. 2.300 visitantes no nosso stand. 47 clínicas e academias assinaram parceria.

O Arnold Classic South America 2026 foi exatamente o que a gente esperava — e mais um pouco.

Obrigado a quem passou lá. E pra quem não foi: a gente leva a Douravita pro seu estado também.

👉 Ver cobertura completa no link.
```

**Primary Text — Variação B (autoridade setorial):**
```
Sabe por que a Douravita foi o único suplemento 55+ no palco principal do Arnold Classic?

Porque a Dra. Juliana Lemos (nossa nutricionista sênior) foi convidada a falar sobre protocolo de creatina para longevidade.

Sala cheia. 800 pessoas. E o material está online.
```

**Primary Text — Variação C (FOMO pra próximo):**
```
Se você não esteve no Arnold Classic esse ano, a gente te mostra o que perdeu — e como entrar na próxima lista VIP.

2.300 visitantes. 47 parcerias fechadas no local. 3 dias intensos.

Cobertura + lista de próximos eventos:
```

**Título do anúncio (headline):**
- A: `Recap Arnold Classic 2026`
- B: `2.300 pessoas no nosso stand`
- C: `Cobertura completa do evento`

## Variações A/B do Formato

1. **V1 — Foto de palestra hero:** troque foto do stand por foto de palestrante no palco (Dra. Juliana com microfone). Comunica thought leadership, menos "retail trade-show".
2. **V2 — Carrossel visual (3 fotos empilhadas):** 3 mini-fotos do evento em strip horizontal ao invés de uma hero. Mais densidade de momentos, reduz impacto de cada foto.
3. **V3 — Quote sobre foto:** overlay citação de palestrante/cliente sobre a foto ("Nunca vi um stand tão cheio" — visitante). Personaliza e humaniza.

## Compliance (BR)

- **Direito de imagem:** fotos com pessoas identificáveis precisam autorização individual OU serem desfocadas — evento público (feira) geralmente tem autorização implícita via termos de inscrição.
- **CDC:** métricas exibidas (2.300 visitantes, 47 parcerias) precisam ser verdadeiras e verificáveis.
- **Meta Ads:** nomear marcas de eventos terceiros (Arnold Classic, RunBrasil) pode requerer autorização; safest usar descrições genéricas se não for cross-promotion formalizada.
- **Produto saúde (Douravita):** conteúdo de palestra em evento não pode ser comercializado/usado como alegação terapêutica em anúncio — manter em "presença", não "endosso".

## Export Specs

- Formato: JPG 90% recomendado (foto-heavy, PNG aumenta peso desnecessariamente) (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F170-{evento-slug}-{variante}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Foto REAL do evento (crítico — modelo não fotografa eventos reais; usar backdrop gerado como placeholder e substituir)
- Logo Douravita discreto
- Logo/assinatura do evento (com autorização)
- URL curta da cobertura completa
- Selos de parceiros/patrocinadores
- Data exata em calendário visual
- Tags @handles dos palestrantes ou parceiros

## Erros Comuns

1. **Foto genérica/stock de "evento":** modelo tende a gerar foto genérica que não tem identidade do evento real. Sempre substituir por foto autêntica na pós-produção.
2. **Métricas infladas:** números redondos tipo "10.000 visitantes" soam marketing; "2.300" é crível e mais convincente que "+2 mil".
3. **Sem clear next step:** recap sem CTA acionável ("ver cobertura", "próximo evento") perde oportunidade — cada pixel do anúncio precisa levar a uma ação.
