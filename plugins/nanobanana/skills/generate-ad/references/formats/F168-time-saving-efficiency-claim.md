---
id: F168
template_version: 2.0
name: Time-Saving / Efficiency Claim
category: B2B, SaaS & Lead Gen
subcategory: Productivity & Workflow
industry: tech
ad_type: static
angles: [economia-tempo, produtividade, eficiencia, roi-claim]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [lead-gen, free-trial, demo-book, saas-conversion]
avoid_for: [premium-luxo, b2c-emocional, impulse-buy]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumbnail", aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
    - { id: gdn_medium_rectangle, name: "GDN Medium Rectangle",  aspect: "1.2:1", pixels: "300x250" }
    - { id: gdn_large_rectangle, name: "GDN Large Rectangle",    aspect: "1.2:1", pixels: "336x280" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
  unsupported:
    - { id: gdn_mobile_banner,   reason: "320x50 — numero hero perde impacto em faixa estreita" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem mobile banner" }
    - { id: gdn_leaderboard,     reason: "728x90 — claim numerico quebra em layout muito horizontal" }
    - { id: fb_right_column,     reason: "Low-res, claim numerico fica ilegivel" }
---

# Time-Saving / Efficiency Claim

Anúncio estático que transforma a promessa de economia de tempo em elemento visual dominante — um número grande ("Economize 12h/semana") ancora a atenção, suportado por micro-prova e CTA de trial. Usar para SaaS B2B, ferramentas de produtividade e serviços que vendem automação contra trabalho manual.

## Psicologia

- **Aversão à perda (tempo):** número concreto de horas é processado como dinheiro perdido — ativa FOMO cognitivo mais forte que ganho genérico.
- **Ancoragem numérica:** um algarismo grande + unidade curta (h/semana) vira âncora mental; decisão de clicar é quase pré-consciente.

## Visual DNA

**Paleta (uso exato):**
- Fundo primário: azul-escuro profundo (#0F172A) ou branco limpo (#FFFFFF) — split em 60/40
- Número hero: azul elétrico (#3B82F6) sobre branco, ou amarelo-acid (#EAB308) sobre escuro
- Texto de suporte: cinza-slate (#475569) em fundo claro, branco (#F8FAFC) em fundo escuro
- Acento/CTA: laranja tech (#F97316) ou verde-menta (#10B981)

**Tipografia:**
- Número hero: sans-serif geométrico ultra-bold (Inter Black, Manrope 900, Space Grotesk Bold) — 35% da altura do frame
- Unidade/sufixo (h/semana): mesma família, peso Regular, 25% do tamanho do número
- Headline: Inter SemiBold caixa alta tracking +2
- Microcopy: IBM Plex Sans Regular

**Iluminação:** composição flat-vector predominante. Se houver mockup de device (laptop/dashboard), key light a 30° de cima-direita, soft. Drop shadow sob device: ângulo 90°, blur 40px, preto 15%.

**Fundo:** solid color + grid sutil de pontos (1px, 4% opacidade, spacing 24px) — efeito blueprint tech, sem poluir.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Headline top (15-20%): "Economize até" + pontuação clara
2. Centro-esquerda (55% da largura, 50% da altura): número hero gigante "12h" com unidade "por semana" em linha abaixo
3. Direita: mockup do produto (dashboard, app screen) levemente rotacionado 8° no eixo Y
4. Lower band: 3 ícones + linha curta cada (bullets de prova: "setup 5min", "sem cartão", "cancela quando quiser")
5. CTA retangular inferior com cor de acento

**9:16 (vertical — ig_stories, fb_stories):**
- Safe zones: top 250px, bottom 250px
- Top 15%: Headline
- 15-50%: Número hero gigante centralizado (ocupa 40% da altura)
- 50-75%: Mockup do produto centralizado + caption curta
- 75-85%: Bullets de prova (stack vertical, 3 linhas)
- 85-95%: CTA full-width

**16:9 (taboola_feed_thumbnail, yt_masthead, gdn landscape):** SUPORTADO com layout invertido — mockup à direita (50% largura), lado esquerdo com headline + número hero + CTA. Bullets reduzidos a 1 linha só.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-impact Time-Saving Efficiency Claim ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: solid dark navy #0F172A with subtle blueprint dot grid pattern at 4% opacity, clean tech aesthetic
- Top 15 percent: short headline "{HEADLINE}" in white bold uppercase Inter SemiBold style with +2 letter tracking
- Center-left (55 percent of width): massive hero number "{HOURS_SAVED}h" in electric blue #3B82F6 ultra-bold geometric sans-serif (Inter Black style), occupying 35 percent of frame height, below the number in 25 percent size white text "{TIME_UNIT}"
- Right side (40 percent of width): clean photorealistic mockup of {PRODUCT_MOCKUP_VISUAL} rotated 8 degrees on Y-axis, soft drop shadow beneath (angle 90, blur 40px, 15 percent opacity)
- Lower band (15 percent height): three horizontal proof bullets each with a minimalist line icon plus short text "{PROOF_1}", "{PROOF_2}", "{PROOF_3}" in white Inter Regular
- Bottom center: solid rectangular CTA button in orange #F97316 with white bold text "{CTA_TEXT}", no icon inside button

STYLE:
- Modern B2B SaaS aesthetic, flat-vector UI elements, minimal ornament
- The hero number must dominate — scroll-stopping at thumbnail
- All typography solid flat color, correct spelling mandatory
- Output text in {LANGUAGE}
- Only the product mockup carries photographic lighting, everything else is flat
- High contrast, mobile-first legibility

LAYER PRIORITY (if model must crop, keep in this order):
1. Hero number with unit
2. Headline
3. Product mockup
4. CTA
5. Proof bullets (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-20 percent): Headline "{HEADLINE}" centered, white bold uppercase
- Middle-upper (25-55 percent): Hero number "{HOURS_SAVED}h" centered, electric blue #3B82F6, ultra-bold, 40 percent of frame height
- Middle (55-75 percent): Product mockup centered, same lighting specs, caption line below
- Lower (75-85 percent): Three proof bullets stacked vertically, icon + text per line
- Bottom (85-95 percent): Full-width CTA button orange #F97316

Everything else (palette, typography, style) identical to base.
```

### Override 16:9 (Taboola / YT Masthead)

```
Replace COMPOSITION with wide horizontal layout:
- Left 50 percent: Headline top, hero number center, CTA bottom
- Right 50 percent: Product mockup fills the space
- One proof line only below CTA
- Same palette, typography, style as base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"FlowDesk CRM"` |
| `PRODUCT_MOCKUP_VISUAL` | sim | — | `"SaaS dashboard screenshot with kanban board, clean UI, dark mode"` |
| `PRODUCT_CATEGORY` | sim | — | `"saas-productivity"` |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"corporate"` / `"playful-tech"` |
| `HOURS_SAVED` | sim | — | `"12"` |
| `TIME_UNIT` | sim | `"por semana"` | `"por semana"` / `"por dia"` / `"por mês"` |
| `HEADLINE` | sim | — | `"SUA EQUIPE PODE ECONOMIZAR"` |
| `PROOF_1` | sim | — | `"Setup em 5 minutos"` |
| `PROOF_2` | sim | — | `"Sem cartão de crédito"` |
| `PROOF_3` | sim | — | `"Cancele quando quiser"` |
| `CTA_TEXT` | sim | `"TESTAR GRÁTIS"` | `"AGENDAR DEMO"` / `"COMEÇAR AGORA"` |
| `TONE` | sim | `"direct"` | `"direct"` / `"corporate"` / `"friendly-tech"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `ACCENT_COLOR_OVERRIDE` | não | — | `"#10B981"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (aversão à perda):**
```
4 horas por semana indo embora sem você perceber.

É o tempo que gestores perdem só tentando lembrar qual task vem depois.

Rotina Douravita Pro organiza por você, sem mensalidade.
```

**Primary Text — Variação B (prova + benefício):**
```
Mais de 8.000 pessoas já recuperaram, em média, 4h semanais.

Não é mágica. É um app que lembra por você, sem anúncio, sem plano pago.

Começa em 2 minutos.
```

**Primary Text — Variação C (direto):**
```
Se você esquece de tomar o suplemento 2x por semana, esse app é pra você.

Baixou, configurou, nunca mais esqueceu. De graça.
```

**Título do anúncio (headline):**
- A: `Economize 4h por semana`
- B: `Rotina automática, sem mensalidade`
- C: `4h/semana de volta pra você`

## Variações A/B do Formato

1. **V1 — Fundo claro corporativo:** inverta paleta, branco dominante + número hero em azul-marinho (#1E3A8A). Use quando audiência é C-level ou comprador B2B sênior.
2. **V2 — Contador animado (static frame):** número aparece com efeito "stopwatch" — pequenos ticks ao redor, unidade "h" com ícone de relógio. Aumenta tempo de dwell em Stories.
3. **V3 — Split vs. concorrente:** lado esquerdo "Com planilhas: 20h" riscado, lado direito "Com {PRODUCT}: 8h" em destaque. Comparação explícita, melhor para audiência já educada.

## Compliance (BR)

- **CDC:** claim numérico precisa ter base ("estudo interno com N usuários", "média dos clientes Q4/2025") disponível em landing page. Alegação sem lastro é propaganda enganosa.
- **Meta Ads:** claims de economia precisam ser plausíveis — >50h/semana pode ser sinalizado. Manter número verossímil.
- **Produtos saúde Douravita:** se adaptar para app de rotina de suplemento, não prometer "resultado" (ganho muscular, emagrecimento) nesse formato — foco é organização/aderência, não efeito.

## Export Specs

- Formato: PNG (preferido para texto nítido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F168-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione em Figma/Canva:
- Ícones finais de bullets (ícones limpos de biblioteca como Lucide/Phosphor)
- Seta/ícone do CTA
- Logo da marca em rodapé
- URL / short link
- Selos de certificação SaaS (SOC 2, LGPD)
- Legal fine print

## Erros Comuns

1. **Número hero pequeno:** se não ocupa ≥30% da altura, perde o efeito âncora — parece mais uma estatística qualquer.
2. **Claim genérico sem unidade:** "Economize tempo" sem número = formato errado. Sem algarismo concreto, usar F182 (Feature Highlight).
3. **Bullets concorrendo com hero:** 4+ bullets e o olho se perde. Manter exatamente 3, cada um com 3-4 palavras.
