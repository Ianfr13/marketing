---
id: F384
template_version: 2.0
name: Anchoring / High-to-Low Price
category: E-Commerce & DTC
subcategory: Promo & Pricing
industry: multi
ad_type: static
angles: [ancoragem-preco, conversao, comparacao, valor-percebido]
funnel_stages: [bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, retargeting, premium-discount, value-framing]
avoid_for: [cold-audience, brand-pure, luxo-aspiracional]
event_tags: [black-friday, cyber-monday, launch-discount]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,               name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,            name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,        name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,            name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,               name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,            name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,        name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network",  aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — preço ancorado agressivo viola diretrizes" }
    - { id: taboola_feed_square,    reason: "Native — idem" }
    - { id: taboola_midarticle,     reason: "Native — idem" }
    - { id: yt_masthead,            reason: "Wide não ancora preço vertical" }
    - { id: gdn_leaderboard,        reason: "728x90 — 2 preços + produto não cabem" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Resolução baixa mata ancoragem numérica" }
---

# Anchoring / High-to-Low Price

Anúncio estático que apresenta um preço alto de referência (âncora) seguido pelo preço real, provocando a percepção de ganho. Diferente de F121 (flash card), o foco aqui é ancoragem cognitiva de valor — o preço âncora pode ser o concorrente, o retail, ou o valor percebido.

## Psicologia

- **Ancoragem (Tversky-Kahneman):** o primeiro número apresentado vira referência; o segundo é julgado relativamente, não em absoluto.
- **Ganho percebido:** cérebro trata a diferença como "dinheiro economizado" — mesmo que o valor final seja alto, parece ganho.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco off-white #F8F8F5 ou cinza muito claro #EEEEEE — "premium retail"
- Preço âncora (alto): cinza médio #8B8B8B, riscado ou dessaturado
- Preço real (baixo): preto sólido #0A0A0A ou verde #065F46 (ganho financeiro)
- Acento: dourado #D4AF37 para linha divisória
- Produto: tom natural, sem saturação extra

**Tipografia:**
- Preço âncora: serif clássica grande (Bodoni, Playfair Display) — sinaliza "valor alto"
- Preço real: sans-serif moderna ultra-bold (Neue Haas Grotesk, Inter Black)
- Headline: Inter SemiBold
- Tamanhos: âncora 60pt / preço real 110pt / headline 32pt

**Iluminação do produto:** estúdio clean, luz difusa 3-point soft, sombra curta sob produto blur 15px 30% opacidade. Aparência catalog/premium.

**Fundo:** liso, sem textura (diferencia-se de F121 agressivo). Eventualmente papel/linho sutil 3% texture.

**Saturação:** baixa. Este formato é "premium discount" — não parece liquidação de rua.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Produto hero à esquerda (35% largura)
2. Direita vertical: preço âncora serif no topo com "De" pequeno, riscado
3. Linha dourada fina horizontal divisória
4. Abaixo: "Por" pequeno + preço real GIGANTE em sans-serif black
5. Headline 1 linha acima do produto ou no rodapé
6. Logo pequeno canto inferior
7. Sem CTA agressivo (é premium)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: topo 250px, base 250px
- 15-50%: produto hero centralizado
- 50-60%: "De R$X" cinza riscado serif, centralizado
- 60-80%: "Por R$Y" preto enorme sans-serif centralizado
- 80-88%: headline discreto
- 88-92%: logo

**16:9:** NÃO SUPORTADO. Wide não acomoda o stack vertical de preços. Para 16:9 use F125 ou formato horizontal dedicado.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium high-to-low price anchoring ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: clean off-white #F8F8F5, flat solid, optional 3% paper texture
- Left (35% width): photorealistic product hero of {PRODUCT_HERO_VISUAL}, soft 3-point studio lighting, diffused shadows, short drop shadow blur 15px 30% opacity, editorial catalog aesthetic
- Right column: vertical price stack
  - Top: small label "De" in Inter Regular 20pt, above a large anchor price "{CURRENCY_SYMBOL}{ANCHOR_PRICE}" in classic serif (Bodoni/Playfair) 60pt, medium gray #8B8B8B, with single clean diagonal strike-through line
  - Middle: thin horizontal gold line #D4AF37, 2px, 60% of column width
  - Bottom: small label "Por" in Inter Regular 20pt, above massive real price "{CURRENCY_SYMBOL}{REAL_PRICE}" in modern sans-serif black (Neue Haas Grotesk / Inter Black) 110pt, solid black #0A0A0A
- Top-left or footer: headline "{HEADLINE}" in Inter SemiBold 32pt, single line, black #0A0A0A
- Bottom-right: brand mark "{BRAND_NAME}" small 6% width

STYLE:
- Premium editorial catalog design, Aesop / Muji / Rhode Skin reference
- Low saturation, zero aggressive retail energy
- Typography contrast (serif vs sans-serif) carries the anchoring hierarchy
- All text elements use solid flat colors with correct spelling mandatory
- Scroll-stopping via typography elegance, not loud colors
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Real price (big number)
2. Anchor price (struck-through)
3. Product hero
4. Gold divider line
5. Headline
6. Brand mark

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-50%: product hero centered
- 50-58%: "De" label + anchor price in serif with strike-through, centered
- 58-62%: thin gold divider centered
- 62-82%: "Por" label + real price massive black sans-serif centered
- 82-88%: headline centered, single line
- 88-92%: brand mark centered
Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Coenzima Q10 Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"amber glass jar, minimal cream label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` |
| `ANCHOR_PRICE` | sim | — | `"189"` |
| `REAL_PRICE` | sim | — | `"129"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `HEADLINE` | sim | — | `"O mesmo ingrediente. Direto do fabricante."` |
| `BRAND_NAME` | sim | `"Douravita"` | `"Douravita"` |
| `TONE` | sim | `"premium-discount"` | `"premium-discount"` / `"editorial"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#065F46"` (verde ganho) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (transparência):**
```
Na farmácia: R$ 189.
Direto com a gente: R$ 129.

A diferença é a margem que a farmácia cobra — não a qualidade do ingrediente.

Coenzima Q10 Douravita. Mesma matéria-prima. Menos intermediários.
```

**Primary Text — Variação B (autoridade):**
```
Coenzima Q10 é um dos suplementos mais caros do mercado. E por quê?

Porque o fracionamento de farmácia encarece em até 40%.

A gente cortou isso. R$ 129 pelo mesmo pote que você compraria por R$ 189.
```

**Primary Text — Variação C (direta):**
```
R$ 60 de diferença. 60 cápsulas. Cada cápsula custando 1 real a menos.

Coenzima Q10 Douravita. Direto. Sem farmácia no meio.
```

**Título do anúncio (headline):**
- A: `De R$ 189 por R$ 129`
- B: `Sem a margem da farmácia`
- C: `R$ 60 mais barato`

## Variações A/B do Formato

1. **V1 — Fundo preto premium:** inverte para fundo preto + preços em branco/dourado. Eleva percepção de luxo; bom para produtos acima de R$ 200.
2. **V2 — Comparação 3 preços:** adiciona terceira coluna com "Concorrente X: R$ 210". Ancora ainda mais forte, mas exige mais atenção.
3. **V3 — Sem serif:** tudo em sans-serif, perde o sabor editorial mas ganha modernidade tech. Bom para categoria SaaS.

## Compliance (BR)

- **CDC Art. 37:** preço âncora deve ser preço efetivamente praticado (30 dias). Se for preço do concorrente, deve ser verificável.
- **Meta Ads:** formato premium tem aprovação mais estável que F121; raramente flagged.
- **ANVISA:** suplemento — evitar claim de efeito no headline, manter foco em preço/transparência.

## Export Specs

- Formato: PNG (preferido, tipografia limpa) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F384-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo refinado final
- URL / short link
- Selos regulatórios (ANVISA, ABNT)
- Asterisco + rodapé "*preço comparado ao valor em farmácias tradicionais em {cidade}/2026"
- QR code
- Botão CTA com seta

## Erros Comuns

1. **Âncora sem justificativa:** se o preço âncora não tem origem clara (concorrente? retail? MSRP?), perde força e pode ser flag legal. Sempre fundamentar no body copy.
2. **Diferença < 25%:** abaixo disso, ancoragem psicológica é fraca. Use F384 quando a diferença justificar a estética premium.
3. **Produto com aparência barata:** se o shot do produto tem iluminação chapada, quebra o tom premium e a âncora vira suspeita. Investir em luz soft 3-point.
