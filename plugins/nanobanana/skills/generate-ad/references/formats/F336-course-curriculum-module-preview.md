---
id: F336
template_version: 2.0
name: Course Curriculum / Module Preview
category: Info Product
subcategory: Education & Courses
industry: education
ad_type: static
angles:
- tangibilidade
- curiosidade
- valor-percebido
- antecipacao
funnel_stages:
- tofu
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- cold
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- conversao-direta-curso
- prova-de-valor
- launch
avoid_for:
- produto-fisico
- commodity
- cold-sem-topico
event_tags:
- lancamento-curso
- black-friday-edu
- turma-nova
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
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: 16:9 native — lista de módulos verticalizada não reduz
  - id: taboola_midarticle
    reason: Native — curso com preço + CTA destoa de editorial
  - id: yt_masthead
    reason: 16:9 não acomoda lista de módulos como hero
  - id: gdn_leaderboard
    reason: 728x90 — módulos ilegíveis
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para estrutura do curso
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — títulos de módulos borram
template_color_defaults:
  BG_PRIMARY: '#0F172A'
  BG_SECONDARY: '#1E1B4B'
  TEXT_MUTED: '#D1D5DB'
  ACCENT: '#C9A227'
  TEXT_PRIMARY: '#9CA3AF'
  BG_PRIMARY_2: '#1E293B'
  CTA_BG: '#FBBF24'
  TEXT_MUTED_2: '#9CA3AF'
  CTA_TEXT: '#FFFFFF'
---

# Course Curriculum / Module Preview

Anúncio estático que revela a estrutura de módulos de um curso, mentoria ou info-produto — mostra o que o aluno receberá antes de clicar. Torna o produto tangível ao exibir a coluna vertebral pedagógica, quebrando a objeção "será que é raso?". Ideal para lançamento, captação, e venda de produto educacional.

## Psicologia

- **Tangibilização do intangível:** info-produto não tem forma física — a lista de módulos vira "o produto" visualmente, permitindo o cérebro avaliar volume e coerência.
- **Valor percebido por estrutura:** 5 módulos estruturados comunicam profundidade > "método revolucionário" vazio. Ordem + numeração gera sinal de método, não improviso.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente escuro profissional (#0F172A → #1E293B) ou dark purple (#312E81 → #1E1B4B) — transmite estúdio educacional premium
- Texto principal: branco #FFFFFF
- Números dos módulos: dourado (#C9A227) ou amarelo (#FBBF24) — destaque hierárquico
- Títulos de módulos: branco SemiBold
- Subtítulos/duração: branco 70% opacidade (#D1D5DB)
- CTA: amarelo dourado (#FBBF24) com texto navy, ou magenta (#EC4899) para urgência
- Progress line: branco translúcido conectando os módulos

**Tipografia:**
- Números dos módulos: Anton ou Impact ultra-bold — elemento tipográfico principal
- Títulos: Montserrat Bold
- Subtítulos: Inter Medium
- Duração/minutos: Roboto Mono (monospace sugere "estrutura técnica")
- Headline do curso: Playfair Display Bold (serif acadêmico)

**Iluminação:** não fotográfico — formato é majoritariamente tipográfico + UI. Se houver elemento gráfico (capa do curso, screenshot), usar mockup limpo com soft shadow.

**Shadow:** elementos de card com shadow 135° blur 20px 40% preto — hierarquia de depth.

**Fundo:** gradiente + leve bokeh sparkle sparkle em tons do gradient (2-3 pontos luminosos sutis) + 3% grain.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal):**
1. Top: nome do curso em Playfair Display + tagline curta
2. Centro: lista vertical numerada de 5 módulos — cada linha:
   - Número grande (1, 2, 3, 4, 5) em dourado
   - Título do módulo em branco bold
   - Duração / número de aulas em cinza ("45 min | 4 aulas")
3. Linha vertical conectora entre números (progress spine)
4. Bottom-right: bloco com "Total: X horas" + "Y aulas" + "Z bônus"
5. Bottom: CTA + microcopy "Inicie quando quiser"

**9:16 (vertical):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-25%): Nome do curso + tagline
- 25-75%: Lista vertical de 5 módulos com números dourados e progress spine
- 75-82%: Bloco de totais
- 82-92%: CTA full-width
- 92-100%: Microcopy

**16:9:** NÃO SUPORTADO. A lista numerada vertical é o coração do formato — em wide cabem no máximo 3 módulos, o que reduz o sinal de "curso completo". Usar layout horizontal dedicado para banner (F336H).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Course Curriculum Preview ad in {ASPECT_RATIO} aspect ratio for {COURSE_NAME}.

COMPOSITION (horizontal curriculum layout):
- Background: rich dark gradient from {BG_PRIMARY} to {BG_SECONDARY}, with 2-3 subtle bokeh sparkle points in upper corners, 3% grain texture
- Top (10-20%): course name "{COURSE_NAME}" in Playfair Display Bold white, and tagline "{COURSE_TAGLINE}" in Inter Regular {TEXT_MUTED} below
- Center (55% height): vertical numbered list of 5 module rows connected by a thin white 30% opacity vertical progress line on the left. Each row contains:
 - Large module number "{NUMBER}" in Anton ultra-bold {ACCENT} (40pt size), left-aligned
  - Module title "{MODULE_TITLE}" in Montserrat Bold white 20pt next to the number
 - Module meta "{MODULE_META}" (e.g., "45 min | 4 aulas") in Roboto Mono 12pt {TEXT_PRIMARY} below the title
  - Modules: "{MOD_1_TITLE} | {MOD_1_META}", "{MOD_2_TITLE} | {MOD_2_META}", "{MOD_3_TITLE} | {MOD_3_META}", "{MOD_4_TITLE} | {MOD_4_META}", "{MOD_5_TITLE} | {MOD_5_META}"
- Bottom-right: small totals card — rectangular dark translucent {BG_PRIMARY_2} panel with gold text summary "{TOTAL_HOURS} horas • {TOTAL_LESSONS} aulas • {BONUS_COUNT} bônus"
- Bottom center: rectangular CTA button in {CTA_BG} with dark navy bold text "{CTA_TEXT}"
- Below CTA: microcopy "{LEGAL_MICROCOPY}" in 9pt {TEXT_MUTED_2}

STYLE:
- Premium educational commercial design, conveys structured depth and method
- Typography-led with gold numbers as focal rhythm
- Correct spelling mandatory, module titles crisp and legible at feed thumbnail
- Scroll-stopping via the gold-on-navy contrast and the visual rhythm of numbered rows
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Course name
2. Module list (keep all 5)
3. CTA
4. Totals card
5. Tagline
6. Legal microcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Course name + tagline centered
- Middle (25-75%): Vertical module list with gold numbers and connecting progress spine
- Middle-lower (75-82%): Totals card centered
- Lower (82-92%): CTA button full-width
- Bottom (92-100%): Legal microcopy

Everything else (gradient palette, gold numbers, typography rhythm) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `COURSE_NAME` | sim | — | `"Longevidade 55+ em 60 Dias"` |
| `COURSE_TAGLINE` | sim | — | `"Método Douravita de suplementação inteligente"` |
| `MOD_1_TITLE` | sim | — | `"O que muda na bioquímica após os 55"` |
| `MOD_1_META` | sim | — | `"42 min • 3 aulas"` |
| `MOD_2_TITLE` | sim | — | `"Os 5 nutrientes inegociáveis"` |
| `MOD_2_META` | sim | — | `"58 min • 5 aulas"` |
| `MOD_3_TITLE` | sim | — | `"Protocolo de suplementação passo a passo"` |
| `MOD_3_META` | sim | — | `"1h12 • 6 aulas"` |
| `MOD_4_TITLE` | sim | — | `"Movimento e massa muscular aos 55+"` |
| `MOD_4_META` | sim | — | `"50 min • 4 aulas"` |
| `MOD_5_TITLE` | sim | — | `"Rotina diária integrada"` |
| `MOD_5_META` | sim | — | `"35 min • 3 aulas"` |
| `TOTAL_HOURS` | sim | — | `"4"` |
| `TOTAL_LESSONS` | sim | — | `"21"` |
| `BONUS_COUNT` | sim | — | `"3"` |
| `PRODUCT_CATEGORY` | sim | — | `"online-course"` |
| `PRODUCT_STYLE` | sim | `"premium-dark"` | `"premium-dark"` / `"clean-light"` / `"playful-bright"` |
| `CTA_TEXT` | não | `"QUERO MATRÍCULA"` | `"INICIAR CURSO"` |
| `LEGAL_MICROCOPY` | sim | — | `"Acesso imediato. 7 dias de garantia."` |
| `TONE` | sim | `"authoritative-warm"` | `"authoritative-warm"` / `"academic"` / `"friendly-expert"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (estrutura):**
```
Do que você vai sair sabendo depois de 60 dias:

1. O que muda na bioquímica após os 55
2. Os 5 nutrientes inegociáveis
3. Protocolo de suplementação passo a passo
4. Movimento + massa muscular aos 55+
5. Rotina diária integrada

21 aulas. 4 horas de conteúdo + 3 bônus. Acesso imediato.

Clica pra ver o plano de aulas completo.
```

**Primary Text — Variação B (tangível):**
```
Métodos pra longevidade tem muito — conteúdo estruturado tem pouco.

Longevidade 55+ em 60 Dias é um curso com 5 módulos sequenciais que montam o protocolo de suplementação + movimento que a gente recomenda pra clientes Douravita.

21 aulas, 4 horas. Começa e termina em 60 dias.
```

**Primary Text — Variação C (direta):**
```
Curso Longevidade 55+ em 60 Dias.
5 módulos, 21 aulas, 4 horas de conteúdo.
Acesso imediato. Garantia 7 dias.

Matricula aqui.
```

**Título do anúncio (headline):**
- A: `5 módulos • 21 aulas • 60 dias`
- B: `O curso Douravita de longevidade`
- C: `Veja o plano de aulas`

## Variações A/B do Formato

1. **V1 — Clean Light:** inverte paleta para fundo bege #F5F1E8 com números em magenta #EC4899. Percebido como "curso amigável editorial" — bom para audiência feminina/beauty.
2. **V2 — Expanded Preview:** cada módulo tem 2-3 bullets curtos abaixo do título explicando o conteúdo. Funciona em 9:16 onde espaço vertical permite. Aumenta valor percebido.
3. **V3 — Instructor Anchor:** adiciona foto pequena do instrutor no topo + "ensinado por [nome], [credencial]". Transfere autoridade individual para o curso.

## Compliance (BR)

- **CDC Art. 30-35:** conteúdo listado deve ser efetivamente entregue — mudar módulos após matrícula exige aviso e direito de arrependimento.
- **Garantia de 7 dias:** se info-produto tem entrega imediata, lei prevê 7 dias de reembolso pleno (Art. 49 CDC) — não reduzir esse prazo.
- **Meta Ads:** anúncio de curso com promessa de resultado financeiro/saúde precisa de disclaimer "resultados variam" + não pode garantir ganhos específicos.
- **ANVISA (se curso fala de saúde):** conteúdo educacional é permitido, mas não pode prescrever ou prometer cura de doença específica.
- **LGPD:** captação de leads requer opt-in claro e política de privacidade visível.

## Export Specs

- Formato: PNG (textos finos preferem sem compressão) ou JPG 95%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F336-{curso-slug}-{num-modulos}m-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo Douravita ou marca do instrutor
- Ícones de duração/aulas vetorizados consistentes
- Seta/ícone no CTA
- QR code para landing
- URL completa do curso
- Disclaimer legal e termos de uso
- Barra de progresso animada (se ad Reels)

## Erros Comuns

1. **Títulos de módulo vagos:** "Módulo 1 — Introdução" não vende nada. Cada título deve prometer uma entrega específica ("Os 5 nutrientes inegociáveis após os 55"). Quanto mais específico o título, maior CTR.
2. **Excesso de módulos (>6):** a partir do 6º item a atenção cai. Se o curso tem 12 módulos, agrupar em 5-6 pilares temáticos para o criativo.
3. **Ausência de totais:** "horas totais" + "número de aulas" ancoram valor percebido. Sem isso, o prospect não consegue avaliar densidade e calibra por baixo.
