---
id: F318
template_version: 2.0
name: Emergency / Urgent Service
category: Local Services
subcategory: 24h & Emergency Response
industry: multi
ad_type: static
angles:
- urgencia
- disponibilidade-imediata
- autoridade-resolucao
- 24h
funnel_stages:
- bofu
funnel_stage_primary: bofu
audience_temp:
- hot
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-imediata
- click-to-call
- whatsapp-hot-lead
- geo-targeting
avoid_for:
- brand-awareness
- cold-audience-education
- premium-luxo
event_tags:
- 24h
- plantao
- madrugada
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — urgência visual viola editorial
  - id: taboola_feed_square
    reason: Native — sirene/alerta é red flag
  - id: taboola_midarticle
    reason: Native — idem
  - id: yt_masthead
    reason: 16:9 — hierarquia de plantão perde em wide
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para telefone + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — telefone de emergência precisa destaque mobile
template_color_defaults:
  BG_PRIMARY: '#DC2626'
  BG_SECONDARY: '#B91C1C'
  BG_SECONDARY_2: '#FBBF24'
  ACCENT: '#FBBF24'
  BG_PRIMARY_2: '#FBBF24'
  CTA_BG: '#0A0A0A'
  BADGE_TEXT: '#FFFFFF'
  CTA_TEXT: '#FFFFFF'
---

# Emergency / Urgent Service

Anúncio estático para serviços de emergência 24h: encanador, chaveiro, eletricista, vidraceiro, dentista plantão, guincho, veterinário emergencial. Combina cor de alerta (vermelho/laranja), ícone de urgência, telefone grande em destaque e CTA click-to-call. Usar com geo-targeting apertado (3-10km) e horário 24/7.

## Psicologia

- **Estado de Necessidade Imediata:** quando a pipe vaza à 1h da manhã, o usuário já decidiu contratar — o anúncio só precisa ser o primeiro visível e o mais fácil de clicar.
- **Autoridade de Disponibilidade:** "24h" comunica que o negócio existe de verdade, com estrutura real, diferente de prestador informal que só atende das 9h às 18h.

## Visual DNA

**Paleta (uso exato):**
- Fundo: vermelho emergência (#DC2626 → #B91C1C) ou preto com detalhes vermelhos
- Texto principal: branco puro (#FFFFFF)
- Telefone em destaque: amarelo alerta (#FBBF24) ou branco
- CTA: preto (#0A0A0A) sobre branco ou branco sobre vermelho
- Ícone de alerta: triângulo amarelo com exclamação, ou sirene estilizada
- "24H": contraste máximo branco sobre vermelho ou vice-versa

**Tipografia:**
- "24H" ou "EMERGÊNCIA": sans-serif display ultra-bold caixa alta condensada (Bebas Neue, Anton, Impact)
- Telefone: tabular display bold (Space Grotesk Bold, Roboto Mono Bold)
- Nome do serviço: Montserrat Bold
- CTA: Inter SemiBold caixa alta

**Iluminação do produto:** sem foto de produto típica. Se houver foto do profissional com ferramenta ou carro do serviço, iluminação noturna/dramática com neon vermelho/amarelo. Shadows duras, high contrast.

**Fundo:** vermelho sólido ou gradiente vermelho→preto radial. Pode ter listras diagonais amarelas e pretas (hazard stripes) em 15% opacidade no topo/base pra reforçar alerta.

**Saturação:** alta — este é o formato onde saturação é feature, não bug. O vermelho precisa gritar.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 8-16%: Ícone de alerta (triângulo amarelo com "!") + palavra "EMERGÊNCIA" em caixa alta
2. 18-32%: "24H" em escala gigante, branco sobre vermelho, ocupando 25% da altura
3. 34-55%: Nome do serviço em faixa clara ("ENCANADOR 24H" / "CHAVEIRO URGENTE")
4. 55-72%: Telefone em destaque com ícone de telefone, formato (11) 91234-5678
5. 72-82%: Linha de reforço "ATENDIMENTO EM ATÉ 30 MIN" ou "TODA GRANDE SP"
6. Base: CTA "LIGAR AGORA" ou "CHAMAR NO WHATSAPP"
7. Cantos: hazard stripes amarelo/preto discretos

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: 250px topo e base
- Top 8-18%: Ícone + "EMERGÊNCIA"
- 18-38%: "24H" massivo
- 38-55%: Nome do serviço
- 55-78%: Telefone grande centralizado com ícone
- 78-88%: Linha de tempo de resposta
- 88-96%: CTA full-width

**16:9:** NÃO SUPORTADO. Formato de emergência precisa hierarquia vertical dominante. Usar variação de banner horizontal específico se necessário.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an emergency service static ad in {ASPECT_RATIO} aspect ratio for {BUSINESS_NAME}.

COMPOSITION (horizontal urgent layout):
- Background: bold emergency {BG_PRIMARY} with subtle radial darker gradient toward corners {BG_SECONDARY}, plus thin diagonal hazard stripes in {BG_SECONDARY_2} and black at 15% opacity at top 8% and bottom 8% of frame
- Top-center (8-18% height): triangular alert icon in {ACCENT} with black exclamation mark, next to uppercase word "{URGENCY_LABEL}" in white Bebas Neue Bold
- Upper-middle (20-36%): massive "24H" text in white Bebas Neue ultra-bold uppercase, occupying 25% of image height, slight 3-degree tilt for energy
- Middle (38-55%): service name "{SERVICE_NAME}" in white Montserrat Bold uppercase on a {BG_PRIMARY_2} horizontal strip with 16px padding
- Middle-lower (55-72%): large phone number "{PHONE_NUMBER}" in {ACCENT} Space Grotesk Bold tabular, with phone icon on the left, centered in image
- 72-82%: response time tagline "{RESPONSE_TIME_LINE}" in white Inter SemiBold uppercase with 1px letter-spacing
- Bottom center (85-95%): rectangular CTA button with rounded 12px corners, {CTA_BG} fill, white bold uppercase text "{CTA_TEXT}", with phone or WhatsApp icon on left
- Optional top-right corner: small service area badge "{COVERAGE_BADGE}" in black pill with {BADGE_TEXT} text

STYLE:
- High-impact emergency aesthetic, unmistakable urgency signal
- All text uses solid flat colors with correct spelling mandatory
- High saturation is intentional — this format relies on shock value
- Clean typography, no decorative fonts — readability at 2am is the priority
- Mobile-first, scroll-stopping even to tired/panicked eyes
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. "24H" massive text
2. Phone number
3. Service name
4. CTA
5. Emergency label + alert icon
6. Response time line
7. Coverage badge

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (8-18%): Alert icon + "EMERGÊNCIA" centered
- Upper-middle (18-38%): "24H" massive centered
- Middle (38-55%): Service name on yellow strip
- Lower-middle (55-78%): Phone number large centered, with icon
- 78-88%: Response time tagline
- 88-96%: Full-width CTA button with icon

Everything else (palette, typography, urgency intensity) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BUSINESS_NAME` | sim | — | `"Encanador 24h Zona Sul"` |
| `PRODUCT_CATEGORY` | sim | — | `"emergency-service"` |
| `PRODUCT_STYLE` | sim | `"urgent-bold"` | `"urgent-bold"` / `"professional-urgent"` |
| `URGENCY_LABEL` | sim | `"EMERGÊNCIA"` | `"EMERGÊNCIA"` / `"PLANTÃO"` / `"24 HORAS"` |
| `SERVICE_NAME` | sim | — | `"ENCANADOR EMERGENCIAL"` |
| `PHONE_NUMBER` | sim | — | `"(11) 91234-5678"` |
| `RESPONSE_TIME_LINE` | sim | — | `"ATENDEMOS EM ATÉ 30 MINUTOS"` |
| `COVERAGE_BADGE` | não | — | `"TODA ZONA SUL SP"` |
| `CTA_TEXT` | sim | `"LIGAR AGORA"` | `"LIGAR AGORA"` / `"CHAMAR NO WHATSAPP"` |
| `TONE` | sim | `"urgent-professional"` | `"urgent-professional"` / `"calm-authority"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (direta urgente):**
```
Vazamento de madrugada? Luz que caiu? Trinco que quebrou?

A gente atende 24h em toda zona sul de SP. Em até 30 minutos na sua porta.

(11) 91234-5678 — toca que a gente vai.
```

**Primary Text — Variação B (autoridade confiável):**
```
Plantão 24h. Técnicos próprios. Sem intermediário.

Quando você liga, alguém atende na hora — não é call center.

Salve o contato pra quando precisar.
```

**Primary Text — Variação C (lista de serviços):**
```
EMERGÊNCIA 24H — ZONA SUL
✅ Encanamento
✅ Elétrica  
✅ Chaveiro
✅ Vidraçaria

30 min na sua porta. (11) 91234-5678
```

**Título do anúncio (headline):**
- A: `Encanador 24h — zona sul`
- B: `Emergência? Chama agora`
- C: `Plantão 24h • 30 min na sua porta`

## Variações A/B do Formato

1. **V1 — Fundo preto com detalhes vermelhos:** inverter — preto dominante com "24H" em vermelho e telefone em amarelo. Parece mais sóbrio/profissional, menos clickbait.
2. **V2 — Com foto do profissional:** adicionar técnico uniformizado à direita. Humaniza e reduz medo de "desconhecido na minha casa" — importante para serviços que entram em residência.
3. **V3 — Checklist de serviços:** em vez de um serviço só, listar 3-4 serviços cobertos com checks. Para negócios multi-serviço tipo "home-handyman".

## Compliance (BR)

- **CDC Art. 37:** se promete "30 minutos", precisa cumprir. Tempo de resposta anunciado é obrigação contratual implícita.
- **Meta Ads:** categoria "local services" compatível, mas urgência visual pode gatilhar revisão se misturado com "saúde" — separar serviço técnico de serviço de saúde na campanha.
- **Telecom:** anúncio de telefone 24h precisa de fato ter plantão — linha fora do ar gera reclamação no Procon.

## Export Specs

- Formato: PNG (contraste máximo) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F318-{negocio-slug}-{servico}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Não incluir no prompt — overlay via Figma/Canva:
- Seta/ícone do CTA (botão de ligar)
- Ícone do WhatsApp em alta qualidade
- Logo da marca em miniatura
- Disclaimer legal "*tempo de resposta estimado, pode variar por tráfego"
- URL do WhatsApp link
- Selos regulatórios (CREA se elétrica/encanamento; CRV se veterinário)

## Erros Comuns

1. **Telefone pequeno:** o telefone é o elemento central — se não é imediatamente legível no thumbnail, o anúncio falhou. Tabular, tamanho grande, bem espaçado.
2. **Cor de fundo errada:** azul/verde suave não dispara sensação de urgência. Formato exige vermelho/laranja ou preto — mudar paleta descaracteriza.
3. **CTA não transacional:** "Saiba mais" é suicídio neste formato. Sempre "Ligar Agora", "Chamar no WhatsApp", "Pedir Atendimento".
