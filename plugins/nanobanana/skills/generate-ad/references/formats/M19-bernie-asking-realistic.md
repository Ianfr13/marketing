---
id: M19
template_version: 2.0
name: Bernie Asking (Realistic)
category: Memes & Social
subcategory: Realistic Meme
industry: multi
ad_type: meme-static
angles: [direct-ask, bold-value-prop, call-to-reason, populist-appeal]
funnel_stages: [tofu, mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 3
text_heavy: true
generation_steps: 2
best_for: [bold-ask, price-challenge, value-reframe, populist-call]
avoid_for: [luxury-premium-silent, enterprise-formal, political-context-sensitive]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: single-scene, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: single-scene }
  "9:16": { pixels: "1080x1920", layout: single-scene-vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,    name: "Instagram Feed",    aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories, name: "Instagram Stories", aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_feed,    name: "Facebook Feed",     aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories, name: "Facebook Stories",  aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — figura política real viola diretrizes editoriais" }
    - { id: taboola_feed_square,    reason: "Native — Bernie Sanders reconhecível pode ser editorial-sensitive" }
    - { id: taboola_midarticle,     reason: "Native — contexto político inadequado" }
    - { id: fb_right_column,        reason: "Low-res — Bernie + legendas ilegíveis" }
    - { id: gdn_leaderboard,        reason: "728x90 — cena ilegível" }
    - { id: gdn_mobile_banner,      reason: "320x50 — ilegível" }
    - { id: gdn_large_mobile,       reason: "320x100 — ilegível" }
    - { id: yt_masthead,            reason: "16:9 — cena meme podium não ancora em wide" }
funnel_stage_primary: tofu
---

# Bernie Asking (Realistic)

Versão fotorrealista do meme "I Am Once Again Asking" — Bernie Sanders em um pódio, olhando sério para a câmera, fazendo uma pergunta/pedido direto ao viewer. Usar quando a marca quer fazer um **apelo direto, apaixonado e populista** — reframe de preço, chamada para considerar um valor, desafio a um comportamento coletivo. Funciona bem em categorias onde a marca tem viés "democrático" ou "pro-consumidor".

## Psicologia

- **Autoridade + intimidade:** Bernie é reconhecido como figura populista — o meme simula um apelo pessoal direto ao viewer, quebrando a 4ª parede do ad.
- **Imperativo direto:** "Estou pedindo novamente" ativa urgência + sensação de que o viewer já ignorou uma vez, criando leve culpa produtiva.

## Visual DNA

**Paleta (uso exato):**
- Fundo: foto original do template — pódio neutro cinza/bege, audiência desfocada ao fundo, iluminação de evento político
- Bernie: preservar sem alteração — casaco preto, camisa branca, cabelo grisalho
- Texto: branco puro (#FFFFFF) com outline preto grosso, estilo legenda de vídeo
- Posição do texto: normalmente na parte inferior do frame (como legenda de captura de tela de discurso)

**Tipografia:**
- Texto principal (o "ask"): Impact bold caixa alta, branco com outline preto 4-6px, centralizado na parte inferior
- Posicionamento: como se fosse uma legenda sobreposta a captura de vídeo
- Max 8 palavras no ask principal (pode quebrar em 2 linhas)

**Iluminação:** preservar iluminação do template — luz de evento com key light frontal, sombra suave atrás.

**Fundo:** preservar audiência desfocada atrás de Bernie, sem substituição.

**Saturação:** natural do template (levemente dessaturada, como captura de transmissão de notícias).

## Layout por Aspect Ratio

**1:1 / 4:5 (cena única — preserva template):**
1. Fundo: cena original do pódio com Bernie gesticulando/falando sério
2. Bernie ocupando 60-70% da altura do frame, centrado ou levemente à esquerda
3. Texto principal "{ASK_TEXT}" sobreposto na parte inferior (15-20% da altura) em Impact branco com outline preto, centralizado
4. Opcional: pequena legenda "[NOME DA MARCA]" acima do ask, em caixa alta menor, simulando chyron de noticiário
5. Base 5%: brand tag discreto OU integrado no chyron

**9:16 (vertical — crop do template):**
- Safe zones: top 250px / bottom 250px
- Top 10%: pequeno chyron "{BRAND_NAME} ESTÁ PEDINDO DE NOVO"
- 10-75%: Bernie ocupando maior altura do frame (crop vertical)
- 75-90%: ask text em Impact branco/outline preto, pode quebrar em 2-3 linhas
- 90-95%: brand tag

**16:9:** NÃO SUPORTADO. Cena do pódio é naturalmente vertical/quadrada. Em wide fica vazio lateral. Redirecionar para formato wide de declaração (F125).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

**IMPORTANT: This format requires the Bernie Asking photo template as a reference image. Pass `brand-assets/meme-references/realistic/bernie-asking-template.jpg` as --reference.**

```nano-banana-template
Use the provided Bernie Asking (I Am Once Again Asking) meme photo template as the base image. Recreate the EXACT photographic composition from the reference, maintaining Bernie Sanders at the podium, his serious expression, gesturing hands, black coat, white shirt, gray hair, and the blurred political event background.

COMPOSITION (single scene, preserve template):
- Preserve the original scene exactly: Bernie Sanders standing at a podium, looking directly forward with a serious expression, one hand slightly raised in a gesturing motion, wearing his black coat and white shirt, gray hair visible, microphone in front of him
- Background: blurred audience/event crowd, neutral-toned political event setting, natural lighting — keep photorealistic
- Overlay the text "{ASK_TEXT}" on the lower portion of the frame (approximately 15-20% from bottom), in bold white Impact-style font with thick black outline (4-6px), uppercase, centered horizontally, max 8 words, readable, correctly spelled — styled as a news caption or video subtitle
- Optional chyron bar: a small caption at the very top of the frame (5-8%) with text "{CHYRON_TEXT}" in white Impact font with black outline, simulating a news ticker (e.g., "{BRAND_NAME} IS ONCE AGAIN ASKING")

STYLE:
- Photorealistic — preserve the original photo template's lighting, color grading, and Bernie's likeness exactly
- Do NOT alter Bernie's face, outfit, posture, or the background
- Text styled like a direct-to-camera video subtitle / meme caption
- Output text in {LANGUAGE}
- Do NOT add logos, watermarks, footer bars, or call-to-action buttons beyond the brand tag
- Do NOT add extra text beyond the ask text and optional chyron
- Do NOT insert any political party logos, flags, or specific political campaign branding

LAYER PRIORITY (if model must crop, keep in this order):
1. Bernie Sanders at the podium (fully visible)
2. Ask text caption
3. Optional chyron
4. Background audience context
5. Brand tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with a vertical crop of the same scene:
- Safe zones: avoid top 250px and bottom 250px
- Top area (5-12%): optional chyron "{CHYRON_TEXT}" as a news ticker bar
- Middle (12-78%): Bernie at the podium, cropped vertically, filling most of the frame height, his face and upper body the focal point
- Lower (78-92%): ask text "{ASK_TEXT}" in large Impact-style white with black outline, can span 2-3 lines if needed
- Bottom (92-95%): brand tag

Everything else (photorealistic style, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"bold"` | `"bold"` / `"playful"` / `"populist"` |
| `ASK_TEXT` | sim | — | `"ESTOU PEDINDO DE NOVO: TOME CREATINA"` (≤ 8 palavras) |
| `CHYRON_TEXT` | não | — | `"DOURAVITA PEDE DE NOVO"` |
| `HEADLINE` | não | — | (ficaria redundante com ask; geralmente omitido) |
| `TONE` | sim | `"populist-bold"` | `"populist-bold"` / `"playful-serious"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `REFERENCE_IMAGE` | sim | `"brand-assets/meme-references/realistic/bernie-asking-template.jpg"` | path |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (apelo direto):**
```
Pela terceira vez: tome creatina depois dos 55.

Não é marombeiro. Não é juventude. É ciência — reduz sarcopenia, aumenta força, protege cognição.

Por favor. Estamos pedindo de novo. 🎙️
```

**Primary Text — Variação B (humor + autoridade):**
```
Dr. Ian Francio, pesquisador em longevidade, resume:

"É a terceira vez que peço. Se você tem mais de 55, creatina é uma das ferramentas mais eficazes para manter massa muscular. Não é opcional."

A Douravita tá aqui quando você decidir ouvir.
```

**Primary Text — Variação C (populista / reframe de preço):**
```
Pela terceira vez: não, creatina não é cara.

89 reais rendem 90 dias de uso.
Um café por dia rende menos.

Estou pedindo de novo: experimenta.
```

**Título do anúncio (headline):**
- A: `Pela terceira vez: tome creatina`
- B: `Estamos pedindo de novo`
- C: `89 reais por 90 dias de força`

## Variações A/B do Formato

1. **V1 — Founder Replacement:** em vez de Bernie, usar foto do fundador (Dr. Ian Francio) no mesmo pose de pódio e pedido direto. Remove riscos políticos, mantém o apelo populista-personalizado. Requer foto custom.
2. **V2 — Series of Asks:** 3 imagens em carrossel, cada uma com Bernie fazendo um pedido escalado ("TOME CREATINA" / "TOME ESSA CREATINA" / "TOME ESSA CREATINA HOJE"). Funciona em carrossel nativo.
3. **V3 — Chyron-Heavy:** adicionar barra de notícias completa no topo com scroll horizontal de texto tipo "BREAKING: CREATINA DEPOIS DOS 55 PROTEGE MASSA MUSCULAR" + Bernie abaixo com ask menor. Estética "breaking news" amplificada.

## Compliance (BR)

- **Figura política real:** Bernie Sanders é figura política ativa. Usar em ad NÃO-POLÍTICO é fair use memático, mas Meta Ads pode reprovar em contexto sensível. Disclaimers recomendados ("use of meme template — no political endorsement"). EM CAMPANHAS POLÍTICAS BR, NUNCA USAR (TSE).
- **CDC / propaganda:** o "ask" não pode prometer resultados terapêuticos. "Tome creatina após 55" é ok como posicionamento; "cure sua sarcopenia" não é.
- **Meta Ads:** políticas de ads políticos (Special Ad Category) podem ser acionadas se o Bernie for lido como endosso político. Manter claramente em contexto humorístico-comercial.
- **ANVISA (suplementos Douravita):** alegações em tom "direto ao consumidor" não isentam das regras ANVISA. Manter foco em benefício descritivo.

## Export Specs

- Formato: PNG (preferido — preserva foto + Impact text crispness) ou JPG 92%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `M19-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em miniatura no rodapé
- CTA / botão externo
- QR code
- URL / short link
- Termos legais em fonte pequena
- Selos regulatórios (ANVISA, Creapure®)
- Disclaimer "Uso de meme — não é endosso político"

## Erros Comuns

1. **Gerar Bernie do zero sem template:** o reconhecimento facial falha e o meme perde o impacto. Sempre passar reference image.
2. **Ask com mais de 8 palavras:** vira parágrafo e quebra o ritmo de "pedido direto". Manter em frase única curta.
3. **Contexto político não-disclaimed:** risco de ad ser reprovado por Meta em Special Ad Category ou removido por TSE no Brasil durante períodos eleitorais. Sempre enfatizar contexto humorístico.
