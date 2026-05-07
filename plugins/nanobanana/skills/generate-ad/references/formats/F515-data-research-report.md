---
id: F515
template_version: 2.0
name: Data / Research Report
category: Lead Generation & Interactive
subcategory: Data-Driven Lead Magnet
industry: multi
ad_type: static
angles: [autoridade, exclusividade, dados, curiosidade, racional]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [lead-magnet, email-capture, b2b-authority, pr-distribution, backlink-bait]
avoid_for: [bofu-transacional-direto, audiencia-impulso, commodity-baixo-ticket]
event_tags: [report-launch, q-release, industry-benchmark-season]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumbnail", aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_midarticle,     name: "Taboola Mid-Article",    aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,            name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
  unsupported:
    - { id: ig_reels_cover,         reason: "Reels audience não responde a capa de relatório densa" }
    - { id: gdn_leaderboard,        reason: "728x90 — relatório + número + CTA não cabe" }
    - { id: gdn_mobile_banner,      reason: "320x50 inviável para densidade de dados" }
    - { id: fb_right_column,        reason: "Low-res desktop compromete leitura de estatística grande" }
---

# Data / Research Report

Anúncio estático que promove um relatório de pesquisa/estudo proprietário como lead magnet — capa do PDF visível + estatística-âncora gigante + promessa de insight exclusivo + CTA "baixar gratuitamente". Usar em campanhas de autoridade, captação de e-mail B2B/high-intent, e fonte de backlink editorial.

## Psicologia

- **Autoridade por dados proprietários:** número específico publicado sob uma marca (ex: "72% dos brasileiros 55+ dormem mal") transfere credibilidade institucional instantânea.
- **Curiosidade por insight exclusivo:** a promessa "leia o estudo completo" ativa gap de conhecimento — o usuário sente que está perdendo informação diferenciada.

## Visual DNA

**Paleta (uso exato):**
- Fundo: marinho profundo #0F172A ou bege editorial #FAF0D5
- Cor institucional/dados: ciano #06B6D4 ou vermelho editorial #DC2626 (para a estatística-âncora)
- Texto principal: branco #FFFFFF ou marinho escuro #0F172A
- Capa do relatório: branco com borda dourada fina #D4AF37
- CTA: branco sólido com texto marinho, OU cor institucional

**Tipografia:**
- Estatística-âncora: sans-serif ultra-bold condensada (Inter Black, Bebas Neue), 120-160pt
- Título do relatório (na capa): serif editorial (Merriweather Bold) OR sans bold (Inter Bold)
- Headline do ad: Inter SemiBold
- CTA: Inter Bold caixa alta
- Micro-copy: Inter Regular

**Iluminação:** cover do PDF com sombra suave (drop shadow 20px blur, 15% opacidade) para parecer objeto físico flutuando. Leve ângulo 3D (rotação 12° Y-axis) para dar profundidade.

**Fundo:** gradient sutil ou solid, com padrão geométrico discreto 3% opacidade (linhas finas ou pontos) — referência a "papers acadêmicos" / "dashboards".

**Saturação:** paleta baixa saturação geral, exceto pelo número-âncora que é highlight.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Capa do PDF à direita em 3D (40% largura), inclinada 12°, com sombra
2. Estatística-âncora GIGANTE à esquerda (ocupa 55% do frame) — ex: "72%"
3. Linha-contexto abaixo do número (ex: "dos brasileiros 55+ têm deficiência de vitamina D")
4. Headline/subheadline pequeno no topo ("ESTUDO DOURAVITA 2026")
5. CTA na base: "BAIXAR GRATUITO"
6. Fonte/créditos em micro-copy no rodapé

**9:16 (vertical — ig_stories, fb_stories):**
- Safe zones: evitar top 250px e bottom 250px
- Top 8-15%: badge "ESTUDO DOURAVITA 2026" + logo
- 15-50%: estatística-âncora dominante centralizada
- 50-60%: linha-contexto (1-2 linhas)
- 60-85%: cover do PDF grande centralizada com sombra + título visível
- 85-92%: CTA full-width
- 92-100%: fonte/créditos

**16:9 (Taboola / YT Masthead — wide):** suportado. Layout: estatística-âncora à esquerda (45%), linha-contexto + cover do PDF ao centro (40%), CTA à direita (15%). Autoridade institucional funciona melhor em wide editorial.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an authoritative research report teaser static ad in {ASPECT_RATIO} aspect ratio promoting the study "{REPORT_TITLE}".

COMPOSITION (horizontal layout):
- Background: deep navy #0F172A (or editorial beige #FAF0D5), with a very subtle 3% opacity fine-line or dotted geometric pattern
- Top (5-12%): small institutional badge "{STUDY_BADGE}" in light cyan or white uppercase (e.g. "ESTUDO DOURAVITA 2026") + brand wordmark
- Left 55%: gigantic anchor statistic "{ANCHOR_STAT}" in white ultra-bold condensed sans-serif (Inter Black or Bebas Neue style), occupying 55 percent of image height, with "{UNIT_SUFFIX}" (e.g. "%") slightly smaller
- Below anchor stat: single sentence context line "{CONTEXT_LINE}" in white semibold, 1 to 2 lines
- Right 40%: 3D rendering of PDF report cover, rotated 12 degrees on Y-axis, white cover with thin gold border #D4AF37, report title "{REPORT_TITLE}" visible on cover in bold serif or sans, subtle drop shadow (20px blur, 15% opacity)
- Bottom-left (85-92%): rectangular CTA button solid white with dark navy bold uppercase text "{CTA_TEXT}"
- Bottom-right micro-copy: "{SOURCE_CREDIT}" in white regular small text (e.g. "n=2.847 entrevistados / ABR 2026")

STYLE:
- Editorial authority aesthetic, data-journalism feel, institutional credibility
- PDF cover has subtle photographic shadow; all other elements are flat
- All text is solid flat colors with correct spelling mandatory
- Anchor statistic is the undisputed focal point — nothing else competes
- Feels like a PR release or Harvard Business Review teaser
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Anchor statistic
2. Context line
3. PDF cover 3D
4. CTA button
5. Study badge
6. Source credit

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (8-15%): study badge "{STUDY_BADGE}" + brand wordmark
- Middle-upper (15-50%): centered gigantic anchor statistic "{ANCHOR_STAT}" in ultra-bold
- Middle (50-60%): centered context line "{CONTEXT_LINE}" 1 to 2 lines
- Middle-lower (60-85%): centered 3D PDF cover with visible title and drop shadow
- Lower (85-92%): full-width white CTA button with dark navy bold uppercase text "{CTA_TEXT}"
- Bottom (92-100%): source credit "{SOURCE_CREDIT}" in white regular small text

Everything else (palette, pattern, typography rules, PDF shadow) identical to base.
```

### Override 16:9 (Taboola / YT Masthead wide)

```
Replace COMPOSITION with horizontal editorial layout:
- Left 45%: anchor statistic "{ANCHOR_STAT}" gigantic, with context line beneath
- Center 40%: 3D PDF cover rotated 12 degrees with title visible and drop shadow, study badge above cover
- Right 15%: vertically centered white CTA button with dark navy bold text "{CTA_TEXT}"
- Bottom strip: source credit line "{SOURCE_CREDIT}"

Everything else identical to base. Ensure text legibility at 628px height.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `REPORT_TITLE` | sim | — | `"Longevidade Brasileira 2026 — Relatorio Douravita"` |
| `STUDY_BADGE` | sim | — | `"ESTUDO DOURAVITA 2026"` |
| `ANCHOR_STAT` | sim | — | `"72"` |
| `UNIT_SUFFIX` | sim | `"%"` | `"%"` / `"mi"` / `"x"` |
| `CONTEXT_LINE` | sim | — | `"dos brasileiros 55+ tem deficiencia de vitamina D"` |
| `CTA_TEXT` | sim | `"BAIXAR GRATUITO"` | `"LER O ESTUDO"` |
| `SOURCE_CREDIT` | sim | — | `"n=2.847 entrevistados / ABR 2026"` |
| `TONE` | sim | `"authoritative-editorial"` | `"authoritative-editorial"` / `"data-journalism"` / `"institutional"` |
| `PRODUCT_CATEGORY` | sim | `"research-report"` | `"research-report"` / `"lead-magnet"` |
| `PRODUCT_STYLE` | sim | `"editorial-data"` | `"editorial-data"` / `"academic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `PALETTE_VARIANT` | não | `"navy"` | `"navy"` / `"beige-editorial"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoridade):**
```
72%.

Três em cada quatro brasileiros acima dos 55 anos têm deficiência de vitamina D — sem saber.

Acabamos de publicar o primeiro estudo nacional sobre micro-deficiências em 55+. Amostra de 2.847 pessoas em 12 capitais.

Baixe gratuitamente no link. 47 páginas com dados inéditos por região.
```

**Primary Text — Variação B (curiosidade):**
```
O dado que mais surpreendeu nossa equipe clínica este ano: 72% dos brasileiros 55+ têm deficiência de vitamina D.

Mas o que chocou mesmo foi descobrir em QUAIS estados o número é pior. (Spoiler: nem sempre é onde tem menos sol.)

Relatório completo no link.
```

**Primary Text — Variação C (direta):**
```
47 páginas. 2.847 brasileiros entrevistados. Zero paywall.
Baixa o Estudo de Longevidade 2026 no link — é sua fonte para o próximo ano.
```

**Título do anúncio (headline):**
- A: `Estudo gratuito — Longevidade 2026`
- B: `72% têm deficiência — veja o estudo`
- C: `Baixar relatório Douravita`

## Variações A/B do Formato

1. **V1 — Beige Editorial:** trocar fundo navy por bege #FAF0D5 + texto marinho escuro + acento vermelho editorial. Tom "Harvard Business Review", melhor em audiência B2B/acadêmica.
2. **V2 — Gráfico em vez de número:** substituir estatística por mini-gráfico de barras/linha visualizável (3-4 pontos). Mais visual, performa em audiência que escaneia dados.
3. **V3 — Capa do PDF Dominante:** inverter — cover do PDF ocupa 60%, estatística vai ao lado. Foca no "objeto a receber". Melhor em warm audience com intenção de download.

## Compliance (BR)

- **Meta Ads — Claims Verificáveis:** toda estatística citada DEVE estar no relatório baixado. Se o ad diz "72%" e o report não mostra esse número = reprovação por publicidade enganosa.
- **CDC + Transparência Metodológica:** disclaimer de amostra/metodologia é obrigatório. Incluir "n=X / período / região" no micro-copy.
- **LGPD + Captação:** se o download exige e-mail, opt-in explícito + política de privacidade linkada antes do submit. Relatório NÃO pode ser pretexto para spam — há tempo mínimo antes do 1º e-mail comercial.

## Export Specs

- Formato: PNG (preservar tipografia numérica nítida) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F515-{relatorio-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay (Figma/Canva):
- Seta/ícone dentro do CTA
- Ícone "download" no CTA
- Logo da marca em miniatura (rodapé com CNPJ)
- Fine print ("*estudo proprietário, dados sob metodologia no interior do relatório")
- URL curto do download
- Selos (LGPD-compliant, ISO para metodologia)

## Erros Comuns

1. **Estatística genérica:** "a maioria tem deficiência" performa 70% pior que "72% têm deficiência". Número específico é o gatilho — nunca substituir por qualificador vago.
2. **Capa sem título visível:** se o PDF cover no ad aparece sem o título legível, a oferta fica confusa. Título precisa estar grande e claro no cover.
3. **Sem fonte/metodologia:** "fonte inventada" ou ausente reduz autoridade. Sempre citar "n=", data e região/amostra — mesmo que pequeno.
