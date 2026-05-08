---
id: M13
template_version: 2.0
name: Spongebob Burning Paper (Cartoon)
category: Memes & Social
subcategory: Cartoon Meme
industry: multi
ad_type: meme-static
angles:
- transformation
- deliberate-destruction
- break-rules
- reject-old-way
funnel_stages:
- mofu
- bofu
funnel_stage_primary: tofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- reject-old-playbook
- category-disruption
- controversial-stance
- bold-rebrand
avoid_for:
- enterprise-conservative
- compliance-heavy-finance
- medical-clinical-strict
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
    reason: Native — meme humor viola diretrizes editoriais
  - id: taboola_feed_square
    reason: Native — format reconhecível como comercial
  - id: taboola_midarticle
    reason: Native — paper-burning humor não mimetiza editorial
  - id: fb_right_column
    reason: Low-res — Spongebob + papel ilegíveis em 254x133
  - id: gdn_leaderboard
    reason: 728x90 — cena ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — ilegível
  - id: yt_masthead
    reason: 16:9 — meme cartoon não ancora em wide
template_color_defaults:
  BG_PRIMARY: '#FCF5D6'
  BORDER: '#0A0A0A'
  ACCENT: '#FEFDF0'
  ACCENT_2: '#FF6B35'
  ACCENT_3: '#FFD60A'
  ACCENT_4: '#E63946'
---

# Spongebob Burning Paper (Cartoon)

Versão ilustrada do meme "Spongebob Burning Paper" onde o personagem queima deliberadamente um papel que representa uma regra/hábito/produto antigo. Comunica **rejeição ativa e intencional** do status quo — não é "largar", é "destruir porque serve pra nada". Usar para posicionamento disruptivo, rebrand, novas categorias onde a marca quer declarar guerra ao jeito antigo.

## Psicologia

- **Declaração de quebra:** o ato de queimar é mais forte que largar — comunica que o antigo não só foi rejeitado mas é indigno de existir. Ativa identidade de "rebelde com causa" no viewer.
- **Humor compartilhável:** Spongebob é universalmente reconhecido e não-ameaçador — o meme suaviza uma mensagem potencialmente agressiva, tornando-a compartilhável.

## Visual DNA

**Paleta (uso exato):**
- Fundo: amarelo suave (#FCF5D6) ou branco sujo de cozinha cartoon (#F7F3E8)
- Spongebob-like character: amarelo saturado (#FFE135) com marrom médio, camisa branca + gravata vermelha #E63946 + calça marrom
- Papel sendo queimado: branco creme (#FEFDF0) com texto preto manuscrito ou digitado
- Fogo/chamas: gradient laranja-amarelo-vermelho (#FF6B35 → #FFD60A → #E63946), com linhas de fumaça cinza escuro
- Texto dos labels: preto (#0A0A0A) no papel + branco outline preto para headline (estilo meme)

**Tipografia:**
- Texto no papel queimando: Courier/Times estilo documento tipografado, OU manuscrito casual se for nota de bilhete
- Headline (se houver): Impact-style branco com outline preto grosso
- Copy auxiliar: Montserrat Black branco com outline
- Max 8 palavras por label

**Iluminação:** flat cartoon com cell-shading. Luz do fogo ilumina o rosto do personagem com tom quente laranja. Sombras simplificadas em tom mais escuro do fill base.

**Fundo:** cozinha cartoon minimalista ou fundo chapado amarelo com algumas linhas de movimento radial saindo das chamas. Fumacinha cinza estilizada subindo em espirais.

**Saturação:** alta, cartoon saturado clássico Nickelodeon. As chamas são o único elemento com gradient — resto tudo flat fill.

## Layout por Aspect Ratio

**1:1 / 4:5 (cena única):**
1. Fundo amarelo pastel com linhas radiais saindo do centro das chamas
2. Centro-esquerda: personagem tipo Spongebob (mas genérico para evitar IP — descrever como "yellow square cartoon character with white shirt and red tie"), expressão maliciosa/determinada, segurando isqueiro ou fósforo aceso
3. Centro-direita: papel queimando (papel inclinado, parte de baixo em chamas laranja-amarelo, fumacinha subindo). No papel, em texto tipografado: "{BURNED_LABEL}" — o hábito/regra/produto antigo sendo destruído
4. Top 10-15%: headline Impact-style "{HEADLINE}" em branco com outline preto, max 6 palavras
5. Base 5-10%: brand tag discreto com nome do produto novo ("{BRAND_NAME} — o novo jeito")

**9:16 (cena vertical):**
- Safe zones: top 250px / bottom 250px
- Top 15%: headline
- 15-45%: papel queimando (maior, mais dramático) com label do que está sendo rejeitado
- 45-85%: personagem cartoon segurando o papel e isqueiro/fósforo
- 85-95%: brand tag

**16:9:** NÃO SUPORTADO. Cena vertical do papel queimando não funciona em wide. Redirecionar para M15 (Drake Realistic) em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a bold cartoon-illustrated Paper-Burning meme ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (single scene, illustrated):
- Background: soft pastel {BG_PRIMARY} with subtle radial motion lines emanating from the flame area, flat cartoon style
- Center-left area: a yellow cartoon square character {CHARACTER_DESCRIPTION} (a cheerful square-bodied yellow cartoon figure with a white shirt and red tie and brown pants, large expressive eyes, slightly mischievous confident smile), drawn in bold-outline illustrated style (thick {BORDER} outlines, flat saturated fills, cell-shaded shadows), holding a small burning match or lighter in one hand with a small orange flame at the tip
- Center-right area: a rectangular piece of cream paper {ACCENT} held at a slight angle, with the bottom third engulfed in cartoon flames — a gradient of vibrant {ACCENT_2} to {ACCENT_3} to {ACCENT_4}, flames drawn in a stylized cartoon way with licking tongues of fire
- On the paper, typed in a serif or typewriter-style font, the text "{BURNED_LABEL}" in solid black, clearly readable, correctly spelled, as if it were an official-looking document or rule being destroyed
- Small curls of gray smoke rising from the flames in simple spiral shapes
- Top 12% area: headline "{HEADLINE}" in white Impact-style bold font with thick black outline, centered, max 6 words, uppercase
- Bottom strip 6-10%: small brand tag "{BRAND_NAME}" in clean bold sans-serif, subtle gold or black accent

STYLE:
- Bold cartoon/illustrated, NOT photorealistic — the Nickelodeon-style visual language must be obvious in under 1 second
- Thick black outlines on all elements, flat saturated fills
- The warm light from the flames subtly tints the left side of the character's face and the surrounding paper edge in orange
- Character expression: deliberate, playful rebellion — not angry, more "I know exactly what I'm doing and I'm enjoying it"
- Avoid direct visual reference to any copyrighted character — describe as "generic yellow square cartoon guy"
- Max 8 words in the burned label, correct spelling mandatory
- Output text in {LANGUAGE}
- Do NOT add logos, watermarks, footer bars, or call-to-action buttons beyond the brand tag and headline
- Do NOT add extra text beyond the specified labels and headline

LAYER PRIORITY (if model must crop, keep in this order):
1. Burning paper with its label
2. Cartoon character holding the match/lighter
3. Flames and smoke
4. Headline
5. Brand tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with a vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top area (5-15%): headline "{HEADLINE}" centered
- Upper-middle (15-48%): the burning paper held vertically, with its typewriter-style label, bottom engulfed in flames, smoke curling upward
- Lower-middle (48-88%): the yellow cartoon character holding the paper from below, with the match/lighter in the other hand, expressive face lit by flame light
- Bottom (88-94%): brand tag

Everything else (palette, illustration style, text rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"bold"` |
| `CHARACTER_DESCRIPTION` | sim | — | `"yellow square cartoon guy with white shirt and red tie"` |
| `BURNED_LABEL` | sim | — | `"DIETA RESTRITIVA QUE NÃO FUNCIONA"` (≤ 8 palavras) |
| `BURNED_LABEL_STYLE` | não | `"typewriter"` | `"typewriter"` / `"handwritten"` / `"official-document"` |
| `HEADLINE` | sim | — | `"QUEIMANDO O MANUAL VELHO"` (≤ 6 palavras) |
| `TONE` | sim | `"playful-rebellion"` | `"playful-rebellion"` / `"bold-disruption"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (contra-mito):**
```
"Creatina é coisa de academia de marombeiro."
"Depois dos 50 não precisa mais disso."

Tudo mito. Tudo papel queimado.

A Douravita foi formulada exatamente para quem tem 55+ e quer voltar a ter força.
```

**Primary Text — Variação B (manifesto curto):**
```
Os livros velhos de nutrição dizem uma coisa.
A ciência atualizada diz outra.

A gente ficou com a ciência. 🔥

Creatina Douravita — formulada para longevidade, não para marombeiro.
```

**Primary Text — Variação C (humor direto):**
```
Quem disse que depois dos 55 é pra aceitar perder massa muscular?

Pega esse manual aí e bota fogo.
(A gente ajuda com a creatina certa.)
```

**Título do anúncio (headline):**
- A: `Queimando o mito da creatina`
- B: `Manual velho não serve mais`
- C: `Pega fogo, sabedoria ultrapassada`

## Variações A/B do Formato

1. **V1 — Dark Rebellion:** fundo preto com fogo ainda mais dramático, personagem silhueta em contraluz do fogo. Sensação mais "punk rock", menos cartoon infantil. Funciona para audiências 30-45.
2. **V2 — Multiple Papers:** em vez de um papel, vários papéis empilhados sendo queimados, cada um com um mito/regra antiga diferente. Funciona quando a marca destrói múltiplas crenças ("Mito 1: X / Mito 2: Y / Mito 3: Z").
3. **V3 — Torn Paper (não burning):** substitui queimar por rasgar o papel ao meio. Menos agressivo visualmente, ainda funciona como rejeição, aprovado em mais placements sensíveis (saúde, finanças).

## Compliance (BR)

- **CDC / propaganda:** o "label queimado" não pode nomear marca concorrente ("X Marca" não serve) — usar crença/mito/categoria genérica ("dieta restritiva", "exercício sem resultado").
- **Meta Ads:** fogo cartoon é geralmente aceito, mas evite imagens que possam sugerir violência/dano real. Manter estilizado e obviamente cartoon. Policy-sensitive: saúde mental, finanças — talvez substituir por V3 (torn paper).
- **ANVISA (suplementos Douravita):** "queimar o mito" não pode virar promessa de cura. Headlines devem focar em mudança de crença/hábito, nunca em resultado terapêutico.
- **Direitos autorais:** NÃO usar Spongebob oficial — descrever como "generic yellow square cartoon guy" para evitar IP violation. Nickelodeon é agressivo com DMCA.

## Export Specs

- Formato: PNG (preferido — preserva outlines cartoon e contrastes de chamas) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `M13-{produto-slug}-{variante}-{aspect}.png`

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

1. **Fogo parecendo real demais:** se as chamas virarem fotorrealistas, o anúncio pode ser reprovado por Meta por "conteúdo violento/perigoso". Manter estilizado cartoon sempre.
2. **Label queimado nomeia concorrente:** risco legal direto. Sempre usar categoria, mito ou crença — nunca "Marca Concorrente".
3. **Personagem muito parecido com Spongebob oficial:** DMCA takedown do Paramount/Nickelodeon. Descrição tem que ser genérica ("yellow square cartoon guy") e o modelo não deve tentar reproduzir fielmente.
