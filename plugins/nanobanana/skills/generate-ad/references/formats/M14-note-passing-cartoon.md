---
id: M14
template_version: 2.0
name: Note Passing (Cartoon)
category: Memes & Social
subcategory: Cartoon Meme
industry: multi
ad_type: meme-static
angles:
- in-group-sharing
- secret-tip
- insider-knowledge
- peer-recommendation
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- word-of-mouth-framing
- insider-tip-positioning
- community-angle
- curiosity-hook
avoid_for:
- enterprise-formal
- luxury-high-end
- direct-sale-bofu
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
    reason: Native — cena escolar/meme viola diretrizes editoriais
  - id: taboola_feed_square
    reason: Native — formato reconhecível como comercial
  - id: taboola_midarticle
    reason: Native — humor visual quebra mimetismo editorial
  - id: fb_right_column
    reason: Low-res — cena de 2 pessoas + nota ilegíveis
  - id: gdn_leaderboard
    reason: 728x90 — cena ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — ilegível
  - id: yt_masthead
    reason: 16:9 — meme cartoon não ancora em wide
template_color_defaults:
  BG_PRIMARY: '#D4B88A'
  BG_SECONDARY: '#F5F2E8'
  BORDER: '#0A0A0A'
  ACCENT: '#FDF6DC'
  BORDER_2: '#FFD60A'
---

# Note Passing (Cartoon)

Versão ilustrada do meme "Note Passing" — dois personagens (tipicamente em cena escolar ou amigos) trocando um bilhete dobrado por baixo da mesa, com olhar de cumplicidade. O bilhete contém a "dica secreta" ou "indicação do produto". Usar quando o ângulo é **indicação entre amigos / tip de insider / descoberta compartilhada**. Faz a marca parecer recomendação orgânica, não anúncio.

## Psicologia

- **Pertencimento/in-group:** note passing simboliza "segredo entre nós" — ativa sensação de ser parte de um grupo privilegiado que já descobriu o produto antes dos outros.
- **Curiosidade pelo conteúdo oculto:** o cérebro é cabeado para querer ler o bilhete. O conteúdo visível na nota funciona como hook de alta atenção.

## Visual DNA

**Paleta (uso exato):**
- Fundo: tons de madeira clara (#D4B88A) de mesa de escola/café OU papel de caderno quadriculado (#F5F2E8 com linhas #CCC)
- Personagens: ilustrado cartoon limpo, linhas pretas grossas (#0A0A0A), roupas em cores pastel ou saturadas
- Bilhete: papel levemente amarelado (#FDF6DC) ou branco sujo (#F9F6EE), levemente dobrado nas bordas, texto manuscrito preto
- Destaque do produto no bilhete: marcado com marca-texto amarelo #FFD60A OU cor do brand
- Headline: branco com outline preto (estilo meme) ou colorido no brand

**Tipografia:**
- Texto no bilhete: manuscrito informal (Caveat, Patrick Hand, Architects Daughter) — letra de aluno
- Headline principal: Impact-style branco com outline preto ou Montserrat Black
- Max 8 palavras no bilhete + headline

**Iluminação:** flat cartoon sem luz fotográfica. Sombras em tom mais escuro da cor base. Bilhete tem leve drop shadow indicando que está acima da mesa.

**Fundo:** textura de mesa de madeira OU caderno quadriculado. Detalhes opcionais: canto de caneta, canto de caderno, braço de cadeira — mas SEM lotar a cena. Foco nos personagens + bilhete.

**Saturação:** média-alta, cartoon clean estilo "Adventure Time" ou "Bee and Puppycat" — charmoso, não infantilizado demais.

## Layout por Aspect Ratio

**1:1 / 4:5 (cena única):**
1. Fundo: mesa de madeira clara ou caderno quadriculado, vista de cima a levemente inclinada
2. Dois personagens cartoon nas laterais (40% do frame juntos): um à esquerda passando o bilhete, outro à direita recebendo/lendo. Expressões de cumplicidade + leve sorriso. Olhares para o bilhete OU um para o outro
3. Centro: o bilhete aberto ou semi-dobrado, ocupando 25-30% do frame, com o texto manuscrito legível: cabeçalho "PSIU, [PERSONAGEM]!" + linha principal "{NOTE_MAIN_TEXT}" + destaque com marca-texto amarelo no nome do produto "{PRODUCT_HIGHLIGHT}"
4. Top 10-12%: headline opcional "{HEADLINE}" em Impact-style branco outline preto
5. Base 5-8%: brand tag discreto

**9:16 (cena vertical):**
- Safe zones: top 250px / bottom 250px
- Top 12%: headline
- 12-45%: personagem esquerdo de lado/costas passando o bilhete
- 40-70%: bilhete ampliado com texto + marca-texto no produto
- 65-92%: personagem direito recebendo/lendo o bilhete
- 92-96%: brand tag

**16:9:** NÃO SUPORTADO. Formato horizontal achata a intimidade da troca e o bilhete fica pequeno demais. Redirecionar para M15 (Drake Realistic) em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a bold cartoon-illustrated Note Passing meme ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (single scene, illustrated):
- Background: a light wooden school-desk surface {BG_PRIMARY} with subtle grain texture, viewed from a slightly top-down angle, OR a grid notebook paper texture {BG_SECONDARY} with faint blue grid lines — pick {BACKGROUND_STYLE}
- Two cartoon characters on the sides of the frame, drawn in bold-outline illustrated style (thick {BORDER} outlines, flat saturated fills, cell-shaded), taking up about 40% of the frame combined:
  * Left character: {CHARACTER_A_DESCRIPTION}, leaning slightly, one arm extended passing a folded note across the desk, wearing a warm knowing smile, looking toward the right character
  * Right character: {CHARACTER_B_DESCRIPTION}, receiving or already holding the note, eyes wide with curiosity, small excited smile
- Center of frame, occupying about 25-30% of the image: the note itself, drawn as a piece of slightly-yellowed cream paper {ACCENT} with soft bent corners and a subtle drop shadow, partially unfolded so the content is clearly readable, held between the two hands OR mid-transfer between them
- On the note, handwritten in a casual child-like or notebook cursive font (Caveat / Patrick Hand style), in black ink, the following text:
  * Top line: "PSIU, {FRIEND_NAME}!" (informal greeting)
  * Main line: "{NOTE_MAIN_TEXT}" (the recommendation/secret, maximum 8 words)
 * The product name "{PRODUCT_HIGHLIGHT}" is highlighted with a {BORDER_2} marker/highlighter stroke underneath it, as if someone marked it with a highlighter pen
- Optional top 10% area: headline "{HEADLINE}" in white Impact-style bold font with thick black outline, centered, max 6 words, uppercase
- Bottom strip 5-8%: small brand tag "{BRAND_NAME}" in clean bold sans-serif, subtle brand color accent

STYLE:
- Bold cartoon/illustrated, NOT photorealistic — like modern Adventure Time or Bee and Puppycat style
- Thick black outlines on all elements, flat saturated fills with minimal cell-shaded shadows
- Character expressions convey shared secret / insider knowledge — not mean-spirited, warm and playful
- The note must be the visual focus: clearly readable, centered in visual weight
- Correct spelling mandatory on handwritten note
- Output text in {LANGUAGE}
- Do NOT add logos, watermarks, footer bars, or call-to-action buttons beyond the brand tag and headline
- Do NOT add extra text beyond the specified handwritten note and optional headline

LAYER PRIORITY (if model must crop, keep in this order):
1. The note with readable handwritten text
2. Both characters (sides)
3. Headline
4. Yellow highlighter mark on product name
5. Brand tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with a vertical composition:
- Safe zones: avoid top 250px and bottom 250px
- Top 12% (from ~5% to 15%): headline "{HEADLINE}" centered
- Upper (15-45%): left character from side/back view, arm extended passing the note downward into frame
- Middle (40-70%): the folded/semi-open note enlarged, centered, with clear handwritten text and yellow highlighter mark on product name
- Lower (65-92%): right character receiving/reading, face showing curious excitement
- Bottom (92-96%): brand tag

Everything else (palette, illustration style, text rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"premium"` / `"minimalist"` |
| `BACKGROUND_STYLE` | sim | `"wooden desk"` | `"wooden school desk"` / `"grid notebook paper"` |
| `CHARACTER_A_DESCRIPTION` | sim | — | `"Brazilian woman in her 50s with curly hair, casual blouse"` |
| `CHARACTER_B_DESCRIPTION` | sim | — | `"Brazilian man in his 60s with gray hair, casual shirt"` |
| `FRIEND_NAME` | sim | — | `"AMIGA"` / `"MARIA"` |
| `NOTE_MAIN_TEXT` | sim | — | `"testa essa creatina, faz diferença"` (≤ 8 palavras) |
| `PRODUCT_HIGHLIGHT` | sim | — | `"Creatina Douravita"` (parte do NOTE_MAIN_TEXT com marca-texto amarelo) |
| `HEADLINE` | não | — | `"A DICA QUE CORRE NO WHATSAPP"` (≤ 6 palavras) |
| `TONE` | sim | `"warm-insider"` | `"warm-insider"` / `"playful-secret"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (peer recommendation):**
```
Sabe aquela dica que alguém manda no grupo da família? 📝

A Creatina Douravita virou isso entre quem tem mais de 55.

Amiga passa pra amiga. Grupo de caminhada passa pros primos. E quando você vê, metade do bairro já testou.
```

**Primary Text — Variação B (insider framing):**
```
"Psiu, testa essa creatina."

Essa frase tá rodando nos grupos de WhatsApp de quem já passou dos 55 e descobriu que força muscular não precisa cair com a idade.

A dica secreta é: Douravita.
```

**Primary Text — Variação C (convite direto):**
```
Quem descobriu a Creatina Douravita normalmente conta pra duas pessoas:
1. O cônjuge
2. O melhor amigo

Agora você tá na lista. Passa adiante (ou guarda pra você — nós não julgamos).
```

**Título do anúncio (headline):**
- A: `A dica que corre no grupo`
- B: `Psiu, testa essa creatina`
- C: `A recomendação da amiga funciona`

## Variações A/B do Formato

1. **V1 — WhatsApp Screenshot:** substituir cena ilustrada por um "screenshot" ilustrado de conversa de WhatsApp entre duas pessoas, onde uma manda "testa isso" com link/foto do produto. Mais moderno, ressoa com a realidade digital da audiência 55+.
2. **V2 — Multiple Notes:** várias notas empilhadas sendo trocadas entre múltiplos personagens (cadeia de indicação). Funciona quando o ângulo é "viralizou no grupo".
3. **V3 — Teacher Catches Them:** terceira figura ao fundo (professor/chefe) olhando suspeito. Humor extra + sensação "secret society". Ideal para audiências jovens, menos para 55+.

## Compliance (BR)

- **CDC / propaganda:** o bilhete não pode alegar efeitos de saúde que o produto não tem. Manter copy em termos subjetivos ("faz diferença", "mudou meu treino") — nunca diagnóstico ou cura.
- **Meta Ads:** testimonial/recomendação entre personagens fictícios é ok, mas não pode prometer resultados específicos garantidos. Linguagem neutra tipo "testa", "gostei", "recomendo" passa.
- **ANVISA (suplementos Douravita):** "mudou meu treino" é ok; "curou minha artrose" não. Manter depoimento na caixinha de experiência pessoal, nunca de tratamento.

## Export Specs

- Formato: PNG (preferido — preserva detalhes do handwriting e marca-texto) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `M14-{produto-slug}-{variante}-{aspect}.png`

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

1. **Handwriting ilegível:** se a letra no bilhete estiver borrada ou muito cursiva, o anúncio falha — o bilhete É o herói. Usar fontes manuscritas claras (Patrick Hand, Caveat) e testar legibilidade em thumbnail.
2. **Cena superdetalhada:** adicionar muitos props (lápis, cadernos, celular, etc.) tira foco do bilhete. Manter fundo simples — mesa + dois personagens + bilhete.
3. **Sem marca-texto amarelo:** o highlight no nome do produto é o que fixa a memória visual. Pular esse detalhe = anúncio esquecível.
