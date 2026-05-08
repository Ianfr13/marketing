---
id: C62
template_version: 2.0
name: Comparison / Versus Carousel
category: E-Commerce & DTC
subcategory: Comparison Carousel
industry: multi
ad_type: carousel
angles:
- comparison
- differentiation
- versus
- ancoragem
- superiority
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
- conversao-direta
- retargeting
- diferenciacao-concorrente
- consideracao
avoid_for:
- cold-audience
- brand-awareness-puro
- premium-luxo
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
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  unsupported:
  - id: ig_stories
    reason: Carousel nativo não existe em Stories
  - id: ig_reels_cover
    reason: Reels é vídeo
  - id: fb_stories
    reason: Idem IG Stories
  - id: ig_explore
    reason: Explore prioriza imagem única e Reels
  - id: fb_marketplace
    reason: Marketplace aceita apenas imagem única
  - id: yt_shorts_cover
    reason: Shorts é vídeo vertical
  - id: yt_masthead
    reason: Formato 16:9 wide não comporta sequência
  - id: taboola_feed_thumbnail
    reason: Native single-image não aceita carousel; native proíbe comparação direta com concorrente
  - id: gdn_leaderboard
    reason: Banners estáticos, não suportam swipe
  - id: gdn_mobile_banner
    reason: Idem GDN
template_color_defaults:
  BG_PRIMARY: '#1A1A2E'
  ACCENT: '#E94560'
  TEXT_PRIMARY: '#FCD34D'
---

# Comparison / Versus Carousel

Carrossel de comparação lado-a-lado — cada slide destrincha uma dimensão (pureza, preço, dose, origem) entre o produto da marca e a "alternativa genérica" (categoria, não concorrente nomeado, para evitar guerra de marcas). Fecha a objeção "por que o seu é diferente?" transformando comparação em prova visual.

## Psicologia

- **Ancoragem por contraste:** o cérebro não avalia valor absoluto — avalia por comparação. Mostrar lado-a-lado ativa a "contrast principle" (Cialdini) e faz a opção premium parecer óbvia mesmo com preço 2x maior.
- **Redução do custo cognitivo:** consumidor em MOFU está comparando 3-5 marcas na cabeça. Dar a comparação pronta elimina trabalho mental — e o formato que elimina fricção vence a decisão.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: off-white (#F8F9FA)
- Coluna da marca (vencedora): verde-confiança (#10B981) para headers/acents, ou azul-marinho premium (#1A1A2E)
- Coluna alternativa/genérico: cinza médio (#9CA3AF) — leva frio, sem hostilidade
- Ícones ✓: verde (#10B981), ícones ✗: cinza grafite (#6B7280) — não vermelho agressivo (soa "hater")
- Headings: navy #1A1A2E
- CTA: coral-vermelho (#E94560)
- Slide capa/CTA: fundo navy #1A1A2E

**Tipografia:**
- Headline de capa: Montserrat Bold uppercase 48pt
- Header das colunas: Montserrat Bold 28pt (marca em verde, genérico em cinza)
- Dimensão comparada (nome do critério): Montserrat SemiBold 32pt navy uppercase
- Valores/texto das células: Inter SemiBold 22-26pt
- CTA: Montserrat Bold uppercase 24pt

**Iluminação/produto (quando presente):** estúdio clean, key light 45° topo-esquerda, difusa. Produtos comparados em mesma escala, mesmo ângulo, mesma iluminação — crucial para comparação "justa" (que parece justa, mas favorece visualmente o nosso).

**Sombra/destaque:** coluna da marca tem halo sutil verde (blur 60px, 12% opacidade) atrás do produto. Coluna genérica sem halo — diferença sutil que o olho capta sem notar.

**Fundo:** flat color com 3% grain. Linha divisória vertical entre colunas: traço fino cinza claro (#E5E7EB) 1px.

## Sequência de Slides

**Total: 7 slides (flexível 5-8).** Estrutura padrão Versus:

- **Slide 1 — Capa/Pergunta:** headline "{MARCA} VS GENÉRICO" + subtítulo "A diferença em 5 critérios" + ícones dos dois produtos lado-a-lado com "VS" central amarelo.
- **Slide 2 — Critério 1 (geralmente Pureza/Ingrediente):** layout split-screen, coluna esquerda "MARCA" verde com ✓ + valor, coluna direita "GENÉRICO" cinza com ✗ + valor.
- **Slide 3 — Critério 2 (Dose/Concentração):** mesma estrutura.
- **Slide 4 — Critério 3 (Origem/Fabricação):** mesma estrutura.
- **Slide 5 — Critério 4 (Certificações/Teste):** mesma estrutura.
- **Slide 6 — Critério 5 (Preço real/custo-benefício):** nesta slide inverter a expectativa — mostrar que apesar do preço maior, "custo por dose" é igual ou menor. Evita objeção de preço.
- **Slide 7 — CTA Final:** tabela-resumo (todos critérios em 2 colunas) + CTA + "a diferença está no detalhe".

Regras de honestidade:
- Nunca nomear concorrente. Usar "genérico", "padrão de mercado", "alternativa sem certificação".
- Valores comparados precisam ser verificáveis — se "99.9% pureza" vs "~90% típico do mercado", ter fonte.
- Evitar ✗ vermelho agressivo — cinza frio é mais elegante e passa melhor nos reviews do Meta.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de critério (2-6):
1. Header superior (10% altura): "CRITÉRIO {N}: {CRITERIO_NOME}" centralizado uppercase navy
2. Split vertical ao meio: linha divisória cinza clara 1px de cima a baixo
3. Coluna esquerda (48% largura) — MARCA:
   - Topo: "{MARCA_NAME}" em verde #10B981 uppercase 28pt
   - Meio: ícone/produto da marca (com halo verde sutil)
   - Base-topo: ícone ✓ verde circular 56px
   - Base: valor/texto "{MARCA_VALUE}" em navy Inter SemiBold 24pt
4. Coluna direita (48% largura) — GENÉRICO:
   - Topo: "GENÉRICO" em cinza uppercase 28pt
   - Meio: ícone/produto genérico (sem halo)
   - Base-topo: ícone ✗ cinza circular 56px
   - Base: valor/texto "{GENERICO_VALUE}" em cinza Inter SemiBold 24pt
5. Rodapé (8%): marca discreta + progress dots •••••

Slide capa (1): fundo navy, dois produtos lado-a-lado com "VS" circular amarelo no centro, headline acima, sub abaixo, seta.
Slide resumo/CTA (7): tabela 2 colunas com todos critérios + CTA + linha final.

**9:16:** NÃO SUPORTADO — carousel nativo só em Feed. Versus em Stories vira formato diferente (usar split screen single image).

**16:9:** NÃO SUPORTADO.

## Prompt Template Nano Banana Pro

**Contexto geral para TODOS os slides:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Consistent split-screen layout, green vs gray visual coding, editorial clean
- Style: fair comparison (not aggressive), correct spelling mandatory

### Slide 1 (Capa)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a Comparison/Versus carousel about {PRODUCT_NAME} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: {BG_PRIMARY} with radial gradient 15% lighter in center, 4% grain
- Top-center label "COMPARAÇÃO HONESTA" Inter Bold uppercase 20pt {ACCENT} letter-spacing +3
- Main headline "{COVER_HEADLINE}" white Montserrat Bold uppercase 52pt, max 2 lines
- Center split-screen: left half shows "{PRODUCT_VISUAL}" of branded product with subtle green halo, right half shows generic unbranded equivalent in dimmer lighting
- Between them: bright circular {TEXT_PRIMARY} disk 120px diameter with bold black "VS" text
- Bottom-center: "em {TOTAL_CRITERIA} critérios verificáveis" Inter SemiBold 22pt white 80%
- Bottom swipe indicator coral arrow "<—" with "deslize" caption
- Top-right slide counter "1/{TOTAL_SLIDES}" white 60%

STYLE: editorial comparison hero, fair and confident, Output text in {LANGUAGE}

LAYER PRIORITY:
1. VS central disk
2. Headline
3. Product visuals split
4. Criteria count line
5. Swipe indicator
```

### Slide 2-6 (Critério individual)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Comparison/Versus carousel about {PRODUCT_NAME} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: off-white #F8F9FA with 3% grain
- Top header strip (10% height): centered "CRITÉRIO {CRITERIO_NUMBER}: {CRITERIO_NAME}" in Montserrat Bold uppercase 30pt navy #1A1A2E
- Vertical thin divider line 1px gray #E5E7EB running center top-to-bottom
- Left column (48% width) — branded:
  - Top: "{BRAND_NAME}" header in green #10B981 Montserrat Bold uppercase 32pt
  - Middle: clean studio photograph of "{BRAND_PRODUCT_VISUAL}" with subtle green halo (60px blur, 12% green opacity behind)
  - Lower-middle: circular green #10B981 filled check mark icon 64px diameter, white checkmark inside
  - Bottom: value text "{BRAND_VALUE}" Inter SemiBold 26pt navy, max 3 lines, left-aligned
- Right column (48% width) — generic:
  - Top: "GENÉRICO" or "{GENERIC_LABEL}" header in gray #9CA3AF Montserrat Bold uppercase 32pt
  - Middle: clean studio photograph of "{GENERIC_PRODUCT_VISUAL}" with neutral dimmer lighting, no halo
  - Lower-middle: circular gray #6B7280 filled X icon 64px diameter, white X inside
  - Bottom: value text "{GENERIC_VALUE}" Inter SemiBold 26pt gray #6B7280, max 3 lines, left-aligned
- Footer (8%): "{BRAND_NAME}" Inter Regular 14pt bottom-left, progress dots •••••  bottom-right with {SLIDE_NUMBER} filled coral

STYLE: fair editorial comparison, equal product framing/lighting but subtle green advantage, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Criteria header
2. Brand column (product + check + value)
3. Generic column (product + X + value)
4. Divider line
5. Footer
```

### Slide Final (Resumo + CTA)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for Comparison/Versus carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: deep navy #1A1A2E with 4% grain, matches slide 1
- Top-center headline "{CTA_HEADLINE}" Montserrat Bold uppercase 48pt white, max 2 lines
- Middle: compact 2-column summary table showing {TOTAL_CRITERIA} rows — left column green checkmarks for brand, right column gray X for generic, each row labeled with criterion name in white
- Below table: rectangular coral #E94560 CTA button with white bold text "{CTA_TEXT}", 40% width, 8px rounded
- Below CTA: closing line "{CLOSING_LINE}" Inter SemiBold 22pt white 80%
- Bottom-left: "{BRAND_NAME}" Inter Regular 16pt white 70%

STYLE: bookend with cover, summary + conversion, Output text in {LANGUAGE}

LAYER PRIORITY:
1. CTA button
2. Summary table
3. Headline
4. Closing line
5. Brand mark
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `BRAND_NAME` | sim | — | `"DOURAVITA"` |
| `COVER_HEADLINE` | sim | — | `"DOURAVITA VS CREATINA GENÉRICA"` |
| `TOTAL_SLIDES` | sim | `"7"` | `"5"` / `"7"` / `"8"` |
| `TOTAL_CRITERIA` | sim | `"5"` | número de critérios comparados |
| `SLIDE_NUMBER` | sim | — | `"3"` |
| `CRITERIO_NUMBER` | sim | — | `"2"` |
| `CRITERIO_NAME` | sim | — | `"PUREZA"` / `"DOSE"` / `"ORIGEM"` / `"CERTIFICAÇÃO"` / `"CUSTO POR DOSE"` |
| `BRAND_PRODUCT_VISUAL` | sim | — | `"matte-black Douravita jar with gold label"` |
| `GENERIC_PRODUCT_VISUAL` | sim | — | `"plain white unbranded supplement jar, neutral"` |
| `BRAND_VALUE` | sim | — | `"99.9% puro, teste lab independente"` |
| `GENERIC_VALUE` | sim | — | `"~90% típico, sem certificação pública"` |
| `GENERIC_LABEL` | não | `"GENÉRICO"` | `"PADRÃO DE MERCADO"` / `"ALTERNATIVA"` |
| `PRODUCT_VISUAL` | sim | — | usado na capa — ambos produtos lado a lado |
| `CTA_HEADLINE` | sim | — | `"A DIFERENÇA ESTÁ NO DETALHE"` |
| `CTA_TEXT` | sim | `"ESCOLHER O MELHOR"` | `"QUERO A DOURAVITA"` |
| `CLOSING_LINE` | não | — | `"5 em 5 critérios. A escolha é sua."` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"confiante-justo"` | `"confiante-justo"` / `"direto"` / `"educativo"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (confrontação honesta):**
```
Por que a Douravita custa mais que a creatina da prateleira?

Spoiler: ela não custa mais. Ela custa certo.

Comparamos em 5 critérios verificáveis — pureza, dose, origem, certificação e custo REAL por dose.

👉 Deslize e veja a tabela
⚖️ Tudo verificável, nada de marketing
```

**Primary Text — Variação B (diferenciação):**
```
Toda creatina é igual?

Não. E a gente mostra o porquê em 5 slides — lado a lado, sem atacar ninguém.

Só dados verificáveis:
✅ Pureza
✅ Dose
✅ Origem
✅ Certificação
✅ Custo por dose real

Deslize. 👆
```

**Primary Text — Variação C (direto e forte):**
```
Pagar barato em creatina sai caro.

5 critérios. 2 produtos. A diferença em slides.
👉 Deslize
```

**Título do anúncio (headline):**
- A: `Douravita vs genérico em 5 critérios`
- B: `A diferença está no detalhe`
- C: `Creatina certa custa menos`

## Variações A/B do Formato

1. **V1 — Tabela Única (sem split por slide):** substituir os 5 slides de critério por 1 slide-tabela grande com todos critérios e 2 slides de detalhe (pureza, custo). Total 5 slides em vez de 7. Mais denso, melhor para MOFU que só precisa confirmar.
2. **V2 — Versus Animado Simulado:** cada slide tem "seta verde" apontando para a coluna vencedora, transição visual sutil sugerindo movimento. Mais dinâmico para feed, alto CTR.
3. **V3 — Versus Preço Premium (inverte):** em vez de "nosso vs genérico", comparar "premium mercado (sem nomear) vs Douravita" — posicionando Douravita como "tão bom quanto premium, por menos". Usa quando competindo contra Growth/Essential/Puravida.

## Compliance (BR)

- **CDC + Art. 37:** comparação publicitária é legal no Brasil desde que verdadeira, verificável e não depreciativa. Nunca nomear concorrente (propaganda comparativa nominal exige cuidado jurídico). "Genérico" é termo neutro aceito.
- **Meta Ads:** comparison ads passam aprovação se não usarem logo/nome de concorrente. Evitar palavras como "pior" ou "ruim" para o concorrente — usar dados factuais ("~90%" vs "99.9%").
- **ANVISA (suplementos):** comparar pureza, dose e certificação é OK. NÃO comparar resultado em saúde ("funciona melhor", "mais eficaz") — claim clínico sem estudo = reprovação.
- **Dados verificáveis:** se a marca afirmar "99.9% pureza" ou "5g por colher", precisa ter laudo em mãos. Anvisa pode solicitar a qualquer momento.

## Export Specs

- Formato: PNG (tabelas ficam mais limpas em PNG) ou JPG 90%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: todos slides no mesmo aspect ratio
- Nome do arquivo: `C62-{produto-slug}-vs-{criterio-slug}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Ícones ✓ e ✗ em SVG vetorial (mais limpos)
- Logo Douravita real nas colunas de marca
- Badge "COMPARAÇÃO VERIFICÁVEL — DADOS EM DOURAVITA.COM.BR/LAUDOS"
- QR code / short link para laudos no slide CTA
- Selos regulatórios (ISO, ANVISA) nas colunas quando aplicável
- Fine print legal ("*comparação baseada em análise laboratorial interna, dados em [URL]")

## Erros Comuns

1. **Nomear o concorrente:** alto risco jurídico (publicidade comparativa nominal exige direito de resposta), e Meta reprova. Usar sempre "genérico" ou "padrão de mercado".
2. **Colunas visualmente desbalanceadas (nosso produto em hero shot, deles mal fotografado):** parece manipulação. Ambos produtos precisam de mesmo enquadramento/luz — o hálo verde sutil da marca é suficiente.
3. **Critérios sem valor verificável:** "melhor qualidade" não é critério — é opinião. Sempre usar número, certificação nomeada, ou dado mensurável ("99.9% pureza", "ISO 9001", "R$ 1,48/dose"). Sem isso, o formato soa como hype e perde credibilidade.
