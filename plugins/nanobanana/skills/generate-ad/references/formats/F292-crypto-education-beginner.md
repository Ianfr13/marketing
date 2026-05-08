---
id: F292
template_version: 2.0
name: Crypto Education / Beginner
category: Finance
subcategory: Crypto — Educação & Onboarding
industry: finance
ad_type: static
angles:
- educacao
- simplicidade
- acessibilidade
- demystificacao
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- app-install
- brand-awareness
- captacao-newsletter
avoid_for:
- trader-ativo
- cold-idoso-sem-literacy-digital
- b2b-enterprise
event_tags:
- halving-edu
- launch-curso
- bull-run-onboarding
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
    reason: 728x90 — 3 passos não cabem legíveis
  - id: gdn_mobile_banner
    reason: 320x50 — texto educativo impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — passos ilegíveis
template_color_defaults:
  BG_PRIMARY: '#FAFAF7'
  TEXT_PRIMARY: '#1A1A1A'
  BORDER: '#F7931A'
  TEXT_PRIMARY_2: '#00C27A'
  TEXT_MUTED: '#6B7280'
  CTA_TEXT: '#FFFFFF'
---

# Crypto Education / Beginner

Anúncio estático que desmistifica o primeiro passo em cripto — 3 ícones numerados (1. Baixe o app, 2. Identifique-se, 3. Compre R$ 10 em BTC), estética clara e amigável (oposto da estética dark trader). Usar para captar iniciantes com medo/confusão, trazer gente de "curioso" para "titular de cripto".

## Psicologia

- **Redução de fricção percebida:** transformar "como faço pra comprar" em 3 passos concretos mata a objeção "não entendo isso".
- **Prova de simplicidade:** estética limpa e passo-a-passo sinaliza "não é coisa de nerd, é parecido com abrir conta de banco".

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco quente (#FAFAF7) ou azul-tecnologia suave (#E8F0FE)
- Números dos passos: laranja Bitcoin (#F7931A) em círculos, ou azul institucional (#3B82F6)
- Ícones: estilo outline moderno (2px stroke), cor grafite (#1A1A1A)
- Texto principal: grafite (#1A1A1A)
- Destaque/valor "R$ 10": verde-confirmação (#00C27A)
- CTA: preto sólido (#000000) ou azul institucional

**Tipografia:**
- Headline: sans-serif geométrica bold (Söhne Breit, Inter Bold) — 34-42pt
- Números dos passos (1, 2, 3): Inter Black — 40-54pt
- Texto do passo: Inter SemiBold — 20-26pt
- Micro-copy: Inter Regular — 14-18pt
- CTA: Inter Bold caixa alta

**Iluminação:** ilustração plana, sem 3D dramático. Soft shadows em cards.

**Sombra:** cards dos passos com drop shadow sutil (45°, blur 20px, 10% opacidade). Zero glow neon.

**Fundo:** sólido com 1% noise. Opcional: pattern leve de blocos geométricos (sugerindo blockchain) em opacity 5%.

**Saturação:** baixa-média, com 1-2 acentos de cor (laranja do passo, verde do valor).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top: headline em 2 linhas centralizada
2. Abaixo: 3 cards horizontais em linha (cada um com número grande + ícone + texto):
   - Card 1: "1" grande em círculo laranja + ícone de celular + "Baixe o app"
   - Card 2: "2" + ícone de ID + "Confirme seu CPF"
   - Card 3: "3" + ícone de moeda + "Compre R$ 10 em BTC"
3. Meio-baixo: destaque "A partir de R$ 10" em verde
4. Bottom-center: CTA pílula
5. Rodapé: micro-disclaimer de risco

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: headline centralizada
- 15-75%: 3 cards stacked verticalmente (um em cima do outro), cada um com número + ícone + texto, respirando
- 75-85%: destaque "A partir de R$ 10" em verde
- 85-93%: CTA pílula full-width
- 93-100%: micro-disclaimer

**16:9 (wide — yt_masthead, taboola):** SUPORTADO. Layout horizontal: headline à esquerda + "A partir de R$ 10" + CTA; 3 cards numerados alinhados à direita.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a beginner-friendly Crypto Education ad in {ASPECT_RATIO} aspect ratio for {PLATFORM_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with 1% film grain, optional very low opacity 5% tiled geometric block pattern suggesting blockchain, no banding
- Top area (0-20%): headline "{HEADLINE}" in geometric bold sans-serif (Söhne Breit / Inter Bold), graphite {TEXT_PRIMARY}, 2 lines, centered
- Middle area (20-65%): 3 horizontal cards side by side, each containing:
  - Card 1: large orange circle {BORDER} with white "1" inside, below it a 2px-stroke outline icon of a smartphone, text "{STEP_1_LABEL}" in Inter SemiBold graphite
  - Card 2: same style circle with "2", outline icon of ID card, text "{STEP_2_LABEL}"
  - Card 3: same style circle with "3", outline icon of coin/bitcoin symbol, text "{STEP_3_LABEL}"
  - Each card has subtle drop shadow (45 degrees, 20px blur, 10% opacity) and rounded corners
- Below the 3 cards (65-75%): highlighted text "{VALUE_HIGHLIGHT}" (e.g. "A partir de R$ 10") in Inter Bold, {TEXT_PRIMARY_2}, large and prominent, centered
- Bottom-center (75-90%): rounded pill CTA button in black with white bold text "{CTA_TEXT}"
- Bottom (90-100%): tiny disclaimer "{RISK_DISCLAIMER}" in {TEXT_MUTED} small type, centered

STYLE:
- Clean beginner-friendly fintech-education aesthetic — opposite of dark trading terminal
- Flat illustrated style with outline icons, no 3D neon
- Numbered steps are the hero — must feel sequential and doable
- All text uses solid flat colors, correct spelling mandatory
- Icons are simple, modern, 2px stroke weight
- Scannable at thumbnail — each step card visible
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Three numbered step cards
3. Value highlight "A partir de R$ 10"
4. CTA button
5. Disclaimer (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (12-22%): Headline "{HEADLINE}" centered, bold graphite
- Middle (22-75%): 3 step cards stacked vertically (one above another, full-width), each with number circle + icon + text, generous spacing between
- Lower (75-85%): Value highlight "{VALUE_HIGHLIGHT}" in large green bold, centered
- Lower-bottom (85-93%): Full-width black rounded pill CTA with white text
- Bottom (93-98%): Disclaimer line

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola)

```
Replace COMPOSITION with wide horizontal layout:
- Left 45%: headline (top), value highlight (middle), CTA pill (bottom)
- Right 55%: 3 step cards aligned horizontally with same content
- Background: off-white widened

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PLATFORM_NAME` | sim | — | `"Mercado Bitcoin"` |
| `PRODUCT_STYLE` | sim | `"clean-education"` | `"clean-education"` / `"playful-illustrated"` / `"institucional"` |
| `PRODUCT_CATEGORY` | sim | `"crypto-onboarding"` | `"crypto-onboarding"` / `"curso"` / `"app-exchange"` |
| `HEADLINE` | sim | — | `"Começar em Bitcoin\nem 3 passos."` |
| `STEP_1_LABEL` | sim | — | `"Baixe o app"` |
| `STEP_2_LABEL` | sim | — | `"Confirme seu CPF"` |
| `STEP_3_LABEL` | sim | — | `"Compre R$ 10 em BTC"` |
| `VALUE_HIGHLIGHT` | sim | `"A partir de R$ 10"` | `"A partir de R$ 1"` / `"Grátis pra começar"` |
| `TONE` | sim | `"educacional-amigavel"` | `"educacional-amigavel"` / `"playful"` / `"autoridade-leve"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"Começar Agora"` | `"Baixar App"` / `"Ver Passo-a-Passo"` |
| `RISK_DISCLAIMER` | sim | `"Cripto é ativo de risco. Estude antes de investir."` | `"Volatilidade elevada. Não é recomendação."` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#3B82F6"` (azul no lugar do laranja BTC) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (desmistificação):**
```
Você não precisa entender blockchain pra começar em Bitcoin.

Em 3 passos:
1. Baixe o app (grátis)
2. Confirme seu CPF (2 minutos)
3. Compre R$ 10 em BTC pra experimentar

Parecido com abrir conta de banco. Só que o dinheiro é seu.
```

**Primary Text — Variação B (educacional / acolhedora):**
```
"Bitcoin é complicado" — essa frase já travou milhões de brasileiros.

A verdade: comprar Bitcoin hoje é mais fácil do que baixar um app de delivery.

Testa com R$ 10. Se não gostar, você perdeu R$ 10. Se curtir, aprendeu mais sobre cripto em 5 minutos do que em 5 anos.
```

**Primary Text — Variação C (direta):**
```
3 passos. R$ 10. 5 minutos.

App no link.
```

**Título do anúncio (headline):**
- A: `Começar em Bitcoin em 3 passos`
- B: `Compre BTC a partir de R$ 10`
- C: `Guia rápido pra começar em cripto`

## Variações A/B do Formato

1. **V1 — Passos em timeline vertical:** substitua 3 cards horizontais por timeline vertical com linha conectando os 3 números. Mais "fluxo temporal" — funciona bem em 9:16.
2. **V2 — Fundo azul institucional + branco:** substitua off-white por azul #E8F0FE com cards brancos. Percebido como "banco digital sério que agora tem cripto". Bom para exchange bancária/tradicional.
3. **V3 — Mockup do app em vez de ícones:** substitua ícones outline nos cards por mini-screenshots reais do app (tela de login, tela de KYC, tela de compra). Mais concreto; funciona melhor em retargeting de quem já quase converteu.

## Compliance (BR)

- **CVM Resolução 175/2022 + Lei 14.478/2022:** anúncio educacional também precisa de aviso de risco. "Começar em cripto" é OK, "Bitcoin vai subir" não.
- **Meta Ads — política cripto:** anunciante precisa estar na lista autorizada. Conteúdo educacional raso é aceito; promessa de ganho = reprovação.
- **CDC Art. 37:** "A partir de R$ 10" deve ser verdade. Se o valor mínimo real é R$ 50, ad é enganoso.
- **BACEN + Receita:** exchange registrada precisa operar segundo a IN 1888 (declaração fiscal) — o ad pode não mencionar, mas o landing sim.

## Export Specs

- Formato: PNG (preferido pela nitidez dos ícones outline) ou JPG 90% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F292-{plataforma-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da exchange/plataforma
- Ícones App Store / Google Play
- QR code para download
- Seta do CTA
- Selo CVM / autorização
- Termos legais longos
- URL / short link

## Erros Comuns

1. **Estética dark-trader em ad educacional:** público iniciante foge de fundo preto neon. Manter claro, amigável, nada de "Matrix". O format F291 é para trader, este é para o primo que nunca comprou.
2. **Jargão técnico nos passos:** "assine a transação via wallet descentralizada" afasta. Usar "compre R$ 10", "confirme CPF" — linguagem de conta bancária.
3. **Valor mínimo falso:** prometer R$ 10 se a real plataforma cobra R$ 50 = Procon + Meta reprova. Ancorar no valor real mínimo atualmente suportado.
