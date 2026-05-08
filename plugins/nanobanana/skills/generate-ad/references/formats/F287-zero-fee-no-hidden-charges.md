---
id: F287
template_version: 2.0
name: Zero Fee / No Hidden Charges
category: Finance
subcategory: Fintech — Transparência & Tarifas
industry: finance
ad_type: static
angles:
- transparencia
- anti-bankao
- economia
- confianca
funnel_stages:
- tofu
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- cold
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- migracao-concorrente
- brand-awareness
- retargeting
avoid_for:
- luxo-premium
- b2b-enterprise
event_tags:
- migracao-conta
- black-friday
- fim-de-ano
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
  - id: taboola_feed_thumbnail
    name: Taboola Feed
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 — lista de tarifas zeradas não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — checklist ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — perde legibilidade da lista
template_color_defaults:
  BG_PRIMARY: '#E8F5ED'
  TEXT_PRIMARY: '#1A1A1A'
  ACCENT: '#00C27A'
  BORDER: '#E5E7EB'
  TEXT_MUTED: '#6B7280'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL} — credit card, phone
  showing bank app, or wallet — tilted 8 degrees, soft key light at 45 degrees from
  top-left, clean specular highlights, drop shadow beneath at 45 degrees with 25px
  blur and 20% opacity
---

# Zero Fee / No Hidden Charges

Anúncio estático estruturado como checklist de tarifas zeradas — cada taxa com R$ 0,00 em verde ao lado, tom de "transparência radical vs banco tradicional". Usar para captação de conta nova em migração do banco tradicional ou para comunicar diferencial de custo em retargeting de abandono.

## Psicologia

- **Alívio de dor:** ver R$ 0,00 onde o usuário paga R$ 30+ no banco atual gera sensação imediata de alívio — conversão por subtração de fricção.
- **Transparência como prova:** listar explicitamente cada taxa "zerada" sinaliza "não temos letras miúdas" — quebra a objeção de "fintech esconde taxa".

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde-confiança (#E8F5ED) claro, OU roxo fintech (#6B3FA0) para contraste institucional
- Checkmarks / R$ 0,00: verde-lucro (#00C27A)
- Texto principal: grafite (#1A1A1A) sobre claro; branco (#FFFFFF) sobre escuro
- Destaque "R$ 0,00": verde-lucro bold + underline opcional
- CTA: preto sólido (#000000) ou roxo institucional (#6B3FA0)

**Tipografia:**
- Headline: sans-serif bold (Inter Bold, Neue Haas Grotesk Display) — 36-46pt
- Itens da lista: Inter SemiBold — 22-28pt
- "R$ 0,00": Inter ExtraBold, cor verde — 28-36pt (maior que o nome da tarifa)
- CTA: Inter Bold caixa alta

**Iluminação:** se houver cartão/produto, soft key light 45°, sem hard shadow. Cartão inclinado 8° para dinamismo moderado.

**Sombra:** lista com sombra mínima em cada linha (soft, 5-10% opacidade). Cartão com drop shadow 45° blur 25px 20% opacidade.

**Fundo:** sólido com 2% noise. Opcional: ícones de ✓ em opacity baixíssima (3%) como padrão repetido no background.

**Saturação:** média — verde do R$ 0,00 saturado, resto dessaturado para não competir.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top-left: headline em 2 linhas (ex: "Conta 100% gratuita.")
2. Centro-esquerda (60% largura): checklist de 5-6 linhas com ✓ verde, nome da tarifa + "R$ 0,00" à direita
3. Direita (35% largura): cartão ou mockup de app em destaque, inclinado 8°
4. Bottom-left: CTA pílula
5. Bottom-right: micro-disclaimer "*confira tabela completa"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: headline centralizada, 2 linhas
- 15-35%: cartão/mockup centralizado, inclinado
- 35-80%: checklist vertical de 5-6 itens, cada linha com ✓ + nome + R$ 0,00
- 80-90%: CTA pílula full-width
- 90-100%: micro-disclaimer

**16:9 (wide — yt_masthead, taboola):** SUPORTADO. Layout em 2 colunas: esquerda = headline + checklist condensado 4 itens; direita = cartão grande + CTA.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a transparency-focused Zero Fee fintech ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: soft trust-{BG_PRIMARY} solid color with 2% film grain texture, optional very low opacity (3%) tiled checkmark pattern, no banding
- Top-left: headline "{HEADLINE}" in Inter Bold uppercase or title case, graphite {TEXT_PRIMARY}, 2 lines, large
- Center-left (60% width): vertical checklist of 5 to 6 items. Each row contains:
  - Green checkmark icon {ACCENT} on the far left
  - Fee name "{FEE_LABEL_N}" in Inter SemiBold, graphite, mid-weight
  - Large green "R$ 0,00" {ACCENT} in Inter ExtraBold on the far right of each row — 20% larger than the fee name
 - Thin horizontal divider between rows in {BORDER}
- Right 35% of frame: {HERO_SCENE}
- Bottom-left: black rounded pill CTA button with white bold text "{CTA_TEXT}"
- Bottom-right: tiny disclaimer "{DISCLAIMER_LINE}" in small {TEXT_MUTED}

STYLE:
- Clean transparent fintech aesthetic — Nubank, C6, Inter, Wise visual language
- Green R$ 0,00 is the visual anchor of every row — must pop even at thumbnail
- Only the product has photographic lighting — checklist and CTA are flat
- All text uses solid flat colors, correct spelling mandatory
- Numbers render precisely, currency formatting correct "R$ 0,00"
- Scannable at Instagram thumbnail size — each row distinguishable
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Top 3 rows of the checklist (highest-pain fees)
3. CTA button
4. Product card
5. Remaining checklist rows
6. Disclaimer (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (12-22%): Headline "{HEADLINE}" centered, bold, graphite
- Upper-middle (22-40%): Product card centered with same lighting specs
- Middle (40-82%): Vertical checklist of 5-6 items, one per row, ✓ + fee name + R$ 0,00, visible and spaced
- Lower (82-92%): Full-width black rounded pill CTA with white bold text
- Bottom (92-98%): Disclaimer line

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola)

```
Replace COMPOSITION with wide horizontal layout:
- Left 55%: headline (top), condensed checklist of 4 items (mid), CTA button (bottom)
- Right 40%: product card tilted at 8 degrees, large, with same lighting, disclaimer below
- Background: same trust-green widened

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Conta Nubank"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"purple credit card tilted 8 degrees, modern fintech style, matte finish"` |
| `PRODUCT_STYLE` | sim | `"fintech-clean"` | `"fintech-clean"` / `"institucional"` / `"playful"` |
| `PRODUCT_CATEGORY` | sim | `"conta-digital"` | `"conta-digital"` / `"cartao-credito"` / `"carteira-cripto"` |
| `HEADLINE` | sim | — | `"Conta gratuita.\nSem pegadinha."` |
| `FEE_LABEL_1` | sim | — | `"Anuidade do cartão"` |
| `FEE_LABEL_2` | sim | — | `"Saque em caixa 24h"` |
| `FEE_LABEL_3` | sim | — | `"Transferência TED"` |
| `FEE_LABEL_4` | sim | — | `"PIX ilimitado"` |
| `FEE_LABEL_5` | sim | — | `"Manutenção mensal"` |
| `FEE_LABEL_6` | não | — | `"Cartão virtual adicional"` |
| `TONE` | sim | `"transparente-direto"` | `"transparente-direto"` / `"playful"` / `"institucional"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"Abrir Conta"` | `"Começar"` / `"Quero Migrar"` |
| `DISCLAIMER_LINE` | sim | `"*Tabela completa em nubank.com.br/tarifas"` | `"*Sujeito a aprovação cadastral"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#6B3FA0"` (fundo roxo) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (anti-bankão):**
```
Anuidade: R$ 0
TED: R$ 0
Manutenção mensal: R$ 0
Saque 24h: R$ 0

Banco tradicional te cobra em média R$ 684/ano em tarifas que nem você sabe que está pagando.

Aqui é zero. Confira a tabela completa.
```

**Primary Text — Variação B (transparência):**
```
A gente listou TODAS as tarifas. Zero pegadinha.

Não tem asterisco gigante, não tem "primeiros 3 meses grátis". É zero sempre.

Abra a conta em 5 minutos pelo celular.
```

**Primary Text — Variação C (direta):**
```
Zero tarifa. Zero letra miúda.

Migre sua conta principal em 5 minutos.
```

**Título do anúncio (headline):**
- A: `Conta sem tarifa — sem pegadinha`
- B: `R$ 684 por ano que você deixa de pagar`
- C: `Zero tarifa. Para sempre.`

## Variações A/B do Formato

1. **V1 — Split comparativo (Banco tradicional vs Nós):** divida o frame em 2 colunas — esquerda lista tarifas do banco tradicional em vermelho com valores reais; direita mesma lista com R$ 0,00 em verde. Prova visceral de economia anual.
2. **V2 — Número de economia anual:** substitua a lista por 1 número gigante ("R$ 684 por ano") com lista pequena embaixo. Melhor como retargeting quando usuário já viu a lista antes.
3. **V3 — Fundo roxo institucional:** substitua verde claro por roxo fintech (#6B3FA0), texto branco, R$ 0,00 em verde neon. Percebido como mais premium/institucional.

## Compliance (BR)

- **BACEN — Resolução 4.806/2020:** tarifas anunciadas como "gratuitas" devem ser gratuitas de verdade e permanecer conforme contrato. Se gratuidade for temporária, declarar prazo ("grátis por 12 meses") — omissão é propaganda enganosa.
- **CDC Art. 37 + Art. 31:** deve haver tabela completa acessível (link/QR). Ocultar tarifa existente = prática abusiva.
- **Meta Ads — política financeira:** claims de "zero taxa" exigem landing page que confirma a mesma política visível. Inconsistência = reprovação.
- **LGPD:** se ad solicita cadastro, landing precisa ter política de privacidade visível.

## Export Specs

- Formato: PNG (preferido para nitidez dos números e checks) ou JPG 92%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F287-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da instituição no rodapé
- QR code para tabela de tarifas completa
- Seta do CTA
- Selo BACEN / autorização de funcionamento
- Termos legais longos
- URL / short link
- Micro-asterisco apontando para tabela completa (se houver qualquer ressalva)

## Erros Comuns

1. **"R$ 0,00" pequeno:** se o valor zerado não é visualmente dominante em cada linha, a mensagem não ancora. O número deve ser MAIOR que o nome da tarifa, não menor.
2. **Listar só benefício, não tarifa:** escrever "PIX grátis" em vez de "PIX — R$ 0,00" é menos eficaz. O número explícito é o ponto — compara com a dor do banco atual.
3. **Pegadinha escondida no asterisco:** se a conta tem tarifa "após o 1º ano" ou "acima de X transações", declarar explicitamente. Ad reprovado + backlash = cancelamento em massa.
