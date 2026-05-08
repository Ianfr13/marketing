---
id: F349
template_version: 2.0
name: Payment Plan / Parcelamento
category: EdTech, Courses & Coaching
subcategory: Price Structuring & Financing
industry: education
ad_type: static
angles:
- ancoragem-preco
- acessibilidade
- conversao
- objeção-preco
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
- objecao-preco
- high-ticket
- retargeting
avoid_for:
- premium-luxo
- b2b-enterprise
- cold-audience
event_tags:
- back-to-school
- launch
- year-end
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
    reason: Native — card de parcelamento é agressivo demais para editorial
  - id: taboola_feed_square
    reason: Native — preço parcelado parece retail, viola native content
  - id: taboola_midarticle
    reason: Native — hierarquia de valor quebra fluxo de leitura
  - id: yt_masthead
    reason: 16:9 — parcela gigante perde ancoragem em wide, preferir F125
  - id: gdn_leaderboard
    reason: 728x90 — não cabe valor de parcela + total + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para número do parcelamento
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res — preço parcelado fica ilegível
template_color_defaults:
  BG_PRIMARY: '#0B1120'
  BG_SECONDARY: '#F5F1E8'
  ACCENT: '#FACC15'
  ACCENT_2: '#10B981'
  TEXT_MUTED: '#9CA3AF'
  BADGE_TEXT: '#000000'
  CTA_BG: '#10B981'
  CTA_TEXT: '#FACC15'
---

# Payment Plan / Parcelamento

Anúncio estático que transforma ticket alto em mensalidade pequena — valor da parcela GIGANTE em destaque, total em letra menor, número de vezes ao lado. Usar para high-ticket (cursos, coaching, infoprodutos R$ 500+) quando a objeção principal é preço de entrada.

## Psicologia

- **Ancoragem invertida:** o cérebro ancora no menor número visível; R$ 29,70/mês parece acessível mesmo que o total seja R$ 297.
- **Redução de fricção cognitiva:** parcelamento em destaque remove a barreira "não tenho esse valor agora" antes que ela se forme.

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul marinho profundo (#0B1120) ou creme institucional (#F5F1E8) — posição premium-accessível
- Valor da parcela: branco puro (#FFFFFF) ou verde confiança (#10B981) se fundo escuro
- Número de vezes ("12x"): amarelo highlight (#FACC15) sobre faixa estreita
- Total final: cinza médio (#9CA3AF), tipografia regular, 35% do tamanho da parcela
- CTA: verde (#10B981) ou amarelo (#FACC15) sólido com texto preto

**Tipografia:**
- Parcela (ex.: "12x R$ 29"): sans-serif ultra-bold Montserrat Black ou Anton — maior elemento
- "12x" sempre em destaque tipográfico acima/ao lado do valor
- Headline: Montserrat SemiBold caixa alta, 2 linhas máx
- Body/CTA: Inter SemiBold

**Iluminação do produto/mockup:** quando há mockup de curso (laptop/celular com tela), key light a 45° topo-esquerda, luz soft para aparência de produto digital polido. Drop shadow 30° blur 15px opacidade 20%.

**Fundo:** sólido com 3% noise leve para evitar banding. Pode conter linhas geométricas finas de destaque em diagonal (tom 10% mais claro que o base).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline topo (15% da altura): "APRENDA [SKILL] EM [TEMPO]"
2. Mockup do produto à esquerda (35% da largura) — laptop/celular com tela do curso
3. Bloco de preço à direita: "12x" pequeno em amarelo sobre o valor "R$ 29" GIGANTE (ocupa 30% da altura)
4. Linha abaixo do preço: "ou R$ 297 à vista" em cinza pequeno, tachado leve opcional
5. Selo pequeno top-right: "SEM JUROS" ou "SEM CARTÃO"
6. CTA retangular base: "QUERO COMEÇAR"
7. Safe zone inferior: "*condições nas regras da oferta"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Top 15%: Headline centralizado
- 15-45%: Mockup do produto centralizado e ampliado
- 45-75%: Stack vertical do preço — "12x" topo / "R$ 29" GIGANTE centro / "ou R$ 297 à vista" base
- 75-85%: CTA full-width
- 85-95%: Selo "SEM JUROS" em faixa fina

**16:9:** NÃO SUPORTADO. O valor da parcela dominante quebra em layout wide. Usar F352 (Comparison) ou F125 para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean high-trust Payment Plan ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, a {PRODUCT_CATEGORY}.

COMPOSITION (horizontal layout):
- Background: solid {BACKGROUND_COLOR} ({BG_PRIMARY} deep navy OR {BG_SECONDARY} institutional cream), with subtle 3% noise texture, thin diagonal accent lines in a 10% lighter tone
- Top 15% area: headline "{HEADLINE}" in {HEADLINE_COLOR} bold uppercase, Montserrat SemiBold style, max 2 lines
- Left 35% width: polished mockup of {PRODUCT_HERO_VISUAL} (modern laptop or smartphone showing course dashboard screen), studio lighting from top-left at 45 degrees, soft specular highlights, drop shadow beneath at 30 degrees with 20% opacity
- Right-center: massive price block — small "{INSTALLMENTS}x" label in {ACCENT}, then large "{CURRENCY_SYMBOL}{INSTALLMENT_VALUE}" in ultra-bold white or {ACCENT_2} occupying 30% of image height, solid flat typography
- Just below installment price: thin line "{FULL_PRICE_LABEL} {CURRENCY_SYMBOL}{FULL_PRICE}" in {TEXT_MUTED}, 35% smaller
- Top-right corner: small pill badge "{INTEREST_BADGE}" (SEM JUROS / NO INTEREST) in yellow with {BADGE_TEXT} text
- Bottom center: CTA button "{CTA_TEXT}" in {CTA_BG} or {CTA_TEXT} background with black bold text, rectangular with rounded corners
- Safe zone bottom: tiny compliance text "{COMPLIANCE_LINE}" in 10% opacity

STYLE:
- Trust-first commercial design, editorial polish, premium-accessible feel
- All text elements solid flat colors, correct spelling mandatory
- Only the product mockup has photographic lighting — all UI elements are flat
- Scroll-stopping: installment number readable at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Installment price (12x R$29)
2. Headline
3. Product mockup
4. CTA button
5. Full price line
6. Compliance text (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 10-20%: Headline "{HEADLINE}" centered white bold uppercase
- 20-45%: Product mockup enlarged and centered
- 45-75%: Installment price stack — "{INSTALLMENTS}x" top in yellow, "{CURRENCY_SYMBOL}{INSTALLMENT_VALUE}" giant center, "{FULL_PRICE_LABEL} {CURRENCY_SYMBOL}{FULL_PRICE}" below in gray
- 75-88%: CTA full-width
- 88-95%: SEM JUROS pill badge

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Curso Longevidade 55+ Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"modern laptop showing course dashboard with video thumbnails and progress bar"` |
| `PRODUCT_CATEGORY` | sim | `"digital-course"` | `"digital-course"` / `"coaching"` / `"ebook"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` / `"institutional"` |
| `INSTALLMENTS` | sim | — | `"12"` |
| `INSTALLMENT_VALUE` | sim | — | `"29"` |
| `FULL_PRICE` | sim | — | `"297"` |
| `FULL_PRICE_LABEL` | sim | `"ou à vista"` | `"ou R$ X à vista"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `HEADLINE` | sim | — | `"APRENDA LONGEVIDADE\nEM 8 SEMANAS"` |
| `INTEREST_BADGE` | sim | `"SEM JUROS"` | `"SEM JUROS"` / `"NO INTEREST"` / `"PIX GRÁTIS"` |
| `BACKGROUND_COLOR` | sim | `"#0B1120"` | `"#0B1120"` / `"#F5F1E8"` |
| `HEADLINE_COLOR` | sim | `"#FFFFFF"` | `"#FFFFFF"` / `"#0B1120"` |
| `CTA_TEXT` | não | `"QUERO COMEÇAR"` | `"GARANTIR VAGA"` |
| `COMPLIANCE_LINE` | não | — | `"condições nas regras da oferta"` |
| `TONE` | sim | `"trustworthy"` | `"trustworthy"` / `"aspirational"` / `"direct"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (acessibilidade):**
```
Menos que um lanche por semana.

12x de R$ 29 sem juros para transformar sua rotina depois dos 55.

8 semanas. 24 aulas. Acesso vitalício.
Link na bio.
```

**Primary Text — Variação B (ancoragem + prova):**
```
R$ 297 à vista OU 12x R$ 29 sem juros.

Mesmo curso que mais de 1.200 alunos já usaram para recuperar energia, sono e disposição depois dos 55.

Vagas limitadas nesta condição.
```

**Primary Text — Variação C (direta):**
```
R$ 29 por mês. Pronto.

Se cabe num café por semana, cabe no orçamento.
Vem conhecer o curso que está bombando na comunidade Douravita.
```

**Título do anúncio (headline):**
- A: `12x R$ 29 sem juros`
- B: `Curso completo por R$ 29/mês`
- C: `Parcele em 12x sem juros`

## Variações A/B do Formato

1. **V1 — Fundo Creme Institucional:** troque #0B1120 por #F5F1E8; texto da parcela em verde escuro (#064E3B). Percebido como mais confiável/institucional — ideal para público 55+ ou ticket acima de R$ 1.500.
2. **V2 — Parcela Circular:** envolva o valor da parcela num círculo sólido amarelo (#FACC15). Mais memorável, testa bem em retargeting.
3. **V3 — Comparação Café:** adicione ícone pequeno de xícara de café ao lado da parcela com texto "MENOS QUE 1 CAFÉ/DIA". Forte para reduzir objeção de preço em audiência fria-morna.

## Compliance (BR)

- **CDC Art. 52:** obrigatório exibir preço total, número e valor de cada parcela, eventuais juros e acréscimos. "SEM JUROS" só pode ser usado se realmente for; caso contrário, declarar CET.
- **Meta Ads:** política de produtos financeiros exige clareza em parcelamento. Evitar promessas como "aprovação garantida" ou "sem análise".
- **Educação/Infoproduto:** evite garantias absolutas de resultado ("você vai ganhar X") — preferir linguagem de processo ("você aprende a X").

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F349-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Ícone/seta do botão CTA (gera torto)
- QR code
- Logo da marca em miniatura (rodapé)
- Termos legais em fonte pequena (CET, condições detalhadas)
- URL / short link
- Selos de pagamento (Visa, Master, Pix) — adicionar em overlay

## Erros Comuns

1. **Valor total maior que a parcela:** se "R$ 297" ficar visualmente dominante, a ancoragem inverte e o preço parece caro. Total deve ser ≤ 35% do tamanho da parcela.
2. **Esquecer "SEM JUROS":** sem esse selo, o cérebro assume juros embutidos e a percepção de acessibilidade cai ~30%.
3. **CTA genérico tipo "Saiba mais":** formato é MOFU-BOFU, CTA precisa ser de ação ("Quero Começar", "Garantir Vaga"). "Saiba mais" queima o frame de decisão.
