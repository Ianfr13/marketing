---
id: F252
template_version: 2.0
name: Science-Backed / Clinical Study
category: E-Commerce & DTC
subcategory: Health & Beauty — Evidence-Based
industry: health
ad_type: static
angles:
- autoridade
- credibilidade
- evidencia
- ciencia
- aprovacao-especialista
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- objecao-quebra
- categoria-saude
- audiencia-cetica
- retargeting
avoid_for:
- audiencia-puramente-aspiracional
- eventos-promocionais
- playful-brands
event_tags:
- lancamento-estudo
- dermatologist-day
- evidence-based
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: data-centric
  '4:5':
    pixels: 1080x1350
    layout: data-centric
    recommended: true
  '9:16':
    pixels: 1080x1920
    layout: stat-stack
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
  - id: taboola_feed_thumbnail
    name: Taboola Feed Thumbnail
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_feed_square
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_midarticle
    name: Taboola Mid-Article
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: yt_masthead
    reason: 16:9 wide — stat-stack vertical não traduz
  - id: gdn_leaderboard
    reason: 728x90 — texto denso ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — idem
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — números e texto clinical ilegíveis
template_color_defaults:
  BG_PRIMARY: '#E5E7EB'
  TEXT_PRIMARY: '#1A1A1A'
  BORDER: '#D1D5DB'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic small {PRODUCT_HERO_VISUAL} shot clinically (soft frontal
  light, no dramatic shadow, as if in a product datasheet)
template_text_defaults:
  ACCENT_COLOR: '#2563EB'
  BACKGROUND_COLOR: '#FAFAFA'
  BORDER: '#D1D5DB'
  SOURCE_CITATION: Meta-análise 2024, Journal of Lipid Research
  STAT_NUMBER: '23'
  STAT_QUALIFIER: redução em
  STAT_UNIT: '%'
  STUDY_DETAILS: 12 semanas, 320 adultos 55+, controle randomizado
---

# Science-Backed / Clinical Study

Anúncio estático com citação de dado clínico (% de eficácia, tempo de estudo, número de participantes) em composição limpa, tipografia autoritativa e elementos gráficos de laboratório (frasco, pipeta, relatório). Usar para quebrar objeção cética, posicionar autoridade e converter audiência 55+ que exige prova.

## Psicologia

- **Viés de autoridade (Cialdini):** números específicos + palavra "clínico/dermatologicamente testado" desarma a objeção "funciona mesmo?" antes do clique.
- **Precision bias:** "93% dos participantes" converte mais que "muitos relatam" — especificidade é percebida como verdade.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco clínico (#FAFAFA) ou azul laboratório suave (#E8F0F5)
- Texto principal: azul profundo (#1E3A5F) ou grafite (#1A1A1A)
- Destaque do número: azul sinal (#2563EB) ou verde sinalizador (#16A34A)
- Acento sutil: cinza-claro (#D1D5DB) para linhas auxiliares e grids
- Badge de estudo: branco com borda azul

**Tipografia:**
- Número principal (estatística): serif clássico moderno (Freight Big, GT Super) Bold — passa credibilidade científica
- Headline: sans-serif (Inter, Helvetica) SemiBold
- Texto citacional e fonte do estudo: Inter Regular em tamanho pequeno
- Tag "ESTUDO CLÍNICO": mono (IBM Plex Mono) caixa alta

**Iluminação:** produto iluminado com soft-light frontal 20° superior, praticamente sem sombra dramática — estética "laboratório limpo / foto de ficha técnica". Drop shadow mínima: 90° direto abaixo, blur 25px, preto 10% opacidade.

**Fundo:** cor sólida clínica sem textura, ou grid muito sutil (linhas guia 1px a cada 100px em #E5E7EB).

**Saturação:** baixa. Domina o azul laboratório, verde para "validado/seguro".

## Layout por Aspect Ratio

**1:1 / 4:5 (data-centric — ig_feed, fb_feed, ig_explore):**
1. Topo: tag "ESTUDO CLÍNICO" em pequeno uppercase mono
2. Número gigante ocupando 35-40% da altura ("93%") em serif bold azul
3. Logo abaixo do número: texto qualificador em 1-2 linhas ("dos participantes relataram aumento de força após 30 dias")
4. Linha fina horizontal divisor
5. Detalhes do estudo: "n=248 · estudo randomizado duplo-cego · 90 dias" em Inter Regular mono
6. Produto pequeno à direita ou rodapé esquerdo
7. Fonte citada na base: "Journal of Nutrition, 2024 · DOI: XX.XXXX/XX"
8. CTA discreto: "VER ESTUDO COMPLETO" (link texto, não botão)

**9:16 (stat-stack — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: tag "ESTUDO CLÍNICO"
- 10-45%: número gigante centralizado
- 45-55%: qualificador ("dos participantes relataram...")
- 55-75%: divisor + detalhes do estudo em stack vertical
- 75-85%: produto pequeno
- 85-95%: CTA linha "Ver estudo completo"
- 95-100%: fonte citada

**16:9:** NÃO SUPORTADO. Número vertical dominante quebra em wide. Para 16:9, usar F137 (Lifestyle Banner) com variação "autoridade horizontal".

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Science-Backed Clinical Study ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (data-centric clean layout):
- Background: clinical clean {BACKGROUND_COLOR} solid color, optional extremely subtle grid overlay (1px lines every 100px in {BG_PRIMARY})
- Top-left or top-center: small uppercase monospace tag "ESTUDO CLÍNICO" in blue {ACCENT_COLOR}
- Main stage: giant statistic number "{STAT_NUMBER}{STAT_UNIT}" centered or slightly left, in serif typography (Freight Big / GT Super style) bold, color {ACCENT_COLOR}, occupying 35-40% of canvas height
- Below number: qualifying text "{STAT_QUALIFIER}" in Inter SemiBold, charcoal {TEXT_PRIMARY}, 2 lines max
- Horizontal thin divider line 1px {BORDER}
- Below divider: study details line "{STUDY_DETAILS}" in monospace Inter regular, small, spaced with dots (example: "n=248 · estudo randomizado duplo-cego · 90 dias")
- Right side or bottom-right: {HERO_SCENE}
- Bottom: citation "{SOURCE_CITATION}" in very small italic serif (example: "Journal of Nutrition, 2024 · DOI: 10.XXXX/XX")
- Bottom-right: text link CTA "{CTA_TEXT}" in underlined blue (not a filled button)

STYLE:
- Clinical editorial aesthetic, feels like a medical journal or pharmaceutical fact sheet
- All typography flat, precise, with correct spelling mandatory
- No emojis, no exclamation, no pop saturation
- Photograph the product under soft uniform lighting — no dramatic shadow
- Convey authority through precision, not aggression
- Feels like a peer-reviewed paper visual summary
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Giant statistic number
2. Qualifying text
3. Study details line
4. ESTUDO CLÍNICO tag
5. Product shot
6. Citation source

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stat-stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10%): tag "ESTUDO CLÍNICO"
- Upper (10-45%): giant number "{STAT_NUMBER}{STAT_UNIT}" centered
- Middle (45-55%): qualifier "{STAT_QUALIFIER}"
- Lower-middle (55-75%): divider line + study details stacked vertically in monospace
- Lower (75-85%): small product shot centered
- Near-bottom (85-95%): text-link CTA "{CTA_TEXT}"
- Bottom (95-100%): source citation in small italic

Everything else (clinical palette, typography, flat data) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte black jar, Douravita minimal wordmark, clinical white background"` |
| `STAT_NUMBER` | sim | — | `"93"` |
| `STAT_UNIT` | sim | `"%"` | `"%"` / `"x"` / `" meses"` |
| `STAT_QUALIFIER` | sim | — | `"dos participantes mantiveram massa muscular após 90 dias"` |
| `STUDY_DETAILS` | sim | — | `"n=248 · estudo randomizado duplo-cego · 12 semanas"` |
| `SOURCE_CITATION` | sim | — | `"Journal of the International Society of Sports Nutrition, 2023"` |
| `BACKGROUND_COLOR` | sim | `"#FAFAFA"` | `"#FAFAFA"` / `"#E8F0F5"` |
| `ACCENT_COLOR` | sim | `"#1E3A5F"` | `"#1E3A5F"` / `"#2563EB"` / `"#16A34A"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` / `"beauty-skincare"` |
| `PRODUCT_STYLE` | sim | `"clinical-minimal"` | `"clinical-minimal"` / `"medical-grade"` |
| `TONE` | sim | `"authoritative-precise"` | `"authoritative-precise"` / `"scientific-calm"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"VER ESTUDO COMPLETO"` | `"LER METODOLOGIA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (prova objetiva):**
```
93% dos participantes mantiveram massa muscular após 90 dias usando 3g de creatina por dia.

N=248 adultos. Estudo randomizado duplo-cego. 12 semanas.

Não é promessa — é o que o Journal of ISSN publicou em 2023.
Creatina Douravita: mesma molécula do estudo, por R$ 89.
```

**Primary Text — Variação B (decisão baseada em evidência):**
```
Você não compra cosmético pelo cheiro. Não devia comprar suplemento pela embalagem.

A creatina é a molécula mais estudada da nutrição esportiva — mais de 800 estudos peer-reviewed. A Douravita entrega essa molécula em estado puro, com selo de análise laboratorial no pote.

Decisão racional. Resultado científico.
```

**Primary Text — Variação C (direta ao 55+):**
```
Após os 50, a perda de massa muscular acelera — é o que chamam de sarcopenia. A boa notícia: 2023 confirmou que 3g de creatina por dia reduzem essa perda em 93% dos casos estudados.

O que isso significa na sua rotina? Manter força, equilíbrio e energia por mais 20 anos.
```

**Título do anúncio (headline):**
- A: `93% — o dado que muda a decisão`
- B: `Estudo clínico: creatina e longevidade`
- C: `A ciência por trás dos 55+`

## Variações A/B do Formato

1. **V1 — Quote de Especialista:** em vez de número gigante, quote em 2 linhas de um pesquisador real ("A creatina é o suplemento mais seguro e estudado para longevidade" — Dr. Nome, Universidade) + foto do especialista pequena. Mais autoridade humana.
2. **V2 — Gráfico Simples:** substitua número pelo mini-gráfico de barras (antes/depois) com eixo Y em % e barra azul saliente. Mais visual, menos texto denso.
3. **V3 — Comparativo vs Placebo:** duas colunas — grupo placebo vs grupo ativo — com ganhos em % lado a lado. Reforça o rigor do estudo.

## Compliance (BR)

- **CDC + Código de Autorregulamentação Publicitária (CONAR):** todo dado citado PRECISA ter fonte verificável. "Estudo clínico" sem citação real = propaganda enganosa. Guardar documento do estudo.
- **ANVISA:** suplementos alimentares não podem fazer alegação de cura/prevenção de doença. "Reduz sarcopenia" é claim terapêutico — substituir por "auxilia na manutenção de massa muscular em adultos acima de 50 anos" (alegação aprovada).
- **Meta Ads:** categoria saúde com estatísticas exige comprovação em caso de auditoria. Se o estudo for de marca concorrente (não do produto Douravita), deixar explícito "estudo do ativo, não do produto específico".
- **Produto saúde (Douravita):** sempre incluir no post "Consulte um profissional de saúde antes de iniciar suplementação".

## Export Specs

- Formato: PNG (preservar tipografia clinical) ou JPG 95% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F252-{produto-slug}-{stat}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em wordmark discreto (rodapé)
- QR code levando ao PDF do estudo
- Selo "Dermatologicamente testado" / "Aprovado por gerontologistas" (quando aplicável)
- Registro ANVISA
- URL / short link
- Ícone de check ao lado da citação
- Termos legais ("*resultados podem variar")

## Erros Comuns

1. **Estatística sem fonte citada:** quebra credibilidade e gera risco regulatório. Toda % tem que ter "fonte: nome do estudo, ano".
2. **Design colorido/saturado:** o formato é "sério por design". Qualquer cor pop (amarelo, rosa) destrói percepção de autoridade. Fique em branco + azul + grafite.
3. **Número vago tipo "muitos":** "9 em cada 10", "a maioria" perdem 50% da conversão vs "93% de 248 participantes". Especificidade é tudo.
