---
id: F414
template_version: 2.0
name: Empreendedorismo / MEI
category: B2B & Serviços
subcategory: Pequeno Empreendedor BR
industry: multi
ad_type: static
angles:
- aspiracional
- identificacao
- autoridade
- brasilidade
funnel_stages:
- tofu
- mofu
funnel_stage_primary: bofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- conversao-direta
- reposicionamento
- nicho-mei
avoid_for:
- premium-luxo
- b2b-enterprise-grande
- brand-global
event_tags:
- dia-do-empreendedor
- sebrae-week
- lancamento-mei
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
    reason: Native — foto posada de pessoa não parece editorial
  - id: taboola_midarticle
    reason: Native — CTA comercial direto reprovado
  - id: yt_masthead
    reason: 16:9 não enquadra rosto + props do MEI
  - id: gdn_leaderboard
    reason: 728x90 sem espaço para rosto + headline
  - id: gdn_mobile_banner
    reason: 320x50 corta todo o contexto MEI
  - id: fb_right_column
    reason: Low-res apaga expressão do rosto
template_color_defaults:
  BG_PRIMARY: '#FAF7F2'
  TEXT_PRIMARY: '#1A1A2E'
  BADGE_BG: '#FBBF24'
  ACCENT: '#10B981'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
  BADGE_TEXT: '#000000'
---

# Empreendedorismo / MEI

Anúncio estático que posiciona produto/serviço para o microempreendedor individual brasileiro — rosto real em ambiente de trabalho (carrinho de comida, salão, home office, oficina), headline aspiracional + solução prática. Usar para produtos B2B de pequeno ticket voltados ao MEI.

## Psicologia

- **Identificação profissional:** MEI brasileiro se reconhece em cenário cotidiano (não em escritório corporativo) — contexto visual familiar reduz barreira "isso não é pra mim".
- **Autoridade + prova silenciosa:** pessoa sorrindo no próprio negócio = status de "deu certo", ativa imitação social sem precisar escrever testemunho.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white quente #FAF7F2 ou cena real (não fundo chapado)
- Heading principal: azul-trabalho #1A1A2E
- Destaque/número CNPJ/benefício: verde-dinheiro #10B981
- CTA: coral ação #E94560
- Badge "MEI-friendly": amarelo #FBBF24 com texto preto

**Tipografia:**
- Headline: Montserrat Bold caixa mista, 40-48pt
- Número/estatística: Montserrat Black, 64-80pt
- Corpo: Inter Regular 20pt
- CTA: Montserrat Bold 22pt caixa alta

**Iluminação do rosto/cena:** luz natural de janela à 45° à esquerda, suave e quente. Sem iluminação de estúdio — deve parecer foto real do dia a dia. Ambiente: carrinho de cachorro-quente, salão de manicure, oficina, confeitaria, home office com prateleira de produtos.

**Sombras:** naturais da cena. Se adicionar card de headline sobreposto, drop shadow sutil (angle 45°, blur 16px, opacidade 15%).

**Fundo:** cena real bokeh leve (f/2.8 feel), NÃO fundo vazio. Cenário brasileiro identificável.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Lado direito 55%: foto do MEI sorrindo em seu ambiente de trabalho (segurando produto, atendendo cliente)
2. Lado esquerdo 45%: painel creme com headline grande "DE MEI PARA MEI" ou similar
3. Abaixo do headline: bullet de 3 benefícios com ícones pequenos
4. Badge amarelo "MEI-friendly" top-left com rotação -5°
5. CTA coral na base do painel esquerdo
6. Logo discreto bottom-right sobre a foto

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-55%: foto do MEI em ambiente real, enquadramento peito+ambiente
- 55-65%: headline sobreposta em faixa creme semi-transparente
- 65-78%: 3 bullets de benefício empilhados
- 78-88%: CTA coral
- 88-100%: logo + CNPJ/selo

**16:9:** NÃO SUPORTADO. Formato wide descontextualiza a cena do MEI (perde o ambiente). Usar F418 (wide testemunho B2B) se precisar horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an authentic Brazilian MEI entrepreneur ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Right 55% of frame: photorealistic portrait of a Brazilian small-business entrepreneur ({ENTREPRENEUR_PROFILE}) smiling naturally in their actual work environment ({WORK_ENVIRONMENT}), warm natural window light from left at 45 degrees, soft bokeh background at f/2.8 aperture feel, authentic candid feel (not staged studio), holding {PROP_ITEM}
- Left 45% panel: {BG_PRIMARY} solid background with subtle 2% paper grain
- Top of left panel: headline "{HEADLINE_PT}" in {TEXT_PRIMARY}, Montserrat Bold, 2-3 lines, left-aligned
- Top-left corner of frame: {BADGE_BG} badge with black bold text "{BADGE_TEXT}" rotated -5 degrees, small circular or pill shape
- Middle of left panel: three bullet benefits, each with a small flat line-icon in money-{ACCENT} followed by short text in Inter Regular navy
- Bottom of left panel: {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}", clean typography only, no icon inside button
- Bottom-right corner (over the photo): small {BRAND_NAME} logo in white with subtle drop shadow

STYLE:
- Documentary-style portrait photography, Brazilian small-business authentic, not corporate
- All text elements use solid flat colors with correct spelling mandatory
- Entrepreneur looks proud but approachable, working-class aspirational
- Warm, inviting color grade (slight orange in highlights, clean shadows)
- Mobile-first readability
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Entrepreneur face and expression
2. Headline on left panel
3. MEI-friendly yellow badge
4. CTA button
5. Three bullet benefits
6. Logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top-middle (10-55%): portrait of Brazilian MEI entrepreneur in work environment, chest-up framing
- Middle (55-65%): semi-transparent cream #FAF7F2 band with headline "{HEADLINE_PT}" in navy
- Below headline (65-78%): three bullet benefits with green icons, stacked vertically
- Lower (78-88%): coral CTA button full-width
- Bottom (90%+): {BRAND_NAME} logo + optional CNPJ/seal text

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita B2B"` |
| `ENTREPRENEUR_PROFILE` | sim | — | `"Brazilian woman, 40s, wearing apron, in her açaí shop"` |
| `WORK_ENVIRONMENT` | sim | — | `"small açaí shop with fruit bowls and colorful menu board in background"` |
| `PROP_ITEM` | sim | — | `"a customer's order cup and a notepad"` |
| `HEADLINE_PT` | sim | — | `"FEITO POR MEI.\nPARA MEI COMO VOCÊ."` |
| `BADGE_TEXT` | sim | `"MEI-FRIENDLY"` | `"MEI-FRIENDLY"` / `"SEM CNPJ? TUDO BEM"` |
| `PRODUCT_CATEGORY` | sim | — | `"b2b-service"` (b2b-service/health/tech/finance/logistics) |
| `PRODUCT_STYLE` | sim | — | `"accessible"` (accessible/premium/playful) |
| `TONE` | sim | `"aspirational-authentic"` | `"aspirational-authentic"` / `"direct"` / `"warm"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `BENEFIT_1` | sim | — | `"Sem mensalidade escondida"` |
| `BENEFIT_2` | sim | — | `"Cadastro em 5 minutos"` |
| `BENEFIT_3` | sim | — | `"Suporte por WhatsApp"` |
| `CTA_TEXT` | não | `"COMEÇAR AGORA"` | `"QUERO TESTAR GRÁTIS"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (identificação):**
```
Você tem CNPJ MEI e quer faturar mais sem complicar a vida?

A Douravita abriu o programa de revenda pra MEI:
✅ Sem estoque mínimo
✅ Margem até 40%
✅ Suporte 100% pelo WhatsApp

Cadastro em 5 minutos. Clica em "Saiba mais".
```

**Primary Text — Variação B (aspiracional):**
```
Quem começou como MEI já sabe: crescer depende de ter fornecedor que entende.

A gente sabe. Por isso o programa Douravita B2B foi desenhado por MEI, pra MEI.

Sem pegadinha. Cadastra e faz seu primeiro pedido hoje.
```

**Primary Text — Variação C (direto):**
```
CNPJ MEI ativo? Então você já pode revender Douravita.

Margem boa, frete subsidiado, suporte humano.
Sem reunião, sem proposta comercial. Cadastra e pronto.
```

**Título do anúncio (headline):**
- A: `Douravita B2B para MEI`
- B: `Revenda com margem de 40%`
- C: `Programa MEI Douravita`

## Variações A/B do Formato

1. **V1 — Rosto masculino nicho serviço:** mesma estrutura, foto de entregador de moto / motorista app / eletricista. Melhor para produtos financeiros e ferramentas.
2. **V2 — Split 50/50 com depoimento:** foto à esquerda + citação grande à direita entre aspas ("Aumentei 40% meu faturamento em 3 meses"). Melhor CTR em audiência cold.
3. **V3 — Grid de 3 MEIs:** três fotos pequenas em linha (manicure + confeiteiro + eletricista) + headline central. Mostra diversidade de nichos atendidos.

## Compliance (BR)

- **CDC + CFP:** se prometer ganho financeiro, adicione disclaimer "resultado não garantido, varia por esforço/região" em pós-processamento.
- **Meta Ads:** política de trabalho/emprego é sensível — evite "ganhe R$ X por mês" na imagem; prefira "margem até X%" ou "faturamento adicional".
- **Produto saúde (Douravita):** não prometer cura/eficácia na imagem do programa B2B — focar em oportunidade comercial, não em efeito do produto.

## Export Specs

- Formato: PNG (texto) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F414-{programa-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Ícones dos bullets de benefício (modelo gera inconsistente)
- QR code para cadastro
- Logo da marca em miniatura
- Disclaimer legal ("resultados variam")
- URL / short link
- Selos regulatórios (ANVISA para saúde, ABNT)

## Erros Comuns

1. **Foto de estúdio corporativa:** ambiente "empresário bem sucedido" desidentifica MEI real. Manter cenário autêntico e bagunçado ok.
2. **Headline em "você":** MEI responde melhor a "pra MEI" / "de MEI pra MEI" do que "para empreendedores" — vocabulário específico gera identificação.
3. **CTA institucional ("Fale com consultor"):** MEI não tem tempo pra reunião. CTA precisa ser self-service ("Cadastrar agora", "Começar").
