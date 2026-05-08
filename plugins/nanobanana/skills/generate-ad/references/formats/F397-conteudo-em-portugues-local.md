---
id: F397
template_version: 2.0
name: Conteúdo em Português / Local
category: Brasil & LATAM
subcategory: Localization / Cultural Fit
industry: multi
ad_type: static
angles:
- brasilidade
- local-relevance
- trust
- identificacao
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
- audiencia-brasileira
- identificacao-cultural
- diferenciacao-vs-importado
- brand-storytelling
avoid_for:
- audiencia-internacional
- b2b-enterprise-global
event_tags:
- independencia-brasil
- copa-do-mundo
- semana-da-patria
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
    name: Taboola Feed Thumbnail
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 — texto long-form em português não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — impossível comunicar localização cultural
  - id: fb_right_column
    reason: Low-res — gírias/expressões em destaque ficam ilegíveis
template_color_defaults:
  BG_PRIMARY: '#FEF3C7'
  TEXT_PRIMARY: '#111111'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, warm studio lighting
  (5200K color temperature) from top-left at 45 degrees, natural specular highlights,
  drop shadow beneath at 45 degrees with 25% opacity blur, product straight on
---

# Conteúdo em Português / Local

Anúncio estático que explicita localização brasileira: copy em português coloquial com gírias regionais, elementos visuais culturais (bandeira, paisagens brasileiras, símbolos populares) e produto posicionado como "feito pra brasileiro". Usar para diferenciar de marcas importadas, construir afinidade cultural e aumentar trust em cold audience.

## Psicologia

- **Afinidade cultural in-group:** o cérebro reconhece "gente como a gente" em milissegundos — gírias, cores da bandeira e expressões locais ativam sensação de pertencimento.
- **Trust por familiaridade:** em um mercado saturado de importados, "brasileiro" é percebido como "atende minhas necessidades específicas" (clima, idade, corpo, bolso).

## Visual DNA

**Paleta (uso exato):**
- Opção A (Verde-Amarelo tradicional): verde Brasil (#009C3B) + amarelo Brasil (#FFDF00) + azul marinho (#002776) + branco
- Opção B (Tropical moderna): verde sage (#84CC16) + laranja pôr-do-sol (#F97316) + creme (#FEF3C7)
- Opção C (Minimalista terroso): marrom café (#78350F) + verde oliva (#65A30D) + creme (#FAFAF5)
- Texto principal: preto antracite (#111111) ou branco
- CTA: contraste forte com fundo — preto sólido ou verde Brasil

**Tipografia:**
- Headline: Montserrat Bold / Inter Bold, frequentemente mesclando caixa alta e baixa para parecer "fala brasileira"
- Destaque gíria/expressão: manuscrita opcional (Caveat, Kalam) para humanizar
- Body/CTA: Inter SemiBold

**Iluminação do produto:** key light soft a 45° vinda do topo-esquerda, iluminação quente (temperatura 5200K) sugerindo sol brasileiro. Specular natural. Drop shadow: ângulo 45°, blur 25px, preto 25% opacidade.

**Fundo:** pode incluir elementos brasileiros flat (bandeira estilizada no canto, silhueta de Cristo Redentor/Pão de Açúcar, folha de bananeira) ou cor sólida com pequenas ornamentações culturais. 5% noise granulado.

**Saturação:** média a alta — vibração tropical.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top (10%): badge "FEITO NO BRASIL" ou "FÓRMULA BRASILEIRA" com bandeira mini
2. Produto hero centro-esquerda (35% da largura) com luz quente
3. Centro-direita: headline GRANDE em coloquial brasileiro ("Feito pra quem curte um churrasco de domingo")
4. Elemento decorativo cultural no canto (folha tropical, bandeira pequena, mapa do Brasil outline)
5. CTA base: "QUERO O MEU" ou "BORA EXPERIMENTAR"
6. Micro-texto: "Formulado no Brasil • Feito pra quem vive aqui"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px / bottom 250px
- Top (10-20%): Badge FEITO NO BRASIL + headline
- 20-55%: Produto hero centralizado com luz quente
- 55-78%: Expressão/gíria dominante em destaque
- 78-90%: CTA full-width
- 90-100%: Micro-texto local

**16:9 (suportado — Taboola, gdn_billboard):**
- Lado esquerdo 50%: produto + bandeira mini
- Lado direito 50%: headline + CTA empilhados

## Prompt Template Nano Banana Pro

### Base (aspect 1:1, 4:5 e 16:9)

```nano-banana-template
Create a Brazilian-themed localized ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: warm {PRIMARY_COLOR} (default creamy {BG_PRIMARY} or green-yellow subtle gradient) with 5% film grain texture, subtle decorative Brazilian cultural element in one corner at 25% opacity (e.g. stylized green palm leaves, abstract outline of the Brazilian flag, soft sunset gradient, tropical fruit silhouette)
- Top strip (10% of image height): small rectangular badge on the left with a tiny Brazilian flag icon (green with yellow diamond and blue circle) and bold dark text "FEITO NO BRASIL" or "{LOCAL_BADGE}", clean Inter Bold
- Center-left (35% width): {HERO_SCENE}
- Center-right: massive headline "{HEADLINE}" in bold dark text ({TEXT_COLOR}, default {TEXT_PRIMARY}), mixing uppercase and sentence case in Inter Bold / Montserrat Bold, 3-4 lines max, feels conversational and Brazilian
- Optional: smaller handwritten-style accent phrase "{LOCAL_EXPRESSION}" (e.g. "pra cuidar do corpo direitinho" / "do jeitinho brasileiro") in Caveat or Kalam font, handwritten feel, in {ACCENT_COLOR}
- Top-left: small brand "{BRAND_NAME}" in dark text
- Bottom center: {CTA_COLOR} rectangular CTA button with bold white text "{CTA_TEXT}" (e.g. QUERO O MEU / BORA EXPERIMENTAR)
- Thin bottom strip: small text "Formulado no Brasil • Feito pra quem vive aqui"

STYLE:
- Warm, tropical, culturally Brazilian aesthetic, high readability
- All text elements use solid flat colors with correct spelling mandatory
- Only the product has photographic lighting — all UI elements are flat
- Cultural ornaments are flat illustrations, not kitsch
- Feels authentically Brazilian, not stereotyped (avoid samba-ready clichés)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Product hero
3. FEITO NO BRASIL badge
4. CTA
5. Local expression accent
6. Cultural ornament (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): FEITO NO BRASIL badge + headline
- Middle-upper (20-55%): product hero centered, warm-lit, cultural ornament in background
- Middle-lower (55-78%): local expression or conversational phrase dominant
- Lower (78-90%): CTA button full-width
- Bottom strip: formulado no Brasil microtext

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"everyday"` |
| `BRAND_NAME` | sim | — | `"DOURAVITA"` |
| `HEADLINE` | sim | — | `"Feita pra brasileiro\nque vive no Brasil"` |
| `LOCAL_EXPRESSION` | não | — | `"pra cuidar do corpo direitinho"` |
| `LOCAL_BADGE` | não | `"FEITO NO BRASIL"` | `"FÓRMULA BRASILEIRA"` |
| `TONE` | sim | `"warm"` | `"warm"` / `"casual"` / `"proud"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `PRIMARY_COLOR` | não | `"#FEF3C7"` | creme / verde pastel / terroso |
| `TEXT_COLOR` | não | `"#111111"` | preto antracite |
| `ACCENT_COLOR` | não | `"#009C3B"` | verde Brasil |
| `CTA_COLOR` | não | `"#009C3B"` | verde Brasil / preto |
| `CTA_TEXT` | não | `"QUERO O MEU"` | `"BORA EXPERIMENTAR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (orgulho brasileiro):**
```
Creatina feita no Brasil, pensada pra brasileiro que passa dos 55.

Não é cópia de fórmula importada. É desenvolvida aqui, com matéria-prima rastreada e dose que faz sentido pra nossa rotina.

Cuidar do corpo não precisa vir de fora. 🇧🇷
```

**Primary Text — Variação B (casual afetivo):**
```
A gente te entende.

Brasileiro 55+ não precisa de manual de 3 páginas em inglês pra tomar suplemento. Precisa de algo honesto, acessível e que funcione no calor de fevereiro.

A Creatina Douravita é feita pensando nisso.
```

**Primary Text — Variação C (diferenciação):**
```
Por que comprar creatina importada se a gente faz igual (ou melhor) aqui?

Mesma pureza lab, preço em real, suporte em português, entrega em 3 dias.

Douravita — do nosso jeito, pra gente.
```

**Título do anúncio (headline):**
- A: `Creatina feita no Brasil pra brasileiro`
- B: `Fórmula nacional pra quem vive aqui`
- C: `Do nosso jeito, pra gente`

## Variações A/B do Formato

1. **V1 — Paleta Verde-Amarelo Dominante:** troque fundo creme por verde Brasil + detalhe amarelo gigante. Percebido como "orgulho patriótico" — ideal pra Semana da Pátria ou Copa.
2. **V2 — Fundo Paisagem Brasileira:** substitua o fundo sólido por uma paisagem brasileira em baixa saturação (praia, cerrado, Amazônia) dependendo da região-alvo da campanha.
3. **V3 — Testemunho Local:** inclua foto + nome de cliente brasileiro de cidade do interior com quote curto. Combina localização com prova social.

## Compliance (BR)

- **CDC Art. 37:** claim "feito no Brasil" só pode se o produto é efetivamente fabricado no país — não apenas envasado ou distribuído.
- **INPI / Marca:** uso da bandeira do Brasil é livre para fins comerciais desde que não distorcida ou em contexto depreciativo (Lei 5.700/1971).
- **Meta Ads:** ads culturalmente localizados têm aprovação estável. Evitar clichês (samba, carnaval forçado) que podem parecer paródia.
- **Produto saúde (Douravita):** mesmo com copy afetiva local, não prometer cura/efeito específico. Manter em "formulado pra nossa rotina" e similares.

## Export Specs

- Formato: PNG (preferido) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F397-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Bandeira do Brasil vetorial precisa (IA tende a errar as proporções)
- Logo da marca em miniatura
- Ícone dentro do CTA
- Termos legais ("*produto fabricado em São Paulo/BR")
- URL / short link
- Selos ANVISA / ABNT / Registro MS

## Erros Comuns

1. **Clichê samba-carnaval:** decorar com estereótipo de Carnaval pra um produto que não tem nada a ver vira paródia e afasta o público.
2. **Falso nacional:** "feito no Brasil" quando o produto é só embalado aqui é propaganda enganosa — o consumidor descobre pelo rótulo e dá review ruim.
3. **Português "formal-corporativo":** o formato pede coloquial autêntico. Se o copy soa como tradução do inglês ("Descubra a melhor creatina"), perde o ponto.
