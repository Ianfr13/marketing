---
id: M20
template_version: 2.0
name: Who Wants to Be a Millionaire (Realistic)
category: Memes & Social
subcategory: Realistic Meme
industry: multi
ad_type: meme-static
angles:
- quiz-hook
- curiosity-gap
- multiple-choice
- engagement-bait
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 2
best_for:
- quiz-hook
- awareness-education
- curiosity-gap
- comment-engagement
avoid_for:
- direct-bofu-conversion
- luxury-silent
- b2b-enterprise-formal
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: single-scene
    recommended: true
  '4:5':
    pixels: 1080x1350
    layout: single-scene
  '9:16':
    pixels: 1080x1920
    layout: single-scene-vertical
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
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — meme quiz viola diretrizes editoriais
  - id: taboola_feed_square
    reason: Native — formato game show reconhecível como comercial
  - id: taboola_midarticle
    reason: Native — quiz format não mimetiza editorial
  - id: fb_right_column
    reason: Low-res — 4 alternativas + pergunta ilegíveis em 254x133
  - id: gdn_leaderboard
    reason: 728x90 — layout ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — ilegível
  - id: yt_masthead
    reason: 16:9 — quiz layout vertical-focused não ancora em wide
template_color_defaults:
  BG_PRIMARY: '#0B1E4F'
  BG_SECONDARY: '#041336'
  BORDER: '#F4B942'
  ACCENT: '#1E3A8A'
  ACCENT_2: '#FF9500'
---

# Who Wants to Be a Millionaire (Realistic)

Versão fotorrealista do formato "Quem Quer Ser um Milionário" — uma pergunta no topo e 4 alternativas (A, B, C, D) em layout de game show iluminado, com fundo azul escuro. Usar quando o ângulo é **quiz/curiosity hook** — pergunta direta à audiência com alternativas onde uma delas é obviamente o produto/resposta certa. Drive alto de comments ("C!" / "alternativa B!") e engagement algorítmico.

## Psicologia

- **Curiosity gap + participação ativa:** perguntas com múltipla escolha ativam o cérebro em modo quiz — o viewer PRECISA descobrir a resposta correta.
- **Comentário como unlock:** o formato incentiva comentário-resposta, alimentando engajamento algorítmico no Meta (o algoritmo premia replies + comments como sinal de relevância).

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul escuro profundo (#0B1E4F → #041336) com gradient radial + pontos de luz tipo "spotlights" do game show
- Caixa da pergunta (topo): azul escuro com borda iluminada amarelo/dourado (#F4B942)
- Caixas das 4 alternativas: formato hexagonal-like (angular) com fundo azul médio (#1E3A8A) e borda dourada
- Letras A, B, C, D: dourado saturado (#F4B942)
- Texto das opções: branco (#FFFFFF)
- Destaque da alternativa "certa": laranja brilhante (#FF9500) tipo "final answer locked"

**Tipografia:**
- Pergunta: sans-serif bold caixa alta (Inter Bold / Arial Black)
- Opções: Inter SemiBold, legível
- Letras A/B/C/D: sans-serif ultra bold
- Max 12 palavras na pergunta + max 8 palavras por alternativa

**Iluminação:** preservar estética de game show — luzes spotlight vindo de cima criando vinhetas laterais escuras, holofotes atrás das caixas.

**Fundo:** preservar original template — arena escura de estúdio com halos de luz.

**Saturação:** alta contrastes de azul escuro e dourado saturado — estética de programa de TV dos anos 2000.

## Layout por Aspect Ratio

**1:1 / 4:5 (cena única — preserva template):**
1. Fundo: ambiente de game show escuro com spotlights, fumaça sutil
2. Top 25-30%: caixa retangular da pergunta com borda dourada. Dentro: "{QUIZ_QUESTION}" em branco caixa alta, centralizada
3. Meio-inferior 55%: grid 2x2 de 4 caixas de alternativa, cada caixa com:
   - Letra A/B/C/D em dourado à esquerda
   - Texto da opção em branco à direita
   - Borda dourada fina ao redor
4. Opcional: uma das caixas (a "resposta certa") em laranja vibrante com brilho extra — sugestão do produto/marca
5. Base 5-10%: brand tag discreto

**9:16 (vertical — stacked):**
- Safe zones: top 250px / bottom 250px
- Top 18%: caixa da pergunta
- 18-88%: 4 alternativas empilhadas verticalmente (1 por linha), cada uma full-width
- 88-95%: brand tag

**16:9:** NÃO SUPORTADO. Layout quiz é vertical por natureza (pergunta em cima, opções embaixo). Em wide fica desbalanceado. Redirecionar para formato wide de "pergunta aberta" (F125).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

**IMPORTANT: This format requires the Who Wants to Be a Millionaire photo template as a reference image. Pass `brand-assets/meme-references/realistic/who-wants-to-be-a-millionaire-template.jpg` as --reference.**

```nano-banana-template
Use the provided Who Wants to Be a Millionaire meme photo template as the base image. Recreate the EXACT game show quiz layout from the reference, maintaining the dark blue gradient background, golden border accents on the question and answer boxes, and the TV-studio lighting atmosphere.

COMPOSITION (single scene, game show quiz):
- Background: deep dark blue gradient {BG_PRIMARY} to {BG_SECONDARY} with radial spotlights from above creating soft vignettes at the edges, subtle volumetric light haze, photorealistic game show studio atmosphere
- Top 25-30% of frame: a rectangular question box with a thin golden {BORDER} border, dark blue interior, containing the question "{QUIZ_QUESTION}" in white bold uppercase sans-serif (Inter Bold or Arial Black style), centered horizontally, max 12 words, correctly spelled
- Center-lower 55%: a 2x2 grid of four angular hexagonal-leaning answer boxes, each with:
  * Thin golden {BORDER} border
  * Medium blue interior {ACCENT}
  * A golden letter label on the left: "A:", "B:", "C:", or "D:"
  * The answer option text in white Inter SemiBold on the right
- Answer options are:
  * A: "{OPTION_A}"
  * B: "{OPTION_B}"
  * C: "{OPTION_C}"
  * D: "{OPTION_D}"
- ONE of the four answer boxes (specify which via {HIGHLIGHT_OPTION}) is visually highlighted in vibrant {ACCENT_2} fill instead of blue, with a subtle glow, simulating "final answer locked in" — this represents the correct answer / product / brand
- Optional very small brand tag "{BRAND_NAME}" in bottom-right corner, subtle

STYLE:
- Photorealistic game show aesthetic — dark studio with spotlight lighting, saturated blue and gold, reminiscent of "Who Wants to Be a Millionaire"
- All text solid flat colors, correctly spelled, readable in thumbnail
- The highlighted answer box is visibly brighter/warmer than the other three
- Output text in {LANGUAGE}
- Do NOT add logos, watermarks, footer bars, or call-to-action buttons beyond the brand tag
- Do NOT add extra text beyond the question and four answer options

LAYER PRIORITY (if model must crop, keep in this order):
1. Question box with question text
2. All four answer boxes with options
3. Highlighted answer (correct)
4. Spotlight/background atmosphere
5. Brand tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with a vertical stacked layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 18% (from 5% to 23%): question box with "{QUIZ_QUESTION}"
- Middle-to-lower 70% (23-93%): four answer boxes stacked vertically, each taking 17-18% of frame height, full-width, with A/B/C/D labels on the left and answer text on the right
- The highlighted correct answer is one of the four stacked boxes, in orange #FF9500
- Bottom 5%: brand tag

Everything else (palette, typography, game show lighting) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"bold"` | `"bold"` / `"playful"` |
| `QUIZ_QUESTION` | sim | — | `"QUAL CREATINA É PROVADA PARA 55+?"` (≤ 12 palavras) |
| `OPTION_A` | sim | — | `"A GENÉRICA DA FARMÁCIA"` (≤ 8 palavras) |
| `OPTION_B` | sim | — | `"A QUE O VIZINHO INDICOU"` (≤ 8 palavras) |
| `OPTION_C` | sim | — | `"A DOURAVITA CREAPURE® 300G"` (≤ 8 palavras) |
| `OPTION_D` | sim | — | `"ACABO NÃO TOMANDO NADA"` (≤ 8 palavras) |
| `HIGHLIGHT_OPTION` | sim | — | `"C"` |
| `TONE` | sim | `"playful-quiz"` | `"playful-quiz"` / `"bold-challenge"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `REFERENCE_IMAGE` | sim | `"brand-assets/meme-references/realistic/who-wants-to-be-a-millionaire-template.jpg"` | path |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (quiz direto):**
```
Pergunta de R$ 1 milhão:

Qual creatina é formulada especificamente para maiores de 55?

A) Genérica da farmácia
B) A que vi no Instagram
C) Douravita Creapure® 300g
D) Acabei não tomando nada

Resposta nos comentários — quem acertar ganha um cupom. 🏆
```

**Primary Text — Variação B (engagement bait):**
```
Quem aí responderia "C"? 🙋‍♂️

A gente sabe que "D" tá sendo a escolha silenciosa de muita gente. Não julgamos — mas queremos mudar isso.

Creatina Douravita: Creapure®, formulada para 55+, 12 mil clientes, 4.9★.

Comenta aí qual você escolheria.
```

**Primary Text — Variação C (educativo):**
```
A resposta é C. E aqui está o porquê:

— Creapure® é matéria-prima alemã com padrão farmacêutico, 99.99% pura
— Formulada especificamente para as necessidades do corpo após os 55
— Mais de 12 mil clientes, 4.9 estrelas

As outras opções... nem sempre entregam o que prometem.
```

**Título do anúncio (headline):**
- A: `Pergunta de 1 milhão`
- B: `Qual creatina é a certa após os 55?`
- C: `A alternativa C é a certa`

## Variações A/B do Formato

1. **V1 — No Highlight (Quiz Puro):** remover o destaque laranja da alternativa C e deixar a audiência adivinhar. Maior drive de comments ("É a C!"), menor clareza de produto. Funciona em audiências que já conhecem a marca.
2. **V2 — Lifeline 50/50:** usar o "recurso 50/50" do programa removendo 2 alternativas (A e D apagadas/escuras), restando B e C. Simplifica a decisão visual, boa para TOFU com baixa atenção.
3. **V3 — Final Answer (Audience Vote):** adicionar barra de "votos da plateia" ao lado mostrando 82% para C, 10% para B, etc. Social proof integrado ao formato. Exige mais elementos mas gera mais credibilidade.

## Compliance (BR)

- **Marca "Who Wants to Be a Millionaire":** formato/estética é fair use memático mas evitar copiar logo oficial do programa. NÃO inserir logotipo Millionaire/Show do Milhão.
- **CDC / propaganda:** as alternativas não podem difamar marca concorrente específica. "Genérica da farmácia" é categoria; "Marca X" não é aceitável.
- **Meta Ads:** quiz com alternativa óbvia é aceito, mas não pode prometer resultado. Manter perguntas em atributos do produto ("formulada para...", "certificada..."), não em efeitos corporais.
- **ANVISA (suplementos Douravita):** "formulada para 55+" é posicionamento aceitável; "cura sarcopenia" não é.

## Export Specs

- Formato: PNG (preferido — preserva gradients e letras douradas) ou JPG 92%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `M20-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em miniatura no rodapé
- CTA / botão externo
- QR code
- URL / short link
- Termos legais em fonte pequena
- Selos regulatórios (ANVISA, Creapure®)
- Logo oficial do programa "Show do Milhão" ou "Millionaire" (NÃO ADICIONAR — risco de IP)

## Erros Comuns

1. **Perguntas genéricas:** "Qual é a melhor creatina?" não engaja. A pergunta deve ser ESPECÍFICA e nomear o benefício diferenciador ("formulada para 55+", "com Creapure®").
2. **Alternativas todas parecidas:** se A/B/C/D forem todas variações plausíveis, o quiz perde a diversão. Uma delas deve ser claramente absurda (ex: "D: acabei não tomando nada") para dar humor.
3. **Sem destaque visual do correto:** se todas as caixas são iguais em cor, perde-se a "locked-in answer" que ancora a marca. Sempre destacar a alternativa da marca em laranja/brilho diferente.
