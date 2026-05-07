---
id: F324
template_version: 2.0
name: Warranty / Guarantee Card
category: E-Commerce & DTC
subcategory: Risk Reversal
industry: multi
ad_type: static
angles: [reversao-risco, confianca, garantia, objecao-quebrada]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, quebra-objecao, first-purchase, high-ticket]
avoid_for: [impulse-commerce-baixo-ticket, premium-luxo-absoluto]
event_tags: [lancamento, first-purchase-push]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — selo grande viola tom editorial nativo" }
    - { id: taboola_midarticle,     reason: "Native — visual de garantia parece retail, não content" }
    - { id: yt_masthead,            reason: "16:9 não acomoda o selo circular como hero" }
    - { id: gdn_leaderboard,        reason: "728x90 — selo não reduz mantendo legibilidade dos termos" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para garantia + produto" }
    - { id: gdn_large_mobile,       reason: "320x100 — mesma limitação" }
    - { id: fb_right_column,        reason: "Low-res desktop — número de dias na garantia fica borrado" }
---

# Warranty / Guarantee Card

Anúncio estático centrado em selo de garantia ou promessa de devolução — remove fricção de compra ao transferir o risco do comprador para a marca. Usar em BOFU para first-purchase, produtos high-ticket ou categorias com histórico de objeção ("será que funciona pra mim?").

## Psicologia

- **Reversão de risco:** a decisão "e se não funcionar?" é paralisante — a garantia desloca o custo do erro do cliente para a empresa, destravando a conversão.
- **Sinalização de qualidade:** oferecer garantia longa é sinal honesto — só quem confia no produto aceita absorver devoluções. O cérebro lê "se dão 90 dias, deve ser bom".

## Visual DNA

**Paleta (uso exato):**
- Fundo: bege quente (#F5F1E8) ou branco off (#FAFAF9) — evocam papel oficial
- Selo principal: verde confiança (#16A34A) ou dourado selo (#C9A227) com traço escuro
- Texto principal: preto suave (#111827) ou azul naval (#1A1A2E)
- Acento: vermelho confiança (#DC2626) para número de dias ("90 DIAS")
- CTA: preto sólido (#000000) com texto branco, ou verde CTA (#16A34A)

**Tipografia:**
- Número de dias: Anton ou Impact condensado — elemento maior
- "DIAS" / "GARANTIA": Montserrat Black caixa alta
- Headline: Montserrat Bold
- Termos/condições: Inter Regular em menor tamanho
- Selo: Playfair Display para nome da marca

**Iluminação do produto:** key soft a 45° topo-direita, rendering clean (sem dramatismo). Produto ao lado do selo — composição de "cheque assinado".

**Shadow do selo:** emboss em relevo + drop shadow externo 135° blur 12px 25% preto.

**Fundo:** textura de papel kraft ou pergaminho (4% noise) para reforçar mood de "contrato".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal):**
1. Top-center: headline "GARANTIA REAL" ou "DINHEIRO DE VOLTA" (Montserrat Black)
2. Centro-esquerda (45% largura): selo circular gigante "90 DIAS" com texto orbital "SATISFAÇÃO GARANTIDA OU DINHEIRO DE VOLTA"
3. Centro-direita: produto hero bem iluminado, com linha conectando ao selo (metáfora de contrato atado ao produto)
4. Mid-bottom: 3 bullets de condição em ícones limpos ("Sem perguntas", "Reembolso em 48h", "Frete do retorno por nossa conta")
5. Bottom: CTA + microcopy "Válido para primeira compra"

**9:16 (vertical):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-25%): Headline centralizado
- 25-55%: Selo circular gigante centralizado (55% largura) — elemento hero absoluto
- 55-70%: Produto hero ao lado ou abaixo do selo, menor
- 70-82%: 3 bullets empilhados
- 82-92%: CTA full-width
- 92-100%: Microcopy legal

**16:9:** NÃO SUPORTADO. O selo circular como hero não funciona em aspect wide. Usar F324H (variação horizontal) ou F334 para banner longo.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Warranty Guarantee Card ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal document-style layout):
- Background: warm beige #F5F1E8 paper texture with subtle 4% kraft grain and soft vignette to darker corners
- Top-center: headline "{HEADLINE}" in deep navy #1A1A2E, Montserrat Black uppercase
- Center-left (45% width): large circular guarantee seal — emerald green #16A34A base with darker ring, embossed relief, massive number "{WARRANTY_DAYS}" in white ultra-bold condensed (Anton style) occupying 40% of seal diameter, word "DIAS" below in smaller bold, orbital text around outer ring reads "{SEAL_ORBITAL_TEXT}" in white Playfair Display, seal drop shadow at 135 degrees 12px blur 25% opacity
- Center-right: photorealistic hero of {PRODUCT_HERO_VISUAL} with soft key light from top-right at 45 degrees, clean studio rendering, subtle drop shadow beneath at 45 degrees 20px blur 30% opacity, a thin connecting line or tie graphic from seal to product
- Mid-bottom: three horizontal bullet items with minimal line icons: "{BULLET_1}", "{BULLET_2}", "{BULLET_3}", each icon in dark navy, text in Inter Regular 14pt
- Bottom center: rectangular CTA button in {CTA_COLOR} with white bold text "{CTA_TEXT}"
- Below CTA: microcopy "{LEGAL_MICROCOPY}" in 9pt gray 70%

STYLE:
- Trustworthy institutional-commercial hybrid, conveys contractual confidence
- Solid flat text colors, only the product has photographic lighting
- Correct spelling mandatory, large number crisp and legible
- Paper/document mood — scroll-stopping via the scale of the seal
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Guarantee seal with day number
2. Headline
3. Product hero
4. Three condition bullets
5. CTA
6. Legal microcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Headline centered
- Middle-upper (25-55%): Circular seal hero centered, 55% canvas width
- Middle (55-70%): Product hero centered smaller, below or beside the seal
- Middle-lower (70-82%): Three condition bullets stacked vertically, center-aligned
- Lower (82-92%): CTA button full-width
- Bottom (92-100%): Legal microcopy

Everything else (style, palette, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black supplement jar with gold label, 300g size"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"institutional"` / `"warm"` |
| `WARRANTY_DAYS` | sim | — | `"90"` |
| `HEADLINE` | sim | — | `"GARANTIA REAL DE 90 DIAS"` |
| `SEAL_ORBITAL_TEXT` | sim | — | `"SATISFAÇÃO GARANTIDA OU DINHEIRO DE VOLTA"` |
| `BULLET_1` | sim | — | `"Sem perguntas"` |
| `BULLET_2` | sim | — | `"Reembolso em 48h"` |
| `BULLET_3` | sim | — | `"Frete do retorno grátis"` |
| `CTA_COLOR` | sim | `"#000000"` | `"#16A34A"` / `"#000000"` |
| `CTA_TEXT` | não | `"EXPERIMENTAR SEM RISCO"` | `"GARANTIR MINHA"` |
| `LEGAL_MICROCOPY` | sim | — | `"Válido para primeira compra. Consulte termos."` |
| `TONE` | sim | `"confident"` | `"confident"` / `"warm"` / `"institutional"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (risco invertido):**
```
Você toma por 90 dias. Se não sentir diferença — devolvemos seu dinheiro. Sem perguntas.

A Creatina Douravita tem pureza laboratorial testada e fórmula 300g que rende até 90 dias de uso. Justamente o tempo que precisa para o corpo mostrar resposta.

Se não mostrar — você recebe cada centavo de volta.
```

**Primary Text — Variação B (lógica simples):**
```
Dar 90 dias de garantia seria suicídio empresarial se nosso produto não funcionasse.

Damos porque funciona.

Creatina Douravita. 300g. Garantia de satisfação de 3 meses cheios.
```

**Primary Text — Variação C (conversacional):**
```
"E se não funcionar pra mim?"

Se não funcionar, devolvemos seu dinheiro. Ponto.
90 dias pra testar. Frete do retorno por nossa conta.

Clica e garante a sua.
```

**Título do anúncio (headline):**
- A: `90 dias ou seu dinheiro de volta`
- B: `Garantia real. Sem letras miúdas.`
- C: `Testa por 90 dias sem risco`

## Variações A/B do Formato

1. **V1 — Signed Contract:** substitui selo por folha estilo contrato com assinatura manuscrita do fundador. Percebido como promessa pessoal — bom para DTC founder-led.
2. **V2 — Triple Stack:** três selos empilhados (90 dias + frete grátis + suporte 24/7). Reforça camadas de redução de risco. Usar para high-ticket.
3. **V3 — Dark Premium:** inverte paleta — fundo preto #0A0A0A, selo dourado sólido, texto branco. Percebido como "garantia executiva". Ideal para produtos premium.

## Compliance (BR)

- **CDC Art. 18 + 26:** produto durável tem garantia legal de 90 dias por lei — garantia oferecida deve ser ADICIONAL à legal, não substituir. Deixar claro no fine print.
- **Meta Ads:** termos de garantia genéricos ("dinheiro de volta garantido") sem link para política podem ser reprovados — incluir URL nos termos do anúncio (não na imagem).
- **Produto saúde (Douravita):** suplemento não pode ter garantia vinculada a "efeito" ("se não emagrecer") — apenas a "satisfação" ou "aderência ao produto". ANVISA veta promessa de resultado.

## Export Specs

- Formato: PNG (preserva nitidez do número grande) — JPG 95% se <1MB
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F324-{produto-slug}-garantia-{dias}d-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicionar em overlay:
- Ícones dos 3 bullets vetorizados
- Seta/ícone do botão CTA
- Logo Douravita no rodapé
- URL/link para termos da garantia
- QR code para política completa
- Selos regulatórios adicionais (ANVISA, PROCON)

## Erros Comuns

1. **Garantia curta (<30 dias):** percebida como "obrigação legal" e não gera sinal de confiança — precisa ser mais longa que o padrão CDC (90+ dias) para converter.
2. **Condições excessivas na imagem:** se a imagem lista 5+ restrições, o efeito "reversão de risco" inverte — vira "pegadinha". Manter 3 bullets positivos; restrições legais só em microcopy ou pós-clique.
3. **Selo parecendo decorativo:** carimbo sem número de dias visível a 200px de altura (thumbnail do feed) não dispara o trigger. Número deve ocupar ≥40% do diâmetro do selo.
