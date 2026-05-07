---
id: F500
template_version: 2.0
name: Climate / Environment Action
category: Nonprofit & Causes
subcategory: Climate & Environment
industry: multi
ad_type: static
angles: [urgency, future, climate, authority, generational-responsibility]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [brand-awareness, lead-gen, petition-signup, donor-acquisition]
avoid_for: [flash-sale, premium-luxo, greenwashing-sensitive-brand]
event_tags: [earth-day, cop-summit, amazon-fires-response, world-environment-day]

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
    - { id: taboola_feed_thumbnail, name: "Taboola Thumbnail",   aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
  unsupported:
    - { id: taboola_feed_square,    reason: "Native — urgência climática violenta demais para square native editorial" }
    - { id: taboola_midarticle,     reason: "Native — mid-article pede sobriedade" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para imagem impactante" }
    - { id: gdn_mobile_banner,      reason: "320x50 — insuficiente" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res desktop perde impacto da fotografia ambiental" }
---

# Climate / Environment Action

Anúncio estático de ativismo climático — fotografia impactante da natureza (floresta, gelo, rio) com overlay de dado científico e chamada à ação direta. Visual National Geographic com urgência contemporânea. Usar em campanhas em torno de eventos ambientais (COP, Dia da Terra) e para causas verdes que buscam ampliar base de apoiadores.

## Psicologia

- **Sublime + urgência:** imagem majestosa da natureza ativa o senso de sublime ("isso é maior que eu"); o dado científico acoplado converte reverência em ação imediata.
- **Responsabilidade geracional:** enquadrar a causa como "decisão de 10 anos" desativa o freio da paralisia e transfere o custo de não-agir para as próximas gerações (viés de legacy reverso).

## Visual DNA

**Paleta (uso exato):**
- Fundo: fotografia natural dominante (floresta densa verde #1B4332, gelo glacial azul #7FBDDA, rio barrento marrom-ouro)
- Overlay: gradiente escuro vindo de baixo 60% opacidade
- Texto primário: branco puro #FFFFFF
- Destaque: verde-ativista #86EFAC ou laranja-alerta #FB923C
- CTA: verde sólido #16A34A com texto branco

**Tipografia:**
- Headline: sans-serif bold editorial (Inter Bold, Source Sans Bold)
- Estatística: sans-serif ultra-bold condensada (Anton, Barlow Condensed)
- Fonte científica: sans-serif itálica pequena
- CTA: sans-serif bold

**Iluminação da fotografia natural:** luz dourada de golden hour ou blue hour — nunca meio-dia flat. Profundidade de campo ampla para mostrar escala.

**Fundo:** fotografia cinematográfica saturada +10%. Se não houver foto, substituir por ilustração pintada à mão com mesma paleta.

**Saturação:** alta na fotografia, neutra no texto.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Fotografia natural em frame inteiro (ex: topo da floresta amazônica em golden hour)
2. Gradiente escuro sobre os 60% inferiores
3. Topo-esquerda: kicker "AMAZÔNIA · ABRIL 2026"
4. Meio-inferior: estatística gigante em destaque verde (ex: "-13%")
5. Headline explicativa bold em 2 linhas abaixo
6. Fonte científica itálica pequena
7. CTA rectangular verde base-esquerda "Assinar a Petição"
8. Logo da causa canto inferior-direito pequeno

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Fotografia em frame inteiro vertical
- Gradiente escuro inferior 50%
- Top 12%: kicker
- 50-65%: estatística gigante
- 65-80%: headline explicativa
- 80-87%: fonte científica
- 87-95%: CTA full-width
- 97%: logo

**16:9 (wide — yt_masthead, taboola, gdn_billboard):**
- SUPORTADO. Layout landscape:
- Fotografia horizontal em frame inteiro
- Gradient escuro à esquerda 60%
- Esquerda: estatística + headline + CTA empilhados
- Direita: fotografia pura respira
- Canto inferior-direito: logo

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a powerful climate action nonprofit ad in {ASPECT_RATIO} aspect ratio for {CAUSE_NAME}.

COMPOSITION (horizontal layout):
- Background: cinematic full-frame nature photograph of {NATURE_SCENE}, shot in golden hour or blue hour with deep saturation plus 10 percent, wide depth of field showing epic scale, photojournalism quality
- Dark gradient overlay starting from bottom at 60 percent black opacity fading upward to clear, concentrated on bottom 60 percent of frame
- Top-left corner (8 percent): small-caps kicker "{KICKER}" in white sans-serif tracked
- Middle-lower (22 percent height): massive statistic "{STAT_NUMBER}" in ultra-bold condensed sans-serif (Anton / Barlow Condensed style) in activist green #86EFAC or alert orange #FB923C (whichever {HIGHLIGHT_COLOR}), left-aligned
- Below statistic: explanatory headline "{HEADLINE}" in bold editorial sans-serif (Inter Bold style) solid white, 2 lines max, left-aligned
- Below headline: scientific source citation "{SOURCE}" in italic white sans-serif small scale
- Bottom-left (10 percent): rectangular solid activist green #16A34A CTA button with white bold text "{CTA_TEXT}"
- Bottom-right corner: small white wordmark logo of "{CAUSE_NAME}"

STYLE:
- National Geographic editorial polish, climate-campaign urgency
- All text elements use solid flat colors with correct spelling mandatory
- Only the nature photograph has photographic richness; typography stays flat bold
- Cinematic color grading on the nature scene, natural tones preserved
- Feels like a documentary poster, not a donation banner
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Nature photograph
2. Statistic number
3. Headline
4. CTA button
5. Source citation
6. Kicker and logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Nature photograph fills entire vertical frame, cinematic
- Dark gradient overlay from bottom 60 percent fading upward
- Top area (10-18%): kicker "{KICKER}" centered white
- 50-65%: massive statistic "{STAT_NUMBER}" in {HIGHLIGHT_COLOR} centered
- 65-80%: headline "{HEADLINE}" centered white bold, 3 lines
- 80-87%: source citation "{SOURCE}" centered italic white
- 87-95%: full-width green CTA button
- 97%: small cause logo centered

Everything else (photograph, gradient, saturation) identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola / GDN Billboard)

```
Wide horizontal layout:
- Full-frame cinematic nature photograph
- Dark gradient overlay covering left 60 percent
- Left side (40 percent width): statistic + headline stacked + CTA button below, all left-aligned
- Right 55 percent: clean photograph with no overlay
- Bottom-right corner: small cause logo
- Top-left: kicker

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CAUSE_NAME` | sim | — | `"Instituto Douravita Ambiental"` |
| `NATURE_SCENE` | sim | — | `"dense Amazon rainforest canopy at golden hour with river glinting below"` |
| `KICKER` | sim | — | `"AMAZÔNIA · ABRIL 2026"` |
| `STAT_NUMBER` | sim | — | `"-13%"` |
| `HEADLINE` | sim | — | `"de floresta nativa em uma década."` |
| `SOURCE` | sim | — | `"Fonte: INPE · MapBiomas 2025"` |
| `HIGHLIGHT_COLOR` | sim | `"#86EFAC"` | `"#86EFAC"` / `"#FB923C"` |
| `CTA_TEXT` | sim | `"Assinar a Petição"` | `"Apoiar a Causa"` / `"Doar Agora"` |
| `TONE` | sim | `"urgent-documentary"` | `"urgent-documentary"` / `"reverent"` / `"alarm"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-climate"` | `"nonprofit-climate"` |
| `PRODUCT_STYLE` | sim | `"nat-geo"` | `"nat-geo"` / `"painted-illustration"` / `"aerial"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (dado + ação):**
```
13% da Amazônia perdida em 10 anos.

Não é dado de ativista, é do INPE. E a cada hora, mais 340 campos de futebol somem — sem nada no lugar além de pasto degradado.

Assinamos uma petição pela suspensão imediata de licenças de desmatamento em áreas protegidas. Adicione seu nome.
```

**Primary Text — Variação B (responsabilidade geracional):**
```
Seu filho de 10 anos vai ter 20 em 2036.

A Amazônia que ele vai herdar depende de decisões que a gente toma nos próximos 24 meses.

A petição é simples, legal e pressiona o Congresso a votar o marco temporal ambiental. Leva 30 segundos.
```

**Primary Text — Variação C (curto):**
```
-13% de Amazônia em 10 anos.
E a próxima década?

Assina a petição.
```

**Título do anúncio (headline):**
- A: `Amazônia Perdeu 13% em 10 Anos`
- B: `Assine Pela Amazônia — 30 Segundos`
- C: `A Floresta Não Espera`

## Variações A/B do Formato

1. **V1 — Destaque Laranja-Alerta:** troque verde #86EFAC por laranja #FB923C. Sensação de alarme mais intensa, apropriada para eventos críticos (queimadas, vazamentos).
2. **V2 — Ilustração Pintada:** substitua fotografia por ilustração digital estilo "WWF poster anos 80" — aquarela, tons terrosos, imprecisão propositada. Diferencia no feed saturado de fotos.
3. **V3 — Vista Aérea:** use imagem aérea (drone ou satélite) mostrando contraste de área desmatada vs preservada lado a lado. Visualização direta do dado.

## Compliance (BR)

- **CDC Art. 37:** estatística e fonte devem ser exatas (INPE, MapBiomas, PRODES). Número desatualizado = greenwashing reverso.
- **Meta Ads:** categoria "Social Issues" exige declaração de patrocinador + verificação de identidade da causa. Temas de desmatamento são especialmente escrutinados no Brasil.
- **LGPD:** assinatura de petição coleta nome + email + CPF opcional; base legal = consentimento explícito, finalidade clara (entrega ao Congresso, acompanhamento).

## Export Specs

- Formato: JPG 92% (fotografia natural) ou PNG (se houver forte tipografia sobreposta)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F500-{tema-ambiental-slug}-{variante}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve gerar estes elementos — adicione em overlay:
- Logo oficial da causa em vetor
- Logos de coalizões parceiras (Greenpeace, WWF, ISA)
- QR code para petição/landing
- Fine print sobre metodologia do dado
- URL curta com UTM de awareness climático
- Ícone/flecha do botão CTA

## Erros Comuns

1. **Foto de natureza genérica (banco de imagens óbvio):** quebra credibilidade documental. Preferir imagem específica e datada do bioma em questão.
2. **Estatística sem fonte ou com fonte genérica ("estudos mostram"):** causa climática exige fonte específica e verificável, senão parece greenwashing barato.
3. **CTA puramente emocional ("Salve a Floresta"):** ação precisa ser concreta e possível em <60 segundos — "Assinar Petição", "Doar R$ 10", "Compartilhar".
