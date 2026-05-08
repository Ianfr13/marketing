---
id: F519
template_version: 2.0
name: Live Chat / Conversational
category: Lead Generation & Interactive
subcategory: Conversational Entry (WhatsApp / Chat / Messenger)
industry: multi
ad_type: static
angles:
- baixa-fricao
- conversa-1-a-1
- intimidade
- personalizacao
- qualificacao-natural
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
- whatsapp-lead
- click-to-message
- high-ticket-consultative
- service-booking
- click-to-ws
avoid_for:
- ecom-auto-service-barato
- audiencia-anti-chat
- b2b-enterprise-formal
event_tags:
- launch-whatsapp
- click-to-ws-campaign
- black-friday-ws
- seasonal-service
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
    recommended: true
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
  - id: ig_stories
    name: Instagram Stories
    aspect: '9:16'
    pixels: 1080x1920
    recommended: true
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
  - id: fb_messenger_inbox
    name: Facebook Messenger Inbox
    aspect: 1.91:1
    pixels: 1200x628
  - id: fb_messenger_stories
    name: Messenger Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — UI de chat soa invasivo em leitor editorial
  - id: taboola_midarticle
    reason: Native — formato fora do contexto
  - id: yt_masthead
    reason: Formato 16:9 incompatível com chat vertical
  - id: gdn_leaderboard
    reason: 728x90 — chat bubbles não cabem
  - id: gdn_mobile_banner
    reason: 320x50 inviável
  - id: fb_right_column
    reason: Low-res desktop descaracteriza WhatsApp UI
template_color_defaults:
  BG_PRIMARY: '#075E54'
  ACCENT: '#25D366'
  BG_PRIMARY_2: '#E7F3EE'
  TEXT_PRIMARY: '#FFFFFF'
  ACCENT_2: '#DCF8C6'
  CTA_BG: '#25D366'
  CTA_TEXT: '#FFFFFF'
---

# Live Chat / Conversational

Anúncio estático que simula uma conversa real em WhatsApp/Messenger — balões verdes/cinza de chat com 2-3 trocas já iniciadas + avatar do atendente + CTA "continuar conversa". Usar para click-to-WhatsApp, click-to-message e ofertas consultivas onde a conversa 1:1 reduz fricção.

## Psicologia

- **Baixa fricção de conversa:** WhatsApp é o canal mais íntimo e baixo compromisso — responder é mais fácil que preencher formulário. Simular conversa iniciada reduz ainda mais o gap.
- **Preview da qualidade do atendimento:** ver o tom da primeira resposta (humano, rápido, específico) elimina a dúvida "vão só me empurrar venda".

## Visual DNA

**Paleta (uso exato):**
- Fundo do chat: verde-agua WhatsApp #E7F3EE ou cinza messenger #F3F4F6 (ou wallpaper padrão WA)
- Balão atendente (entrada): branco #FFFFFF com pequena borda-cauda
- Balão usuário (saída): verde claro WhatsApp #DCF8C6 com cauda
- Avatar do atendente: foto redonda no topo
- Status: "online" em verde #25D366 abaixo do nome
- Timestamp: cinza claro
- CTA botão verde WhatsApp #25D366 com texto branco e ícone WhatsApp
- Header da conversa: verde WhatsApp #075E54 com texto branco (modo WA)

**Tipografia:**
- Nome do atendente: sans-serif SemiBold (Helvetica Neue SemiBold, Inter SemiBold)
- Texto dos balões: Inter Regular (mimetiza fonte do WhatsApp)
- "online": Inter Regular small italic
- CTA: Inter Bold

**Iluminação:** UI flat, nenhuma iluminação fotográfica. Avatar pode ter foto real com luz natural.

**Fundo:** padrão WhatsApp (watermark de rabiscos claros) OU solid simples. Mimetizar interface real é o ponto.

**Saturação:** verde WA saturado como único destaque; resto neutro.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Header top (8% altura): barra verde WhatsApp com avatar redondo + nome do atendente + "online" em verde
2. Área de chat (70% altura) com 3-4 balões alternando entrada/saída — últimas mensagens visíveis
3. Última mensagem do atendente com 3 pontinhos "digitando..." OU pergunta direta
4. Botão verde WhatsApp grande na base: "CONTINUAR CONVERSA"
5. Ícone WhatsApp visível dentro do CTA
6. Selo opcional "Resposta em 5 min" em pill acima do CTA

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover) — RECOMMENDED:**
- Safe zones: evitar top 250px e bottom 250px
- Opcional: moldura de iPhone para reforçar autenticidade
- Top 8-15%: header verde WhatsApp com avatar + nome + "online"
- 15-75%: área de chat com 4-5 balões, última com "digitando..."
- 75-85%: selo "Tempo medio de resposta: 3 min"
- 85-92%: CTA full-width verde WhatsApp
- 92-100%: disclaimer "Voce sera redirecionado ao WhatsApp"

**16:9:** NÃO SUPORTADO. Estética de chat é vertical-intensive. Para 16:9, redirecionar a F512 (Calculator) ou ad editorial sobre atendimento.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a realistic WhatsApp-style chat interface mockup static ad in {ASPECT_RATIO} aspect ratio for the "{BRAND_OR_SERVICE}" customer conversation.

COMPOSITION (horizontal layout):
- Top (0-10%): WhatsApp-style header bar in {BG_PRIMARY}, containing:
  - Left: back arrow icon in white
  - Circular avatar photo of "{AGENT_AVATAR_DESCRIPTION}" (friendly professional, warm expression, neutral background)
 - Next to avatar: agent name "{AGENT_NAME}" in white semibold, with "online" label in {ACCENT} beneath in small italic
  - Right: call and menu icons in white outline
- Middle (10-80%): chat conversation area with WhatsApp-default wallpaper pattern (faint doodle marks on {BG_PRIMARY_2} background), containing stacked chat bubbles:
 - Bubble 1 (incoming, left-aligned): {TEXT_PRIMARY} with small pointer-tail, containing "{MESSAGE_1_AGENT}" in dark text, timestamp "{TIME_1}" in tiny gray below right corner
  - Bubble 2 (outgoing, right-aligned): light green WhatsApp {ACCENT_2} with tail, containing "{MESSAGE_2_USER}" with double-check marks in light blue, timestamp
  - Bubble 3 (incoming): white with pointer, "{MESSAGE_3_AGENT}" text, timestamp
  - Bubble 4 (incoming, latest, with typing animation): small white bubble with three animated dots OR direct question "{MESSAGE_4_AGENT_QUESTION}"
- Lower area (82-88%): small pill badge "Tempo medio de resposta: {RESPONSE_TIME}" centered
- Bottom (88-98%): full-width rectangular CTA button solid WhatsApp {CTA_BG} with white bold uppercase text "{CTA_TEXT}" and small white WhatsApp icon on the left

STYLE:
- Pixel-perfect WhatsApp mobile interface aesthetic
- Bubbles have subtle drop shadow (2px blur, 8% opacity)
- All text is solid flat colors with correct spelling mandatory
- Wallpaper pattern visible but not distracting
- Feels like a real screenshot of a WhatsApp conversation
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Latest agent message bubble (with typing or question)
2. Previous chat bubbles
3. CTA button with WhatsApp icon
4. Header bar with avatar
5. Response time pill
6. Wallpaper pattern

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts — RECOMMENDED)

```
Replace COMPOSITION with full-vertical WhatsApp interface layout, optionally framed by a subtle iPhone device frame:
- Safe zones: avoid top 250px and bottom 250px
- Top (8-15%): WhatsApp green header with avatar, agent name, "online" status
- Middle (15-75%): chat area full-width with 4 to 5 bubbles alternating incoming/outgoing, last bubble with typing dots
- Middle-lower (75-85%): centered pill "Tempo medio de resposta: {RESPONSE_TIME}"
- Bottom (85-92%): full-width WhatsApp green CTA button with WhatsApp icon and white bold uppercase text "{CTA_TEXT}"
- Bottom (92-100%): disclaimer "Voce sera redirecionado ao WhatsApp" in gray regular small

Everything else (palette, bubble style, typography rules, wallpaper) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_OR_SERVICE` | sim | — | `"Atendimento Douravita Longevidade"` |
| `AGENT_NAME` | sim | — | `"Amanda (Nutri Douravita)"` |
| `AGENT_AVATAR_DESCRIPTION` | sim | — | `"Brazilian woman early 30s, warm smile, white lab coat, neutral light background"` |
| `MESSAGE_1_AGENT` | sim | — | `"Oi! Vi seu interesse na creatina. Posso te fazer 2 perguntinhas rapidas pra recomendar a dose certa?"` |
| `TIME_1` | sim | `"14:32"` | `"14:32"` |
| `MESSAGE_2_USER` | sim | — | `"Pode sim, manda"` |
| `MESSAGE_3_AGENT` | sim | — | `"Otimo! Qual sua idade e o objetivo principal — energia, forca ou recuperacao?"` |
| `MESSAGE_4_AGENT_QUESTION` | sim | — | `"Podemos continuar por aqui?"` (ou usar "typing dots") |
| `RESPONSE_TIME` | sim | `"3 min"` | `"3 min"` / `"5 min"` |
| `CTA_TEXT` | sim | `"CONTINUAR CONVERSA"` | `"RESPONDER NO WHATSAPP"` |
| `TONE` | sim | `"friendly-consultative"` | `"friendly-consultative"` / `"professional-warm"` |
| `PRODUCT_CATEGORY` | sim | `"conversational-lead"` | `"conversational-lead"` / `"whatsapp-service"` |
| `PRODUCT_STYLE` | sim | `"whatsapp-mimetic"` | `"whatsapp-mimetic"` / `"messenger-mimetic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"9:16"` | `"9:16"` / `"4:5"` / `"1:1"` |
| `PLATFORM_VARIANT` | não | `"whatsapp"` | `"whatsapp"` / `"messenger"` / `"instagram-dm"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (consultivo):**
```
Antes de vender, a gente pergunta.

A Amanda (nossa nutri) responde SUAS perguntas pessoais no WhatsApp antes de qualquer recomendação. Idade, rotina, objetivo — tudo considerado.

Toca no botão e continua a conversa. Resposta em 3 minutos (horário comercial).
```

**Primary Text — Variação B (proximidade):**
```
Tem duvida sobre creatina aos 60+ mas não quer ler 12 artigos?

Conversa 2 minutos no WhatsApp com a Amanda, nossa nutricionista. Grátis, sem compromisso.
Clica pra continuar a conversa.
```

**Primary Text — Variação C (direto):**
```
WhatsApp aberto. Amanda respondendo em 3 min.
Pergunta o que quiser sobre suplementação 55+. Clica e fala.
```

**Título do anúncio (headline):**
- A: `Fale com a nutri no WhatsApp`
- B: `Resposta em 3 minutos`
- C: `Conversa grátis antes de comprar`

## Variações A/B do Formato

1. **V1 — Messenger UI:** troca WhatsApp por Messenger (azul Facebook #0084FF). Mesmo efeito, melhor em campanhas Meta que preferem Messenger (fora do rate limit WA).
2. **V2 — DM Instagram:** usar interface DM do IG (gradiente rosa-laranja). Melhor em campanhas com creators ou e-commerce beauty/fashion.
3. **V3 — Chat Já Avançado (BOFU):** mostrar 5-6 trocas com "faltam só 2 perguntas" — sinaliza que o funil está quase fechado. Melhor em retargeting warm.

## Compliance (BR)

- **Meta Ads — Click-to-WhatsApp:** ad deve ter destination configurado como WhatsApp, senão = desalinhamento com o visual. Mensagem inicial pré-preenchida recomendada.
- **LGPD + WhatsApp Business:** política de privacidade precisa declarar uso do WA (operado pela Meta/WhatsApp LLC). Se captação de dados → opt-in adicional no próprio chat.
- **ANVISA + Saúde:** se o atendente dá orientação nutricional/médica, precisa ser profissional qualificado (CRN/CRM). Fine print "*orientação geral, não substitui consulta médica individual".
- **WhatsApp Business Policy:** após 24h sem interação do usuário, mensagens requerem template pré-aprovado. Fluxo inicial deve respeitar isso.

## Export Specs

- Formato: PNG (preservar bordas de bubbles nítidas) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F519-{atendimento-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay (Figma/Canva):
- Ícone WhatsApp oficial dentro do CTA
- Seta opcional complementar
- Logo da marca em miniatura (fora da área de chat, para não quebrar mimese)
- Fine print ("*orientação geral, não substitui consulta médica")
- URL curto WhatsApp (wa.me)
- Selo WhatsApp Business verified

## Erros Comuns

1. **Mensagens genéricas:** balões com "Olá, como posso ajudar?" não vendem — performam 60% pior que mensagens com contexto específico (idade, objetivo). Balão 1 do atendente deve fazer pergunta pessoal.
2. **Sem avatar humano:** avatar genérico/logo no lugar de foto real reduz a confiança. Sempre usar foto de pessoa real (ou avatar consistente com a marca, com nome).
3. **CTA "comprar agora":** quebra a promessa da conversa. CTA deve ser sobre continuar o chat ("responder", "continuar conversa"), nunca transacional direto.
