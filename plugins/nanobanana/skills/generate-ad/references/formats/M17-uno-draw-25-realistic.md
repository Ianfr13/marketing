---
id: M17
template_version: 2.0
name: UNO Draw 25 (Realistic)
category: Memes & Social
subcategory: Realistic Meme
industry: multi
ad_type: meme-static
angles: [pain-avoidance, stubborn-behavior, rather-suffer-than-act, decision-ultimatum]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: true
generation_steps: 2
best_for: [call-out-avoidance, objection-handling, humorous-confrontation, retargeting]
avoid_for: [b2b-enterprise, luxury-premium, cold-audience-unaware]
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
    - { id: taboola_feed_thumbnail, reason: "Native — meme viola diretrizes editoriais" }
    - { id: taboola_feed_square,    reason: "Native — cartas UNO reconhecíveis como comercial" }
    - { id: taboola_midarticle,     reason: "Native — meme não mimetiza editorial" }
    - { id: fb_right_column,        reason: "Low-res — cartas e rosto ilegíveis em 254x133" }
    - { id: gdn_leaderboard,        reason: "728x90 — cena ilegível" }
    - { id: gdn_mobile_banner,      reason: "320x50 — ilegível" }
    - { id: gdn_large_mobile,       reason: "320x100 — ilegível" }
    - { id: yt_masthead,            reason: "16:9 — meme cartão vertical não ancora em wide" }
funnel_stage_primary: bofu
---

# UNO Draw 25 (Realistic)

Versão fotorrealista do meme "UNO Draw 25" — uma pessoa segurando um leque absurdamente grande de cartas UNO, ao lado da carta "Draw 25" com um texto customizado. Usar quando a narrativa é **"você prefere sofrer 25 vezes a fazer a coisa certa"** — chamar atenção para comportamento de avoidance onde a audiência sabe o que deveria fazer, mas continua não fazendo. Humor auto-depreciativo, ressoa forte com retargeting.

## Psicologia

- **Confronto leve com avoidance:** o meme espelha o comportamento do próprio viewer ("eu também faço isso") sem ser didático — o humor desarma a resistência.
- **Ultimato visualizado:** a carta azul representa a ação simples que evitaria 25 problemas acumulados — reframe clássico de "custo da inação".

## Visual DNA

**Paleta (uso exato):**
- Fundo: foto real do template (fundo claro, cozinha/sala genérica, levemente desfocado)
- Carta UNO azul (Draw 25): azul saturado #2563EB + branco + círculo laranja central com "+25"
- Cartas no leque: cores UNO (vermelho, amarelo, verde, azul) saturadas — o leque todo é propositalmente gigante
- Texto customizado na carta azul: branco puro, Impact-style bold com outline preto fino OU em letra clara sobreposta à área branca da carta
- Texto acima/abaixo da cena: branco com outline preto (estilo meme)

**Tipografia:**
- Texto customizado NA carta azul: sans-serif bold limpa (Inter Bold / Arial Black) em caixa alta, cor escura/preta para legibilidade sobre a área branca da carta
- Labels externos (se houver): Impact bold caixa alta, branco com outline preto 4-6px
- Max 8 palavras no texto da carta

**Iluminação:** preservar iluminação natural do template (luz de ambiente interno, soft). Carta UNO tem leve brilho de papel plastificado.

**Fundo:** preservar o fundo original do template. Pessoa segurando leque fica em foco principal, fundo levemente bokehzado.

**Saturação:** natural para fundo + pessoa; altamente saturada para as cartas UNO (o contraste de cor é parte do humor).

## Layout por Aspect Ratio

**1:1 / 4:5 (cena única — preserva template):**
1. Fundo: cena original do template com pessoa segurando leque gigante de cartas
2. Lado esquerdo ou direito: a carta UNO "Draw 25" em destaque visual, angulada como se estivesse sendo exibida. Na área branca central da carta, em lugar do "+25" original, colocar o texto customizado "{CARD_TEXT}" representando a ação que a pessoa se recusa a fazer
3. Leque de cartas à outra mão da pessoa — desproporcionalmente grande, representando as 25 cartas acumuladas (as consequências da inação)
4. Expressão da pessoa: resignação, leve sorriso "eu sei que estou errado" — NÃO alterar a expressão original do template
5. Opcional top 10%: headline "{HEADLINE}" em Impact branco outline
6. Base 5-8%: brand tag discreto

**9:16 (vertical):**
- Safe zones: top 250px / bottom 250px
- Top 12%: headline
- 12-55%: carta UNO azul ampliada em destaque com texto customizado
- 55-92%: pessoa segurando leque gigante, expressão resignada
- 92-96%: brand tag

**16:9:** NÃO SUPORTADO. Carta UNO é vertical e o leque ocupa altura — em landscape achata demais. Redirecionar para formato de "antes/depois" horizontal (F125).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

**IMPORTANT: This format requires the UNO Draw 25 photo template as a reference image. Pass `brand-assets/meme-references/realistic/uno-draw-25-template.jpg` as --reference.**

```nano-banana-template
Use the provided UNO Draw 25 meme photo template as the base image. Recreate the EXACT photographic composition from the reference, maintaining the person, their expression, the giant fan of UNO cards in one hand, and the blue "Draw 25" card being displayed on the side.

COMPOSITION (single scene, preserve template):
- Preserve the original scene: a person holding an exaggeratedly massive fan of UNO playing cards in one hand (dozens of cards spread out like a huge hand), and the blue "Draw 25" UNO card displayed prominently on the opposite side, face of person showing resigned/tired expression as if accepting the absurd situation
- Background: the original template background (a home interior or neutral setting), softly blurred, natural lighting, photorealistic
- On the blue "Draw 25" card, replace the original "+25" symbol with custom text "{CARD_TEXT}" in bold clean uppercase sans-serif (Inter Bold or Arial Black style), dark text over the white center circle of the card, clearly readable, maximum 8 words, correctly spelled
- The massive fan of UNO cards remains untouched — dozens of red/yellow/green/blue UNO cards spread in an oversized fan shape
- Do NOT alter the person's face, skin tone, hair, or clothing — preserve exactly as in reference

OPTIONAL:
- Top of frame (5-10%): short headline "{HEADLINE}" centered in white Impact-style bold font with thick black outline (4-6px), uppercase, max 6 words
- Bottom-right corner: small brand tag "{BRAND_NAME}" in clean bold sans-serif

STYLE:
- Photorealistic — preserve the original photo template's lighting, depth of field, and color grading
- The UNO cards are saturated and colorful (standard UNO red/yellow/green/blue)
- The custom text on the blue Draw 25 card is clean bold typography, flat colors, correctly spelled
- Output text in {LANGUAGE}
- Do NOT add logos, watermarks, footer bars, or call-to-action buttons beyond the small brand tag
- Do NOT add extra text beyond the card text and optional headline
- Do NOT alter the person's features or the card arrangement

LAYER PRIORITY (if model must crop, keep in this order):
1. Person holding the fan of cards (face + fan)
2. Blue Draw 25 card with custom text
3. Optional headline
4. Brand tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with a vertical crop of the same scene:
- Safe zones: avoid top 250px and bottom 250px
- Top area (5-12%): headline "{HEADLINE}" centered in Impact-style white with black outline
- Upper-middle (12-55%): blue Draw 25 card enlarged and centered, with custom text clearly readable
- Lower-middle (55-92%): person holding the fan of cards, fan tilted to fit vertical frame, expression resigned
- Bottom (92-96%): brand tag

Everything else (photorealistic style, UNO card colors, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"bold"` |
| `CARD_TEXT` | sim | — | `"TOMAR CREATINA AOS 60"` (≤ 8 palavras) |
| `HEADLINE` | não | — | `"PREFIRO TIRAR 25 CARTAS"` (≤ 6 palavras) |
| `TONE` | sim | `"playful-avoidance"` | `"playful-avoidance"` / `"bold-confront"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `REFERENCE_IMAGE` | sim | `"brand-assets/meme-references/realistic/uno-draw-25-template.jpg"` | path |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (confronto leve):**
```
A gente sabe.

Podia simplesmente começar a tomar creatina e sentir mais força, mais energia, mais massa muscular depois dos 55.

Mas a gente prefere juntar mais 25 queixas de cansaço, né? 🙃
```

**Primary Text — Variação B (direto / urgência suave):**
```
Você tem duas escolhas:
A) Tomar uma colher de creatina por dia.
B) Tirar mais 25 cartas de "ah, já era pra minha idade".

A maioria escolhe B. Até descobrir a Douravita.
```

**Primary Text — Variação C (humor + benefício):**
```
Científicamente comprovado: creatina depois dos 55 aumenta força, protege contra sarcopenia e melhora cognição.

Ainda assim, preferimos tirar mais 25 cartas.

A Douravita tá aqui quando você cansar.
```

**Título do anúncio (headline):**
- A: `Prefiro tirar 25 cartas`
- B: `Ou começa a creatina, ou tira 25`
- C: `Avoidance tem um custo`

## Variações A/B do Formato

1. **V1 — Draw 4 (instead of 25):** versão suavizada usando a carta Draw 4 em vez de Draw 25. Menos dramático, funciona para audiências frias onde o exagero do 25 soa manipulativo.
2. **V2 — Multiple Custom Cards:** em vez de uma carta azul, mostrar 2-3 cartas azuis alinhadas, cada uma com um texto diferente (cada ação evitada). Funciona quando o produto resolve múltiplas dores relacionadas.
3. **V3 — Dark Contrast:** fundo preto com iluminação dramática na carta e no leque. Remove o tom "casual meme" e dá sensação mais séria/impactante. Usar quando o tom precisa ser menos jocoso.

## Compliance (BR)

- **UNO / Mattel IP:** UNO é marca registrada da Mattel. O uso memático é tipicamente fair use, mas evitar usar em contextos onde a marca parece endossar o produto. NÃO alterar logotipo UNO da carta.
- **CDC / propaganda:** o "card text" não pode prometer cura/efeito específico. Frases aceitáveis: "TOMAR CREATINA AOS 60", "CUIDAR DO CORPO AOS 55". Inaceitáveis: "CURAR MINHA DOR".
- **Meta Ads:** humor auto-depreciativo é aceito, mas não pode ser sarcástico a ponto de parecer condescendente com grupos vulneráveis (idosos, doentes). Manter leve e universal.
- **ANVISA (suplementos Douravita):** "tomar creatina aos 60" é ok como posicionamento; "curar minha sarcopenia" não é aceitável.

## Export Specs

- Formato: PNG (preferido — preserva foto realística + cores saturadas das cartas UNO) ou JPG 92%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `M17-{produto-slug}-{variante}-{aspect}.png`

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

1. **Gerar do zero sem template:** o leque gigante é específico do template original e Gemini sem reference não acerta o exagero nem a composição. Sempre passar reference image.
2. **Texto da carta com mais de 8 palavras:** a área da carta é pequena e texto longo fica ilegível. Cortar para ação + complemento curto (verbo + objeto).
3. **Alterar o logo UNO da carta:** risco legal + quebra reconhecimento instantâneo. Preservar logotipo UNO intacto, alterar SOMENTE o "+25" central.
