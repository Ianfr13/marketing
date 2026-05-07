---
id: F347
template_version: 2.0
name: Group / Community Access
category: Educação
subcategory: EdTech, Courses & Coaching
industry: education
ad_type: static
angles: [comunidade, pertencimento, diferencial-de-produto, prova-social]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, objection-handling, retention, trust-building]
avoid_for: [cold-audience-ampla, produto-fisico-puro, impulse-buy]
event_tags: [launch, evergreen, cohort-open]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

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
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "16:9 — mockup de chat + avatars não acomoda em wide thumb" }
    - { id: taboola_midarticle,     reason: "16:9 — layout retrato perde hierarquia" }
    - { id: yt_masthead,            reason: "16:9 — avatars grid não escala" }
    - { id: gdn_leaderboard,        reason: "728x90 — mockup + participantes ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — avatars e bolhas de fala ilegíveis" }
---

# Group / Community Access

Anúncio estático com mockup de comunidade ativa — pode ser grupo de WhatsApp, Telegram, Discord, ou fórum privado — mostrando avatars de membros, bolhas de conversa reais e contador de membros. Destaca que o curso inclui acesso a uma rede viva, não só conteúdo gravado. Usar em MOFU/BOFU, especialmente para ticket alto onde a comunidade justifica o preço.

## Psicologia

- **Pertencimento + identidade de grupo:** humanos pagam mais para "entrar em uma tribo" que se identifiquem — a comunidade transforma aluno em membro.
- **Prova social implícita:** ver avatars reais + contagem ativa ("4.823 membros online") convence que o curso tem tração — ninguém quer entrar num fórum vazio.

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde-Telegram #0088CC / roxo-Discord #5865F2 / verde-WhatsApp #25D366 (espelhar a plataforma real)
- Mockup de chat: fundo branco #FFFFFF ou cinza-claro #F0F2F5 (chat UI realista)
- Avatars: cores variadas, tons naturais de pele
- Contador de membros: branco puro #FFFFFF com número grande
- Headline: branco caixa alta
- CTA: amarelo #FFD60A ou coral #E94560 contrastante

**Tipografia:**
- Headline: Montserrat Bold caixa alta 44-52pt
- Contador "4.823 MEMBROS ATIVOS": Montserrat Black condensed 72-90pt
- Nome dos membros no chat: Inter Bold 16-18pt
- Mensagens do chat: Inter Regular 14-16pt
- CTA: Montserrat Bold 28pt

**Iluminação do mockup:** mockup do celular/chat rotacionado -6° em Y, sombra pronunciada (45°, blur 32px, preto 35%), mockup com tela ligada e brilho levemente emanando. Avatars em grid de 5-8 com leve sobreposição (stack effect) indicando "mais membros atrás".

**Fundo:** sólido da cor da plataforma + **4% noise** + elementos flutuantes muito sutis (ícones de balão de chat, check de leitura, bubbles pequenos) no fundo a 10% opacidade.

**Saturação:** fundo na cor saturada da plataforma; mockup em branco; avatars em cores reais; CTA em amarelo/coral para contraste máximo.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline no topo em 2 linhas ("ACESSO VITALÍCIO / À COMUNIDADE PROTOCOLO 55+")
2. Mockup de celular à esquerda (42% da largura) exibindo a interface da comunidade — lista de canais/grupos + últimas mensagens + avatars ativos
3. À direita: stack horizontal de 6-8 avatars circulares sobrepostos (5-10px overlap cada) + número "+4.815 OUTROS"
4. Contador grande em branco: "4.823 MEMBROS ATIVOS" (número dominante)
5. 2 bullets curtos:
   - "Tire dúvidas em <1h, qualquer dia"
   - "Sessão semanal de Q&A com o instrutor"
6. CTA full-width na base
7. Logo bottom-left 8%

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: headline centralizada
- 12-50%: mockup do chat centralizado grande
- 50-65%: stack de avatars + contador "+4.815 OUTROS"
- 65-80%: 2 bullets centralizados
- 80-90%: CTA full-width

**16:9:** NÃO SUPORTADO. Mockup vertical de celular + grid de avatars perde impacto em wide. Para 16:9 usar F131 (Bundle Value Stack horizontal) adaptado com comunidade como bônus destacado.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium Community Access ad in {ASPECT_RATIO} aspect ratio for {COURSE_NAME}.

COMPOSITION (horizontal layout):
- Background: saturated {PLATFORM_COLOR} with 4% grain and faint floating chat bubble icons at 10% opacity
- Top: headline "{AD_HEADLINE}" in white bold uppercase Montserrat Bold, 2 lines max
- Left 42% width: photorealistic mockup of a smartphone showing a community chat interface "{COMMUNITY_MOCKUP_VISUAL}", white chat UI with channel list, last 3 messages visible, small online status indicators (green dots), mockup rotated -6 degrees on Y-axis, drop shadow at 45 degrees 35% opacity 32px blur, subtle glow emanating from the phone screen
- Right 58% upper area: horizontal stack of 6 circular member avatars with 5-10px overlap (stack-effect), diverse people 45-65 years old, followed by label "+{REMAINING_MEMBERS} outros" in white Inter SemiBold
- Right 58% middle: large member counter "{MEMBER_COUNT}" in Montserrat Black condensed 72-90pt white + small label "MEMBROS ATIVOS" below
- Right 58% lower: 2 benefit bullets "{BENEFIT_1}" and "{BENEFIT_2}" with small yellow check icons, Inter SemiBold 20-24pt white
- Bottom strip: full-width yellow #FFD60A rectangular CTA button with black bold uppercase text "{CTA_TEXT}"
- Bottom-left: small course logo at 8% width

STYLE:
- Community-first aesthetic, platform-native visual code (colors match the real platform)
- All text solid flat colors with correct spelling mandatory
- Only the smartphone mockup has realistic depth and screen glow — all UI elements flat vector
- Avatars look natural and diverse, matching target demographic
- Scroll-stopping at 200px thumbnail height
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Smartphone mockup with chat
2. Member counter
3. Headline
4. Avatar stack
5. CTA
6. Benefit bullets

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 12%: headline "{AD_HEADLINE}" centered white uppercase
- Middle (12-50%): enlarged smartphone mockup centered, chat UI visible
- Middle-lower (50-65%): horizontal avatar stack + "+{REMAINING_MEMBERS} outros" + "{MEMBER_COUNT} MEMBROS ATIVOS" centered
- Lower (65-80%): 2 benefit bullets centered with yellow check icons
- Bottom (80-90%): full-width yellow CTA button with black text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `COURSE_NAME` | sim | — | `"Protocolo 55+ Douravita"` |
| `AD_HEADLINE` | sim | — | `"ACESSO VITALÍCIO\nÀ COMUNIDADE 55+"` |
| `PLATFORM_COLOR` | sim | — | `"#25D366"` (WhatsApp) / `"#0088CC"` (Telegram) / `"#5865F2"` (Discord) |
| `COMMUNITY_MOCKUP_VISUAL` | sim | — | `"Telegram community interface with channel list on the left sidebar, active chat showing a welcoming message from the admin and 2 recent member messages, green online indicators visible"` |
| `MEMBER_COUNT` | sim | — | `"4.823"` |
| `REMAINING_MEMBERS` | sim | — | `"4.815"` |
| `BENEFIT_1` | sim | — | `"Dúvida respondida em menos de 1h"` |
| `BENEFIT_2` | sim | — | `"Q&A semanal ao vivo com o Dr. Carlos"` |
| `CTA_TEXT` | sim | `"ENTRAR NA COMUNIDADE"` | `"QUERO ACESSO AO GRUPO"` |
| `TONE` | sim | `"belonging-warm"` | `"belonging-warm"` / `"tribe"` / `"premium-exclusive"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_CATEGORY` | sim | `"online-course"` | `"online-course"` / `"mentorship"` / `"community"` |
| `PRODUCT_STYLE` | sim | `"platform-native"` | `"platform-native"` / `"premium"` / `"modern-tech"` |
| `PLATFORM_NAME` | sim | `"Telegram"` | `"WhatsApp"` / `"Discord"` / `"Fórum Privado"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (pertencimento):**
```
4.823 pessoas 55+ que já estão fazendo o Protocolo Douravita.

Tem gente em Pelotas, no interior do Piauí, em Lisboa. Gente que começou essa semana e gente que tá na 3ª turma.

Você pergunta, eles respondem. Você posta resultado, eles comemoram.

Isso não vem separado — tá incluso 👆
```

**Primary Text — Variação B (utilidade prática):**
```
Dúvida de suplemento às 22h de uma sexta?

Na comunidade do Protocolo 55+ tem resposta em menos de 1h, qualquer dia, qualquer hora.

4.823 alunos ativos. Q&A semanal ao vivo. É assim que o curso funciona de verdade.
```

**Primary Text — Variação C (FOMO gentil):**
```
O que falta em 95% dos cursos de saúde 55+ é comunidade.

A gente tem. Telegram ativo, 4.800+ membros, 6 canais, sessão ao vivo toda semana.

Esse é o motivo de quem entrou não ter saído.
```

**Título do anúncio (headline):**
- A: `Comunidade com 4.800+ membros ativos`
- B: `Dúvida respondida em <1h`
- C: `Q&A semanal ao vivo no Telegram`

## Variações A/B do Formato

1. **V1 — Grupo de WhatsApp:** trocar verde Telegram por verde WhatsApp #25D366, mockup mostrando grupo de WhatsApp com avatars + última mensagem. Familiar para público 55+ que já usa WhatsApp diariamente.
2. **V2 — Dark Mode Discord:** fundo roxo #5865F2 + mockup Discord em dark mode + avatars estilo gamer. Para audiência mais jovem/tech (não se aplica bem ao público 55+ Douravita — usar só se o curso for tech/coding).
3. **V3 — Depoimentos em Balões:** substitua o mockup de chat por balões de fala flutuando com citações reais curtas de membros ("me respondeu em 20 min", "achei o Dr. aqui antes do curso") + avatars ligados a cada balão. Versão mais editorial/testimonial.

## Compliance (BR)

- **CDC + Art. 37:** acesso anunciado (vitalício, ilimitado) precisa ser honrado. Fechar grupo 1 ano depois sem aviso = propaganda enganosa.
- **Meta Ads:** mockups de plataformas de terceiros (WhatsApp, Telegram, Discord) são permitidos desde que estilizados como ilustração — evitar reproduzir logo EXATO de forma que pareça endosso das plataformas.
- **LGPD:** avatars de membros usados no ad devem ser fictícios ou ter autorização de uso de imagem. Nunca usar fotos reais de alunos sem termo.
- **Saúde 55+ (Douravita):** comunidade não pode oferecer prescrição / diagnóstico. Moderação orientada a redirecionar para o médico do aluno.

## Export Specs

- Formato: PNG (preferido para detalhes do mockup) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F347-comunidade-{plataforma}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- Logo real da plataforma (WhatsApp/Telegram/Discord) em overlay — melhor que IA gerar
- Disclaimer "*acesso vitalício enquanto a comunidade estiver ativa" em 10pt
- Logo do curso em alta resolução
- URL / short link
- QR code

## Erros Comuns

1. **Avatars de stock photo famosos:** Nano Banana puxa Unsplash clichê; se reconhecer o rosto de outra campanha, queima credibilidade. Forçar "diverse anonymous middle-aged people" no prompt.
2. **Número de membros redondo demais:** "5.000 MEMBROS" parece marketing; "4.823" parece real. Usar números com décimas/unidades específicas.
3. **Chat mockup vazio ou com lorem ipsum:** balões genéricos matam a prova social. Descrever as mensagens reais no prompt (admin acolhendo, membro compartilhando resultado).
