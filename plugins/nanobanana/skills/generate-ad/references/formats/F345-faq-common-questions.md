---
id: F345
template_version: 2.0
name: FAQ / Common Questions
category: Educação
subcategory: EdTech, Courses & Coaching
industry: education
ad_type: static
angles:
- objection-handling
- educativo
- quebra-duvida
- trust-building
funnel_stages:
- mofu
funnel_stage_primary: bofu
audience_temp:
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- retargeting
- objection-handling
- trust-building
- lead-nurture
avoid_for:
- cold-audience
- impulse-buy
- hard-sell-flash
event_tags:
- launch
- evergreen
- cohort-open
- reengagement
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
  - id: taboola_feed_square
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_midarticle
    name: Taboola Midarticle
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: taboola_feed_thumbnail
    reason: 16:9 — FAQ vertical não acomoda em wide thumbnail
  - id: yt_masthead
    reason: 16:9 — lista de perguntas perde hierarquia em wide
  - id: gdn_leaderboard
    reason: 728x90 — texto longo ilegível em slim
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para Q&A
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — pergunta+resposta ilegíveis
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  TEXT_PRIMARY: '#1A1A2E'
  BORDER: '#FFFFFF'
  BORDER_2: '#E5E7EB'
  BADGE_BG: '#DBEAFE'
  BADGE_TEXT: '#D1FAE5'
  BADGE_TEXT_2: '#475569'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
---

# FAQ / Common Questions

Anúncio estático que lista 3 perguntas frequentes (com resposta curta) sobre o curso — formato visual estilo "cartão Q&A" com ícones de interrogação, resposta abaixo em outra cor. Usar em retargeting para audiência que já viu a página de vendas mas não converteu: antecipa objeções de forma transparente e constrói confiança sem tom de venda.

## Psicologia

- **Remoção de objeção pré-clique:** quando o prospect vê que as dúvidas dele já estão respondidas no anúncio, a fricção cai e ele se move para a landing com convicção.
- **Transparência como autoridade:** marcas que enfrentam objeções no próprio ad parecem mais seguras do que marcas que só vendem — reduz desconfiança de "será golpe?".

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white #F8F9FA ou bege claro #F5F0E8 (estética editorial/help-center)
- Cards Q&A: branco #FFFFFF com borda sutil cinza-claro #E5E7EB
- Ícone "?" (pergunta): azul-marinho #1E3A8A ou cinza escuro
- Ícone check ou "✓" (resposta): verde #10B981
- Pergunta (texto): cinza-grafite #1A1A2E caixa alta
- Resposta (texto): cinza-médio #475569 regular
- CTA: coral #E94560 ou azul-marinho #1E3A8A

**Tipografia:**
- Headline topo: Montserrat Bold caixa alta 40-52pt
- Perguntas: Inter Bold 24-28pt caixa alta
- Respostas: Inter Regular 20-24pt
- CTA: Montserrat Bold 28pt

**Iluminação dos cards:** cada card de FAQ tem sombra elevada sutil (0 4px 12px rgba(0,0,0,0.06)) para destacar do fundo. Ícones "?" circulares com fundo azul-claro #DBEAFE; ícones "✓" circulares com fundo verde-claro #D1FAE5.

**Fundo:** off-white sólido com **3% noise**. Opcional: elementos decorativos bem sutis (balão de fala estilizado, interrogação gigante ao fundo com 5% opacidade) para reforçar tema.

**Saturação:** fundo dessaturado (help-desk feel); verde e azul saturados nos ícones para escaneabilidade.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline no topo em 2 linhas ("PERGUNTAS QUE / OS ALUNOS MAIS FAZEM")
2. 3 cards de FAQ empilhados verticalmente:
   - Cada card: ícone "?" circular azul à esquerda + pergunta em caixa alta + abaixo ícone "✓" verde + resposta
3. Micro-link "veja todas as dúvidas na landing" logo abaixo dos 3 cards
4. CTA full-width na base
5. Logo bottom-left 8%

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: headline centralizada
- 10-80%: 3 cards verticais espaçados (cada card ocupa ~22% da altura)
- 80-90%: CTA full-width

**16:9:** NÃO SUPORTADO. Lista vertical de Q&A não cabe em wide sem reduzir texto ao ponto de ilegível. Para 16:9 usar F147 (FAQ Carousel) formato carrossel.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean editorial FAQ / Common Questions ad in {ASPECT_RATIO} aspect ratio for {COURSE_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with 3% film grain, optional faint giant question mark watermark at 5% opacity in the corner
- Top: headline "{AD_HEADLINE}" in graphite {TEXT_PRIMARY} bold uppercase Montserrat Bold, 2 lines max
- Center area: 3 stacked {BORDER} Q&A cards, each card with rounded corners, thin {BORDER_2} border, subtle elevation shadow 0 4px 12px rgba(0,0,0,0.06)
 - Card structure: small circular {BADGE_BG} badge with dark navy "?" icon on the left, followed by question text "{QUESTION_N}" in Inter Bold 24-28pt uppercase graphite, then below the question a small circular {BADGE_TEXT} badge with green "✓" icon and answer text "{ANSWER_N}" in Inter Regular 20-24pt {BADGE_TEXT_2}
- Micro-link below cards: "{MORE_LINK_TEXT}" like "veja todas as dúvidas na landing" in Inter SemiBold small coral
- Bottom strip: full-width {CTA_BG} rectangular CTA button with white bold uppercase text "{CTA_TEXT}"
- Bottom-left: small course logo at 8% width

STYLE:
- Clean help-center / editorial aesthetic, trustworthy and educational
- All text solid flat colors with correct spelling mandatory
- Cards have subtle realistic depth shadow — all other UI flat vector
- Off-white background with saturated accents on icons only
- Scroll-stopping at 200px thumbnail height via clear hierarchy
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. First FAQ card
3. Second FAQ card
4. CTA
5. Third FAQ card
6. Micro-link

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 10%: headline "{AD_HEADLINE}" centered graphite uppercase
- Middle (10-80%): 3 Q&A cards stacked vertically, full width, each card spacious with larger typography
- Bottom (80-90%): full-width coral CTA button

Everything else (style, palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `COURSE_NAME` | sim | — | `"Protocolo 55+ Douravita"` |
| `AD_HEADLINE` | sim | — | `"PERGUNTAS QUE\nOS ALUNOS MAIS FAZEM"` |
| `QUESTION_1` | sim | — | `"PRECISO JÁ FAZER ACADEMIA?"` |
| `ANSWER_1` | sim | — | `"Não. O protocolo começa com exercícios em casa nas primeiras 2 semanas."` |
| `QUESTION_2` | sim | — | `"QUANTO TEMPO ATÉ VER RESULTADO?"` |
| `ANSWER_2` | sim | — | `"Em média 4 semanas os alunos já notam disposição; 12 semanas mudança de força."` |
| `QUESTION_3` | sim | — | `"POSSO FAZER SE TOMO REMÉDIO DE PRESSÃO?"` |
| `ANSWER_3` | sim | — | `"Sim, com orientação do seu médico. O curso não substitui acompanhamento clínico."` |
| `MORE_LINK_TEXT` | sim | `"veja todas as dúvidas na landing"` | `"+15 perguntas respondidas"` |
| `CTA_TEXT` | sim | `"QUERO SABER MAIS"` | `"ENTENDER O PROTOCOLO"` / `"ACESSAR A LANDING"` |
| `TONE` | sim | `"helpful-direct"` | `"helpful-direct"` / `"expert-calm"` / `"friendly"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_CATEGORY` | sim | `"online-course"` | `"online-course"` / `"coaching"` / `"mentorship"` |
| `PRODUCT_STYLE` | sim | `"editorial-clean"` | `"editorial-clean"` / `"premium-helpful"` / `"playful"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (transparente):**
```
As 3 dúvidas que aparecem em 90% das mensagens no direct:

1. Precisa academia? — Não, começa em casa.
2. Quanto tempo até resultado? — 4 semanas p/ disposição, 12 p/ força.
3. Posso fazer tomando remédio? — Sim, com aval do seu médico.

Mais 15 respondidas na landing 👆
```

**Primary Text — Variação B (empática):**
```
Quem tem 55+ faz perguntas diferentes de quem tem 25.

"Se eu tenho pressão alta, posso?"
"Se eu nunca treinei, tá muito tarde?"
"Se eu tomo estatina, precisa mudar alguma coisa?"

Respondemos tudo com franqueza — inclusive quando não vale a pena entrar. 👆
```

**Primary Text — Variação C (direta):**
```
Se você já leu a página do Protocolo 55+ e ficou com dúvida, essas 3 aparecem quase sempre:

• Precisa academia? ❌
• Tem resultado rápido? ✅ em 4 semanas
• Serve com remédio? ✅ com aval médico

Resto das respostas tá aqui 👆
```

**Título do anúncio (headline):**
- A: `3 dúvidas respondidas com franqueza`
- B: `"E se eu tomar remédio?"`
- C: `FAQ — Protocolo 55+`

## Variações A/B do Formato

1. **V1 — 5 Perguntas Mais Compactas:** reduza o tamanho dos cards e coloque 5 Q&A — respostas mais curtas (1 linha cada). Bom para audiência hot que já conhece o básico e precisa só de confirmação rápida.
2. **V2 — Paleta Dark Expert:** fundo grafite #1A1A2E, cards em cinza escuro com texto branco, ícones em amarelo #FFD60A. Estética "terminal de suporte" — funciona para público masculino 45+ mais técnico.
3. **V3 — Accordion Icon Style:** cada card com ícone "+" do lado direito (simulando dropdown de FAQ real). Dispara "quero ler mais" — aumenta intenção de clique mesmo sem interação real no ad estático.

## Compliance (BR)

- **CDC + Art. 31:** respostas precisam ser verdadeiras e não omitir informação relevante. Se a resposta contém ressalva importante ("com aval médico"), ela não pode sumir na landing.
- **Meta Ads:** FAQ em saúde pode desencadear revisão se a resposta parecer diagnóstico ("sim, nosso curso é indicado para hipertenso"). Melhor formular "com orientação do seu médico" sempre.
- **Saúde 55+ (Douravita):** perguntas sobre interação com medicação, condições pré-existentes, contraindicações — sempre responder redirecionando ao médico do aluno, nunca afirmando compatibilidade como se fosse prescrição.

## Export Specs

- Formato: PNG (preferido para texto nítido em cards) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F345-{curso-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- Link clicável para FAQ completa na landing
- Logo alta-resolução no rodapé
- Disclaimer "*não substitui orientação médica" em 10pt
- URL / short link
- Selo ANVISA/CFM se curso tiver médico responsável

## Erros Comuns

1. **Respostas longas demais:** se a resposta passa de 2 linhas, cérebro pula. Máximo 20 palavras por resposta; se precisar mais, quebrar em 2 cards.
2. **Pergunta genérica que não reflete objeção real:** "Vale a pena?" não é objeção, é vazio. Perguntas têm que soar como as que o prospect realmente tem ("Serve mesmo pra quem tem pressão alta?").
3. **Formatação de card inconsistente:** se os 3 cards têm alturas muito diferentes, perde ritmo visual. Balancear tamanho das respostas.
