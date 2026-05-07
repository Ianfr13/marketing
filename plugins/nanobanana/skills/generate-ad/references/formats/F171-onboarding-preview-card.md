---
id: F171
template_version: 2.0
name: Onboarding Preview Card
category: SaaS & Lead Gen
subcategory: Activation & Trial
industry: tech
ad_type: static
angles: [friccao-zero, setup-rapido, ativacao, no-risk-trial]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [lead-gen, trial-signup, product-launch, activation-uplift]
avoid_for: [premium-luxo, b2b-enterprise-slow-sale, hot-retargeting]
event_tags: [product-launch, feature-announcement, beta-open]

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
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — UI screenshot parece ad, não editorial" }
    - { id: taboola_feed_square,    reason: "Native — CTA de botão na imagem é reprovado" }
    - { id: taboola_midarticle,     reason: "Native — interface visual não casa com conteúdo editorial" }
    - { id: yt_masthead,            reason: "Formato 16:9 quebra stack vertical do preview" }
    - { id: gdn_leaderboard,        reason: "728x90 — UI não é legível" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para UI + CTA" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res desktop — UI screenshot fica ilegível" }
---

# Onboarding Preview Card

Anúncio estático que mostra o produto "por dentro" em passo-a-passo simplificado — tipicamente 3 steps numerados ("1. Sign up  2. Paste link  3. Done") sobre screenshot de UI. Usar para SaaS, apps e ferramentas onde o maior bloqueio é "parece complicado de configurar".

## Psicologia

- **Redução de fricção percebida:** ver o setup completo em 3 steps derruba a suposição de "vou levar horas para começar".
- **Efeito Zeigarnik invertido:** mostrar a tarefa já quase concluída aumenta o desejo de fechar o loop (clicar e terminar).

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white suave (#F8F9FA) ou azul-escuro premium (#1A1A2E) para SaaS B2B
- Primária (headings/UI chrome): azul profundo (#1A1A2E)
- Secundária (texto de apoio): cinza médio (#4B5563)
- Destaque/CTA e checkmarks: rosa-vermelho accent (#E94560) ou verde confirmação (#10B981)
- UI mockup: tons neutros com uma cor de brand em botões ativos

**Tipografia:**
- Headline: Inter Bold 42-52pt, tracking apertado (-0.5%)
- Step numbers: Montserrat Black dentro de círculo sólido, 32pt
- UI text (mockup): SF Pro Text / Inter Regular 14-18pt
- CTA: Inter Semibold 20pt caixa alta

**Iluminação do mockup:** isometric render ou flat mockup sem sombras duras. Se for isométrico, luz soft top-front a 30°, drop shadow sob a tela: ângulo 90°, blur 40px, preto 12% opacidade — parece "floating UI".

**Fundo:** solid color plano ou gradiente muito sutil (5% delta de luminância). Adicionar 3% grain para evitar banding.

**Tratamento de UI:** bordas dos steps com 16px radius, divisor entre steps com linha tracejada 2px #D1D5DB. Zero glossy, zero skeumorfismo.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Topo (0-15%): Headline curta ("Comece em 5 minutos. Sem cartão.")
2. Meio (15-70%): 3 cards horizontais lado-a-lado, cada um com circle number (1,2,3), mini-screenshot da UI daquele step, label de 2-4 palavras
3. 70-80%: Row de social proof (logos de marcas ou "+12.000 equipes")
4. 80-95%: CTA pill "COMEÇAR GRÁTIS" + micro-copy "não pede cartão"
5. 95-100%: Brand lockup discreto

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 15-25%: Headline em 2 linhas
- 25-80%: Os 3 steps empilhados verticalmente (card stack), cada um ocupando ~18% da altura
- 80-90%: CTA pill full-width
- 90-100%: Micro-proof (logos de clientes ou rating)

**16:9:** NÃO SUPORTADO. Stack de 3 steps quebra em wide — cards ficam pequenos demais para a UI ser legível. Usar F172 ou formato de single screenshot.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean Onboarding Preview Card ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, a {PRODUCT_CATEGORY} product.

COMPOSITION (horizontal 3-step layout):
- Background: solid {BG_COLOR} with 3% subtle film grain, no banding
- Top (12% height): headline "{HEADLINE}" in Inter Bold, color #1A1A2E on light bg or white on dark bg, tight tracking, max 8 words, centered or left-aligned
- Middle band (20-70%): three horizontal cards side by side with 24px gap, each card has:
  - Circular step number (1, 2, 3) in solid {ACCENT_COLOR} circle, 80px diameter, white bold numeral centered
  - Below the circle: flat isometric mockup of {PRODUCT_UI_STEP_1}, {PRODUCT_UI_STEP_2}, {PRODUCT_UI_STEP_3} — clean app UI with realistic dashboard elements, soft floating shadow at 90 degrees, 12% opacity
  - Below mockup: short label "{STEP_1_LABEL}", "{STEP_2_LABEL}", "{STEP_3_LABEL}" in Inter Semibold
- 72-82%: social-proof row with muted logos strip or text "{SOCIAL_PROOF}" centered
- 84-94%: CTA pill button with solid {ACCENT_COLOR} fill, white bold text "{CTA_TEXT}", 72px height, 16px radius
- 95-100%: tiny micro-copy "{RISK_REVERSAL}" in muted gray

STYLE:
- Clean minimalist SaaS editorial aesthetic, think Linear/Notion/Stripe landing pages
- Flat UI with soft floating shadows on mockups only, zero text shadow
- All typography with correct spelling mandatory
- Dashboard mockups look believable but generic enough to read in 1 second
- Mobile-first legibility, each step card readable at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Three numbered step cards with UI mockups
3. CTA button
4. Social proof row
5. Risk reversal micro-copy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Headline "{HEADLINE}" in 2 lines, centered
- 25-45%: Step 1 card full-width (circle number + UI mockup row + label)
- 45-65%: Step 2 card full-width
- 65-80%: Step 3 card full-width
- 80-90%: CTA pill full-width with accent color fill
- 90-95%: Risk reversal micro-copy

Keep 24px vertical gap between cards. Everything else (palette, typography, mockup style) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita Clube (app de reposição)"` |
| `PRODUCT_CATEGORY` | sim | — | `"SaaS"` (SaaS / app / health-supplement / fintech / edtech) |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"premium"` / `"playful"` |
| `HEADLINE` | sim | — | `"Comece em 5 minutos. Sem cartão."` |
| `PRODUCT_UI_STEP_1` | sim | — | `"sign-up screen with email field and primary button"` |
| `PRODUCT_UI_STEP_2` | sim | — | `"dashboard with subscription frequency picker"` |
| `PRODUCT_UI_STEP_3` | sim | — | `"confirmation screen with checkmark icon"` |
| `STEP_1_LABEL` | sim | — | `"Crie sua conta"` |
| `STEP_2_LABEL` | sim | — | `"Escolha frequência"` |
| `STEP_3_LABEL` | sim | — | `"Pronto"` |
| `SOCIAL_PROOF` | sim | — | `"+8.000 assinantes ativos"` |
| `CTA_TEXT` | sim | `"COMEÇAR GRÁTIS"` | `"TESTAR GRÁTIS"` |
| `RISK_REVERSAL` | não | `"Sem cartão de crédito"` | `"Cancele quando quiser"` |
| `BG_COLOR` | não | `"#F8F9FA"` | `"#1A1A2E"` (dark mode) |
| `ACCENT_COLOR` | não | `"#E94560"` | `"#10B981"` (verde) |
| `TONE` | sim | `"confident"` | `"confident"` / `"friendly"` / `"technical"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (fricção zero):**
```
3 passos. 5 minutos. Sua creatina chegando todo mês sem você precisar lembrar.

1) Crie a conta
2) Escolha a frequência
3) Pronto — chega na sua casa

Cancele a hora que quiser. Sem cartão pra testar o primeiro mês.
```

**Primary Text — Variação B (promessa simples):**
```
A gente sabe que você esquece de recomprar a creatina.

Por isso o Douravita Clube existe: você ativa uma vez, escolhe de quantos em quantos dias quer receber, e acabou.

Sem fidelidade. Sem taxa. Cancela no app.
```

**Primary Text — Variação C (prova social):**
```
+8.000 pessoas já ativaram o Clube e nunca mais ficaram sem creatina.

Em 3 passos no app: conta, frequência, pronto.

Link abaixo. 5 minutos e tá feito.
```

**Título do anúncio (headline):**
- A: `3 passos. 5 minutos.`
- B: `Creatina chega todo mês`
- C: `Sem cartão pra testar`

## Variações A/B do Formato

1. **V1 — Dark Mode B2B:** fundo #1A1A2E, cards brancos, números em #10B981 verde. Percepção "enterprise-ready". Use quando `PRODUCT_CATEGORY: SaaS` e audiência = fundadores/devs.
2. **V2 — Isométrico:** trocar mockups flat por renders isométricos 3/4 view com leve depth. Mais visualmente rico, menor CTR mas maior time-on-ad. Útil para produtos complexos que precisam "parecer real".
3. **V3 — Single Hero Step:** reduzir de 3 steps para 1 step gigante ("É só colar o link") — test contra o 3-step quando o produto realmente é um-clique. CTR tende a ser maior, CPL pior.

## Compliance (BR)

- **CDC Art. 37:** promessas "5 minutos" ou "sem cartão" precisam ser verdadeiras — auditar o funil antes de subir o ad.
- **Meta Ads:** screenshots de UI devem ser reconhecíveis como mockup; se parecer UI de outra plataforma (ex: Stripe real) pode bater em "uso de marca alheia".
- **Saúde (Douravita):** se o produto for assinatura de suplemento, headlines não podem prometer efeito ("mais energia em 5 min") — só velocidade de setup/entrega.

## Export Specs

- Formato: PNG (preferido para UI com texto vetorial) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F171-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicionar em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA (sai torto em 50% dos casos)
- QR code
- Logos reais de clientes em social-proof strip (risco de violar marca)
- Termos legais ("*condições no site")
- URL / short link
- Badges de compliance (LGPD, ANVISA)

## Erros Comuns

1. **UI genérica sem alma:** mockups padrão template perdem credibilidade. Fazer os screenshots parecerem do produto real, mesmo que estilizados.
2. **Steps demais (4+):** a promessa é simplicidade. Passar de 3 destrói a leitura e o efeito.
3. **CTA difuso ("Conheça"):** formato é de ativação — CTA precisa virar comando ("Começar Grátis", "Ativar Conta").
