---
id: F386
template_version: 2.0
name: Counter-Argument / Address Objection
category: E-Commerce & DTC
subcategory: Conversion & Persuasion
industry: multi
ad_type: static
angles:
- objecao
- quebra-objecao
- conversao
- confianca
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- retargeting
- objection-handling
- high-ticket
avoid_for:
- cold-audience-amplo
- brand-awareness
- luxo-puro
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — texto denso não casa com editorial
  - id: taboola_feed_square
    reason: Native — idem
  - id: taboola_midarticle
    reason: Native — idem
  - id: yt_masthead
    reason: Wide exige headline menor, reformatar como F443
  - id: gdn_leaderboard
    reason: 728x90 — objeção + resposta não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — idem
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Thumbnail mata a leitura do texto
template_color_defaults:
  BG_PRIMARY: '#F8F8F5'
  TEXT_PRIMARY: '#D1D5DB'
  TEXT_PRIMARY_2: '#404040'
  TEXT_PRIMARY_3: '#0F766E'
  TEXT_PRIMARY_4: '#FFFFFF'
  TEXT_PRIMARY_5: '#0A0A0A'
---

# Counter-Argument / Address Objection

Anúncio estático que enuncia literalmente a objeção do público ("É muito caro", "Já tentei outro", "Não confio") e responde na mesma imagem. Formato quebra resistência antes do clique — ideal para retargeting de alta consideração.

## Psicologia

- **Efeito de inoculação (McGuire):** antecipar e neutralizar a objeção torna o público mais resistente a ela depois; vira imunidade cognitiva.
- **Redução de dissonância:** ao ver sua dúvida publicamente respondida, o viewer sente-se "ouvido" e a confiança sobe.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white #F8F8F5 ou cinza muito claro #EFEFEF (papel de discussão)
- Balão "objeção": cinza #D1D5DB, texto preto, aspas
- Balão "resposta": cor de marca (#0F766E teal, #065F46 verde) com texto branco
- Acento: produto pequeno na lateral, tom natural

**Tipografia:**
- Balão objeção: serif itálica (Canela Italic, Cormorant Italic) — voz do dúvido
- Balão resposta: sans-serif medium (Inter Medium) — voz da marca, clara
- Headline: Inter Bold
- Tamanhos: balões 28-32pt / headline 40pt

**Iluminação:** ambiente flat, editorial. Se tiver produto, luz soft 2-point, sombra blur 10px 25%.

**Fundo:** textura sutil de papel 4% ou lisa. Zero distração.

**Saturação:** baixa-média. Formato é sobre texto, visual é suporte.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**
1. Topo: balão de fala cinza com "objeção" em serif itálica, aspas largas, seta apontando para baixo-esquerda
2. Centro: balão de resposta colorido (marca), texto branco sans-serif, seta apontando para cima-direita (diálogo)
3. Lateral direita: produto pequeno (25% largura) ou ilustração da resposta
4. Rodapé: headline em 1 linha + logo
5. Sem CTA (formato é persuasão leve, CTA vem no copy)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: topo 250px, base 250px
- 15-40%: balão objeção (stack vertical)
- 40-45%: separador leve ou setinha
- 45-75%: balão resposta grande
- 75-85%: produto discreto + headline
- 85-92%: logo

**16:9:** NÃO SUPORTADO. Wide comprime texto legível. Use formato horizontal dedicado (F443 spec sheet).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a conversational objection-handling ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal dialogue layout):
- Background: {BG_PRIMARY} with 4% subtle paper texture, flat
- Top-left area (45% width, 40% height): gray speech bubble {TEXT_PRIMARY} with tail pointing down-left, containing objection text "{OBJECTION_TEXT}" in serif italic (Canela Italic style) {TEXT_PRIMARY_2} 28pt, with large opening quotation marks
- Center-right area (50% width, 45% height): colored speech bubble in {BRAND_COLOR} (default {TEXT_PRIMARY_3}) with tail pointing up-right, containing response text "{RESPONSE_TEXT}" in sans-serif medium (Inter Medium) {TEXT_PRIMARY_4} 32pt
- Right edge (20% width): small photorealistic product hero of {PRODUCT_HERO_VISUAL}, soft 2-point studio lighting, drop shadow blur 10px 25% opacity
- Bottom strip: single-line headline "{HEADLINE}" in Inter Bold 36pt dark color {TEXT_PRIMARY_5}, plus brand mark "{BRAND_NAME}" on far right

STYLE:
- Editorial conversation / advice-column aesthetic, Kinfolk / Cereal magazine reference
- Clean, minimal, low saturation except brand accent in response bubble
- Typography contrast (italic serif vs sans-serif) carries voice distinction
- All text elements use solid flat colors with correct spelling mandatory
- Speech bubbles must have tails pointing to make dialogue clear
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Response bubble with full text
2. Objection bubble with full text
3. Product hero
4. Headline
5. Brand mark

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-40% of frame: gray objection bubble top, centered, with italic serif text
- 40-75%: colored response bubble below, centered, slightly larger, with sans-serif text
- 75-85%: small product image + headline single line
- 85-92%: brand mark centered
Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar, gold label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"clinical"` |
| `OBJECTION_TEXT` | sim | — | `"Não é arriscado começar creatina depois dos 60?"` |
| `RESPONSE_TEXT` | sim | — | `"Pelo contrário. Estudos mostram benefício maior em 55+"` |
| `HEADLINE` | sim | — | `"A gente responde o que a farmácia não responde."` |
| `BRAND_NAME` | sim | `"Douravita"` | `"Douravita"` |
| `BRAND_COLOR` | sim | `"#0F766E"` | `"#0F766E"` / `"#065F46"` |
| `TONE` | sim | `"direct"` | `"direct"` / `"educational"` / `"friendly"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (educacional):**
```
"Creatina é pra atleta jovem."

Não é. O Journal of Nutrition publicou 14 estudos mostrando que pessoas acima de 55 ganham MAIS massa magra com creatina do que jovens.

Douravita — formulada pra longevidade real, não pra academia.
```

**Primary Text — Variação B (direta):**
```
Objeção real do nosso WhatsApp:

"Não vou começar, tenho medo de rim."

Resposta: creatina é testada há 40 anos, tem mais evidência de segurança que muito remédio. Sociedade Brasileira de Nefrologia tem posição pública.

Link na bio com as referências.
```

**Primary Text — Variação C (social proof):**
```
Toda semana alguém pergunta: "serve pra quem nunca treinou?"

Sim. E é justamente quem mais precisa.

Douravita.
```

**Título do anúncio (headline):**
- A: `A gente responde`
- B: `Objeção real, resposta clara`
- C: `Creatina e rim: a verdade`

## Variações A/B do Formato

1. **V1 — WhatsApp screenshot:** mock-up de conversa WhatsApp com print de cliente perguntando + resposta da marca. Mais íntimo, menos editorial.
2. **V2 — FAQ grid:** 3 objeções empilhadas + 3 respostas curtas. Menos foco, mais abrangência — bom para landing page.
3. **V3 — Voz de especialista:** inclui foto pequena de nutricionista/médico ao lado da resposta + CRM/CRN. Autoridade ampliada.

## Compliance (BR)

- **CDC Art. 37:** resposta não pode afirmar o que não é comprovado. Se cita "estudo", citar fonte no copy.
- **Meta Ads:** objeções de saúde ("é seguro?") são sensíveis; evitar claim absoluto ("100% seguro"). Use "estudos mostram".
- **ANVISA:** suplemento — resposta não pode prometer efeito terapêutico. Focar em mecanismo, não em cura.

## Export Specs

- Formato: PNG (tipografia limpa) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F386-{objecao-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo refinado final
- URL / short link
- Selos regulatórios (ANVISA, CRN do nutricionista se aplicável)
- Disclaimer "*consultar profissional"
- QR code
- Botão CTA com seta

## Erros Comuns

1. **Objeção genérica:** "é caro?" sem especificidade não mobiliza. Use a frase literal que aparece no DM/comentário — copiar texto real de clientes.
2. **Resposta defensiva:** "não é caro porque..." soa frágil. Inverter para posição ofensiva: "é o preço certo para X".
3. **Texto longo demais:** se cada balão passa de 15 palavras, vira artigo. Comprimir até 1-2 linhas cada.
