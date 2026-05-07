---
id: F394
template_version: 2.0
name: WhatsApp Direct / Conversa
category: Brasil & LATAM
subcategory: Conversational Commerce
industry: multi
ad_type: static
angles:
- conversa-direta
- baixa-friccao
- humanizacao
- brasilidade
funnel_stages:
- mofu
- bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- ticket-alto
- consulta-antes-compra
- audiencia-55-plus
- checkout-assistido
avoid_for:
- ticket-baixo-impulso
- self-service-digital
- audiencia-cold-em-massa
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
    reason: Native — mockup de WhatsApp parece UGC, não editorial
  - id: taboola_midarticle
    reason: Native — ícone WhatsApp destacado viola diretrizes
  - id: yt_masthead
    reason: 16:9 — mockup de chat é vertical por natureza
  - id: gdn_leaderboard
    reason: 728x90 — chat bubbles não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — impossível em banner pequeno
  - id: fb_right_column
    reason: Low-res — balões de chat ilegíveis
template_color_defaults:
  BG_PRIMARY: '#E5DDD5'
  BG_SECONDARY: '#DCF8C6'
  BG_PRIMARY_2: '#075E54'
  BG_SECONDARY_2: '#25D366'
  ACCENT: '#DCF8C6'
  CTA_BG: '#25D366'
  CTA_TEXT: '#FFFFFF'
---

# WhatsApp Direct / Conversa

Anúncio estático que convida à conversa direta no WhatsApp, simulando uma tela de chat com balões reais + CTA "CHAMAR NO WHATSAPP". Usar para lead-gen B2C/B2B de ticket médio-alto, produtos que precisam de consulta antes da compra, e audiência 55+ que prefere atendimento humano.

## Psicologia

- **Fricção mínima para iniciar:** abrir um chat é percebido como menos comprometedor do que "ir para o site" — reduz a ansiedade da decisão imediata.
- **Humanização da marca:** balão de conversa sinaliza "tem gente aqui" — quebra a parede fria do e-commerce.

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde WhatsApp claro (#DCF8C6) ou fundo de chat wallpaper padrão (#E5DDD5)
- Balões de chat: verde WhatsApp enviado (#DCF8C6) + cinza recebido (#FFFFFF com borda sutil)
- Texto chat: preto antracite (#111111)
- Destaque CTA: verde WhatsApp oficial (#25D366) com texto branco
- Logo/ícone WhatsApp: verde oficial (#25D366)
- Texto headline: preto ou verde escuro (#075E54)

**Tipografia:**
- Headline: Inter Bold caixa alta
- Texto dentro dos balões: Helvetica Neue / Inter Regular (mimicking WhatsApp system font)
- CTA: Inter SemiBold caixa alta

**Iluminação do produto:** produto aparece em miniatura dentro de um dos balões, iluminado soft flat — sem drama, porque está em contexto de mockup de chat.

**Fundo:** textura wallpaper de WhatsApp clássico (pattern suave bege/creme) ou verde claro sólido. Zero noise adicional.

**Saturação:** média — cores oficiais do WhatsApp sem exagero.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top (8%): barra de chat mockup com foto de perfil da marca + nome + "online agora"
2. Centro: 3-4 balões de chat alternados (cliente pergunta / marca responde)
3. Último balão da marca contém o produto ou link com preview
4. Headline acima dos balões ou flutuando como "notificação"
5. CTA base verde WhatsApp: "CHAMAR NO WHATSAPP" + ícone oficial
6. Micro-texto: "Respondemos em até 5 minutos"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px / bottom 250px
- Top (10-15%): headline + mockup de header de chat
- 15-80%: balões de chat empilhados (4-5 balões), mais alto = mais texto
- 80-92%: CTA verde WhatsApp full-width
- 92-100%: micro-texto tempo de resposta

**16:9:** NÃO SUPORTADO. Mockup de WhatsApp é inerentemente vertical. Usar F126 (Payment Trust Card) para canais 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a WhatsApp Direct / Conversa ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (chat mockup layout):
- Background: classic WhatsApp wallpaper pattern in {BG_PRIMARY} with subtle doodle icons (muted), or flat {BG_SECONDARY} (depending on BACKGROUND_STYLE)
- Top strip (8% of image height): white chat header bar with a circular brand profile pic on the left showing "{BRAND_AVATAR_DESCRIPTION}", brand name "{BRAND_NAME}" in bold {BG_PRIMARY_2} next to it, and green status text "online agora" in small {BG_SECONDARY_2} below the name
- Main area: 3 to 4 stacked chat bubbles alternating between customer (white bubbles aligned left, with thin shadow) and brand ({ACCENT} bubbles aligned right), each bubble has rounded corners and a small tail pointing to its side
- Bubble sequence:
  1. Customer (left, white): "{CUSTOMER_Q1}" (e.g. "Oi! Esse multivitamínico é bom pra quem tem 60 anos?")
  2. Brand (right, green): "{BRAND_A1}" (e.g. "Olá! Sim, foi formulado especificamente para pessoas 55+")
  3. Customer (left, white): "{CUSTOMER_Q2}" (e.g. "E posso parcelar?")
  4. Brand (right, green): "{BRAND_A2}" (e.g. "Claro! 3x sem juros no boleto, link aqui 👇")
- Below the last bubble: a small product preview card (floating within a bubble) showing a thumbnail of {PRODUCT_HERO_VISUAL} with short title and price, mimicking a WhatsApp link preview
- Floating at the top: headline "{HEADLINE}" in bold dark green uppercase, Inter Bold, max 2 lines, slightly overlapping the chat area
- Bottom center: bright green rectangular CTA button {CTA_BG} with white bold text "{CTA_TEXT}" (e.g. CHAMAR NO WHATSAPP) and small white WhatsApp icon next to the text
- Thin bottom strip: dark green small text "Respondemos em até {RESPONSE_TIME}"

STYLE:
- Authentic WhatsApp chat mockup aesthetic, high readability, scroll-stopping
- All text elements use solid flat colors with correct spelling mandatory
- Chat bubbles have subtle drop shadows for realism but text inside is crisp
- Brand avatar is a small photorealistic/flat icon, not a full photo
- Feels native to WhatsApp, like a real screenshot
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Chat header with brand name
2. First 2-3 chat bubbles
3. Headline
4. CTA button
5. Product preview card (can be simplified)
6. Response time microtext (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical chat stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-15%): chat header with brand profile, online status, headline floating above
- Middle (15-80%): full stack of 4-5 chat bubbles, alternating left/right, with product preview card as last bubble
- Lower (80-92%): CTA button full-width green with WhatsApp icon
- Bottom strip: response time microtext

Everything else (style, palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `BRAND_AVATAR_DESCRIPTION` | sim | — | `"round logo with gold-on-black monogram D"` |
| `PRODUCT_NAME` | sim | — | `"Multivitamínico Douravita"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"white bottle with gold accents"` |
| `CUSTOMER_Q1` | sim | — | `"Oi! Esse funciona pra 60 anos?"` |
| `BRAND_A1` | sim | — | `"Olá! Sim, é formulado pra 55+ :)"` |
| `CUSTOMER_Q2` | sim | — | `"E parcelo?"` |
| `BRAND_A2` | sim | — | `"Claro! 3x sem juros"` |
| `HEADLINE` | sim | — | `"TIRE SUAS DÚVIDAS\nNO WHATSAPP"` |
| `TONE` | sim | `"friendly"` | `"friendly"` / `"consultative"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `BACKGROUND_STYLE` | não | `"whatsapp-wallpaper"` | `"whatsapp-wallpaper"` / `"flat-light-green"` |
| `RESPONSE_TIME` | não | `"5 minutos"` | `"5 minutos"` / `"1 hora"` |
| `CTA_TEXT` | não | `"CHAMAR NO WHATSAPP"` | `"FALAR COM A GENTE"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (convite direto):**
```
Tem dúvida se o Multivitamínico Douravita é pra você?

Chama a gente no WhatsApp e a gente responde na hora.

✅ Atendimento humano (não é bot)
✅ Resposta em até 5 minutos
✅ Ajudamos a escolher o produto certo pra sua idade/rotina

É só clicar no botão.
```

**Primary Text — Variação B (público 55+):**
```
Se você prefere falar com gente antes de comprar, a gente entende.

Chama no WhatsApp que eu ou a Vanessa responde — sem robô, sem formulário chato.

A gente tira dúvida, passa preço, manda o link do pagamento. Simples.
```

**Primary Text — Variação C (objeção):**
```
"Será que funciona pra mim?"

Se você tá com essa dúvida, melhor perguntar antes de comprar.

Clica no botão e fala com a gente no WhatsApp. Leva 2 minutos.
```

**Título do anúncio (headline):**
- A: `Tire suas dúvidas no WhatsApp`
- B: `Atendimento humano em 5 minutos`
- C: `Fale com a gente antes de comprar`

## Variações A/B do Formato

1. **V1 — Notificação Lock Screen:** em vez de chat aberto, mostra um mockup de notificação de WhatsApp na tela de bloqueio com preview da mensagem — mais curioso, gera clique.
2. **V2 — Vídeo/Áudio Bubble:** um dos balões aparece como mensagem de áudio (bolha com waveform verde) ou vídeo — sugere atendimento personalizado e humano.
3. **V3 — Carousel WhatsApp Story:** adapta o formato para parecer um "status WhatsApp" em vez de chat — útil em Stories para mimetizar conteúdo nativo.

## Compliance (BR)

- **LGPD:** se o ad coleta telefone pra WhatsApp, declarar finalidade do uso no primeiro contato. Não fazer disparo em massa pós-click sem opt-in explícito.
- **Meta Ads:** objective "Messages" suporta este formato nativamente — button "Send Message" pode ir direto pro WhatsApp Business. Formato aprovado estável.
- **WhatsApp Business Policy:** não usar o logo "WhatsApp" modificado ou sugerir endosso oficial. Usar apenas ícone verde e padrão oficial.
- **Produto saúde (Douravita):** no chat do ad, jamais diagnosticar ou prometer cura — manter tom de esclarecimento de produto, nunca de orientação médica.

## Export Specs

- Formato: PNG (preferido — balões precisam de transparência limpa) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F394-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Ícone WhatsApp oficial vetorial dentro do CTA
- Link real com tracking (wa.me/numero)
- QR code do WhatsApp (opcional, útil em print)
- Logo real da marca no avatar do header
- Termos legais ("*horário de atendimento seg-sex 9h-18h")
- URL / short link
- Selos ANVISA / ABNT

## Erros Comuns

1. **Chat genérico demais:** balões com texto "Olá! Como posso ajudar?" não diferenciam nada. Sempre escrever diálogo realista e específico ao produto.
2. **CTA sem número pronto:** se o botão leva pra WhatsApp mas cai numa tela pra digitar mensagem do zero, 70% desiste. Sempre usar wa.me com mensagem pré-preenchida.
3. **Prometer "resposta em 5 minutos" sem equipe:** se a equipe responde em 4 horas na real, o cliente perde a confiança e nunca mais volta. Definir tempo realista no copy.
