---
id: F471
template_version: 2.0
name: Anniversary / Purchase Birthday
category: E-Commerce & DTC
subcategory: Retargeting & Remarketing
industry: multi
ad_type: static
angles:
- celebracao
- vinculo-emocional
- reciprocidade
- milestone
funnel_stages:
- bofu
- pos-venda
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- fidelizacao
- reativacao-anual
- vinculo-marca
- cupom-celebracao
avoid_for:
- cold-audience
- b2b-enterprise
- funil-direto-aquisicao
event_tags:
- aniversario-compra
- milestone
- 1-ano-cliente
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
    reason: Native — celebração pessoal fora de contexto editorial
  - id: taboola_midarticle
    reason: Native — confetti e tom festivo quebram editorial
  - id: yt_masthead
    reason: 16:9 — composição depende do vertical com marco de tempo
  - id: gdn_leaderboard
    reason: 728x90 — sem altura para número do ano + produto + cupom
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — confetti e número perdem definição
template_color_defaults:
  BG_PRIMARY: '#D4AF37'
  BG_SECONDARY: '#FCA5A5'
  BG_SECONDARY_2: '#93C5FD'
  TEXT_PRIMARY: '#1A1A2E'
  ACCENT: '#D4AF37'
  CTA_TEXT: '#FFFFFF'
---

# Anniversary / Purchase Birthday

Anúncio estático que celebra o aniversário de 1 ano (ou X anos) da primeira compra do cliente. Composição festiva discreta com número grande do ano, confetti suave, produto hero e cupom de celebração. Usar em audiência lifetime — disparado automaticamente em D+365 da primeira compra.

## Psicologia

- **Reciprocidade temporal:** a marca se lembrar da data cria sensação de vínculo real; o cérebro interpreta como gesto genuíno, não campanha massiva.
- **Milestone como identidade:** "já faz 1 ano que você escolheu X" reforça a identidade de cliente e dificulta a migração para concorrente.

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul céu pastel (#E0F2FE) ou rosa blush (#FCE7F3) ou creme quente (#FEF3C7)
- Headings: azul escuro (#1A1A2E) ou tom coordenado com fundo
- Número do ano (hero): dourado (#D4AF37) ou tom escuro encorpado
- Cupom/destaque: accent da marca com tinta sólida
- CTA: preto (#000000) com texto branco

**Tipografia:**
- Número do ano: serifa display grande — Playfair Display Bold ou Canela Deck 96pt (dominante)
- Headline ("1 ANO JUNTOS"): Montserrat Bold 28pt caixa alta tracked
- Texto pessoal ("Obrigado por fazer parte"): Inter Regular 22pt
- Cupom: Monospace Bold 30pt
- CTA: Montserrat Bold 22pt

**Iluminação do produto:** luz suave de celebração — soft-box frontal 30°, com leve golden hour tint. Drop shadow suave: 45°, blur 30px, preto 15%.

**Fundo:** pastel com 3% noise + confetti delicado espalhado (papelzinhos coloridos em 40% opacidade, tamanhos variados, distribuição orgânica). Opcional: fita ondulada suave saindo do canto.

**Saturação:** média-baixa no fundo, confetti com saturação variada (dourado, rosa, azul), número dominante com saturação alta.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 8-18%: headline "1 ANO JUNTOS" ou "CELEBRANDO VOCÊ"
2. 18-50%: número gigante "1" ou "365 dias" dominante no centro-esquerda
3. 50-68%: mensagem pessoal em 2 linhas + produto miniatura à direita
4. 68-82%: cupom de celebração em retângulo accent
5. 82-92%: CTA preto
6. 92-100%: data da 1ª compra em fonte pequena

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-22%: headline centralizada
- 22-55%: número gigante centralizado
- 55-70%: mensagem pessoal + produto
- 70-85%: cupom
- 85-92%: CTA full-width
- 92-100%: data da compra

**16:9:** NÃO SUPORTADO. Número gigante + confetti + cupom perdem escala em wide. Usar F461 (win-back) para wide emotional.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a warm anniversary celebration ad in {ASPECT_RATIO} aspect ratio.

COMPOSITION (horizontal layout, celebratory yet refined):
- Background: pastel color {BACKGROUND_COLOR} with 3% subtle grain, soft organic confetti pieces (small paper shapes in {BG_PRIMARY}, blush {BG_SECONDARY}, sky {BG_SECONDARY_2}) scattered at 40% opacity varying sizes, optional soft wavy ribbon element in one corner
- Top 8-18%: headline "{HEADLINE}" in Montserrat Bold uppercase tracked, {TEXT_PRIMARY}, centered
- Middle-upper 18-50%: massive number "{MILESTONE_NUMBER}" in Playfair Display Bold display serif, {ACCENT}, occupying 30% of image height, centered or slightly left, with subtle metallic foil specular on the digit edges
- Middle 50-68%: personal message "{PERSONAL_MESSAGE}" in Inter Regular graphite gray, max two lines, to the left; small photorealistic thumbnail of {PRODUCT_HERO_VISUAL} to the right with soft warm lighting at 30 degrees front-left, golden hour tint, drop shadow 45 degrees 15% opacity 30px blur
- Lower 68-82%: celebration coupon block — rectangular accent-color panel with dashed white border reading "{COUPON_CODE}" in monospace bold + discount label "{COUPON_LABEL}"
- Lower 82-92%: rectangular black CTA button with white bold text "{CTA_TEXT}"
- Bottom 92-100%: tiny gray text "{ANNIVERSARY_DATE}"

STYLE:
- Elegant celebration aesthetic, not childish party — more wedding-anniversary than balloon-store
- Pastel backgrounds, gold accents, soft confetti — refined festive
- Number is the hero, personal message supports
- Correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Milestone number
2. Headline
3. Coupon block
4. Product thumbnail
5. CTA
6. Personal message
7. Anniversary date

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-22%): headline centered
- Middle-upper (22-55%): milestone number massive centered with confetti around
- Middle (55-70%): personal message + product thumbnail below number
- Lower-middle (70-85%): coupon block centered
- Lower (85-92%): CTA full-width black button
- Bottom (92-100%): anniversary date small

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `HEADLINE` | sim | `"1 ANO JUNTOS"` | `"CELEBRANDO VOCÊ"` / `"FAZ UM ANO"` |
| `MILESTONE_NUMBER` | sim | — | `"1"` / `"2"` / `"365"` |
| `PERSONAL_MESSAGE` | sim | — | `"Obrigado por fazer parte do Clube Douravita."` |
| `BACKGROUND_COLOR` | sim | `"pastel cream #FEF3C7"` | `"sky blue #E0F2FE"` / `"blush #FCE7F3"` |
| `COUPON_CODE` | sim | — | `"UMANOJUNTOS"` |
| `COUPON_LABEL` | sim | — | `"R$ 25 OFF"` / `"20% OFF na próxima"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black supplement jar with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium"` |
| `CTA_TEXT` | sim | `"USAR MEU CUPOM"` | `"CELEBRAR COM DESCONTO"` |
| `ANNIVERSARY_DATE` | sim | — | `"Sua 1ª compra: 24/04/2025"` |
| `TONE` | sim | `"celebratory-warm"` | `"celebratory-warm"` / `"intimate"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `CONFETTI_DENSITY` | não | `"medium"` | `"light"` / `"medium"` / `"dense"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (gratidão pessoal):**
```
Faz exatamente 1 ano hoje. 🎉

Foi em 24/04/2025 que você clicou pela primeira vez e virou cliente Douravita. Não é pouca coisa pra gente.

Pra marcar a data: R$ 25 OFF na sua próxima compra, código UMANOJUNTOS. Válido até domingo.
```

**Primary Text — Variação B (milestone data-driven):**
```
365 dias desde sua primeira compra.
~8 potes consumidos (se continuou com o ciclo).
Zero motivo pra ficar fora agora.

R$ 25 OFF pra marcar o aniversário.
```

**Primary Text — Variação C (direta):**
```
1 ano de Douravita. 🎂
Código UMANOJUNTOS — R$ 25 OFF até domingo.
```

**Título do anúncio (headline):**
- A: `1 ano com você`
- B: `Seu aniversário de cliente`
- C: `365 dias depois`

## Variações A/B do Formato

1. **V1 — Timeline Horizontal:** linha do tempo fina no topo com marcos ("1ª compra → 3 meses → 6 meses → 1 ano"). Ótimo para clientes com várias compras, reforça jornada.
2. **V2 — Foto da 1ª Compra:** em vez de confetti, thumbnail "polaroid" do produto exato da primeira compra (via catalog sales). Hiper-personalizado.
3. **V3 — Card Minimal:** zero confetti, apenas número gigante centralizado + cupom em retângulo simples. Elegante, funciona para marcas premium que querem o formato sem o tom festivo.

## Compliance (BR)

- **LGPD:** usar data da primeira compra é tratamento de dado pessoal — precisa estar na finalidade declarada no consentimento. "Datas do relacionamento" é uma finalidade padrão aceita.
- **Meta Ads:** tom celebrativo com cupom é tranquilo. Evitar insinuações de "vida melhor graças à marca" ("faz 1 ano que sua vida mudou") — personal claim risk.
- **Produto saúde (Douravita):** celebrar milestone de consumo não pode implicar resultado clínico. Manter mensagem focada no vínculo comercial, não em benefício de saúde.

## Export Specs

- Formato: PNG (preferido — confetti e número com metalização degradam em JPG) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F471-anniversary-{cliente-hash}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone no CTA
- QR code do cupom
- Logo da marca em miniatura
- Termos legais ("*cupom válido uma vez, não acumulativo")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Confetti exagerado:** formato vira "festa infantil" se confetti cobre >30% da imagem. Manter discreto e elegante — 40% opacidade máximo, distribuição orgânica.
2. **Cupom idêntico ao de aquisição:** se o aniversário ofere o mesmo desconto de lookalike cold, perde o caráter celebrativo. Deve ser 15-30% mais generoso que a oferta padrão.
3. **Data errada ou ausente:** formato depende da especificidade do "24/04/2025". Se a data não aparece, vira ad de desconto genérico — perde 60% da ressonância emocional.
