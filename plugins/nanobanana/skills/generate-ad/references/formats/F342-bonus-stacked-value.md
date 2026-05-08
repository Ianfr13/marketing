---
id: F342
template_version: 2.0
name: Bonus / Stacked Value
category: Educação
subcategory: EdTech, Courses & Coaching
industry: education
ad_type: static
angles:
- empilhamento-valor
- oferta-irresistivel
- conversao
- ancoragem
funnel_stages:
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- launch
- bofu-quente
- retargeting
avoid_for:
- cold-audience
- awareness
- b2b-enterprise-formal
event_tags:
- launch
- black-friday
- cyber-monday
- cohort-open
- flash-sale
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
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — lista de preços riscados viola diretrizes editoriais
  - id: taboola_feed_square
    reason: Native — stacking agressivo parece retail
  - id: taboola_midarticle
    reason: Native — formato comercial não combina com ambiente native
  - id: yt_masthead
    reason: 16:9 — lista vertical de bônus não escala em wide
  - id: gdn_leaderboard
    reason: 728x90 — stack ilegível em slim
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para múltiplos bônus
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — lista de valores ilegível
template_color_defaults:
  BG_PRIMARY: '#1E0A3C'
  BG_SECONDARY: '#0F172A'
  TEXT_MUTED: '#9CA3AF'
  BG_PRIMARY_2: '#D4AF37'
  TEXT_MUTED_2: '#FFD60A'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
---

# Bonus / Stacked Value

Anúncio estático que lista todos os bônus inclusos na compra do curso (e-books, templates, planilhas, comunidade, mentoria), cada um com preço individual riscado, somando um valor total ancorado muito acima do preço real. Usar em BOFU quando a proposta é "você compra o curso e leva tudo isso junto" — dispara percepção de oferta irresistível.

## Psicologia

- **Value stacking + ancoragem:** listar preços individuais ("E-book R$ 197 + Templates R$ 297 + Comunidade R$ 497...") cria uma âncora alta; o preço final parece pechincha por comparação.
- **Prevenção de perda:** o prospect calcula "se eu não comprar agora, perco todos esses itens extras" — loss aversion > ganho equivalente.

## Visual DNA

**Paleta (uso exato):**
- Fundo: degradê diagonal roxo-escuro → azul-noite (#1E0A3C → #0F172A) ou sólido #1E0A3C
- Cards de bônus: branco #FFFFFF ou off-white #F8F9FA com borda dourada fina
- Preços individuais riscados: cinza médio #9CA3AF
- Preço total somado: amarelo impacto #FFD60A (bloco destaque)
- "POR APENAS" / preço final: branco ou dourado grande
- CTA: coral #E94560 ou verde #10B981 sólido
- Selo "BÔNUS": dourado #D4AF37 ou coral

**Tipografia:**
- Headline: Montserrat Bold caixa alta 44-52pt
- Nome de cada bônus: Inter Bold 22-26pt
- Preço individual: Inter SemiBold 20pt riscado
- Preço total somado (âncora): Montserrat Black 48-60pt amarelo
- Preço final da oferta: Montserrat Black condensed 72-90pt
- CTA: Montserrat Bold 28pt

**Iluminação dos cards:** cards empilhados verticalmente à direita, cada um com leve elevação (sombra 45°, blur 16px, preto 20%). Bônus principal (topo) tem selo dourado com brilho. Ícones minimalistas à esquerda de cada card indicando o tipo (livro, planilha, chat, certificado).

**Fundo:** gradient roxo-azul com **4% noise** + elementos sutis (confete dourado, partículas pequenas) para dar festividade. Opcional: raios de luz difusos saindo da área do preço final.

**Saturação:** fundo dessaturado; cards em branco-puro (pop); preço total em amarelo máximo; preço final dourado ou branco.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline no topo em 2 linhas ("TUDO ISSO INCLUSO / NO PROTOCOLO 55+")
2. Lista vertical de 4 cards de bônus à esquerda (cada card: ícone + nome do bônus + preço individual riscado)
3. À direita-centro: bloco âncora com soma dos preços ("VALOR TOTAL: R$ 1.289") em amarelo gigante
4. Logo abaixo do bloco âncora: "POR APENAS R$ 297" em branco/dourado dominante
5. CTA full-width na base
6. Selo circular "OFERTA COMPLETA" rotacionado -8° no canto superior-direito

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: headline centralizada
- 12-65%: stack vertical de 4 cards de bônus (espaçados, cada um visível)
- 65-80%: valor total riscado + preço final dominante em amarelo/dourado
- 80-90%: CTA full-width

**16:9:** NÃO SUPORTADO. Lista vertical de cards não cabe em wide sem perder legibilidade. Para 16:9 use F131 (Bundle Value Stack horizontal).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium Bonus / Stacked Value ad in {ASPECT_RATIO} aspect ratio for {COURSE_NAME}.

COMPOSITION (horizontal layout):
- Background: diagonal gradient from {BG_PRIMARY} to graphite {BG_SECONDARY} with 4% film grain and faint gold confetti particles scattered subtly
- Top-center: headline "{AD_HEADLINE}" in white bold uppercase Montserrat Bold, 2 lines max
- Left 55% width: vertical stack of 4 white bonus cards {BONUS_CARDS_DESCRIPTION}, each card with subtle gold-tinted border, rounded corners, small left icon (book, spreadsheet, chat, certificate), bonus name in Inter Bold, individual price struck through in {TEXT_MUTED}, drop shadow at 45 degrees 20% opacity 16px blur per card
- Top bonus card has a small {BG_PRIMARY_2} "BÔNUS EXCLUSIVO" ribbon
- Right 45%: anchor value block reading "VALOR TOTAL: {TOTAL_STACKED_VALUE}" in massive {TEXT_MUTED_2} Montserrat Black 48-60pt with diagonal strike-through
- Directly below: final price "POR APENAS {FINAL_PRICE}" in white or gold Montserrat Black condensed 72-90pt
- Top-right corner: circular badge "OFERTA COMPLETA" rotated -8 degrees, gold background with navy text
- Bottom strip: full-width {CTA_BG} rectangular CTA button with white bold uppercase text "{CTA_TEXT}"
- Bottom-left: small course logo at 8% width

STYLE:
- Premium launch aesthetic, high-perceived-value feel, celebratory but trustworthy
- All text solid flat colors with correct spelling mandatory
- Only cards have subtle depth shadows — all UI elements flat vector
- Purple depth + gold accents + yellow anchor value = irresistible-offer visual code
- Scroll-stopping at 200px thumbnail height
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Final price
2. Total stacked value (anchor)
3. Headline
4. Bonus cards
5. CTA
6. Offer badge

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 12%: headline "{AD_HEADLINE}" centered white uppercase
- Middle (12-65%): 4 bonus cards stacked vertically, full width, spaced evenly
- Middle-lower (65-80%): total stacked value "{TOTAL_STACKED_VALUE}" struck-through in yellow + final price "{FINAL_PRICE}" dominant in white or gold
- Bottom (80-90%): full-width coral CTA button

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `COURSE_NAME` | sim | — | `"Protocolo 55+ Douravita"` |
| `AD_HEADLINE` | sim | — | `"TUDO ISSO INCLUSO\nNO PROTOCOLO 55+"` |
| `BONUS_CARDS_DESCRIPTION` | sim | — | `"card1 E-book Receitas Pós-55 R$197 / card2 Planilha de Carga Semanal R$297 / card3 Comunidade VIP Privada R$497 / card4 Mentoria em Grupo R$298"` |
| `TOTAL_STACKED_VALUE` | sim | — | `"R$ 1.289"` |
| `FINAL_PRICE` | sim | — | `"R$ 297"` |
| `CTA_TEXT` | sim | `"QUERO TUDO ISSO"` | `"GARANTIR OFERTA COMPLETA"` |
| `TONE` | sim | `"abundance-celebratory"` | `"abundance-celebratory"` / `"premium-irresistible"` / `"urgent"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_CATEGORY` | sim | `"online-course"` | `"online-course"` / `"bundle"` / `"coaching"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"launch-hype"` / `"celebratory"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` / `"€"` |
| `BONUS_1_NAME` | sim | — | `"E-book Receitas Pós-55"` |
| `BONUS_1_PRICE` | sim | — | `"R$ 197"` |
| `BONUS_2_NAME` | sim | — | `"Planilha Carga Semanal"` |
| `BONUS_2_PRICE` | sim | — | `"R$ 297"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (stacking puro):**
```
Faz a conta:

✅ Curso Protocolo 55+ (R$ 997)
✅ E-book 30 Receitas Pós-55 (R$ 197)
✅ Planilha de Carga Semanal (R$ 297)
✅ Comunidade VIP no Telegram (R$ 497)
✅ Mentoria Mensal em Grupo (R$ 298)

Valor total: R$ 1.289.
Nessa semana: R$ 297, tudo incluso.

👆 Garantir
```

**Primary Text — Variação B (direta + escassez):**
```
R$ 1.289 em conteúdo. Você leva por R$ 297.

A oferta completa (curso + e-book + planilha + comunidade + mentoria) só fica assim até domingo.

Depois volta separado, preço cheio.
```

**Primary Text — Variação C (narrativa de valor):**
```
Um curso sozinho não basta pra quem tem 55+ e quer resultado.

Por isso o Protocolo vem com planilha de carga, receitas prontas, comunidade ativa e mentoria mensal — R$ 1.289 de conteúdo real.

Até domingo, tudo isso por R$ 297.
```

**Título do anúncio (headline):**
- A: `R$ 1.289 em bônus por R$ 297`
- B: `Oferta completa até domingo`
- C: `Curso + 4 bônus inclusos`

## Variações A/B do Formato

1. **V1 — Cards em Grid 2x2:** troque a lista vertical por grid 2x2 de cards quadrados, cada um com ícone maior. Bom para 1:1 square placements. Mais moderno, menos "infoproduto clássico".
2. **V2 — Paleta Clean Premium:** troque roxo+dourado por off-white #F8F5EE + grafite #0F172A + verde-esmeralda #059669. Percepção menos "hype lançamento", mais "curadoria boutique" — para público 45+ mais cético com estética gritante.
3. **V3 — Sem Preços Individuais, Só Soma:** remova os riscos individuais, mantenha só a soma total em amarelo + preço final. Versão mais limpa para audiência que já conhece a estrutura da oferta (retargeting hot).

## Compliance (BR)

- **CDC + Art. 37:** preços individuais dos bônus devem ser valores efetivamente praticados/ofertáveis se comprados separadamente. Valores inflados artificialmente = propaganda enganosa (CDC art. 37).
- **Meta Ads:** stacking agressivo com 5+ preços riscados e descontos >70% pode ser reprovado como "scam-like". Manter desconto efetivo ≤60% para aprovação estável.
- **Saúde 55+ (Douravita):** bônus como "e-book de receitas" não podem prometer emagrecimento, cura ou reversão clínica na imagem. Nomes funcionais ("receitas pós-55", "planilha de carga"), não promessa.

## Export Specs

- Formato: PNG (preferido para cards com bordas nítidas) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F342-{oferta-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- Disclaimer "*preços individuais praticados antes do combo" em 10pt
- Logo alta-resolução no rodapé
- Countdown dinâmico (se usado em landing)
- URL / short link
- Selos regulatórios

## Erros Comuns

1. **Soma artificial gigante:** preços individuais óbvio inflados ("R$ 4.997 por uma planilha") queimam credibilidade mais do que ajudam. Ancoragem precisa ser crível.
2. **Mais de 5 bônus no mesmo frame:** vira poluição visual — cérebro desiste de ler. Máximo 4 cards; se tiver mais, agrupar ("COMUNIDADE + MENTORIA" em um só).
3. **Preço final pequeno comparado à soma:** o preço final TEM que ser o maior número visível depois da soma riscada. Se não, perde o impacto da pechincha.
