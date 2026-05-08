---
id: F135
template_version: 2.0
name: Competitor Comparison Card
category: E-Commerce & DTC
subcategory: Comparativos & Prova
industry: multi
ad_type: static
angles:
- comparison
- autoridade
- vantagem-competitiva
- conversao
funnel_stages:
- mofu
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
- retargeting
- mid-funnel
- prova-social
avoid_for:
- premium-luxo
- cold-audience
- brand-awareness-institucional
event_tags: []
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — comparação direta viola política editorial
  - id: taboola_feed_square
    reason: Native — tom competitivo é reprovado
  - id: taboola_midarticle
    reason: Native — comparação é interpretada como ad agressivo
  - id: yt_masthead
    reason: 16:9 wide não comporta a tabela lado-a-lado
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para duas colunas legíveis
  - id: gdn_mobile_banner
    reason: 320x50 — impossível comparar dois produtos
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — tabelas viram borrão ilegível
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  TEXT_PRIMARY: '#1A1A2E'
  BORDER: '#E5E7EB'
  BG_PRIMARY_2: '#D1FAE5'
  BG_SECONDARY: '#065F46'
  BG_PRIMARY_3: '#F3F4F6'
  BG_SECONDARY_2: '#6B7280'
  ACCENT: '#10B981'
  ACCENT_2: '#9CA3AF'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
---

# Competitor Comparison Card

Anúncio estático que coloca o produto da marca lado a lado com um concorrente popular, destacando vantagens mensuráveis em cada linha. Usar para consumidores em consideração ativa que já pesquisam comparações, quando a marca tem diferencial objetivo e quer acelerar a decisão.

## Psicologia

- **Redução de esforço cognitivo:** comparativo pronto elimina a pesquisa mental — o cérebro adota a conclusão visual antes de racionalizar.
- **Efeito contraste:** colocar a opção B (concorrente) com faltas visíveis faz a opção A (marca) parecer desproporcionalmente superior.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white limpo (#F8F9FA) ou azul escuro institucional (#1A1A2E)
- Coluna da marca (vencedora): fundo verde-água claro (#D1FAE5) com headings (#065F46)
- Coluna concorrente: fundo cinza neutro (#F3F4F6) com headings (#6B7280)
- Checkmarks marca: verde (#10B981)
- X concorrente: cinza médio (#9CA3AF) ou vermelho suave (#EF4444)
- CTA: vermelho-rosa (#E94560) com texto branco

**Tipografia:**
- Headline: Montserrat Bold 42pt caixa alta
- Nomes das colunas: Montserrat SemiBold 28pt
- Linhas comparativas: Open Sans Regular 20pt
- CTA: Montserrat Bold 22pt caixa alta

**Iluminação do produto:** key light suave a 45° do topo-esquerda, luz **soft** difusa para parecer catálogo profissional. Drop shadow sob os produtos: ângulo 45°, blur 15px, opacidade 20%.

**Fundo:** cor sólida chapada com 3% noise grain para evitar banding. Linha divisória vertical central 2px cinza claro (#E5E7EB).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline topo centralizado em 1-2 linhas (max 8 palavras): "{HEADLINE_COMPARISON}"
2. Linha divisória central vertical separa duas colunas iguais
3. Coluna esquerda (marca): logo/produto {BRAND_PRODUCT} no topo, nome "{BRAND_NAME}" em SemiBold, fundo verde-água
4. Coluna direita (concorrente): silhueta genérica ou rótulo desfocado de "{COMPETITOR_LABEL}", fundo cinza neutro
5. 4-6 linhas comparativas horizontais com: critério à esquerda (preço, pureza, dosagem, garantia) + check verde na coluna marca + X cinza na coluna concorrente
6. CTA retangular base: "{CTA_TEXT}" em vermelho-rosa

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: Headline compacto
- 10-25%: Duas mini-colunas com logos/produtos lado a lado
- 25-85%: Linhas comparativas empilhadas verticalmente (ainda duas colunas estreitas, cada linha ocupa full width com critério acima e checks abaixo)
- 85-95%: CTA full-width

**16:9:** NÃO SUPORTADO. Formato comparativo exige duas colunas verticais com altura suficiente para 4-6 linhas; em wide a tabela fica achatada e ilegível. Para wide, usar F136 (Side-by-Side Banner).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a professional side-by-side Competitor Comparison Card ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal split layout):
- Background: clean {BG_PRIMARY} with very subtle 3% grain, no banding
- Top 12%: Headline "{HEADLINE_COMPARISON}" centered in Montserrat Bold uppercase, {TEXT_PRIMARY}, maximum 8 words across 1-2 lines
- Central vertical divider line, 2px, {BORDER}, full height
- Left column (50% width): pale mint background {BG_PRIMARY_2} with rounded corners, label "{BRAND_NAME}" at top in SemiBold 28pt {BG_SECONDARY}, hero shot of {BRAND_PRODUCT_VISUAL} centered, soft studio key light from top-left at 45 degrees, drop shadow beneath at 45 degrees with 20% opacity and 15px blur
- Right column (50% width): neutral gray background {BG_PRIMARY_3} with rounded corners, label "{COMPETITOR_LABEL}" at top in SemiBold 28pt {BG_SECONDARY_2}, generic silhouetted product placeholder, desaturated, flatter lighting
- Middle section (below products): 4 to 6 horizontal comparison rows, each row showing a criterion label "{CRITERIA_1}" through "{CRITERIA_6}" centered across both columns, with a green checkmark icon {ACCENT} on the brand side and a gray X icon {ACCENT_2} on the competitor side
- Bottom 10%: rectangular CTA button in {CTA_BG} with white bold text "{CTA_TEXT}", clean typography only

STYLE:
- Clean editorial infographic design, high legibility at thumbnail scale
- Flat UI elements with solid colors, only the product photos have photographic lighting
- All text elements must have correct spelling mandatory
- Mobile-first contrast, heavy use of whitespace
- Premium catalog-page aesthetic, no stock-photo feel
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Two column labels
3. Brand product hero
4. Comparison rows (top 3 first)
5. CTA
6. Competitor product silhouette

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 10%: Headline centered, Montserrat Bold uppercase, smaller but still dominant
- 10-25%: two mini-columns side by side with brand logo/product on left (mint bg) and competitor silhouette on right (gray bg)
- 25-85%: stacked horizontal comparison rows, each full width with criterion label centered and mint-vs-gray halves below showing checkmark vs X
- 85-95%: full-width CTA button red-pink with white text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"DOURAVITA"` |
| `BRAND_PRODUCT_VISUAL` | sim | — | `"matte-black jar with gold foil label reading CREATINA DOURAVITA 300g, premium supplement"` |
| `COMPETITOR_LABEL` | sim | `"OUTRAS MARCAS"` | `"MARCA COMUM"` / `"GENERIC BRAND"` |
| `HEADLINE_COMPARISON` | sim | — | `"POR QUE A DOURAVITA\nGANHA NA PRÁTICA"` |
| `CRITERIA_1` | sim | — | `"PUREZA TESTADA EM LABORATÓRIO"` |
| `CRITERIA_2` | sim | — | `"300G — 90 DIAS DE USO"` |
| `CRITERIA_3` | sim | — | `"FRETE GRÁTIS ACIMA R$99"` |
| `CRITERIA_4` | não | — | `"GARANTIA 30 DIAS"` |
| `CRITERIA_5` | não | — | `"SEM ADITIVOS ARTIFICIAIS"` |
| `CRITERIA_6` | não | — | `"SAC POR WHATSAPP"` |
| `CTA_TEXT` | sim | `"COMPARAR E COMPRAR"` | `"VER TABELA COMPLETA"` |
| `TONE` | sim | `"neutral-authoritative"` | `"neutral-authoritative"` / `"aggressive"` / `"friendly"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` / `"retro"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (racional + objetiva):**
```
Comparamos a Creatina Douravita com as 3 marcas mais vendidas do mercado.

O resultado? 5 pontos onde a Douravita ganha — incluindo pureza testada em laboratório independente e preço por dose 20% menor.

Confere a tabela e tira sua conclusão.
```

**Primary Text — Variação B (autoridade + leve provocação):**
```
Não é toda creatina que entrega o que promete no rótulo.

A gente testou. Colocou a Douravita lado a lado com as líderes de mercado. Em 5 de 5 critérios objetivos, a Douravita venceu.

Veja o comparativo antes da próxima compra.
```

**Primary Text — Variação C (direta + social):**
```
Por que mais de 12 mil pessoas trocaram a creatina antiga pela Douravita?

Porque quando você compara critério por critério — pureza, rendimento, preço, atendimento — a conta fecha diferente.

Passa a tabela.
```

**Título do anúncio (headline):**
- A: `Comparamos lado a lado`
- B: `Douravita vs. outras marcas`
- C: `5 critérios, 1 vencedora`

## Variações A/B do Formato

1. **V1 — Dark Institucional:** fundo #1A1A2E, coluna marca em azul noturno com destaques dourados (#F59E0B), concorrente em cinza escuro. Percebido como "corporativo/autoritário", ideal para produtos premium ou B2B.
2. **V2 — Tabela Numérica:** substituir checks/X por números diretos (ex: "99,5% pureza" vs "90% pureza"). Mais racional, CTR menor mas conversão maior em audiência educada.
3. **V3 — Versus Badge Central:** adicionar círculo "VS" vermelho no centro do divisor vertical, rotacionado -5°. Traz energia esportiva, funciona melhor para público mais jovem ou mid-funnel frio.

## Compliance (BR)

- **CDC Art. 32 e Lei 4.680/65 (publicidade comparativa):** comparação só é legal se baseada em dados verificáveis, objetivos e verdadeiros. Evitar mencionar marca concorrente pelo nome ou logo — usar "outras marcas" / silhueta genérica.
- **Meta Ads:** política de comparação direta com concorrente nomeado pode levar à reprovação. Manter "COMPETITOR_LABEL" genérico.
- **Produto saúde (Douravita):** critérios comparativos não podem sugerir superioridade terapêutica (cura, tratamento). Limitar a atributos do produto: dosagem, pureza, preço, rendimento, garantia.

## Export Specs

- Formato: PNG (preferido para texto nítido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F135-{brand-slug}-vs-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicionar em overlay via Figma/Canva:
- Seta/ícone do botão CTA (modelo desalinha 50% das vezes)
- Logo oficial da marca em miniatura no rodapé
- Disclaimer de metodologia em fonte pequena ("*critérios verificados em lab Y")
- URL / short link
- Selos regulatórios (ANVISA, certificações)
- QR code

## Erros Comuns

1. **Nomear o concorrente:** citar marca X pelo nome viola Meta Ads Policy e expõe a marca a ação judicial (concorrência desleal). Sempre usar rótulo genérico.
2. **Critérios subjetivos:** "mais gostoso", "melhor textura" não convencem e abrem flanco para ação. Usar apenas atributos mensuráveis (gramas, %, dias, preço).
3. **Coluna concorrente ausente ou vazia:** se a coluna fica só com X sem nenhuma informação, parece chantagem. Deixar 1-2 checks na coluna do concorrente (criterios neutros) para o comparativo parecer honesto.
