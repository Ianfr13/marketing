---
id: M12
template_version: 2.0
name: Running Away Balloon (Cartoon)
category: Memes & Social
subcategory: Cartoon Meme
industry: multi
ad_type: meme-static
angles:
- transformation
- letting-go
- upgrade
- liberation
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- transformation-narrative
- switch-away-from-old
- upgrade-messaging
- before-after
avoid_for:
- enterprise-b2b
- luxury-premium-serious
- cold-audience-unfamiliar-with-meme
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
    layout: single-scene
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
    reason: Native — meme format viola diretrizes editoriais
  - id: taboola_feed_square
    reason: Native — formato meme é comercial reconhecível
  - id: taboola_midarticle
    reason: Native — humor visual quebra mimetismo editorial
  - id: fb_right_column
    reason: Low-res — labels ilegíveis em 254x133
  - id: gdn_leaderboard
    reason: 728x90 — personagem + balão ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — ilegível
  - id: yt_masthead
    reason: 16:9 — meme cartoon não ancora em wide
template_color_defaults:
  BG_PRIMARY: '#BEE5F5'
  BG_SECONDARY: '#F0E8FF'
  BORDER: '#0A0A0A'
---

# Running Away Balloon (Cartoon)

Versão ilustrada do meme "Running Away Balloon" — personagem solta um balão que sobe carregando o "velho hábito/produto/problema", enquanto o personagem caminha em direção ao novo (a sua marca). Usar quando a narrativa é sobre **deixar algo para trás** e adotar a nova solução. Funciona especialmente em audiências quentes que já reconhecem o problema mas precisam do empurrão para trocar.

## Psicologia

- **Transformação simbólica:** soltar o balão é metáfora universal de "largar algo que pesava" — gera leveza emocional e associa sua marca ao alívio, não ao esforço.
- **Pertencimento ao meme:** reconhecer o template dá dopamina imediata; o viewer processa o anúncio como conteúdo de amigo, não como ad.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradient céu pastel (#BEE5F5 → #F0E8FF) ou off-white com nuvens simplificadas
- Personagem: cartoon/ilustrado com linhas grossas pretas (#0A0A0A), cores chapadas saturadas
- Balão: vermelho vibrante (#E63946) ou roxo (#7B4FE8) — a cor "do problema antigo"
- Cartaz/placa segurada (apontando para o novo): verde vivo (#2F855A) ou dourado (#F4B942) — a cor "da solução"
- Texto dos labels: branco com outline preto grosso (estilo meme clássico)

**Tipografia:**
- Label no balão (problema antigo): bold caixa alta, Impact-style, branco outline preto
- Label sendo segurada pelo personagem (produto novo): Impact-style branco com outline preto
- Copy auxiliar (se houver headline): Montserrat Black branco
- Max 8 palavras por label

**Iluminação:** ilustração flat — sem luz fotográfica. Sombras simplificadas em tom mais escuro da cor base (cell shading). Balão tem highlight circular branco para indicar volume.

**Fundo:** gradient céu simples + 2-3 nuvens cartoon brancas estilizadas. Sem fotorealismo. Vento sugerido por linhas de movimento horizontais finas atrás do balão.

**Saturação:** cores altamente saturadas estilo cartoon dominguão infantil — o visual precisa gritar "meme ilustrado" em 0.3s.

## Layout por Aspect Ratio

**1:1 / 4:5 (cena única):**
1. Fundo: céu pastel com 2-3 nuvens
2. Centro-esquerda/base: personagem cartoon (40% altura), caminhando para a direita, sorrindo, segurando uma placa/cartaz na mão OU segurando uma nova embalagem do produto. A placa tem o label "{NEW_PRODUCT_LABEL}" em Impact branco/outline preto
3. Top-direito: balão vermelho/roxo subindo (30% altura do frame), com o label "{OLD_THING_LABEL}" escrito na superfície do balão em Impact branco/outline preto. Cordinha do balão já cortada/solta, flutuando
4. Linhas de movimento horizontais atrás do balão sugerindo que ele está subindo/afastando
5. Opcional topo/base: headline curto em Montserrat Black "Largue o que não serve mais" (≤8 palavras)

**9:16 (cena vertical):**
- Safe zones: top 250px / bottom 250px
- Top 40%: balão subindo com label do problema antigo
- Centro 30%: linhas de movimento + nuvens
- Base 30%: personagem caminhando segurando placa com produto novo

**16:9:** NÃO SUPORTADO. Formato meme não ancora em landscape. Redirecionar para M15 (Drake Realistic) em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a bold cartoon-illustrated Running Away Balloon meme ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (single scene, illustrated):
- Background: soft pastel sky gradient from {BG_PRIMARY} at top to pale lavender {BG_SECONDARY} at bottom, with 2-3 simple white cartoon cloud shapes floating, flat illustrated style
- Lower-left to center-bottom: cartoon character, {CHARACTER_DESCRIPTION}, drawn in bold-outline illustrated style (thick {BORDER} outlines, flat saturated colors, cell-shaded), walking forward with a relieved or happy expression, holding up {NEW_PRODUCT_VISUAL} in one hand as a sign/board — the held item clearly shows "{NEW_PRODUCT_LABEL}" in white Impact-style bold font with thick black outline
- Upper-right area: a round helium balloon, {OLD_PROBLEM_COLOR} color (vibrant flat fill), floating upward and away with its string already cut and curling, rendered in the same bold-outline illustrated style; across the surface of the balloon the label "{OLD_THING_LABEL}" is written in white Impact-style bold font with thick black outline, readable, correctly spelled
- Horizontal motion lines (thin black ink strokes) trailing behind the balloon to indicate it is drifting away
- A small cut string piece floating between the character and the balloon
- Optional top area: short headline "{HEADLINE}" in Montserrat Black white uppercase with thin black stroke, max 6 words
- Optional bottom strip: thin bar with brand tag "{BRAND_NAME}" in small clean sans-serif

STYLE:
- Bold cartoon/illustrated, NOT photorealistic — like a high-quality meme template drawn in clean vector style
- Thick black outlines on all elements, flat saturated fills with minimal cell-shaded shadows
- Character faces are expressive and cartoony (large eyes, clear smile)
- The meme visual language must be instantly recognizable — the "letting go of balloon" metaphor reads in under 1 second
- Max 8 words per label, correct spelling mandatory
- Output text in {LANGUAGE}
- Do NOT add logos, watermarks, footer bars, or call-to-action buttons beyond the brand tag and headline
- Do NOT add extra text beyond the specified labels and headline

LAYER PRIORITY (if model must crop, keep in this order):
1. Character holding the new product sign
2. Balloon with old-problem label
3. Headline
4. Motion lines and cut string
5. Brand tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with a vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top 40% (from ~10% to 50%): the balloon with old-problem label, drifting upward, motion lines behind it, one cloud nearby
- Middle 10% (~45-55%): cut string piece floating, pale sky
- Lower 40% (~55-90%): character walking forward holding the new-product sign with its label, bold outlined illustration
- Headline "{HEADLINE}" centered at very top (3-8%)
- Brand tag at very bottom (92-96%)

Everything else (palette, illustration style, text rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"premium"` / `"minimalist"` |
| `CHARACTER_DESCRIPTION` | sim | — | `"a cheerful middle-aged Brazilian man in casual workout clothes"` |
| `OLD_THING_LABEL` | sim | — | `"DOR NAS ARTICULAÇÕES"` (≤ 8 palavras) |
| `OLD_PROBLEM_COLOR` | sim | `"vibrant red"` | `"vibrant red #E63946"` / `"deep purple #7B4FE8"` |
| `NEW_PRODUCT_LABEL` | sim | — | `"CREATINA DOURAVITA"` (≤ 8 palavras) |
| `NEW_PRODUCT_VISUAL` | sim | — | `"a matte-black jar with gold label"` |
| `HEADLINE` | não | — | `"LARGA O QUE NÃO SERVE MAIS"` (≤ 6 palavras) |
| `TONE` | sim | `"playful-liberation"` | `"playful-liberation"` / `"warm-relief"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (leve / transformação):**
```
Tá cansado de tomar suplemento e não sentir nada? 🎈

Larga. Solta. Deixa ir.

E experimenta uma creatina que realmente é pensada pra quem tem mais de 55.
```

**Primary Text — Variação B (direta / ancoragem):**
```
O balão que você solta hoje = tempo que você não vai mais perder com suplemento ruim.

Creatina Douravita: matéria-prima Creapure®, formulação para 55+, 98% de recomendação.

Bora trocar?
```

**Primary Text — Variação C (humor / convite):**
```
Quem tem mais de 50 já deve ter tomado uns 3 suplementos que prometeram e não entregaram.

Solta o balão desses aí.

A creatina certa tá esperando do outro lado.
```

**Título do anúncio (headline):**
- A: `Larga o suplemento que não funciona`
- B: `Solta o balão. Pega a creatina certa.`
- C: `3 suplementos depois, a gente aprende`

## Variações A/B do Formato

1. **V1 — Multiple Balloons:** em vez de um balão, 3-4 balões subindo, cada um com um "problema antigo" diferente ("CANSAÇO", "FALTA DE FORÇA", "DESÂNIMO"). Personagem no chão segurando a placa do produto. Funciona quando o produto resolve múltiplas dores.
2. **V2 — Dark Mode:** fundo noturno estrelado, balão com cor neon, personagem iluminado por luz da placa. Sensação cinematográfica, ideal para brands premium ou audiências jovens acostumadas a dark mode.
3. **V3 — Split Before/After:** divida o frame ao meio. Painel esquerdo mostra o personagem triste segurando o balão AINDA preso (o problema). Painel direito mostra o momento exato do corte da cordinha + sorriso. Mais dramático e educativo.

## Compliance (BR)

- **CDC:** o label do "balão antigo" nunca deve nomear marca concorrente — usar categoria genérica ("suplemento que não funciona", "creatina ruim"). Nomear competidor = risco de processo.
- **Meta Ads:** memes são aceitos, mas humor não pode ser ofensivo ou discriminatório (idade, corpo, saúde mental). Manter tom leve e inclusivo.
- **ANVISA (suplementos Douravita):** não prometer que "soltar o outro suplemento" cura/trata doença. O copy do "problema antigo" deve focar em experiência subjetiva ("não senti nada", "não funcionou"), nunca em diagnóstico.

## Export Specs

- Formato: PNG (preferido — preserva linhas de outline cartoon) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `M12-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em miniatura no rodapé
- CTA / botão de ação externo
- QR code
- URL / short link
- Termos legais em fonte pequena
- Selos regulatórios (ANVISA, Creapure®)
- Emojis extras não especificados

## Erros Comuns

1. **Label do balão com +8 palavras:** mata o ritmo meme. Se precisa explicar, não é meme — é ad disfarçado. Cortar para substantivo + adjetivo, no máximo.
2. **Personagem com rosto fotorrealista:** quebra a linguagem meme. Manter estilo cartoon com linhas grossas, olhos grandes, expressão clara.
3. **Labels sem outline preto:** sem o contorno clássico Impact+outline, não é lido como meme. Sempre aplicar stroke preto grosso no texto.
