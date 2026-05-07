---
id: M28
template_version: 2.0
name: Spongebob Ol' Reliable (Realistic)
category: E-Commerce & DTC
subcategory: Meme — Photo Template
industry: multi
ad_type: meme-static
angles: [default-behavior, brand-loyalty, staple-product, comfort-choice]
funnel_stages: [tofu, mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: false
generation_steps: 2
best_for: [retencao, retargeting, brand-loyalty, social-proof, core-product-reminder]
avoid_for: [premium-luxo, lancamento-novo, b2b-enterprise]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: horizontal }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,        name: "Instagram Feed",     aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,     name: "Instagram Stories",  aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_feed,        name: "Facebook Feed",      aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,     name: "Facebook Stories",   aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,     name: "Instagram Explore",  aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_marketplace, name: "Facebook Marketplace", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Meme — violam diretrizes editoriais native" }
    - { id: taboola_feed_square,    reason: "Native — referência cartoon inadequada" }
    - { id: taboola_midarticle,     reason: "Native — contexto meme quebra editorial" }
    - { id: fb_right_column,        reason: "Low-res quebra outline do texto" }
    - { id: gdn_leaderboard,        reason: "728x90 — personagem + objeto não cabe em banner" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para composição" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: yt_masthead,            reason: "16:9 — meme é portrait/square-first" }
---

# Spongebob Ol' Reliable (Realistic)

Meme foto-realista (ou renderização coerente com o template original) baseado no "Ol' Reliable" — Spongebob olhando com carinho/confiança para um objeto padrão que sempre usa. Use para reforçar loyalty, destacar o "produto padrão" que o cliente volta a comprar, retenção e social proof de "o que funciona para mim".

## Psicologia

- **Conforto + loyalty:** o viewer associa o sentimento de "meu padrão confiável" ao produto. Cria um slot emocional no topo da categoria.
- **Simplicidade defensiva:** contra infinitas opções novas/barulhentas, o meme reforça "por que trocar o que já funciona?". Excelente para retenção e BOFU de audiência recorrente.

## Visual DNA

**Paleta (do template):**
- Amarelo Spongebob saturado (#F7D500 a #FFE500)
- Fundo subaquático: azul-ciano (#3AA7D6 a #5FB4E0)
- Objeto "ol' reliable" no original é uma rede de pegar medusa — aqui é substituído pelo produto/ícone representando o item padrão
- Texto label: branco puro (#FFFFFF) com outline preto (#000000) 6-8px

**Tipografia:**
- Impact bold caixa alta, outline preto grosso, tracking 0
- Fonte: Impact, Anton, Oswald Bold

**Iluminação:** preserva luz difusa subaquática do cartoon, leve rim light amarelado no personagem. Objeto destacado com brilho sutil (indicando "especial").

**Textura:** renderização cartoon limpa, sem grão.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Template preservado: Spongebob ao centro-esquerda segurando o objeto com carinho, olhando para ele
2. Substituir a "jellyfish net" original pelo PRODUCT_ICON — o produto em versão estilizada cartoon (ou pote do produto em close-up)
3. Label único: "Ol' Reliable" (ou tradução: "MEU CONFIÁVEL DE SEMPRE") em Impact na parte superior — max 6 palavras
4. Opcional: pequeno label descritivo abaixo do objeto identificando o produto — max 4 palavras
5. Expressão de Spongebob satisfeita/afeiçoada mantida
6. Zero footer, zero logo sobreposto, zero CTA

**9:16 (vertical — ig_stories, fb_stories):**
- Safe zones top/bottom 250px
- Label TOP na região 12-20%
- Spongebob corpo inteiro + objeto ocupam 25-80% vertical
- Label opcional de produto na região 82-88%
- Elementos ampliados ~30% para leitura vertical

**16:9:** NÃO SUPORTADO. Personagem vertical com objeto em close perde em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Use the "Spongebob Ol' Reliable" meme photo template as the base image. Recreate the EXACT composition and rendering style from the template: Spongebob Squarepants holding an object lovingly, looking at it with a content, affectionate expression. Match the underwater cartoon aesthetic — saturated yellow character, blue-cyan ambient lighting, soft rim light. Keep the template's rendering style ("realistic" here means "match the template as-is" — the template is cartoon).

Substitute the original jellyfish-catching net with {PRODUCT_ICON} — a stylized cartoon version of {PRODUCT_NAME} (such as a jar, tube, or packaging of the product), rendered in a style consistent with the Spongebob cartoon aesthetic, held the same way Spongebob holds his ol' reliable.

Add one primary label in white Impact-style ultra-bold uppercase typography with thick black outline (6-8px), positioned at the top of the frame: "{LABEL_MAIN}" — max 6 words. This is the "ol' reliable" declaration — e.g., "OL' RELIABLE" or the localized equivalent like "MEU CONFIÁVEL DE SEMPRE".

Optional small secondary label below the held object (same Impact style, slightly smaller): "{PRODUCT_TAG}" — max 4 words. Optional. Identifies the product briefly.

STYLE:
- Match the reference meme rendering style exactly
- Preserve Spongebob's pose, affectionate expression, and the composition
- Correct spelling mandatory on all labels
- Output text in {LANGUAGE}
- Labels are flat white with solid black outline — no shadow, no gradient
- Do NOT add logos, watermarks, footers, CTAs, or extra characters beyond the specified labels
- Aspect ratio: {ASPECT_RATIO}

LAYER PRIORITY (if model must crop, keep in this order):
1. Spongebob's face and affectionate expression
2. Product held in his hands
3. LABEL_MAIN (top)
4. PRODUCT_TAG (bottom, optional)
5. Underwater background
```

### Override 9:16 (Stories)

```
Recompose vertically while preserving character + object composition:
- Safe zones: avoid top 250px and bottom 250px
- Spongebob full-body centered vertically (25-80%)
- Product held in front of character at chest-mid height
- LABEL_MAIN in safe-zone-adjacent area (12-20%)
- PRODUCT_TAG in safe-zone-adjacent area (82-88%), optional
- Labels scaled ~30% larger than base

Everything else (palette, rendering style, meme aesthetic) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"warm"` / `"nostalgic"` |
| `PRODUCT_ICON` | sim | — | `"a black plastic jar with gold label reading DOURAVITA, rendered cartoon-style"` |
| `LABEL_MAIN` | sim | `"OL' RELIABLE"` | `"MEU CONFIÁVEL DE SEMPRE"` / `"O QUE NÃO FALHA"` (max 6 palavras) |
| `PRODUCT_TAG` | não | — | `"CREATINA"` / `"300g · 90 DIAS"` (max 4 palavras) |
| `TONE` | sim | `"warm"` | `"warm"` / `"playful"` / `"nostalgic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `TEMPLATE_REFERENCE_PATH` | sim | — | `"brand-assets/meme-references/realistic/spongebob-ol-reliable-template.jpg"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (retenção + social proof):**
```
3º pote. Ainda o mesmo. Não troco.

Douravita é a única creatina que passa no meu teste:
→ Creapure® alemã (99.9% pura)
→ Sem sabor, não modifica shake
→ 300g rendem 90 dias sem falha

Pote de R$ 89 que nunca me decepcionou.
```

**Primary Text — Variação B (loyalty emocional):**
```
Meu pote confiável de sempre.

Testei 5 marcas antes — nenhuma ficou. Douravita ficou há 14 meses.

Não é sobre o pote, é sobre confiar que abre e está certo.
```

**Primary Text — Variação C (direto, comunidade):**
```
Recompra #4. Mesma creatina há 1 ano.

Douravita Creapure® — 300g por R$ 89. Não preciso mais procurar.

Quem tem o mesmo "ol' reliable" comenta aí 👇
```

**Título do anúncio (headline):**
- A: `Meu pote confiável há 1 ano`
- B: `O que não falha: Creapure® 99.9%`
- C: `3ª recompra. Mesma creatina.`

## Variações A/B do Formato

1. **V1 — Brilho dramático no produto:** adiciona raio de luz angelical descendo sobre o objeto (#FFE500 glow). Exagera a reverência ao produto. Usar quando `TONE: nostalgic`.
2. **V2 — Spongebob com UGC real behind:** mantém o personagem central mas coloca ao fundo colagem desfocada de testemunhos/prints de clientes. Social proof embutido.
3. **V3 — Paleta sépia/desaturada:** transforma a cena em look nostálgico vintage. Bom para segmentação 45+ que responde a estética retrô.

## Compliance (BR)

- **Meta Ads:** meme popular, aprovação estável. Labels são afetivos, sem alegação de cura.
- **CDC Art. 37:** afirmação "confiável" é subjetiva (ok); evite números não verificados ("100% EFICAZ").
- **ANVISA:** suplementos podem ser "confiáveis" (categoria sensorial); não podem ser "curativos" (categoria terapêutica).
- **Direito autoral:** Spongebob é IP Nickelodeon. Uso meme consolidado em campanhas virais / orgânico. Para mídia paga de alta tiragem considere alternativa autoral (personagem genérico segurando produto com expressão carinhosa).

## Export Specs

- Formato: PNG (preferido) ou JPG 92% (arquivo <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `M28-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Logo da marca (opcional — o pote já carrega brand)
- URL / short link
- Selos regulatórios (ANVISA, Creapure®)
- Hashtags dentro da imagem
- CTA button sobreposto

## Erros Comuns

1. **Objeto substitutivo fora do estilo cartoon:** se o modelo renderizar foto real do pote dentro da cena cartoon, o meme fica fragmentado. Pedir explicitamente "cartoon-style render of the product".
2. **Expressão de Spongebob errada:** precisa ser afetuosa/carinhosa. Se gerar neutra ou confusa, recomprar o emocional. Reforçar "content, affectionate expression".
3. **LABEL_MAIN muito longo:** "MEU PRODUTO CONFIÁVEL DE TODO DIA HÁ 14 MESES" não cabe. Manter ≤6 palavras.
