---
id: F523
template_version: 2.0
name: Generator / Name-Logo-Idea
category: Lead Generation
subcategory: Interactive Tool
industry: multi
ad_type: static
angles:
- curiosity
- free-tool
- lead-gen
- gamification
funnel_stages:
- tofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- topo-de-funil
- viralidade
- brand-awareness
avoid_for:
- bofu-direto
- premium-luxo
- retargeting-quente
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
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — tool interativa é lead-gen puro, viola editorial
  - id: taboola_midarticle
    reason: Native — CTA forte é reprovado
  - id: yt_masthead
    reason: Formato 16:9 — UI de gerador não escala wide
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para output visual
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — UI perde detalhe
template_color_defaults:
  BG_PRIMARY: '#6366F1'
  BG_SECONDARY: '#3B82F6'
  BG_SECONDARY_2: '#8B5CF6'
  BORDER: '#F1F5F9'
  ACCENT: '#FACC15'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
---

# Generator / Name-Logo-Idea

Anúncio estático que simula uma ferramenta geradora gratuita (gerador de nome, logo, slogan, ideia, plano, receita, rotina). Mostra o "output" visível do gerador + input slot para o prospect testar. Usar para lead-gen top-of-funnel com alto potencial de compartilhamento.

## Psicologia

- **Loop de personalização:** prospect quer ver o próprio output ("qual SEU nome de marca") — clica pra fechar o loop.
- **Demo-por-antecipação:** mostrar exemplo de output faz o cérebro imaginar o próprio resultado (mental rehearsal) — reduz fricção.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente moderno roxo-azul (#6366F1 → #3B82F6)
- Cartão tool: branco com 16px rounded (#FFFFFF)
- Input slot: cinza-claro (#F1F5F9) com border dashed azul (#6366F1) 2px
- Output destacado: amarelo-flash (#FACC15) ou gradient magenta-laranja (#EC4899 → #F97316)
- Texto principal: navy (#0F172A)
- CTA: preto sólido (#000000) ou magenta (#EC4899)

**Tipografia:**
- Headline: Space Grotesk Bold ou Inter Display Bold, 42pt
- Campo input (placeholder): Inter Regular italic 22pt cinza #94A3B8
- Output gerado: Archivo Black ou Grotesque Black 48pt — elemento visual principal
- CTA: Inter Bold caixa alta 24pt

**Iluminação:** UI/tech aesthetic flat. Cartão principal com shadow ângulo 90°, blur 40px, roxo #6366F1 20% opacidade (elevação tech). Output em destaque com glow sutil.

**Fundo:** gradiente vibrante + 6% noise. Formas abstratas (círculos blur 80px) em canto superior-direito como decoração #8B5CF6 opacidade 40%.

**Ícones:** sparkles (✦) outline 2px branco próximo ao output para sinalizar "gerado por IA". Cursor piscante simulado no campo input.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 12%: badge "GERADOR GRATUITO" em pill branco pequeno com ícone sparkle
2. Headline (12-25%): "Qual seria o NOME da sua marca?" em branco bold
3. Cartão-tool (25-80%): branco, layout UI:
   - Linha 1: label "Nicho:" + input slot "[ saúde 55+ ]"
   - Linha 2: label "Tom:" + input slot "[ confiável ]"
   - Linha 3 (destaque): label "Sugestão:" + OUTPUT GIGANTE em highlight amarelo
4. Abaixo do cartão: microcopy "Testa o seu em 10 segundos"
5. Bottom 12%: CTA preto ou magenta full-width

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-22%): badge + headline em 2 linhas
- Middle (22-78%): cartão tool vertical, 3 slots empilhados, output em destaque centro
- Lower (78-88%): microcopy centralizado
- Bottom (88-95%): CTA full-width

**16:9:** NÃO SUPORTADO. Formato vertical UI quebra em wide. Usar F532 para horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Free Generator Tool ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} / {GENERATOR_TYPE}.

COMPOSITION (horizontal layout):
- Background: vibrant gradient from {BG_PRIMARY} to {BG_SECONDARY}, subtle 6% noise texture, one large soft blurred purple circle {BG_SECONDARY_2} at 40% opacity in top-right corner as decoration
- Top (8-18%): small white rounded pill badge with sparkle icon and text "{BADGE_LABEL}" in Inter Bold uppercase 14pt
- Headline (18-30%): "{HEADLINE}" in white Inter Display Bold 42pt, max 2 lines, centered
- Center (32-82%): white UI-style card panel with 20px rounded corners, soft shadow at 40px blur 20% opacity purple tint, containing:
 - Row 1: small navy label "{INPUT_LABEL_1}:" next to {BORDER} pill slot with dashed 2px indigo border showing placeholder "{INPUT_EXAMPLE_1}" in italic gray
  - Row 2: small navy label "{INPUT_LABEL_2}:" next to same-style pill with "{INPUT_EXAMPLE_2}"
 - Row 3 (hero): label "{OUTPUT_LABEL}:" then massive generated output "{OUTPUT_EXAMPLE}" in Archivo Black 48pt inside a {ACCENT} highlight bar, with sparkle icon next to it
- Below card (82-88%): microcopy "{MICROCOPY}" in white Inter Medium 20pt centered
- Bottom (88-98%): solid CTA button, {CTA_BG} with white bold text "{CTA_TEXT}", 16px rounded corners, full-width minus 60px margins

STYLE:
- Modern SaaS / AI-tool aesthetic, vibrant but clean
- All text uses solid flat colors with correct spelling mandatory
- UI card feels like a real interactive tool snapshot
- No photographic product hero — pure UI + typography
- Scroll-stopping: the generated output must read clearly at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Generated output in yellow highlight
2. Headline
3. Input rows
4. CTA
5. Microcopy and badge

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-22%): badge + headline "{HEADLINE}" in 2 lines, white bold
- Middle (22-78%): vertical UI card, 3 rows stacked, output row centered with large yellow highlight bar
- Lower (78-88%): microcopy in white
- Bottom (88-95%): full-width CTA button

Everything else (style, palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita Longevidade"` |
| `GENERATOR_TYPE` | sim | — | `"rotina de suplementação personalizada"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"modern"` | `"modern"` / `"playful"` / `"premium"` |
| `HEADLINE` | sim | — | `"QUAL A ROTINA IDEAL PARA VOCÊ?"` |
| `BADGE_LABEL` | sim | `"GERADOR GRATUITO"` | `"FREE TOOL"` |
| `INPUT_LABEL_1` | sim | — | `"Idade"` |
| `INPUT_EXAMPLE_1` | sim | — | `"58 anos"` |
| `INPUT_LABEL_2` | sim | — | `"Objetivo"` |
| `INPUT_EXAMPLE_2` | sim | — | `"força + energia"` |
| `OUTPUT_LABEL` | sim | `"Plano"` | `"Sugestão"` / `"Resultado"` |
| `OUTPUT_EXAMPLE` | sim | — | `"CREATINA + MAGNÉSIO"` |
| `MICROCOPY` | sim | — | `"Gera o seu em 10 segundos"` |
| `TONE` | sim | `"tech-friendly"` | `"tech-friendly"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"GERAR MEU PLANO"` | `"TESTAR AGORA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (curiosidade):**
```
Em 10 segundos você tem a rotina de suplementação ideal pra sua idade e seu objetivo.

Grátis. Sem cadastro. Sem empurradinha.

Só responde 3 perguntas e ganha o plano.
```

**Primary Text — Variação B (demo):**
```
Exemplo real de saída do gerador:

"58 anos + força → CREATINA 3g/dia + MAGNÉSIO 400mg"

O seu muda de acordo com o que você responder. Testa grátis.
```

**Primary Text — Variação C (direto):**
```
Gerador de rotina: 3 perguntas, 1 resposta.

Sem precisar virar nutricionista.
```

**Título do anúncio (headline):**
- A: `Gerador de rotina grátis`
- B: `Sua rotina em 10s`
- C: `Testa o gerador`

## Variações A/B do Formato

1. **V1 — Dark Mode Dev:** fundo #0F0F1A, cartão cinza-escuro, output verde-neon #22FF88. Estética terminal/dev. Funciona para tech/SaaS.
2. **V2 — Loading State:** output aparece com spinner e 3 pontos "Gerando...". Cria antecipação — mais clique em testes de Stories.
3. **V3 — Multiple Outputs:** mostra 3 sugestões geradas lado a lado ao invés de 1. Percepção de "gerador potente". Use quando o nicho valoriza variedade.

## Compliance (BR)

- **CDC + Art. 37:** "gerador" não pode prometer resultado garantido. Usar linguagem de "sugestão educativa".
- **Meta Ads:** ferramentas geradoras de resultado pessoal podem ser flagadas como "ofertas enganosas" se o output for falso na landing. Manter consistência entre criativo e landing.
- **Produto saúde (Douravita):** ANVISA — suplementos não podem indicar "cura/tratamento". Manter output como recomendação nutricional genérica.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F523-{produto-slug}-{tipo-gerador}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicionar em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code
- Logo Douravita miniatura rodapé
- Disclaimer "Sugestão educativa, consulte profissional"
- URL / short link
- Selos ANVISA/ABNT

## Erros Comuns

1. **Output pequeno:** se o resultado gerado não é o maior elemento visual, a promessa do tool se perde. Ocupar ≥25% da altura.
2. **Inputs falsos:** placeholders genéricos ("nome aqui", "lorem ipsum") quebram imersão. Sempre usar inputs plausíveis do nicho real.
3. **CTA vago:** "Saiba mais" não converte — usar verbo-ação ("Gerar", "Testar", "Criar meu X").
