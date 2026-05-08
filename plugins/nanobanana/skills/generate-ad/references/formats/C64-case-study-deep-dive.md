---
id: C64
template_version: 2.0
name: Case Study Deep-Dive
category: E-Commerce & DTC
subcategory: Proof Carousel
industry: multi
ad_type: carousel
angles:
- prova-social
- transformacao
- autoridade
- resultado
- credibilidade
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- lead-gen
- brand-authority
- social-proof
- retargeting
avoid_for:
- cold-awareness-amplo
- premium-luxo-minimalista
- flash-sale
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
    reason: Reels é vídeo — converter em vídeo depoimento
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
  BG_PRIMARY: '#1A1A2E'
  ACCENT: '#10B981'
---

# Case Study Deep-Dive

Carrossel de estudo de caso profundo de UM único cliente — cada slide documenta uma fase da jornada (perfil, problema, solução, execução, resultado numérico, depoimento, CTA). Converte bem em MOFU e BOFU porque oferece prova única, detalhada e humanizada — muito mais persuasiva que "+5000 satisfeitos".

## Psicologia

- **Identificação específica:** leitor se reconhece em UMA pessoa concreta ("54 anos, dor no joelho, Curitiba") muito melhor que em estatística agregada. Specificity trumps scale.
- **Jornada completa visível:** mostrar antes → durante → depois com dados mensuráveis elimina a objeção "será que funciona pra mim?" e cria roteiro mental de compra.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: off-white editorial (#FAFAF5) — textura revista
- Headings: navy #1A1A2E
- Texto body: grafite #374151
- Accent antes/baseline: cinza frio #9CA3AF
- Accent depois/resultado: verde-prova #10B981 (ganhos) ou coral #E94560 (reduções)
- Slide capa e CTA: fundo navy #1A1A2E com foto grande do cliente

**Tipografia:**
- Nome do cliente (capa): Playfair Display Bold 72pt (serif editorial)
- Label fase ("PROBLEMA", "SOLUÇÃO", "RESULTADO"): Inter Bold uppercase 20pt letter-spacing +3
- Headings slide: Montserrat Bold 40pt navy
- Número de resultado (gigante): Montserrat Black 180pt verde #10B981
- Body: Inter Regular 22pt grafite, line-height 1.5
- Depoimento (aspas): Playfair Display Italic 28pt navy
- CTA: Montserrat Bold uppercase 26pt

**Iluminação:** foto do cliente em natural window light, 45° vinda de top-left, soft mas com modelagem clara no rosto. Drop shadow 45° blur 18px opacidade 25%. Foto não deve ter cara de stock — preferir estilo "documental" ou "retrato editorial honesto".

**Fundo:** flat color + 3% noise, fina linha horizontal navy 1px separando fases. Nos slides de dados, pequeno gráfico minimalista (barra ou linha) em vetor flat.

**Consistência entre slides:** header "ESTUDO DE CASO | {CLIENT_FIRST_NAME}" top-left, slide counter top-right, footer com progresso de fase ("01 PERFIL — 02 PROBLEMA — 03 SOLUÇÃO...") sublinhado na fase atual.

## Sequência de Slides

**Total: 8 slides (flexível 6-9).** Estrutura padrão Case Study:

- **Slide 1 — Capa:** foto retrato do cliente + nome + idade + cidade + label "ESTUDO DE CASO" + tagline curta ("Depois de 6 meses").
- **Slide 2 — Perfil:** quem é o cliente (bullet de contexto: profissão, rotina, tentou o quê antes).
- **Slide 3 — Problema:** dor específica com dado baseline ("IMC 32, 12kg acima do ideal, exames alterados").
- **Slide 4 — Tentativas falhas:** o que tentou antes e por que não funcionou (reduz ceticismo: "já tentei tudo").
- **Slide 5 — Solução/Método:** como o produto/protocolo entrou na rotina. Detalhe acionável (dose, frequência, combinação).
- **Slide 6 — Execução ao longo do tempo:** timeline 30/60/90 dias com micro-resultados.
- **Slide 7 — Resultado final (números):** número gigante verde + antes/depois mensurável ("12kg — 8% gordura").
- **Slide 8 — Depoimento + CTA:** quote em serif + foto do cliente sorrindo + CTA.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides narrativos (2-6):
1. Header (8%): "ESTUDO DE CASO | {CLIENT_FIRST_NAME}" navy esquerda, counter direita
2. Label de fase ("PROBLEMA", "SOLUÇÃO") em verde accent uppercase pequeno topo
3. Heading do slide (40pt navy) abaixo do label
4. Body 4-5 linhas em grafite
5. Elemento visual à direita: foto documental ou micro-gráfico
6. Footer (10%): progresso horizontal das 7 fases com atual sublinhada em verde

Slide capa (1): foto retrato grande navy-tintada à esquerda, label + nome + idade + cidade + tagline à direita em serif.
Slide resultado (7): número gigante verde centro + delta antes/depois em flanking.
Slide CTA (8): quote em aspas serif centro, foto cliente menor bottom-left, CTA retangular verde bottom-right.

**9:16 (vertical):** NÃO SUPORTADO — carousel nativo Meta apenas em Feed. Converter em sequência de Stories ou vídeo depoimento.

**16:9:** NÃO SUPORTADO. Wide horizontal descaracteriza o ritmo documental vertical.

## Prompt Template Nano Banana Pro

**Contexto geral para TODOS os slides:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Header "ESTUDO DE CASO | {CLIENT_FIRST_NAME}" top-left, counter top-right, phase-progress footer
- Style: editorial documentary case study, correct spelling mandatory, no shadows behind text, no stock-photo look

### Slide 1 (Capa)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a Case Study Deep-Dive carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: {BG_PRIMARY} with 4% film grain, subtle radial gradient from left
- Left half (50% width): documentary editorial portrait of "{CLIENT_VISUAL_DESCRIPTION}", natural window light from 45 degrees top-left, soft shadow modeling, honest non-stock expression, slight navy color grade to blend with background
- Right half (50% width): top label "ESTUDO DE CASO" in {ACCENT} Inter Bold uppercase 22pt letter-spacing +3
- Below label: client name "{CLIENT_NAME}" in white Playfair Display Bold 72pt
- Below name: "{CLIENT_AGE} anos, {CLIENT_CITY}" in white Inter Regular 26pt 85% opacity
- Mid-right: tagline "{CAPE_TAGLINE}" in white Inter SemiBold 30pt max 3 lines
- Bottom-right: small coral arrow ">" with caption "a jornada completa" Inter Medium 18pt white 80%
- Top-right: counter "1/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 14pt white 60%

STYLE: editorial documentary cover, portrait feels honest and Brazilian, Output text in {LANGUAGE}, correct spelling mandatory

LAYER PRIORITY:
1. Client portrait
2. Client name
3. Tagline
4. "ESTUDO DE CASO" label
5. Age/city
6. Swipe indicator / brand / counter
```

### Slide 2-6 (Narrativa de Fase)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Case Study Deep-Dive carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: editorial off-white #FAFAF5 with 3% grain
- Top header (8% height): "ESTUDO DE CASO | {CLIENT_FIRST_NAME}" in Inter Bold uppercase 18pt navy #1A1A2E letter-spacing +2, counter "{SLIDE_NUMBER}/{TOTAL_SLIDES}" right-side navy 60%
- Below header: phase label "{PHASE_LABEL}" in green #10B981 Inter Bold uppercase 20pt letter-spacing +3
- Below label: slide heading "{SLIDE_HEADING}" in Montserrat Bold 42pt navy, max 2 lines
- Main content area split:
  - Left column (55% width): body paragraph "{SLIDE_BODY}" in Inter Regular 22pt graphite #374151, max 6 lines, line-height 1.5
  - Right column (40% width): {VISUAL_ELEMENT_DESCRIPTION} — either documentary editorial photo or minimal flat vector micro-chart
- Bottom footer (10% height): horizontal phase progress "{PHASE_PROGRESS_STRING}" in Inter Medium 14pt navy 60%, current phase underlined green
- Bottom-left: "{BRAND_NAME}" Inter Regular 14pt

STYLE: editorial documentary case study page, clean typographic hierarchy, flat colors except photo, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Slide heading
2. Body paragraph
3. Visual element
4. Phase label
5. Header + footer
```

### Slide 7 (Resultado em Números)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Case Study Deep-Dive carousel, RESULT slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: editorial off-white #FAFAF5 with 3% grain
- Top header identical to narrative slides
- Phase label "RESULTADO" in green #10B981 Inter Bold uppercase 22pt letter-spacing +3
- Center: massive hero number "{RESULT_NUMBER}" in Montserrat Black 220pt green #10B981, flat solid color, zero text shadow
- Below hero number: result unit/label "{RESULT_UNIT_LABEL}" in Inter Bold 30pt graphite
- Left-bottom: baseline callout "Antes: {BEFORE_METRIC}" in Inter Regular 22pt gray #9CA3AF with strike-through
- Right-bottom: after callout "Depois: {AFTER_METRIC}" in Inter SemiBold 22pt green #10B981
- Below the comparison: small minimalist flat bar chart or progress line in green showing trajectory
- Bottom footer phase progress and brand

STYLE: documentary data visualization, number dominates, clean flat vectors, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Hero result number
2. Result unit label
3. Before/after comparison
4. Trajectory chart
5. Header + footer
```

### Slide 8 (Depoimento + CTA)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for Case Study Deep-Dive carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: deep navy #1A1A2E with 4% grain, bookend with slide 1
- Top area: large opening quote mark in green #10B981 at 35% frame height
- Center: testimonial quote "{CLIENT_QUOTE}" in Playfair Display Italic 34pt white, max 5 lines
- Below quote: "— {CLIENT_NAME}, {CLIENT_AGE}" in Inter SemiBold 20pt white 80%
- Bottom-left corner: small circular photo crop of {CLIENT_VISUAL_DESCRIPTION}, 20% frame height
- Bottom-right: rectangular green #10B981 CTA button with white bold text "{CTA_TEXT}", 40% width, 8px rounded corners
- Below CTA button: micro line "{CTA_MICRO}" in Inter Regular 18pt white 70%
- Top-right: counter "{TOTAL_SLIDES}/{TOTAL_SLIDES}" white 60%

STYLE: editorial testimonial bookend, high contrast CTA, honest portrait crop, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Testimonial quote
2. CTA button
3. Client photo + attribution
4. Quote mark
5. Brand/counter
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CLIENT_NAME` | sim | — | `"Marcos Bressan"` |
| `CLIENT_FIRST_NAME` | sim | — | `"Marcos"` |
| `CLIENT_AGE` | sim | — | `"62"` |
| `CLIENT_CITY` | sim | — | `"Curitiba"` |
| `CLIENT_VISUAL_DESCRIPTION` | sim | — | `"brazilian man 62 years old, short gray hair, honest smile, casual navy polo shirt, natural skin, documentary portrait"` |
| `CAPE_TAGLINE` | sim | — | `"Depois de 6 meses, voltou a jogar futebol com os netos"` |
| `TOTAL_SLIDES` | sim | `"8"` | `"6"` / `"8"` / `"9"` |
| `SLIDE_NUMBER` | sim | — | `"3"` |
| `PHASE_LABEL` | sim | — | `"PROBLEMA"` / `"SOLUÇÃO"` / `"EXECUÇÃO"` |
| `PHASE_PROGRESS_STRING` | sim | — | `"01 Perfil — 02 Problema — 03 Solução — 04 Execução — 05 Resultado"` |
| `SLIDE_HEADING` | sim | — | `"Fadiga desde os 55 — exames normais"` |
| `SLIDE_BODY` | sim | — | `"Marcos dormia 8h e acordava cansado. Cardiologista disse que estava tudo certo. A energia ia embora às 14h todo dia."` |
| `VISUAL_ELEMENT_DESCRIPTION` | sim | — | `"candid photo of subject sitting on couch looking tired in afternoon light"` |
| `RESULT_NUMBER` | sim | — | `"12"` |
| `RESULT_UNIT_LABEL` | sim | — | `"KG PERDIDOS EM 6 MESES"` |
| `BEFORE_METRIC` | sim | — | `"IMC 32 / 92kg"` |
| `AFTER_METRIC` | sim | — | `"IMC 26 / 80kg"` |
| `CLIENT_QUOTE` | sim | — | `"Eu jurava que era idade. Era só creatina e 30 minutos de sol por dia."` |
| `CTA_TEXT` | sim | `"QUERO COMEÇAR"` | `"CONHECER MÉTODO"` |
| `CTA_MICRO` | não | — | `"Protocolo completo — 7 dias grátis"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"documental-honesto"` | `"documental-honesto"` / `"jornalistico"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"editorial"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (narrativa humana):**
```
Marcos tem 62. Achava que a energia baixa era idade.

6 meses depois de 3 ajustes simples, ele voltou a jogar pelada com os netos.

A jornada completa está aqui em 8 slides — desliza.
```

**Primary Text — Variação B (prova numérica):**
```
12kg perdidos. IMC de 32 para 26. Sem dieta, sem academia nova.

O que o Marcos mudou? 3 hábitos e 1 creatina por dia.

Desliza pra ver cada fase da jornada.
```

**Primary Text — Variação C (identificação):**
```
"Eu jurava que era idade."

Se você passou dos 55 e sente a energia cair às 14h, esse caso é pra você.

6 slides de estudo de caso real — Marcos, 62, Curitiba.
```

**Título do anúncio (headline):**
- A: `62 anos, -12kg em 6 meses`
- B: `Estudo de caso: Marcos`
- C: `Não era idade`

## Variações A/B do Formato

1. **V1 — Foto Profissional Polaroid:** trocar fundo off-white por moldura polaroid (borda branca 30px + data escrita à mão no rodapé). Percebido como "álbum pessoal", aumenta autenticidade e CTR em audiência 55+.
2. **V2 — Case com Vídeo-Placeholder:** slide 1 mostra play-button sobreposto à foto — sugere depoimento em vídeo na landing. Aumenta cliques do feed mas reduz conclusão do carrossel.
3. **V3 — 3 Clientes Mini-Cases:** em vez de deep-dive em 1 cliente, 3 mini-cases de 2 slides cada. Menos profundo mas cobre mais objeções (idades/problemas diferentes).

## Compliance (BR)

- **CDC + Art. 37:** case deve ser verdadeiro e autorizado por escrito pelo cliente. Dados numéricos (kg, IMC, exames) precisam bater com documentos. Foto precisa de release assinado.
- **Meta Ads:** testemunho de resultado em saúde precisa incluir disclaimer ("resultado individual, não representa todos"). Sem isso, risco de reprovação.
- **ANVISA (suplementos Douravita):** não associar creatina a perda de peso como claim direto — enquadrar como "energia e desempenho", deixar o peso como consequência do comportamento (dieta, movimento).

## Export Specs

- Formato: PNG (preferido) ou JPG 90%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo aspect ratio em todos os slides do set
- Nome do arquivo: `C64-{cliente-slug}-slide-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Seta "deslize" precisa
- Logo Douravita real
- QR code / short link no slide CTA
- Selos/certificações reais (ANVISA, CFN)
- Disclaimer de "resultado individual" em fine print
- URL / short link
- Recorte circular preciso da foto cliente no slide CTA

## Erros Comuns

1. **Cliente genérico demais:** "João, 60 anos" sem cidade, profissão, detalhe — leitor desconfia de "fake testimonial". Specificity (cidade, profissão, hobby) vende a realidade.
2. **Pular a fase "tentativas falhas":** sem esse slide, o leitor cético pensa "ah, mas eu já tentei tudo". Incluir falhas anteriores neutraliza a objeção.
3. **Resultado sem baseline:** dizer "perdeu 12kg" sem dizer de onde saiu destrói a credibilidade. Sempre mostrar antes → depois com números específicos.
