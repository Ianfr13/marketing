---
id: F255
template_version: 2.0
name: Affirmation / Self-Care Card
category: E-Commerce & DTC
subcategory: Beauty & Wellness — Emotional
industry: multi
ad_type: static
angles: [autocuidado, wellness, afirmacao, emocional, ritual-diario]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 1
text_heavy: true
generation_steps: 1
best_for: [brand-awareness, emocional, content-evergreen, save-worthy, organic-lift]
avoid_for: [conversao-bofu-agressiva, audiencia-masculina-cetica, promo-desconto]
event_tags: [mental-health-week, self-care-sunday, janeiro-branco, mes-da-mulher]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: typographic }
  "4:5":  { pixels: "1080x1350", layout: typographic, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical-affirmation }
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
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_midarticle,  name: "Taboola Mid-Article",    aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Thumbnail 16:9 — afirmação tipográfica longa não cabe" }
    - { id: yt_masthead,            reason: "Wide — tipografia vertical quebra" }
    - { id: gdn_mobile_banner,      reason: "320x50 — texto emocional ilegível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: gdn_leaderboard,        reason: "728x90 — idem" }
    - { id: fb_right_column,        reason: "Low-res — tipografia perde quality" }
funnel_stage_primary: tofu
---

# Affirmation / Self-Care Card

Anúncio estático tipográfico com uma frase de afirmação/cuidado em destaque sobre fundo calmo e textura sutil de autocuidado (toalha, vela, vidro âmbar ao fundo). Cria conexão emocional, posiciona a marca como aliada do bem-estar e gera alto share orgânico. Usar em topo de funil, para marca-reforço e campanhas emocionais.

## Psicologia

- **Identificação emocional:** frase que "pensa junto com o usuário" cria empatia imediata e reduz resistência a anúncio.
- **Share-worthy:** afirmações boas geram save/share (comportamento orgânico), reduzindo CPM e multiplicando alcance sem aumento de spend.

## Visual DNA

**Paleta (uso exato):**
- Fundo: rosa-poeira leitoso (#EED4CE), bege creme (#F0E5D3), azul pervinca suave (#CDD6E0), ou off-black quente (#1A1512) para versão noturna
- Texto principal: off-black quente (#2B2422) ou cream (#F0E5D3) em fundo escuro
- Acento pontual: terracota (#C7705D) ou dourado suave (#C8A87C) em micro-detalhe
- Objeto ao fundo: tons naturais (vela cera, âmbar, cerâmica)

**Tipografia:**
- Afirmação principal: serif editorial com caráter (GT Super, Canela, Fraunces) Regular ou Medium — não bold
- Atribuição/assinatura: serif italic Regular em tamanho pequeno
- Micro-tag "AFIRMAÇÃO DO DIA": sans-serif light caixa alta tracking 250

**Iluminação:** luz natural suave de janela, direção sutil (30° esquerda), praticamente sem sombra marcada. Se houver objeto ao fundo, sombras longas e silenciosas. Drop shadow nos objetos: 90° abaixo, blur 50px, opacidade 15%.

**Fundo:** cor sólida calma com grão 3% + opcional objeto(s) desfocado(s) artisticamente em um canto (vela acesa, toalha dobrada, ramo de eucalipto) com depth-of-field significativo.

**Saturação:** baixa, paleta empoeirada, tons morning light ou golden hour suave.

## Layout por Aspect Ratio

**1:1 / 4:5 (typographic — ig_feed, fb_feed, ig_explore):**
1. Tag micro topo: "AFIRMAÇÃO DO DIA" ou "LEMBRETE"
2. Afirmação centralizada verticalmente, 3-5 linhas, serif editorial tamanho generoso (ocupa 60-70% do canvas)
3. Atribuição discreta abaixo em serif italic: "— Douravita" ou "— do seu ritual de hoje"
4. Objeto ou elemento ao fundo (vela acesa, xícara, vidro âmbar) desfocado em um canto, 20% opacidade da composição
5. Rodapé: logo/wordmark Douravita micro
6. Opcional: pequena linha convite "Continue no douravita.com.br" (não é CTA forte)

**9:16 (vertical-affirmation — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: tag "AFIRMAÇÃO DO DIA"
- 15-80%: afirmação em 4-6 linhas generosas, centralizadas
- 80-88%: atribuição serif italic
- 88-95%: objeto ao fundo desfocado no canto
- 95-100%: logo

**16:9:** NÃO SUPORTADO. Afirmações são verticais e tipográficas — wide horizontaliza o texto e perde o peso emocional. Para banner wide emocional, usar F137 com variação afirmação.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an Affirmation / Self-Care Card ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (typographic centered):
- Background: calm {BACKGROUND_COLOR} solid color with subtle 3% fine grain texture
- Optional atmospheric element: {BACKGROUND_OBJECT} photographed with significant depth-of-field blur, positioned in one corner at 20% visual opacity, warm natural lighting (morning light or golden hour)
- Top (10-15%): small uppercase tag "{TAG_LABEL}" in light sans-serif with wide letter-spacing (200-250), color {TEXT_COLOR}
- Center stage (15-75%): affirmation text "{AFFIRMATION}" in elegant editorial serif (GT Super / Canela / Fraunces Regular or Medium style), color {TEXT_COLOR}, max 5 lines, generous line-height, not bold, breathing negative space
- Below affirmation (75-85%): attribution "{ATTRIBUTION}" in small serif italic regular, subtle
- Bottom-center (95-100%): brand wordmark "{BRAND_NAME}" in tiny discreet typography

STYLE:
- Poetic editorial aesthetic, meditative self-care visual codes
- Generous negative space, calm composition
- Muted dusty palette, morning or golden hour warmth
- All typography flat, no bold shock, correct spelling mandatory
- Object in corner is ambient texture only, not hero
- No CTA button, no urgency, no discount
- Feels like a journal page, a quote card, a Pinterest save
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Affirmation text
2. Tag label
3. Attribution
4. Brand wordmark
5. Background atmospheric object

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical affirmation layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15%): tag "{TAG_LABEL}" centered
- Middle (15-80%): affirmation "{AFFIRMATION}" in 4-6 generous lines, serif editorial, centered
- Lower-middle (80-88%): attribution "{ATTRIBUTION}" serif italic
- Lower (88-95%): ambient object in corner with heavy blur
- Bottom (95-100%): brand wordmark

Everything else (palette, grain, typography, negative space) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | `"Douravita"` | `"Douravita"` |
| `AFFIRMATION` | sim | — | `"O corpo que você cuida aos 55\né o corpo que vai te levar aos 90."` |
| `ATTRIBUTION` | não | `"— do seu ritual de hoje"` | `"— Douravita"` |
| `TAG_LABEL` | sim | `"AFIRMAÇÃO DO DIA"` | `"LEMBRETE"` / `"RITUAL"` / `"SOFT REMINDER"` |
| `BACKGROUND_COLOR` | sim | `"#EED4CE"` | `"#EED4CE"` / `"#F0E5D3"` / `"#CDD6E0"` / `"#1A1512"` |
| `TEXT_COLOR` | sim | `"#2B2422"` | `"#2B2422"` on light / `"#F0E5D3"` on dark |
| `BACKGROUND_OBJECT` | não | — | `"a lit beeswax candle in a ceramic holder, out of focus"` / `"a warm amber glass jar with herbs, heavily blurred"` / `"folded cream linen towel in corner"` |
| `PRODUCT_CATEGORY` | sim | — | `"wellness"` / `"health-supplement"` / `"beauty-skincare"` |
| `PRODUCT_STYLE` | sim | `"poetic-calm"` | `"poetic-calm"` / `"morning-warm"` / `"evening-cozy"` |
| `TONE` | sim | `"soft-nurturing"` | `"soft-nurturing"` / `"quiet-strong"` / `"permission-giving"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (afirmação + convite):**
```
Nenhum pote, nenhuma cápsula, nenhum ritual funciona sem uma coisa simples: lembrar todos os dias de que você merece.

Salva esse aqui, volta quando precisar.

(E se quiser acompanhar o ritual pelo Douravita, a gente tá em douravita.com.br)
```

**Primary Text — Variação B (leveza e permissão):**
```
Hoje é permissão pra ir devagar.
Amanhã continua o plano.

Pausa a notificação. Bebe água. Volta pra janela.
— seu aliado da longevidade
```

**Primary Text — Variação C (ponte com o produto):**
```
A gente sabe: tomar o suplemento não é o difícil. O difícil é continuar tomando no dia em que tá tudo atropelado.

Esse post é o lembrete. Volta aqui quando precisar.
```

**Título do anúncio (headline):**
- A: `O lembrete que salva o ritual`
- B: `Para os dias em que esquece`
- C: `Um aliado, todos os dias`

## Variações A/B do Formato

1. **V1 — Noturno / Dark Warm:** fundo off-black #1A1512 com texto em creme #F0E5D3, vela acesa ao fundo com maior protagonismo (bokeh dourado mais visível). Versão "self-care à noite".
2. **V2 — Frase + Pequeno Produto ao Lado:** mantenha afirmação 70% mas adicione produto pequeno (pote da creatina) em canto oposto ao objeto ambient. Sutil product-integration.
3. **V3 — Handwriting Script:** troque serif editorial por script handwriting (Caveat, Kalam) para sensação de "journal pessoal". Público jovem-maduro, muito save em Pinterest.

## Compliance (BR)

- **Meta Ads:** afirmações genéricas são seguras; evitar promessas de cura ou benefício terapêutico em frase emocional ("Quem tá cansado merece Douravita" — evitar esse tipo de claim).
- **CONAR:** se houver atribuição a especialista/autor real, deve ser verificável. Frase anônima é sempre segura.
- **Produto saúde (Douravita — ANVISA):** se o card menciona produto, evitar claim terapêutico. Se é puramente afirmação, não há claim — seguro.
- **Direitos autorais:** não usar frases de autores vivos ou conhecidos sem direitos (Brené Brown, Rupi Kaur) — criar afirmação original ou usar domínio público.

## Export Specs

- Formato: PNG (preservar tipografia clean) ou JPG 94% (<1MB)
- Color space: sRGB
- Peso máx: 500 KB (pode ser menor por ser minimalista)
- DPI: 72
- Nome do arquivo: `F255-{tema}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo Douravita em wordmark fino (rodapé)
- URL discreta ou handle Instagram
- Micro-ícone decorativo (flor pequena, raio, lua)
- Selo "save this" ou "salve" em canto
- Citação de fonte se afirmação for de autor (com permissão)
- CTA transacional (destrói o formato — não use)

## Erros Comuns

1. **Frase longa demais (>8 linhas):** afirmação precisa ser saborosa em leitura rápida. 3-5 linhas ideais. Se precisa mais, é artigo, não card.
2. **Background overlay com produto dominante:** o momento é o texto. Se o produto aparece em 40% do canvas, o formato vira Product Feature e perde a potência da afirmação.
3. **Tom bíblico/auto-ajuda genérico:** "Você é forte", "Acredite em você" são tão gastos que passam em branco. Afirmação precisa ser específica ao universo do produto (longevidade, ritual, cuidado 55+).
