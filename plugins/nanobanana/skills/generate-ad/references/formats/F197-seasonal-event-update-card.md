---
id: F197
template_version: 2.0
name: Seasonal/Event Update Card
category: App, Mobile & Games
subcategory: Seasonal & Live Ops
industry: tech
ad_type: static
angles: [sazonalidade, novidade-temporaria, fomo-evento, tematico]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [reativacao, live-ops-push, event-launch, retargeting-jogadores]
avoid_for: [cold-audience, brand-building-fora-de-data]
event_tags: [halloween, christmas, easter, anniversary, world-cup, olympics, valentines, black-friday]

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
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — temática sazonal agressiva não é editorial" }
    - { id: taboola_midarticle,     reason: "Idem" }
    - { id: gdn_leaderboard,        reason: "728x90 — tema + hero + CTA não escalam" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para atmosfera sazonal" }
    - { id: fb_right_column,        reason: "Low-res — detalhes temáticos se perdem" }
---

# Seasonal/Event Update Card

Anúncio estático temático vinculado a evento/data comemorativa (Halloween, Natal, Copa do Mundo, Aniversário do App) — paleta + elementos visuais da data + anúncio de update/conteúdo limitado. Usar para ativar base em momento cultural alto de atenção.

## Psicologia

- **FOMO sazonal:** evento tem janela temporal fixa (2 semanas, 1 mês); cérebro processa "não volta até o ano que vem".
- **Contexto cultural compartilhado:** usar iconografia da data (abóbora, pinheiro, bola de futebol) atalha a atenção — o feed está lotado de visual temático e o não-temático se perde.

## Visual DNA

**Paleta (varia por evento — usar exata):**
- **Halloween:** laranja brilhante (#F97316) + roxo escuro (#581C87) + preto (#0A0A0A)
- **Natal:** vermelho profundo (#B91C1C) + verde pinheiro (#065F46) + dourado (#FBBF24)
- **São João:** amarelo milho (#FBBF24) + vermelho festa (#DC2626) + marrom madeira (#78350F)
- **Ano Novo:** preto (#0A0A0A) + dourado (#FBBF24) + cinza prateado (#D1D5DB)
- **Copa do Mundo (BR):** verde bandeira (#009739) + amarelo (#FEDF00) + azul (#002776) + branco

**Tipografia:**
- Evento name: Display Bold com tema (Montserrat Black / Bebas Neue / Anton) 48-64pt
- Headline: Montserrat Bold 32-40pt
- CTA: Inter ExtraBold 22pt caixa alta

**Iluminação:** elementos temáticos com lighting dramático relativo ao evento — Halloween tem spotlight baixo verde/laranja, Natal tem bokeh de luzes, etc. Drop shadow sob elementos: ângulo 90° blur 25px preto 30% opacidade.

**Fundo:** gradiente temático com **8% noise** + elementos decorativos flat (abóbora, estrela, folha, bandeira) em posições estratégicas — não sobrecarregar.

**Saturação:** alta e vibrante, típica de ad sazonal; mantém cores oficiais da data.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Elementos decorativos temáticos em cantos (2-3 ícones máx)
2. Nome do evento top-center em display font ("HALLOWEEN 2026")
3. Headline curta centralizada ("Skin sombria chegou")
4. Hero temático: character/produto com acessório do evento (chapéu de bruxa, chifres de rena, etc.) centralizado
5. Label de limitação ("SÓ ATÉ 31 DE OUTUBRO") em chip
6. CTA na base

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px e bottom 250px
- Top 10-20%: Nome do evento + headline
- 20-70%: Hero temático centralizado
- 70-80%: Label de limitação
- 80-90%: CTA
- 90-100%: Decoração (crop-safe)

**16:9 (yt_masthead):** SUPORTADO. Hero temático à esquerda + tipografia event-name dominante à direita + CTA. Melhor para YouTube masthead em datas commerciais.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a thematic Seasonal Event Update Card ad in {ASPECT_RATIO} aspect ratio for {APP_NAME} celebrating {EVENT_NAME}.

COMPOSITION:
- Background: {EVENT_PALETTE} themed gradient from {BG_TOP} to {BG_BOTTOM}, 8% film grain, atmospheric lighting specific to {EVENT_MOOD}
- Decorative elements scattered in safe corners (2-3 items max): "{DECOR_ICONS}" in flat or semi-3D style matching event aesthetic
- Top-center (8-20%): event name "{EVENT_NAME}" in display bold uppercase "{EVENT_FONT_STYLE}", color {EVENT_ACCENT}, with subtle effect appropriate to event (glow, drip, glitter)
- Just below: headline "{HEADLINE}" in white Montserrat Bold, 1-2 lines centered
- Center: hero visual "{HERO_VISUAL_DESCRIPTION}" with event-themed accessory or context, photographic or rendered quality, key light consistent with event mood, drop shadow beneath 90 degrees 30% opacity
- Below hero: limitation chip "{LIMITATION_LABEL}" in white rounded pill with dark text
- Bottom-center: rectangular CTA button in {EVENT_ACCENT} solid with contrasting bold text "{CTA_TEXT}"

STYLE:
- Seasonally thematic aesthetic that stops scroll because it matches the cultural moment
- Decorative icons are flat, not photorealistic (except hero)
- All text elements use solid flat colors with correct spelling mandatory
- Atmospheric lighting evokes the event (spooky for Halloween, cozy for Christmas, festive for São João)
- Mobile-first legibility
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Hero visual
2. Event name
3. Headline
4. CTA
5. Limitation chip
6. Decorative elements (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): event name + headline
- Middle (20-70%): hero visual centered and enlarged, event-themed
- Lower (70-80%): limitation chip
- Bottom-safe (80-90%): pill CTA
- Below safe (90-100%): decorative elements (crop-safe)

Everything else identical to base.
```

### Override 16:9 (YT Masthead)

```
Replace COMPOSITION with horizontal side-by-side:
- Left half: hero visual with event theme
- Right half: event name top (display font), headline middle, CTA bottom, limitation chip
- Decorative elements scattered across full width at low opacity

Maintains thematic atmosphere for wide placements.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Douravita Lembrete"` |
| `EVENT_NAME` | sim | — | `"HALLOWEEN 2026"` |
| `EVENT_PALETTE` | sim | — | `"halloween"` / `"christmas"` / `"saojoao"` |
| `BG_TOP` | sim | `"#581C87"` | hex |
| `BG_BOTTOM` | sim | `"#0A0A0A"` | hex |
| `EVENT_ACCENT` | sim | `"#F97316"` | hex |
| `EVENT_MOOD` | sim | — | `"spooky candlelight"` / `"cozy christmas bokeh"` |
| `EVENT_FONT_STYLE` | sim | — | `"dripping gothic"` / `"festive serif"` |
| `DECOR_ICONS` | sim | — | `"pumpkin, bat, cobweb"` / `"pine branch, star, ornament"` |
| `HEADLINE` | sim | — | `"Skin Sombria Chegou"` |
| `HERO_VISUAL_DESCRIPTION` | sim | — | `"supplement jar wearing tiny witch hat with pumpkin beside"` |
| `LIMITATION_LABEL` | sim | — | `"SÓ ATÉ 31/10"` |
| `CTA_TEXT` | não | `"APROVEITAR"` | `"DESBLOQUEAR"` |
| `TONE` | sim | `"festive-limited"` | `"festive-limited"` / `"spooky"` / `"cozy"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"premium"` |
| `PRODUCT_CATEGORY` | sim | `"app"` | `"app"` / `"health-supplement"` / `"ecom"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (tematica/fomo):**
```
Chegou a edição Halloween da Creatina Douravita. 🎃

Mesmo pote. Mesma qualidade. Rótulo preto fosco com detalhe em laranja — só até 31 de outubro.

Depois disso, volta o normal (e quem tem a edição limitada, tem).
```

**Primary Text — Variação B (evento direto):**
```
Semana do Halloween na Douravita.

Criamos uma edição limitada da creatina premium — rótulo preto fosco, laranja neon, pote numerado.

São 500 unidades. Quando acabar, não volta.
```

**Primary Text — Variação C (curto):**
```
Halloween edition.
Creatina rótulo preto fosco.
Só até 31/10 ou enquanto durar.

Pega antes.
```

**Título do anúncio (headline):**
- A: `Creatina Halloween — Edição Limitada`
- B: `500 Potes só até 31/10`
- C: `Edição Especial de Halloween`

## Variações A/B do Formato

1. **V1 — Countdown Timer:** adicionar timer visual "acaba em 03d 12h 45m" em chip dinâmico. Boost de urgência para os últimos dias do evento.
2. **V2 — Cena Narrativa:** ao invés de hero isolado, montar mini-cena temática (Natal: suplemento debaixo da árvore com meia). Aumenta memorabilidade; ideal para brand building sazonal.
3. **V3 — Collab/Partner:** adicionar "em parceria com [X]" e logo de parceiro temático (marca do evento). Boa estratégia para eventos grandes como Copa do Mundo ou festivais.

## Compliance (BR)

- **CDC Art. 30:** se anunciado "edição limitada 500 unidades", deve respeitar na prática — quando acabar, tirar do ar ou marcar como esgotado.
- **Meta Ads:** temas religiosos (Natal, Páscoa) são ok, mas evitar imagery que pareça apropriar tradição (sagrado). Eventos políticos (datas cívicas) exigem cuidado com polarização.
- **Direitos autorais:** se usar marca/logo de evento (ex: logo oficial da FIFA), precisa de licença. Usar referências genéricas (bandeira BR + bola) é seguro.

## Export Specs

- Formato: PNG (elementos temáticos crisp)
- Color space: sRGB
- Peso máx: 1 MB (4:5) / 1.2 MB (16:9)
- DPI: 72 (web)
- Nome do arquivo: `F197-{app-slug}-{event-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma:
- Seta/ícone do CTA
- Logo da marca (pode ter versão temática)
- Countdown real se ativo
- Disclaimer legal ("*edição limitada, sujeito ao estoque")
- URL / short link

## Erros Comuns

1. **Tema off-brand:** Halloween em marca hiper-minimalista B2B quebra identidade. Ativar sazonalidade só quando evento faz sentido com posicionamento; Natal é quase sempre seguro, Halloween não.
2. **Elementos decorativos demais:** abóbora + morcego + teia + lápide + bruxa no mesmo frame = caos visual. Max 3 elementos decorativos + 1 hero.
3. **Esquecer de tirar depois:** anúncio "só até 31/10" rodando em 5 de novembro queima confiança. Programar pause automático antes de criar a campanha.
