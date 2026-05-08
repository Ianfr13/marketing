---
id: M22
template_version: 2.0
name: Loki Greatest Power (Realistic)
category: E-Commerce & DTC
subcategory: Meme — Photo Template
industry: multi
ad_type: meme-static
angles: [setup-reveal, curiosity, surpresa, autoridade]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 2
best_for: [brand-awareness, pattern-interrupt, meme-social, educacao-curta, curiosity-hook]
avoid_for: [premium-luxo, b2b-enterprise, compliance-rigida]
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
    - { id: taboola_feed_square,    reason: "Meme — humor pop não é native content" }
    - { id: taboola_midarticle,     reason: "Meme — native rejeita referência de filme" }
    - { id: fb_right_column,        reason: "Low-res quebra outline do texto Impact" }
    - { id: gdn_leaderboard,        reason: "728x90 — formato two-shot não lê em banner" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para 2 balões de fala" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: yt_masthead,            reason: "16:9 — meme é portrait/square-first" }
funnel_stage_primary: tofu
---

# Loki Greatest Power (Realistic)

Meme foto-realista baseado no template de "Loki Greatest Power" — duas pessoas conversando, uma revelando algo inesperado para a outra. Formato perfeito para setup + reveal: o rótulo na fala simula uma pergunta/afirmação padrão, e a "resposta" entrega um insight surpreendente sobre o produto.

## Psicologia

- **Curiosity gap visual:** o viewer entende que há uma revelação em jogo ANTES de ler — a postura dos dois personagens cria tensão narrativa em 1s.
- **Reveal autoral:** a "resposta" ancora uma afirmação forte no produto/benefício, usando o formato meme para validar uma promessa que em copy pura soaria exagerada.

## Visual DNA

**Paleta (do template original):**
- Fundo: tons escuros azulados/roxos de cenário Marvel (#1A2B3D a #2E1A47)
- Personagens: roupas do template original preservadas, pele em tom natural
- Texto panel label: branco puro (#FFFFFF) com outline preto (#000000) 6-8px

**Tipografia:**
- Labels em Impact bold caixa alta, outline preto grosso, tracking 0
- Fonte: Impact, Anton, Oswald Bold (fallback: sans-serif condensada black)

**Iluminação:** iluminação cinematográfica do template original — key light dramática lateral, rim light sutil atrás dos personagens. Não substituir por luz plana.

**Textura:** leve grão fotográfico (2-3% noise), preservação do look cinema/stream.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Template original preservado: dois personagens em perfil, olhando um para o outro
2. Personagem da esquerda = "quem pergunta" (audiência)
3. Personagem da direita = "quem revela" (marca/produto)
4. Label 1 (setup) posicionado sobre/próximo ao personagem da esquerda — max 8 palavras
5. Label 2 (reveal) posicionado sobre/próximo ao personagem da direita — max 8 palavras
6. Labels com outline preto garantido sobre qualquer parte do fundo cinematográfico
7. Zero footer, zero logo, zero CTA

**9:16 (vertical — ig_stories, fb_stories):**
- Two-shot horizontal recentralizado verticalmente com safe zones top/bottom 250px
- Personagens empilhados ou mantidos lado a lado dependendo do crop do template
- Labels ampliados ~30% para leitura vertical
- Se crop vertical isolar os dois em planos separados: label 1 na metade superior, label 2 na metade inferior

**16:9:** NÃO SUPORTADO. Meme é portrait/square-first; wide diluiria o two-shot.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Use the "Loki Greatest Power" meme photo template as the base image. Recreate the EXACT photographic composition, framing, lighting, and character positions from the template: two characters in a two-shot conversation, one asking and one about to reveal something unexpected. Match the cinematic color grade, dramatic side-lighting, and the facial expressions of the original scene.

Add two panel labels in white Impact-style ultra-bold uppercase typography with thick black outline (6-8px), standard meme caption style:

Label on the left character (the one asking): "{LABEL_SETUP}" — positioned at the top or near the left character, max 8 words. This is the expected setup / common belief / common question.
Label on the right character (the one revealing): "{LABEL_REVEAL}" — positioned at the bottom or near the right character, max 8 words. This is the unexpected reveal about {PRODUCT_NAME} — the surprising benefit / truth / insight.

STYLE:
- Photorealistic, match the cinematic aesthetic of the reference meme exactly
- Preserve original character positions, lighting, and expressions
- Correct spelling mandatory on all labels
- Output text in {LANGUAGE}
- Labels are flat white with solid black outline — no shadow, no gradient
- Do NOT add logos, watermarks, footers, CTAs, or extra characters
- Aspect ratio: {ASPECT_RATIO}

LAYER PRIORITY (if model must crop, keep in this order):
1. Both character faces (two-shot integrity)
2. Setup label (left)
3. Reveal label (right/bottom)
4. Background cinematic atmosphere
```

### Override 9:16 (Stories)

```
Recompose the two-shot vertically while preserving cinematic feel:
- Safe zones: avoid top 250px and bottom 250px
- Left character occupies upper-middle (20-45%) with the setup label above/near them
- Right character occupies lower-middle (55-80%) with the reveal label below/near them
- Preserve the two-shot eye-line so viewer still reads it as a dialogue
- Labels scaled ~30% larger than base
- Keep cinematic background continuous across vertical frame

Everything else (palette, lighting, typography, meme aesthetic) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"bold"` | `"bold"` / `"authoritative"` / `"playful"` |
| `LABEL_SETUP` | sim | — | `"QUAL SUPLEMENTO MAIS ESTUDADO?"` (max 8 palavras) |
| `LABEL_REVEAL` | sim | — | `"CREATINA. POR UMA GRANDE MARGEM."` (max 8 palavras) |
| `TONE` | sim | `"authoritative"` | `"authoritative"` / `"playful"` / `"sarcastic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `TEMPLATE_REFERENCE_PATH` | sim | — | `"brand-assets/meme-references/realistic/loki-greatest-power-template.jpg"` |
| `REVEAL_ANGLE` | não | `"benefit-truth"` | `"benefit-truth"` / `"myth-bust"` / `"price-reveal"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoridade científica):**
```
Adivinha qual suplemento tem mais estudos científicos do que qualquer outro no mundo.

Não é whey. Não é colágeno. Não é ômega-3.

É creatina. Mais de 700 papers publicados, 30+ anos de pesquisa, zero efeito colateral documentado em doses corretas.

Creatina Douravita 300g — pureza testada em laboratório.
```

**Primary Text — Variação B (quebra de mito):**
```
Todo mundo acha que creatina é "coisa de marombeiro".

Mas ela foi DESENVOLVIDA para idosos — cérebro, memória, força muscular. Só depois virou moda na academia.

Se você tem mais de 50, creatina deveria estar no seu armário hoje.
```

**Primary Text — Variação C (direto ao ponto):**
```
Pergunta séria: qual suplemento mais estudado do planeta?

Resposta: creatina. Sem segundo lugar próximo.

Douravita 300g, pureza laboratorial, R$ 89.
```

**Título do anúncio (headline):**
- A: `O suplemento mais estudado do mundo`
- B: `Não é whey. É creatina.`
- C: `700+ estudos. R$ 89.`

## Variações A/B do Formato

1. **V1 — Fundo desfocado clean:** preserva os dois personagens em foco, desfoca fundo cinematográfico ainda mais (bokeh intenso). Isola o diálogo, aumenta contraste dos labels. Usar quando `TONE: authoritative`.
2. **V2 — Close-up no reveal:** crop apertado no personagem da direita apenas, label de reveal dominando. Formato mais direto para re-segmentação em Stories.
3. **V3 — Paleta quente:** substitui grade fria azul/roxo por grade quente dourada/âmbar. Dá sensação de conversa confidencial/reveladora. Bom para `REVEAL_ANGLE: myth-bust`.

## Compliance (BR)

- **Meta Ads — Memes:** OK desde que o LABEL_REVEAL não contenha alegação médica não comprovada. "Mais estudado do mundo" = afirmação verificável (ok). "Cura Alzheimer" = reprovado.
- **CDC Art. 37:** afirmações comparativas ("mais estudado que X") devem ser verdadeiras e demonstráveis. Manter provas em landing page.
- **ANVISA:** suplementos não podem reivindicar tratamento/cura. Usar ângulos de estilo de vida, desempenho, mecanismo (ATP, função cerebral) — sem nome de doença.
- **Direito autoral:** template meme viral consolidado para adaptação. Não reutilizar imagens licenciadas da Marvel/Disney — usar a foto do template genérica padrão meme.

## Export Specs

- Formato: PNG (preferido) ou JPG 92% (arquivo <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `M22-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Logo da marca (meme puro dispensa; só se política interna exigir)
- URL / short link
- Selos regulatórios (ANVISA, INMETRO)
- Hashtags dentro da imagem
- CTA button sobreposto

## Erros Comuns

1. **Labels invertidos (setup no reveal):** o personagem da direita deve receber a revelação. Se o reveal for no personagem errado, o meme não funciona.
2. **Reveal muito genérico:** "O MELHOR SUPLEMENTO" é ruim. Dê um dado concreto e surpreendente ("700+ ESTUDOS", "DESENHADA PARA IDOSOS").
3. **Quebra do look cinema:** se o modelo gerar fundo chapado ou iluminação plana, o template perde a dramaticidade. Reforçar `TEMPLATE_REFERENCE_PATH` e descrição cinematográfica.
