---
id: F136
template_version: 2.0
name: Size/Fit Guide Card
category: E-Commerce & DTC
subcategory: Reducao de Atrito
industry: multi
ad_type: static
angles:
- reducao-friccao
- conversao
- confianca
- educacional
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
- retargeting
- reducao-devolucao
- moda
- calcado
avoid_for:
- brand-awareness
- cold-audience
- produtos-unica-versao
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
    reason: Native — tabela tecnica reprovada como conteudo editorial
  - id: taboola_feed_square
    reason: Native — densidade de dados violates native style
  - id: taboola_midarticle
    reason: Native — tabela de medidas parece catalogo, nao artigo
  - id: yt_masthead
    reason: 16:9 wide distorce tabela vertical
  - id: gdn_leaderboard
    reason: 728x90 — sem espaco para tabela legivel
  - id: gdn_mobile_banner
    reason: 320x50 — impossivel ler medidas
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — tabela fica borrao
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  TEXT_PRIMARY: '#1A1A2E'
  BORDER: '#9CA3AF'
  BORDER_2: '#F3F4F6'
  BADGE_BG: '#F59E0B'
  TEXT_MUTED: '#6B7280'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
---

# Size/Fit Guide Card

Anuncio estatico que embute uma mini tabela de tamanhos, medidas ou dosagem direto no criativo, eliminando a principal duvida pre-compra. Usar para moda, calcado, suplementos com doses variadas, eletronicos com variantes ou qualquer categoria onde "sera que serve pra mim?" trava a conversao.

## Psicologia

- **Reducao de incerteza:** a duvida sobre tamanho/dose e uma das 3 maiores causas de abandono de carrinho — responder na imagem mata a friccao antes do clique.
- **Autoridade tecnica:** tabela com numeros exatos sinaliza que a marca conhece o produto a fundo, aumentando confianca mesmo sem leitura detalhada.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white neutro (#F8F9FA) ou creme (#FDFCF8)
- Headings: azul escuro (#1A1A2E)
- Linhas de tabela: cinza claro (#E5E7EB)
- Celulas alternadas: branco (#FFFFFF) e cinza-gelo (#F3F4F6)
- Destaque de recomendacao: amarelo-mostarda (#F59E0B) ou verde-oliva (#65A30D)
- CTA: preto solido (#000000) com texto branco

**Tipografia:**
- Headline: Montserrat Bold 38pt caixa alta
- Cabecalho de tabela: Montserrat SemiBold 22pt
- Celulas numericas: Roboto Mono 24pt (mono para alinhamento limpo)
- CTA: Montserrat Bold 20pt

**Iluminacao do produto:** key light soft a 45° do topo-esquerda, luz difusa editorial. Specular muito sutil. Drop shadow: angulo 45°, blur 15px, opacidade 18%.

**Fundo:** cor solida com 3% noise para evitar banding. Tabela tem borda externa 1.5px cinza medio (#9CA3AF).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline topo centralizado (max 7 palavras): "{HEADLINE_SIZE}"
2. Produto hero canto esquerdo-centro (35% largura), levemente angulado
3. Tabela de tamanhos a direita (55% largura) com 4-5 linhas: cabecalho + tamanhos/doses/medidas
4. Linha recomendada destacada com fundo amarelo-mostarda e indicador "RECOMENDADO" lateral
5. Microcopy abaixo da tabela (max 10 palavras): "{FIT_DISCLAIMER}"
6. CTA retangular base: "{CTA_TEXT}"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: Headline centralizado
- 15-45%: Produto hero centralizado, maior
- 45-85%: Tabela empilhada (largura total), cada linha mais alta para legibilidade mobile
- 85-95%: CTA full-width

**16:9:** NAO SUPORTADO. Tabela vertical perde hierarquia em wide. Usar F138 (Product Specs Wide Banner) para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a professional Size/Fit Guide Card ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: clean {BG_PRIMARY} with subtle 3% film grain, no banding
- Top 15%: Headline "{HEADLINE_SIZE}" centered in Montserrat Bold uppercase, {TEXT_PRIMARY}, maximum 7 words across 1-2 lines
- Left 35%: hero shot of {PRODUCT_HERO_VISUAL}, soft studio key light from top-left at 45 degrees, editorial catalog lighting, drop shadow beneath at 45 degrees with 18% opacity and 15px blur, product slightly angled
- Right 55%: clean tabular layout with {ROW_COUNT} rows and 3 columns, outer border 1.5px {BORDER}, alternating row backgrounds white and {BORDER_2}
- Table header row: Montserrat SemiBold 22pt dark navy, columns labeled "{COL_1_LABEL}", "{COL_2_LABEL}", "{COL_3_LABEL}"
- Table data rows: Roboto Mono 24pt for numbers, aligned left in first column, centered in others
- One highlighted row with solid yellow-mustard background {BADGE_BG}, white bold text, plus a small "{RECOMMENDED_TAG}" badge on the right edge of that row
- Below table: one-line microcopy "{FIT_DISCLAIMER}" in Open Sans 16pt {TEXT_MUTED}
- Bottom 12%: solid {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}", clean typography only

STYLE:
- Clean editorial catalog design, technical yet approachable
- Flat UI elements for the table, only the hero product has photographic lighting
- High legibility at thumbnail scale, all text with correct spelling mandatory
- Premium retail feel, no stock-photo aesthetic
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Product hero
3. Table with highlighted recommended row
4. CTA
5. Fit disclaimer

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 15%: Headline centered, Montserrat Bold uppercase
- 15-45%: Product hero centered and enlarged with same lighting specs
- 45-85%: Table full-width stacked, taller rows for mobile legibility, recommended row still highlighted in yellow-mustard
- 85-95%: Full-width CTA button black with white text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar with gold foil label, supplement"` |
| `HEADLINE_SIZE` | sim | — | `"QUAL DOSE É PRA VOCÊ?"` |
| `COL_1_LABEL` | sim | — | `"PERFIL"` |
| `COL_2_LABEL` | sim | — | `"DOSE DIÁRIA"` |
| `COL_3_LABEL` | sim | — | `"DURAÇÃO"` |
| `ROW_COUNT` | sim | `"4"` | `"4"` / `"5"` / `"6"` |
| `RECOMMENDED_TAG` | sim | `"MAIS INDICADA"` | `"RECOMENDADO"` / `"BEST SELLER"` |
| `FIT_DISCLAIMER` | nao | `"*consulte profissional de saude"` | `"*tabela referencial — individual pode variar"` |
| `CTA_TEXT` | sim | `"VER TODOS OS TAMANHOS"` | `"COMPRAR AGORA"` |
| `TONE` | sim | `"technical-approachable"` | `"technical-approachable"` / `"friendly"` / `"authoritative"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (educativa):**
```
A dose certa de creatina nao e "uma colher igual pra todo mundo".

Montamos uma mini-tabela por perfil de uso: iniciante, rotina leve, treino pesado e preparo para prova.

Ve qual linha e a sua — e escolhe o pote que rende ate 90 dias.
```

**Primary Text — Variação B (direta):**
```
3g, 5g ou 10g por dia?

Depende do seu objetivo. A tabela no anuncio resolve em 5 segundos.

Creatina Douravita 300g com frete gratis acima de R$99.
```

**Primary Text — Variação C (social):**
```
"Quanto eu tomo?" — a pergunta que mais recebemos.

Resposta rapida na imagem. Tabela de dose por perfil, feita em parceria com nossa nutricionista.

Salva esse post e compartilha com quem precisa.
```

**Título do anuncio (headline):**
- A: `Qual dose e pra voce?`
- B: `Tabela de dose diaria`
- C: `Dose certa, resultado certo`

## Variações A/B do Formato

1. **V1 — Visual Fit Icons:** substituir texto da coluna 1 por icones (silhuetas de pessoas em atividades diferentes). Reduz texto, melhor para cold audience e publico que skimma rapido.
2. **V2 — Comparison Bars:** adicionar mini-barras horizontais coloridas ao lado da dose (verde-amarelo-vermelho gradiente). Transforma tabela numerica em visual quantitativo, CTR maior.
3. **V3 — Stories Vertical Deep:** versao 9:16 com 6+ linhas e ilustracoes ao lado de cada linha. Ideal para Stories com swipe natural, funciona como mini-guia.

## Compliance (BR)

- **CDC Art. 6 (direito a informacao clara):** tabela deve refletir informacoes verdadeiras e verificaveis. Dose/tamanho/medida errada e passivel de reclamacao.
- **Meta Ads:** aprovacao estavel se nao prometer resultado por dose. Manter descritivo tecnico, nao terapeutico.
- **Produto saude (Douravita/ANVISA):** tabela de dose nao pode prescrever tratamento. Incluir disclaimer "consulte profissional de saude" ou "referencial" e manter linguagem de uso recomendado, nao prescricao.

## Export Specs

- Formato: PNG (preferido para tabela nitida) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso max: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F136-{produto-slug}-size-guide-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo nao deve tentar gerar estes elementos — adicionar em overlay via Figma/Canva:
- Seta/icone do botao CTA
- Logo da marca em miniatura no rodape
- Disclaimer regulatorio ANVISA (fonte pequena)
- URL / short link
- QR code para tabela detalhada
- Selos de certificacao

## Erros Comuns

1. **Tabela com muitas colunas:** 4+ colunas ficam ilegiveis no mobile. Manter em 3 colunas maximo com dados essenciais.
2. **Linha recomendada sem destaque:** sem fundo colorido ou badge, o usuario nao sabe qual escolher e a conversao cai. Sempre destacar uma linha.
3. **Numeros sem unidade:** "5" vs "5g" muda percepcao. Sempre incluir unidade (g, cm, dias, kg) em todas as celulas numericas.
