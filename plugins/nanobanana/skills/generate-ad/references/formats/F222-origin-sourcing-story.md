---
id: F222
template_version: 2.0
name: Origin / Sourcing Story
category: Food & Beverage
subcategory: Provenance & Storytelling
industry: food
ad_type: static
angles: [storytelling, autenticidade, procedencia, confianca]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [brand-awareness, posicionamento-premium, storytelling, diferenciacao]
avoid_for: [bofu-urgente, liquidacao, b2b-enterprise]
event_tags: [launch, harvest-season, heritage]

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
    - { id: taboola_feed_thumbnail, name: "Taboola Feed",         aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_midarticle,     name: "Taboola Mid-article",  aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: yt_masthead,            reason: "Texto narrativo longo fica ilegível em placement wide de vídeo" }
    - { id: gdn_leaderboard,        reason: "728x90 — storytelling não cabe" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — foto de fazenda perde riqueza" }
---

# Origin / Sourcing Story

Anúncio estático cinematográfico que conta a origem de um ingrediente ou do produto através de uma foto evocativa (fazenda, plantação, produtor local) sobreposta com texto narrativo curto. Usar para posicionar marca como artesanal/premium, construir confiança em audiência fria e diferenciar commodity por procedência.

## Psicologia

- **Transferência de autenticidade:** rosto/mão do produtor + paisagem real ativam autenticidade percebida; produto herda a legitimidade do local.
- **Narrativa ativa memória:** formatos que contam "de onde vem" geram retenção 3x maior que specs técnicos — o cérebro arquiva histórias, não listas.

## Visual DNA

**Paleta (uso exato):**
- Foto de origem: cores naturais levemente dessaturadas (-10%) tonalidade warm (estilo documentário)
- Overlay de contraste: gradiente vertical preto (0% top → 60% bottom) para legibilidade do texto
- Texto principal: branco quebrado (#F5F0E8)
- Accent: dourado envelhecido (#A87C3A) para linha divisória e localização
- Badge "ORIGEM": terracota (#B85C3A) caixa retangular estreita

**Tipografia:**
- Headline narrativa: Playfair Display ou Cormorant Garamond itálico, 48pt
- Subtítulo/localização: Inter Medium letter-spacing 0.15em uppercase, 18pt
- Corpo narrativo: Lora Regular, 22pt line-height 1.5
- CTA: Inter SemiBold, 20pt uppercase

**Iluminação da cena:** foto capturada em golden hour (luz dourada 45° lateral) OU overcast natural suave. Evitar flash, evitar sol a pino. Grão de filme sutil 4% para textura "documentário".

**Fundo:** foto documental full-bleed (campo, fazenda, mãos trabalhando). Gradient overlay preto do topo-meio até base garante leitura do texto inferior.

**Saturação:** foto geral -10% saturação, +5% warmth; skin tones preservados naturais.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Foto full-bleed de origem (plantação, mãos do produtor, paisagem rural)
2. Gradient overlay vertical preto aumentando em direção à base
3. Top-right: badge "ORIGEM" terracota rotacionado 0° em retângulo estreito
4. Base 45%: título narrativo em serif itálico "Do campo ao seu pote"
5. Abaixo: linha dourada fina horizontal
6. Corpo de 2-3 linhas em Lora descrevendo o lugar + produtor
7. Localização em caixa alta micro (ex: "MINAS GERAIS · BRASIL")
8. CTA em texto underline no rodapé (não botão)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 20%: Badge "ORIGEM" + headline narrativo curto
- 20-70%: Foto documentário ocupa o centro, mais alta
- 70-90%: Gradient preto com corpo narrativo + localização
- 90-100%: CTA em texto underline

**16:9 (SUPORTADO — taboola_feed_thumbnail, taboola_midarticle):**
- Layout horizontal: foto full à esquerda (60%), painel escuro sólido à direita (40%) com toda a narrativa + badge + localização empilhados
- Sem gradient overlay; painel sólido preto quebrado (#1A1410) faz a divisão limpa

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cinematic Origin / Sourcing Story ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (full-bleed documentary layout):
- Full-frame background: photorealistic documentary-style photograph of {ORIGIN_SCENE_VISUAL}, captured in golden hour side light from 45 degrees warm 3800K, natural colors desaturated by 10%, warmth +5%, subtle 4% film grain texture overlay, authentic skin tones, shallow depth of field on subject
- Gradient overlay: vertical gradient from fully transparent at top to 60% black at bottom for text legibility, darkest area occupies bottom 45% of frame
- Top-right corner: small terracotta #B85C3A rectangular badge with white bold uppercase text "{ORIGIN_BADGE_TEXT}"
- Bottom area (starting ~55%): narrative headline "{NARRATIVE_HEADLINE}" in Playfair Display italic serif, off-white #F5F0E8, max 2 lines
- Below headline: thin aged-gold #A87C3A horizontal line, 200px wide
- Beneath line: body narrative "{NARRATIVE_BODY}" in Lora regular, off-white, 2-3 short lines
- Below body: location text "{LOCATION_LABEL}" in Inter Medium uppercase with wide letter-spacing, smaller and aged-gold color
- Bottom: CTA "{CTA_TEXT}" in Inter SemiBold uppercase with underline, off-white — NOT a button, pure text link style

STYLE:
- Cinematic documentary photography, National Geographic / editorial travel magazine feel
- Authenticity over polish — mild imperfection acceptable (weathered hands, uneven terrain)
- All text elements use solid flat colors with correct spelling mandatory
- Typography hierarchy: narrative serif italic is HERO, everything else supports
- Scroll-stopping via warmth and story, not shock
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Origin scene photograph
2. Narrative headline
3. Body narrative
4. Location label
5. Origin badge
6. CTA link

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-25%): Terracotta "{ORIGIN_BADGE_TEXT}" badge + narrative headline "{NARRATIVE_HEADLINE}" in Playfair italic, off-white
- Upper-middle (25-70%): Documentary origin photograph "{ORIGIN_SCENE_VISUAL}" centered, full-width, same grading
- Lower-middle (70-90%): Gradient black overlay with body narrative "{NARRATIVE_BODY}" + location "{LOCATION_LABEL}" + gold line above
- Bottom (90-95%): CTA "{CTA_TEXT}" underlined link

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (Taboola)

```
Replace COMPOSITION with horizontal two-panel layout:
- Left panel (60% width): Documentary photograph of origin scene full height
- Right panel (40% width): Solid dark warm charcoal #1A1410 background with all narrative text stacked vertically: terracotta badge at top, Playfair italic headline, gold line, Lora body, location, CTA link at bottom
- No gradient overlay on photo side

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `ORIGIN_SCENE_VISUAL` | sim | — | `"weathered hands of an older farmer holding freshly harvested ingredients, farm landscape blurred behind, warm sunset light"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"artisanal"` | `"artisanal"` / `"premium"` / `"heritage"` |
| `ORIGIN_BADGE_TEXT` | sim | `"ORIGEM"` | `"FROM THE SOURCE"` |
| `NARRATIVE_HEADLINE` | sim | — | `"Do campo ao seu pote"` |
| `NARRATIVE_BODY` | sim | — | `"Cada lote da nossa creatina passa pelo mesmo laboratório em São Paulo há 8 anos. Mesma fórmula, mesma gente, mesmo cuidado."` |
| `LOCATION_LABEL` | sim | — | `"SÃO PAULO · BRASIL"` |
| `TONE` | sim | `"cinematic"` | `"cinematic"` / `"intimate"` / `"heritage"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | não | `"CONHEÇA NOSSA HISTÓRIA"` | `"DESCUBRA A ORIGEM"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `ACCENT_COLOR_OVERRIDE` | não | `"#A87C3A"` | `"#C9A961"` (dourado brilhante) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (storytelling):**
```
Toda Creatina Douravita começa no mesmo laboratório em São Paulo, com a mesma equipe, há 8 anos.

A gente escolheu estabilidade em vez de rotatividade. Mesma fórmula testada, mesmo padrão de pureza, lote a lote.

É por isso que você sente diferença desde a primeira semana.
```

**Primary Text — Variação B (transparência):**
```
A gente poderia terceirizar mais barato. Escolhemos não.

Nossa creatina é produzida no mesmo laboratório há 8 anos — rastreabilidade completa, testes de pureza em cada lote, nada de caixa preta.

Se quiser ver o laudo, a gente manda.
```

**Primary Text — Variação C (intimista):**
```
Conhecer quem faz muda o que você consome.

Creatina Douravita — mesmo laboratório, mesma gente, mesmo cuidado desde 2017.

Vale ler a história.
```

**Título do anúncio (headline):**
- A: `Conheça a origem da nossa creatina`
- B: `Mesmo laboratório há 8 anos`
- C: `De São Paulo pra você`

## Variações A/B do Formato

1. **V1 — Preto e Branco:** converta foto de origem para P&B com grão +8%. Amplifica tom documentário/heritage. Use quando `TONE: heritage`.
2. **V2 — Polaroid Sobreposto:** em vez de foto full-bleed, mostre uma foto polaroid sobre fundo kraft (#C4A87A) com texto ao redor. Tom "caderno de anotações" artesanal.
3. **V3 — Mapa + Pin:** substitua foto por ilustração minimalista de mapa do Brasil com pin na cidade de origem e pequenas fotos circulares dos produtores. Menos emocional, mais informativo.

## Compliance (BR)

- **CDC + Art. 37:** declarações de origem ("fabricado em X", "ingredientes do Y") devem ser verificáveis com nota fiscal de matéria-prima.
- **Meta Ads:** fotos documentais raramente são reprovadas. Texto narrativo abaixo de 20% do frame (estava em regra antiga, hoje é recomendação).
- **ANVISA (suplementos):** narrativa pode falar de produção e qualidade, mas não prometer "pureza 100%", "eficácia superior" sem laudo registrado.

## Export Specs

- Formato: JPG 90% (foto tolera compressão) ou PNG se tipografia muito densa
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F222-{produto-slug}-{origem-slug}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em miniatura (rodapé canto)
- Selo certificador (ISO, GMP, orgânico)
- Asterisco disclaimer "*lote 2025/03, consulte rastreabilidade"
- URL / short link para página de origem
- QR code para laudo laboratorial
- Pequena assinatura manuscrita estilizada do fundador

## Erros Comuns

1. **Foto stock genérica de "fazenda":** leitor detecta stock em <1s. Precisa parecer foto específica do produtor real — iluminação natural, imperfeições humanas.
2. **Texto narrativo muito longo:** se passa de 3 linhas no corpo, lê como artigo e ninguém lê. Compressão brutal: uma virada de frase forte.
3. **CTA como botão saturado:** destrói tom editorial. Manter CTA como texto sublinhado discreto — formato é awareness, não bofu.
