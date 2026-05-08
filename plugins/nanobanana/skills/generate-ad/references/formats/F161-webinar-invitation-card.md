---
id: F161
template_version: 2.0
name: Webinar Invitation Card
category: B2B, SaaS & Lead Gen
subcategory: Events & Live Training
industry: multi
ad_type: static
angles:
- lead-gen
- authority
- urgencia
- education
funnel_stages:
- tofu
- mofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- list-building
- authority-building
- launch-lead-up
avoid_for:
- venda-direta
- flash-sale
- commodity
event_tags:
- launch
- webinar
- masterclass
- workshop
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
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: ig_stories
    name: Instagram Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_feed_thumbnail
    name: Taboola Native
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: taboola_midarticle
    reason: Native editorial — invite com data/hora parece promo agressiva
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para retrato + data + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — impossível renderizar data legível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — detalhes de data/hora ilegíveis
template_color_defaults:
  BG_PRIMARY: '#1E1B4B'
  BG_SECONDARY: '#312E81'
  BADGE_BG: '#FFFFFF'
  CTA_TEXT: '#FFFFFF'
---

# Webinar Invitation Card

Anúncio estático convidando para webinar/masterclass ao vivo ou gravada, com retrato do palestrante, data/hora destacadas, tema e CTA para reservar vaga. Usar quando o objetivo é list-building qualificado com um evento-âncora.

## Psicologia

- **Compromisso no calendário:** ao ver data/hora específica, o cérebro agenda mentalmente — eleva taxa de show vs. baixo compromisso de "baixar e-book".
- **Autoridade do palestrante:** foto de rosto + título ("Especialista em nutrição esportiva") acionam heurística de credibilidade em <0.5s.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente escuro #1E1B4B → #312E81 (roxo-azul noturno) ou sólido #0F172A
- Retrato do palestrante: iluminação quente recortada
- Texto primário: branco #FFFFFF
- Destaque da data: amarelo #FBBF24 ou verde-neon #10B981
- Etiqueta "AO VIVO": vermelho pulsante #EF4444
- CTA: branco sólido #FFFFFF com texto preto, ou accent neon

**Tipografia:**
- Título "MASTERCLASS" / "WEBINAR": caixa alta condensada, Bebas Neue ou Oswald 32-40pt, letter-spacing amplo
- Tema do webinar: Montserrat Bold 48-56pt em 2-3 linhas
- Data/hora: Montserrat Black 36pt em caixa destaque
- Nome do palestrante: Montserrat SemiBold 24pt
- Cargo: Inter Regular 18pt
- CTA: Montserrat Bold caixa alta 22pt

**Iluminação do retrato:** estilo editorial/palco — key light forte a 30° alto, rim light atrás criando contorno luminoso, fundo escuro sem distração. Cor de pele preservada; leve color grading teal-orange.

**Fundo:** gradiente escuro com partículas de luz (bokeh) em opacidade 30%. Formas geométricas sutis em #FFFFFF 8% opacidade. 3% noise.

**Saturação:** alto contraste; palestrante é o hero, texto secundário com hierarquia clara.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Etiqueta "MASTERCLASS GRATUITA" top-left em caixa pequena, letter-spacing amplo
2. Retrato do palestrante à esquerda ocupando 40-45% da largura, corte meio-peito
3. À direita: tema do webinar em 2-3 linhas bold, 40% da largura do card
4. Logo abaixo do tema: caixa destaque com data "25 ABR • 20h" em cor accent
5. Abaixo: nome do palestrante + cargo
6. Bottom: CTA "Reservar vaga grátis"
7. Optional: badge "AO VIVO" pulsante vermelho top-right

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: Etiqueta "MASTERCLASS"
- 10-55%: Retrato do palestrante full-bleed no recorte vertical, olhando para câmera
- 55-70%: Tema sobreposto sobre gradiente escuro
- 70-82%: Caixa de data em destaque
- 82-92%: CTA pill
- 92-98%: Nome + cargo do palestrante (linha fina)

**16:9 (suportado — taboola, yt_masthead):**
- Split 45/55: esquerda = retrato do palestrante meio-corpo; direita = etiqueta + tema + data + CTA empilhados verticalmente.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium Webinar Invitation Card in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: dark gradient from {BG_PRIMARY} to {BG_SECONDARY}, with bokeh light particles in white at 25% opacity scattered in background, subtle 3% noise, no banding
- Top-left: small pill-shaped label "{EVENT_TYPE_LABEL}" in Bebas Neue uppercase with wide letter-spacing, bright {ACCENT_COLOR} text on transparent 20% white background
- Left 45%: professional editorial portrait of {SPEAKER_DESCRIPTION}, chest-up crop, dramatic lighting from top-left at 30 degrees, warm rim light behind creating silhouette glow, dark background behind subject, skin tones preserved, teal-orange color grading, serious-confident expression
- Right 55% (stacked vertically, centered):
  - Webinar theme "{WEBINAR_TITLE}" in Montserrat Bold 48pt white, max 3 lines, left-aligned
  - Highlighted date box: rounded rectangle in {ACCENT_COLOR} containing "{DATE_AND_TIME}" in Montserrat Black 32pt dark navy text
  - Speaker name "{SPEAKER_NAME}" in Montserrat SemiBold 24pt white
  - Speaker title "{SPEAKER_TITLE}" in Inter Regular 18pt white at 80% opacity
- Bottom-right: solid white pill-shaped CTA button "{CTA_TEXT}" with black bold text
- Optional top-right: small {BADGE_BG} pulsing badge with "AO VIVO" or "{LIVE_LABEL}" if event is live

STYLE:
- Premium conference/masterclass aesthetic, TED-Talk energy
- Portrait photography realistic, cinematic
- All text typography flat solid color with correct spelling mandatory
- Date element must be visually dominant after portrait
- High contrast, scroll-stopping
- Readable at Instagram thumbnail size (~200px)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Speaker portrait
2. Webinar title
3. Date box
4. CTA button
5. Speaker name
6. Event type label

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (8-12%): Event type label pill
- 12-55%: Portrait full-bleed vertical crop, speaker looking at camera
- 55-70%: Webinar title overlaid on dark gradient
- 70-82%: Date box highlighted
- 82-92%: CTA pill
- 92-97%: Speaker name + title in small caption
- Everything else identical to base
```

### Override 16:9 (Taboola/Masthead)

```
Replace COMPOSITION with split:
- Left 45%: half-body portrait
- Right 55%: label, title, date, name, CTA stacked
- Everything else identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita Academy"` |
| `PRODUCT_STYLE` | sim | — | `"premium-education"` |
| `PRODUCT_CATEGORY` | sim | — | `"live-masterclass"` |
| `EVENT_TYPE_LABEL` | sim | `"MASTERCLASS GRATUITA"` | `"WEBINAR"` / `"WORKSHOP AO VIVO"` |
| `WEBINAR_TITLE` | sim | — | `"Creatina depois dos 55: o que a ciência finalmente provou"` |
| `SPEAKER_NAME` | sim | — | `"Dra. Juliana Lemos"` |
| `SPEAKER_TITLE` | sim | — | `"Nutricionista clínica • CRN 12345"` |
| `SPEAKER_DESCRIPTION` | sim | — | `"Brazilian woman, 42, dark wavy hair, glasses, navy blouse, confident educator"` |
| `DATE_AND_TIME` | sim | — | `"25 ABR • 20H"` |
| `ACCENT_COLOR` | sim | `"#FBBF24"` | `"#FBBF24"` / `"#10B981"` |
| `LIVE_LABEL` | não | `"AO VIVO"` | `"LIVE"` / `"ONLINE"` |
| `CTA_TEXT` | sim | `"Reservar vaga grátis"` | `"Quero participar"` / `"Salvar lugar"` |
| `TONE` | sim | `"authoritative-warm"` | — |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | — |
| `ASPECT_RATIO` | sim | `"4:5"` | — |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoridade + benefício):**
```
Na próxima terça, 25 de abril, às 20h, a Dra. Juliana Lemos abre a porta de uma masterclass gratuita:

🧠 O que a ciência de 2024 descobriu sobre creatina para quem passou dos 55.
🩺 Protocolo de dose por idade e peso.
🍳 Como combinar com a alimentação do dia a dia.

Vagas limitadas. Reserva gratuita.
```

**Primary Text — Variação B (urgência de vaga):**
```
Ano passado, a Dra. Juliana Lemos falou pra 3.400 pessoas em uma masterclass sobre creatina depois dos 55.

Agora ela vai repetir — e dessa vez com o protocolo atualizado (2024).

Terça, 20h. Vagas limitadas a 500 pessoas.

Reserva aqui:
```

**Primary Text — Variação C (prova + convite simples):**
```
Se você tem mais de 55 e toma creatina (ou pensa em tomar), essa masterclass é pra você.

Gratuita. Ao vivo. 1 hora. Terça às 20h.
```

**Título do anúncio (headline):**
- A: `Masterclass gratuita 25/04`
- B: `Creatina depois dos 55`
- C: `Vagas limitadas — reserve`

## Variações A/B do Formato

1. **V1 — Retrato full-bleed:** palestrante ocupa imagem inteira com overlay escuro 40%, texto sobreposto. Sensação "palco", alto impacto mas menos info legível.
2. **V2 — Dark minimalista + data gigante:** fundo preto puro, retrato menor em canto, DATA em tipografia Black 120pt dominando a imagem. Funciona bem para audiência já aquecida que sabe do evento.
3. **V3 — Countdown timer:** adicione faixa superior com contagem ("3 dias • 12h • 45min"). Fomento direto à ação imediata. Precisa ser atualizada diariamente.

## Compliance (BR)

- **Meta Ads:** eventos gratuitos precisam mostrar "100% grátis" explícito; se houver pitch no final, disclosure na landing.
- **Palestrantes profissionais saúde:** mostrar registro profissional (CRN, CRM, CREF) junto ao nome dá credibilidade e evita bloqueio por "medical claims".
- **LGPD:** cadastro para webinar coleta e-mail — política de privacidade clara + opt-in explícito.

## Export Specs

- Formato: PNG (preferido para texto crisp) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F161-{webinar-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Logo da marca/academia em rodapé
- Countdown timer (V3)
- Ícones de plataforma (Zoom, YouTube Live)
- Selos profissionais (CRN, CRM) em alta resolução
- QR code para inscrição
- URL curta
- Disclaimer legal opcional

## Erros Comuns

1. **Data sem contexto (só "terça 20h"):** o cérebro precisa de data absoluta ("25 abr") + dia da semana para travar no calendário.
2. **Tema vago ("Domine a nutrição esportiva"):** webinar com título genérico tem 50% menos inscrição que título com dor/número específico ("Creatina depois dos 55").
3. **Sem prova social do palestrante:** nome sem cargo, registro profissional ou "já palestrou para X pessoas" joga a autoridade no lixo.
