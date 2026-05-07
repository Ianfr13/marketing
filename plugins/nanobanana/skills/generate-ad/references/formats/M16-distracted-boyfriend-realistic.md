---
id: M16
template_version: 2.0
name: Distracted Boyfriend (Realistic)
category: Memes & Social
subcategory: Realistic Meme
industry: multi
ad_type: meme-static
angles: [fomo, attention-shift, switch-preference, new-temptation]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: true
generation_steps: 2
best_for: [switching-narrative, competitor-takeaway, temptation-framing, upgrade-drama]
avoid_for: [enterprise-formal, luxury-silent, gender-sensitive-contexts]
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
    - { id: taboola_feed_square,    reason: "Native — formato reconhecível como comercial" }
    - { id: taboola_midarticle,     reason: "Native — meme não mimetiza editorial" }
    - { id: fb_right_column,        reason: "Low-res — 3 personagens + labels ilegíveis em 254x133" }
    - { id: gdn_leaderboard,        reason: "728x90 — cena ilegível" }
    - { id: gdn_mobile_banner,      reason: "320x50 — ilegível" }
    - { id: gdn_large_mobile,       reason: "320x100 — ilegível" }
    - { id: yt_masthead,            reason: "16:9 — cena meme achatada horizontalmente" }
---

# Distracted Boyfriend (Realistic)

Versão fotorrealista do meme "Distracted Boyfriend" — três pessoas na rua: o namorado virando a cabeça para olhar uma mulher passando enquanto sua namorada observa chocada. Cada personagem recebe um label. Usar quando a narrativa é **atenção/preferência mudando de uma opção antiga para uma nova** (seu produto é tipicamente a mulher passando que chama a atenção). Alto drama visual, alta viralidade.

## Psicologia

- **Narrativa de desvio de atenção:** o viewer entende em 0.3s que algo novo está chamando a atenção do protagonista — metaforiza perfeitamente FOMO e preferência emergente.
- **Humor auto-depreciativo:** o viewer se identifica com o "namorado" admitindo "eu estava com o outro, mas agora..." — reduz resistência à mudança.

## Visual DNA

**Paleta (uso exato):**
- Fundo: foto real da rua/calçada com tons azuis e cinza neutros do template original
- Texto labels: branco puro (#FFFFFF), Impact font com outline preto grosso (4-6px)
- Setas de label (se usar): vermelhas (#E63946) ou brancas com outline
- Brand tag: discreto no canto inferior

**Tipografia:**
- Labels: Impact bold caixa alta (ou Anton Bold), branco com outline preto 4-6px
- Posicionamento: label acima ou abaixo de cada personagem com seta/indicador conectando
- Max 8 palavras por label (total 3 labels = max 24 palavras no ad)

**Iluminação:** preservar a iluminação original fotográfica do template (luz natural urbana, soft key). Não alterar tons de pele ou roupas dos personagens.

**Fundo:** preservar o fundo original do template (rua, prédios, carros desfocados). Não substituir por cor chapada.

**Saturação:** neutra/natural — o drama vem dos labels, não do tratamento de cor. A foto original do template é naturalmente saturada.

## Layout por Aspect Ratio

**1:1 / 4:5 (cena única — preserva o template original):**
1. Fundo: cena fotográfica original do meme — rua urbana, três pessoas caminhando/paradas
2. Da esquerda para direita: namorado (virando cabeça), namorada chocada (centro), nova mulher passando (direita — representa seu produto/nova opção)
3. Label acima/abaixo do namorado: "{BOYFRIEND_LABEL}" — representa a audiência/usuário que está mudando
4. Label acima/abaixo da namorada: "{OLD_GIRLFRIEND_LABEL}" — representa a opção antiga (produto/hábito que vai ser abandonado)
5. Label acima/abaixo da nova mulher: "{NEW_WOMAN_LABEL}" — representa seu produto/nova opção que está capturando atenção
6. Setas ou linhas conectando cada label ao seu personagem (branco com outline preto ou vermelho saturado)
7. Opcional top: headline curta "{HEADLINE}" em Impact branco outline

**9:16 (vertical — crop do template):**
- Crop do template para formato vertical pode cortar laterais — priorizar ter os 3 personagens visíveis
- Labels maiores empilhados verticalmente à direita/esquerda se o crop for apertado
- Safe zones: top 250px / bottom 250px

**16:9:** NÃO SUPORTADO. Embora a foto original seja horizontal-like, meme funciona melhor em quadrado/vertical nos feeds. Redirecionar para formato horizontal de "antes/depois" (F125).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

**IMPORTANT: This format requires the Distracted Boyfriend photo template as a reference image. Pass `brand-assets/meme-references/realistic/distracted-boyfriend-template.jpg` as --reference.**

```nano-banana-template
Use the provided Distracted Boyfriend meme photo template as the base image. Recreate the EXACT photographic composition from the reference, maintaining all three characters' positions, expressions, clothing, the urban street background, and the lighting.

COMPOSITION (single scene, preserve template):
- Preserve the original three-character street scene exactly as in the reference: young man in a red plaid shirt turning his head backward to look at a passing woman, his girlfriend in the center wearing a navy top looking at him with a shocked/disapproving expression, and a woman in a white top walking past on the right side
- Background: the original urban street, sidewalk, blurred buildings and vehicles — keep photorealistic and natural color grading
- Add three labels in bold white Impact-style font with thick black outline (4-6px), uppercase, correctly spelled:
  * Above or below the young man (left side): "{BOYFRIEND_LABEL}" — represents the audience/user making the switch, max 8 words
  * Above or below the girlfriend in the center: "{OLD_GIRLFRIEND_LABEL}" — represents the old option/habit being abandoned, max 8 words
  * Above or below the passing woman (right side): "{NEW_WOMAN_LABEL}" — represents the product/brand capturing attention, max 8 words
- Thin white connecting lines or small arrow pointers (optional) linking each label to its character, all white with black outline or bright red #E63946

OPTIONAL:
- Top of frame (5-10%): short headline "{HEADLINE}" centered in white Impact-style font with thick black outline, max 6 words
- Bottom-right corner: small brand tag "{BRAND_NAME}" in clean bold sans-serif, subtle

STYLE:
- Photorealistic — preserve the original photo template's lighting, depth of field, and color grading
- Do NOT redraw the characters — recreate the scene photorealistically as in the reference
- All labels are flat bold Impact typography, white fill with thick black outline — standard meme text
- Output text in {LANGUAGE}
- Do NOT add logos, watermarks, footer bars, or call-to-action buttons beyond the small brand tag
- Do NOT add extra characters, extra objects, or additional text beyond the specified labels and optional headline
- Do NOT alter characters' faces, skin tones, or outfits

LAYER PRIORITY (if model must crop, keep in this order):
1. All three characters fully visible
2. Three labels and their connectors
3. Urban background context
4. Optional headline
5. Brand tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with a vertical crop of the same scene:
- Safe zones: avoid top 250px and bottom 250px
- Preserve all three characters by cropping the background tightly and arranging the characters to fit vertical frame (if the original horizontal scene doesn't fit, maintain the three-character arrangement with the boyfriend on the left, girlfriend in the center, and new woman on the right, but with tighter vertical framing)
- Stack the three labels more compactly, either to the far right of the frame (vertical list, each label connected to its character with a thin line) or above/below each character in smaller size
- Headline "{HEADLINE}" at top (5-10%), brand tag at bottom (92-96%)

Everything else (photorealistic style, Impact typography, color grading) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"bold"` |
| `BOYFRIEND_LABEL` | sim | — | `"EU AOS 55 ANOS"` (≤ 8 palavras) |
| `OLD_GIRLFRIEND_LABEL` | sim | — | `"MULTIVITAMÍNICO DA FARMÁCIA"` (≤ 8 palavras) |
| `NEW_WOMAN_LABEL` | sim | — | `"CREATINA DOURAVITA CREAPURE®"` (≤ 8 palavras) |
| `HEADLINE` | não | — | `"A DESCOBERTA QUE MUDA TUDO"` (≤ 6 palavras) |
| `TONE` | sim | `"playful-switch"` | `"playful-switch"` / `"bold-fomo"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `REFERENCE_IMAGE` | sim | `"brand-assets/meme-references/realistic/distracted-boyfriend-template.jpg"` | path |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (FOMO framing):**
```
Você: tomando multivitamínico genérico há 10 anos porque "é o que tinha na farmácia".

A Creatina Douravita passando com certificação Creapure®, formulada para 55+ e já aprovada por 12 mil clientes:

*pescoço virando involuntariamente*
```

**Primary Text — Variação B (direto / descoberta):**
```
Algumas descobertas mudam a rotina inteira.

Quem chegou aos 55 tomando sempre o mesmo suplemento, e descobre que existe creatina formulada especificamente para longevidade, entende do que a gente tá falando.

A atenção muda. E não volta mais.
```

**Primary Text — Variação C (humor + convite):**
```
A cena é clássica: você com o hábito antigo, e a nova descoberta passando do lado.

Creatina Douravita: matéria-prima alemã Creapure®, formulada para 55+, 4.9★ em 12 mil avaliações.

Dá uma olhada. Ou desvia o olhar (sem julgamento).
```

**Título do anúncio (headline):**
- A: `A descoberta que muda tudo`
- B: `Seu suplemento ainda serve?`
- C: `Quando a atenção vira, não volta`

## Variações A/B do Formato

1. **V1 — Gender-Swap:** usar template alternativo onde os gêneros são invertidos (mulher virando a cabeça para ver homem/nova opção passando). Reduz risco de leitura machista e amplia audiência. Usar para marcas com audiência majoritariamente feminina.
2. **V2 — No Headline:** remover headline superior e deixar apenas os 3 labels falarem. Visual mais limpo, alta conversão em audiências que já conhecem o meme. Funciona em retargeting quente.
3. **V3 — Product Integration:** substituir a "nova mulher passando" por uma foto photoshopada do produto em tamanho realista caminhando na rua. Versão mais literal e clara, menos ambígua — melhor para audiências frias que não pegam metáfora rápido.

## Compliance (BR)

- **Gênero e representação:** o meme original tem leitura machista embutida (homem se distraindo com mulher). Evitar contextos que reforcem objetificação — usar apenas quando o "novo" claramente não é uma pessoa (é produto/marca). Em audiências sensíveis, preferir V1 (gender-swap) ou V3 (product integration).
- **CDC / propaganda:** o label "old girlfriend" nunca deve nomear marca concorrente — usar categoria genérica ("multivitamínico genérico", "suplemento de farmácia").
- **Meta Ads:** formato aceito amplamente, mas labels não podem fazer alegações médicas. Manter comparação em atributos (certificação, formulação), não em resultados corporais.
- **ANVISA (suplementos Douravita):** nomear Creapure® é ok. "Creatina para 55+" é aceitável como posicionamento, não como indicação terapêutica.

## Export Specs

- Formato: PNG (preferido — preserva foto realística + Impact text) ou JPG 92%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `M16-{produto-slug}-{variante}-{aspect}.png`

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

1. **Gerar do zero sem template:** resultado quase sempre falha em reconhecimento das poses específicas. SEMPRE passar template real como reference.
2. **Labels com +8 palavras:** mata o ritmo meme. Cortar para categoria + qualificador curto.
3. **Trocar o fundo por cor chapada:** quebra o reconhecimento fotográfico do meme. Preservar rua/calçada original sempre.
