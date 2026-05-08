---
id: C69
template_version: 2.0
name: Common Mistakes / Errors
category: E-Commerce & DTC
subcategory: Educational Carousel
industry: multi
ad_type: carousel
angles:
- educacao
- pain-awareness
- autoridade
- diferenciacao
- correcao
funnel_stages:
- tofu
- mofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- brand-authority
- save-share
- lead-gen
- educacao
- engajamento
avoid_for:
- flash-sale
- premium-luxo-silencioso
- bofu-duro-puro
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
    reason: Explore prioriza imagem única
  - id: fb_marketplace
    reason: Marketplace aceita apenas imagem única
  - id: yt_shorts_cover
    reason: Shorts é vídeo vertical
  - id: yt_masthead
    reason: Formato 16:9 não comporta sequência
  - id: taboola_feed_thumbnail
    reason: Native single-image
  - id: gdn_leaderboard
    reason: Banners estáticos
  - id: gdn_mobile_banner
    reason: Idem GDN
template_color_defaults:
  BG_PRIMARY: '#2C2C2C'
  ACCENT: '#E94560'
default_hero: product hero "{PRODUCT_HERO_VISUAL}" with soft studio lighting 45 degrees,
  occupies 35% width
template_text_defaults:
  BRAND_NAME: Douravita
  BRIDGE_COPY: Veja como evitar e tomar ômega-3 do jeito certo.
  COVER_HEADLINE: 5 erros que custam o efeito do ômega-3
  COVER_SUBTITLE: E como corrigir cada um em 30 segundos.
  CTA_HEADLINE: Quero acertar
  CTA_MICRO: Link na bio
  ERROR_EXPLANATION: Tomar em jejum reduz em 60% a absorção.
  ERROR_NUMBER: '2'
  ERROR_NUMBER_PADDED: '02'
  ERROR_TITLE: Tomar ômega em jejum
  FIX_INSTRUCTION: Tome com sua refeição mais gordurosa do dia.
  NN: '5'
  SLIDE_NUMBER: '1'
  TOPIC: ômega-3
  TOTAL_ERRORS: '5'
  TOTAL_SLIDES: '8'
---

# Common Mistakes / Errors

Carrossel que lista os erros mais comuns em um tema que conecta com o produto — "5 erros que destroem sua creatina", "3 jeitos de usar magnésio errado". Cada slide mostra um erro grande, explica por que mata resultado, e entrega a correção. Altíssimo save rate + engajamento por identificação ("eu faço isso").

## Psicologia

- **Aversão à perda dobrada:** "o que você está errando" atinge 2x mais que "o que fazer" — a promessa de evitar dor pesa mais que a de ganhar resultado.
- **Negação + confirmação:** leitor pensa "não sou eu" no slide 1, reconhece erro no slide 3, fica engajado até o final pra confirmar que faz direito. Altíssimo completion rate.

## Visual DNA

**Paleta (uso exato):**
- Fundo principal: off-white #FAFAF5 com suspense (grain levemente mais alto)
- Headings: charcoal #2C2C2C
- Accent "errado": coral-alerta #E94560 (aviso, não hostil)
- Accent "certo": verde #10B981 (calm fix)
- Texto body: grafite #374151
- Bordas de alerta: coral 2px
- Slide capa e CTA: fundo charcoal #2C2C2C com accent coral

**Tipografia:**
- Número do erro gigante: Montserrat Black 180-200pt coral
- Ícone "X" dentro do número ou ao lado
- Label "ERRO #N DE N": Inter Bold uppercase 18pt letter-spacing +3 coral
- Heading do erro: Montserrat Bold 44pt charcoal
- Body: Inter Regular 22pt grafite, line-height 1.5
- Seção "COMO CONSERTAR": verde uppercase pequeno + body
- CTA: Montserrat Bold uppercase 26pt

**Iluminação:** elementos gráficos flat; eventuais micro-ícones em linha coral ou verde. Pequeno "X" vermelho stamp style (imperfeito, manual) sobre texto da versão errada; check verde sobre texto da versão correta. Drop shadow suave 10px blur 14px opacidade 18%.

**Fundo:** off-white + 4% grain (ligeiramente mais alto que padrão pra dar tensão) + opcional linha horizontal coral 1px separando "errado" de "certo" dentro do slide.

**Consistência:** header "ERROS COMUNS | {TOPIC}" top-left, counter top-right. Cada slide intermediário termina com "O QUE FAZER EM VEZ DISSO" em verde antes do rodapé.

## Sequência de Slides

**Total: 7 slides (flexível 6-9).** Estrutura padrão Mistakes:

- **Slide 1 — Capa/Gancho:** headline provocador "5 ERROS QUE DESTROEM SUA {TOPIC}" + subtítulo + visual de alerta (X vermelho gigante stamp).
- **Slides 2-6 — Um erro por slide:** número gigante coral + nome do erro + por que é erro (dor) + como consertar (ganho).
- **Slide 7 — Próximo passo + Produto:** resumo "os 5 erros somados custam X meses" + CTA pro produto/guia que elimina todos.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**

Slides de erro (2-6):
1. Header (8%): "ERROS COMUNS | {TOPIC}" charcoal esquerda, counter direita
2. Número gigante coral à esquerda ("01", "02") ocupa 32% largura, com pequeno "X" stamp integrado
3. Label "ERRO #N DE N" coral uppercase ao lado do número no topo
4. Título do erro abaixo do label em charcoal bold
5. Bloco "POR QUE É ERRO" com ícone X coral + 2-3 linhas de body
6. Divider coral/linha
7. Bloco "COMO CONSERTAR" com ícone check verde + 1-2 linhas de body
8. Footer (8%): progress + brand + counter

Slide capa (1): fundo charcoal + headline branco + X vermelho grande stamp.
Slide CTA (7): resumo + produto/guia à direita + CTA verde.

**9:16 (vertical):** NÃO SUPORTADO — carousel nativo Meta apenas em Feed.

**16:9:** NÃO SUPORTADO. Hierarquia de "erro grande" precisa da verticalidade.

## Prompt Template Nano Banana Pro

**Contexto geral:**
- Aspect ratio: {ASPECT_RATIO} (1:1 ou 4:5)
- Language: {LANGUAGE}
- Header "ERROS COMUNS | {TOPIC}" top-left, counter top-right
- Style: editorial alert/awareness, coral-red for error, green for fix, correct spelling mandatory, no shadows behind text

### Slide 1 (Capa/Gancho)

```nano-banana-template
Create slide 1 of {TOTAL_SLIDES} for a Common Mistakes carousel about {TOPIC} in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: warm charcoal {BG_PRIMARY} with 5% grain and subtle red vignette on edges
- Top-center label "CUIDADO" in {ACCENT} Inter Bold uppercase 24pt letter-spacing +3
- Below label: headline "{COVER_HEADLINE}" in white Montserrat Black 56pt max 3 lines
- Center: massive hand-drawn style red "X" stamp "{TOTAL_ERRORS}" in Montserrat Black 200pt {ACCENT} with subtle texture imperfect edges, slight 4-degree rotation — the number doubles as dramatic visual
- Below X: subtitle "{COVER_SUBTITLE}" in white Inter Regular 24pt 80% max 2 lines
- Bottom-center: coral arrow ">" with caption "corrige antes de perder resultado" Inter Medium 18pt white 80%
- Top-right: counter "1/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 14pt white 60%

STYLE: editorial awareness poster, urgent but not hostile, Output text in {LANGUAGE}, correct spelling mandatory

LAYER PRIORITY:
1. X stamp number
2. Cover headline
3. Cuidado label
4. Subtitle
5. Swipe indicator
6. Brand/counter
```

### Slide 2-6 (Erro + Correção)

```
Create slide {SLIDE_NUMBER} of {TOTAL_SLIDES} for Common Mistakes carousel, ERROR slide in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Background: off-white #FAFAF5 with 4% grain (slightly elevated tension)
- Top header (8%): "ERROS COMUNS | {TOPIC}" in Inter Bold uppercase 18pt charcoal #2C2C2C letter-spacing +2, counter "{SLIDE_NUMBER}/{TOTAL_SLIDES}" right-side charcoal 60%
- Left column (30% width, top-aligned): massive numeral "{ERROR_NUMBER_PADDED}" in Montserrat Black 200pt coral #E94560 flat solid color, with small red "X" stamp icon integrated in top-right corner of the numeral
- Right column (65%):
  - Label "ERRO #{ERROR_NUMBER} DE {TOTAL_ERRORS}" coral uppercase 18pt letter-spacing +3
  - Below label: error title "{ERROR_TITLE}" in Montserrat Bold 40pt charcoal max 2 lines
  - Subsection "POR QUE É ERRO" in coral uppercase 16pt letter-spacing +2 with small X icon
  - Below that: explanation "{ERROR_EXPLANATION}" in Inter Regular 22pt graphite #374151 max 3 lines
  - Coral 1px divider
  - Subsection "COMO CONSERTAR" in green #10B981 uppercase 16pt letter-spacing +2 with small green check icon
  - Below that: fix "{FIX_INSTRUCTION}" in Inter SemiBold 22pt graphite max 2 lines with one key word highlighted in green
- Footer (8%): progress bar + "{BRAND_NAME}" + counter

STYLE: editorial error/fix page, clear visual hierarchy between problem and solution, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. Error numeral
2. Error title
3. Why-it-is-error block
4. How-to-fix block
5. Error label
6. Header + footer
```

### Slide 7 (Resumo + CTA)

```
Create final slide {TOTAL_SLIDES} of {TOTAL_SLIDES} for Common Mistakes carousel in {ASPECT_RATIO} aspect ratio.

COMPOSITION:
- Full-bleed background: warm charcoal #2C2C2C with 4% grain
- Top label "RESUMO DOS 5 ERROS" in coral #E94560 Inter Bold uppercase 22pt letter-spacing +3
- Below label: headline "{CTA_HEADLINE}" in white Montserrat Bold 48pt max 3 lines
- Center-left: small numbered list of 5 error titles in white Inter SemiBold 22pt, each preceded by small coral X icon
- Center-right: {HERO_SCENE}
- Below: bridge copy "{BRIDGE_COPY}" in white Inter Regular 22pt 80% max 3 lines
- Rectangular green #10B981 CTA button with white bold text "{CTA_TEXT}", 45% width, 8px rounded corners
- Below CTA: micro line "{CTA_MICRO}" in white 70% Inter Regular 18pt
- Top-right: counter "{TOTAL_SLIDES}/{TOTAL_SLIDES}" white 60%
- Bottom-left: "{BRAND_NAME}" Inter Regular 16pt white 70%

STYLE: editorial conclusion, high contrast CTA, calm resolution after tension, correct spelling mandatory, Output text in {LANGUAGE}

LAYER PRIORITY:
1. CTA button
2. CTA headline
3. Error summary list
4. Product hero
5. Bridge copy
6. Brand mark
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `TOPIC` | sim | — | `"sua creatina"` |
| `COVER_HEADLINE` | sim | — | `"5 ERROS QUE DESTROEM SUA CREATINA"` |
| `COVER_SUBTITLE` | sim | — | `"E ninguém te conta na academia."` |
| `TOTAL_ERRORS` | sim | `"5"` | `"3"` / `"5"` / `"7"` |
| `TOTAL_SLIDES` | sim | `"7"` | `"5"` / `"7"` / `"9"` |
| `SLIDE_NUMBER` | sim | — | `"3"` |
| `ERROR_NUMBER` | sim | — | `"2"` |
| `ERROR_NUMBER_PADDED` | sim | — | `"02"` |
| `ERROR_TITLE` | sim | — | `"Tomar creatina só nos dias de treino"` |
| `ERROR_EXPLANATION` | sim | — | `"Creatina é acumulativa: saturação muscular demora 21 dias. Pular dia volta a linha de base."` |
| `FIX_INSTRUCTION` | sim | — | `"3g todo dia, mesmo em dia de descanso."` |
| `CTA_HEADLINE` | sim | — | `"CONSERTA OS 5 DE UMA VEZ"` |
| `BRIDGE_COPY` | sim | — | `"Nosso kit + protocolo corrige todos os erros: dose certa, horário certo, creatina correta."` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black jar of Douravita creatine 300g with gold foil label"` |
| `CTA_TEXT` | sim | `"CONHECER KIT"` | `"QUERO CORRIGIR"` |
| `CTA_MICRO` | não | — | `"protocolo PDF inclusive"` |
| `SOCIAL_PROOF_LINE` | não | — | `"+12 mil brasileiros 55+ já ajustaram"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `TONE` | sim | `"direto-coach"` | `"direto-coach"` / `"cientifico-calmo"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"editorial"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (direto):**
```
5 erros que a maioria faz com creatina — e que fazem você achar que não funciona.

Marca pra não esquecer e desliza. Corrige em 5 minutos.
```

**Primary Text — Variação B (provocativo):**
```
Se sua creatina não está funcionando, pode ser você.

5 erros silenciosos que destroem a saturação muscular. O #2 é quase unânime.

👉 Desliza
```

**Primary Text — Variação C (educativo):**
```
"Tomei 2 meses e nada aconteceu."

99% das vezes não é a creatina — é o uso. Aqui estão os 5 erros mais comuns + correção de cada um.

Salva. Aplica. Avisa.
```

**Título do anúncio (headline):**
- A: `5 erros com creatina`
- B: `Você faz o erro #2?`
- C: `Por isso sua creatina não funciona`

## Variações A/B do Formato

1. **V1 — Fundo Claro (Menos Tensão):** usar off-white dominante com coral só em badges. Menos alarmista, mais educativo. Funciona melhor com audiência warm/hot (já confia na marca).
2. **V2 — Erros vs Verdades (Myth Format):** cada slide com "ERRO" + "VERDADE" em split 50/50. Mais conteúdo por slide, consumo mais rápido, menos profundidade.
3. **V3 — Erros com Foto Real do Erro:** slides com foto documental mostrando o erro (pote aberto no sol, scoop de uma marca duvidosa). Mais credibilidade, mais produção.

## Compliance (BR)

- **CDC + Art. 37:** não pode afirmar que concorrentes específicos "fazem errado" — mantém genérico ("creatina barata tem chumbo", não "marca X tem chumbo").
- **Meta Ads:** tom "o que você está errando" é aceito; evitar palavras médicas extremas ("está matando seu fígado"). Manter em "desperdiça resultado", "acumula toxina".
- **ANVISA (suplementos Douravita):** posicionar fix como comportamento (horário, consistência), não como claim de superioridade absoluta. "Compre nossa creatina porque é a única que funciona" reprovação certa.

## Export Specs

- Formato: PNG (preferido) ou JPG 90%, cada slide <1MB
- Color space: sRGB
- Dimensões: 1080x1350 (4:5) ou 1080x1080 (1:1)
- Consistência: mesmo aspect ratio em todos os slides do set
- Nome do arquivo: `C69-erros-{tema}-slide-{NN}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Overlays em Figma/Canva após geração:
- Seta "deslize" precisa
- Logo Douravita real
- QR code / short link no slide CTA
- Ícone X stamp real (Nano Banana pode gerar torto)
- Selos regulatórios no slide produto
- Fine print "consulte profissional" se tema for saúde

## Erros Comuns

1. **Fundo muito alarmista:** vermelho puro full-bleed parece scam / click-bait. Usar charcoal + accent coral, não vermelho total.
2. **Erro sem a correção explícita:** listar só o que está errado sem "faça isso no lugar" gera ansiedade sem alívio — save rate cai. Sempre incluir fix.
3. **Número de erros muito alto:** "27 erros que você faz" é demais — leitor desiste. Sweet spot é 3-5 erros. Se tiver 10, desmembre em 2 carrosséis.
