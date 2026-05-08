---
id: M04
template_version: 2.0
name: UNO Draw 25 (Cartoon)
category: Meme & Native Social
subcategory: Pain-Avoidance Meme
industry: multi
ad_type: meme-static
angles:
- pain-avoidance
- call-out
- humor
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
- engagement
- call-out-pain
- reativacao
- brand-awareness
avoid_for:
- premium-luxo
- b2b-enterprise
- cold-institutional
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: horizontal
    recommended: true
  '4:5':
    pixels: 1080x1350
    layout: horizontal
  '9:16':
    pixels: 1080x1920
    layout: vertical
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
  - id: ig_reels_cover
    name: Instagram Reels Cover
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
    recommended: true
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
    reason: Native — meme viola editorial
  - id: taboola_feed_square
    reason: Native
  - id: taboola_midarticle
    reason: Native
  - id: fb_right_column
    reason: Low-res — carta + texto ilegível
  - id: gdn_leaderboard
    reason: 728x90 — não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: yt_masthead
    reason: 16:9 — formato é vertical
template_color_defaults:
  BG_PRIMARY: '#2B3D72'
  TEXT_PRIMARY: '#FFFFFF'
  BORDER: '#FFCC00'
  ACCENT: '#FFFFFF'
---

# UNO Draw 25 (Cartoon)

Meme estático em formato UNO Draw 25 ilustrado. Uma carta UNO amarela gigante ocupa o centro-esquerda com o comando "Faça X ou compre 25 cartas" — metáfora de aversão: a pessoa prefere o castigo absurdo (25 cartas) a fazer a ação simples. Use para chamar atenção à objeção que o cliente inventa pra não agir.

## Psicologia

- **Aversão exposta:** ao ver "eu prefiro enfrentar 25 cartas", o cliente se reconhece e percebe o quão irracional é a inação.
- **Humor autodepreciativo compartilhável:** formato UNO é universalmente reconhecido; o tom "me too" baixa a guarda.

## Visual DNA

**Paleta:**
- Fundo: amarelo UNO (#FFCC00) ou mesa de jogo azul-escuro (#2B3D72) — recomendado azul pra contraste com carta amarela
- Carta UNO: amarelo cadmium (#FFCC00) com bordas brancas arredondadas, texto preto (#000000)
- Personagem (mão segurando leque de cartas gigante): cartoon flat, mão palida, cartas coloridas (vermelho/amarelo/azul/verde UNO)
- Texto descritivo (explicando a ação rejeitada): branco (#FFFFFF) sobre fundo azul

**Tipografia:**
- Texto da carta UNO ("DRAW 25" / "COMPRAR 25 CARTAS"): Arial Black condensed, caixa alta, preto
- Label narrativo ("Me: quando X pede Y"): humanist sans bold branco

**Iluminação:** cartoon flat. Leve sombra na carta (projeção na mesa) em 45°.

**Sombra:** drop shadow suave embaixo da carta (blur 15px, 25% opacidade).

**Fundo:** cor sólida flat. Opcional: textura feltro de mesa de pôquer para o azul.

**Saturação:** alta — UNO é um jogo visualmente saturado.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Topo 20%: label narrativo "EU: QUANDO {ACTION_REQUESTED}" em branco bold
2. Centro 45%: carta UNO amarela gigante com texto "COMPRAR 25 CARTAS" ou "{PENALTY_TEXT}" — rotacionada 3-5° para dinamismo
3. Ao lado (direita da carta): mão cartoon segurando leque gigante de cartas UNO coloridas (visual de "vou aceitar a punição")
4. Base 20%: label pequeno "{RESOLUTION_TEXT}" com product name
5. Fundo azul mesa de jogo

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px e bottom 250px
- Top 15-30%: label narrativo
- 30-65%: carta UNO gigante centralizada
- 65-85%: mão com leque de cartas
- 85-95%: resolution label

**16:9:** NÃO SUPORTADO. Carta vertical perde presença em wide. Usar M01 Drake para comparação horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cartoon UNO Draw 25 meme in {ASPECT_RATIO} aspect ratio on a flat {BG_PRIMARY} poker-felt background with subtle diagonal texture.

TOP LABEL (narrative):
- Uppercase bold humanist sans-serif text "{NARRATIVE_LABEL}" in {TEXT_PRIMARY}, max 8 words, centered, located in top 15-20% of frame.

CENTER (UNO card + hand):
- Giant UNO card dominating center-left, 45% of image area, slight 4-degree rotation for dynamism. {BORDER} card body with white rounded corners, white "UNO" style border frame, large black Arial Black text reading "{PENALTY_TEXT}" centered on the card. Subtle drop shadow below card (15px blur, 25% opacity, 45-degree angle).
- Right side of center: cartoon illustration of a pale hand holding an oversized fan of 25 colorful UNO cards (mix of red, yellow, blue, green with various numbers visible). The fan of cards spills dramatically, suggesting overwhelm. Bold black outlines, flat colors.

BOTTOM LABEL (resolution):
- Uppercase bold humanist sans-serif text "{RESOLUTION_LABEL}" in {ACCENT}, max 8 words, centered in bottom 15%. Include product name "{PRODUCT_NAME}" naturally in this label.

STYLE:
- Pure cartoon illustration, NOT photorealistic. Bold outlines, flat cartoon colors, high contrast.
- UNO card looks stylized/generic (not a 1:1 brand copy) — "card game" vibe.
- The meme IS the ad: no logo bar, no footer, no watermark, no CTA button.
- All text uses solid flat colors with correct spelling mandatory.
- Output text in {LANGUAGE}.

LAYER PRIORITY (if model must crop, keep in this order):
1. UNO card with penalty text
2. Hand with fan of cards
3. Top narrative label
4. Bottom resolution label (contains product)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace for 9:16 vertical:
- Safe zones: avoid top 250px and bottom 250px
- Top 15-30%: narrative label
- 30-65%: UNO card centered (scaled up 20%)
- 65-85%: hand with fan of cards below card
- 85-95%: resolution label
- Horizontal layout elements (card + hand side by side) become stacked

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"direct"` |
| `NARRATIVE_LABEL` | sim | — | `"EU QUANDO ME DIZEM PRA ECONOMIZAR"` |
| `PENALTY_TEXT` | sim | — | `"COMPRAR 25 WHEYS CAROS"` |
| `RESOLUTION_LABEL` | sim | — | `"OU ASSINAR CREATINA DOURAVITA POR R$ 89"` |
| `TONE` | sim | `"playful"` | `"playful"` / `"sarcastic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `BACKGROUND_COLOR` | não | `"#2B3D72"` | `"#2B3D72"` / `"#FFCC00"` |
| `CARD_ROTATION_DEG` | não | `4` | 0-15 |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (call-out leve):**
```
Todo mês a mesma coisa: "esse mês eu economizo no suplemento". Resultado? 25 potes baratos depois, você já gastou o dobro.

Pega UM pote da Creatina Douravita 300g (R$ 89) e para de jogar baralho com seu dinheiro.
```

**Primary Text — Variação B (humor curto):**
```
Economia falsa é o UNO da vida adulta: você pensa que ganhou, mas tá com 25 cartas na mão.

Douravita 300g → R$ 89, 90 dias de uso. Acabou o jogo.
```

**Primary Text — Variação C (direta):**
```
Ou você compra 25 potes ruins. Ou compra 1 pote Douravita.

Matemática simples.
```

**Título do anúncio (headline):**
- A: `Para de jogar baralho`
- B: `1 pote que dura 90 dias`
- C: `R$ 89, sem penalidade`

## Variações A/B do Formato

1. **V1 — Fundo Amarelo:** inverter — fundo amarelo UNO (#FFCC00) com carta BRANCA e texto preto. Menos "noturno", mais "brincadeira de família". Testa bem em público 45+.
2. **V2 — Carta "+4" ao Invés de Draw 25:** trocar para a carta icônica Wild Draw Four (preto com 4 círculos coloridos) — mais reconhecível internacionalmente.
3. **V3 — Sem o Leque de Cartas:** remover a mão com 25 cartas, manter só a carta gigante UNO centralizada — versão mais clean, foco no texto da carta.

## Compliance (BR)

- **Direito de imagem:** UNO é marca registrada Mattel. Usar versão "stylized generic card game" — evitar logotipo UNO exato, preferir formato/cores genéricos. Adicione "stylized generic" no prompt.
- **CDC:** ok — formato é humorístico, não faz claim concreto.
- **Meta Ads:** ok. Evitar humor que depreciar pessoas com dificuldade financeira.
- **ANVISA:** focar em preço/rendimento no resolution label, não em efeito corporal.

## Export Specs

- Formato: PNG (preferido — amarelo UNO mantém saturação) ou JPG 95%
- Color space: sRGB
- Peso máx: 900 KB
- DPI: 72 (web)
- Nome do arquivo: `M04-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo footer — NÃO
- CTA button — NÃO
- URL / short link — legenda
- Selos ANVISA — fora da arte
- QR code
- Legal fine print

## Erros Comuns

1. **Penalty text genérico ("pagar caro"):** quanto mais específico e absurdo (ex: "comprar 25 potes baratos"), mais funciona o humor. Force detalhe concreto.
2. **Resolution label sem produto:** se o nome da marca não está no label de baixo, o meme vira só piada sem conversão.
3. **Logotipo UNO exato:** copyright. Sempre pedir "stylized generic card game" para reduzir risco.
