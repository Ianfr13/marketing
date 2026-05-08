---
id: F437
template_version: 2.0
name: Upgrade / Trade-In Program
category: Launches & Crowdfunding
subcategory: Upgrade & Trade-In
industry: multi
ad_type: static
angles:
- upgrade
- troca-por-novo
- sustentabilidade
- economia-nova-versao
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- upsell-base-existente
- retention
- launch-nova-versao
- winback
avoid_for:
- cold-audience
- primeira-compra
- commodity-barato
event_tags:
- launch
- upgrade
- trade-in
- version-release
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
    reason: Native — comparação old→new com preço viola diretriz editorial
  - id: taboola_feed_square
    reason: Native — tag UPGRADE parece promo retail
  - id: taboola_midarticle
    reason: Native — trade-in parece agressivo em contexto editorial
  - id: yt_masthead
    reason: Wide comprime old→new e quebra hierarquia da seta
  - id: gdn_leaderboard
    reason: 728x90 — comparação lado-a-lado não lê
  - id: gdn_mobile_banner
    reason: 320x50 — idem
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res perde diferenciação visual entre versões
template_color_defaults:
  BG_PRIMARY: '#F4F4F5'
  BG_SECONDARY: '#E5E7EB'
  BG_PRIMARY_2: '#1E40AF'
  BG_SECONDARY_2: '#065F46'
  ACCENT: '#6B7280'
  ACCENT_2: '#10B981'
  ACCENT_3: '#3B82F6'
  ACCENT_4: '#0A0A0A'
  BORDER: '#10B981'
  BORDER_2: '#3B82F6'
  ACCENT_5: '#F59E0B'
  CTA_BG: '#111111'
  CTA_TEXT: '#FFFFFF'
---

# Upgrade / Trade-In Program

Anúncio estático que mostra a versão antiga do produto ao lado (ou transformando-se em) a nova versão, com proposta de upgrade ou troca. Seta/transição visual indicando evolução, oferta de crédito/desconto pela troca. Usar para lançamento de nova versão, retenção de base existente, winback de churn e posicionamento sustentável.

## Psicologia

- **Compromisso + consistência:** quem já comprou tende a continuar no ecossistema — o custo de sair é maior que o custo de upgrade (sunk cost + familiaridade).
- **Aversão à perda + ganho de status:** mostrar a versão antiga ao lado da nova dispara desejo de não ficar para trás; "trade-in" remove a fricção de "desperdiçar" o que já tem.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white limpo (#F4F4F5) ou cinza frio (#E5E7EB)
- Versão antiga: tons dessaturados / cinza-azulado levemente esmaecidos
- Versão nova: cores vivas e saturadas, com rim light acentuado
- Seta de transição: verde (#10B981) ou azul elétrico (#3B82F6)
- Tag "UPGRADE" / "TROCA": azul (#1E40AF) ou verde (#065F46)
- Crédito de troca destacado: amarelo (#F59E0B) ou laranja
- CTA: preto sólido (#111111)

**Tipografia:**
- Tag "UPGRADE": DM Mono Bold uppercase letter-spacing +200
- "DA VERSÃO X" / "PARA A VERSÃO Y": Inter SemiBold uppercase
- Crédito destacado ("R$ 30 DE CRÉDITO"): Montserrat Black grande
- Benefícios: Inter Medium
- CTA: Inter SemiBold uppercase

**Iluminação:** versão antiga com key light neutro e levemente dessaturado; versão nova com key light mais contrastado + rim light colorido (azul ou verde) para "brilhar" visualmente. Drop shadows: ambas com ângulo 30°, mas nova tem shadow mais longa e definida (transferência de peso/presença).

**Fundo:** off-white ou cinza frio, limpo, noise 3%. Opcional: leve linha ou gradiente dividindo as duas metades visualmente (antigo | novo).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Tag "UPGRADE" ou "TROCA POR NOVO" no topo, faixa fina azul ou verde
2. Layout split horizontal — metade esquerda com versão antiga (dessaturada, label "VERSÃO [ANO]"), metade direita com versão nova (saturada, label "NOVA [ANO]")
3. Seta grossa no centro conectando as duas versões, em verde ou azul
4. Acima da seta, crédito de troca em destaque ("R$ 30 DE CRÉDITO NA TROCA") em amarelo
5. Abaixo: 3 diferenças em lista curta (tipo "🔺 +10% pureza  🔺 Novo shaker  🔺 Embalagem reciclável")
6. CTA retangular preto na base ("TROCAR AGORA")
7. Bottom strip: "envie sua embalagem, receba o crédito"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-12%: tag UPGRADE
- 12-42%: versão antiga (topo) com label "VERSÃO ANTIGA"
- 42-50%: seta vertical descendente + crédito em destaque
- 50-80%: versão nova (baixo) com label "VERSÃO NOVA"
- 80-88%: benefícios curtos
- 88-95%: CTA
- 95-100%: instrução de envio

**16:9:** NÃO SUPORTADO. Wide comprime o transitional gap entre old→new. Para placement wide, usar F121 com variação de nova versão.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean Upgrade / Trade-In Program ad in {ASPECT_RATIO} aspect ratio showing the evolution from {OLD_VERSION_NAME} to {NEW_VERSION_NAME}.

COMPOSITION (horizontal layout):
- Background: clean {BG_PRIMARY} or {BG_SECONDARY} with subtle 3% noise, optional thin vertical divider line or gentle gradient separating left and right halves
- Top 8%: thin centered bar with "UPGRADE" or "TROCA POR NOVO" in DM Mono Bold uppercase letter-spacing +200, color {BG_PRIMARY_2} or {BG_SECONDARY_2}, white text
- Left half 10-65% width, 15-70% height: {OLD_PRODUCT_VISUAL} presented cleanly, slightly desaturated (80% saturation), neutral lighting, soft drop shadow at 30 degrees, label below in Inter SemiBold uppercase "VERSÃO {OLD_YEAR}" in {ACCENT}
- Right half 35-90% width, 15-70% height: {NEW_PRODUCT_VISUAL} presented with full saturation, brighter key light, a {ACCENT_2} or {ACCENT_3} rim light on the right edge, longer more defined drop shadow, label below "NOVA {NEW_YEAR}" in Inter SemiBold uppercase dark graphite {ACCENT_4}
- Center 45-55%: bold arrow in {BORDER} or {BORDER_2} pointing from old to new, 15-20% of image width, thick solid stroke with soft glow
- Just above the arrow 32-42%: credit callout "{TRADE_CREDIT_TEXT}" (e.g. "R$ 30 DE CRÉDITO NA TROCA") in Montserrat Black uppercase, {ACCENT_5}, centered
- Middle-lower 70-82%: three upgrade differences in a horizontal row, each prefixed with a small upward red triangle marker: "▲ {UPGRADE_1}  ▲ {UPGRADE_2}  ▲ {UPGRADE_3}"
- Bottom 8%: solid rectangular CTA button in {CTA_BG}, white text "{CTA_TEXT}"
- Very bottom: tiny line "{TRADE_INSTRUCTION}" (e.g. "envie a embalagem, receba o crédito")

STYLE:
- Clean product-comparison aesthetic — confident, transparent, not promotional
- Old version must look intentionally aged but respected (not broken or ugly)
- New version must look fresh with subtle premium cues (rim light, longer shadow)
- All text in solid flat colors, correct spelling mandatory
- Scroll-stopping: arrow and credit callout readable at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. New version (right side)
2. Arrow with credit callout
3. Old version (left side)
4. UPGRADE tag
5. Differences list
6. CTA button
7. Trade instruction (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 0-12%: UPGRADE tag centered
- 12-42%: old version centered, desaturated, with VERSÃO {OLD_YEAR} label below
- 42-50%: vertical arrow pointing down with "{TRADE_CREDIT_TEXT}" callout overlay
- 50-80%: new version centered, saturated with rim light, NOVA {NEW_YEAR} label below
- 80-88%: three upgrade differences stacked vertically
- 88-95%: CTA button full-width
- 95-100%: trade instruction line

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"clean-modern"` | `"clean-modern"` / `"minimalist"` |
| `OLD_VERSION_NAME` | sim | — | `"Creatina Douravita 2024"` |
| `NEW_VERSION_NAME` | sim | — | `"Creatina Douravita 2026"` |
| `OLD_PRODUCT_VISUAL` | sim | — | `"black creatine jar with 2024 label design, slightly older aesthetic"` |
| `NEW_PRODUCT_VISUAL` | sim | — | `"matte-black creatine jar with new 2026 gold foil label, cleaner design"` |
| `OLD_YEAR` | sim | — | `"2024"` |
| `NEW_YEAR` | sim | — | `"2026"` |
| `TRADE_CREDIT_TEXT` | sim | — | `"R$ 30 DE CRÉDITO NA TROCA"` |
| `UPGRADE_1` | sim | — | `"+10% pureza"` |
| `UPGRADE_2` | sim | — | `"Nova embalagem"` |
| `UPGRADE_3` | sim | — | `"Reciclável"` |
| `CTA_TEXT` | sim | `"TROCAR AGORA"` | `"QUERO O UPGRADE"` |
| `TRADE_INSTRUCTION` | sim | — | `"envie sua embalagem antiga, receba o crédito"` |
| `TONE` | sim | `"transparent-upgrade"` | `"transparent-upgrade"` / `"sustainable-warm"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (upgrade claro):**
```
Programa de Upgrade Douravita — agora com novo lote 2026.

Como funciona:
1. Você compra a nova Creatina 2026
2. Envia a embalagem antiga pelos Correios (ou nossa coleta)
3. Recebe R$ 30 de crédito na próxima compra

Novo lote traz +15% de pureza e embalagem reciclável.
```

**Primary Text — Variação B (sustentabilidade):**
```
Toda embalagem tem uma segunda vida — se ela voltar pra gente.

Envia sua lata vazia da Creatina Douravita antiga → ganha R$ 30 + garante a nova fórmula 2026.

Menos lixo, mais fórmula premium.
```

**Primary Text — Variação C (lealdade):**
```
Pra quem já é cliente: a 2026 chegou.

Trocando a embalagem antiga, você paga menos e ainda leva o shaker de brinde.

É o nosso jeito de agradecer por você ter vindo antes.
```

**Título do anúncio (headline):**
- A: `Upgrade Douravita 2026`
- B: `Troca antiga → nova com R$ 30`
- C: `Nova fórmula, mesmo preço (pra você)`

## Variações A/B do Formato

1. **V1 — Morph Animation Still:** em vez de split, mostrar a versão antiga "virando" a nova em frame único — transição com sfumato/fade diagonal. Mais cinemático, bom para Reels cover.
2. **V2 — Before/After Ingredientes:** focar na diferença da fórmula (pureza, ingredientes novos) com visual de ingrediente em vez de embalagem. Mais adequado se o upgrade for de conteúdo, não de design.
3. **V3 — Programa Multi-Troca:** ampliar para mostrar múltiplas embalagens antigas (de várias compras recorrentes) virando crédito acumulado. Incentiva fidelização longa.

## Compliance (BR)

- **CDC + Art. 37:** crédito de troca precisa ter regras claras e acessíveis (valor, validade, aplicável a quê). Publicar no rodapé ou landing.
- **Meta Ads:** política de troca deve estar descrita no site/lading — ads que prometem crédito sem explicar termos podem ser reprovados.
- **ANVISA (suplemento Douravita):** devolução de embalagem em programa próprio é aceitável; não misturar embalagens entre consumidores por controle sanitário.

## Export Specs

- Formato: PNG (preserva saturação diferenciada entre versões) ou JPG 92% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F437-{produto-slug}-upgrade-{new-year}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code
- Logo pequeno da marca (rodapé)
- Legal fine print ("*regras do programa em site/upgrade")
- URL / short link
- Selo de sustentabilidade/reciclagem
- Instrução de envio via transportadora

## Erros Comuns

1. **Versão antiga feia/depreciada:** se a embalagem antiga parece "ruim", ofende quem já comprou. Manter respeito — "boa antes, melhor agora".
2. **Crédito pequeno:** R$ 5-10 de crédito não move a agulha. Crédito precisa ser 15-25% do preço novo para gerar ação.
3. **Processo complicado de troca:** se a instrução é confusa ("envie, aguarde análise, receba código por email"), o programa morre. Fluxo de 1-2 passos.
