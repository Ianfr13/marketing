---
id: F261
template_version: 2.0
name: Transformation Before/After (Body)
category: E-Commerce & DTC
subcategory: Health, Fitness & Wellness — Transformation
industry: health
ad_type: static
angles: [transformacao, prova-social, antes-depois, resultado-visivel]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, prova-social, retargeting, programa-assinatura, nutricao-suplemento]
avoid_for: [cold-audience-virgem, audiencia-body-positivity-pura, categoria-nao-fisica]
event_tags: [summer-body, ano-novo, desafio-30-dias, prova-real]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: split-half }
  "4:5":  { pixels: "1080x1350", layout: split-half, recommended: true }
  "9:16": { pixels: "1080x1920", layout: stacked-top-bottom }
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
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — transformação corporal viola diretrizes editoriais" }
    - { id: taboola_feed_square,    reason: "Native — idem" }
    - { id: taboola_midarticle,     reason: "Native — idem" }
    - { id: yt_masthead,            reason: "Wide — split vertical antes/depois quebra" }
    - { id: gdn_leaderboard,        reason: "728x90 — split impossível" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — perde detalhe corporal" }
---

# Transformation Before/After (Body)

Anúncio estático com duas fotos da mesma pessoa lado a lado (ou empilhadas): "antes" e "depois" do programa/produto, timeline explícita, disclaimer obrigatório. Funciona como prova social visual poderosa. Usar para audiência aquecida, retargeting e categorias com resultado fisicamente visível (suplementação, nutrição, treino, longevidade).

## Psicologia

- **Evidência visual direta:** o cérebro confia em evidência visível mais que em qualquer número — imagem lado a lado é "prova" que dispensa copy longo.
- **Identificação por proximidade:** se a pessoa do "antes" parece com o espectador (idade, corpo, contexto), a projeção "posso ser o depois" ativa intenção de compra direta.

## Visual DNA

**Paleta (uso exato):**
- Fundo: neutro clínico (#F5F1EB) ou grafite escuro (#1F1F1F) para contraste
- Texto: off-black (#1A1A1A) ou off-white (#F0ECE4)
- Acento "ANTES": cinza frio (#8A8F9C)
- Acento "DEPOIS": verde-sinal (#2D7A4E) ou azul sinal (#2563EB)
- Labels de timeline: Monoespaçada

**Tipografia:**
- Labels "ANTES" / "DEPOIS": sans-serif condensada Bold caixa alta com tracking amplo
- Datas / dias / métricas: monoespaçada (JetBrains Mono, IBM Plex Mono)
- Headline: Inter SemiBold ou Medium

**Iluminação:** ambas as fotos precisam ter iluminação idêntica — mesma direção de luz, mesma intensidade, mesmo ângulo de câmera, mesmo enquadramento. Isso é CRÍTICO para credibilidade. Se o "depois" tem luz mais favorável, o usuário percebe manipulação e perde confiança.

**Fundo das fotos:** o mesmo nos dois frames (mesma parede, mesma iluminação de quarto). Fundo clean.

**Saturação:** a mesma nos dois frames — sem filtro no "depois". Grade editorial neutra.

## Layout por Aspect Ratio

**1:1 / 4:5 (split horizontal — ig_feed, fb_feed):**
1. Canvas dividido 50/50 verticalmente com linha branca 4px
2. Lado esquerdo: foto "ANTES", label "ANTES · DIA 0" no topo, data/métrica na base ("87 kg")
3. Lado direito: foto "DEPOIS", label "DEPOIS · DIA 90" em verde, métrica ("78 kg")
4. Centro (sobreposto à linha): delta em badge ("−9 KG EM 90 DIAS") em monoespaçada
5. Topo do canvas: headline do programa ("PROTOCOLO LONGEVIDADE 90 DIAS")
6. Base: disclaimer obrigatório em itálico pequeno + CTA
7. Marca e produto na base discreto

**9:16 (stacked top/bottom — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: headline do programa
- 10-50%: foto "ANTES · DIA 0" com label e métrica
- 50-55%: delta central
- 55-92%: foto "DEPOIS · DIA 90"
- 92-98%: disclaimer obrigatório
- 98-100%: marca micro

**16:9:** NÃO SUPORTADO. Split lado-a-lado perde a verticalidade do corpo humano em wide. Para banner wide, fazer 2 fotos em faixa horizontal estreita mas a qualidade de leitura cai muito.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Transformation Before/After body ad in {ASPECT_RATIO} aspect ratio for {PROGRAM_NAME}.

COMPOSITION (vertical split 50/50):
- Canvas divided vertically 50/50 by a 4px white line
- Both halves: {BACKGROUND_COLOR} solid clean background, same lighting setup across both photos
- LEFT half ("ANTES · DIA 0"):
  • Top label: "ANTES · DIA 0" in uppercase condensed sans-serif bold, cool gray #8A8F9C, wide tracking
  • Center: photorealistic three-quarter portrait of {SUBJECT_DESCRIPTION} photographed at {PHOTO_DAY_0_DESCRIPTION}, identical camera angle, identical lighting from same direction as RIGHT half
  • Bottom metric: "{METRIC_BEFORE}" in monospace typography, charcoal
- RIGHT half ("DEPOIS · DIA {DURATION}"):
  • Top label: "DEPOIS · DIA {DURATION}" in uppercase condensed sans-serif bold, accent color {ACCENT_COLOR}
  • Center: photorealistic three-quarter portrait of the SAME {SUBJECT_DESCRIPTION} after {DURATION} days of {PROGRAM_NAME}, identical camera angle, identical lighting, identical background, identical clothing category (same tee and shorts), showing realistic body recomposition {TRANSFORMATION_DETAIL}
  • Bottom metric: "{METRIC_AFTER}" in monospace typography, accent color
- Center of canvas (overlaid on dividing line): badge "{DELTA_BADGE}" (example: "−9 KG EM 90 DIAS") in monospace bold, pill-shaped background in accent color
- Top of canvas: program headline "{HEADLINE}" in Inter SemiBold, off-black, max 2 lines
- Bottom of canvas: italic disclaimer "{DISCLAIMER}" in small serif italic + CTA button "{CTA_TEXT}"
- Bottom corner: brand wordmark discreet

STYLE:
- Honest transformation photography, documentary feel, identical lighting on both frames (credibility depends on this)
- No filter, no contrast enhancement on "DEPOIS" side
- Subject looks realistic, not gym bro extreme, natural body change consistent with the duration
- All text elements flat solid colors with correct spelling mandatory
- Clinical grade, not before/after diet-scam aesthetic
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Both subject portraits (must stay together)
2. ANTES / DEPOIS labels
3. Delta badge
4. Metrics before/after
5. Headline
6. Disclaimer
7. CTA

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stacked layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10%): program headline "{HEADLINE}"
- Upper half (10-50%): "ANTES · DIA 0" photo with label on top-left and metric bottom-right
- Middle (50-55%): delta badge "{DELTA_BADGE}" horizontal pill centered
- Lower half (55-92%): "DEPOIS · DIA {DURATION}" photo with accent label on top-left and accent metric bottom-right
- Near bottom (92-98%): disclaimer small italic
- Bottom (98-100%): brand wordmark

Everything else (identical lighting, identical framing, identical background, no filter, honest photography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PROGRAM_NAME` | sim | — | `"Protocolo Longevidade 90 Dias Douravita"` |
| `SUBJECT_DESCRIPTION` | sim | — | `"Brazilian man age 58, medium-athletic build, short gray beard, wearing black fitted tee and gray shorts, neutral expression"` |
| `PHOTO_DAY_0_DESCRIPTION` | sim | `"natural lighting, neutral pose hands relaxed"` | |
| `TRANSFORMATION_DETAIL` | sim | — | `"visible but realistic muscle definition in arms and shoulders, slight abdominal leaning, better posture, skin appears healthier"` |
| `DURATION` | sim | `"90"` | `"30"` / `"60"` / `"90"` |
| `METRIC_BEFORE` | sim | — | `"87 KG · 22% GORDURA"` |
| `METRIC_AFTER` | sim | — | `"82 KG · 18% GORDURA"` |
| `DELTA_BADGE` | sim | — | `"−5 KG · −4% GORDURA EM 90 DIAS"` |
| `HEADLINE` | sim | — | `"PROTOCOLO LONGEVIDADE\n90 DIAS · RESULTADO REAL"` |
| `DISCLAIMER` | sim | `"*Resultado individual. Não representa média de usuários."` | |
| `BACKGROUND_COLOR` | sim | `"#F5F1EB"` | `"#F5F1EB"` / `"#1F1F1F"` |
| `ACCENT_COLOR` | sim | `"#2D7A4E"` | `"#2D7A4E"` / `"#2563EB"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` / `"fitness-program"` |
| `PRODUCT_STYLE` | sim | `"documentary-clinical"` | `"documentary-clinical"` / `"editorial-wellness"` |
| `TONE` | sim | `"honest-evidence"` | `"honest-evidence"` / `"subtle-proud"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"QUERO O PROTOCOLO"` | `"VER PROGRAMA COMPLETO"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (prova direta):**
```
Antes do protocolo: 87 kg, 22% de gordura, acordando cansado.
90 dias depois: 82 kg, 18% de gordura, 2 kg de massa magra a mais.

Mesmo homem. Mesmo prato. Só adicionou creatina, colágeno e treino guiado — o Protocolo Longevidade da Douravita.

O resultado é individual. O método é o mesmo.
```

**Primary Text — Variação B (honestidade técnica):**
```
Essa foto não tem filtro. Mesma luz, mesma camera, mesmo fundo, mesmo enquadramento.

A única variável: 90 dias seguindo o Protocolo Longevidade Douravita.

Por que mostramos assim? Porque a gente sabe que antes/depois na internet virou sinônimo de golpe — e a prova honesta é a única que continua valendo.
```

**Primary Text — Variação C (espelho com audiência 55+):**
```
Ele tem 58. Mesma idade média dos leitores aqui.
Não é atleta, não mora em cabine hiperbárica, não faz jejum intermitente de 72h.

Só seguiu 90 dias de um protocolo simples: 3g de creatina, 10g de colágeno, 3 treinos/semana.

Essa foto é dele. Dia 0 e dia 90.
```

**Título do anúncio (headline):**
- A: `90 dias. Mesma luz. Resultado real.`
- B: `Protocolo Longevidade — prova visível`
- C: `De 22% para 18% em 90 dias`

## Variações A/B do Formato

1. **V1 — Triptico 30-60-90:** em vez de 2 fotos, 3 fotos (dia 0, dia 30, dia 60, dia 90) em 3 frames lado a lado com tag de dia. Mostra progressão gradual, combate objeção "o depois foi photoshop".
2. **V2 — Fundo Preto + Alto Contraste:** ambas as fotos sobre fundo #1F1F1F, sujeito iluminado com rim-light editorial. Mais dramático, audiência mais jovem.
3. **V3 — Métrica Quantitativa em Gráfico:** adicione mini gráfico de barras ao centro mostrando evolução de kg/gordura/massa magra semanalmente. Mais técnico, audiência racional.

## Compliance (BR)

- **CDC + CONAR:** formatos antes/depois em saúde/estética têm vigilância redobrada desde 2023. Disclaimer obrigatório em fonte legível ≥12pt: "*Resultado individual. Não representa média de usuários".
- **Meta Ads (POLÍTICA RIGOROSA):** antes/depois corporal em saúde reprova facilmente. Fontes comuns de reprovação: prometer perda de peso específica, close-ups de abdômen/partes do corpo, linguagem que incite body-shame. Mitigar: sempre 3/4 ou corpo inteiro, nunca closeup de barriga isolado.
- **ANVISA:** suplementos não podem "emagrecer" ou "definir corpo" diretamente — a transformação é resultado do combo (produto + treino + dieta). Deixar isso EXPLÍCITO no post e no disclaimer.
- **Produto saúde (Douravita):** usar modelo real com consentimento por escrito documentado, idade ≥18 anos, laudo médico atestando que resultado foi em programa supervisionado.

## Export Specs

- Formato: PNG (preservar credibilidade de pixel) ou JPG 95% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F261-{sujeito-codigo}-{programa}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo Douravita em wordmark fino (rodapé)
- QR code ou URL
- Selo ANVISA / registro do suplemento
- Assinatura do modelo (consentimento visual)
- Termos legais grandes ("*Resultado individual...")
- Marca d'água de data/hora das fotos originais (credibilidade)

## Erros Comuns

1. **Iluminação diferente nos dois frames:** é o erro #1 e destrói credibilidade. O "DEPOIS" com luz mais favorável = usuário percebe manipulação instantaneamente. Mesma luz, mesmo ângulo, sempre.
2. **Tempo de transformação irrealista:** "−15 kg em 30 dias" acende alarme de golpe + reprovação Meta. Transformações realistas: −3 a −7 kg em 90 dias, +1 a +3 kg de massa magra em 90 dias.
3. **Closeup de barriga/partes isoladas:** reprovação Meta quase certa. Sempre 3/4 ou corpo inteiro, roupas visíveis, expressão neutra facial.
