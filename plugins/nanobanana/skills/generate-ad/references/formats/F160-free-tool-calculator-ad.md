---
id: F160
template_version: 2.0
name: Free Tool / Calculator Ad
category: B2B, SaaS & Lead Gen
subcategory: Lead Magnets & Tools
industry: multi
ad_type: static
angles: [lead-magnet, utilidade, curiosidade, self-service]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [lead-gen, list-building, email-capture, pixel-warming]
avoid_for: [venda-direta, flash-sale, bofu-puro]
event_tags: []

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
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Native",      aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_midarticle,  name: "Taboola Midarticle",     aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: gdn_leaderboard,     reason: "728x90 — mockup de UI da calculadora ilegível" }
    - { id: gdn_mobile_banner,   reason: "320x50 — sem espaço para mostrar screen" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem" }
    - { id: fb_right_column,     reason: "Low-res desktop — inputs da calculadora não legíveis" }
---

# Free Tool / Calculator Ad

Anúncio estático com mockup de ferramenta gratuita (calculadora, quiz, auditoria automática) oferecendo utilidade imediata em troca de e-mail. Usar quando o objetivo é lead-gen TOFU/MOFU e a audiência precisa de um primeiro contato de baixa fricção.

## Psicologia

- **Reciprocidade:** entregar utilidade real antes de pedir algo cria obrigação social de retribuir (abrir e-mail, considerar compra).
- **Curiosidade específica:** "descubra seu IMC metabólico" promete um número sobre o usuário — cérebro não resiste a saber o próprio número.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente suave verde-menta #10B981 → azul-ciano #06B6D4, ou roxo #7C3AED → rosa #EC4899
- Mockup da ferramenta: tela branca #FFFFFF com shadow elevada
- Texto primário: #0F172A dentro do mockup
- Inputs/campos: cinza claro #F3F4F6 com borda #E5E7EB
- Resultado destaque: verde #10B981 ou amarelo #FBBF24
- CTA principal: preto #000000 ou azul-neon #1D4ED8

**Tipografia:**
- Headline hook: Montserrat Black 44-52pt
- Copy suporte: Inter Regular 20pt
- Texto do mockup: Inter Regular 16-18pt
- Botão da calculadora (dentro do mockup): Inter SemiBold
- CTA principal: Montserrat Bold caixa alta

**Iluminação do mockup:** mockup tipo isométrico ou frontal com drop shadow suave (0px 20px 40px rgba(0,0,0,0.15)) — dá sensação de UI elevada sobre o background. Sem sombra realista de objeto físico.

**Fundo:** gradiente colorido vibrante com formas geométricas abstratas (círculos, blobs) em opacidade 15%. 3% noise.

**Saturação:** alta nas cores de fundo (é TOFU — precisa parar o scroll); UI do mockup permanece clean.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Headline top em 1-2 linhas: "Descubra em 30s: quanto de creatina você realmente precisa?"
2. Subheadline explicando o benefício em 1 linha
3. Mockup da ferramenta centralizado ocupando 50% vertical: tela branca com 2-3 inputs (idade, peso, objetivo), botão "Calcular" e preview do resultado em destaque
4. Seta visual ou linha conectando o mockup à CTA
5. CTA bottom em pill/retângulo arredondado: "Fazer agora" ou "Calcular grátis"
6. Selo de garantia: "100% grátis • Sem cadastro"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-20%: Headline hook curto em 2 linhas
- 20-65%: Mockup da ferramenta em tamanho dominante, rotacionado 5° para dinamismo
- 65-80%: Resultado preview destacado em caixa colorida
- 80-90%: CTA pill bem grande
- 90-95%: Linha de garantia

**16:9 (suportado — taboola, yt_masthead):**
- Split 50/50: esquerda = headline + subheadline + CTA + garantia empilhados; direita = mockup da ferramenta com shadow isométrica.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-energy Free Tool Calculator Ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: smooth gradient from {BG_COLOR_1} to {BG_COLOR_2}, with abstract geometric shapes (circles and blobs) in white at 15% opacity, 3% noise texture
- Top-center (5-25% vertical): headline "{HEADLINE}" in Montserrat Black uppercase, bright white #FFFFFF with no shadow, max 2 lines, centered
- Just below headline: subheadline "{SUBHEADLINE}" in Inter Regular 22pt white at 90% opacity, single line
- Center (25-75% vertical): floating realistic UI mockup of web/mobile calculator, white card #FFFFFF with 16px rounded corners, elevated with soft drop shadow 0px 30px 50px rgba(0,0,0,0.25), rotated 3 degrees for dynamism
  - Mockup content: app header "{TOOL_NAME}" in dark navy Inter SemiBold, two input fields with labels "{INPUT_1_LABEL}" and "{INPUT_2_LABEL}" (each with a placeholder value like "65" or "45") in light gray #F3F4F6 boxes, bright solid-color button "{CALC_BUTTON_LABEL}" in {ACCENT_COLOR}, and below the button a result preview card showing large number "{RESULT_PREVIEW}" in {HIGHLIGHT_COLOR} bold
- Bottom (75-90%): large pill-shaped CTA button "{CTA_TEXT}" in solid {CTA_COLOR} with white bold text, centered, width 70% of image
- Bottom strip (90-100%): reassurance text "{GUARANTEE_TEXT}" in Inter Regular 18pt white at 80% opacity

STYLE:
- Modern SaaS/startup aesthetic, bright and optimistic
- Mockup must look like real UI (realistic typography, spacing, contrast), not cartoon
- All non-mockup text flat solid color with correct spelling mandatory
- High-contrast, scroll-stopping in feed
- Readable at Instagram thumbnail size (~200px)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Mockup of calculator
3. Result preview number
4. CTA button
5. Subheadline
6. Guarantee strip

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-25%): Headline larger and centered, max 3 lines
- 25-70%: Mockup enlarged, tilted 5 degrees, result preview more prominent
- 70-85%: CTA pill full-width
- 85-95%: Guarantee line
- Everything else identical to base
```

### Override 16:9 (Taboola/Masthead)

```
Replace COMPOSITION with split layout:
- Left 50%: headline, subheadline, CTA, guarantee line — left-aligned stack
- Right 50%: mockup floating with shadow, isometric 10-degree tilt
- Everything else identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_STYLE` | sim | — | `"modern-startup"` |
| `PRODUCT_CATEGORY` | sim | — | `"lead-magnet-tool"` |
| `TOOL_NAME` | sim | — | `"Calculadora de Creatina 55+"` |
| `HEADLINE` | sim | — | `"Quanto de creatina você realmente precisa?"` |
| `SUBHEADLINE` | sim | — | `"Descubra em 30 segundos — baseado em peso e idade."` |
| `BG_COLOR_1` | sim | `"#10B981"` | `"#10B981"` / `"#7C3AED"` |
| `BG_COLOR_2` | sim | `"#06B6D4"` | `"#06B6D4"` / `"#EC4899"` |
| `ACCENT_COLOR` | sim | `"#1D4ED8"` | `"#1D4ED8"` / `"#0F172A"` |
| `HIGHLIGHT_COLOR` | sim | `"#FBBF24"` | `"#FBBF24"` / `"#10B981"` |
| `CTA_COLOR` | sim | `"#000000"` | `"#000000"` / `"#1D4ED8"` |
| `INPUT_1_LABEL` | sim | — | `"Idade"` |
| `INPUT_2_LABEL` | sim | — | `"Peso (kg)"` |
| `CALC_BUTTON_LABEL` | sim | `"Calcular"` | — |
| `RESULT_PREVIEW` | sim | — | `"5.2g/dia"` |
| `CTA_TEXT` | sim | `"FAZER AGORA"` | `"CALCULAR GRÁTIS"` |
| `GUARANTEE_TEXT` | sim | `"100% grátis • Resultado em 30s"` | — |
| `TONE` | sim | `"helpful-direct"` | — |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | — |
| `ASPECT_RATIO` | sim | `"4:5"` | — |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (curiosidade + utilidade):**
```
A dose certa de creatina muda dos 30 pros 60 anos. Muita gente errando.

Fizemos uma calculadora gratuita que te dá sua dose em 30 segundos — baseado em peso, idade e objetivo.

Sem cadastro. Sem pegadinha.

👉 Link na bio
```

**Primary Text — Variação B (direto/benefício):**
```
Pare de adivinhar a quantidade de creatina.

Responde 2 perguntas (idade + peso) e nossa calculadora mostra sua dose ideal — com base em protocolo validado.

100% grátis.
```

**Primary Text — Variação C (problema + solução):**
```
5g por dia serve pra todo mundo? Não.

Depois dos 55, sua dose muda — e tomar menos que o necessário é o mesmo que não tomar.

Descobre a sua em 30s:
```

**Título do anúncio (headline):**
- A: `Calculadora grátis de creatina`
- B: `Descubra sua dose em 30s`
- C: `Sua dose ideal de creatina`

## Variações A/B do Formato

1. **V1 — Quiz multi-step:** troque a calculadora por mockup de quiz com 3 steps visíveis ("1/3", "2/3", "3/3") — aumenta engagement ao mostrar jornada curta.
2. **V2 — Resultado blurred (curiosidade):** exiba o campo de resultado desfocado com texto "cadastre para ver" — maior captura de e-mail, mas reduz confiança. Usar só em retargeting morno.
3. **V3 — Dark premium:** fundo escuro #0F172A, mockup glass-morphism translúcido, CTA neon. Usar para público premium/early-adopter.

## Compliance (BR)

- **LGPD:** se a ferramenta coleta dados pessoais (idade, peso), precisa de consent banner na landing e política de privacidade linkada.
- **Meta Ads:** ferramentas que prometem resultado clínico ("descubra se você tem diabetes") são bloqueadas; manter escopo em utilidade/educação (dose recomendada, gasto calórico).
- **Produto saúde (Douravita):** dose sugerida deve vir com disclaimer "consulte profissional de saúde antes de usar" na landing page, não na imagem.

## Export Specs

- Formato: PNG (preferido para UI crisp) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F160-{ferramenta-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva após gerar:
- Logo da marca no header do mockup (o modelo inventa logos)
- Screenshot real de UI se disponível (substitui o mockup gerado)
- Setas/flechas apontando para o CTA
- Selos de segurança (SSL, LGPD compliance)
- URL / short link
- Disclaimer pequeno: "consulte profissional de saúde"

## Erros Comuns

1. **Mockup feio/genérico:** UI mal desenhada quebra a percepção de qualidade da ferramenta real. Vale substituir o mockup gerado por screenshot real da landing.
2. **Resultado preview vago:** "descubra seu score" converte menos que "5.2g/dia". O número específico dispara curiosidade de "será que é o meu?".
3. **CTA passivo:** "Saiba mais" mata o formato — ele vive de ação imediata. Usar "Calcular Agora", "Fazer o Teste", "Descobrir Minha Dose".
