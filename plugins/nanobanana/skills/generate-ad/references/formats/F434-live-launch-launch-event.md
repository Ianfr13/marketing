---
id: F434
template_version: 2.0
name: Live Launch / Launch Event
category: Launches & Crowdfunding
subcategory: Live Event & Stream Launch
industry: multi
ad_type: static
angles:
- evento-ao-vivo
- fomo
- autoridade
- exclusividade-temporal
funnel_stages:
- tofu
- mofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- launch
- lead-gen
- live-event
- community-building
avoid_for:
- flash-sale-puro
- cold-impulse
- commodity
event_tags:
- launch
- live-event
- webinar
- launch-party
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
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — evento comercial viola diretriz editorial
  - id: taboola_feed_square
    reason: Native — layout de palco parece promo
  - id: taboola_midarticle
    reason: Native — evento explícito fora de contexto editorial
  - id: gdn_leaderboard
    reason: 728x90 — palco + data + CTA não lêem
  - id: gdn_mobile_banner
    reason: 320x50 — idem
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res perde atmosfera de palco/evento
template_color_defaults:
  BG_PRIMARY: '#0A0A0A'
  ACCENT: '#2D2D2D'
  ACCENT_2: '#1A1A1A'
  ACCENT_3: '#FFC857'
  BADGE_BG: '#E63946'
  ACCENT_4: '#FFE600'
  ACCENT_5: '#D4A857'
  CTA_BG: '#E63946'
  CTA_TEXT: '#FFE600'
  BG_PRIMARY_2: '#D1D5DB'
---

# Live Launch / Launch Event

Anúncio estático promovendo um lançamento ao vivo, webinar de lançamento ou evento de revelação do produto, com data, hora, host e local (físico ou digital) destacados. Cenografia de palco, iluminação dramática, produto em pedestal ou silhueta do apresentador. Usar para lançamentos com narrativa de "grand reveal" e captação de leads pré-evento.

## Psicologia

- **Evento = compromisso mental:** marcar data e hora transforma o espectador em participante antes mesmo de comprar — reduz barreira de decisão na etapa de compra pós-evento.
- **FOMO de ao-vivo + autoridade do palco:** "só quem estiver na live" dispara exclusividade; palco + host transferem credibilidade institucional ao produto.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: preto dramático (#0A0A0A) com spotlight simulado
- Cone de luz central: amarelo quente (#FFC857) → bege suave nas bordas
- Texto "AO VIVO" / "LIVE": vermelho sinalizador (#E63946) com ponto pulsante
- Texto branco principal: #FFFFFF
- Acento secundário (data/hora): amarelo (#FFE600) ou dourado suave (#D4A857)
- Palco / piso: gradiente cinza escuro (#2D2D2D → #1A1A1A)

**Tipografia:**
- "AO VIVO" badge: Inter Black uppercase com ponto circular vermelho pulsante ao lado
- Nome do evento: Montserrat ExtraBold em caixa alta, centralizado
- Data/hora: DM Mono Bold maiúsculas
- Host/apresentador: Inter Medium
- CTA: Inter SemiBold

**Iluminação:** cone de spotlight vindo de cima (ângulo 90° descendente, abertura de cone 45°) iluminando o centro da cena. Produto ou figura em silhueta parcial contra o cone. Fumaça sutil (haze) atravessando o feixe de luz para estética de palco. Drop shadow dura: ângulo 90° (vertical), blur 10px, preto 70%.

**Fundo:** preto profundo com gradiente radial suave simulando o drop-off da luz de palco. Grão 5%. Opcional: silhueta de plateia/audiência levemente visível em primeiro plano desfocado.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Topo: badge "AO VIVO" com ponto vermelho pulsante + logo do evento pequeno
2. Centro-superior: nome do evento em caixa alta ocupando 30% da largura
3. Centro: produto em silhueta/pedestal OU figura do host em close médio, iluminado pelo cone de spotlight
4. Centro-inferior: data "QUI 24.04" e hora "19h00 BRT" em tipografia mono grande
5. Logo abaixo: nome do host "com [HOST_NAME]"
6. CTA retangular vermelho ou amarelo na base ("RESERVAR VAGA GRÁTIS")
7. Bottom strip: "transmissão ao vivo • YouTube + Instagram" em small caps

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 0-15%: badge AO VIVO + logo do evento
- 15-30%: nome do evento grande
- 30-70%: figura do host ou produto em pedestal com spotlight, composição vertical
- 70-82%: data + hora em linhas empilhadas
- 82-92%: CTA
- 92-100%: canal de transmissão

**16:9 (wide — yt_masthead):** SUPORTADO. Layout horizontal tipo banner de festival — palco à esquerda com host/produto, bloco de texto à direita (nome do evento, data/hora, CTA). Badge AO VIVO no canto superior direito.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cinematic Live Launch event ad in {ASPECT_RATIO} aspect ratio promoting {EVENT_NAME} for {PRODUCT_NAME}, with the visual language of a concert poster or keynote reveal.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with radial gradient simulating stage drop-off, subtle haze/fog atmosphere, 5% film grain
- Stage floor suggestion: gradient from {ACCENT} to {ACCENT_2} in the lower 25% of frame
- Center spotlight cone: {ACCENT_3} light beam descending from top-center at 90 degrees, cone aperture ~45 degrees, visible volumetric light through slight haze
- Top 10%: "AO VIVO" badge in white Inter Black uppercase on a thin {BADGE_BG} bar, with a pulsing circular red dot to its left; event logo small on the right
- Upper-middle 12-30%: event name "{EVENT_NAME}" in Montserrat ExtraBold uppercase, white, centered, occupying 30% of image width
- Center 30-70%: {STAGE_SUBJECT} (product hero on a minimal pedestal OR host figure in medium close-up OR silhouette of speaker behind podium), lit dramatically by the overhead spotlight cone, partial silhouette against the light
- Middle-lower 70-82%: date "{EVENT_DATE}" on one line + time "{EVENT_TIME}" on next line, both in DM Mono Bold uppercase, {ACCENT_4} or {ACCENT_5}
- Just below: "com {HOST_NAME}" in Inter Medium white
- Bottom 10%: solid rectangular CTA button in {CTA_BG} or {CTA_TEXT}, with dark text "{CTA_TEXT}", clean typography
- Very bottom strip: small caps "{TRANSMISSION_CHANNEL}" (e.g. "transmissão ao vivo • YouTube + Instagram") in {BG_PRIMARY_2}

STYLE:
- Concert-poster / keynote-reveal aesthetic — dramatic, theatrical, high-contrast
- Volumetric stage lighting must feel real, not flat yellow overlay
- Event name, date, and host must be the three most legible elements
- All text in solid flat colors, correct spelling mandatory
- Scroll-stopping: readable at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Event name
2. Stage subject (host or product)
3. Date + time
4. AO VIVO badge
5. CTA button
6. Host name
7. Transmission channel (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stage layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 0-15%: AO VIVO badge + event logo
- 15-30%: event name in bold caps
- Middle 30-70%: vertical composition of stage subject with spotlight cone
- 70-82%: date and time stacked
- 82-92%: CTA button
- 92-100%: transmission channel line

Everything else (palette, lighting, typography, haze) identical to base.
```

### Override 16:9 (yt_masthead)

```
Replace COMPOSITION with wide festival-poster layout:
- Left 50%: stage subject with spotlight cone, dramatic black background
- Right 50%: stacked text block — event name large at top, date + time middle, host name below, CTA button at bottom
- AO VIVO badge in top-right corner

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `EVENT_NAME` | sim | — | `"LONGEVIDADE LIVE 2026"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita Edição Fundador"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"editorial"` |
| `STAGE_SUBJECT` | sim | — | `"host figure (man in his 50s, black turtleneck, silver hair) in medium close-up behind a minimal podium"` |
| `EVENT_DATE` | sim | — | `"QUI 24.04"` |
| `EVENT_TIME` | sim | — | `"19h00 BRT"` |
| `HOST_NAME` | sim | — | `"IAN FRANCIO"` |
| `CTA_TEXT` | sim | `"RESERVAR VAGA GRÁTIS"` | `"QUERO ESTAR NA LIVE"` |
| `TRANSMISSION_CHANNEL` | sim | — | `"transmissão ao vivo • YouTube + Instagram"` |
| `TONE` | sim | `"theatrical-keynote"` | `"theatrical-keynote"` / `"festival-warm"` / `"tech-reveal"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `ACCENT_COLOR` | não | `"#FFE600"` | `"#D4A857"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (convite ao evento):**
```
LONGEVIDADE LIVE 2026 — quinta, 19h00.

Vou revelar a edição Fundador da Creatina Douravita ao vivo, explicar o protocolo pós-50, e abrir 100 vagas especiais só pra quem estiver assistindo.

Vaga grátis, mas precisa confirmar.
```

**Primary Text — Variação B (autoridade + FOMO):**
```
Na próxima quinta-feira, às 19h, eu vou ao ar.

Tópicos da live:
▸ Por que creatina é obrigatória pós-50
▸ O que mudou na fórmula Douravita 2026
▸ Oferta que só existe durante a transmissão

Sem replay. Sem segunda chance.
```

**Primary Text — Variação C (direto):**
```
Quinta. 19h. Douravita.

Vou lançar uma edição limitada ao vivo — só quem estiver online pega.

Marca aí: bit.ly/longevidade-live
```

**Título do anúncio (headline):**
- A: `Longevidade Live — quinta 19h`
- B: `Lançamento ao vivo Douravita`
- C: `Vaga grátis na live de lançamento`

## Variações A/B do Formato

1. **V1 — Countdown Pré-Live:** substituir cone de spotlight por timer grande "FALTAM 2D 14H" sobre silhueta do palco vazio. Funciona melhor em retargeting de leads que se inscreveram e ainda não agendaram lembrete.
2. **V2 — Foto Real do Palco/Studio:** usar ambiente de studio (câmeras, teleprompter, luzes de TV) em vez de palco teatral. Transfere autoridade de broadcast, bom para evento tech/corporativo.
3. **V3 — Panel Multi-Host:** três silhuetas lado a lado (host + 2 convidados) cada uma sob spotlight próprio. Transfere autoridade de painel/conferência, eleva percepção de evento.

## Compliance (BR)

- **CDC + Art. 37:** "ao vivo" e "grátis" devem ser literais — se a inscrição tiver custo oculto ou a live for pré-gravada, é enganosa.
- **Meta Ads:** eventos com CTA para inscrição normalmente rodam bem em lead ads. Se o evento promete oferta exclusiva, não mencionar preço final na arte (viola política de preço não-final).
- **ANVISA (suplemento Douravita):** live não pode ser descrita como "palestra médica" se o host não for profissional registrado. Usar "conversa", "lançamento", "evento".

## Export Specs

- Formato: PNG (preserva iluminação volumétrica) ou JPG 92% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F434-{evento-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code de inscrição
- Logo pequeno dos canais de transmissão (YouTube, Instagram)
- Legal fine print ("*evento online, sem custo")
- URL / short link
- Selos regulatórios
- Timer dinâmico (só para Reels/video)

## Erros Comuns

1. **Spotlight flat sem volume:** se o cone de luz parece um triângulo amarelo chato sem haze/volumetria, destrói a atmosfera teatral. Precisa da névoa leve atravessada pelo feixe.
2. **Data pequena demais:** data/hora são o principal gatilho de ação — se não são o segundo elemento mais legível depois do nome do evento, o ad falha o compromisso.
3. **Host genérico ou stock photo:** se o host parece "homem corporativo banco de imagens", perde autoridade. Usar foto real do host ou silhueta estilizada com sua identidade.
