---
id: F502
template_version: 2.0
name: Health Research / Cure
category: Nonprofit & Causes
subcategory: Medical Research & Cure Funding
industry: health
ad_type: static
angles:
- authority
- hope
- research
- progress
- science
funnel_stages:
- tofu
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
- donor-acquisition
- lead-gen
- brand-awareness
- retention-science-donors
avoid_for:
- flash-sale
- premium-luxo
- consumer-retail
event_tags:
- awareness-month
- world-cancer-day
- rare-disease-day
- research-milestone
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
    name: Taboola Thumbnail
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_feed_square
    name: Taboola Square Native
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_midarticle
    name: Taboola Mid-Article
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1920x1080
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para milestone + pesquisador + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — insuficiente
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop perde o rigor visual do formato
template_color_defaults:
  BG_PRIMARY: '#FFFFFF'
  BG_SECONDARY: '#F0F9FF'
  TEXT_PRIMARY: '#0F172A'
  ACCENT: '#0891B2'
  BG_PRIMARY_2: '#E5E7EB'
  CTA_BG: '#0F172A'
  CTA_TEXT: '#FFFFFF'
---

# Health Research / Cure

Anúncio estático que comunica avanço científico real da pesquisa financiada pela causa — milestone de estudo clínico, nome do pesquisador, instituição e progresso em direção à cura. Visual de laboratório premium com tipografia autoritativa. Usar em datas de awareness, comunicação com doadores qualificados e levantamento de fundos para fase 2/3 de estudos.

## Psicologia

- **Progresso tangível:** comunicar "fase 2 concluída" ou "tratamento chega ao SUS em 2027" converte doação emocional em investimento em resultado — ativa o viés de construir sobre o que funciona.
- **Autoridade científica individuada:** nome do pesquisador + instituição elimina o abstrato; doadores científicos querem saber exatamente quem está na bancada com o dinheiro deles.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco clínico #FFFFFF ou azul-laboratório pálido #F0F9FF
- Texto primário: navy profundo #0F172A
- Destaque científico: ciano-lab #0891B2 ou verde-progresso #059669
- Acento: roxo-dna #7C3AED em pequeno selo/badge
- CTA: navy sólido com texto branco

**Tipografia:**
- Milestone headline: sans-serif moderna bold (Inter Bold, DM Sans Bold)
- Número/estatística: sans-serif ultra-bold condensada (Anton, Barlow Condensed)
- Pesquisador + instituição: sans-serif humanista itálica pequena
- Body/CTA: sans-serif regular (Inter, Source Sans)

**Iluminação do elemento visual:** se houver foto de pesquisador ou lab, luz branca neutra (5500K), hard key light criando sombras definidas. Sensação de ambiente clínico-profissional.

**Fundo:** liso branco com 2% grain neutro. Opcional: ilustração minimalista de DNA, molécula ou gráfico de progresso de estudo em ciano dessaturado atrás do conteúdo.

**Saturação:** neutra com destaques nas cores científicas. Pesquisador/lab em tom natural.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Topo: kicker small-caps "PESQUISA · ABRIL 2026"
2. Milestone number gigante em ciano (ex: "Fase 2" ou "87%") ocupando 25% da altura
3. Headline bold explicativa em 2-3 linhas ("Vacina contra câncer de próstata avança para fase 2")
4. Foto circular pequena do pesquisador + linha "Dra. Maria Santos · USP · 12 anos de pesquisa"
5. Barra de progresso horizontal do estudo (fase 1 → 4) com destaque na atual
6. CTA rectangular navy: "Apoiar Esta Pesquisa"
7. Logo da causa canto inferior-direito pequeno

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: kicker "PESQUISA · ABRIL 2026"
- 12-40%: milestone gigante centralizado
- 40-60%: headline bold explicativa
- 60-72%: foto circular do pesquisador + nome + instituição
- 72-82%: barra de progresso horizontal
- 82-92%: CTA full-width
- 96%: logo

**16:9 (wide — yt_masthead, taboola, gdn_billboard):**
- SUPORTADO. Layout horizontal:
- Esquerda: milestone gigante + headline bold
- Centro: barra de progresso horizontal + pesquisador
- Direita: foto do lab/pesquisador + CTA
- Canto inferior-direito: logo

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a scientific-research milestone nonprofit ad in {ASPECT_RATIO} aspect ratio for {CAUSE_NAME}, announcing progress on "{RESEARCH_NAME}".

COMPOSITION (horizontal layout):
- Background: clinical {BG_PRIMARY} or lab-{BG_SECONDARY} with subtle 2 percent neutral grain
- Optional faint minimal DNA helix or molecular structure illustration in pale cyan behind the content at 15 percent opacity
- Top-center (8 percent): small-caps tracked kicker "{KICKER}" in {TEXT_PRIMARY} sans-serif
- Upper-center (22 percent height): massive milestone number or phase "{MILESTONE}" in ultra-bold condensed sans-serif (Anton / Barlow Condensed style) in lab-{ACCENT}, dramatic scale
- Middle (20 percent): headline "{HEADLINE}" in bold modern sans-serif (Inter Bold / DM Sans Bold style) navy, 2-3 lines centered
- Below headline: a small circular photo frame containing {RESEARCHER_DESCRIPTION} with soft neutral lab lighting, next to a line "{RESEARCHER_CREDIT}" in italic sans-serif navy small scale
- Below that: horizontal study-phase progress bar — 4 connected pills labeled "Fase 1", "Fase 2", "Fase 3", "Aprovação", with the current phase "{CURRENT_PHASE}" filled in lab-cyan and others in {BG_PRIMARY_2}
- Bottom (10 percent): {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}"
- Bottom-right corner: small wordmark logo of "{CAUSE_NAME}"

STYLE:
- Scientific report polish, Nature-journal aesthetic, credible progress tone
- All text elements use solid flat colors with correct spelling mandatory
- Only the researcher photo has photographic richness; typography and progress bar stay flat
- Clinical neutrality with cyan and navy as only saturated accents
- Feels like a university research announcement, not a charity pitch
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Milestone number
2. Headline
3. Researcher credit line
4. Study-phase progress bar
5. CTA button
6. Kicker and logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-18%): small-caps kicker "{KICKER}" centered navy
- 18-42%: massive milestone "{MILESTONE}" centered in lab-cyan ultra-bold
- 42-62%: headline "{HEADLINE}" centered navy bold, 3 lines
- 62-74%: circular researcher photo centered + "{RESEARCHER_CREDIT}" below
- 74-84%: horizontal progress bar full-width with current phase highlighted
- 84-92%: full-width navy CTA button with white text
- 96%: small cause logo centered

Everything else (palette, clinical neutrality, science polish) identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola / GDN Billboard)

```
Wide horizontal layout:
- Left 35 percent: milestone "{MILESTONE}" + headline "{HEADLINE}" stacked left-aligned
- Center 30 percent: progress bar + researcher photo with credit
- Right 30 percent: clean white space with CTA button bottom-right
- Canto inferior-direito: small cause logo

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CAUSE_NAME` | sim | — | `"Instituto Douravita de Pesquisa"` |
| `RESEARCH_NAME` | sim | — | `"Estudo de regeneração muscular em idosos"` |
| `KICKER` | sim | — | `"PESQUISA · ABRIL 2026"` |
| `MILESTONE` | sim | — | `"Fase 2"` |
| `HEADLINE` | sim | — | `"Terapia contra sarcopenia avança para fase clínica."` |
| `RESEARCHER_DESCRIPTION` | sim | — | `"a 50-year-old Brazilian female researcher in white lab coat, warm smile, natural light"` |
| `RESEARCHER_CREDIT` | sim | — | `"Dra. Maria Santos · FMUSP · 12 anos de pesquisa"` |
| `CURRENT_PHASE` | sim | — | `"Fase 2"` |
| `CTA_TEXT` | sim | `"Apoiar Esta Pesquisa"` | `"Financiar Fase 3"` / `"Doar para a Ciência"` |
| `TONE` | sim | `"scientific-hopeful"` | `"scientific-hopeful"` / `"rigor"` / `"breakthrough"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-research"` | `"nonprofit-research"` |
| `PRODUCT_STYLE` | sim | `"lab-editorial"` | `"lab-editorial"` / `"clinical"` / `"breakthrough"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `HIGHLIGHT_COLOR` | não | `"#0891B2"` | `"#059669"` / `"#7C3AED"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (progresso concreto):**
```
O estudo SARC-55 entrou na fase 2.

Significa que a terapia desenvolvida pela equipe da Dra. Maria Santos (FMUSP) já demonstrou segurança — agora testa eficácia em 300 voluntários acima dos 55 anos.

Se funcionar, chega ao SUS em 2028. Pra isso acontecer, precisamos financiar a fase 3.
```

**Primary Text — Variação B (comunicação a doador qualificado):**
```
Em 2023, você (ou alguém como você) ajudou a financiar o início do estudo SARC-55.

Hoje: 18 meses depois, fase 1 validou a segurança do composto em 45 pacientes. Zero efeitos adversos sérios.

Próximo passo: fase 2 com 300 pessoas — orçamento parcialmente coberto, faltam R$ 2,1 milhões.
```

**Primary Text — Variação C (curto):**
```
Fase 2 do SARC-55 liberada.

Ciência que financiamos juntos, aos poucos chegando na clínica.
```

**Título do anúncio (headline):**
- A: `SARC-55 Entra na Fase 2 Clínica`
- B: `Terapia Contra Sarcopenia Avança`
- C: `Financie a Ciência da Longevidade`

## Variações A/B do Formato

1. **V1 — Destaque Verde-Progresso:** troque ciano-lab por #059669. Sensação mais "resultado saudável", ideal para milestones positivos (taxa de resposta, sobrevida).
2. **V2 — Foto do Lab:** substitua foto circular de pesquisador por foto wider de equipamento de laboratório (centrífuga, microscópio). Adequado quando o estudo é pré-clínico e o "rosto" ainda é o equipamento.
3. **V3 — Infográfico Central:** remova foto do pesquisador, substitua por ilustração central do mecanismo biológico (ex: fibra muscular recuperando). Mais educativo, funciona em awareness months.

## Compliance (BR)

- **CDC Art. 37 + Código Brasileiro de Autorregulamentação Publicitária:** não prometer cura ou eficácia se o estudo ainda está em fase pré-aprovação. Usar "potencial", "está investigando", "primeiros resultados sugerem".
- **ANVISA RDC 96/2008:** proibido publicizar medicamentos em fase de testes como se fossem comercializáveis. O formato apresenta PESQUISA, não PRODUTO — tomar cuidado com a linguagem.
- **Meta Ads:** categoria "Social Issues" pode exigir declaração. Conteúdo de saúde pode acionar disclaimer de "consulte um médico".
- **CEP/CONEP:** se citar pacientes ou voluntários, ter termo de consentimento para uso de imagem/história.

## Export Specs

- Formato: PNG (preserva tipografia crisp e pixels do progress bar) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F502-{estudo-slug}-{milestone-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve gerar estes elementos — adicione em overlay:
- Logo oficial da causa em vetor
- Logos da universidade/instituição parceira (FMUSP, UFRJ, Fiocruz)
- QR code para landing com white paper do estudo
- Fine print sobre fase atual + disclaimer ANVISA
- URL curta com UTM de research
- Ícone/flecha do botão CTA
- Selos CEP/CONEP de aprovação ética

## Erros Comuns

1. **Prometer cura antes de aprovação ANVISA:** viola publicidade de saúde e derruba credibilidade. Sempre qualificar ("investigação", "em estudo", "resultados preliminares").
2. **Foto de pesquisador genérico (stock photo):** quebra a autoridade individual. Se não houver foto real, usar apenas o nome + credencial textual.
3. **Milestone vago ("grande progresso"):** o valor do formato é precisão científica. Sempre fase específica, número concreto ou resultado mensurável.
