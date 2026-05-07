---
id: F163
template_version: 2.0
name: FAQ / Objection Handler Card
category: B2B, SaaS & Lead Gen
subcategory: Objection Handling & Sales Enablement
industry: multi
ad_type: static
angles: [objection-handling, reassurance, clarity, bofu-conversion]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [retargeting, cart-abandonment, mid-funnel-nurture, conversao-direta]
avoid_for: [cold-awareness, brand-building, tofu-massivo]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native editorial — Q&A parece marketing overt" }
    - { id: taboola_feed_square,    reason: "Native — formato direto não é native" }
    - { id: taboola_midarticle,     reason: "Native — idem" }
    - { id: yt_masthead,            reason: "16:9 — texto de pergunta longa não cabe" }
    - { id: gdn_leaderboard,        reason: "728x90 — impossível comportar pergunta + resposta" }
    - { id: gdn_mobile_banner,      reason: "320x50 — inviável" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res desktop — texto ilegível" }
---

# FAQ / Objection Handler Card

Anúncio estático formatado como pergunta e resposta direta — a pergunta é a objeção real do prospect, a resposta destrói a objeção em 1-2 frases. Usar em retargeting de quem abandonou carrinho, visitou landing sem converter, ou em mid-funnel.

## Psicologia

- **Validação da objeção:** o prospect vê o seu próprio pensamento escrito ("Será que funciona pra quem tem mais de 55?") — gatilho de "isso é pra mim" desativa o filtro de skip.
- **Resposta curta elimina fricção:** objeção respondida em <15 palavras sinaliza transparência; respostas longas soam defensivas.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white #F8F9FA, amarelo suave #FEF3C7 ou azul claro #EFF6FF
- Balão de pergunta: cinza-claro #E5E7EB com texto #1F2937
- Balão de resposta: azul #1E40AF, verde #10B981 ou preto #0F172A com texto branco
- Labels "PERGUNTA" / "RESPOSTA": cores contrastantes pequenas
- CTA: cor saturada contrastante

**Tipografia:**
- Label de categoria ("PERGUNTA FREQUENTE"): Inter SemiBold 18pt letter-spacing amplo
- Pergunta: Montserrat SemiBold 38-42pt em 2-3 linhas
- Resposta: Montserrat Bold 34-38pt em 2-3 linhas
- CTA: Montserrat Bold caixa alta 22pt

**Iluminação:** visual UI flat, sem iluminação fotográfica. Balões de fala com shadow sutil (0px 4px 12px opacity 10%) para separação.

**Fundo:** sólido ou gradiente muito suave; adicionar textura de papel leve (2-3% noise) para sensação de "conversa real".

**Saturação:** contida — a hierarquia é pergunta/resposta, não cor. Apenas o balão de resposta usa cor saturada para guiar o olho.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top-center: label "PERGUNTA FREQUENTE" em pill pequena
2. Balão de pergunta ocupando 40% superior com cantos arredondados (tipo mensageria), alinhamento à esquerda
3. Seta visual conectando pergunta → resposta (geométrica, pequena)
4. Balão de resposta ocupando 40% centro-baixo, alinhamento à direita, cor saturada
5. Bottom strip: CTA pill + micro-credencial ("R: Nossa nutricionista responde")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 5-12%: Label "PERGUNTA FREQUENTE"
- 12-45%: Balão de pergunta grande
- 45-50%: Seta ou indicador visual de resposta
- 50-85%: Balão de resposta cor saturada dominante
- 85-95%: CTA pill

**16:9:** NÃO SUPORTADO. Formato horizontal força truncamento da pergunta. Usar F167 (Product Demo Screenshot) para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean FAQ / Objection Handler Card in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: solid {BACKGROUND_COLOR} with subtle 3% noise paper texture
- Top-center (5-12%): small pill-shaped label "{FAQ_LABEL}" in Inter SemiBold uppercase with wide letter-spacing, dark text on transparent background
- Upper area (12-45%): speech-bubble shaped question card, light gray #E5E7EB background with 16px rounded corners and tail pointing down-left, soft drop shadow 0px 4px 12px opacity 10%, containing text "Q: {QUESTION_TEXT}" in dark gray #1F2937 Montserrat SemiBold 40pt, left-aligned, max 3 lines
- Center (45-52%): small decorative arrow or chevron pointing down in {ACCENT_COLOR}, visual bridge from question to answer
- Lower area (52-85%): speech-bubble shaped answer card, solid {ACCENT_COLOR} background with 16px rounded corners and tail pointing up-right, soft drop shadow 0px 4px 12px opacity 15%, containing text "A: {ANSWER_TEXT}" in white Montserrat Bold 38pt, right-aligned, max 3 lines
- Bottom (85-95%): pill-shaped CTA button "{CTA_TEXT}" in solid black #000000 with white bold text, centered
- Bottom strip (95-100%): micro-credential line "{CREDENTIAL_TEXT}" in Inter Regular 16pt medium gray, centered

STYLE:
- Clean conversational UI design, like a chat interface
- No photography — purely typographic
- Speech-bubble shapes must be clearly distinguishable as chat bubbles with tails
- All typography flat solid color with correct spelling mandatory
- High contrast between question (muted) and answer (saturated)
- Readable at Instagram thumbnail size (~200px)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Answer bubble (the payoff)
2. Question bubble
3. CTA
4. FAQ label
5. Credential line

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (5-12%): FAQ label pill
- 12-45%: Question bubble, enlarged with same tail direction
- 45-52%: Decorative arrow/chevron larger
- 52-85%: Answer bubble dominant, saturated color
- 85-95%: CTA pill full-width
- Everything else identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_STYLE` | sim | — | `"conversational-clean"` |
| `PRODUCT_CATEGORY` | sim | — | `"objection-handler"` |
| `FAQ_LABEL` | sim | `"PERGUNTA FREQUENTE"` | `"OBJEÇÃO REAL"` / `"DÚVIDA COMUM"` |
| `QUESTION_TEXT` | sim | — | `"Creatina depois dos 55 funciona mesmo?"` |
| `ANSWER_TEXT` | sim | — | `"Sim. Estudos de 2024 mostram ganho de força de 12% em 12 semanas."` |
| `BACKGROUND_COLOR` | sim | `"#F8F9FA"` | `"#F8F9FA"` / `"#FEF3C7"` / `"#EFF6FF"` |
| `ACCENT_COLOR` | sim | `"#1E40AF"` | `"#1E40AF"` / `"#10B981"` / `"#0F172A"` |
| `CTA_TEXT` | sim | `"Ver mais respostas"` | `"Comprar agora"` / `"Falar com nutri"` |
| `CREDENTIAL_TEXT` | sim | — | `"Respondido pela nossa nutricionista"` |
| `TONE` | sim | `"direct-warm"` | `"direct"` / `"warm"` / `"authoritative"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | — |
| `ASPECT_RATIO` | sim | `"4:5"` | — |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (objeção + resolução):**
```
"Creatina depois dos 55 funciona mesmo?"

Essa é a pergunta que recebemos toda semana — e a resposta é: sim, funciona.

Estudos de 2024 do Journal of Aging Research mostram ganho de força de 12% em 12 semanas em adultos acima de 55 tomando 5g/dia.

Se essa era sua dúvida, agora você sabe.
```

**Primary Text — Variação B (direto / validação):**
```
Você pesquisou. Achou resposta conflitante. Desistiu.

A gente responde: creatina depois dos 55 não só funciona, como tem efeito AINDA MAIS marcante do que em jovens — porque o tecido muscular começa a perder naturalmente.

Dose certa, protocolo certo. Nutricionista responde na landing:
```

**Primary Text — Variação C (social proof):**
```
+12 mil pessoas acima dos 55 já fizeram essa pergunta antes de comprar a primeira creatina da vida.

Resposta: sim, funciona.
Ganho de força de 12% em 12 semanas (protocolo validado).

A gente separou as 7 dúvidas mais comuns pra você ler em 2 minutos:
```

**Título do anúncio (headline):**
- A: `Creatina 55+: funciona?`
- B: `Respondemos sua dúvida`
- C: `FAQ da creatina 55+`

## Variações A/B do Formato

1. **V1 — Múltiplas perguntas (quick-fire):** exiba 3 perguntas curtas empilhadas com respostas de 1 palavra ("Sim.", "Não.", "Depende."). Ritmo visual, menos texto por pergunta.
2. **V2 — Dark autoritativo:** fundo preto #0F172A, balões em cinza-escuro, resposta em amarelo #FBBF24. Sensação "fonte oficial", funciona para produto científico.
3. **V3 — Com avatar do respondente:** adicione retrato circular do especialista no canto do balão de resposta. Aumenta autoridade e eleva CTR mas reduz escalabilidade (precisa de retrato real).

## Compliance (BR)

- **CDC:** resposta não pode prometer efeito terapêutico que o produto não tem. Ex: "Creatina cura sarcopenia" → ilegal; "Creatina contribui para manutenção da massa muscular" → ok.
- **Meta Ads:** alegações de saúde precisam ser baseadas em estudo citável; "12% em 12 semanas" exige fonte na landing.
- **Produto saúde (Douravita):** ANVISA proíbe alegação de cura/tratamento em imagem — manter em suporte nutricional. Incluir registro do profissional respondente (CRN/CRM) na credencial.

## Export Specs

- Formato: PNG (preferido, texto crisp) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F163-{objecao-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Avatar circular do especialista (variação V3)
- Logo Douravita no canto
- Referência bibliográfica em fonte pequena
- QR code para FAQ completo
- Selos regulatórios
- Disclaimer legal

## Erros Comuns

1. **Pergunta genérica ("Como funciona?"):** a pergunta precisa replicar a dúvida real do prospect, palavra por palavra. Extrair de SAC, comentários, reviews.
2. **Resposta defensiva/longa:** respostas com mais de 20 palavras soam justificativa. Cortar para 1-2 frases de impacto.
3. **Sem credencial no respondente:** "respondido pela nossa equipe" é fraco; "respondido pela Dra. X (CRN)" multiplica confiança.
