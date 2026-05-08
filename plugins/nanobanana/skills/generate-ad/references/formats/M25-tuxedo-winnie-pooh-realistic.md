---
id: M25
template_version: 2.0
name: Tuxedo Winnie Pooh (Realistic)
category: E-Commerce & DTC
subcategory: Meme — Photo Template
industry: multi
ad_type: meme-static
angles: [comparison, reframe, upgrade, fancy-vs-real]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 2
best_for: [brand-awareness, reframe-product, meme-social, pattern-interrupt, educational-hook]
avoid_for: [premium-luxo, b2b-enterprise, tom-austero]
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
    - { id: taboola_feed_square,    reason: "Native — rejeita referência de cartoon" }
    - { id: taboola_midarticle,     reason: "Native — contexto pop inadequado" }
    - { id: fb_right_column,        reason: "Low-res quebra outline do texto" }
    - { id: gdn_leaderboard,        reason: "728x90 — two-panel não lê em banner" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para dois Poohs" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: yt_masthead,            reason: "16:9 — meme é portrait/square-first" }
funnel_stage_primary: tofu
---

# Tuxedo Winnie Pooh (Realistic)

Meme foto-realista (ou renderização do template original, que é cartoon mesmo) baseado no "Tuxedo Winnie Pooh" — duas versões do Pooh, uma casual e outra de smoking elegante, cada uma com um rótulo descrevendo a mesma coisa de formas diferentes: uma versão "simples/direta" e outra "sofisticada/premium". Use para reframe de produto — mostrar como a mesma coisa muda de percepção conforme a apresentação.

## Psicologia

- **Comparação framing:** o cérebro compara 2 rótulos descrevendo a mesma coisa; percebe diferença de percepção gerada só pelo framing.
- **Reframe + humor:** usar o Pooh elegante para descrever um benefício técnico/premium e o Pooh casual para dizer o mesmo de forma simples/divertida faz o produto parecer mais acessível e inteligente ao mesmo tempo.

## Visual DNA

**Paleta (do template):**
- Pooh casual (painel top): amarelo icônico (#F7D500 a #FFD700), fundo vermelho-laranja suave (#E63946 desaturado)
- Pooh tuxedo (painel bottom): smoking preto (#0A0A0A), camisa branca (#FFFFFF), gravata borboleta preta, fundo mais escuro/gradiente sofisticado
- Texto label: branco puro (#FFFFFF) com outline preto (#000000) 6-8px; em painel claro (top) pode usar preto com outline branco opcionalmente

**Tipografia:**
- Impact bold caixa alta, outline preto grosso, tracking 0
- Fonte: Impact, Anton, Oswald Bold

**Iluminação:** preserva a renderização original — o painel top é cartoon amarelo flat com luz cena diurna, o painel bottom é mais sofisticado com highlight sutil no smoking.

**Textura:** sem grão — manter renderização limpa cartoon. Divisão clara entre os dois painéis (linha horizontal fina ou empilhamento direto).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Frame dividido em 2 painéis horizontais empilhados (top/bottom) ou lado a lado (left/right)
2. Painel TOP/LEFT: Pooh casual + LABEL_CASUAL à direita dele (descrição simples/direta)
3. Painel BOTTOM/RIGHT: Pooh tuxedo + LABEL_FANCY à direita dele (mesma coisa, descrição premium/técnica)
4. Ambos os labels max 8 palavras, preferir 4-6
5. O PRODUTO é a "mesma coisa" descrita dos dois jeitos — tipicamente benefício ou ingrediente
6. Zero footer, zero logo, zero CTA

**9:16 (vertical — ig_stories, fb_stories):**
- Painéis empilhados verticalmente: Pooh casual no topo, Pooh tuxedo embaixo
- Safe zones top/bottom 250px
- Cada painel ocupa ~35% do frame vertical
- Labels ampliados ~30% para leitura vertical
- Divisor horizontal fino entre os dois no meio

**16:9:** NÃO SUPORTADO. Formato two-panel perde hierarquia em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Use the "Tuxedo Winnie Pooh" meme photo template as the base image. Recreate the EXACT composition and rendering style from the template: a two-panel meme with two versions of Winnie the Pooh. Match the template exactly as it exists (it is a rendered cartoon meme — "realistic" here means "match the template as-is").

Top panel: Winnie the Pooh in his classic casual cartoon appearance (golden-yellow bear, red shirt or no shirt per template), with a neutral/content expression. On the right side of this panel, a label in white Impact-style ultra-bold uppercase text with thick black outline (6-8px): "{LABEL_CASUAL}" — max 8 words. Describes the concept in plain/casual/direct language.

Bottom panel: The same Winnie the Pooh wearing a black tuxedo with white shirt and black bowtie, with a refined/sophisticated expression (eyes slightly closed, monocle optional per template), against a more elegant dark background. On the right side of this panel, a label in white Impact-style ultra-bold uppercase text with thick black outline (6-8px): "{LABEL_FANCY}" — max 8 words. Describes THE SAME CONCEPT in refined/technical/premium language.

Both panels must be clearly separated (thin divider or natural panel break). Both describe the SAME underlying thing (a benefit, an ingredient, a product feature of {PRODUCT_NAME}) — only the phrasing changes.

STYLE:
- Match the reference template rendering style exactly
- Preserve Pooh's proportions, colors, and the tuxedo detail
- Correct spelling mandatory on all labels
- Output text in {LANGUAGE}
- Labels are flat white with solid black outline — no shadow, no gradient
- Do NOT add logos, watermarks, footers, CTAs, or extra characters
- Aspect ratio: {ASPECT_RATIO}

LAYER PRIORITY (if model must crop, keep in this order):
1. Pooh casual face (top panel)
2. Pooh tuxedo face (bottom panel)
3. LABEL_CASUAL
4. LABEL_FANCY
5. Panel backgrounds
```

### Override 9:16 (Stories)

```
Recompose vertically while preserving the two-panel structure:
- Safe zones: avoid top 250px and bottom 250px
- Top panel occupies 15-50% of vertical frame — Pooh casual on left, label on right
- Bottom panel occupies 55-90% of vertical frame — Pooh tuxedo on left, label on right
- Thin horizontal divider at ~52%
- Labels scaled ~30% larger than base
- Each Pooh centered within their own panel

Everything else (palette, typography, rendering style) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"educational"` / `"sophisticated"` |
| `LABEL_CASUAL` | sim | — | `"CREATINA PRA TER MAIS ENERGIA"` (max 8 palavras) |
| `LABEL_FANCY` | sim | — | `"REPOSIÇÃO DE ATP MITOCONDRIAL"` (max 8 palavras) |
| `SAME_CONCEPT` | sim | — | `"creatina aumenta energia via ATP"` |
| `TONE` | sim | `"playful"` | `"playful"` / `"educational"` / `"witty"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `TEMPLATE_REFERENCE_PATH` | sim | — | `"brand-assets/meme-references/realistic/tuxedo-winnie-pooh-template.jpg"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (educativo descontraído):**
```
"Creatina é pra não cansar tanto."
— você, no dia a dia.

"Creatina otimiza a ressíntese de ATP mitocondrial, melhorando bioenergética celular."
— você, falando com seu nutricionista.

Mesma coisa. Douravita 300g, R$ 89.
```

**Primary Text — Variação B (demistificação):**
```
Suplemento parece complicado até você traduzir:

"Creatina monohidratada 3g/dia" = pote de R$ 89 que dura 90 dias.
"Pureza de grau farmacêutico" = não é amido com corante.

Sem truque. Só creatina pura.
```

**Primary Text — Variação C (humor direto):**
```
Posso dizer do jeito fácil:
"Dá energia."

Ou do jeito chique:
"Modula homeostase de fosfocreatina para suportar demanda metabólica."

Os dois estão certos. Douravita 300g.
```

**Título do anúncio (headline):**
- A: `Tradução: creatina em bom português`
- B: `O que suplemento quer dizer de verdade`
- C: `Chique ou direto — R$ 89`

## Variações A/B do Formato

1. **V1 — Três painéis (evolução):** adiciona um painel extra "mais fancy ainda" (Pooh com smoking e bengala), escalando o absurdo da linguagem técnica. Bom para educational com humor.
2. **V2 — Inversão (Tuxedo em cima):** Pooh tuxedo no painel top e casual no bottom. Quebra expectativa; bom quando `TONE: witty`.
3. **V3 — Fundo escuro para ambos:** unifica a paleta com fundo preto, só muda o traje. Estética mais moderna/editorial.

## Compliance (BR)

- **Meta Ads:** aprovação estável. Evite usar LABEL_FANCY para mascarar alegação médica ("OTIMIZA TRATAMENTO DE DIABETES" = reprovado).
- **CDC Art. 37:** ambos os labels descrevem a MESMA verdade, só muda o tom. Se um deles exagerar o benefício, é propaganda enganosa — manter ambos factuais.
- **ANVISA:** para suplementos, LABEL_FANCY deve ficar em linguagem mecanística (ATP, bioenergética, mitocondria) não em linguagem de tratamento de doença.
- **Direito autoral:** Winnie the Pooh caiu em domínio público (EUA, 2022) em sua versão original de 1926. Template meme específico do "Tuxedo Pooh" é uso livre consolidado. Para uso comercial de alta tiragem, considerar criar versão autoral do formato (alternativa: bear genérico).

## Export Specs

- Formato: PNG (preferido) ou JPG 92% (arquivo <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `M25-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Logo da marca (meme dispensa)
- URL / short link
- Selos regulatórios
- Hashtags dentro da imagem
- CTA button sobreposto

## Erros Comuns

1. **Labels descrevem coisas DIFERENTES:** o truque do meme é MESMA coisa com framings diferentes. Se os labels descrevem conceitos distintos, o meme quebra.
2. **Pooh sem tuxedo no painel bottom:** se o modelo não renderizar o smoking corretamente, a comparação visual some. Reforçar "black tuxedo with bow tie".
3. **LABEL_FANCY pseudo-científico absurdo:** exagerar o jargão técnico a ponto de soar inventado queima credibilidade. Manter terminologia real mas mais sofisticada.
