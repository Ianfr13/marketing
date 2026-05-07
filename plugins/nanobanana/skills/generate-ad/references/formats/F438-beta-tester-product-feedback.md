---
id: F438
template_version: 2.0
name: Beta Tester / Product Feedback
category: Launches & Crowdfunding
subcategory: Beta & Co-Creation
industry: multi
ad_type: static
angles:
- co-criacao
- exclusividade
- participacao
- feedback-loop
funnel_stages:
- tofu
- mofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- community-building
- pre-launch
- loyalty-activation
avoid_for:
- cold-audience-impulse
- flash-sale
- commodity
event_tags:
- launch
- beta
- co-creation
- closed-test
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
    reason: Native — tag BETA parece promoção de tech startup
  - id: taboola_feed_square
    reason: Native — overlay de formulário parece lead-gen
  - id: taboola_midarticle
    reason: Native — convite para teste viola diretriz editorial
  - id: yt_masthead
    reason: Vertical-first, wide corta o produto + formulário
  - id: gdn_leaderboard
    reason: 728x90 — tag BETA + produto + CTA não lêem
  - id: gdn_mobile_banner
    reason: 320x50 — idem
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res perde tag BETA e instruções de inscrição
  - id: fb_marketplace
    reason: Marketplace espera ativo comercial concluído, não beta
template_color_defaults:
  BG_PRIMARY: '#F9FAFB'
  BG_SECONDARY: '#0F172A'
  BG_PRIMARY_2: '#1D4ED8'
  BG_SECONDARY_2: '#10B981'
  TEXT_PRIMARY: '#0F172A'
  TEXT_MUTED: '#9CA3AF'
  CTA_BG: '#111111'
  CTA_TEXT: '#1D4ED8'
---

# Beta Tester / Product Feedback

Anúncio estático convidando a audiência a participar de um programa de testes beta de um novo produto, com vagas limitadas e contrapartida (desconto vitalício, edição gratuita, crédito). Estética de lab/tech com tag "BETA" visível e formulário/CTA de candidatura. Usar para validação de produto, geração de insights pré-lançamento e construção de comunidade early adopter.

## Psicologia

- **Sensação de influência + identidade de pioneiro:** ser beta tester confere status de insider e ativa o desejo de "moldar o produto" — mais engajamento que uma compra comum.
- **Escassez de vaga + reciprocidade:** "apenas 50 testers" + "em troca da sua opinião, você recebe X" combina escassez e troca justa — alta taxa de candidatura qualificada.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white laboratorial (#F9FAFB) ou preto tech (#0F172A)
- Tag "BETA": azul elétrico (#1D4ED8) ou verde terminal (#10B981)
- Elementos de interface (checkboxes, inputs, linhas técnicas): cinza #9CA3AF
- Texto principal: preto grafite (#0F172A) ou branco
- Acento "VAGAS LIMITADAS": âmbar (#F59E0B) ou vermelho sutil (#DC2626)
- Produto com iluminação técnica/laboratorial
- CTA: preto sólido (#111111) ou azul

**Tipografia:**
- Tag "BETA" / "CLOSED TEST": JetBrains Mono Bold uppercase, fundo contrastado
- Headline: Inter SemiBold — tom convidativo, não imperativo
- "Você ganha:" / benefícios: Inter Medium
- Micro-texto de instruções e vagas: DM Mono Medium
- CTA: Inter SemiBold uppercase

**Iluminação:** luz técnica suave, tipo laboratório limpo ou estúdio editorial — key light a 45° com fill suave, sombra curta e precisa. Produto iluminado como hero, mas com elementos técnicos sobrepostos (linhas de medição, coordenadas, labels de componentes) simulando análise.

**Fundo:** off-white ou navy-black tech, grid sutil 5% opacity (linhas finas a cada 40px) como pano de fundo técnico. Grão 3%. Opcional: pequenos elementos gráficos tipo callout (linhas finas apontando para partes do produto com labels).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Tag "BETA — ACESSO FECHADO" no topo em faixa azul/verde com monospace
2. Produto hero centro-esquerda (45% da largura) com callouts técnicos sobre características ("99,9% pura", "novo formato", "sabor neutro") em linhas finas cinza
3. Headline no centro-direita: "Seja um dos 50 primeiros a testar a nova Creatina Douravita"
4. Abaixo da headline: "Você ganha:" + 3 bullets benefícios em linhas com check minimalista
5. Caixa simulada de "cadastro" com 2-3 campos (email, nome, instagram) — visual de formulário em linha fina
6. CTA retangular na base ("CANDIDATAR-SE AO TESTE")
7. Rodapé: "50 / 500 candidatos inscritos • seleção em 7 dias"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-12%: tag BETA
- 12-45%: produto hero centralizado com callouts técnicos ao redor
- 45-55%: headline
- 55-70%: lista de benefícios (você ganha)
- 70-85%: formulário visual simplificado
- 85-92%: CTA
- 92-100%: contador de candidatos

**16:9:** NÃO SUPORTADO. Layout exige hierarquia vertical com produto + formulário. Para placement wide, usar F121 ou F434.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a lab/tech-aesthetic Beta Tester recruitment ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, with the visual language of a closed product test invitation.

COMPOSITION (horizontal layout):
- Background: {BACKGROUND_TONE} (clean {BG_PRIMARY} OR deep tech {BG_SECONDARY}) with subtle 5% opacity technical grid (thin lines every 40px), 3% film grain
- Top 8%: thin solid bar in electric {BG_PRIMARY_2} or terminal {BG_SECONDARY_2} with "BETA — ACESSO FECHADO" in JetBrains Mono Bold uppercase, white text, letter-spacing +100
- Left 10-55% width, 15-70% height: photorealistic hero of {PRODUCT_HERO_VISUAL} with clean editorial-technical lighting (45 degrees key from upper-left, soft fill, short precise drop shadow), accompanied by 2-3 thin gray technical callout lines pointing to features, each with tiny DM Mono labels like "{FEATURE_LABEL_1}", "{FEATURE_LABEL_2}"
- Right 55-90% width, 20-60% height: stacked text block —
  - Headline "{HEADLINE}" in Inter SemiBold, dark graphite {TEXT_PRIMARY} or white, inviting tone
  - Small subhead "Você ganha:" in DM Mono uppercase
  - Three benefit lines with minimalist check marks: "✓ {BENEFIT_1}", "✓ {BENEFIT_2}", "✓ {BENEFIT_3}"
- Bottom middle 60-80%: simulated minimalist form visual — two or three thin outlined rectangles labeled "email", "nome", "@instagram" in Inter Regular {TEXT_MUTED}, representing application fields (not functional, just visual cue)
- Bottom 8%: solid rectangular CTA button in {CTA_BG} or {CTA_TEXT}, white text "{CTA_TEXT}"
- Very bottom: tiny mono line "{CANDIDATE_COUNTER}" (e.g. "87 / 500 candidatos inscritos • seleção em 7 dias")

STYLE:
- Lab / closed-test aesthetic — feels like a private invitation, not a public promo
- Technical callouts subtle, adding credibility not clutter
- Product looks clinically photographed, editorial polish
- All text in solid flat colors, correct spelling mandatory
- Typography hierarchy: headline > product > benefits > form cue > CTA
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Product hero with callouts
3. BETA tag
4. Benefits list
5. CTA button
6. Form cue visual
7. Candidate counter (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 0-12%: BETA tag centered
- 12-45%: product hero centered with technical callouts around
- 45-55%: headline centered
- 55-70%: benefits list stacked vertically
- 70-85%: simplified form cue (2 fields max)
- 85-92%: CTA button full-width
- 92-100%: candidate counter line

Everything else (palette, grid, callouts, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 2026 Beta"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black creatine jar prototype with BETA sticker on lid, new 2026 label still in development, clean studio shot"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"tech-lab"` | `"tech-lab"` / `"editorial-clinical"` |
| `FEATURE_LABEL_1` | sim | — | `"99,9% pureza"` |
| `FEATURE_LABEL_2` | sim | — | `"novo sabor"` |
| `HEADLINE` | sim | — | `"Seja um dos 50 primeiros a testar."` |
| `BENEFIT_1` | sim | — | `"3 potes grátis"` |
| `BENEFIT_2` | sim | — | `"Crédito de R$ 100 na loja"` |
| `BENEFIT_3` | sim | — | `"Nome na embalagem final"` |
| `BACKGROUND_TONE` | sim | `"off-white"` | `"off-white"` / `"deep-navy"` |
| `CTA_TEXT` | sim | `"CANDIDATAR-SE"` | `"QUERO TESTAR"` |
| `CANDIDATE_COUNTER` | sim | — | `"87 / 500 candidatos • seleção em 7 dias"` |
| `TONE` | sim | `"clinical-invitation"` | `"clinical-invitation"` / `"insider-warm"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (convite exclusivo):**
```
Estamos abrindo 50 vagas pro teste fechado da Creatina Douravita 2026.

Em troca da sua opinião honesta, você recebe:
✓ 3 potes gratuitos em casa
✓ R$ 100 de crédito na loja
✓ Seu nome impresso no lote final de lançamento

500 candidatos já se inscreveram. Vagas selecionadas em 7 dias.
```

**Primary Text — Variação B (co-criação):**
```
Antes da 2026 entrar em produção, queremos ouvir quem usa nossa creatina há pelo menos 3 meses.

50 pessoas vão testar a nova fórmula, reportar resultados e ajudar a ajustar antes do lançamento público.

Quem se inscreve? Link no perfil.
```

**Primary Text — Variação C (direta):**
```
Teste fechado. 50 vagas. 3 potes grátis.

Se você já usa Creatina Douravita, inscreva-se. É rápido, e sua opinião vira a próxima fórmula.
```

**Título do anúncio (headline):**
- A: `Beta Tester Douravita 2026`
- B: `50 vagas pra testar a nova fórmula`
- C: `Teste grátis + seu nome na embalagem`

## Variações A/B do Formato

1. **V1 — Estética Terminal/Console:** trocar paleta para preto com texto verde fosforescente (#00FF66), tipografia toda mono, elementos de ASCII art. Ultra-tech, bom para audiência gamer/developer.
2. **V2 — Clipboard Clinical:** substituir fundo por prancheta branca com formulário impresso real, produto apoiado sobre clipboard. Estética de laboratório clínico, transfere confiança científica.
3. **V3 — Antes/Depois do Feedback:** mostrar o lote de protótipo à esquerda e o lote final à direita com label "versão ajustada pelos beta testers". Demonstra que o feedback será realmente usado.

## Compliance (BR)

- **CDC + Art. 37:** "3 potes grátis" em troca de teste é promessa vinculante — precisa cumprir com todos os selecionados. Publicar regras em landing.
- **Meta Ads:** recrutamento de teste com contrapartida material precisa de termo de consentimento. Incluir link para regulamento no copy do post.
- **ANVISA (suplemento Douravita):** beta com produto em desenvolvimento NÃO pode ser distribuído sem registro sanitário do produto. Se o lote ainda não tem ANVISA, o teste precisa ser consumo orientado com cláusula de pesquisa — consultar jurídico antes.

## Export Specs

- Formato: PNG (preserva grid técnico e tipografia mono) ou JPG 92% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F438-{produto-slug}-beta-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code de formulário
- Logo pequeno da marca (rodapé)
- Legal fine print ("*regulamento completo em site/beta")
- URL / short link
- Timestamp de deadline de inscrição
- Selos regulatórios (ANVISA) — apenas se produto final tiver registro

## Erros Comuns

1. **Promessa genérica de "desconto vitalício":** sem limite claro vira risco legal e financeiro. Usar contrapartida concreta e limitada ("3 potes", "R$ 100", "nome impresso").
2. **Produto com embalagem final já definida:** se o produto parece pronto, a audiência não entende por que "testar". Manter estética de protótipo/beta visível (sticker BETA, callouts).
3. **Sem critério de seleção:** se qualquer um entra, parece lead-gen disfarçado. Comunicar critério ("3+ meses usando", "preenche formulário com histórico") para qualificar.
