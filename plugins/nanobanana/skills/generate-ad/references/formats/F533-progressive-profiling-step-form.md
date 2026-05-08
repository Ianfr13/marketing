---
id: F533
template_version: 2.0
name: Progressive Profiling / Step Form
category: Lead Generation & Performance
subcategory: Form Optimization / Lead Magnet
industry: multi
ad_type: static
angles:
- lead-gen
- friction-reduction
- curiosity
- personalization
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- quiz-funnel
- low-friction-optin
- diagnostic-offer
avoid_for:
- bofu-direct-sale
- premium-luxo
- brand-awareness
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — mock de formulário aparenta landing page, viola editorial
  - id: taboola_midarticle
    reason: Native — CTA de step form é transacional demais
  - id: yt_masthead
    reason: 16:9 quebra a escada vertical de steps
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para ilustrar progresso multi-step
  - id: gdn_mobile_banner
    reason: 320x50 — impossível comunicar escada de perguntas
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop — perde o micro-texto das etapas
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  BG_SECONDARY: '#EEF4FF'
  TEXT_PRIMARY: '#111827'
  ACCENT: '#2563EB'
  BORDER: '#E5E7EB'
  BG_PRIMARY_2: '#6B7280'
  CTA_TEXT: '#FFFFFF'
---

# Progressive Profiling / Step Form

Anúncio estático que simula um formulário quebrado em micro-etapas — uma pergunta simples por tela — para derrubar a barreira psicológica de formulários longos. Usar para lead-gen com ticket médio-alto, quiz de diagnóstico e funis onde o custo por lead importa mais que volume bruto.

## Psicologia

- **Compromisso incremental (foot-in-the-door):** uma pergunta fácil cria mini-sim que engaja o lead antes de pedir email/telefone — taxa de completude 2-3x maior que form único.
- **Barra de progresso visível:** reduz ansiedade de "quanto falta" — o cérebro completa padrões quase cheios (Efeito Zeigarnik).

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: off-white limpo (#F8F9FA) ou azul-gelo (#EEF4FF)
- Card do formulário: branco puro (#FFFFFF) com sombra suave
- Primária (botão/progresso): azul confiança (#2563EB) ou verde-menta (#10B981)
- Texto título: grafite (#111827)
- Texto secundário: cinza (#6B7280)
- Destaque "Etapa X/Y": verde sucesso (#10B981) para passos completos

**Tipografia:**
- Headline fora do mock: Inter Bold ou Montserrat Bold, 36-44pt
- Pergunta dentro do mock: Inter SemiBold 28-32pt
- Label de etapa (1 de 4): Inter Medium 16pt, tracking 1px
- Botão: Inter Bold 20-22pt

**Iluminação do card:** card com drop shadow suave 0/8px blur 24px, 15% opacidade preto. Bordas arredondadas 16-20px. Sem specular — UI é flat. Se houver mockup de celular ao lado, iluminação ambiente soft de topo, sem reflexos marcados.

**Fundo:** solid-color ou gradiente sutil off-white para azul-gelo (2-3% transição). 3% noise imperceptível para evitar banding. Sem padrões distrativos.

**Saturação:** baixa no fundo, média-alta apenas no botão CTA e barra de progresso para direcionar olhar.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline fora do mock topo-esquerdo (max 7 palavras): "Descubra em 30 segundos"
2. Mockup do card de formulário centralizado-direito (60% da largura), borda arredondada
3. Dentro do card: label "Etapa 2 de 4", barra de progresso 50% preenchida, pergunta curta, 2-4 opções como botões-pill
4. Abaixo do card: micro-copy "Leva menos de 1 minuto • Sem email obrigatório"
5. Indicador visual de cursor/dedo sobre uma das opções (dica de interação)
6. CTA abaixo do mock: "COMEÇAR AGORA" em botão sólido

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px (profile bar) e bottom 250px (nav/swipe)
- Top 10-20%: Headline 2 linhas centralizado
- 20-75%: Card do formulário dominante (ocupa largura quase total), barra de progresso no topo, pergunta grande, opções empilhadas verticalmente como botões-pill
- 75-85%: Micro-copy de baixa fricção
- 85-95%: CTA full-width

**16:9:** NÃO SUPORTADO. Layout horizontal wide achata a hierarquia vertical das etapas. Usar formato F122 (Review-First Product Card) para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean lead-generation ad mockup in {ASPECT_RATIO} aspect ratio showing a progressive-profiling step form for {BRAND_OR_OFFER}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with a subtle cool-tint gradient toward {BG_SECONDARY} in the lower-right, with 3% micro-noise to prevent banding
- Top-left area (25% width, 40% height): headline "{HEADLINE}" in bold dark graphite {TEXT_PRIMARY}, Inter Bold or Montserrat Bold, max 2 lines, uppercase or sentence case per {TONE}
- Center-right (60% width): floating white card mockup representing a single-step form, rounded corners 20px, soft drop shadow at 0 8 24 rgba black 15 percent
- Inside the card, top: thin progress bar 50 percent filled in {ACCENT}, rounded pill ends, with step label "Etapa {CURRENT_STEP} de {TOTAL_STEPS}" in medium gray Inter Medium 16pt above it
- Inside the card, middle: short question text "{QUESTION_TEXT}" in dark graphite, Inter SemiBold 30pt, exactly one line or two lines max
- Inside the card, lower: 2 to 4 pill-shaped option buttons stacked or in a 2x2 grid, each with light gray border {BORDER}, white fill, option text "{OPTION_LABELS}" in Inter Medium, fully readable
- Small pointer or finger tap indicator hovering over the recommended option, subtle glow ring
- Below the card: micro-copy "Leva menos de 1 minuto — sem email obrigatório" in {BG_PRIMARY_2} Inter Regular 14pt
- Bottom-center: CTA rectangular button in {ACCENT} with white bold text "{CTA_TEXT}", rounded corners 12px, clean typography only, no icon inside
- No mobile phone bezel around the card — it is a pure floating UI mock

STYLE:
- Clean SaaS landing-page aesthetic, high-trust, low-friction feel
- Flat UI elements with subtle shadows only on the form card
- High contrast text, mobile-first legibility
- All text elements use solid flat colors with correct spelling mandatory
- Custom illustration feel, editorial polish, no stock-photo appearance
- Readable at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Form card with question and progress bar
2. CTA button
3. Headline
4. Micro-copy under the card
5. Pointer/finger indicator

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): Headline "{HEADLINE}" centered, bold dark graphite, max 2 lines
- Middle (20-75%): Form card mockup enlarged to occupy near full width, progress bar at top, question text large and centered, option pills stacked vertically full-width instead of grid
- Below card (75-85%): micro-copy line centered
- Lower (85-95%): CTA button full-width solid blue with white bold text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_OR_OFFER` | sim | — | `"Diagnóstico de Creatina Douravita"` |
| `HEADLINE` | sim | — | `"Descubra sua dose\nideal em 30 segundos"` |
| `QUESTION_TEXT` | sim | — | `"Qual seu principal objetivo?"` |
| `OPTION_LABELS` | sim | — | `"Ganhar massa / Performance / Longevidade / Energia"` |
| `CURRENT_STEP` | sim | `"2"` | `"1"` / `"2"` / `"3"` |
| `TOTAL_STEPS` | sim | `"4"` | `"3"` / `"4"` / `"5"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/saas/finance/education) |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"playful"` / `"premium"` |
| `TONE` | sim | `"friendly-expert"` | `"friendly-expert"` / `"casual"` / `"clinical"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"COMEÇAR DIAGNÓSTICO"` | `"FAZER TESTE"` / `"DESCOBRIR AGORA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#10B981"` (substitui azul por verde) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (baixa fricção):**
```
4 perguntinhas rápidas e a gente te diz qual creatina combina com o seu objetivo.

Sem email obrigatório. Sem enrolação.

Leva menos de 1 minuto — e você ganha um guia personalizado no fim.
```

**Primary Text — Variação B (curiosidade + autoridade):**
```
A dose de creatina ideal para você depende de 3 fatores: idade, objetivo e rotina.

Responde esse diagnóstico rápido (4 perguntas) e recebe a recomendação exata para o seu caso.

Feito com base em protocolos de longevidade usados na clínica.
```

**Primary Text — Variação C (direta):**
```
Ganhar massa ou longevidade?

Responde 4 perguntas e eu te mando a dose certa.

(Leva 30 segundos)
```

**Título do anúncio (headline):**
- A: `Diagnóstico em 30s`
- B: `Qual creatina combina com você?`
- C: `4 perguntas, 1 recomendação`

## Variações A/B do Formato

1. **V1 — Progress Rings:** substituir barra de progresso horizontal por anel circular "2/4" ao lado da pergunta. Mais clean, funciona melhor em 1:1. Percebido como "quiz premium".
2. **V2 — Emoji Options:** cada botão-opção ganha um emoji grande à esquerda (💪 🏃 🧬 ⚡). Aumenta CTR em audiência fria cold, cai um pouco em BOFU.
3. **V3 — Dark Mode:** fundo grafite #0F172A, card branco mantido, CTA verde-menta #10B981. Percebido como "tech/SaaS sério", serve nicho B2B e finance.

## Compliance (BR)

- **LGPD:** se o anúncio promete "sem email obrigatório", a landing page DEVE cumprir — coleta só pode ocorrer na etapa final e com opt-in claro. Descumprimento = propaganda enganosa (Art. 37 CDC).
- **Meta Ads:** mockups de formulário dentro do criativo são aceitos desde que não imitem interface nativa do Meta (Instant Form oficial). Evitar usar logo ou UI do Facebook/IG no card.
- **Produto saúde (Douravita):** a pergunta/opções não podem prometer cura ou resultado garantido ("ganhar massa em 7 dias" reprova). Manter linguagem de diagnóstico e recomendação.

## Export Specs

- Formato: PNG (preferido, preserva nitidez do texto da UI) ou JPG 92% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB para carregamento rápido no feed
- DPI: 72 (web)
- Nome do arquivo: `F533-{offer-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Ícone de seta ou setinha no botão CTA (modelo erra direção 40% das vezes)
- Logo da marca em miniatura (rodapé ou topo do card)
- Ícones de cadeado/selo "100% seguro" ao lado do micro-copy
- Selos LGPD / privacidade
- URL / short link de tracking
- QR code (se for ativação offline)

## Erros Comuns

1. **Pergunta longa demais:** se `QUESTION_TEXT` passa de 10 palavras, quebra a promessa de "rápido". Cortar para ≤8 palavras.
2. **Total_steps > 5:** o cérebro lê como formulário longo disfarçado — CTR cai. Manter 3-4 etapas visíveis.
3. **CTA vago ("Saiba mais"):** o formato promete ação imediata, CTA deve refletir início de processo ("Começar Diagnóstico", "Fazer Teste"), nunca genérico.
