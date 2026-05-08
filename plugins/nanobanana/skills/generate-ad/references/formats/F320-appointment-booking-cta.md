---
id: F320
template_version: 2.0
name: Appointment Booking CTA
category: Local Services
subcategory: Scheduling & Booking
industry: multi
ad_type: static
angles:
- conveniencia
- sem-telefonar
- calendario-aberto
- self-service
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
- agendamento-direto
- lead-gen
- service-conversion
- clinic-salon
avoid_for:
- e-commerce-dtc
- impulse-buy-flash-sale
- cold-audience-tofu
event_tags: []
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
  - id: taboola_feed_thumbnail
    name: Taboola Feed
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: yt_masthead
    reason: 16:9 — widget de horários perde leitura
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para calendário mini
  - id: gdn_mobile_banner
    reason: 320x50 — impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — horários viram ilegíveis
template_color_defaults:
  BG_PRIMARY: '#FAFAF8'
  TEXT_PRIMARY: '#0F172A'
  BG_PRIMARY_2: '#10B981'
  BG_SECONDARY: '#D1FAE5'
  BG_SECONDARY_2: '#065F46'
  TEXT_PRIMARY_2: '#D1FAE5'
  CTA_BG: '#10B981'
  CTA_TEXT: '#FFFFFF'
---

# Appointment Booking CTA

Anúncio estático focado em agendamento: mostra calendário mini, horários disponíveis em chips e CTA forte "AGENDAR". Elimina a fricção de telefonar. Usar para clínicas, salões, barbearias, academias, consultórios, serviços técnicos agendados, fisioterapia, estética.

## Psicologia

- **Zero Fricção de Contato:** eliminar a barreira de "vou ter que ligar" aumenta drasticamente a conversão — agendamento online self-service é o novo default.
- **Prova de Disponibilidade:** ver horários livres na imagem já comunica capacidade de atender rápido, evitando o medo de "não vão ter vaga".

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente limpo (off-white #FAFAF8 → cinza claro #F1F5F9) ou cor da marca em tom claro
- Card do calendário: branco puro com sombra suave
- Dias disponíveis: verde claro (#D1FAE5) com texto verde escuro (#065F46)
- Dia selecionado/destaque: verde pleno (#10B981) com texto branco
- Chips de horário: brancos com borda cinza + verde pro CTA de booking
- CTA principal: cor da marca ou verde confiança (#10B981)

**Tipografia:**
- Headline: Montserrat Bold caixa alta
- Nome do serviço: Inter SemiBold
- Dias/horários: Space Grotesk Bold tabular
- CTA: Inter SemiBold caixa alta

**Iluminação do produto:** se houver mockup de smartphone mostrando tela de agendamento, inclinação 12° no eixo Y, iluminação ambiente soft, drop shadow a 45° blur 25px opacidade 25%.

**Fundo:** neutro claro com sutis elementos geométricos (círculos, linhas) em 8% opacidade pra adicionar profundidade sem competir.

**Saturação:** baixa-média no fundo, verde saturado nos elementos de ação.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 8-20%: Headline "AGENDE SEU HORÁRIO\nEM 30 SEGUNDOS" + ícone de calendário
2. Meio 22-62%: Card central estilo widget — mini calendário à esquerda (3-4 dias da semana em linha) com dia atual destacado, lista de 3-4 horários chips à direita
3. 62-75%: Linha "TODOS OS DIAS • 08H ÀS 20H" ou "INCLUINDO SÁBADOS"
4. 75-85%: Selo "CONFIRMAÇÃO INSTANTÂNEA" ou "SEM CARTÃO DE CRÉDITO"
5. Base: CTA "AGENDAR AGORA" em verde destacado
6. Top-right: selo "HORÁRIOS HOJE: 5"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: 250px topo e base
- Top 8-20%: Headline
- 20-65%: Widget de calendário maior (4 dias horizontais + 5 horários stack)
- 65-78%: Linha de disponibilidade
- 78-88%: CTA full-width
- 88-96%: Selo de confirmação instantânea

**16:9 (Taboola / banner wide):** SUPORTADO. Layout com widget de calendário à esquerda (60%), headline + CTA à direita (40%). Adequado para Taboola local-service editorial.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clinic/salon appointment booking static ad in {ASPECT_RATIO} aspect ratio for {BUSINESS_NAME}.

COMPOSITION (horizontal layout):
- Background: soft clean {BG_PRIMARY} with subtle geometric shapes (circles, thin lines) at 8% opacity, plus very faint grid pattern, no banding
- Top-center (8-20% height): headline "{HEADLINE}" in {TEXT_PRIMARY} Montserrat Bold uppercase next to a clean calendar icon in brand color, max 2 lines
- Main middle area (22-62%): large white rounded card with soft drop shadow, containing two sections:
 - Left section (40% of card): mini horizontal calendar showing {DAYS_COUNT} weekday chips, each chip is a rounded square with abbreviated day on top and date number below (e.g., "SEG 15"), today's date highlighted in {BG_PRIMARY_2} with white text, others in {BG_SECONDARY} with {BG_SECONDARY_2} text
  - Right section (60% of card): vertical stack of {TIMES_COUNT} time slot chips "{TIME_SLOT_N}" each a rounded pill, white background with 1px gray border, black bold time text, with a small green check icon on the right indicating availability
- Below the card (65-76%): availability line "{AVAILABILITY_LINE}" in dark gray Inter Medium uppercase with 1px letter-spacing
- 76-86%: reassurance pill "{REASSURANCE_PILL}" centered, {TEXT_PRIMARY_2} fill, dark green text
- Bottom center (88-96%): rectangular CTA button with rounded 12px corners, {CTA_COLOR} fill (default {CTA_BG}), white bold uppercase text "{CTA_TEXT}", with small calendar or arrow icon on the right
- Top-right pill: "{TODAY_SLOTS_BADGE}" in dark pill with white text

STYLE:
- Modern digital product aesthetic, booking app clean UI vibe
- All text uses solid flat colors with correct spelling mandatory
- No photographic lighting needed — full UI composition
- Green dominates action areas (availability, CTA)
- Mobile-first, scroll-stopping at thumbnail
- Premium service scheduling feel (Calendly/Booksy inspired)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Calendar widget card
2. Headline
3. CTA
4. Time slot chips
5. Availability line
6. Reassurance pill
7. Today slots badge

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (8-20%): Headline centered with icon
- Middle (22-66%): Calendar widget card enlarged, days row on top + time slots stacked vertically below within same card
- Lower-middle (66-78%): Availability line + reassurance pill together
- 78-90%: Full-width CTA button
- Bottom strip: Today slots badge

Everything else (palette, typography, chip style) identical to base.
```

### Override 16:9 (Taboola / banner wide)

```
Replace COMPOSITION with horizontal split:
- Left 60%: Calendar widget card full-height
- Right 40% stack: headline on top, availability line, reassurance pill, CTA button

Palette and typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BUSINESS_NAME` | sim | — | `"Clínica Dr. Souza"` |
| `PRODUCT_CATEGORY` | sim | — | `"appointment-booking"` |
| `PRODUCT_STYLE` | sim | `"modern-saas-clean"` | `"modern-saas-clean"` / `"premium-medical"` / `"warm-service"` |
| `HEADLINE` | sim | — | `"AGENDE SEU HORÁRIO\nEM 30 SEGUNDOS"` |
| `DAYS_COUNT` | sim | `"4"` | `"3"` / `"4"` / `"5"` |
| `TIMES_COUNT` | sim | `"4"` | `"3"` / `"4"` / `"5"` |
| `TIME_SLOT_1` | sim | — | `"09:00"` |
| `TIME_SLOT_2` | sim | — | `"11:30"` |
| `TIME_SLOT_3` | sim | — | `"14:00"` |
| `TIME_SLOT_4` | não | — | `"16:30"` |
| `AVAILABILITY_LINE` | sim | — | `"SEGUNDA A SÁBADO • 08H ÀS 20H"` |
| `REASSURANCE_PILL` | sim | — | `"CONFIRMAÇÃO INSTANTÂNEA"` |
| `TODAY_SLOTS_BADGE` | não | — | `"5 HORÁRIOS HOJE"` |
| `CTA_TEXT` | sim | `"AGENDAR AGORA"` | `"RESERVAR MEU HORÁRIO"` |
| `CTA_COLOR` | não | `"#10B981"` | `"#10B981"` / `"#1A5D3A"` |
| `TONE` | sim | `"clean-professional"` | `"clean-professional"` / `"warm-service"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (conveniência):**
```
Nada de ligar, esperar retorno, jogar verde.

Clica no botão, escolhe o horário no calendário e pronto: sua consulta nutricional gratuita com especialista em 55+ tá marcada.

Confirmação chega no seu WhatsApp em segundos.
```

**Primary Text — Variação B (autoridade + agilidade):**
```
Nutricionista especializada em saúde 55+. Agenda aberta segunda a sábado, 9h às 18h.

Você escolhe o horário, a gente cuida do resto. Consulta por vídeo-chamada — sem sair de casa.

100% gratuito na primeira avaliação.
```

**Primary Text — Variação C (curta/ação):**
```
Sua consulta. Seu horário. Online.
30 segundos pra agendar. Grátis.
```

**Título do anúncio (headline):**
- A: `Agende sua consulta grátis`
- B: `Consulta nutricional 55+ online`
- C: `Escolha seu horário — leva 30s`

## Variações A/B do Formato

1. **V1 — Estilo smartphone mockup:** mostrar celular real segurando tela de agendamento (Calendly-like). Humaniza o self-service mas reduz destaque do calendário.
2. **V2 — Sem widget, só CTA:** remover calendário e apostar em headline gigante + CTA único enorme. Mais clean, melhor pra audiência quente de retargeting.
3. **V3 — Com foto do profissional:** adicionar retrato pequeno circular do profissional ao lado do calendário. Personaliza o agendamento — "agendar com Dra. Ana" > "agendar horário".

## Compliance (BR)

- **CDC Art. 31:** horários exibidos no criativo devem estar realmente disponíveis ou ser ilustrativos (marcar como tal no link).
- **Meta Ads:** categoria "services — booking" compatível; se for consulta de saúde, pode cair em health vertical e exigir revisão.
- **LGPD:** coleta de dados no formulário de agendamento (nome, e-mail, telefone, CPF) precisa consentimento explícito com link pra política de privacidade.

## Export Specs

- Formato: PNG (UI com detalhes finos) ou JPG 95%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F320-{negocio-slug}-{servico}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Não incluir no prompt — overlay via Figma/Canva:
- Seta/ícone do CTA
- QR code do link de agendamento
- Logo da marca em miniatura
- Disclaimer "*horários sujeitos a disponibilidade"
- URL/deep link Calendly/Booksy
- Selos regulatórios (CRM, CRN se aplicável)

## Erros Comuns

1. **Horários desatualizados:** se o anúncio mostra horário cheio mas a agenda já tá vazia, cria choque de realidade. Atualizar o criativo semanalmente ou usar horários ilustrativos claramente marcados.
2. **CTA vago ("Saiba mais"):** o formato é sobre agendamento, CTA precisa ser de ação. Usar "Agendar Agora", "Reservar Horário", "Escolher Data".
3. **Widget complexo demais:** mini-calendário com 7 dias + 8 horários vira ilegível no thumbnail. Manter 3-4 dias × 3-4 horários — o resto o usuário vê na landing.
