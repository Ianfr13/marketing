---
id: F371
template_version: 2.0
name: Curiosity Gap / Information Gap
category: Psychology, Viral & Trends
subcategory: Curiosity & Open Loops
industry: multi
ad_type: static
angles:
- curiosity
- open-loop
- intrigue
- cold-hook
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
- cold-traffic-hook
- clickthrough
- content-upgrade
- viral-reach
avoid_for:
- bofu-conversao-direta
- high-trust-b2b
- brand-awareness-premium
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
  - id: taboola_feed_thumbnail
    name: Taboola Feed Thumb
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_midarticle
    name: Taboola Mid-Article
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: yt_masthead
    reason: 16:9 mas headline de curiosidade corta em masthead
  - id: gdn_leaderboard
    reason: 728x90 — gap precisa tensão visual vertical
  - id: gdn_mobile_banner
    reason: 320x50 — impossível criar loop aberto
  - id: fb_right_column
    reason: Low-res desktop — tipografia editorial não lê
template_color_defaults:
  BG_PRIMARY: '#F4EFE6'
  BADGE_BG: '#6B7280'
  TEXT_PRIMARY: '#2A2A2A'
  TEXT_PRIMARY_2: '#E8C547'
  CTA_TEXT: '#FFFFFF'
default_hero: subtle photograph or line-art illustration of {PRODUCT_HERO_VISUAL}
  or related editorial still life, moody side-lighting at 60 degrees, muted colors
template_text_defaults:
  TAG_LABEL: DOSSIÊ
  CURIOSITY_HEADLINE: O que 90% dos rótulos de ômega-3 escondem...
  HIGHLIGHT_WORD: escondem
  SUBHEAD_HINT: A forma da molécula decide se 30% ou 70% chega na sua célula.
  CREDENTIAL_MICROCOPY: 'Fonte: análise de 18 marcas brasileiras, 2026.'
  TOPIC: ômega-3
---

# Curiosity Gap / Information Gap

Anúncio estático que cria um GAP entre o que o leitor sabe e o que quer saber — revela o início de uma informação surpreendente e esconde a conclusão. Usar para hook em tráfego frio, clickthrough para artigo/landing, ou abertura de nurture.

## Psicologia

- **Information Gap Theory (Loewenstein):** saber que falta informação gera desconforto cognitivo — clicar é resolver a coceira.
- **Zeigarnik Effect:** tarefas incompletas ficam ativas na memória — a headline aberta fica remoendo até o clique.

## Visual DNA

**Paleta (uso exato):**
- Fundo: bege papel editorial (#F4EFE6) ou off-black (#1A1A1A) — visual de "artigo/revista" ou "dossiê"
- Texto principal: preto grafite (#2A2A2A) sobre bege, ou branco quente sobre preto
- Destaque da revelação: amarelo editor (#E8C547) em highlight/underline
- Palavra "SECRET"/"NINGUÉM CONTOU"/"ESCONDIDO": itálico ou com borda pontilhada
- CTA: contorno simples + seta — estilo "continue lendo"

**Tipografia:**
- Headline: serif editorial (Playfair Display, Georgia) OU serif condensada (Publico) — tom jornalístico
- Subheadline: serif regular itálica
- "…" ou reticências dramáticas em tamanho extra
- CTA: Inter Medium, estilo link

**Iluminação (se houver produto):** moody editorial — side light 60°, sombra longa, estética "still-life" de revista gourmet. Specular mínimo.

**Fundo:** papel craft com 5% grain — textura de página real. Pequenas marcas sutis (linhas, pontos) para leitor editorial.

**Saturação:** baixa-média. Apenas o destaque amarelo tem saturação média. Resto em tom editorial neutro.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Header (8%): tag pequena "ESTUDO / NENHUM MÉDICO TE CONTOU / DOSSIÊ"
2. Headline 60% serif grande, 2-3 linhas, terminando com reticências "…" ou "(…continua)"
3. Um elemento visual pequeno (produto discreto OU ícone editorial) na lateral ou canto
4. Subhead 1 linha itálica — pista adicional mas não revelação
5. CTA sutil estilo "ler mais" com seta, não botão pesado
6. Microcopy de fonte/credencial no rodapé

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-10%: tag
- 10-65%: Headline grande ocupando boa parte do frame
- 65-75%: elemento visual pequeno
- 75-85%: subhead itálica
- 85-92%: CTA link com seta
- 92-100%: microcopy credencial

**16:9:** PARCIALMENTE SUPORTADO (Taboola native — é o habitat natural). Headline à esquerda 60%, thumbnail à direita 40%. Exportar também em 1200x628 para máxima distribuição.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial Curiosity Gap ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} (or {TOPIC} angle).

COMPOSITION (magazine-article layout):
- Background: paper {BG_PRIMARY} with 5% subtle paper grain texture, mimicking a real printed page
- Top 8%: small all-caps tag "{TAG_LABEL}" (e.g., "ESTUDO RECENTE", "DOSSIÊ", "NENHUM MÉDICO CONTOU") in {BADGE_BG} with a small hairline underline
- Headline area (10-60%): large editorial serif headline "{CURIOSITY_HEADLINE}" in grafite {TEXT_PRIMARY} (Playfair Display / Publico style), 2 to 3 lines, ending with dramatic ellipsis "..." — one key word "{HIGHLIGHT_WORD}" has a {TEXT_PRIMARY_2} highlighter mark behind it
- Side/corner element (60-75%): {HERO_SCENE}
- Subhead (75-85%): italic serif hint "{SUBHEAD_HINT}" (one line, does NOT reveal the answer)
- CTA (85-92%): simple outlined link-style CTA with text "{CTA_TEXT}" (e.g., "CONTINUAR LENDO") and a small right arrow, no heavy button
- Bottom (92-100%): small gray credential microcopy "{CREDENTIAL_MICROCOPY}" (e.g., source, study name, doctor name)

STYLE:
- Editorial, magazine, dossier — reads as journalism, not advertising
- Moody still-life photography if product present, not studio-bright
- All text correct spelling mandatory, ellipsis deliberately open
- Never reveal the answer — the gap is the asset
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline with ellipsis
2. Highlight word with yellow marker
3. Subhead italic
4. CTA link with arrow
5. Credential microcopy (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (0-10%): tag in small caps
- Middle (10-65%): Headline dominant, ellipsis at end, yellow highlight on keyword
- 65-75%: visual element small
- 75-85%: italic subhead
- 85-92%: CTA link with arrow
- 92-100%: credential microcopy

Everything else (editorial palette, typography, grain) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | não | — | `"Creatina Douravita"` (opcional — formato pode ser topic-first) |
| `TOPIC` | sim | — | `"creatina depois dos 55"` |
| `PRODUCT_HERO_VISUAL` | não | — | `"open notebook with scientific graph, side-lit"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"journalistic"` / `"dossier"` |
| `TAG_LABEL` | sim | `"ESTUDO RECENTE"` | `"DOSSIÊ"` / `"NENHUM MÉDICO CONTOU"` |
| `CURIOSITY_HEADLINE` | sim | — | `"O estudo de Harvard que mostrou o que muda na massa muscular depois dos 55..."` |
| `HIGHLIGHT_WORD` | sim | — | `"Harvard"` / `"55"` |
| `SUBHEAD_HINT` | sim | — | `"E por que 87% dos médicos ainda não comentam com pacientes."` |
| `CTA_TEXT` | sim | `"CONTINUAR LENDO"` | `"VER O ESTUDO"` / `"DESCOBRIR"` |
| `CREDENTIAL_MICROCOPY` | sim | — | `"Fonte: Journal of Strength, 2023"` |
| `TONE` | sim | `"editorial"` | `"editorial"` / `"journalistic"` / `"conspirational-soft"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (editorial séria):**
```
Um estudo de Harvard mostrou algo que mudou a forma como médicos recomendam creatina para adultos acima de 55.

A surpresa não foi o efeito. Foi COMO ele acontece.

→ Ler o resumo (3 minutos)
```

**Primary Text — Variação B (mistério leve):**
```
A gente achou que sabia tudo sobre creatina.

Até ler um estudo de 2023 com 1.400 adultos acima de 55.

O resultado específico deixou pesquisadores confusos — por isso o Washington Post chamou de "rethink".

Tem link pro artigo aqui.
```

**Primary Text — Variação C (gap puro):**
```
87% das pessoas acima de 55 tomam creatina errado.

Não é quantidade. Não é marca. É o horário.

Explico no link.
```

**Título do anúncio (headline):**
- A: `O estudo que mudou a recomendação`
- B: `87% toma creatina no horário errado`
- C: `Harvard reviu creatina acima de 55`

## Variações A/B do Formato

1. **V1 — Off-black papel:** fundo preto papel #1A1A1A com texto creme — visual "dossiê secreto", converte melhor em nicho de longevidade biohacker.
2. **V2 — Número como gancho:** headline começando com estatística ("87% dos...") — CTR mais alto em feed, mas menos "editorial".
3. **V3 — Duplo loop:** headline com 2 reticências (meio + fim) — aumenta intensidade do gap mas risco de parecer clickbait.

## Compliance (BR)

- **CDC Art. 37:** se usa "estudo mostra" ou cita universidade, tem que existir estudo real e ser citado na landing — inventar é propaganda enganosa.
- **Meta Ads:** policy de "sensational content" — evitar "o que médicos não querem que você saiba" (conspiração), usar framing editorial neutro.
- **Produto saúde (Douravita):** alegações baseadas em estudos científicos devem ter registro/doi — citar fonte verificável é obrigatório.

## Export Specs

- Formato: PNG (preferido — textura de papel precisa preservar grain) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F371-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay:
- Seta dentro do CTA link
- QR code
- Logo da marca em miniatura
- DOI ou link do estudo citado
- URL / short link
- Selos editoriais (se houver parceria)

## Erros Comuns

1. **Revelar a resposta na headline:** "Creatina aumenta massa em 12%" mata o gap. A headline PRECISA ficar aberta.
2. **Clickbait sem entrega:** prometer revelação e não entregar na landing → queima domínio e Meta Ad account.
3. **Fonte inventada:** citar "Harvard" sem estudo real = ban. Sempre ter citação verificável na landing.
