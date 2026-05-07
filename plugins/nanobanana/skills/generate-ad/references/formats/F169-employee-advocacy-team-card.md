---
id: F169
template_version: 2.0
name: Employee Advocacy / Team Card
category: B2B, SaaS & Lead Gen
subcategory: Brand & Culture
industry: multi
ad_type: static
angles: [humanize-brand, culture, authenticity, behind-the-scenes]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, trust-building, employer-branding, community]
avoid_for: [flash-sale, bofu-transactional, performance-hard]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Native",      aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_midarticle,  name: "Taboola Midarticle",     aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: gdn_leaderboard,     reason: "728x90 — retratos perdem detalhe" }
    - { id: gdn_mobile_banner,   reason: "320x50 — inviável" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem" }
    - { id: fb_right_column,     reason: "Low-res desktop — retratos ilegíveis" }
---

# Employee Advocacy / Team Card

Anúncio estático mostrando o time real da empresa (1 pessoa hero ou grupo) com citação curta ou tagline de cultura. Usar para brand-building, employer branding, humanização de marca e construção de trust de longo prazo — não para conversão direta.

## Psicologia

- **Humanização reduz distância:** ver rostos reais de quem faz o produto ativa empatia; marca deixa de ser entidade e vira "gente como eu".
- **Autenticidade pré-verbal:** retratos naturais (não stock) são identificados como "reais" em <0.5s — bypass o cinismo do filtro de skip.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white #F8F9FA, papel craft bege #FEF3C7, ou cor de marca discreta
- Retrato(s): iluminação natural quente
- Texto primário: #0F172A
- Citação destaque: cor de marca ou preto
- Tag/label de cargo: cinza #6B7280 ou cor accent sutil
- CTA: cor de marca saturada ou preto sólido

**Tipografia:**
- Label "NOSSO TIME" / "CONHEÇA": Inter SemiBold 18pt letter-spacing amplo
- Citação/tagline: serif itálico (Georgia, Lora) 32-38pt ou Montserrat Bold 36pt
- Nome: Montserrat SemiBold 24pt
- Cargo/função: Inter Regular 18pt
- CTA: Montserrat Bold caixa alta 20pt

**Iluminação do retrato:** luz natural suave, tipo editorial de revista — janela à esquerda a 45°, soft fill à direita, sem flash. Pele com tom natural, não photoshop. Fundo clean do escritório/laboratório (contexto profissional borrado suavemente).

**Fundo:** sólido ou gradiente muito suave; opcionalmente overlay de textura de papel. Noise 3%.

**Saturação:** baixa-média, tom editorial. Cores do retrato preservadas, fundo contido.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Retrato meio-corpo (hero) ocupando 55% direito da imagem, look natural
2. Lado esquerdo 45%: Label "NOSSO TIME" pequeno top, citação em 3-4 linhas (tagline ou quote pessoal), nome bold, cargo em linha fina
3. Logo da empresa pequeno rodapé-esquerdo
4. CTA pill bottom-left

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 5-50%: Retrato full-bleed vertical (head-and-shoulders)
- 50-70%: Citação grande sobre overlay escuro semi-transparente
- 70-82%: Nome + cargo
- 82-92%: CTA pill
- 92-97%: Logo

**16:9 (suportado — taboola, yt_masthead):**
- Split 55/45: esquerda = retrato meio-corpo editorial; direita = citação + nome + cargo + CTA empilhados.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a warm Employee Advocacy / Team Card in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: soft {BACKGROUND_COLOR} with subtle paper texture and 3% noise, clean editorial feel
- Right 55%: natural editorial portrait of {EMPLOYEE_DESCRIPTION}, half-body composition, soft warm natural lighting from window at 45 degrees, gentle fill light on shadow side, authentic non-retouched skin tones, genuine warm expression (slight smile or thoughtful), blurred office/laboratory context in background, photojournalistic style
- Left 45%:
  - Top (5-18%): pill-shaped label "{TEAM_LABEL}" in Inter SemiBold uppercase 18pt with wide letter-spacing, dark text on transparent
  - Center (20-65%): quote "{QUOTE_OR_TAGLINE}" in serif italic (Georgia style) 36pt dark navy #0F172A, left-aligned, max 4 lines
  - Below quote (70-80%): employee name "{EMPLOYEE_NAME}" in Montserrat SemiBold 24pt, job title "{EMPLOYEE_ROLE}" in Inter Regular 18pt gray #6B7280 on next line
  - Bottom (85-95%): pill-shaped CTA button "{CTA_TEXT}" in solid {CTA_COLOR} with white bold text
- Small brand logo bottom-right corner

STYLE:
- Warm editorial magazine aesthetic, documentary-like
- Portrait photography realistic, no model/stock-photo feel
- Natural lighting, no harsh flash or overexposure
- All typography flat solid color with correct spelling mandatory
- Restrained composition — the face and the quote are the heroes
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Employee portrait
2. Quote/tagline
3. Employee name and role
4. Team label
5. CTA button
6. Brand logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (5-50%): Portrait head-and-shoulders full-bleed
- 50-70%: Quote overlaid on semi-transparent dark gradient strip
- 70-82%: Name + role
- 82-92%: CTA pill full-width
- 92-97%: Logo
- Everything else identical to base
```

### Override 16:9 (Taboola/Masthead)

```
Replace COMPOSITION with split:
- Left 55%: half-body editorial portrait
- Right 45%: label + quote + name + role + CTA stacked
- Everything else identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_STYLE` | sim | — | `"editorial-warm"` |
| `PRODUCT_CATEGORY` | sim | — | `"brand-culture"` |
| `TEAM_LABEL` | sim | `"NOSSO TIME"` | `"CONHEÇA"` / `"QUEM FAZ"` |
| `EMPLOYEE_NAME` | sim | — | `"Juliana Lemos"` |
| `EMPLOYEE_ROLE` | sim | — | `"Nutricionista Sênior • CRN 12345"` |
| `EMPLOYEE_DESCRIPTION` | sim | — | `"Brazilian woman, 42, natural shoulder-length dark wavy hair, warm genuine smile, casual navy cotton blouse, natural lab background"` |
| `QUOTE_OR_TAGLINE` | sim | — | `"A gente não vende pote. Vende mais 10 anos em pé."` |
| `BACKGROUND_COLOR` | sim | `"#F8F9FA"` | `"#F8F9FA"` / `"#FEF3C7"` |
| `CTA_TEXT` | sim | `"Conhecer o time"` | `"Ler a história"` / `"Conhecer a Douravita"` |
| `CTA_COLOR` | sim | `"#0F172A"` | `"#0F172A"` / `"#1E40AF"` |
| `TONE` | sim | `"warm-editorial"` | — |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | — |
| `ASPECT_RATIO` | sim | `"4:5"` | — |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (história + missão):**
```
A Juliana entrou na Douravita em 2021 depois de 15 anos atendendo pacientes 55+ em clínica particular.

Quando perguntamos por que trocou clínica por startup, ela respondeu: "Na clínica, ajudava 30 pessoas por semana. Aqui, ajudo 12 mil."

É disso que a gente é feito.
```

**Primary Text — Variação B (autoridade humanizada):**
```
Cada protocolo de suplementação da Douravita passa pela mesa da Dra. Juliana Lemos (CRN 12345).

15 anos de clínica. 12 mil pacientes atendidos antes de entrar aqui.

Quando a gente diz que seu suplemento é sério, a gente tem nome e rosto pra provar.
```

**Primary Text — Variação C (cultura + convite):**
```
"A gente não vende pote. Vende mais 10 anos em pé."

Foi assim que a Juliana (nossa nutricionista sênior) resumiu a missão da Douravita em uma reunião do time ano passado.

Ficou. É o que guia cada formulação.
```

**Título do anúncio (headline):**
- A: `Conheça quem formula`
- B: `Nosso time por trás do pote`
- C: `15 anos cuidando de 55+`

## Variações A/B do Formato

1. **V1 — Grupo (group shot):** troque o retrato solo por 3-5 pessoas do time, formatação editorial. Comunica "time real", reduz foco na pessoa individual.
2. **V2 — Foto de trabalho (em ação):** funcionário no lab/escritório trabalhando em vez de olhar pra câmera. Mais documental, menos posado.
3. **V3 — Múltiplas vozes (slider frame):** uma pessoa hero + 2 pequenas thumbnails de outros colaboradores ao lado. Sugere série "conheça o time #1, #2, #3" — útil para campanhas seriadas.

## Compliance (BR)

- **LGPD:** foto + nome de funcionário precisa de termo de autorização de uso de imagem.
- **CDC:** se a citação do funcionário faz claim de produto ("nosso produto funciona em 100% dos casos"), vale como testimonial e precisa ter lastro.
- **Produto saúde (Douravita):** profissionais com CRN/CRM exibem registro junto ao nome — aumenta autoridade e previne bloqueio por "fake medical claim".
- **Meta Ads:** não pode usar foto de menor de idade sem autorização parental explícita.

## Export Specs

- Formato: PNG (preferido, pele natural) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F169-{funcionario-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Foto REAL do funcionário (crítico — modelo não conhece a pessoa)
- Registro profissional visível (CRN, CRM, CREF)
- Logo Douravita discreto
- Assinatura do funcionário (variação editorial)
- URL curta para página do time
- Selo de autorização de imagem

## Erros Comuns

1. **Foto tipo stock:** pessoas sorrindo "demais" olhando para câmera com fundo branco são identificadas como modelos em <1s. Preferir foto ambiente real com expressão natural (não pose).
2. **Citação corporativa-genérica:** "Amo trabalhar na Douravita" mata o formato — a citação precisa ser específica, pessoal, com linguagem real (não PR speak).
3. **Sem credencial visível:** nome sem cargo ou registro profissional perde a camada de autoridade que justifica o espaço no feed.
