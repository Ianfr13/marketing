---
id: F528
template_version: 2.0
name: Seasonal Trigger / Sazonal
category: E-Commerce & DTC
subcategory: Seasonal Campaign
industry: multi
ad_type: static
angles: [sazonalidade, urgencia, contextual, timing]
funnel_stages: [tofu, mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [campanhas-sazonais, picos-venda, timing-perfeito, calendar-marketing]
avoid_for: [sempre-verde, b2b-enterprise, cold-audience-sem-contexto]
event_tags: [black-friday, natal, ano-novo, dia-das-maes, dia-dos-pais, volta-as-aulas, inverno, verao]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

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
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — visual sazonal agressivo viola editorial" }
    - { id: taboola_midarticle,     reason: "Native — badges de evento são reprovados" }
    - { id: yt_masthead,            reason: "Formato 16:9 — hierarquia sazonal otimizada para feed vertical" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para tema sazonal + produto" }
    - { id: gdn_mobile_banner,      reason: "320x50 — ilegível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — elementos sazonais perdem impacto" }
---

# Seasonal Trigger / Sazonal

Anúncio estático tematizado para um momento do calendário (Black Friday, Natal, Dia das Mães, Inverno, Volta às Aulas). Cores, ornamentos e headline remetem à data, combinando urgência temporal com identificação contextual do prospect.

## Psicologia

- **Contextualização temporal:** o cérebro processa o criativo como "sobre agora" — ativação imediata sem esforço cognitivo de tradução.
- **Social sync:** todo mundo está pensando no evento — criativo sazonal se conecta a conversa coletiva e aumenta salience.

## Visual DNA

**Paleta (uso exato):**
Paleta depende da season. Defaults por tag:
- **Black Friday:** preto #0A0A0A + amarelo-flash #FACC15 + branco #FFFFFF
- **Natal:** vermelho profundo #B91C1C + verde-pinho #166534 + dourado #D4A574 + creme #FDF6E3
- **Ano Novo:** preto #0A0A0A + dourado metálico #EAB308 + champagne #FEF3C7
- **Dia das Mães:** rosa-pó #F9A8D4 + terracota #C96442 + creme #FDF2F8
- **Inverno:** azul-glacial #1E40AF + branco gelo #F0F9FF + cinza-prata #9CA3AF
- **Verão:** coral #F97316 + amarelo praia #FBBF24 + turquesa #22D3EE

**Tipografia:**
- Headline: depende do tom — Playfair Bold (Natal/Dia das Mães), Archivo Black (Black Friday), Didot (premium Ano Novo)
- Selo-data: Montserrat Black caixa alta, 28pt
- CTA: Inter Bold caixa alta, 24pt

**Iluminação:** produto com key light natural; ornamentos sazonais renderizados flat-design ao redor. Drop shadow ângulo 90°, blur 24px, 25% opacidade.

**Fundo:** gradiente ou cor sólida da season + 4% noise. Ornamentos temáticos: flocos de neve, folhas de pinheiro, corações, fogos de artifício — renderizados em linha fina (2px) e opacidade 30-60%.

**Ícones/Ornamentos:** bordas ornamentadas nos cantos (estilo wreath no Natal, sparkles no Ano Novo). Badge circular de data ("25/12" ou "BLACK NOV 29") no canto superior.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10%: badge circular da season + nome da data
2. Ornamentos decorativos nos cantos (30-60% opacidade)
3. Headline (10-28%): tema sazonal + produto (ex: "CHEGOU O NATAL DA FORÇA")
4. Produto hero (28-68%): centro, com contextualização sazonal (embrulho, fita, elementos temáticos ao fundo discretos)
5. Sub-benefício ou oferta (68-78%): "Kit Natal Douravita" ou similar
6. CTA (78-92%): retangular, cor da season
7. Bottom 10%: microcopy de timing ("Até 24/12" ou "Black Week")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-22%): badge da data + headline
- Middle (22-65%): produto hero com ornamentos sazonais
- 65-78%: sub-benefício/oferta
- 78-90%: CTA full-width
- Ornamentos laterais em toda a altura

**16:9:** NÃO SUPORTADO. Formato sazonal funciona melhor em feed vertical. Usar F527 (Evergreen) para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Seasonal ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} themed around {SEASON_TAG}.

COMPOSITION (horizontal layout):
- Background: color palette and gradient specific to {SEASON_TAG}: {SEASON_PALETTE_HEX}, with 4% noise texture, and delicate thematic ornaments at 40% opacity in corners ({SEASON_ORNAMENTS})
- Top (6-15%): small circular badge with season date "{SEASON_BADGE}" in Montserrat Black uppercase 28pt, rotated -6 degrees for energy
- Headline (15-30%): "{HEADLINE}" in {SEASON_HEADLINE_FONT} bold uppercase for Black Friday or serif elegant for Christmas, white or dark contrast depending on background, max 2 lines, centered
- Hero product (30-70%): photographic shot of {PRODUCT_HERO_VISUAL} centered with season-themed context (ribbon/wrap for Christmas, gold confetti for New Year, flowers for Mother's Day, ice mist for Winter), key light 45 degrees, specular highlight, drop shadow 90 degrees 24px blur 25% opacity
- Sub-offer (70-80%): "{SUB_OFFER}" in clean bold typography contrast color
- CTA (82-92%): rectangular button in season accent color with white or dark bold text "{CTA_TEXT}"
- Bottom (92-98%): microcopy "{TIMING_MICROCOPY}" in thin legible typography

STYLE:
- Seasonal brand-right aesthetic, not cheesy cliché
- All text uses solid flat colors with correct spelling mandatory
- Ornaments are subtle, not overwhelming — product still dominates
- Product photography retains editorial quality despite thematic framing
- Scroll-stopping: season-specific colors cut through non-seasonal feed
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Headline
3. Season badge
4. Sub-offer
5. CTA
6. Ornaments and timing microcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stacked layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-22%): season badge + headline in 2 lines
- Middle (22-65%): product hero with subtle season ornaments at sides
- 65-78%: sub-offer centered
- 78-90%: full-width CTA in season color
- Bottom (90-98%): timing microcopy

Everything else (style, palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar of creatine with gold label, wrapped with red velvet ribbon"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"thematic"` | `"thematic"` / `"premium"` / `"playful"` |
| `SEASON_TAG` | sim | — | `"natal"` / `"black-friday"` / `"dia-das-maes"` / `"ano-novo"` / `"inverno"` / `"verao"` |
| `SEASON_PALETTE_HEX` | sim | — | `"deep Christmas red #B91C1C, pine green #166534, gold #D4A574"` |
| `SEASON_ORNAMENTS` | sim | — | `"delicate pine branches and golden stars in corners"` |
| `SEASON_HEADLINE_FONT` | sim | — | `"Playfair Display"` (Natal/Mães) or `"Archivo Black"` (BF) |
| `SEASON_BADGE` | sim | — | `"NATAL 2026"` / `"BLACK WEEK"` |
| `HEADLINE` | sim | — | `"O PRESENTE QUE DÁ FORÇA"` |
| `SUB_OFFER` | sim | — | `"Kit Natal Douravita"` |
| `TIMING_MICROCOPY` | sim | — | `"Até 24 de dezembro"` |
| `TONE` | sim | `"festive"` | `"festive"` / `"urgent"` / `"warm"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"GARANTIR"` | `"COMPRAR AGORA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (presente):**
```
Presente que importa: força pra viver os anos bons.

Kit Natal Douravita — creatina premium + embalagem de presente.

Pedido até 18/12 chega antes do Natal. 🎄
```

**Primary Text — Variação B (auto-presente):**
```
Esse ano, o presente é pra você.

Kit Natal Douravita: creatina 300g com embalagem especial e cartão.

Se não puder se dar de presente agora, quando?
```

**Primary Text — Variação C (direto):**
```
Natal Douravita chegou.

Creatina 300g + embalagem presente. Até 24/12.
```

**Título do anúncio (headline):**
- A: `Presente de Natal Douravita`
- B: `Kit Natal — só até 24/12`
- C: `Natal com mais força`

## Variações A/B do Formato

1. **V1 — Black Friday Edition:** paleta preto + amarelo-flash, tipografia Archivo Black agressiva, selo "BLACK FRIDAY" grande ao topo. Urgência pura.
2. **V2 — Mother's Day Soft:** paleta rosa-pó + terracota, serifa delicada, cenário floral, tom afetivo. Premium feminino.
3. **V3 — Winter Wellness:** paleta azul-glacial + branco, ornamentos de flocos, headline sobre imunidade. Funciona em maio-agosto no Brasil.

## Compliance (BR)

- **CDC + Art. 37:** ofertas sazonais com prazo precisam cumprir o prazo. Se "entrega até 24/12" for prometido, logística real deve sustentar.
- **Meta Ads:** temas como Natal/Páscoa ok; certas datas (Halloween) têm menor engajamento no BR. Black Friday aprovado.
- **Produto saúde (Douravita):** evitar temas que sugiram "presente de emergência médica". Manter tom festivo/de cuidado.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F528-{produto-slug}-{season-tag}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicionar em overlay via Figma/Canva:
- Seta/ícone CTA
- QR code
- Logo Douravita miniatura
- Disclaimer legal
- URL / short link
- Selos ANVISA/ABNT

## Erros Comuns

1. **Season genérica ou errada:** usar ornamento de neve em campanha de verão (BR) trava percepção. Alinhar clima/season BR, não hemisfério norte.
2. **Ornamentos excessivos:** 60% de decoração sobrepondo o produto destrói a foto. Manter ornamentos a 30-60% opacidade nos cantos, nunca sobre o produto.
3. **Timing sem data concreta:** "por tempo limitado" sazonal é fraco — sempre incluir data ("até 24/12", "só nesta Black Week").
