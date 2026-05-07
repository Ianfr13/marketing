---
id: F229
template_version: 2.0
name: Sustainability / Eco Packaging
category: Food & Beverage
subcategory: ESG & Brand Values
industry: food
ad_type: static
angles: [sustentabilidade, valores, diferenciacao, lifestyle]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [brand-awareness, posicionamento-valores, lead-gen, diferenciacao]
avoid_for: [bofu-urgente, liquidacao, b2b-enterprise-commodity]
event_tags: [earth-day, sustainability-week, launch, esg-report]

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
    - { id: yt_masthead,            reason: "Stack de stats de impacto + produto não respira em masthead" }
    - { id: gdn_leaderboard,        reason: "728x90 — stats ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res desktop — textura de embalagem eco perde detalhe" }
---

# Sustainability / Eco Packaging

Anúncio estático que comunica valores ESG da marca (embalagem reciclável, ingredientes sustentáveis, carbono neutro) através de produto hero sobre fundo natural, stats de impacto ambiental e selos de certificação. Usar para posicionamento de marca em público consciente, diferenciação vs commodity e captura de segmento premium-valores.

## Psicologia

- **Identidade moral:** consumidor que escolhe produto eco-friendly compra uma versão de si mesmo ("sou quem se importa") — marca vira extensão dessa identidade.
- **Prova via número concreto:** "5 garrafas PET recicladas" é processado como fato; "sustentável" isolado é ignorado como jargão.

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde-musgo profundo (#3D5A3F) OU bege terra (#C8B99C) — tons "natural wild"
- Produto hero: embalagem em cores naturais (papel kraft, vidro, plástico reciclado visível)
- Accent verde folha: #4A7C59 para stats e linhas
- Texto principal: off-white quente (#F5F0E8) sobre fundo escuro
- Selos certificadores: círculos brancos com borda verde
- CTA: verde escuro (#3D5A3F) com texto off-white

**Tipografia:**
- Headline: Poppins SemiBold, 44pt
- Stats numéricas: Anton condensed, 160pt em verde claro
- Labels dos stats: Inter Medium uppercase letter-spacing 0.1em, 18pt
- Corpo descritivo: Lora Regular italic, 22pt line-height 1.6
- CTA: Inter SemiBold uppercase, 22pt

**Iluminação do produto:** natural daylight 5000K lateral 45°, **soft** com difusor, sem specular dramático. Folhas/musgo ao redor do produto em luz coincidente. Contact shadow 50° blur 35px verde-escuro 20%.

**Fundo:** textura orgânica (folhagem, musgo, tecido linho) com leve desfoque nas bordas. Ou sólido com pequenos elementos naturais (folhas, galhos) compondo as margens.

**Saturação:** tudo natural, nunca neon. Verde profundo + tons terra = confiança ambiental.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 12%: Headline "EMBALAGEM QUE VOLTA PRA NATUREZA"
2. Centro (40%): produto hero à esquerda sobre folhagem/musgo; à direita 2-3 stats verticais ("100%", "ZERO", "5")
3. Labels dos stats abaixo de cada número em caps pequena ("RECICLÁVEL", "PLÁSTICO VIRGEM", "GARRAFAS RECICLADAS POR POTE")
4. Corpo descritivo em 2-3 linhas Lora italic
5. Base (15%): row de 3-4 selos circulares certificadores (FSC, Vegan, Carbon Neutral, Reciclável)
6. Rodapé: CTA verde full-width

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: Headline
- 12-50%: Produto hero centralizado sobre folhagem
- 50-72%: Stats em stack vertical (3 números grandes centrados)
- 72-82%: Corpo descritivo
- 82-90%: Row de selos certificadores
- 90-95%: CTA

**16:9 (SUPORTADO — taboola_feed_thumbnail, taboola_midarticle):**
- Layout horizontal: produto à esquerda (40%), painel direito (55%) com stats em row horizontal + corpo + selos + CTA

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an earthy Sustainability / Eco Packaging ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (natural-values layout):
- Background: deep moss green #3D5A3F or earthy beige {BG_COLOR}, with organic texture of foliage/linen/moss in soft focus around the edges (vignetted), no neon or synthetic elements
- Top (8-18%): headline "{HEADLINE}" in Poppins SemiBold, off-white #F5F0E8, max 2 lines centered
- Upper-center (18-58%): left half contains photorealistic hero of {PRODUCT_HERO_VISUAL} (emphasizing recycled material, kraft texture, glass, or refillable design) resting on moss or natural linen, natural 5000K daylight side key light at 45 degrees, soft diffuser, contact shadow at 50 degrees with 20% opacity in dark green; right half contains 3 stacked impact stats — "{STAT_1_NUMBER}" in Anton condensed leaf green #4A7C59 with label "{STAT_1_LABEL}" in Inter Medium uppercase beneath, then "{STAT_2_NUMBER}" with "{STAT_2_LABEL}", then "{STAT_3_NUMBER}" with "{STAT_3_LABEL}"
- Middle (58-72%): descriptive body "{BODY_DESCRIPTION}" in Lora Regular italic off-white, 2-3 short lines, centered
- Lower (72-88%): horizontal row of 4 circular certification seals "{CERT_SEALS}" with icons, each on a white circle with green #4A7C59 border
- Bottom strip (90-98%): full-width CTA button in solid deep green #3D5A3F with off-white bold text "{CTA_TEXT}"

STYLE:
- Natural / earthy ESG aesthetic, confidence without preachiness
- Product texture (kraft, glass, matte) is visually tactile and believable
- All text elements use solid flat colors with correct spelling mandatory
- Foliage/texture NEVER covers product or stats — supporting role
- Scroll-stopping via contrast of numbers against green mossy backdrop
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Product hero
2. Three impact stats
3. Headline
4. Body description
5. Certification seals
6. CTA button

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (8-18%): Headline "{HEADLINE}" centered off-white
- Upper-middle (18-50%): Product hero centered on natural foliage, same lighting
- Middle (50-72%): Three stats stacked vertically, each with large Anton leaf-green number + uppercase label
- Lower-middle (72-82%): Body description "{BODY_DESCRIPTION}" in Lora italic centered
- Lower (82-90%): Row of 4 certification circular seals
- Bottom (90-95%): CTA full-width deep green button

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (Taboola)

```
Replace COMPOSITION with horizontal two-panel layout:
- Left panel (40% width): Product hero on natural surface, full height
- Right panel (55% width): Headline at top, 3 stats in horizontal row, body description, row of seals, CTA button — all stacked
- 20px margin between panels

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"kraft paper jar with minimal green label, bamboo scoop beside, resting on fresh moss and eucalyptus sprigs"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"natural"` | `"natural"` / `"minimalist"` / `"premium-earth"` |
| `HEADLINE` | sim | — | `"EMBALAGEM QUE VOLTA PRA NATUREZA"` |
| `STAT_1_NUMBER` | sim | — | `"100%"` |
| `STAT_1_LABEL` | sim | — | `"RECICLÁVEL"` |
| `STAT_2_NUMBER` | sim | — | `"ZERO"` |
| `STAT_2_LABEL` | sim | — | `"PLÁSTICO VIRGEM"` |
| `STAT_3_NUMBER` | sim | — | `"5"` |
| `STAT_3_LABEL` | sim | — | `"GARRAFAS PET POR POTE"` |
| `BODY_DESCRIPTION` | sim | — | `"Cada pote reaproveita 5 garrafas PET pós-consumo. Papel kraft certificado FSC. Zero virgin plastic."` |
| `CERT_SEALS` | sim | — | `"FSC, Reciclável, Vegan, Carbon Neutral"` |
| `TONE` | sim | `"values"` | `"values"` / `"editorial"` / `"scientific"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `BG_COLOR` | sim | `"#3D5A3F"` | `"#C8B99C"` (terra clara) |
| `CTA_TEXT` | não | `"CONHEÇA NOSSO IMPACTO"` | `"BAIXE O RELATÓRIO ESG"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (prova concreta):**
```
Cada pote da nossa creatina reaproveita 5 garrafas PET pós-consumo.

Não é marketing — é o jeito como a embalagem é feita. Papel kraft certificado FSC, zero plástico virgem, 100% reciclável.

Relatório completo de impacto no link.
```

**Primary Text — Variação B (valores):**
```
A gente podia ter continuado com pote de plástico comum. Escolheu não.

Douravita Creatina 300g Eco — embalagem 100% reciclável, feita de PET reaproveitado. Mesma pureza, pegada ambiental menor.

Mudança importa quando vem com número.
```

**Primary Text — Variação C (chamada à ação):**
```
ZERO plástico virgem. 100% reciclável. 5 garrafas PET por pote.

Essa é a nova Creatina Douravita 300g Eco.

Se sustentabilidade importa pra você, tá na hora da gente conversar.
```

**Título do anúncio (headline):**
- A: `Creatina com embalagem reciclável`
- B: `Zero plástico virgem — Douravita Eco`
- C: `5 garrafas PET viram 1 pote`

## Variações A/B do Formato

1. **V1 — Fundo Terra Bege:** troca #3D5A3F por #C8B99C bege terra. Tom "artisanal rural" em vez de "floresta". Use para marcas com herança agricultural.
2. **V2 — Só 1 Stat Dominante:** em vez de 3 stats verticais, 1 stat gigante ("5 GARRAFAS POR POTE") ocupando 40% da imagem. Mais impacto, menos prova.
3. **V3 — Splash Comparativo (Velho vs Novo):** esquerda mostra pote plástico antigo, direita mostra pote kraft novo, com seta entre eles. Funciona melhor para lançamento de nova embalagem.

## Compliance (BR)

- **CDC + Lei 12.305/2010 (Resíduos Sólidos):** "100% reciclável" exige certificação técnica; "biodegradável" idem. Alegação falsa = greenwashing, sujeito a multa.
- **Selos certificadores:** só usar logos oficiais com licença (FSC, I'm Green, Cradle to Cradle). Imitação é infração.
- **Meta Ads:** ESG claims passam se específicos e verificáveis; "mais sustentável" sozinho é reprovado por vaguenness.
- **ANVISA:** substituição de embalagem não requer reavaliação sanitária se material aprovado para contato com alimento.

## Export Specs

- Formato: PNG (texturas orgânicas preservam melhor) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F229-{produto-slug}-eco-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logos oficiais dos selos certificadores (FSC, Cradle to Cradle, I'm Green)
- Logo da marca em miniatura (rodapé)
- URL / short link para relatório ESG
- Asterisco + disclaimer "*fonte: relatório de impacto 2025"
- QR code para rastreabilidade do lote
- Ícone vetorial de reciclagem (se certificado)

## Erros Comuns

1. **Claims vagos ("sustentável", "eco-friendly"):** sem número concreto, cérebro ignora como greenwashing. Sempre acompanhar de stat mensurável.
2. **Tipografia ou cor neon:** destrói o posicionamento. Paleta terra, nunca roxo/rosa/neon mesmo em accent.
3. **Selos falsos ou não licenciados:** risco legal + reputacional. Só usar certificações reais com licença em dia.
