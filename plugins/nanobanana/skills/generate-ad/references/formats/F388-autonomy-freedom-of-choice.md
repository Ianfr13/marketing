---
id: F388
template_version: 2.0
name: Autonomy / Freedom of Choice
category: Lifestyle
subcategory: Brand & Positioning
industry: multi
ad_type: static
angles: [autonomia, liberdade, escolha, empowerment]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [brand-awareness, positioning, empowerment, adult-audience]
avoid_for: [impulso-agressivo, scarcity-bofu, b2b-tecnico]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,               name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,            name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,        name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,            name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,               name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,            name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,        name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network",  aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_feed_square,   name: "Taboola Square",         aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: yt_masthead,           reason: "Wide exige reformatar manifesto" }
    - { id: gdn_leaderboard,       reason: "728x90 — manifesto não cabe" }
    - { id: gdn_mobile_banner,     reason: "320x50 — idem" }
    - { id: gdn_large_mobile,      reason: "320x100 — idem" }
    - { id: fb_right_column,       reason: "Thumbnail mata leitura" }
---

# Autonomy / Freedom of Choice

Anúncio que enfatiza o poder de escolha do consumidor ("você decide", "do seu jeito", "na hora que quiser"). Funciona especialmente bem com público 55+ que rejeita pressão e urgência artificial. Posiciona a marca como respeitosa e adulta.

## Psicologia

- **Reatância (Brehm):** quando a pessoa sente que está sendo empurrada, empurra de volta — formato inverte, oferece controle.
- **Autonomia (Deci & Ryan):** sentir-se no controle aumenta engajamento e satisfação mesmo antes da compra.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white #F8F8F5 ou cinza claro #EAEAEA (respiro, não-agressivo)
- Texto: preto #0A0A0A para headlines, cinza #4B5563 para support
- Acento: cor de marca sutil (#0F766E teal) só no logo e destaques mínimos
- Sem vermelhos de urgência, sem amarelos de alerta

**Tipografia:**
- Headline: Serif clássica (Garamond, Caslon) ou sans-serif premium (Helvetica Neue)
- Body: Inter Regular
- Tamanhos: headline 52-68pt / body 22pt
- Alinhamento: centralizado ou levemente left-aligned, generoso leading

**Iluminação:** soft natural ambient, sem drama. Se tiver produto, luz difusa 2-point, sombras suaves blur 20px 20% opacidade.

**Fundo:** liso ou textura de papel super-sutil 2%. Negative space é protagonista.

**Saturação:** baixa. Formato é sobre respiro.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**
1. Topo: pequena frase introdutória em itálico cinza (opcional)
2. Centro: headline manifesto em 2-4 linhas generosas (Serif), centralizado
3. Body text: 1-2 linhas de support abaixo, menor, cinza
4. Rodapé: logo pequeno centrado ou bottom-right
5. Produto (opcional): small crop na lateral, sutil

**9:16 (vertical — ig_stories, fb_stories):**
- Safe zones: topo 250px, base 250px
- 20-35%: intro italic
- 35-70%: manifesto headline grande, 3-4 linhas
- 70-85%: body support
- 85-92%: logo

**16:9:** NÃO SUPORTADO. Wide quebra o respiro vertical do manifesto. Formato depende de airiness vertical.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a calm, adult autonomy-focused manifesto ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (typographic manifesto layout):
- Background: off-white #F8F8F5 flat, optional 2% subtle paper texture, generous negative space
- Top 15%: optional intro line "{INTRO_TEXT}" in italic serif 22pt medium gray #6B7280, centered
- Center 35-65%: manifesto headline "{MANIFESTO}" in classic serif (Garamond / Cormorant Garamond style) or premium sans (Helvetica Neue) 56pt, solid black #0A0A0A, 2-4 lines with generous line-height, centered or left-aligned
- 70-80%: support body "{SUPPORT_TEXT}" in Inter Regular 22pt medium gray #4B5563, 1-2 lines, centered under headline
- Right edge or bottom-left (optional): small {PRODUCT_HERO_VISUAL} crop, soft 2-point lighting, shadow blur 20px 20% opacity — treat as subtle illustration, not hero
- Bottom-right: minimal brand mark "{BRAND_NAME}" 5% width, muted tone

STYLE:
- Editorial manifesto, Aesop / Muji / The New York Times Magazine aesthetic
- Typography is the hero; visuals breathe around it
- Zero sales pressure, zero scarcity signals, zero urgency colors
- All text elements use solid flat colors with correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Manifesto headline (full text)
2. Support body
3. Intro italic
4. Brand mark
5. Product image (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 20-35%: intro italic centered
- 35-75%: manifesto headline centered, 3-4 lines, generous leading
- 75-85%: support body centered
- 85-92%: brand mark centered
Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Multivitamínico Douravita"` |
| `PRODUCT_HERO_VISUAL` | não | — | `"amber jar, minimal label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"minimal"` |
| `INTRO_TEXT` | não | — | `"Sem pressa."` |
| `MANIFESTO` | sim | — | `"Você começa quando estiver pronto.\nA gente está aqui."` |
| `SUPPORT_TEXT` | sim | — | `"Sem assinatura. Sem fidelidade. Sem pressão."` |
| `BRAND_NAME` | sim | `"Douravita"` | `"Douravita"` |
| `TONE` | sim | `"calm"` | `"calm"` / `"respectful"` / `"adult"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#0F766E"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (manifesto):**
```
A gente sabe que saúde 55+ não se decide em 5 minutos.

Por isso não tem cronômetro, não tem "últimas unidades", não tem fidelidade de 12 meses.

Você começa quando fizer sentido. A gente está aqui.

Douravita.
```

**Primary Text — Variação B (positioning):**
```
Se você já cansou de ser tratado como impulsivo:

Bem-vindo à Douravita. Sem pressão. Sem gatilho. Sem telemarketing.

O primeiro pedido, quando você decidir. Nem antes.
```

**Primary Text — Variação C (curta):**
```
Pressão de venda é pra adolescente.

Na Douravita, você escolhe no seu tempo. Simples assim.
```

**Título do anúncio (headline):**
- A: `No seu tempo`
- B: `Sem pressão`
- C: `Você decide`

## Variações A/B do Formato

1. **V1 — Carta manuscrita:** manifesto em script handwritten como carta pessoal do fundador. Aumenta intimidade, alta engajamento em 55+.
2. **V2 — Duas opções visíveis:** "Começar hoje | Começar quando quiser" — reforça escolha visualmente. Funciona bem para landing.
3. **V3 — Sem produto:** remove completamente o crop do produto, deixa só tipografia. Máximo editorial, pode rodar como brand ad puro.

## Compliance (BR)

- **CDC Art. 37:** compromissos prometidos (sem fidelidade, sem pressão) devem ser cumpridos no checkout.
- **Meta Ads:** formato tem aprovação estável — ausência de urgência é bem-vista pela plataforma.
- **ANVISA:** suplemento — manifesto não pode incluir claims de cura/tratamento.

## Export Specs

- Formato: PNG (tipografia limpa) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F388-{tema-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo refinado final
- URL / short link
- Selos regulatórios (ANVISA)
- Termos legais
- QR code
- Botão CTA leve ("Conhecer") com seta

## Erros Comuns

1. **Manifesto genérico:** frases tipo "você é o protagonista" são clichê corporativo. Usar linguagem específica da marca + da audiência (Ex.: "Saúde 55+" é específico).
2. **Cor de urgência:** vermelho/amarelo mata o formato inteiro. Stick to neutros.
3. **Muita informação:** se o anúncio tenta dizer "sem pressão" + "oferta" no mesmo frame, destrói credibilidade. Escolher só o manifesto.
