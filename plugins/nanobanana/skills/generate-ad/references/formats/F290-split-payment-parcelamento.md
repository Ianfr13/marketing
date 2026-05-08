---
id: F290
template_version: 2.0
name: Split Payment / Parcelamento
category: Finance
subcategory: BNPL & Parcelamento Sem Juros
industry: finance
ad_type: static
angles:
- acessibilidade
- parcelamento
- reducao-de-friccao
- ancoragem-mensal
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- aov-uplift
- retargeting
- carrinho-abandonado
avoid_for:
- cold-audience
- luxo-ultra-premium
- b2b-enterprise
event_tags:
- black-friday
- volta-as-aulas
- dia-das-maes
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: horizontal
  '4:5':
    pixels: 1080x1350
    layout: horizontal
    recommended: true
  '9:16':
    pixels: 1080x1920
    layout: vertical
  '16:9':
    pixels: 1200x628
    layout: wide
    supported: true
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
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_feed_thumbnail
    name: Taboola Feed
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  - id: gdn_large_rectangle
    name: GDN Large Rectangle
    aspect: 1.2:1
    pixels: 336x280
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 — 12x R$ XX,XX não cabe legível
  - id: gdn_mobile_banner
    reason: 320x50 — parcela ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — perde impacto do valor mensal
template_color_defaults:
  BG_PRIMARY: '#FAF3E8'
  ACCENT: '#1A1A1A'
  ACCENT_2: '#00A865'
  TEXT_MUTED: '#9CA3AF'
  BADGE_BG: '#00C27A'
  TEXT_MUTED_2: '#6B7280'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, tilted 8 degrees,
  soft key light at 45 degrees from top-left, clean specular highlights, drop shadow
  beneath at 45 degrees with 25px blur and 20% opacity
---

# Split Payment / Parcelamento

Anúncio estático que quebra o preço cheio em mensalidade pequena — "R$ 600" vira "12x R$ 50 sem juros" com ênfase no mensal. Produto/serviço ao lado. Usar para aumentar AOV, recuperar carrinho abandonado ou vender ticket médio-alto em retargeting morno/quente.

## Psicologia

- **Ancoragem na parcela:** cérebro avalia decisão com base no valor da prestação, não no total — reduz barreira psicológica para ticket alto.
- **"Sem juros" como liberação de culpa:** remove a objeção de "estou financiando" — parcelamento fica percebido como facilidade, não endividamento.

## Visual DNA

**Paleta (uso exato):**
- Fundo: creme quente (#FAF3E8) ou azul-confiança (#1E3A8A) para estética mais institucional
- Valor mensal: verde-lucro (#00A865) ou preto grafite (#1A1A1A) — o elemento dominante
- Valor total riscado/menor: cinza (#9CA3AF)
- "Sem juros" badge: verde-confirmação (#00C27A) com branco
- Tipografia primária: grafite (#1A1A1A)
- CTA: preto sólido (#000000) ou cor de marca

**Tipografia:**
- Parcela ("12x R$ 50"): sans-serif ultra-bold (Inter ExtraBold) — 80-130pt (número da parcela + valor como HERO)
- Valor total pequeno: Inter Regular riscado — 18-22pt
- Headline: Inter Bold — 28-36pt
- Badge "SEM JUROS": Inter Bold caixa alta — 16-20pt
- CTA: Inter Bold caixa alta

**Iluminação:** produto com key light 45°, soft shadow. Textura limpa e neutra.

**Sombra:** produto com drop shadow 45° blur 25px 20% opacidade. Números com zero shadow.

**Fundo:** sólido com 2% noise. Opcional: 12 círculos pequenos no rodapé indicando cada parcela (visualização de progresso).

**Saturação:** fundo neutro; verde da parcela e do "sem juros" saturado para destaque.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Centro-esquerda (55%): "12x" pequeno no canto superior esquerdo da área de número, seguido por "R$ 50,00" GIGANTE logo abaixo
2. Valor total riscado ao lado: "de R$ 600,00" em cinza, 40% menor
3. Badge "SEM JUROS" em verde pílula ao lado do valor mensal
4. Direita (40%): produto iluminado, levemente inclinado 8°
5. Top-left: headline em 2 linhas acima dos números
6. Bottom-right: CTA pílula
7. Opcional bottom: 12 círculos micro indicando parcelas

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: headline centralizada
- 15-45%: produto centralizado
- 45-72%: "12x R$ 50,00" com valor total riscado abaixo + badge "SEM JUROS"
- 72-85%: CTA pílula full-width
- 85-95%: 12 círculos micro de parcela + disclaimer
- 95-100%: micro-compliance CET

**16:9 (wide — yt_masthead, taboola):** SUPORTADO. Esquerda 40% = produto; centro-direita = "12x R$ 50" + total riscado + badge + headline + CTA.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Split Payment ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} solid with subtle 2% film grain texture, no banding
- Center-left (55% width): price breakdown typography stack —
  - Small "12x" label in Inter Bold, graphite {ACCENT}, 40% of the main value size, positioned top-left of the number block
 - MASSIVE installment value "{CURRENCY_SYMBOL}{INSTALLMENT_VALUE}" in ultra-bold condensed sans-serif (Inter ExtraBold / Neue Haas Grotesk Display Black), graphite or {ACCENT_2}, occupying 45% of image height, flat typography, zero shadow
 - Below or next to the main value: "de {CURRENCY_SYMBOL}{TOTAL_VALUE}" in Inter Regular, {TEXT_MUTED}, 25% smaller, with diagonal strike-through line
 - Green pill badge "SEM JUROS" in verified {BADGE_BG} with white bold uppercase text, positioned adjacent to the installment value
- Right 40% of frame: {HERO_SCENE}
- Top-left: headline "{HEADLINE}" in Inter Bold, graphite, 2 lines max
- Bottom-right: rounded pill CTA button in black with white bold text "{CTA_TEXT}"
- Optional bottom strip: 12 small circles in a row, first 1 filled (green), remaining outlined gray — visual progress indicator
- Bottom-left: tiny compliance line "{COMPLIANCE_LINE}" in {TEXT_MUTED_2} small type

STYLE:
- Clean retail-fintech aesthetic, Magalu / Amazon / Mercado Livre visual language
- The installment value is the HERO — everything else is secondary
- Only the product has photographic lighting; all text is flat vector
- Currency and installment formatting must be precise "12x R$ 50,00"
- All text uses solid flat colors, correct spelling mandatory
- Scroll-stopping at thumbnail size — "R$ 50" readable at 200px
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Installment value with "12x" label
2. Product hero
3. "SEM JUROS" badge
4. Headline
5. CTA button
6. Strike-through total + compliance line (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (12-22%): Headline "{HEADLINE}" centered, bold graphite
- Upper-middle (22-45%): Product centered, tilted, same lighting
- Middle (45-72%): Installment value stack centered — "12x" small above, massive "R$ 50,00" below, total riscado "de R$ 600,00" next line, "SEM JUROS" badge in pill
- Lower (72-85%): Full-width black rounded pill CTA
- Lower-bottom (85-95%): Row of 12 circle indicators
- Bottom (95-98%): Compliance line

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola)

```
Replace COMPOSITION with wide horizontal layout:
- Left 40%: product hero tilted with same lighting
- Center-right 55%: headline (top), installment stack (middle: 12x, massive R$ 50, strike total, SEM JUROS badge), CTA pill (bottom)
- Background: cream widened, 12 circles row across bottom

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Smartphone XYZ"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"modern smartphone, front view, screen on, tilted 8 degrees"` |
| `PRODUCT_STYLE` | sim | `"retail-clean"` | `"retail-clean"` / `"premium"` / `"tech"` |
| `PRODUCT_CATEGORY` | sim | `"eletronico"` | `"eletronico"` / `"saude"` / `"moda"` / `"educacao"` |
| `INSTALLMENT_COUNT` | sim | `"12"` | `"12"` / `"6"` / `"10"` |
| `INSTALLMENT_VALUE` | sim | — | `"50,00"` |
| `TOTAL_VALUE` | sim | — | `"600,00"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` |
| `HEADLINE` | sim | — | `"Leva pra casa\nem parcelas que cabem."` |
| `TONE` | sim | `"acessivel-direto"` | `"acessivel-direto"` / `"premium-facilitado"` / `"urgente"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"Comprar Agora"` | `"Parcelar"` / `"Ver Condições"` |
| `COMPLIANCE_LINE` | sim | `"*Sem juros no cartão. CET 0%. Consulte condições."` | `"*Sujeito a aprovação"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#1E3A8A"` (fundo azul institucional) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (acessibilidade):**
```
O Kit Longevidade completo — creatina + magnésio + ômega-3 — por 12x de R$ 49,90.

Sem juros. Em 1 ano, o protocolo completo pagou. Seu corpo agradece cada dose.

Garanta antes do estoque acabar.
```

**Primary Text — Variação B (comparação / dor):**
```
R$ 50 por mês. Menos do que você gasta em café em 2 semanas.

Só que em vez de cafeína, vem suplementação clínica: creatina, magnésio e ômega-3 em dose completa pra quem tem 50+.

12x sem juros, direto no cartão.
```

**Primary Text — Variação C (direta / playful):**
```
Protocolo completo. R$ 49,90/mês.

Não precisa ser rico pra cuidar do corpo direito.
```

**Título do anúncio (headline):**
- A: `12x R$ 49,90 sem juros`
- B: `Protocolo completo por R$ 50/mês`
- C: `Kit Longevidade — parcele em 12x`

## Variações A/B do Formato

1. **V1 — Fundo azul institucional:** substitua creme por azul-marinho #1E3A8A com tipografia branca. Percebido como "financeiro sério"; bom para ticket muito alto (R$ 2k+).
2. **V2 — Progress bar em vez de círculos:** substitua 12 círculos por barra de progresso horizontal com marcadores mensais. Mais moderno; funciona em audiência jovem.
3. **V3 — Comparação "à vista x parcelado":** mostre ao lado "À vista R$ 540 (10% off)" vs "12x R$ 50 sem juros". Dá senso de escolha + transparência.

## Compliance (BR)

- **BACEN — Resolução 3.919/2010:** parcelamento "sem juros" deve ter Custo Efetivo Total (CET) declarado como 0%. Se houver qualquer tarifa (emissão, adesão), incluir no LEGAL_LINE.
- **CDC Art. 31 + 52:** valor à vista deve estar visível quando houver diferença; consumidor precisa poder escolher à vista com desconto. "Sem juros embutido no preço" é prática abusiva (anatocismo disfarçado).
- **Meta Ads — política financeira:** produtos parcelados em bancos exigem autorização financeira; produtos próprios (varejo parcelando no cartão próprio) são menos restritos mas ainda precisam compliance CET.
- **ANVISA (se cruzar com suplemento Douravita):** parcelamento de suplemento é neutro para ANVISA, mas headline não pode prometer resultado "em 12 meses" atrelado ao parcelamento.

## Export Specs

- Formato: PNG (preferido) ou JPG 92% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F290-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo Douravita / loja no rodapé
- Bandeiras aceitas (Visa, Master)
- QR code para checkout
- Seta do CTA
- Selo de segurança (SSL, Compre&Confie)
- Termos legais longos, CET completo, comparação à vista
- URL / short link

## Erros Comuns

1. **Omitir valor total:** mostrar só "12x R$ 50" sem o total é antigamente comum, mas hoje é CDC-risco. Sempre mostrar total riscado ou declarado.
2. **"Sem juros" com tarifa escondida:** se cobra R$ 10 de emissão, não é CET 0%. Declarar ou não usar "sem juros". Meta reprova + backlash.
3. **Parcela impossível de ler:** se R$ 50 não é visualmente dominante, ancoragem quebra. Aumentar o valor tipograficamente até tocar 45% da altura.
