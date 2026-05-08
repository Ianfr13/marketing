---
id: F153
template_version: 2.0
name: Free Trial / Demo CTA Card
category: SaaS & Services
subcategory: Lead Generation
industry: multi
ad_type: static
angles:
- risco-zero
- trial
- demo
- lead-gen
- conversao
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
- lead-gen
- saas
- servicos
- assinaturas
- demo-agendada
avoid_for:
- compra-unica-fisica
- tofu-frio
- impulso-consumo
event_tags:
- launch
- product-update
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
    reason: Native — CTA direto 'teste gratis' viola editorial
  - id: taboola_feed_square
    reason: Native — trial offer e reprovado como native
  - id: taboola_midarticle
    reason: Native — tom de lead-gen agressivo inadequado
  - id: yt_masthead
    reason: 16:9 achata hierarquia do CTA
  - id: gdn_leaderboard
    reason: 728x90 — sem espaco para beneficios + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — impossivel
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — CTA perde impacto
template_color_defaults:
  BG_PRIMARY: '#4F46E5'
  BG_SECONDARY: '#06B6D4'
  BG_PRIMARY_2: '#FFFFFF'
  BADGE_BG: '#FBBF24'
  BADGE_TEXT: '#000000'
  BG_PRIMARY_3: '#1F2937'
  ACCENT: '#10B981'
  TEXT_MUTED: '#6B7280'
  CTA_BG: '#000000'
  CTA_TEXT: '#FBBF24'
---

# Free Trial / Demo CTA Card

Anuncio estatico centrado em uma oferta de teste gratuito ou demo com risco zero, destacando duracao do periodo, sem cartao de credito e principais beneficios do trial. Usar para lead-gen de SaaS, servicos e assinaturas onde a conversao exige experiencia antes da compra.

## Psicologia

- **Risco zero dispara acao:** quando o custo de tentar e literalmente zero, a barreira de decisao cai — "o que eu tenho a perder?" e o gatilho mais poderoso de lead-gen.
- **FOMO de valor:** "14 dias completos" ou "acesso total" posicionam o trial como algo que teria preco alto — o usuario sente que esta ganhando um beneficio de valor grande.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente confiavel roxo-azul (#4F46E5 → #06B6D4) ou verde-teal (#059669 → #10B981)
- Card central: branco puro (#FFFFFF)
- Headings: branco no gradiente, preto (#1F2937) dentro do card
- Badge "GRATIS": amarelo vibrante (#FBBF24) ou verde limao (#84CC16)
- Checks de beneficios: verde (#10B981)
- CTA: preto (#000000) ou amarelo com texto preto
- Texto "sem cartao": cinza medio (#6B7280) em destaque

**Tipografia:**
- Headline: Montserrat Bold 44pt caixa alta branca
- Numero dias: Montserrat Black 96pt (elemento dominante)
- "DIAS GRATIS": Montserrat Black 28pt
- Beneficios: Inter Medium 20pt
- CTA: Montserrat Bold 24pt caixa alta
- Disclaimer "sem cartao": Inter SemiBold 16pt

**Iluminacao:** formato UI/flat. Card flutuante com drop shadow: angulo 90°, blur 40px, opacidade 35% (fundo colorido exige sombra forte).

**Fundo:** gradiente com 5% noise. Elementos decorativos opcionais: circulo borrado 20% opacidade topo-right, forma geometrica amarela top-left.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline topo branco (max 6 palavras): "{HEADLINE_TRIAL}"
2. Card central flutuante (75% largura):
   - Badge "GRATIS" top-right rotacao -8°
   - Numero gigante "{TRIAL_DAYS}" centralizado
   - Texto "DIAS {TRIAL_TYPE}" abaixo do numero
   - 3 beneficios com checks verdes
   - Disclaimer "{NO_CREDIT_CARD_TEXT}" em destaque
   - CTA embutido no card inferior
3. Elementos visuais decorativos sutis no gradiente

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: Headline
- 12-85%: Card central flutuante full-width com numero gigante + beneficios + CTA interno
- 85-95%: Disclaimer + micro-copy

**16:9:** NAO SUPORTADO. CTA vertical com numero dominante nao traduz pra wide. Para wide, usar F154 (Trial Banner Wide).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-conversion Free Trial / Demo CTA Card ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (centered floating card on gradient):
- Background: bold gradient from {BG_PRIMARY} to {BG_SECONDARY}, with subtle 5% grain, optional soft blurred geometric decoration shapes at low opacity
- Top 12%: Headline "{HEADLINE_TRIAL}" centered in Montserrat Bold uppercase white, max 6 words, high contrast
- Center (75% width): floating white card {BG_PRIMARY_2} with 20px rounded corners, soft drop shadow at 90 degrees 35% opacity 40px blur
- Inside card top-right: {BADGE_BG} pill badge with {BADGE_TEXT} bold text "GRATIS", rotated -8 degrees, subtle soft shadow
- Inside card center: massive number "{TRIAL_DAYS}" in Montserrat Black 96pt {BG_PRIMARY_3}, centered, dominant element
- Below number: text "DIAS {TRIAL_TYPE}" in Montserrat Black 28pt medium-weight black, centered
- Middle: 3 benefit rows each with {ACCENT} checkmark icon and benefit text in Inter Medium 20pt dark gray, left-aligned with consistent padding
- Below benefits: disclaimer line "{NO_CREDIT_CARD_TEXT}" in Inter SemiBold 16pt {TEXT_MUTED}, centered, with small lock or shield icon on left
- Inside card bottom: full-width rectangular CTA button in {CTA_BG} with white bold text "{CTA_TEXT}", or {CTA_TEXT} with black text for extra punch

STYLE:
- High-conversion SaaS landing page aesthetic translated to ad
- Bold gradient background for scroll-stopping contrast
- White card for clarity and trust
- Flat UI throughout, typography does the work
- Mobile-first legibility, all text with correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Massive trial days number
2. "GRATIS" badge
3. CTA button
4. Three benefits
5. Headline
6. No-credit-card disclaimer

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical expanded layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 12%: Headline centered, white Montserrat Bold
- 12-85%: floating white card full-width with yellow "GRATIS" badge, massive trial days number, 3 benefits, disclaimer, and internal CTA button
- 85-95%: micro-copy with supporting text

Everything else (style, palette, card lift, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Plataforma Douravita Labs"` |
| `HEADLINE_TRIAL` | sim | — | `"TESTE SEM COMPROMISSO"` |
| `TRIAL_DAYS` | sim | — | `"14"` |
| `TRIAL_TYPE` | sim | `"GRATIS"` | `"GRATIS"` / `"DE DEMO"` / `"DE TESTE"` |
| `BENEFIT_1` | sim | — | `"Acesso completo a todos os recursos"` |
| `BENEFIT_2` | sim | — | `"Suporte por chat em portugues"` |
| `BENEFIT_3` | sim | — | `"Exportacao de relatorios ilimitada"` |
| `NO_CREDIT_CARD_TEXT` | sim | `"Sem cartao de credito. Sem pegadinha."` | `"Nenhum dado de cartao solicitado."` |
| `CTA_TEXT` | sim | `"COMECAR GRATIS"` | `"QUERO TESTAR"` / `"AGENDAR DEMO"` |
| `TONE` | sim | `"bold-trustworthy"` | `"bold-trustworthy"` / `"friendly"` / `"premium"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"premium"` |
| `PRODUCT_CATEGORY` | sim | — | `"saas"` / `"health-service"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (risco zero):**
```
Ainda na duvida se creatina e pra voce?

A gente marca uma consulta de 15 minutos, entende seu treino e sua rotina, e indica o que faz sentido (e o que nao faz).

Sem cartao. Sem venda forcada. Agenda no link.
```

**Primary Text — Variação B (valor gratuito):**
```
Uma consulta dessas com nutri especializada custa R$150-250 no mercado.

A gente oferece 15 minutos gratis pra entender seu caso antes de voce comprar qualquer coisa aqui.

Vaga limitada por semana — agenda cedo.
```

**Primary Text — Variação C (curiosidade):**
```
Todo mundo vende suplemento. A gente diagnostica antes de vender.

15 minutos com nossa nutri, avaliacao personalizada, recomendacao honesta.

Sem cartao, sem taxa, sem compromisso. Agenda ai.
```

**Título do anuncio (headline):**
- A: `Consulta gratis 15 min`
- B: `Teste sem cartao`
- C: `Diagnostico antes da compra`

## Variações A/B do Formato

1. **V1 — Countdown de Vagas:** substituir badge "GRATIS" por "SO 12 VAGAS ESTA SEMANA" — ancora urgencia + escassez na oferta gratuita.
2. **V2 — Social Proof Embedded:** adicionar mini-linha "+2.300 pessoas ja testaram" abaixo do numero gigante. Bind trial com prova social.
3. **V3 — Before/After Trial:** card dividido em dois — esquerda "antes do trial" com lista cinza, direita "depois do trial" com lista verde. Mostra jornada completa.

## Compliance (BR)

- **CDC Art. 49 (direito de arrependimento):** trial gratuito sem cobranca nao dispara direito de arrependimento, mas se cobrar dps automaticamente precisa avisar 7 dias antes.
- **Meta Ads:** "FREE TRIAL" e aprovado. Evitar "100% GRATIS" — Meta interpreta como promessa absoluta. Preferir "teste gratuito" ou "demo gratis".
- **Produto saude (Douravita):** consulta/demo nao pode sugerir diagnostico medico. Manter linguagem em "avaliacao de perfil" ou "recomendacao de suplementacao", nao "diagnostico".

## Export Specs

- Formato: PNG (preferido, CTA nitido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso max: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F153-{produto-slug}-trial-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo nao deve tentar gerar estes elementos — adicionar em overlay via Figma:
- Seta/icone do botao CTA
- Logo da marca em miniatura
- Termos do trial em link (nao na imagem)
- URL / short link
- QR code
- Icones de confianca (cadeado, escudo, etc.)

## Erros Comuns

1. **Numero pequeno demais:** trial days e o heroi do formato. Se nao ocupa 30% da area do card, o CTA afunda. Aumentar tipograficamente.
2. **Disclaimer ausente:** sem "sem cartao de credito" o CTR cai ~40%. Cliente ferido por trials que pediram cartao fica desconfiado — sempre incluir.
3. **CTA vago ("saiba mais"):** formato e lead-gen, CTA precisa ser de acao ("Comecar Gratis", "Agendar Demo"). "Saiba Mais" converte 50% menos.
