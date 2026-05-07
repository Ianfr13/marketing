---
id: F481
template_version: 2.0
name: Impact Number / Stat Card
category: Nonprofit & Social Impact
subcategory: Impact Communication
industry: multi
ad_type: static
angles: [autoridade, prova-numerica, impacto, credibilidade]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [brand-awareness, lead-gen, social-proof, nonprofit-credibility]
avoid_for: [conversao-direta-ecom, b2b-enterprise-tecnico, humor-playful]
event_tags: [annual-report, impact-campaign, awareness-month]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumbnail", aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
  unsupported:
    - { id: gdn_mobile_banner,      reason: "320x50 — número grande não cabe" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: gdn_leaderboard,        reason: "728x90 — cifra perde impacto em estreito" }
    - { id: fb_right_column,        reason: "Low-res — número grande pixela" }
---

# Impact Number / Stat Card

Anúncio estático centrado em UM número grande que comunica impacto — "127 mil refeições servidas", "R$ 2,4 mi arrecadados", "1 em cada 4 crianças". Formato dominante em campanhas de nonprofit, impacto social, relatórios anuais e posicionamento de autoridade.

## Psicologia

- **Ancoragem numérica:** cifra grande e específica fixa na memória mais do que afirmação qualitativa — "127.342" é mais crível que "mais de 100 mil".
- **Autoridade por quantificação:** números precisos sinalizam rigor e transparência, aumentando trust em marcas sociais e de causa.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cor sólida da causa (azul #1E3A8A, verde #047857, vermelho #B91C1C) ou branco #FFFFFF com número em cor
- Número grande: ocupa 50-60% da altura, em cor de contraste total
- Texto secundário: branco #FFFFFF sobre fundo colorido, ou #111827 sobre branco
- CTA: amarelo #FBBF24 ou branco sobre fundo colorido

**Tipografia:**
- Número: Montserrat Black condensada OR serif display (Playfair Black) — duas variantes (moderno vs institucional)
- Label/legenda: Inter Regular 18-22pt
- CTA: Inter SemiBold 18-22pt

**Iluminação:** formato flat-design, sem produto físico. Sem lighting tradicional. Se houver ilustração/ícone de apoio, stroke flat 2px na cor de contraste.

**Fundo:** cor sólida com 2% noise para evitar banding. Opcional: textura sutil (linho, papel) em 3% opacity para feeling "documento institucional".

**Saturação:** fundo saturado da causa, número em branco puro OU número saturado sobre fundo branco. Contraste WCAG AAA obrigatório.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 12%: micro-label da fonte/período ("RELATÓRIO 2025" ou "EM 12 MESES")
2. Centro absoluto (30-75% da altura): NÚMERO GIGANTE, alinhado ao centro, ocupando 55% da altura
3. Abaixo do número (75-85%): legenda explicativa em 1-2 linhas ("refeições servidas", "crianças impactadas")
4. Bottom 85-95%: CTA retangular ou faixa com "{CTA_TEXT}"
5. Micro-footer: nome da organização + ano

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px, bottom 250px
- 15-22%: Micro-label
- 22-70%: Número gigante centralizado, ocupa ~48% da altura do safe area
- 70-82%: Legenda explicativa
- 82-92%: CTA full-width

**16:9 (wide — yt_masthead, taboola_feed_thumbnail):**
- Layout split: número à esquerda (60% da largura), legenda + CTA empilhados à direita
- Número ainda dominante mas rebalanceado para horizontal
- Legenda em coluna direita com hierarquia: micro-label, legenda principal, CTA

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an Impact Number / Stat Card poster in {ASPECT_RATIO} aspect ratio for {ORGANIZATION_NAME}.

COMPOSITION (centered vertical stack):
- Background: solid saturated {CAUSE_COLOR} (deep blue #1E3A8A, forest green #047857, or brand cause color) with subtle 2% film grain overlay and optional 3% institutional paper texture, no banding
- Top (8-15%): small uppercase micro-label "{SOURCE_LABEL}" in Inter SemiBold with wide letter tracking, white #FFFFFF or off-white
- Center (30-75%): enormous impact number "{IMPACT_NUMBER}" in Montserrat Black condensed ultra-bold typography, solid flat white #FFFFFF, occupying approximately 55% of image height, perfectly centered horizontally, no shadow on number, crisp edges
- Below number (75-85%): explanatory caption "{IMPACT_CAPTION}" in Inter Regular 18-22pt, white, max 2 lines, describing what the number represents
- Bottom (85-95%): rectangular CTA bar or button in saturated yellow #FBBF24 with dark text "{CTA_TEXT}" in Inter SemiBold, or simple underlined call-to-action text in white
- Tiny footer: "{ORGANIZATION_NAME} — {YEAR}" in small Inter Regular white at 70% opacity

STYLE:
- Clean institutional poster design, editorial rigor, documentary credibility
- All text elements use solid flat colors with correct spelling mandatory
- No product photography — this is a pure typographic impact card
- Serious, trustworthy, authoritative tone — the number carries the weight
- Scroll-stopping via typographic mass — readable at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Impact number
2. Impact caption
3. CTA
4. Source label
5. Organization footer (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- 15-22%: Micro-label "{SOURCE_LABEL}" centered uppercase
- 22-70%: Impact number "{IMPACT_NUMBER}" centered, occupying ~48% of safe height, white Montserrat Black on saturated background
- 70-82%: Caption "{IMPACT_CAPTION}" centered in 1-2 lines
- 82-92%: Full-width yellow CTA bar with "{CTA_TEXT}"

Everything else (style, palette, typography rules) identical to base.
```

### Override 16:9 (yt_masthead, taboola)

```
Replace COMPOSITION with horizontal split:
- Left 60% of width: impact number "{IMPACT_NUMBER}" vertically centered, occupying ~70% of left-panel height
- Right 40% of width: stacked from top — "{SOURCE_LABEL}" (small uppercase), "{IMPACT_CAPTION}" (medium 2-3 lines), "{CTA_TEXT}" as button, organization footer at bottom

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `ORGANIZATION_NAME` | sim | — | `"Instituto Douravita"` |
| `IMPACT_NUMBER` | sim | — | `"127.342"` / `"R$ 2,4 mi"` / `"1 em 4"` |
| `IMPACT_CAPTION` | sim | — | `"refeições servidas em 2025"` |
| `SOURCE_LABEL` | sim | `"RELATÓRIO 2025"` | `"EM 12 MESES"` / `"DADOS CONSOLIDADOS"` |
| `CAUSE_COLOR` | sim | `"#1E3A8A"` | `"#047857"` / `"#B91C1C"` / `"#1E3A8A"` |
| `YEAR` | sim | `"2025"` | `"2025"` |
| `TONE` | sim | `"institutional"` | `"institutional"` / `"urgent"` / `"celebratory"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"DOE AGORA"` | `"SAIBA MAIS"` / `"VER RELATÓRIO"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-cause"` | `"nonprofit-cause"` / `"b2b-authority"` |
| `PRODUCT_STYLE` | sim | `"institutional"` | `"institutional"` / `"modern"` / `"editorial"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (institucional):**
```
42.800 idosos 55+ receberam informação gratuita sobre saúde e longevidade em 2025.

Isso é o que o Instituto Douravita entregou no último ano — e é também o que a gente quer dobrar em 2026.

Veja o relatório completo no link.
```

**Primary Text — Variação B (narrativa):**
```
Por trás de 42.800 está uma Maria de 62 anos que aprendeu sobre creatina pela primeira vez. Um seu Pedro de 70 que entendeu o papel da proteína.

São vidas, não números.

Leia o relatório.
```

**Primary Text — Variação C (convite a continuar):**
```
42.800 pessoas em um ano.

Imagina o que a gente faz com a sua ajuda em 2026?

Descubra no relatório — link na bio.
```

**Título do anúncio (headline):**
- A: `42.800 vidas impactadas em 2025`
- B: `Nosso impacto em números`
- C: `Relatório 2025 — Instituto Douravita`

## Variações A/B do Formato

1. **V1 — Fundo branco, número colorido:** inverte paleta — fundo #FFFFFF, número em azul #1E3A8A. Mais moderno/editorial, menos institucional pesado.
2. **V2 — Serif display:** troca Montserrat Black por Playfair Black para tom mais "jornalístico/fundação tradicional".
3. **V3 — Grid de 3 números:** em vez de 1 cifra dominante, 3 números menores alinhados (ex: "42.800 / 17 estados / R$ 3,2 mi"). Mais denso, melhor para relatório anual consolidado.

## Compliance (BR)

- **CDC + LGPD:** números devem ser auditáveis — mencionar fonte ("Relatório anual auditado") ou link para dados brutos.
- **Meta Ads:** conta de nonprofit deve ter categoria "Social Issues" se cifra relaciona a causa política/social. Marcas DTC evitar se não é campanha de impacto real.
- **Produto saúde (Douravita Instituto):** se claim é "X pessoas melhoraram de saúde", ANVISA exige comprovação científica. Preferir "X pessoas impactadas com informação" (ação, não resultado fisiológico).

## Export Specs

- Formato: PNG (preserva nitidez do número grande) ou JPG 94% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F481-{org-slug}-{numero}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Ícone/seta dentro do botão CTA
- QR code para relatório
- Logo da organização em miniatura
- Termos legais / fonte dos dados em fonte pequena
- URL / short link
- Selos de certificação (GuideStar, OSCIP, etc.)

## Erros Comuns

1. **Número redondo demais:** "100 mil" parece estimativa; "97.432" parece dado. Preferir número específico.
2. **Caption ambígua:** "127 mil" sem unidade ou sujeito confunde. Sempre "X unidades de Y em período Z".
3. **CTA de conversão agressiva:** formato é autoridade/awareness; "Compre agora" quebra tom. Usar "Saiba mais", "Doe", "Ver relatório".
