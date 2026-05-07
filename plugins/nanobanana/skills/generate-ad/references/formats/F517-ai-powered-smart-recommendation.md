---
id: F517
template_version: 2.0
name: AI-Powered / Smart Recommendation
category: Lead Generation & Interactive
subcategory: AI-Personalized Recommendation
industry: multi
ad_type: static
angles:
- personalizacao-magica
- novidade-ia
- reducao-de-escolha
- autoridade-tech
- auto-diagnostico
funnel_stages:
- tofu
- mofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen-qualificado
- ecom-personalizado
- saas-ai
- high-spl-categories
- cold-to-warm
avoid_for:
- audiencia-tech-averse-idosa
- produto-muito-simples
- commodity
event_tags:
- ai-launch
- product-launch
- tech-campaign
- personalization-week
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
    reason: Native — UI de chat/IA parece clickbait editorial
  - id: taboola_midarticle
    reason: Native — formato fora do contexto
  - id: yt_masthead
    reason: Formato 16:9 incompatível com chat vertical
  - id: gdn_leaderboard
    reason: 728x90 — chat + recommendations não cabe
  - id: gdn_mobile_banner
    reason: 320x50 inviável
  - id: fb_right_column
    reason: Low-res desktop compromete leitura da UI
template_color_defaults:
  BG_PRIMARY: '#1E1B4B'
  BG_SECONDARY: '#312E81'
  BADGE_TEXT: '#FFFFFF'
  ACCENT: '#8B5CF6'
  ACCENT_2: '#3B82F6'
  ACCENT_3: '#A78BFA'
  BORDER: '#FFFFFF'
  CTA_BG: '#8B5CF6'
  CTA_TEXT: '#3B82F6'
---

# AI-Powered / Smart Recommendation

Anúncio estático que simula interface de IA com recomendação personalizada — balão de chat/resposta da IA com gradient "AI vibe" + 2-3 produtos sugeridos com razão ao lado de cada um + CTA "ver minha recomendação". Usar para lead-gen onde a personalização reduz a ansiedade de escolha.

## Psicologia

- **Mágica percebida da IA:** interface com badge "IA" e resposta articulada ativa o frame "isso pensou por mim" — reduz paralisia de escolha e transfere autoridade ao sistema.
- **Redução de carga cognitiva:** "a IA escolheu os 3 melhores para VOCÊ" elimina o trabalho de comparar 15 opções — baixíssima fricção.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradient escuro tech (azul-violeta) #1E1B4B → #312E81 ou light clean #F8FAFC
- Balão de IA: gradient sutil violeta-azul #8B5CF6 → #3B82F6 com leve glow
- Badge "IA" ou "GPT": preto #000000 com texto branco e estrela/sparkle
- Cards de produto: branco #FFFFFF com borda leve
- Texto da IA: branco (sobre gradient)
- CTA: branco sólido com texto escuro, OU accent violeta
- Sparkles/glow: violeta #A78BFA em halo 6px

**Tipografia:**
- Texto da IA: sans-serif moderna (Inter Medium, Geist Medium), caixa baixa conversacional
- Nome de produtos: Inter SemiBold
- "Por que recomendamos": Inter Regular italic
- CTA: Inter Bold caixa alta
- Badge "IA": Inter Bold

**Iluminação:** UI flat; sparkles/glow violeta em torno do balão de IA. Produtos em foto limpa com soft shadow.

**Fundo:** gradient escuro com textura estelar ou pontos 3% opacidade (sensação "cosmic-tech"). Alternativa clean: white + acento violeta.

**Saturação:** gradient vibrante violeta-azul é o único foco de saturação; o resto é neutro.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10%: badge "IA" + sparkles + logo
2. Balão de IA no centro-top (ocupa 35% do frame): texto conversacional com recomendação articulada ("Baseado no seu perfil, minhas 3 sugestões são...")
3. 3 cards de produto abaixo em grid horizontal (ou 2 cards principais + 1 extra)
4. Cada card: foto do produto + nome + 1 linha "por que recomendamos"
5. CTA "VER MINHA RECOMENDAÇÃO" na base
6. Micro-copy rodapé: "*recomendação gerada em 5s"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 8-15%: badge "IA" com sparkle + logo
- 15-45%: balão de IA ocupando 30% (texto conversacional)
- 45-85%: 3 cards de produto empilhados full-width com foto + nome + razão
- 85-92%: CTA full-width violeta
- 92-100%: micro-copy

**16:9:** NÃO SUPORTADO. Estética chat-AI é vertical-intensive. Para 16:9, redirecionar a F518 (Interactive Map / Store Locator) ou formato editorial horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a futuristic AI-powered recommendation interface static ad in {ASPECT_RATIO} aspect ratio for "{AI_TOOL_NAME}".

COMPOSITION (horizontal layout):
- Background: deep gradient from {BG_PRIMARY} at top to {BG_SECONDARY} at bottom, with very subtle 3% opacity star-point or particle pattern (cosmic-tech feel)
- Top (5-12%): small black rounded "AI" badge with {BADGE_TEXT} bold text and a small white sparkle icon, plus brand logo beside it
- Upper-middle (15-45%): chat bubble in gradient violet to blue ({ACCENT} to {ACCENT_2}) with soft outer glow (6px blur, {ACCENT_3} at 40% opacity), containing conversational text "{AI_RESPONSE_TEXT}" in white medium sans-serif (Inter Medium style), mixed case lowercase-friendly
- Middle-lower (45-78%): row of 3 product recommendation cards in {BORDER} with thin light gray border, 12px rounded corners, each containing:
  - Top: product thumbnail photo
  - Middle: product name "{PRODUCT_NAME_1}" / "{PRODUCT_NAME_2}" / "{PRODUCT_NAME_3}" in dark gray bold
  - Bottom: italic reason "{REASON_1}" / "{REASON_2}" / "{REASON_3}" in light gray regular, 1 line
- Bottom (82-92%): rectangular CTA button solid violet-blue gradient ({CTA_BG} to {CTA_TEXT}) with white bold uppercase text "{CTA_TEXT}"
- Bottom-right micro-copy: "{MICROCOPY}" in white regular small text (e.g. "*recomendacao gerada em 5s")

STYLE:
- Modern AI/tech interface aesthetic, cosmic-tech atmosphere
- Chat bubble has subtle glow suggesting generative AI
- Product cards are flat clean white
- All text is solid flat colors with correct spelling mandatory
- Sparkles and glow suggest intelligence without kitsch
- Feels like a ChatGPT / Perplexity recommendation shared as card
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. AI chat bubble with response
2. 3 product cards
3. AI badge with sparkle
4. CTA button
5. Brand logo
6. Micro-copy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (8-15%): AI badge with sparkle + brand logo on right
- Middle-upper (15-45%): AI chat bubble with violet-blue gradient and glow, containing "{AI_RESPONSE_TEXT}"
- Middle (45-85%): 3 stacked full-width product cards with thumbnail + name + italic reason
- Bottom (85-92%): full-width violet-blue gradient CTA button with white bold uppercase text "{CTA_TEXT}"
- Bottom (92-100%): micro-copy "{MICROCOPY}"

Everything else (gradient, glow, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `AI_TOOL_NAME` | sim | — | `"IA Douravita — Recomendacao de Suplementacao"` |
| `AI_RESPONSE_TEXT` | sim | — | `"Baseado no seu perfil (55+, foco em energia e sono), minhas 3 sugestoes sao:"` |
| `PRODUCT_NAME_1` | sim | — | `"Creatina Douravita 300g"` |
| `REASON_1` | sim | — | `"Energia + forca muscular apos os 55"` |
| `PRODUCT_NAME_2` | sim | — | `"Magnesio + Zinco Douravita"` |
| `REASON_2` | sim | — | `"Qualidade do sono e recuperacao"` |
| `PRODUCT_NAME_3` | sim | — | `"Coenzima Q10 Douravita"` |
| `REASON_3` | sim | — | `"Saude cardiovascular 55+"` |
| `CTA_TEXT` | sim | `"VER MINHA RECOMENDACAO"` | `"GERAR MINHA LISTA"` |
| `MICROCOPY` | sim | `"*recomendacao gerada em 5s"` | `"*sugestao, nao substitui medico"` |
| `TONE` | sim | `"friendly-intelligent"` | `"friendly-intelligent"` / `"clinical-ai"` / `"playful"` |
| `PRODUCT_CATEGORY` | sim | `"ai-recommendation"` | `"ai-recommendation"` / `"smart-matchmaker"` |
| `PRODUCT_STYLE` | sim | `"cosmic-tech"` | `"cosmic-tech"` / `"clean-ai"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `PALETTE_VARIANT` | não | `"violet-cosmic"` | `"violet-cosmic"` / `"light-clean"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (magia da IA):**
```
Nossa IA analisa seu perfil (idade, rotina, prioridade) e sugere os 2-3 suplementos que fazem diferença real. Não é a prateleira inteira. São os seus.

3 perguntas. 5 segundos. Zero cadastro pra começar.
Link na bio.
```

**Primary Text — Variação B (redução de escolha):**
```
A gente tem 37 SKUs. Você só precisa de 2.

Nossa IA descobre QUAIS 2. Leva 5 segundos, baseia em 3 marcadores (idade, foco, orçamento). Depois você decide se compra.
```

**Primary Text — Variação C (curiosidade):**
```
Pergunta pra nossa IA: "o que eu tomo com 62 anos, foco em energia?"
Resposta: creatina + magnésio glicinato. E aqui explica por quê.
Testa no link (grátis).
```

**Título do anúncio (headline):**
- A: `IA sugere seus suplementos em 5s`
- B: `Recomendação personalizada grátis`
- C: `2 suplementos certos pra você`

## Variações A/B do Formato

1. **V1 — Light Clean:** troca gradient escuro por fundo branco + balão de IA em lavanda clara. Tom mais "medical/clean", melhor em audiência 55+ conservadora.
2. **V2 — Única recomendação grande:** em vez de 3 cards pequenos, 1 card grande dominante ("minha recomendação #1"). Mais decisivo, funciona em warm audience.
3. **V3 — Com Avatar Animado:** adicionar face/mascot da IA em topo do balão. Mais antropomorfizada, pior em audiência cética, melhor em jovem/casual.

## Compliance (BR)

- **Meta Ads — Claims de IA:** NÃO afirmar "IA médica" ou "IA diagnóstica" sem certificação. Usar "sugestão personalizada" ou "recomendação baseada em perfil".
- **ANVISA + Saúde:** para suplementos, NUNCA a IA pode prometer cura/tratamento. Fine print obrigatório: "*sugestão, não substitui consulta médica".
- **LGPD:** se a IA recebe inputs (idade, sintomas), opt-in claro + dados não armazenados sem consentimento. Declarar modelo (ex: "ChatGPT-based", "proprietary").

## Export Specs

- Formato: PNG (preservar glow + gradient) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F517-{tool-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay (Figma/Canva):
- Seta/ícone dentro do CTA
- Ícone sparkle adicional próximo ao balão da IA
- Logo da marca em miniatura
- Fine print ANVISA ("*sugestão, não substitui consulta médica")
- URL curto
- Selos (LGPD, AI Ethics)

## Erros Comuns

1. **Resposta da IA genérica:** "aqui estão minhas sugestões" sem articular raciocínio quebra a magia. O balão precisa ter o racional visível (idade + objetivo → produto).
2. **3+ produtos sugeridos:** perde o efeito de "escolha reduzida". Máximo 3 — ideal 2. Mais que isso reativa paralisia.
3. **Sem badge "IA":** se a imagem não sinaliza claramente que é IA (badge + sparkles), o ad parece recomendação de vendedor qualquer — perde o diferencial.
