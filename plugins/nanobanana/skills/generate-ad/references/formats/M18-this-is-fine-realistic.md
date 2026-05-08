---
id: M18
template_version: 2.0
name: This Is Fine (Realistic)
category: Memes & Social
subcategory: Realistic Meme
industry: multi
ad_type: meme-static
angles:
- denial-pain
- chaos-acceptance
- pain-point-exposure
- self-recognition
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
- pain-point-call-out
- relatability-hook
- awareness-generation
- problem-framing
avoid_for:
- luxury-aspiration
- b2b-enterprise
- positive-upbeat-brands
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
    reason: Native — meme viola diretrizes editoriais
  - id: taboola_feed_square
    reason: Native — formato reconhecível como comercial
  - id: taboola_midarticle
    reason: Native — meme não mimetiza editorial
  - id: fb_right_column
    reason: Low-res — cachorro + chamas + balão ilegíveis
  - id: gdn_leaderboard
    reason: 728x90 — cena ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — ilegível
  - id: yt_masthead
    reason: 16:9 — cena meme não ancora em wide
template_color_defaults:
  BG_PRIMARY: '#FF6B35'
  BG_SECONDARY: '#E63946'
---

# This Is Fine (Realistic)

Versão fotorrealista do meme "This Is Fine" — um cachorro antropomórfico sentado calmamente em um cômodo pegando fogo, com um balão de fala dizendo "This is fine" ou customizado. Usar quando a narrativa é **expor uma dor que a audiência está normalizando** — o viewer se reconhece no cachorro ignorando o caos ao redor. Hook forte para TOFU/awareness onde o objetivo é fazer o prospect reconhecer o problema que ele finge não ter.

## Psicologia

- **Espelho de negação:** o viewer se identifica com o personagem ignorando o óbvio — humor desarma a resistência e abre espaço para considerar a solução.
- **Visual de caos controlado:** chamas + calma = contradição impossível de ignorar. Pattern interrupt total no feed.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cena original do template — cômodo com parede bege/marrom em chamas
- Cachorro: marrom/tan natural do original, chapéu verde oliva, xícara de café, mesa
- Chamas: gradient laranja-vermelho (#FF6B35 → #E63946) saturado
- Balão de fala: branco com contorno preto, texto Impact bold preto
- Labels externos (se houver): branco com outline preto grosso

**Tipografia:**
- Texto no balão de fala: Impact ou cômic-style bold, preto sobre branco, correctly spelled
- Labels externos acima/abaixo: Impact branco com outline preto 4-6px
- Max 8 palavras no balão + max 6 palavras no headline

**Iluminação:** preservar iluminação do template — fogo ilumina o cachorro levemente, tom quente alaranjado na direita, cômodo queimado. Não adicionar filtros pesados.

**Fundo:** preservar cena original do template com chamas e móveis. Fumaça cinza sutil subindo.

**Saturação:** natural para o cachorro e ambiente; altamente saturada para as chamas.

## Layout por Aspect Ratio

**1:1 / 4:5 (cena única — preserva template):**
1. Fundo: cena original do cômodo em chamas com o cachorro sentado à mesa
2. Balão de fala do cachorro: branco com contorno preto, contendo "{SPEECH_BUBBLE_TEXT}" — representa a negação da audiência
3. Opcional label em cima/na parede do cômodo em chamas: "{CHAOS_LABEL}" — representa o problema real que a audiência está ignorando, em letra grande Impact branca com outline preto
4. Opcional top 10%: headline "{HEADLINE}"
5. Base 5-8%: brand tag discreto

**9:16 (vertical):**
- Safe zones: top 250px / bottom 250px
- Top 12%: headline
- 12-50%: cenário em chamas + label do problema sobreposto nas chamas
- 50-92%: cachorro sentado à mesa com balão de fala
- 92-96%: brand tag

**16:9:** NÃO SUPORTADO. Cena do template é naturalmente quadrada/vertical com o cachorro centrado. Em landscape fica muito espaço vazio lateral. Redirecionar para formato wide de "problem/solution".

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

**IMPORTANT: This format requires the This Is Fine photo template as a reference image. Pass `brand-assets/meme-references/realistic/this-is-fine-template.jpg` as --reference.**

```nano-banana-template
Use the provided This Is Fine meme photo template as the base image. Recreate the EXACT scene from the reference, maintaining the anthropomorphic brown dog wearing a green hat, sitting at a small table with a coffee cup, inside a burning room with vibrant orange flames surrounding the walls.

COMPOSITION (single scene, preserve template):
- Preserve the original scene: a brown cartoon-realistic dog sitting calmly at a small table, holding or near a coffee cup, wearing a green bowler hat, surrounded by active orange and red flames on the walls, ceiling, and floor of a small indoor room
- Background: vibrant flames in {BG_PRIMARY} and {BG_SECONDARY} gradient, walls and furniture visibly burning, subtle smoke curls
- Add a white speech bubble emerging from the dog's mouth (classic cartoon bubble with tail pointing to dog, thick black outline), containing the text "{SPEECH_BUBBLE_TEXT}" in bold black Impact-style or comic-style font, centered inside the bubble, maximum 8 words, correctly spelled
- Optional: large bold label overlaid on the flames or the wall above the dog, "{CHAOS_LABEL}" in white Impact-style bold font with thick black outline (4-6px), uppercase, max 6 words, readable, representing the real problem being ignored

OPTIONAL:
- Top of frame (5-10%): headline "{HEADLINE}" centered in white Impact-style bold font with thick black outline, uppercase, max 6 words
- Bottom-right corner: small brand tag "{BRAND_NAME}" in clean bold sans-serif

STYLE:
- Photorealistic — preserve the original photo template's cartoon-realistic dog, lighting, and fire
- The dog retains its calm, resigned, slightly-smiling expression — do NOT alter
- Flames are vibrant and saturated, contrasting with the dog's calm demeanor
- Speech bubble is classic cartoon white with black outline, black text inside
- Output text in {LANGUAGE}
- Do NOT add logos, watermarks, footer bars, or call-to-action buttons beyond the small brand tag
- Do NOT add extra text beyond the speech bubble, chaos label, and optional headline
- Do NOT alter the dog's hat, expression, or posture

LAYER PRIORITY (if model must crop, keep in this order):
1. Dog sitting at the table (must be fully visible)
2. Speech bubble with text
3. Flames and chaos label
4. Optional headline
5. Brand tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with a vertical crop of the same scene:
- Safe zones: avoid top 250px and bottom 250px
- Top area (5-12%): headline "{HEADLINE}" centered
- Upper (12-48%): flames filling the top half of the frame with the chaos label "{CHAOS_LABEL}" overlaid in Impact-style white/black outline
- Middle (48-88%): the dog at the table with the speech bubble containing "{SPEECH_BUBBLE_TEXT}"
- Bottom (88-95%): brand tag

Everything else (photorealistic style, fire palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"bold"` |
| `SPEECH_BUBBLE_TEXT` | sim | — | `"TÁ TUDO BEM"` (≤ 8 palavras) |
| `CHAOS_LABEL` | não | — | `"PERDENDO MASSA MUSCULAR"` (≤ 6 palavras) |
| `HEADLINE` | não | — | `"O CORPO DEPOIS DOS 55"` (≤ 6 palavras) |
| `TONE` | sim | `"dark-humor-relatable"` | `"dark-humor-relatable"` / `"playful-denial"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `REFERENCE_IMAGE` | sim | `"brand-assets/meme-references/realistic/this-is-fine-template.jpg"` | path |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (reconhecimento de dor):**
```
"Tá tudo bem."

(Enquanto perde 3% de massa muscular por ano depois dos 50.)
(Enquanto sente a força da mão caindo ao abrir um pote.)
(Enquanto o cansaço vira rotina.)

Não tá. A creatina certa resolve parte disso.
```

**Primary Text — Variação B (confronto leve):**
```
A gente faz muito isso:
"Tá tudo bem, é só a idade."

Spoiler: não é só a idade. É sarcopenia — perda de massa muscular — e começa aos 50.

A boa notícia? A ciência já tem a ferramenta pra reverter. Creatina. Formulada pra 55+.
```

**Primary Text — Variação C (pain point viral):**
```
Sentou no sofá e demorou 3 segundos pra levantar? Tá tudo bem.
Abrir pote de palmito virou treino? Tá tudo bem.
Subir escada ficou "programa"? Tá tudo bem.

Ou então, a gente chama a creatina pra ajudar.
```

**Título do anúncio (headline):**
- A: `"Tá tudo bem"`
- B: `O corpo depois dos 55`
- C: `Sarcopenia não pede licença`

## Variações A/B do Formato

1. **V1 — Zoom on Dog:** crop bem fechado no cachorro com o balão, reduzindo a cena de chamas ao fundo. Mais focado no auto-reconhecimento do viewer, menos dramático visualmente. Melhor para audiências que já reconhecem o meme.
2. **V2 — Multiple Flames Labeled:** cada chama na parede recebe um label diferente (múltiplos problemas sendo ignorados). Funciona quando o produto resolve vários pains ao mesmo tempo.
3. **V3 — Solution Reveal Overlay:** adicionar um segundo balão ou um texto sobre a porta saindo do cômodo com a solução ("A SAÍDA: {PRODUCT_NAME}"). Combina pain + solução no mesmo frame.

## Compliance (BR)

- **Humor negro / saúde mental:** o meme "This Is Fine" tem forte associação com burnout e depressão. Usar com cuidado em produtos de saúde — evitar sugerir negação de condições médicas sérias. Manter contexto claramente humorístico.
- **CDC / propaganda:** o "chaos label" não pode ser alegação médica específica ("DIABETES AVANÇANDO"). Usar termos genéricos de lifestyle ("CANSAÇO", "FALTA DE FORÇA").
- **Meta Ads:** memes de "This Is Fine" são amplamente aceitos, mas podem ser reprovados se o contexto for saúde mental sem disclaimers. Manter em lifestyle/físico.
- **ANVISA (suplementos Douravita):** "perder massa muscular" é fenômeno fisiológico descrevível; "curar sarcopenia" não é aceitável. Linguagem deve ser descritiva, não terapêutica.

## Export Specs

- Formato: PNG (preferido — preserva foto realística + chamas saturadas) ou JPG 92%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `M18-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em miniatura no rodapé
- CTA / botão externo
- QR code
- URL / short link
- Termos legais em fonte pequena
- Selos regulatórios (ANVISA, Creapure®)
- Emojis extras não especificados

## Erros Comuns

1. **Gerar do zero sem template:** o cachorro antropomórfico com chapéu verde é muito específico — gerar sem reference sempre resulta em cachorro genérico que não é reconhecido como o meme. Sempre passar reference image.
2. **Balão de fala com texto longo:** 8 palavras no máximo. "This is fine" original tem 3 palavras — essa é a referência de densidade.
3. **Chamas desaturadas:** quebra o contraste visual clima calmo vs caos. Manter laranja/vermelho altamente saturados.
