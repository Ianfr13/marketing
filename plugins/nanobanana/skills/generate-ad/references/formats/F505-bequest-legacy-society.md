---
id: F505
template_version: 2.0
name: Bequest / Legacy Society
category: Nonprofit & Causes
subcategory: Planned Giving & Legacy
industry: multi
ad_type: static
angles:
- legado
- transcendencia
- permanencia
- identidade-moral
- patrimonio-afetivo
funnel_stages:
- mofu
- bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- planned-giving
- legacy-society-enrollment
- high-value-donor-warm
- estate-planning-lead
avoid_for:
- audience-cold
- impulso-transacional
- audiencia-18-35
event_tags:
- international-legacy-month
- year-end-giving
- estate-planning-week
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
  - id: taboola_midarticle
    name: Taboola Mid-Article
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: ig_reels_cover
    reason: Audiência 55+ consome menos Reels; ROI baixo
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para narrativa de legado
  - id: gdn_mobile_banner
    reason: 320x50 — formato contemplativo precisa respiro visual
  - id: fb_right_column
    reason: Low-res desktop inadequado para paleta sóbria
template_color_defaults:
  BG_PRIMARY: '#F4EFE6'
  BG_SECONDARY: '#1F3A34'
  TEXT_PRIMARY: '#C9A961'
  TEXT_MUTED: '#2E1A0F'
  CTA_BG: '#C9A961'
  CTA_TEXT: '#FFFFFF'
---

# Bequest / Legacy Society

Anúncio estático contemplativo que convida doadores consolidados a incluir a organização em testamento ou inventário. Estética sóbria e elegante, foco em permanência intergeracional. Usar em mofu/bofu com audiência madura (55+), já relacionada com a causa, em campanhas de planned giving e legacy society.

## Psicologia

- **Transcendência (terror management):** o desejo de deixar marca após a morte é um gatilho profundo; a causa vira veículo de permanência simbólica.
- **Herança moral intergeracional:** ver imagem de continuidade (jovem ao lado de idoso, mãos de diferentes idades) ativa identidade de "quem eu sou para quem vem depois".

## Visual DNA

**Paleta (uso exato):**
- Fundo: creme #F4EFE6 ou verde jade escuro #1F3A34 (sobriedade institucional)
- Texto principal: marrom escuro #2E1A0F ou branco off #F9F6F0
- Acento: dourado envelhecido #C9A961 (sugere permanência, patrimônio)
- Linha fina decorativa: dourado em contorno de 1px

**Tipografia:**
- Headline: serif elegante (Playfair Display, Cormorant Garamond), não caixa alta, itálico em palavra-chave
- Subheadline: serif regular
- CTA: sans-serif SemiBold (Inter/Montserrat SemiBold), tracking aberto
- Fine print: serif light

**Iluminação do motivo:** luz suave de janela (natural, manhã), fill quente, nenhuma sombra dura. Estética "fine art photography" com profundidade de campo rasa.

**Fundo:** texturas orgânicas sutis — página de livro, madeira desgastada, pedra envelhecida. Nunca digital ou moderno.

**Saturação:** paleta dessaturada 25%, tons pastel profundos. Ouro é o único brilho.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Imagem motivo à esquerda (45% da largura) — mão jovem segurando mão idosa, árvore antiga, vitrine de acervo, objeto com significado
2. Lado direito: headline em serif elegante, 2-4 linhas, palavra-chave em itálico
3. Linha fina dourada horizontal separando headline de subheadline
4. Subheadline curta abaixo da linha
5. CTA em botão linha-fina dourada (outline) com texto escuro
6. Logo da organização discreto no topo esquerdo

**9:16 (vertical — ig_stories, fb_stories):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-25%: logo da organização centralizado
- 25-55%: imagem motivo centralizada, borda dourada fina
- 55-70%: headline serif centralizado em 3-4 linhas
- 70-80%: linha dourada horizontal + subheadline
- 80-92%: CTA botão outline dourado

**16:9 (Taboola — wide):** suportado. Layout: motivo à esquerda 35%, headline centrado 45%, CTA à direita 20%. Mantém tipografia serif mas reduz linhas para 2.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an elegant contemplative legacy society static ad in {ASPECT_RATIO} aspect ratio for the program "{LEGACY_PROGRAM_NAME}".

COMPOSITION (horizontal layout):
- Left 45% of frame: fine-art photograph of {LEGACY_SYMBOL_DESCRIPTION}, soft natural window light from the side in early morning, shallow depth of field, warm fill, desaturated 25 percent, no hard shadows
- Background texture: subtle cream paper grain {BG_PRIMARY} OR deep jade {BG_SECONDARY} with muted vignette
- Right 55%: headline "{HEADLINE}" in elegant serif typography (Playfair Display style), 2 to 4 lines, mixed case not uppercase, with key word "{EMPHASIS_WORD}" rendered in italic aged {TEXT_PRIMARY}
- Horizontal thin gold line (1px) {TEXT_PRIMARY} below headline spanning 60% of right column width
- Below the gold line: subheadline "{SUBHEADLINE}" in serif regular, dark brown {TEXT_MUTED}, 1 to 2 lines
- Lower right: outline CTA button with thin gold border {CTA_BG}, transparent fill, dark brown text "{CTA_TEXT}" in sans-serif semibold with open tracking
- Top-left corner: small organization logo in dark brown, discreet

STYLE:
- Fine-art editorial photography, institutional sobriety, heritage aesthetic
- Patina, permanence, generational timelessness — never modern or digital feel
- All UI text elements are solid flat colors with correct spelling mandatory
- Only the symbol photo has photographic lighting; all typography flat
- Paper grain background, no hard digital gradients
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Legacy symbol photograph
2. Headline with italic emphasis word
3. Gold divider line
4. Subheadline
5. CTA button
6. Organization logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-25%): small organization logo centered in dark brown
- Middle-upper (25-55%): legacy symbol photograph centered, thin gold border frame
- Middle (55-70%): headline "{HEADLINE}" centered in elegant serif, mixed case, 3 to 4 lines, "{EMPHASIS_WORD}" in italic gold
- Middle-lower (70-80%): horizontal gold line + subheadline "{SUBHEADLINE}" centered in serif regular
- Bottom (80-92%): centered outline CTA button with gold border and dark brown text

Everything else (palette, paper grain, typography rules, light quality) identical to base.
```

### Override 16:9 (Taboola wide)

```
Replace COMPOSITION with wide three-column layout:
- Left 35%: legacy symbol photograph, same fine-art lighting
- Center 45%: headline "{HEADLINE}" in serif, 2 lines maximum, italic emphasis word in gold, gold divider, short subheadline
- Right 20%: outline gold CTA button vertically centered

Everything else identical to base. Ensure text legibility at 628px height.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `LEGACY_PROGRAM_NAME` | sim | — | `"Sociedade do Legado Douravita"` |
| `LEGACY_SYMBOL_DESCRIPTION` | sim | — | `"weathered young hand gently holding an elderly hand, soft window light, both hands emerging from neutral linen background"` |
| `HEADLINE` | sim | — | `"O que voce deixa\nquando voce vai\npermanece"` |
| `EMPHASIS_WORD` | sim | — | `"permanece"` |
| `SUBHEADLINE` | sim | — | `"Inclua nossa causa em seu testamento e atravesse geracoes."` |
| `CTA_TEXT` | sim | `"CONHECER O PROGRAMA"` | `"FALAR COM NOSSA EQUIPE"` |
| `TONE` | sim | `"contemplative-elegant"` | `"contemplative-elegant"` / `"reverent"` / `"warm-legacy"` |
| `PRODUCT_CATEGORY` | sim | `"planned-giving"` | `"planned-giving"` / `"legacy-society"` / `"nonprofit"` |
| `PRODUCT_STYLE` | sim | `"heritage-fine-art"` | `"heritage-fine-art"` / `"institutional-serif"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `PALETTE_VARIANT` | não | `"cream-gold"` | `"cream-gold"` / `"jade-gold"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (contemplativa):**
```
Há causas que pedem presença. E há causas que pedem permanência.

A Sociedade da Longevidade reúne pessoas que escolheram incluir a Douravita em seus testamentos — porque entenderam que envelhecer com dignidade é uma herança que se ensina, não se improvisa.

Converse com nossa equipe de planejamento sucessório. Sem pressão, sem custo. Só informação.
```

**Primary Text — Variação B (direta + institucional):**
```
Deixar parte do seu patrimônio para uma causa é mais simples do que parece.

Nossa equipe de planejamento sucessório conversa com você e seu advogado, explica as implicações fiscais, e garante que sua vontade seja respeitada.

A Sociedade da Longevidade já reúne 124 famílias no Brasil. Entre em contato para conhecer.
```

**Primary Text — Variação C (afetiva):**
```
Minha avó me ensinou a envelhecer. Eu quero que seus netos aprendam o mesmo.

Se você também quer deixar algo além de bens — a Sociedade da Longevidade existe pra isso. Planejamento sucessório assessorado, com foco em causa.
```

**Título do anúncio (headline):**
- A: `Um legado que atravessa gerações`
- B: `Sociedade da Longevidade — conheça`
- C: `Seu testamento pode ensinar longevidade`

## Variações A/B do Formato

1. **V1 — Jade Escuro Institucional:** fundo creme → verde jade #1F3A34 + texto off-white + ouro mantido. Tom mais institucional/universitário. Melhor em campanhas com fundações estabelecidas.
2. **V2 — Retrato em vez de Mãos:** trocar mãos por retrato fine-art de um membro real da legacy society (com placa "membro desde 2018"). Social proof emocional. Exige autorização de imagem.
3. **V3 — Árvore como Símbolo:** motivo passa a ser árvore antiga com raiz visível (metáfora de linhagem). Mais abstrato, performa em cold-warm transition.

## Compliance (BR)

- **Meta Ads — Special Ad Category:** legacy giving não cai em categoria especial, mas precisa evitar promessas de retorno financeiro. Nada de "invista", "rende", "lucre".
- **CDC + Direito Sucessório:** anúncios envolvendo testamento DEVEM deixar claro que não substituem assessoria jurídica. Incluir em fine print "Consulte seu advogado para validade jurídica do instrumento sucessório".
- **LGPD:** captação de leads de planned giving deve ter opt-in específico + canal de exclusão. Dados sensíveis (patrimônio) exigem cuidado redobrado.

## Export Specs

- Formato: PNG (preservar tipografia serif nítida) ou JPG 95% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F505-{programa-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay (Figma/Canva):
- Seta/ícone dentro do CTA
- QR code para agendamento com equipe
- Logo da organização em miniatura (rodapé com CNPJ)
- Fine print jurídico ("*este material é informativo e não substitui assessoria jurídica")
- URL curto / short link
- Selos regulatórios (OSCIP, certificação ABONG)

## Erros Comuns

1. **Tom comercial:** palavras como "oportunidade", "rentável", "investimento" destroem a gravitas — legacy exige vocabulário de permanência (legado, herança, continuidade).
2. **Rosto sorridente brilhante:** quebra a contemplação. Preferir rostos serenos em semiperfil, mãos, objetos. Expressão deve ser de reflexão, não alegria.
3. **Paleta moderna/digital:** gradientes vibrantes ou fontes sans-serif pesadas matam a sensação de herança. Manter serif + paleta envelhecida + texturas orgânicas.
