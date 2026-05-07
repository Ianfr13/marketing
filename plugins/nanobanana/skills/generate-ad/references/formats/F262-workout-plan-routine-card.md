---
id: F262
template_version: 2.0
name: Workout Plan / Routine Card
category: E-Commerce & DTC
subcategory: Health, Fitness & Wellness — Plan & Routine
industry: health
ad_type: static
angles: [plano-pronto, lead-magnet, utilidade, save-worthy, pt-no-bolso]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [lead-gen, save-rate, brand-building, email-capture, primeira-compra]
avoid_for: [bofu-agressivo, liquidacao-preco, b2b-enterprise]
event_tags: [ano-novo, desafio-30-dias, volta-academia, summer-body]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: routine-grid }
  "4:5":  { pixels: "1080x1350", layout: routine-grid, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical-week-stack }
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
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_midarticle,  name: "Taboola Mid-Article",    aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "16:9 thumbnail — grid de 7 dias não cabe" }
    - { id: yt_masthead,            reason: "Wide — tabela vertical quebra" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para tabela" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — texto denso ilegível" }
---

# Workout Plan / Routine Card

Anúncio estático que apresenta um plano de treino pronto em formato de card/tabela — exercícios, séries, reps, por dia da semana. Alto valor perceived, altamente salvável (save-rate alto no Instagram). Usar como lead-magnet visual, para coleta de email via download do PDF completo, e para posicionar marca como autoridade.

## Psicologia

- **Utilidade percebida:** save no Instagram é gatilho pavloviano quando o conteúdo parece referência ("vou precisar depois") — mesmo sem clicar, a marca entra na memória.
- **Prontidão = decisão:** "plano pronto" remove a objeção "por onde começo?" que paralisa 70% dos que consideram treinar ou suplementar.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white quente (#F5F1EB) ou grafite escuro (#1F1F1F) para estilo "workout moderno"
- Acento: laranja performance (#F97316) ou verde-movimento (#16A34A)
- Texto: off-black (#1A1A1A) / off-white (#F0ECE4) em dark
- Linhas/divisores: cinza claro (#E5E7EB) ou cinza médio (#6B7280)
- Checkbox/ícones: acento color

**Tipografia:**
- Título do plano: sans-serif condensada Bold caixa alta (Anton, Oswald) — energia esportiva
- Nome dos exercícios: Inter SemiBold
- Séries × Reps: monoespaçada bold (JetBrains Mono, IBM Plex Mono)
- Dia da semana: caixa alta Bold Inter com tracking amplo

**Iluminação:** não aplica cena fotográfica pesada — formato é tipográfico/info. Se houver ilustração ou ícone, linha fina, estilo tech minimalista.

**Fundo:** sólido ou sutil grid de 8px para sensação de "planilha". Sem grão forte.

**Saturação:** média, funcional. Acento color pontual mas não dominante.

## Layout por Aspect Ratio

**1:1 / 4:5 (routine-grid — ig_feed, fb_feed, ig_explore):**
1. Topo: título do plano em caixa alta bold ("PROTOCOLO FORÇA 55+")
2. Sub-título em serif ou sans light ("3 TREINOS/SEMANA · 30 MIN/TREINO")
3. Tabela central: 3 colunas (SEG/QUA/SEX) com 4-5 exercícios por coluna
4. Cada exercício: Nome · 3x10 (Inter SemiBold + monoespaçada)
5. Ícone de check pequeno ao lado para "marcar ao completar"
6. Base: CTA "BAIXAR PDF COMPLETO" ou "SALVAR PLANO"
7. Canto: marca e produto associado discreto

**9:16 (vertical-week-stack — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: título do plano
- 10-20%: sub-título
- 20-85%: stack vertical — SEG bloco (4 exercícios), QUA bloco (4 exercícios), SEX bloco (4 exercícios), cada um com divisor horizontal
- 85-92%: CTA "SALVAR ESTE PLANO"
- 92-100%: marca

**16:9:** NÃO SUPORTADO. Plano com 3+ dias em tabela horizontal wide aperta demais colunas. Para wide, usar F125 com uma "dica do dia" única.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Workout Plan / Routine Card ad in {ASPECT_RATIO} aspect ratio for {PROGRAM_NAME}.

COMPOSITION (routine-grid info-card):
- Background: {BACKGROUND_COLOR} solid with very subtle 8px light grid lines overlay in #E5E7EB at 20% opacity (feels like a planner page)
- Top-left or top-center: program title "{PROGRAM_TITLE}" in uppercase condensed sans-serif bold (Anton / Oswald style), color {TEXT_COLOR}
- Just below title: subtitle "{SUBTITLE}" in lighter sans-serif, color medium gray
- Main stage: 3-column table structure for "{DAY_1_LABEL}", "{DAY_2_LABEL}", "{DAY_3_LABEL}"
  • Each column header: day label in uppercase bold with wide tracking, accent color {ACCENT_COLOR}
  • Horizontal separator line under header
  • 4 to 5 exercise rows per column: exercise name in Inter SemiBold, color {TEXT_COLOR}, followed by "{SETS}x{REPS}" in monospace bold typography
  • Small empty circle or unchecked-box icon at the start of each row for "mark when done"
  • Column dividers in light gray thin lines
- Bottom-center: rectangular CTA button "{CTA_TEXT}" in accent color {ACCENT_COLOR} with white bold uppercase text
- Top-right or bottom-right corner: small associated product image "{PRODUCT_VISUAL}" at 15% visual weight
- Bottom-left corner: small brand wordmark

STYLE:
- Functional info-card aesthetic, planner-page visual codes, save-worthy
- Clear hierarchy: title > day columns > exercise rows > CTA
- Sufficient spacing between rows for mobile readability
- All text elements flat solid colors with correct spelling mandatory
- No illustrations of bodies or exercises — keep it text and icon minimal
- Feels like a Notion page printed, or a premium fitness app screen
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Program title
2. Day column headers
3. Exercise rows with sets/reps
4. Subtitle
5. CTA button
6. Product visual
7. Brand wordmark

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical week-stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10%): program title "{PROGRAM_TITLE}"
- Sub-title (10-20%): "{SUBTITLE}"
- Stack (20-85%): three stacked day blocks
  • DAY 1 header + 4 exercise rows (Exercise · sets x reps)
  • horizontal divider
  • DAY 2 header + 4 exercise rows
  • horizontal divider
  • DAY 3 header + 4 exercise rows
- Near-bottom (85-92%): full-width CTA "{CTA_TEXT}"
- Bottom (92-100%): brand wordmark + product micro

Everything else (typography, palette, checkbox icons) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PROGRAM_NAME` | sim | — | `"Protocolo Força 55+"` |
| `PROGRAM_TITLE` | sim | — | `"PROTOCOLO FORÇA 55+"` |
| `SUBTITLE` | sim | — | `"3 treinos · 30 min cada · 12 semanas"` |
| `DAY_1_LABEL` | sim | `"SEG"` | `"SEG"` / `"DIA A"` |
| `DAY_2_LABEL` | sim | `"QUA"` | `"QUA"` / `"DIA B"` |
| `DAY_3_LABEL` | sim | `"SEX"` | `"SEX"` / `"DIA C"` |
| `EXERCISES_DAY_1` | sim | — | `"Agachamento 3x12 / Remada 3x10 / Prancha 3x30s / Elevação Panturrilha 3x15 / Cardio 10min"` |
| `EXERCISES_DAY_2` | sim | — | `"Supino 3x10 / Stiff 3x10 / Rotação de Tronco 3x12 / Caminhada Lateral 3x20 / Cardio 10min"` |
| `EXERCISES_DAY_3` | sim | — | `"Leg Press 3x12 / Puxada 3x10 / Abdominal 3x15 / Elevação Lateral 3x12 / Cardio 10min"` |
| `SETS` | sim | `"3"` | — |
| `REPS` | sim | `"10"` | — |
| `PRODUCT_VISUAL` | não | — | `"small matte black jar of Douravita creatine, minimal wordmark"` |
| `BACKGROUND_COLOR` | sim | `"#F5F1EB"` | `"#F5F1EB"` / `"#1F1F1F"` |
| `TEXT_COLOR` | sim | `"#1A1A1A"` | `"#1A1A1A"` / `"#F0ECE4"` on dark bg |
| `ACCENT_COLOR` | sim | `"#F97316"` | `"#F97316"` / `"#16A34A"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` / `"fitness-program"` |
| `PRODUCT_STYLE` | sim | `"functional-modern"` | `"functional-modern"` / `"editorial-sport"` |
| `TONE` | sim | `"practical-direct"` | `"practical-direct"` / `"motivational"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"BAIXAR PDF COMPLETO"` | `"SALVAR ESTE PLANO"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (lead magnet direto):**
```
Um plano de treino pronto pra quem tem 55+ e quer voltar a ter força — sem depender de academia fancy.

3 treinos por semana · 30 minutos cada · 12 semanas.

Salva esse post pra não perder. Baixa o PDF completo (com fotos e vídeo de cada exercício) no link da bio.
```

**Primary Text — Variação B (valor acima do preço):**
```
Personal trainer cobra R$ 300/mês pra montar isso. A gente deixou pronto e gratuito.

Protocolo Força 55+ Douravita:
SEG · agachamento, remada, prancha
QUA · supino, stiff, rotação
SEX · leg press, puxada, abdominal

PDF completo com execução correta no link.
```

**Primary Text — Variação C (contexto com produto):**
```
A creatina amplifica o resultado do treino certo.

Esse é o treino certo. 3 dias. 30 minutos. 12 semanas pra sentir diferença em força e postura.

Salva pra ter de referência — o suplemento tem que chegar junto com a rotina, não substituir ela.
```

**Título do anúncio (headline):**
- A: `Plano de treino 55+ pronto`
- B: `30 min, 3 dias, 12 semanas`
- C: `Salva esse treino`

## Variações A/B do Formato

1. **V1 — Dark Mode Sport:** fundo preto #1F1F1F, acento laranja #F97316 vibrante, tipografia mais chunky. Energia academia moderna.
2. **V2 — Illustrated Icons:** adicione micro-ilustrações simples ao lado de cada exercício (linha fina, monocromática). Mais visual, menos denso.
3. **V3 — Semana Completa 7 Dias:** expanda pra 7 colunas (SEG a DOM) com dias de descanso explícitos. Mais completo, consumir em Stories (scroll vertical).

## Compliance (BR)

- **CONAR:** plano de treino aberto é informação, não precisa claim. Mas recomendar consulta prévia com profissional é padrão ético.
- **Meta Ads:** categoria fitness é sensível — evitar "perca 10kg", "corpo dos sonhos". Focar em "força", "energia diária", "autonomia 55+".
- **Produto saúde (Douravita):** se plano recomenda creatina + treino, declarar "consulte um profissional de saúde antes" e oferecer material educativo. Não prescrever dosagem além do rotulado.
- **CREF (Conselho Regional de Educação Física):** publicação de plano de treino por leigo não é crime, mas recomenda-se atribuir a profissional credenciado (ex.: "Protocolo desenvolvido com Prof. [Nome], CREF XXXXX"), aumenta autoridade e reduz risco.

## Export Specs

- Formato: PNG (preservar leitura de texto denso) ou JPG 94% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F262-{plano-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo Douravita em wordmark (rodapé)
- QR code para PDF completo
- URL / short link
- Selo "Desenvolvido por Prof. [Nome], CREF" (autoridade)
- Ícones específicos de exercícios (ilustração, não foto)
- Barra de progresso "SEMANA 1 DE 12"
- Termos legais ("*consulte um profissional de saúde antes")

## Erros Comuns

1. **Texto denso demais em fonte pequena:** no feed do Instagram, 200x250px de thumbnail — se reps e nomes ficam <20pt, ninguém lê. Maximum 5 exercícios por coluna.
2. **Exercícios inadequados para 55+:** "burpees", "snatch olímpico" reprovam ad ou geram reclamação. Ficar em agachamento, remada, prancha, leg press — baixo impacto, ROM seguro.
3. **Sem CTA claro para PDF/salvar:** o formato é lead-magnet por natureza. Se não direciona para capturar email/salvar, perde 80% do valor estratégico (ad fica só "save-worthy" sem conversão downstream).
