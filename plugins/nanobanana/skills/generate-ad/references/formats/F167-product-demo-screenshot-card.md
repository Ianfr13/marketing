---
id: F167
template_version: 2.0
name: Product Demo Screenshot Card
category: B2B, SaaS & Lead Gen
subcategory: Product Showcase
industry: tech
ad_type: static
angles: [product-first, feature-showcase, aha-moment, clarity]
funnel_stages: [tofu, mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [saas-demo, feature-launch, trial-signup, awareness]
avoid_for: [emotional-products, impulse-beauty, commodity]
event_tags: [product-launch, feature-release]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Native",      aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_midarticle,  name: "Taboola Midarticle",     aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: fb_marketplace,      reason: "Marketplace é ecommerce, não SaaS" }
    - { id: gdn_leaderboard,     reason: "728x90 — screenshot ilegível" }
    - { id: gdn_mobile_banner,   reason: "320x50 — inviável" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem" }
    - { id: fb_right_column,     reason: "Low-res desktop — UI ilegível" }
---

# Product Demo Screenshot Card

Anúncio estático centrado em um screenshot ou mockup da UI do produto (app, dashboard, extensão), destacando o "aha moment" visual. Usar quando o produto é digital/SaaS e a compreensão instantânea do valor depende de ver a tela.

## Psicologia

- **Show don't tell:** uma UI bem composta comunica "produto real e funcional" em 0.3s — elimina a fricção de "será que existe mesmo?".
- **Aha moment pré-clique:** destacar UMA feature específica (não o app inteiro) entrega o "de que se trata" antes do clique, qualificando tráfego.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente suave (roxo #7C3AED → azul #3B82F6), ou dark #0F172A, ou branco premium
- Mockup frame: device chrome realista (macbook, iphone, browser chrome)
- UI do produto: manter cores reais do produto
- Texto contextual: branco #FFFFFF (em dark) ou #0F172A (em claro)
- Callout/anotação: amarelo #FBBF24 ou verde #10B981
- CTA: preto sólido ou cor accent

**Tipografia:**
- Headline: Montserrat Bold 42-48pt em 2 linhas
- Subheadline: Inter Regular 20pt em 1 linha
- Callout/label da feature: Inter SemiBold 18pt em pill
- CTA: Montserrat Bold caixa alta 22pt

**Iluminação do mockup:** shadow 3D elevada (0px 40px 80px opacity 30%) dando sensação de device flutuando. Mockup levemente rotacionado (3-8° eixo Y) para dinamismo ou frontal absoluto para clareza.

**Fundo:** gradiente + formas abstratas em opacidade 15%. Particles/dots pequenos em 20%. Noise 3%.

**Saturação:** média — o mockup precisa ser o hero, fundo não compete.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 15%: Headline bold + subheadline em 1 linha
2. Centro (20-75%): Mockup do device com UI visível, rotacionado 5° Y-axis, ocupando 70% da largura
3. Callout flutuante apontando para a feature destacada (seta + label em pill)
4. Bottom 75-90%: CTA pill + micro-credencial ("grátis por 14 dias, sem cartão")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-25%: Headline + subheadline
- 25-80%: Mockup vertical (mobile device ou portrait orientation), 80% da largura
- Callout flutuante
- 80-90%: CTA pill full-width
- 90-95%: Micro-credencial

**16:9 (suportado — taboola, yt_masthead):**
- Split 45/55: esquerda = headline + subheadline + CTA + credencial; direita = mockup de laptop/desktop em ângulo isométrico.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean Product Demo Screenshot Card in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: smooth gradient from {BG_COLOR_1} to {BG_COLOR_2}, with abstract geometric blobs and small dots in white at 15% opacity scattered throughout, subtle 3% noise, no banding
- Top area (8-22%): headline "{HEADLINE}" in Montserrat Bold 44pt white, max 2 lines, centered; subheadline "{SUBHEADLINE}" in Inter Regular 22pt white at 85% opacity, single line below
- Center (22-78%): realistic 3D mockup of {DEVICE_TYPE} showing the product UI, device rotated 5 degrees on Y-axis for dynamism, elevated with soft drop shadow 0px 40px 80px opacity 30%
  - Inside the device screen: clean software UI with top navigation bar showing "{APP_NAME}", sidebar with 3-4 menu items, main content area featuring "{FEATURE_SHOWCASE}", rendered with realistic typography (Inter Regular), proper spacing, clear hierarchy, and {UI_THEME} theme (light or dark)
- Callout element: rounded pill-shaped label "{FEATURE_LABEL}" in solid {ACCENT_COLOR} with white bold text, connected to the highlighted UI element via a small curved arrow, positioned floating next to the mockup
- Bottom (80-90%): pill-shaped CTA button "{CTA_TEXT}" in solid black #000000 with white bold text, centered
- Bottom strip (90-98%): micro reassurance "{CREDENTIAL_TEXT}" in Inter Regular 18pt white at 75% opacity

STYLE:
- Modern SaaS aesthetic, product-first composition
- Mockup must look like real device with real UI (realistic spacing, real-looking data/content)
- All non-mockup text flat solid color with correct spelling mandatory
- Mockup is the hero; background supports but never competes
- High contrast between device and background
- Readable at Instagram thumbnail size (~200px)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Device mockup with UI
2. Feature callout label
3. Headline
4. CTA
5. Subheadline
6. Credential line

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-25%): Headline + subheadline
- 25-80%: Vertical mobile mockup dominant, portrait iPhone frame with UI
- Callout floating next to mockup
- 80-90%: CTA pill full-width
- 90-95%: Credential line
- Everything else identical to base
```

### Override 16:9 (Taboola/Masthead)

```
Replace COMPOSITION with split:
- Left 45%: headline + subheadline + CTA + credential stacked
- Right 55%: laptop/desktop mockup at isometric 15-degree angle, shadow below
- Everything else identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita Club App"` |
| `PRODUCT_STYLE` | sim | — | `"modern-saas"` |
| `PRODUCT_CATEGORY` | sim | — | `"saas-mobile-app"` |
| `DEVICE_TYPE` | sim | — | `"MacBook Pro"` / `"iPhone 15 Pro"` / `"browser window"` |
| `APP_NAME` | sim | — | `"Douravita Club"` |
| `FEATURE_SHOWCASE` | sim | — | `"protocolo personalizado de creatina com calendário de tomada"` |
| `FEATURE_LABEL` | sim | — | `"novo: lembretes diários"` |
| `HEADLINE` | sim | — | `"Seu protocolo de creatina, dentro do seu celular."` |
| `SUBHEADLINE` | sim | — | `"Dose certa, hora certa, nunca mais esquece."` |
| `BG_COLOR_1` | sim | `"#7C3AED"` | `"#7C3AED"` / `"#0F172A"` |
| `BG_COLOR_2` | sim | `"#3B82F6"` | `"#3B82F6"` / `"#111827"` |
| `ACCENT_COLOR` | sim | `"#FBBF24"` | `"#FBBF24"` / `"#10B981"` |
| `UI_THEME` | sim | `"light"` | `"light"` / `"dark"` |
| `CTA_TEXT` | sim | `"Testar grátis"` | `"Baixar agora"` / `"Começar grátis"` |
| `CREDENTIAL_TEXT` | sim | — | `"Grátis por 14 dias • Sem cartão de crédito"` |
| `TONE` | sim | `"confident-clean"` | — |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | — |
| `ASPECT_RATIO` | sim | `"4:5"` | — |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (benefício + feature):**
```
Toda semana a gente escutava a mesma coisa: "Esqueci de tomar por 3 dias."

Aí criamos o Douravita Club — um app que te lembra, ajusta a dose por idade/peso e mostra seu progresso semanal.

Grátis pra quem já compra a Douravita.

👉 Disponível iOS e Android.
```

**Primary Text — Variação B (direto/utilidade):**
```
Creatina funciona se você toma todo dia. Simples assim.

Douravita Club: app que te lembra na hora certa, registra o que você tomou, e manda gráfico semanal pro seu nutricionista se quiser.

100% grátis pra cliente Douravita.
```

**Primary Text — Variação C (tecnologia + comunidade):**
```
O app que 2.300 clientes da Douravita já estão usando.

Lembretes personalizados. Protocolo por idade. Gráfico de consistência.

Sem mensalidade. Sem anúncio. Só app.
```

**Título do anúncio (headline):**
- A: `App Douravita Club — grátis`
- B: `Lembrete smart de creatina`
- C: `Seu protocolo no celular`

## Variações A/B do Formato

1. **V1 — Dark premium:** fundo #0F172A, mockup com glow luminoso, UI dark mode. Visual premium tech, reduz olhar de "app bobo".
2. **V2 — Multi-device:** 3 devices em cascata (laptop + tablet + phone) mostrando sincronia cross-device. Comunica "plataforma completa" mas reduz densidade de uma feature.
3. **V3 — Before/After UI:** split screen mostrando "planilha do excel confusa" vs "app Douravita limpo". Transformação visual explícita, aumenta CTR mas requer ilustração do "before".

## Compliance (BR)

- **CDC + LGPD:** se o mockup exibe dados pessoais, usar dados fictícios (não nome real de cliente). Política de privacidade linkada na landing.
- **Meta Ads:** apps de saúde não podem prometer diagnóstico — posicionar como "lembrete" e "registro", nunca "tratamento".
- **Produto saúde (Douravita):** dose mostrada no mockup deve estar coerente com protocolo validado (5g/dia para creatina) — não inventar dosagens no screenshot.
- **App Store / Play Store:** se aponta pra store, disclaimer "App disponível nas lojas iOS e Android" na landing.

## Export Specs

- Formato: PNG (preferido, UI crisp) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F167-{feature-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Screenshot REAL da UI substituindo o mockup gerado (crítico — modelo gera UI imprecisa)
- Logo Douravita no header do mockup
- Badges "App Store" / "Google Play" no rodapé
- URL curta de download
- Termos de uso pequenos
- Selos de segurança (LGPD, SSL)

## Erros Comuns

1. **UI genérica/lorem ipsum:** o modelo tende a gerar "placeholder text" na UI. Sempre substituir por screenshot real ou pelo menos texto coerente no prompt.
2. **Mockup sem callout da feature:** sem seta/label destacando UMA coisa, o olho se perde no app inteiro. Callout foca a atenção onde deve.
3. **Device desatualizado:** iPhone 11 ou MacBook 2015 entregam sensação de produto velho. Sempre device atual (iPhone 15+, MacBook M-series).
