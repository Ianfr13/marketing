---
id: F327
template_version: 2.0
name: Student / Senior Discount
category: E-Commerce & DTC
subcategory: Segmented Discount
industry: multi
ad_type: static
angles: [segmentacao, inclusao, beneficio-elegivel, empatia]
funnel_stages: [mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, segmentado-55-plus, segmentado-estudante, lead-gen]
avoid_for: [produto-mass-sem-segmento-claro, premium-luxo-fechado]
event_tags: [volta-as-aulas, setembro-senior, aniversario-idoso]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native 16:9 — mensagem de elegibilidade complexa perde legibilidade" }
    - { id: taboola_midarticle,     reason: "Native — CTA + desconto parece retail e não content" }
    - { id: yt_masthead,            reason: "16:9 não acomoda headline + elegibilidade + CTA" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para critério de elegibilidade" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — mesma limitação" }
    - { id: fb_right_column,        reason: "Low-res desktop — detalhes de elegibilidade ilegíveis" }
---

# Student / Senior Discount

Anúncio estático que oferece desconto específico para um segmento demográfico elegível — estudantes (carteirinha UNE/ISIC) ou seniors (55+/60+). Usa pertencimento de grupo + economia direcionada para ativar conversão em audiência bem segmentada.

## Psicologia

- **Identidade de grupo ativada:** "isso é para pessoas como eu" dispara auto-identificação — o prospect se vê no anúncio antes de avaliar o produto.
- **Reciprocidade + reconhecimento:** a marca "reconhece" uma condição (ser estudante, ser senior) e oferece algo em troca — cria sensação de justiça e cuidado, não caridade.

## Visual DNA

**Paleta (uso exato — varia por segmento):**
- **Senior 55+:** fundo bege-creme quente (#F5E6D3) ou azul sereno (#CBDDE8), texto navy #0F172A — cores acolhedoras, contraste gentil
- **Estudante:** fundo amarelo vibrante (#FCD34D) ou azul estudantil (#3B82F6), texto escuro + acento energético
- Acento de desconto: vermelho amigável (#EF4444) ou verde sucesso (#16A34A)
- CTA: alto contraste com fundo — geralmente navy sobre bege ou branco sobre azul

**Tipografia:**
- Número do desconto: Anton ou Impact ultra-bold
- Headline: Montserrat Bold para senior (legibilidade), Archivo Black para estudante (energia)
- Body: Inter Regular em tamanho generoso (18-22pt) — especialmente para 55+
- Elegibilidade: Inter SemiBold

**Iluminação:** produto com luz soft a 45° topo-direita, evita sombras duras — tom acolhedor. Rostos (se presentes) em iluminação soft key com fill forte (sem drama, sem idade enfatizada negativamente para senior).

**Shadow:** ângulo 45°, blur 15px, preto 25% — presença sutil.

**Fundo:** textura limpa (3-5% grain) para transmitir modernidade sem parecer "catálogo de terceira idade" ou "folder escolar".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal):**
1. Top-left: chip "55+" ou "ESTUDANTE" com ícone discreto (sol nascente, diploma)
2. Headline principal (Centro-Top): "DESCONTO PARA QUEM JÁ FAZ HISTÓRIA" ou equivalente, 2 linhas max
3. Centro-esquerda: produto hero (40% largura) com luz soft
4. Centro-direita: bloco "XX% OFF" gigante em cor de acento
5. Bottom: CTA + elegibilidade clara ("Válido com apresentação da carteirinha" / "Informe sua idade no checkout")

**9:16 (vertical):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-25%): Chip de segmento + Headline
- 25-55%: Produto hero centralizado com desconto "XX% OFF" lateral ou sobreposto
- 55-75%: Lista vertical com 2-3 bullets de como ativar + elegibilidade
- 75-88%: CTA full-width
- 88-98%: Microcopy legal e elegibilidade

**16:9:** NÃO SUPORTADO. Elegibilidade + CTA + desconto requer verticalidade. Migrar para formato banner (F321 adaptado).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Student or Senior Discount ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, segment "{SEGMENT_LABEL}".

COMPOSITION (horizontal layout):
- Background: warm accessible palette — {PRIMARY_BG_HEX} solid to {SECONDARY_BG_HEX} soft gradient, with 4% grain for tactile feel
- Top-left chip: rounded rectangle {CHIP_BG_HEX} with text "{SEGMENT_LABEL}" in {CHIP_TEXT_HEX} Montserrat Bold, and small segment icon ({SEGMENT_ICON_DESCRIPTION})
- Headline "{HEADLINE}" top-center, {HEADLINE_COLOR_HEX} Montserrat Bold, 2 lines max, legible at 200px thumbnail size
- Center-left (40% width): photorealistic hero of {PRODUCT_HERO_VISUAL} with soft diffused key light from top-right at 45 degrees, warm color temperature, gentle drop shadow at 45 degrees 15px blur 25% opacity
- Center-right: massive discount callout "{DISCOUNT_PERCENT}% OFF" in {ACCENT_HEX} Anton ultra-bold, rotated 0 degrees (clean, not aggressive), occupying 30% of frame height, "PARA {SEGMENT_LABEL}" in smaller text below
- Bottom center: rectangular CTA button in {CTA_COLOR} with white bold text "{CTA_TEXT}"
- Below CTA: eligibility microcopy "{ELIGIBILITY_TEXT}" in Inter SemiBold {MICROCOPY_COLOR_HEX}

STYLE:
- Warm respectful commercial design, dignified not patronizing
- For 55+: generous type size (minimum 18pt body), high contrast, no stereotyped imagery
- For student: energetic but clean, avoid infantilizing visuals
- Solid flat text colors, only product has photographic lighting
- Correct spelling mandatory
- Scroll-stopping via palette contrast to feed chrome, not via aggressive saturation
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Segment chip
2. Discount callout
3. Headline
4. Product hero
5. CTA
6. Eligibility microcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Segment chip + Headline stacked center-aligned
- Middle-upper (25-55%): Product hero centered with discount callout overlaid bottom-right
- Middle-lower (55-75%): Two to three eligibility bullets stacked vertically
- Lower (75-88%): CTA button full-width
- Bottom (88-98%): Eligibility microcopy

Everything else (palette, soft lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Multivitamínico Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"amber glass supplement bottle, 60 capsules, clean white cap"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium-warm"` | `"premium-warm"` / `"student-energetic"` |
| `SEGMENT_LABEL` | sim | — | `"55+"` / `"ESTUDANTE"` / `"60+"` |
| `SEGMENT_ICON_DESCRIPTION` | sim | — | `"minimal sun-rise icon"` / `"simple diploma icon"` |
| `DISCOUNT_PERCENT` | sim | — | `"20"` (mínimo 10) |
| `PRIMARY_BG_HEX` | sim | — | `"#F5E6D3"` (senior) / `"#FCD34D"` (estudante) |
| `SECONDARY_BG_HEX` | sim | — | `"#E8D6B8"` / `"#FBBF24"` |
| `ACCENT_HEX` | sim | — | `"#EF4444"` (vermelho) / `"#16A34A"` (verde) |
| `HEADLINE_COLOR_HEX` | sim | — | `"#0F172A"` (navy) |
| `CHIP_BG_HEX` | sim | — | `"#0F172A"` |
| `CHIP_TEXT_HEX` | sim | — | `"#FFFFFF"` |
| `CTA_COLOR` | sim | — | `"#0F172A"` |
| `HEADLINE` | sim | — | `"20% PARA QUEM JÁ FEZ A LIÇÃO DE CASA DA VIDA"` |
| `CTA_TEXT` | não | `"QUERO MEU DESCONTO"` | `"ATIVAR BENEFÍCIO"` |
| `ELIGIBILITY_TEXT` | sim | — | `"Informe sua idade no checkout. Válido com CPF."` |
| `MICROCOPY_COLOR_HEX` | sim | — | `"#374151"` |
| `TONE` | sim | `"warm-respectful"` | `"warm-respectful"` (senior) / `"fresh-energetic"` (student) |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (reconhecimento):**
```
A gente respeita quem chegou nos 55 com intenção de seguir inteiro.

Por isso: 20% em todo o catálogo Douravita, para sempre, para quem tem 55+ no CPF.

Não é promoção. É o preço certo para quem não tem mais tempo a perder com atalho errado.
```

**Primary Text — Variação B (pragmática):**
```
55+? Seu desconto de 20% já está ativo no checkout. É só colocar o CPF.

Multivitamínico, Creatina, Colágeno, Magnésio — toda a linha.

Preço que respeita a fase.
```

**Primary Text — Variação C (direta):**
```
20% OFF para 55+.
Permanente. Toda a linha Douravita.
CPF e pronto — sem carteirinha, sem cadastro.

Clica e confere.
```

**Título do anúncio (headline):**
- A: `20% permanente para 55+`
- B: `Desconto eterno, respeito consciente`
- C: `Seu CPF já vale 20% aqui`

## Variações A/B do Formato

1. **V1 — Rosto Real:** substitui "desconto flutuante" por foto real de uma pessoa 55+/estudante sorrindo, olhando para o CTA. Aumenta identificação e CTR em ~20% segundo NNGroup.
2. **V2 — Split Segmento:** divide frame em dois — um lado "55+" outro "Aposentado" com desconto ajustado por sub-segmento. Para operações com múltiplos programas.
3. **V3 — Senior Premium Dark:** inverte para fundo navy #0F172A + texto dourado. Percebido como "benefício executivo, não desconto retalho" — evita connotação de caridade.

## Compliance (BR)

- **Estatuto do Idoso (10.741/2003):** desconto para 60+ é direito em várias categorias — oferecer é ok, mas não pode ser pior que o mínimo legal.
- **CDC + Art. 37:** critério de elegibilidade deve estar claro na comunicação — senão, propaganda enganosa.
- **LGPD:** coletar idade/CPF para validação exige consentimento e finalidade específica no checkout.
- **Meta Ads:** evitar linguagem que estereotipe negativamente idade/situação — pode ser reprovado por "discriminatory content".

## Export Specs

- Formato: JPG 92% (paleta warm comprime bem) — PNG se usar texto ultra-fino
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F327-{produto-slug}-{segmento}-{desconto}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

- Ícone de segmento vetorizado (sol/diploma)
- Seta/ícone do CTA
- Logo Douravita
- QR code
- Disclaimer completo de elegibilidade
- Selos regulatórios (ANVISA se saúde)

## Erros Comuns

1. **Imagem estereotipada de senior:** avô jogando xadrez no parque de bengala = hostil ao prospect real 55+ ativo. Usar pessoas vibrantes, sem marcadores caricatos.
2. **Desconto muito pequeno (<10%):** segmento inteiro não se move por 5%. Mínimo recomendado: 10-15% para 55+ (retention), 20%+ para estudante (sensível a preço).
3. **Elegibilidade burocrática:** pedir "envie foto da carteirinha" trava 70% das conversões. Preferir validação por CPF/idade no checkout, auto-aplicado.
