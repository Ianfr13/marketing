---
id: F191
template_version: 2.0
name: Push Notification Preview
category: App, Mobile & Games
subcategory: Re-engagement & Native UI
industry: tech
ad_type: static
angles: [curiosidade, familiaridade, re-engajamento, native-ui-mimicry]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [app-install, reativacao, curiosidade-click, lookalike]
avoid_for: [premium-luxo, b2b-enterprise, bofu-direto-ecom]
event_tags: [launch, feature-release, reengage-campaign]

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
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — mimic de UI pode confundir leitor, Taboola reprova" }
    - { id: taboola_midarticle,     reason: "Idem — ambiguidade UI/ad" }
    - { id: yt_masthead,            reason: "16:9 — push é elemento vertical/quadrado" }
    - { id: gdn_leaderboard,        reason: "728x90 — notificação não cabe com legibilidade" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: fb_right_column,        reason: "Low-res — detalhe de UI fica borrado" }
    - { id: fb_marketplace,         reason: "Marketplace é contexto de shopping, push não fit" }
---

# Push Notification Preview

Anúncio estático que renderiza uma notificação push realista (iOS ou Android) com copy provocativa como elemento hero. Usar para despertar curiosidade em público frio, simular "o que você receberia se instalasse o app" ou campanhas de reativação de usuários que desligaram notificações.

## Psicologia

- **Familiaridade native-UI:** cérebro reconhece UI de push do sistema operacional em <200ms; pattern interrupt é imediato porque parece "recebi mensagem".
- **Curiosidade por copy truncado:** notificações mostram preview curto; deixar em aberto cria loop de informação fechada (Zeigarnik) que só resolve instalando/abrindo o app.

## Visual DNA

**Paleta (uso exato):**
- Fundo: neutro escuro (#0A0A0A) para iOS dark, ou gradiente wallpaper borrado
- Card da notificação: vidro fosco (glassmorphism) — branco com 70-80% opacidade + blur de fundo, ou preto translúcido (iOS dark mode)
- Ícone do app: quadrado rounded 22% radius com cores vibrantes da marca
- Texto do app name: SF Pro Semibold 14pt (iOS) ou Roboto Medium (Android) cinza #8E8E93
- Título da notificação: SF Pro Semibold 15pt branco ou preto
- Corpo: SF Pro Regular 15pt cinza claro

**Tipografia (replicar UI do sistema):**
- iOS: SF Pro Display / SF Pro Text
- Android: Roboto / Google Sans
- **NÃO usar Montserrat ou fontes genéricas** — destrói o efeito native

**Iluminação do ambiente:** wallpaper de lockscreen (foto borrada de paisagem, gradiente, ou cor sólida escura). Se wallpaper for foto, aplicar blur gaussiano 40-60px e darken 20%.

**Fundo:** relógio/hora + data no topo (iOS) com 2% noise para evitar aparência CGI. Elementos de UI do sistema (signal, bateria) podem estar presentes mas baixa prioridade.

**Saturação:** alta no ícone do app (para pop visual), baixa no fundo (para simular lockscreen real).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Fundo: lockscreen mockup (wallpaper borrado + hora grande no topo opcional)
2. Notificação card centralizada verticalmente, ocupando 80% da largura
3. Dentro do card: ícone do app à esquerda (60x60px relative), nome do app + timestamp à direita topo, título em negrito, corpo em 1-2 linhas
4. Abaixo do card: headline em tipografia própria da marca (fora do UI), convidando a ação
5. CTA na base (fora da notificação)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px e bottom 250px
- Top 5-15%: Hora grande (simulando lockscreen) "14:32" + data
- 15-25%: vazio (wallpaper)
- 25-60%: Push notification card centralizado (realista, escala maior que em 4:5)
- 60-75%: Headline da marca em tipografia própria
- 75-90%: CTA pill
- 90-100%: Logo (crop-safe)

**16:9:** NÃO SUPORTADO. Notificação é elemento vertical/quadrado native. Para horizontal, usar F193 (banner "você recebeu um alerta").

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a realistic Push Notification Preview ad in {ASPECT_RATIO} aspect ratio mimicking {OS_STYLE} lock screen notification for {PRODUCT_NAME}.

COMPOSITION:
- Background: {WALLPAPER_STYLE} (softly blurred 50px gaussian, darkened 20%) acting as lockscreen wallpaper, with subtle 2% noise to avoid CGI feel
- Top-center (small): system UI elements — clock "{TIME_DISPLAY}" large in thin white condensed, date "{DATE_DISPLAY}" below in smaller weight, matching {OS_STYLE} typography
- Center: realistic push notification card, white glassmorphic with 75% opacity and 40px backdrop blur effect, rounded corners 18px, soft shadow 20% opacity beneath
  - Left inside card (60x60px): app icon "{APP_ICON_DESCRIPTION}" rounded square 22% radius, vibrant {BRAND_COLOR} fill
  - Top-right inside card: app name "{APP_NAME}" in {OS_STYLE} semibold gray #8E8E93, timestamp "{TIMESTAMP}" aligned right
  - Below app name: notification title "{NOTIF_TITLE}" in {OS_STYLE} semibold dark text, single line
  - Below title: notification body "{NOTIF_BODY}" in {OS_STYLE} regular gray, max 2 lines, ending with ellipsis if truncated
- Below notification (outside the UI), 80px gap: marketing headline "{HEADLINE}" in {BRAND_FONT} bold in white on dark background
- Bottom-center: pill-shaped CTA button in {ACCENT_COLOR} with white bold text "{CTA_TEXT}"

STYLE:
- Hyper-realistic native OS UI mimicry, pixel-perfect SF Pro (iOS) or Roboto (Android) typography
- Notification card must look authentic to the OS — correct spelling mandatory
- Wallpaper is soft and moody, not competing with notification
- Marketing elements (headline, CTA) below the UI mockup, visually separated
- Mobile-first legibility
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Notification card (complete with icon, title, body)
2. Marketing headline
3. CTA button
4. Lockscreen clock/date
5. Wallpaper detail (can be simplified)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with full lockscreen vertical:
- Safe zones: avoid top 250px and bottom 250px
- Top (5-15%): enlarged lockscreen clock and date
- 25-60%: notification card centered, scaled to ~70% width
- 60-75%: marketing headline
- Bottom-safe (75-90%): pill CTA
- 90-100%: logo or URL (crop-safe)

Everything else identical to base. Keep the wallpaper visible above and below the notification.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita Lembrete"` |
| `APP_NAME` | sim | — | `"DOURAVITA"` |
| `APP_ICON_DESCRIPTION` | sim | — | `"stylized D letter on emerald gradient"` |
| `OS_STYLE` | sim | `"iOS"` | `"iOS"` / `"Android"` |
| `WALLPAPER_STYLE` | sim | — | `"dark blurred mountain landscape at dusk"` |
| `TIME_DISPLAY` | sim | `"08:30"` | `"14:32"` / `"22:15"` |
| `DATE_DISPLAY` | sim | — | `"Quarta, 24 de Abril"` |
| `TIMESTAMP` | sim | `"agora"` | `"agora"` / `"há 1m"` / `"há 2h"` |
| `NOTIF_TITLE` | sim | — | `"Lembrete: Creatina"` |
| `NOTIF_BODY` | sim | — | `"Tá na hora do seu pote hoje. 1 scoop com água..."` |
| `HEADLINE` | sim | — | `"NUNCA MAIS ESQUEÇA"` |
| `BRAND_COLOR` | sim | `"#10B981"` | hex |
| `ACCENT_COLOR` | sim | `"#FBBF24"` | hex |
| `BRAND_FONT` | sim | `"Montserrat"` | `"Montserrat"` / `"Inter"` |
| `CTA_TEXT` | não | `"BAIXAR O APP"` | `"INSTALAR GRÁTIS"` |
| `TONE` | sim | `"curious-native"` | `"curious-native"` / `"urgent"` |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"playful"` |
| `PRODUCT_CATEGORY` | sim | `"app"` | `"app"` / `"saas"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (curiosidade):**
```
Essa é a notificação que a gente envia.

Simples assim: você cadastra seu suplemento, escolhe o horário, a gente lembra.

Sem spam, sem "você está vivo?" — só o lembrete que você precisa.

Baixa grátis.
```

**Primary Text — Variação B (dor específica):**
```
Se você já tomou suplemento por 2 meses e parou, foi por esquecimento. Dado.

Resolve com uma notificação por dia.

App Douravita — grátis, sem anúncio.
```

**Primary Text — Variação C (provocação):**
```
"Pô, esqueci de tomar a creatina HOJE de novo."

A gente criou um app pra essa frase virar passado.

Link na bio.
```

**Título do anúncio (headline):**
- A: `O Lembrete que Você Precisa`
- B: `App Grátis — Nunca Esqueça`
- C: `1 Notificação, 0 Esquecimento`

## Variações A/B do Formato

1. **V1 — Múltiplas Notificações Empilhadas:** 3-4 notificações empilhadas no card (storytelling mini: "Hora da creatina" → "Marcou? Bom trabalho" → "Série completa!"). Comunica experiência contínua do app.
2. **V2 — Com Ação Swipe (iOS):** mostrar notificação já deslizada lateralmente com botões "Marcar como tomado" e "Adiar 10min" revelados. Comunica interatividade do app.
3. **V3 — Dark Mode Android:** usar estilo Material You Android 14 com cores dinâmicas do wallpaper. Audiência Android tem 45% do Brasil — variante matters.

## Compliance (BR)

- **Meta Ads:** Meta reprova anúncios que "parecem notificações do sistema operacional" se NÃO tiverem a palavra "anúncio" ou branding claro; mitigar com headline + CTA marketing VISÍVEL fora do card.
- **CDC Art. 6:** informação clara — o anúncio não pode enganar usuário a clicar pensando que é notificação real. Manter contexto de "preview do app Douravita" explícito.
- **LGPD:** mostrar notificação com nome pessoal ("Bom dia, Ian") no exemplo é ok — na produção, cada user vê o seu.

## Export Specs

- Formato: PNG (tipografia de UI precisa ser crisp)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F191-{app-slug}-{os-style}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma:
- Seta/ícone do CTA
- Logo da marca no rodapé (fora da notificação)
- Badges App Store / Google Play
- Disclaimer "preview ilustrativo"
- URL / short link

## Erros Comuns

1. **Tipografia errada no card:** usar Montserrat ou Arial no mockup da notificação destrói a ilusão native. SEMPRE SF Pro (iOS) ou Roboto (Android) — ou o formato perde 70% do efeito.
2. **Notificação genérica demais:** "Você tem uma mensagem" não engaja. O corpo precisa ter conteúdo específico e provocativo (truncado na hora certa) — é aí que mora a curiosidade.
3. **UI completo sem headline marketing:** publicar só o mockup parece que é screenshot roubado; Meta reprova ou performance despenca. Sempre incluir headline + CTA fora do UI.
