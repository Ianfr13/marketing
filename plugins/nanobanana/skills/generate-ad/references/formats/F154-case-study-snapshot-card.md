---
id: F154
template_version: 2.0
name: Case Study Snapshot Card
category: B2B & Services
subcategory: Prova Social Quantitativa
industry: multi
ad_type: static
angles:
- prova-social
- autoridade
- resultado-real
- case
- depoimento
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- b2b
- servicos-premium
- lead-gen
- autoridade
- retargeting
avoid_for:
- impulso-puro
- cold-audience-baixa-atencao
- produtos-commodity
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
  - id: taboola_feed_square
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_midarticle
    name: Taboola Midarticle
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: ig_reels_cover
    reason: Formato racional de case, nao combina com Reels
  - id: yt_masthead
    reason: 16:9 wide achata os numeros verticalmente
  - id: gdn_leaderboard
    reason: 728x90 — sem espaco para foto + metricas
  - id: gdn_mobile_banner
    reason: 320x50 — impossivel
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — foto e numeros ficam borrados
template_color_defaults:
  BG_PRIMARY: '#FAFAFA'
  TEXT_PRIMARY: '#1E3A8A'
  BORDER: '#FFFFFF'
  BORDER_2: '#E5E7EB'
  TEXT_MUTED: '#6B7280'
  TEXT_MUTED_2: '#374151'
  ACCENT: '#059669'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
default_hero: portrait photograph of {PRODUCT_HERO_VISUAL}, editorial corporate style,
  soft studio key light from top-left at 45 degrees, subtle rim light, professional
  not selfie, rounded 12px corners or circular crop
template_text_defaults:
  BORDER: '#E5E7EB'
  BORDER_2: '#D1D5DB'
  CASE_HEADLINE: +47% NA RECOMPRA EM 90 DIAS
  CLIENT_COMPANY: São Paulo, SP
  CLIENT_NAME: Marina, 62
  CLIENT_ROLE: Cliente Douravita há 6 meses
  INDUSTRY: saúde 55+
  METRIC_1_LABEL: RECOMPRA
  METRIC_1_VALUE: +47%
  METRIC_2_LABEL: DIAS
  METRIC_2_VALUE: '90'
  METRIC_3_LABEL: SATISFAÇÃO
  METRIC_3_VALUE: 9,2/10
  METRIC_N_LABEL: EFICÁCIA
  METRIC_N_VALUE: 92%
  QUOTE: Antes eu vivia esquecendo nomes. Hoje, minhas reuniões correm soltas.
  TEXT_MUTED_2: '#9CA3AF'
---

# Case Study Snapshot Card

Anuncio estatico que condensa um case de cliente real em uma imagem: foto do cliente + logo da empresa + 2-3 metricas de resultado + quote curta. Usar para B2B, servicos premium, coaching ou qualquer categoria onde o cliente precisa ver "pessoas como eu" alcancando resultado.

## Psicologia

- **Prova social especifica:** depoimento com nome, rosto e numeros e dramaticamente mais convincente que avaliacao anonima. O cerebro trata como "testemunho" nao "propaganda".
- **Identificacao por arquetipo:** ver alguem do mesmo setor/perfil obtendo resultado dispara "se funcionou pra ele, funciona pra mim" — reduz incerteza.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white editorial (#FAFAFA) ou azul-sereno (#F1F5F9)
- Card principal: branco puro (#FFFFFF) com borda sutil (#E5E7EB)
- Headings: azul dark (#1E3A8A) ou preto (#1F2937)
- Numeros de metrica: verde (#059669) ou azul royal (#2563EB)
- Quote: cinza escuro (#374151) em italico
- Nome do cliente: preto bold
- Cargo/empresa: cinza medio (#6B7280)
- CTA: preto solido com texto branco

**Tipografia:**
- Headline (opcional): Montserrat Bold 32pt
- Numeros metricas: Montserrat Black 56pt
- Label metricas: Inter Medium 16pt caixa alta letterspaced
- Quote: Playfair Display Italic 22pt ou Inter Regular Italic 24pt
- Nome: Inter Bold 20pt
- Cargo: Inter Regular 16pt
- CTA: Montserrat Bold 20pt

**Iluminacao da foto do cliente:** retrato profissional com key light soft a 45° topo-lateral, rim light sutil. Fotografia estilo editorial corporate, nao selfie.

**Fundo:** cor solida com 3% noise. Card do case com cantos arredondados 16px e drop shadow sutil (angulo 90°, blur 20px, opacidade 12%).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline topo opcional (max 6 palavras): "{CASE_HEADLINE}"
2. Card principal central (90% largura):
   - Topo do card: logo da empresa cliente (ou placeholder) + label "CASE {INDUSTRY}"
   - Foto do cliente a esquerda (30% largura, retrato cropado)
   - Ao lado direito: quote em italico entre aspas "{QUOTE}"
   - Divisoria horizontal
   - 3 metricas em linha na parte inferior do card: "{METRIC_1_VALUE} {METRIC_1_LABEL}" | "{METRIC_2_VALUE} {METRIC_2_LABEL}" | "{METRIC_3_VALUE} {METRIC_3_LABEL}"
   - Nome + cargo abaixo da foto
3. CTA retangular base: "{CTA_TEXT}"

**9:16 (vertical — ig_stories, fb_stories):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: Headline + label "CASE"
- 10-40%: Foto do cliente em retrato vertical + nome/cargo abaixo
- 40-65%: Quote em destaque
- 65-90%: 3 metricas empilhadas verticalmente (cada uma full-width, numero grande + label)
- 90-100%: CTA full-width

**16:9:** NAO SUPORTADO. Quote + foto + metricas verticais nao cabem em wide. Para wide, usar F155 (Case Horizontal Banner).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a professional Case Study Snapshot Card ad in {ASPECT_RATIO} aspect ratio featuring {CLIENT_NAME} from {CLIENT_COMPANY}.

COMPOSITION (horizontal layout inside central card):
- Background: {BG_PRIMARY} with 3% grain, no banding
- Optional top 10%: headline "{CASE_HEADLINE}" in Montserrat Bold uppercase {TEXT_PRIMARY}, max 6 words
- Central 75% height: white card {BORDER} with 16px rounded corners, soft drop shadow at 90 degrees 12% opacity 20px blur, subtle 1px border {BORDER_2}
- Inside card top: small rounded pill label "CASE {INDUSTRY}" in dark navy letterspaced text, plus placeholder client logo slot on the right
- Inside card left (30% width): {HERO_SCENE}
- Next to photo (right of photo): client name "{CLIENT_NAME}" in Inter Bold 20pt black, role "{CLIENT_ROLE}, {CLIENT_COMPANY}" in Inter Regular 16pt {TEXT_MUTED} below
- Middle area: pull quote "{QUOTE}" in Playfair Display Italic 22pt or elegant serif italic {TEXT_MUTED_2}, between open-close quotation marks, max 3 lines
- Horizontal divider 1px light gray
- Bottom of card: three metrics displayed in a row with equal widths, each showing value "{METRIC_N_VALUE}" in Montserrat Black 56pt {ACCENT} and label "{METRIC_N_LABEL}" in Inter Medium 16pt uppercase letterspaced medium gray underneath
- Bottom 10%: {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}"

STYLE:
- Editorial B2B case study aesthetic, trustworthy and data-driven
- Photographic portrait in journalistic style, not stock photo
- Flat UI for card and metrics, high contrast typography
- All numbers formatted properly, all text with correct spelling mandatory
- Mobile-first legibility, high density of info but clean hierarchy
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Three metrics with big green numbers
2. Client portrait
3. Quote
4. Client name and role
5. Case label
6. CTA
7. Headline

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 10%: headline plus "CASE {INDUSTRY}" pill label
- 10-40%: vertical portrait of client centered, name and role below
- 40-65%: quote in italic serif, centered, between quotation marks
- 65-90%: three metrics stacked vertically, each full width with large green number and label
- 90-100%: full-width CTA

Everything else (style, palette, typography, portrait lighting) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CLIENT_NAME` | sim | — | `"Carla Mendes"` |
| `CLIENT_ROLE` | sim | — | `"Personal Trainer"` |
| `CLIENT_COMPANY` | sim | — | `"Academia Peak Fitness, SP"` |
| `INDUSTRY` | sim | — | `"FITNESS"` / `"SAAS"` / `"SERVICO"` |
| `CASE_HEADLINE` | nao | — | `"DE PLATÔ A RECORDE EM 8 SEMANAS"` |
| `QUOTE` | sim | — | `"Em 2 meses de suplementacao certa, meus alunos comecaram a quebrar recordes que pareciam impossiveis."` |
| `METRIC_1_VALUE` | sim | — | `"+18%"` |
| `METRIC_1_LABEL` | sim | — | `"CARGA MEDIA"` |
| `METRIC_2_VALUE` | sim | — | `"8 sem"` |
| `METRIC_2_LABEL` | sim | — | `"PRIMEIRO RESULTADO"` |
| `METRIC_3_VALUE` | sim | — | `"94%"` |
| `METRIC_3_LABEL` | sim | — | `"RECOMPRA"` |
| `CTA_TEXT` | sim | `"VER MAIS CASES"` | `"QUERO RESULTADO IGUAL"` |
| `TONE` | sim | `"authoritative-credible"` | `"authoritative-credible"` / `"warm-personal"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` / `"b2b-service"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (case detalhado):**
```
"Em 8 semanas, a carga media dos meus alunos subiu 18%. Constancia que eu nunca tinha visto."

Quem fala e a Carla Mendes, personal ha 12 anos em SP. A mudanca foi ela padronizar a recomendacao: Creatina Douravita pra todo aluno em ganho de forca.

Resultado: 94% recompra.
```

**Primary Text — Variação B (foco em numero):**
```
+18% de carga media. 8 semanas. 94% de recompra.

Nao e promessa de vendedor — sao numeros da academia da Carla, personal em SP.

A variavel que mudou? Creatina Douravita pros alunos dela.
```

**Primary Text — Variação C (convite):**
```
Esse e o case da Carla Mendes, personal em SP. Pode ser o seu proximo.

Creatina Douravita + treino inteligente = carga +18% em 8 semanas. Em alunos reais, com numeros reais.

Quer ver a tabela completa? Link na bio.
```

**Título do anuncio (headline):**
- A: `+18% em 8 semanas`
- B: `Case real de personal`
- C: `94% recompram`

## Variações A/B do Formato

1. **V1 — Full-Width Portrait:** foto do cliente ocupa 60% vertical da imagem (estilo editorial magazine), metricas sobrepostas em cards menores. Mais dramatico, viral em IG.
2. **V2 — Grafico Integrado:** substituir uma das 3 metricas por mini-linha de grafico subindo. Visual + numero combina, CTR maior.
3. **V3 — Tres Clientes Mini:** 3 mini-cards em carrossel visual na mesma imagem. Prova social em volume, ideal para cold audience.

## Compliance (BR)

- **CDC + LGPD:** uso de foto e nome real exige autorizacao escrita do cliente. Ter termo de uso de imagem + depoimento assinado antes de publicar.
- **Meta Ads:** cases sao amplamente aprovados. Evitar "antes/depois" visual em produto saude (bloqueado). Numeros de resultado devem ser verificaveis.
- **Produto saude (Douravita):** case nao pode prometer resultado clinico ("emagreceu X kg"). Limitar a metricas de performance esportiva, satisfacao, recompra.

## Export Specs

- Formato: PNG (preferido para texto + foto nitidos) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso max: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F154-{cliente-slug}-case-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo nao deve tentar gerar estes elementos — adicionar em overlay via Figma:
- Logo real da empresa do cliente (vetorizado)
- Logo da marca em miniatura
- Disclaimer "*resultado individual pode variar"
- URL / short link
- QR code
- Selos de verificacao

## Erros Comuns

1. **Foto stock generica:** rosto de stock photo e reconhecido em 2 segundos — destroi credibilidade do case. Usar foto real (com autorizacao) ou ilustracao abstrata.
2. **Numero sem contexto:** "+18%" sem "em 8 semanas" e "em carga media" e inutil. Sempre incluir unidade, periodo e metrica.
3. **Quote generica:** "produto incrivel, recomendo!" nao convence. Quote precisa ser especifica, descritiva, com verbo de acao.
