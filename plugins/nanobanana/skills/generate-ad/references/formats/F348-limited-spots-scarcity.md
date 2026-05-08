---
id: F348
template_version: 2.0
name: Limited Spots / Scarcity
category: Educação
subcategory: EdTech, Courses & Coaching
industry: education
ad_type: static
angles:
- escassez
- fomo
- urgencia
- limite-real
funnel_stages:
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
- bofu-quente
- launch-close
- retargeting
avoid_for:
- evergreen-ilimitado
- cold-audience
- tofu-awareness
event_tags:
- launch
- cohort-close
- limited-seats
- last-call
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
    reason: Native — contador de vagas agressivo viola diretrizes editoriais
  - id: taboola_feed_square
    reason: Native — escassez hard não combina com native
  - id: taboola_midarticle
    reason: Native — X vagas parece retail promocional
  - id: yt_masthead
    reason: 16:9 — barra de progresso vertical perde impacto
  - id: gdn_leaderboard
    reason: 728x90 — número + barra ilegíveis em slim
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — número de vagas ilegível
template_color_defaults:
  BG_PRIMARY: '#0F172A'
  BG_SECONDARY: '#DC2626'
  ACCENT: '#FFD60A'
  ACCENT_2: '#DC2626'
  ACCENT_3: '#334155'
  CTA_BG: '#FFD60A'
  CTA_TEXT: '#FFFFFF'
---

# Limited Spots / Scarcity

Anúncio estático centrado em contagem de vagas restantes + barra de progresso visual mostrando "X de Y preenchidas" + CTA urgente. Usar quando a turma tem limite REAL (cohort fechada, vagas físicas, limite por instrutor). É uma escassez diferente do F343 Deadline: ali o tempo acaba; aqui é o número de vagas que acaba primeiro.

## Psicologia

- **Escassez numérica (não temporal):** "só 13 vagas restantes" dispara fomo por limite concreto — o prospect não sabe quando exatamente acaba, só que está quase.
- **Prova social implícita:** "87% PREENCHIDAS" comunica que muita gente já decidiu — ativa conformismo (se tantos entraram, deve valer a pena).

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto profundo #0F172A com detalhes vermelho-alerta #DC2626
- Barra de progresso: preenchida em vermelho-quente #DC2626, vazia em cinza escuro #334155
- Número de vagas restantes: amarelo impacto #FFD60A ou branco dominante
- Headline: branco puro #FFFFFF
- Percentual preenchido: amarelo #FFD60A
- CTA: amarelo #FFD60A sólido com texto preto (contraste máximo)
- Elementos de alerta (triângulo warning, ponto pulsante): vermelho #DC2626

**Tipografia:**
- Número de vagas restantes: Montserrat Black condensed 140-180pt (elemento dominante)
- "VAGAS RESTANTES": Inter SemiBold 24pt caixa alta
- Headline: Montserrat Bold 44-52pt caixa alta
- Percentual + label: Inter Bold 28-32pt
- CTA: Montserrat Bold 32pt caixa alta

**Iluminação:** formato tipográfico + geométrico sem produto físico. Barra de progresso com leve gradient interno e glow vermelho ao redor da parte preenchida. Número grande com sombra dura atrás (offset 6px, preto 80%) para parecer cravado.

**Fundo:** preto sólido com **5% noise** + elementos decorativos sutis (linhas diagonais de alerta no canto, pontinho pulsante vermelho). Opcional: silhueta bem sutil de cadeiras de auditório ou avatars ao fundo a 8% opacidade para reforçar "turma/espaço finito".

**Saturação:** preto puro no fundo; vermelho saturado na barra e alertas; amarelo saturado nos números; sem cores frias.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline no topo em 2 linhas ("TURMA 12 TÁ / FECHANDO RÁPIDO")
2. Centro-esquerda: número gigante de vagas restantes "13" em amarelo + label "VAGAS RESTANTES" abaixo
3. Centro-direita: barra de progresso horizontal grossa com 87% preenchida em vermelho + texto "87% PREENCHIDAS DE 100 VAGAS"
4. Sub-info abaixo: "turma anterior esgotou em 48h"
5. Alerta triângulo amarelo pequeno + "LIMITE POR COMUNIDADE ATIVA"
6. CTA amarelo full-width na base
7. Logo bottom-left 8%

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: headline centralizada
- 10-45%: número de vagas restantes GIGANTE + label (dominante)
- 45-65%: barra de progresso horizontal + percentual
- 65-80%: sub-info + alerta
- 80-90%: CTA full-width

**16:9:** NÃO SUPORTADO. Número dominante + barra + CTA não acomodam em wide sem reduzir escala. Para 16:9 usar F343 (Enrollment Deadline) que tem melhor adaptação horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-urgency Limited Spots / Scarcity ad in {ASPECT_RATIO} aspect ratio for {COURSE_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with 5% film grain, subtle diagonal alert stripes in corners, faint silhouette of stadium seats or avatar grid at 8% opacity behind, small pulsing {BG_SECONDARY} dot in the top-left corner
- Top: headline "{AD_HEADLINE}" in white bold uppercase Montserrat Bold, 2 lines max
- Center-left: huge vagas counter "{SPOTS_REMAINING}" in {ACCENT} Montserrat Black condensed 140-180pt with hard black offset shadow for carved effect, below it "VAGAS RESTANTES" label in white Inter SemiBold 24pt uppercase
- Center-right: thick horizontal progress bar, filled portion "{FILLED_PERCENT}%" in hot {ACCENT_2} with subtle red glow around filled area, empty portion in {ACCENT_3}, rounded ends
- Below progress bar: text "{FILLED_PERCENT}% PREENCHIDAS DE {TOTAL_SPOTS} VAGAS" in Inter Bold white 28-32pt
- Small sub-info line below: "{SCARCITY_PROOF}" like "turma anterior esgotou em 48h" in Inter Regular smaller white
- Small yellow warning triangle icon + "{LIMIT_REASON}" like "limite por suporte ativo no grupo" in Inter Medium yellow
- Bottom strip: full-width {CTA_BG} rectangular CTA button with black bold uppercase text "{CTA_TEXT}"
- Bottom-left: small course logo at 8% width

STYLE:
- High-urgency scarcity aesthetic, emergency broadcast visual codes
- All text solid flat colors with correct spelling mandatory
- Number has carved/hard-shadow effect; progress bar has subtle gradient and glow
- Black + red + yellow dominates; no cool colors
- Scroll-stopping at 200px thumbnail height
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Spots remaining number
2. Progress bar
3. Headline
4. CTA
5. Scarcity proof
6. Limit reason

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 10%: headline "{AD_HEADLINE}" centered white uppercase
- Middle-upper (10-45%): massive "{SPOTS_REMAINING}" centered + "VAGAS RESTANTES" label
- Middle (45-65%): horizontal progress bar + "{FILLED_PERCENT}% PREENCHIDAS DE {TOTAL_SPOTS}" centered
- Middle-lower (65-80%): scarcity proof + limit reason with warning icon
- Bottom (80-90%): full-width yellow CTA button with black text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `COURSE_NAME` | sim | — | `"Protocolo 55+ Douravita"` |
| `AD_HEADLINE` | sim | — | `"TURMA 12 TÁ\nFECHANDO RÁPIDO"` |
| `SPOTS_REMAINING` | sim | — | `"13"` |
| `TOTAL_SPOTS` | sim | — | `"100"` |
| `FILLED_PERCENT` | sim | — | `"87"` |
| `SCARCITY_PROOF` | sim | — | `"turma anterior esgotou em 48h"` |
| `LIMIT_REASON` | sim | — | `"limite por suporte ativo no grupo"` |
| `CTA_TEXT` | sim | `"GARANTIR VAGA AGORA"` | `"ENTRAR ANTES DE FECHAR"` |
| `TONE` | sim | `"urgent-scarcity"` | `"urgent-scarcity"` / `"premium-limited"` / `"emergency-broadcast"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_CATEGORY` | sim | `"online-course"` | `"online-course"` / `"cohort"` / `"mentorship"` |
| `PRODUCT_STYLE` | sim | `"urgent-bold"` | `"urgent-bold"` / `"premium-limited"` / `"alert"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `PROGRESS_COLOR_OVERRIDE` | não | `"#DC2626"` | `"#059669"` (verde) / `"#FFD60A"` (amarelo) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (escassez direta):**
```
13 vagas.

A Turma 12 do Protocolo 55+ tá com 87% das 100 vagas preenchidas. Em ritmo de 48h pra esgotar (a turma passada levou exatamente isso).

O limite é real — depende de quanto suporte a gente consegue dar no Telegram sem virar bagunça.

👆 Entrar antes de fechar
```

**Primary Text — Variação B (prova social + limite):**
```
87 pessoas já escolheram.

Sobram 13 vagas na Turma 12 do Protocolo 55+. A turma 11 esgotou em 48h, a 10 em 3 dias.

Se você já tava considerando, é agora. Se não, a próxima só abre em agosto.
```

**Primary Text — Variação C (transparente sobre limite):**
```
A gente não bota vagas ilimitadas. É 100 por turma — e a razão é simples: o Dr. Carlos responde TODAS as dúvidas no Telegram, e com mais de 100 pessoas isso vira impossível.

Sobram 13 vagas na Turma 12. Depois esperamos a próxima formar fila.
```

**Título do anúncio (headline):**
- A: `13 vagas na Turma 12`
- B: `87% preenchidas — fecha em horas`
- C: `Turma anterior esgotou em 48h`

## Variações A/B do Formato

1. **V1 — Barra Circular Progressiva:** troque a barra horizontal por um círculo de progresso estilo relógio (pie chart) com 87% preenchido em vermelho. Visual mais moderno, funciona melhor em 1:1.
2. **V2 — Paleta Premium Escura:** troque vermelho por dourado #D4AF37 na barra + fundo preto absoluto. Percepção "lista exclusiva / sold out em breve" para cursos premium R$ 3.000+.
3. **V3 — Grid de Assentos Visível:** substitua a barra por grid visual de 100 quadradinhos (10x10), 87 vermelhos preenchidos e 13 cinzas restantes. Extremamente literal, funciona para público 55+ que prefere gráfico concreto.

## Compliance (BR)

- **CDC + Art. 37:** número de vagas anunciado deve ser real. Se sempre aparece "13 vagas restantes" em todo ad = prática enganosa (escassez falsa é campeã de denúncia).
- **Meta Ads:** contadores inflados ("sobram 2 vagas!") em escala acionam política de plataforma. Usar número plausível com base real (limite de suporte, grupo privado, capacidade do instrutor).
- **Saúde 55+ (Douravita):** escassez não pode se atrelar a promessa clínica ("últimas vagas pra curar sua hipertensão" = reprovado). Só sobre logística comercial (vagas limitadas por suporte no grupo).

## Export Specs

- Formato: PNG (preferido para números e barra nítidos) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F348-vagas-{turma}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- Contador dinâmico (JS na landing) — no ad estático o número é congelado
- Logo alta-resolução
- Disclaimer "*vagas limitadas por capacidade de suporte no grupo privado" em 10pt
- URL / short link
- QR code para inscrição mobile

## Erros Comuns

1. **Número de vagas igual em todas as campanhas:** prospects frequentes identificam "13 vagas sempre" e queima a marca. Atualizar periodicamente conforme dados reais.
2. **Barra de progresso travada em ~87%:** se nunca chega a 100%, escancara que é pra enganar. Usar range verdadeiro (85-95%) nos últimos dias e real-time se possível.
3. **Sem explicação do LIMITE REAL:** "só 13 vagas!" sem dizer PORQUÊ soa inventado. Sempre incluir motivo plausível (suporte do instrutor, moderação da comunidade, sala física).
