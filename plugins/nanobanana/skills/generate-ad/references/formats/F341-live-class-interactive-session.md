---
id: F341
template_version: 2.0
name: Live Class / Interactive Session
category: Educação
subcategory: EdTech, Courses & Coaching
industry: education
ad_type: static
angles:
- urgencia
- ao-vivo
- interacao-direta
- fomo
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- lead-gen
- webinar-signup
- launch-event
avoid_for:
- evergreen-sem-data
- produto-fisico
- audiencia-fria-ampla
event_tags:
- launch
- live-event
- webinar
- masterclass
- q-and-a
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
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — selo AO VIVO parece promoção agressiva
  - id: taboola_feed_square
    reason: Native — countdown agressivo viola diretrizes
  - id: taboola_midarticle
    reason: Native — tom urgência não cabe em native
  - id: yt_masthead
    reason: 16:9 — mockup vertical da call não escala
  - id: gdn_leaderboard
    reason: 728x90 — data/hora + mockup ilegíveis
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — perde impacto do LIVE badge
template_color_defaults:
  BG_PRIMARY: '#991B1B'
  BG_SECONDARY: '#DC2626'
  BADGE_BG: '#DC2626'
  BADGE_TEXT: '#FFFFFF'
  BG_PRIMARY_2: '#0F172A'
  ACCENT: '#FFD60A'
  CTA_TEXT: '#FFFFFF'
---

# Live Class / Interactive Session

Anúncio estático que promove uma aula ao vivo, Q&A ou masterclass — com mockup da call (estilo Zoom/Google Meet), badge "AO VIVO" pulsante visual, data+hora em destaque e CTA para reservar vaga. Usar quando há um evento marcado com data real, seja lançamento, webinar recorrente ou sessão aberta ao público.

## Psicologia

- **Escassez temporal real:** data + hora fixas ("domingo 20h") criam urgência genuína — o prospect decide agora ou perde.
- **Promessa de interação direta:** "você pode tirar dúvida ao vivo" ativa valor percebido alto — acesso ao instrutor vale mais que conteúdo gravado.

## Visual DNA

**Paleta (uso exato):**
- Fundo: vermelho profundo #991B1B ou gradiente vermelho→laranja (#991B1B → #DC2626) — paleta "live streaming"
- Badge "AO VIVO" / "LIVE": vermelho saturado #DC2626 com ponto branco pulsante ao lado
- Mockup de video call: fundo escuro #0F172A com janelas de participantes
- Texto principal: branco puro #FFFFFF
- Data/hora: amarelo impacto #FFD60A para destaque máximo
- CTA: preto sólido #000 com texto branco (contraste forte no vermelho)

**Tipografia:**
- Badge "AO VIVO": Montserrat Black 28-36pt caixa alta
- Headline da aula: Montserrat Bold caixa alta 44-56pt
- Data/hora: Montserrat Black 72-90pt (destaque absoluto)
- Info complementar: Inter SemiBold 22-26pt
- CTA: Montserrat Bold caixa alta 28pt

**Iluminação do mockup:** grid de janelas de video call (estilo Zoom) com retratos pequenos dentro — instrutor maior no canto + 4-6 participantes em tiles menores. Cada tile tem leve glow vermelho nas bordas (indica live streaming). Sombra sob o mockup: 45°, blur 32px, preto 40%.

**Fundo:** vermelho sólido ou gradient com **4% noise/grain** + elementos gráficos de "broadcast" sutis (linhas horizontais fantasma, estilo TV interference) no fundo.

**Saturação:** vermelho em saturação máxima (urgência); mockup da call em tons naturais; amarelo da data em saturação máxima.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Badge "AO VIVO" com ponto pulsante branco no topo-left, tamanho médio
2. Mockup de video call à esquerda (45% da largura) com janelas de participantes
3. Headline no topo-direito "MASTERCLASS / AO VIVO COM DR. CARLOS"
4. Data em destaque enorme centro-direita: "DOMINGO 20h" (amarelo #FFD60A)
5. Sub-info: "90 min • com Q&A ao vivo • grátis pra quem se inscrever"
6. CTA full-width preto na base
7. Logo do curso bottom-left 8%

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: badge "AO VIVO" + ponto pulsante
- 10-35%: headline centralizada
- 35-60%: mockup de video call centralizado
- 60-80%: data+hora em amarelo dominante
- 80-90%: CTA full-width preto

**16:9:** NÃO SUPORTADO. Mockup de call em grid + headline + CTA não acomodam em wide. Para 16:9 usar F103 (Landing Preview Banner) adaptado.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-urgency Live Class / Interactive Session ad in {ASPECT_RATIO} aspect ratio for {COURSE_NAME}.

COMPOSITION (horizontal layout):
- Background: saturated red gradient from {BG_PRIMARY} to {BG_SECONDARY} with 4% film grain and faint horizontal broadcast-interference lines, high urgency tone
- Top-left: "AO VIVO" red badge {BADGE_BG} with {BADGE_TEXT} bold text, small white pulsing dot to the left, subtle white outer glow
- Left 45% width: mockup of a video call interface, dark background {BG_PRIMARY_2} with 5-6 participant tiles in a grid, largest tile top-left showing {INSTRUCTOR_VISUAL} speaking, other tiles showing diverse anonymized attendees, each tile with subtle red glow border, realistic call UI (mute icon, participant count), drop shadow at 45 degrees 40% opacity 32px blur
- Top-right: headline "{AD_HEADLINE}" in white bold uppercase Montserrat Bold, 2-3 lines max
- Center-right: massive date-time "{LIVE_DATE_TIME}" in {ACCENT}, Montserrat Black condensed 72-90pt, dominant visual element
- Below date-time: info line "{LIVE_META}" in white Inter SemiBold, for example "90 min • com Q&A ao vivo • grátis pra inscritos"
- Bottom strip: full-width black #000 rectangular CTA button with white bold uppercase text "{CTA_TEXT}"
- Bottom-left: small course logo at 8% width

STYLE:
- Broadcast / live-streaming aesthetic, urgent but professional
- All text solid flat colors with correct spelling mandatory
- Only the video call mockup has photographic depth — all UI flat vector
- Red dominates; yellow pops the date; black anchors the CTA
- Scroll-stopping at 200px thumbnail height
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Date-time in yellow
2. LIVE badge
3. Video call mockup
4. Headline
5. CTA
6. Info line

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 10%: "AO VIVO" badge + pulsing dot centered
- Middle-upper (10-35%): headline "{AD_HEADLINE}" centered white uppercase
- Middle (35-60%): enlarged video call mockup centered, all participant tiles visible
- Middle-lower (60-80%): massive date-time "{LIVE_DATE_TIME}" in yellow centered
- Bottom (80-90%): full-width black CTA button

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `COURSE_NAME` | sim | — | `"Protocolo 55+ Douravita"` |
| `AD_HEADLINE` | sim | — | `"MASTERCLASS AO VIVO\nCOM DR. CARLOS"` |
| `INSTRUCTOR_VISUAL` | sim | — | `"brazilian male doctor in his 50s, navy shirt, speaking to camera in a bright home office, slight smile, gesturing"` |
| `LIVE_DATE_TIME` | sim | — | `"DOMINGO 20H"` |
| `LIVE_META` | sim | — | `"90 min • Q&A ao vivo • grátis pra inscritos"` |
| `CTA_TEXT` | sim | `"RESERVAR MINHA VAGA"` | `"GARANTIR ENTRADA"` / `"INSCREVER GRÁTIS"` |
| `TONE` | sim | `"urgent-live"` | `"urgent-live"` / `"authoritative"` / `"friendly-expert"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_CATEGORY` | sim | `"online-course"` | `"online-course"` / `"webinar"` / `"masterclass"` |
| `PRODUCT_STYLE` | sim | `"live-broadcast"` | `"live-broadcast"` / `"premium"` / `"casual"` |
| `LIVE_BADGE_TEXT` | sim | `"AO VIVO"` | `"AO VIVO"` / `"LIVE"` / `"TRANSMISSÃO"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#0F172A"` (troca vermelho por azul escuro) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (urgência direta):**
```
DOMINGO 20H — ao vivo comigo e com o Dr. Carlos.

90 minutos ensinando creatina para quem tem 55+ e quer parar de errar dose, horário e ciclo.

Com Q&A aberto no final. Vaga grátis pra quem se inscrever até sábado.

👆 Reservar agora
```

**Primary Text — Variação B (interação como diferencial):**
```
Seus filhos pesquisam creatina pra você e dão 3 respostas diferentes?

Domingo 20h eu tiro essa dúvida AO VIVO, com o Dr. Carlos.

Você manda a pergunta no chat, a gente responde na hora.

Inscrição grátis até sábado 👆
```

**Primary Text — Variação C (escassez social):**
```
A sala comporta 500 pessoas. As últimas 2 masterclasses lotaram.

Domingo 20h, creatina 55+ ao vivo com Dr. Carlos. Q&A aberto, sem gravação pública depois.

Inscreve antes de esgotar 👆
```

**Título do anúncio (headline):**
- A: `Masterclass ao vivo — Domingo 20h`
- B: `Q&A com Dr. Carlos ao vivo`
- C: `90 min grátis — creatina 55+`

## Variações A/B do Formato

1. **V1 — Countdown Dominante:** substitua o data/hora estático por um bloco de countdown grande ("FALTAM 2d 14h"). Bom para reativação D-2 e D-1 antes do evento.
2. **V2 — Sem Mockup de Call:** remova o grid de participantes, amplie o retrato do instrutor para 55% da largura. Estilo "cartaz de evento" mais clean. Melhor para audiência 55+ que se confunde com grids tech.
3. **V3 — Paleta Neon Escura:** fundo preto #000 + badge vermelho neon + data em verde elétrico #00FF88. Estética "streaming gamer / masterclass moderna" — para público mais jovem ou lançamento tech.

## Compliance (BR)

- **CDC + Art. 37:** data/hora anunciadas devem ser reais. Se o evento não ocorreu ou foi remarcado sem aviso, é propaganda enganosa.
- **Meta Ads:** eventos de saúde não podem prometer diagnóstico/cura ao vivo. Headline focada em "ensinar", "tirar dúvida", nunca "curar" / "tratar".
- **LGPD:** inscrição capta e-mail — landing precisa de política de privacidade clara e opt-in explícito.
- **Saúde 55+ (Douravita):** se a live terá médico registrado, CRM+UF no rodapé da landing. Q&A ao vivo deve ter moderador orientado a não dar diagnóstico individual.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F341-{evento-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- Countdown dinâmico (via ferramenta tipo Sendtric) se usado em e-mail/landing
- URL / short link da landing
- Logo do curso em alta resolução
- Disclaimer "*vaga garantida mediante inscrição até Xh"
- QR code para inscrição mobile

## Erros Comuns

1. **Data não escaneável:** se a data não é o maior elemento depois do badge LIVE, perde a função principal. "DOMINGO 20H" tem que ser o segundo item que o olho encontra.
2. **"Em breve" ao invés de data:** promessas vagas matam CTR. Só anuncie live com data confirmada.
3. **Badge "AO VIVO" sem ponto vermelho ou glow:** sem o código visual padrão de transmissão, não é reconhecido instantaneamente. Ponto branco + glow vermelho são obrigatórios.
