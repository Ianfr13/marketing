---
id: M15
template_version: 2.0
name: Drake Hotline Bling (Realistic)
category: Memes & Social
subcategory: Realistic Meme
industry: multi
ad_type: meme-static
angles: [comparison, old-vs-new, rejection-approval, decision]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: true
generation_steps: 2
best_for: [product-comparison, switching-cost-reduction, category-upgrade, reject-inferior-option]
avoid_for: [enterprise-formal, luxury-premium-silent, cold-audience-unaware]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: two-panel-horizontal, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: two-panel-horizontal }
  "9:16": { pixels: "1080x1920", layout: two-panel-stacked }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,    name: "Instagram Feed",    aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories, name: "Instagram Stories", aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_feed,    name: "Facebook Feed",     aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories, name: "Facebook Stories",  aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — meme viola diretrizes editoriais" }
    - { id: taboola_feed_square,    reason: "Native — Drake reconhecível como comercial" }
    - { id: taboola_midarticle,     reason: "Native — meme quebra mimetismo editorial" }
    - { id: fb_right_column,        reason: "Low-res — Drake + painéis ilegíveis em 254x133" }
    - { id: gdn_leaderboard,        reason: "728x90 — painéis ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — ilegível" }
    - { id: gdn_large_mobile,       reason: "320x100 — ilegível" }
    - { id: yt_masthead,            reason: "16:9 — meme não ancora em wide" }
---

# Drake Hotline Bling (Realistic)

Versão fotorrealista do meme clássico Drake Hotline Bling — dois painéis empilhados verticalmente: Drake no painel superior rejeitando (mão levantada, cara de desagrado) e Drake no painel inferior aprovando (apontando, sorrindo). Usar quando a narrativa é **comparação direta entre duas opções** onde a sua marca é obviamente a melhor. Requer a foto template do Drake como referência — gerar do zero geralmente falha no reconhecimento facial.

## Psicologia

- **Pattern recognition instantâneo:** Drake é o template de comparação mais universal da internet — o viewer entende a mensagem em <0.5s antes mesmo de ler os labels.
- **Preferência declarativa pública:** o meme simula um endosso pessoal e divertido, reduzindo resistência vs uma comparação comercial tradicional.

## Visual DNA

**Paleta (uso exato):**
- Painel superior (rejeição): fundo vermelho saturado (#E63946) ou laranja neon (#FF6B35)
- Painel inferior (aprovação): fundo verde vivo (#2F855A) ou turquesa (#14B8A6)
- Drake: foto real do template, sem alteração de cor da pele/roupa
- Texto dos labels: branco puro (#FFFFFF), Impact font com outline preto grosso
- Divisor entre painéis: linha branca fina 4-6px ou gap de 12px preto

**Tipografia:**
- Labels: Impact bold caixa alta (ou Anton Bold), branco com outline preto grosso (4-6px)
- Alinhamento: texto à esquerda do Drake, ocupando ~55% da largura
- Max 8 palavras por painel

**Iluminação:** a foto original do Drake já tem iluminação de videoclipe (top-lit, soft key). Preservar sem filtros pesados. Se gerar sombra para dar profundidade aos fundos coloridos, drop shadow suave atrás do Drake (direita-baixo, 20% opacidade).

**Fundo:** cores chapadas SEM textura — o formato Drake usa fundos lisos intencionais. Se houver grain, max 2%.

**Saturação:** altíssima nos fundos — vermelho saturado, verde saturado. Drake preservado em tom natural.

## Layout por Aspect Ratio

**1:1 / 4:5 (dois painéis empilhados verticalmente):**
1. Painel superior (50% altura): fundo vermelho saturado, Drake à direita ocupando ~45% da largura do painel com gesto de rejeição (mão levantada, olhar desviado, expressão de desagrado). À esquerda: label "{REJECTED_LABEL}" em Impact branco outline preto, alinhado à esquerda, ocupando ~50% da largura
2. Divisor central: gap preto 12px ou linha branca 4px
3. Painel inferior (50% altura): fundo verde saturado, Drake à direita com gesto de aprovação (apontando/sorrindo). À esquerda: label "{APPROVED_LABEL}" — normalmente o nome da sua marca/produto
4. Opcional: pequeno logo brand no canto inferior direito do painel verde

**9:16 (dois painéis empilhados — mais alongados):**
- Safe zones: top 250px / bottom 250px
- Top 45%: painel superior vermelho com Drake rejeitando + label
- Gap central
- 50-95%: painel inferior verde com Drake aprovando + label
- Brand tag no canto baixo direito

**16:9:** NÃO SUPORTADO. O formato Drake é vertical por natureza — os dois painéis empilhados não cabem em landscape. Redirecionar para um formato horizontal de comparação (F125 ou G09 Visual Metaphor).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

**IMPORTANT: This format requires the Drake Hotline Bling photo template as a reference image. Pass `brand-assets/meme-references/realistic/drake-template.jpg` as --reference.**

```nano-banana-template
Use the provided Drake Hotline Bling meme photo template as the base image. Recreate the EXACT two-panel stacked composition from the reference, maintaining the photographic style, Drake's body positions, expressions, and clothing.

COMPOSITION (two vertical panels, stacked):

TOP PANEL (50% of frame height — REJECTION):
- Background: solid saturated red #E63946 (flat color, no texture, max 2% grain)
- Drake on the right side of the panel, photo-realistic, in his iconic rejection pose: hand raised to shield his face, head turned away, expression of displeasure or distaste — exactly as in the original meme template
- Left side of panel (approximately 50% width): the label "{REJECTED_LABEL}" in bold white Impact-style font with thick black outline (4-6px), uppercase, left-aligned with generous margins, maximum 8 words, readable in thumbnail

BOTTOM PANEL (50% of frame height — APPROVAL):
- Background: solid saturated green #2F855A (flat color, no texture, max 2% grain)
- Drake on the right side of the panel, photo-realistic, in his iconic approval pose: pointing forward with a small pleased smile, confident relaxed posture — exactly as in the original meme template
- Left side of panel (approximately 50% width): the label "{APPROVED_LABEL}" in bold white Impact-style font with thick black outline (4-6px), uppercase, left-aligned — this is typically the product/brand name being recommended, maximum 8 words

DIVIDER between panels: a clean 12-pixel black gap or a thin 4-pixel white line

STYLE:
- Photorealistic Drake matching the exact pose, lighting, and clothing of the reference meme template
- Text labels are flat bold Impact typography, white fill, thick black outline — standard meme text style, correctly spelled
- Solid saturated background colors, no gradients, no decorative elements
- Clean, instantly recognizable as the Drake Hotline Bling meme format
- Output text in {LANGUAGE}
- Do NOT add logos, watermarks, footer bars, call-to-action buttons, or any additional text beyond the two specified labels
- Do NOT alter Drake's face, skin tone, or outfit

LAYER PRIORITY (if model must crop, keep in this order):
1. Drake in both panels (must be fully visible)
2. Both text labels
3. Panel divider
4. Background color fills

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with a vertical stretched two-panel layout:
- Safe zones: avoid top 250px and bottom 250px
- Top panel (5-48%): red background with Drake in rejection pose on the right, label on the left
- Middle gap (48-52%): black or white divider
- Bottom panel (52-95%): green background with Drake in approval pose on the right, label on the left
- Keep Drake's proportions photorealistic despite the vertical elongation — fill empty space with larger label text rather than stretching Drake

Everything else (palette, typography, style) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"bold"` |
| `REJECTED_LABEL` | sim | — | `"CREATINA GENÉRICA DA FARMÁCIA"` (≤ 8 palavras) |
| `APPROVED_LABEL` | sim | — | `"CREATINA DOURAVITA CREAPURE®"` (≤ 8 palavras) |
| `TOP_PANEL_COLOR` | sim | `"red #E63946"` | `"red #E63946"` / `"orange #FF6B35"` |
| `BOTTOM_PANEL_COLOR` | sim | `"green #2F855A"` | `"green #2F855A"` / `"turquoise #14B8A6"` |
| `TONE` | sim | `"playful-comparison"` | `"playful-comparison"` / `"bold-rejection"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `REFERENCE_IMAGE` | sim | `"brand-assets/meme-references/realistic/drake-template.jpg"` | path |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (comparação direta):**
```
Creatina que não informa a origem da matéria-prima? ❌
Creatina Douravita com selo Creapure® (padrão alemão, pureza comprovada)? ✅

Depois dos 55, origem da matéria-prima não é detalhe — é saúde.
```

**Primary Text — Variação B (meme framing):**
```
Quando alguém tenta te vender creatina "genérica de farmácia":
*gesto de rejeição*

Quando você descobre a Creatina Douravita com Creapure®:
*gesto de aprovação instantânea*

A diferença é literal.
```

**Primary Text — Variação C (curiosidade):**
```
Nem toda creatina é igual.

A diferença entre uma genérica e uma com matéria-prima Creapure® alemã? Pureza, ausência de metais pesados, e resultado que você realmente sente.

Descobre por que mais de 12 mil clientes já trocaram.
```

**Título do anúncio (headline):**
- A: `Genérica vs Creapure®`
- B: `A creatina que o Drake aprovaria`
- C: `Rejeita o genérico, aprova o certificado`

## Variações A/B do Formato

1. **V1 — Dark Mode:** fundo superior preto (#0A0A0A) em vez de vermelho, fundo inferior verde-escuro (#0F5132). Sensação mais premium, menos "meme barato". Funciona para brands que querem suavizar o tom meme.
2. **V2 — Triple Panel (Expanding Drake):** adicionar terceiro painel dourado no topo com Drake em "mega-aprovação" (mãos pra cima, sorriso grande). Escalada: rejeita → aprova → ama. Funciona quando há 3 níveis de qualidade a comparar.
3. **V3 — Comparison Table:** em vez de labels simples, cada painel vira uma mini-tabela de specs (3 linhas de atributos) com Drake reagindo às specs. Mais denso, funciona para audiências técnicas/B2B.

## Compliance (BR)

- **Direito de imagem:** Drake (Aubrey Graham) é figura pública real e o meme é fair use por paródia. NÃO usar Drake oficial em ad de produto farmacêutico/saúde que alegue cura — Meta Ads pode reprovar por sugestão de endosso. Contexto "meme" deve ser inequívoco.
- **CDC / propaganda:** o painel "rejected" não pode nomear marca concorrente específica — usar categoria genérica ("creatina sem origem", "suplemento qualquer"). Nomear competidor = risco de processo.
- **Meta Ads:** aceita o formato Drake amplamente, mas pode reprovar por "antes/depois" implícito se conectar a produto de saúde sem disclaimer. Manter comparação em atributos do produto (matéria-prima, certificação), não em resultados corporais.
- **ANVISA (suplementos Douravita):** nomear Creapure® é ok se for real; comparar "com Creapure vs sem Creapure" é técnico e aceitável. Nunca sugerir cura.

## Export Specs

- Formato: PNG (preferido — preserva qualidade da foto Drake + crispness do Impact text) ou JPG 92%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `M15-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em miniatura no rodapé
- CTA / botão externo
- QR code
- URL / short link
- Termos legais em fonte pequena
- Selos regulatórios (ANVISA, Creapure®)
- Emojis extras

## Erros Comuns

1. **Drake gerado do zero sem reference image:** resultado é quase sempre um personagem parecido mas claramente não-Drake. SEMPRE passar o template real como reference.
2. **Labels com +8 palavras:** mata o ritmo meme. Se precisa explicar, não é meme. Resumir em substantivo + adjetivo (ex: "CREATINA GENÉRICA").
3. **Fundo com gradient ou textura:** quebra a estética meme clássica. Drake usa cores chapadas saturadas — manter flat fill, no máximo 2% grain.
