---
id: F522
template_version: 2.0
name: Diagnostic / Health Check
category: Lead Generation
subcategory: Interactive Assessment
industry: multi
ad_type: static
angles:
- diagnostic
- curiosity
- lead-gen
- authority
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- lead-gen
- qualificacao-lead
- diagnostico-gratis
- authority-build
avoid_for:
- bofu-direto
- retargeting-quente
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
    reason: Native — formato de lead-magnet CTA é reprovado
  - id: taboola_midarticle
    reason: Native — viola diretrizes editoriais de content passivo
  - id: yt_masthead
    reason: Formato 16:9 — quebra hierarquia do diagrama diagnóstico
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para checklist + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — texto ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res — perde legibilidade dos sintomas listados
template_color_defaults:
  BG_PRIMARY: '#F7F9FB'
  BORDER: '#2563EB'
  TEXT_PRIMARY: '#0F172A'
  BORDER_2: '#22C55E'
  CTA_BG: '#F97316'
  CTA_TEXT: '#FFFFFF'
---

# Diagnostic / Health Check

Anúncio estático que simula um check-up rápido com sintomas/sinais marcáveis como checklist, convidando o prospect a identificar o próprio caso. Usar para lead-gen em saúde, bem-estar, finance e produtos que resolvem condição reconhecível.

## Psicologia

- **Reconhecimento de sintomas:** ver 5 sintomas listados e marcar mentalmente 3 cria "esse formato fala comigo" — ativação pessoal forte.
- **Autoridade clínica:** estética de prontuário/checklist médico confere credibilidade à promessa do diagnóstico gratuito.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white clínico (#F7F9FB)
- Cartão principal: branco puro (#FFFFFF)
- Headers/texto principal: navy profundo (#0F172A)
- Accent clínico: azul-médico (#2563EB)
- Checkbox marcado: verde-saúde (#22C55E)
- CTA: coral quente (#F97316) ou navy #0F172A sólido

**Tipografia:**
- Headline: Inter Bold caixa alta, 40pt
- Pergunta-gatilho ("Você tem ___?"): Inter SemiBold 28pt
- Lista de sintomas: Inter Medium 24pt com line-height generoso (1.6)
- CTA: Inter Bold 22pt

**Iluminação:** design editorial clínico, flat. Cartão do checklist com drop shadow sutil — ângulo 90°, blur 30px, preto 8% opacidade. Simula "ficha sobre mesa de consultório".

**Fundo:** off-white sólido com 2% noise para evitar banding. Textura de papel milimetrado muito sutil (opacidade 3%) nos cantos — opcional.

**Ícones:** stethoscope ou heart-pulse outline 2px em accent azul no topo. Checkboxes quadrados 28px com border navy 2px; marcado = preenchido verde com checkmark branco.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 12%: ícone stethoscope + rótulo "CHECK-UP RÁPIDO" em azul #2563EB
2. Headline (15-30%): pergunta-gatilho em navy bold caixa alta
3. Cartão-ficha centralizado (30-78%): branco com 5 linhas de sintomas + checkboxes na esquerda
4. 3 dos 5 checkboxes vêm pré-marcados (verde) para ancorar "isso é você"
5. Abaixo do cartão: linha "Se marcou 3+, você precisa ver isto"
6. Bottom 12%: CTA coral/navy sólido com texto bold

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-25%): ícone + rótulo + headline em 2 linhas
- Middle (25-75%): ficha vertical com 5-6 sintomas listados, checkboxes à esquerda, texto à direita
- Lower (75-85%): linha-gatilho "Se marcou 3+..."
- Bottom (85-95%): CTA full-width

**16:9:** NÃO SUPORTADO. Wide achata a ficha vertical. Usar F523 ou F520 para horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clinical Diagnostic Health-Check ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} / {CONDITION_TOPIC}.

COMPOSITION (horizontal layout):
- Background: clean clinical {BG_PRIMARY} with subtle 2% noise texture
- Top area (8-20%): small medical-blue stethoscope icon {BORDER} with 2px outline, next to uppercase label "CHECK-UP RÁPIDO" in Inter Bold 18pt medical-blue
- Headline (20-32%): "{HEADLINE}" in {TEXT_PRIMARY} Inter Bold uppercase 40pt, max 2 lines, centered
- Center (32-78%): white card panel with 20px rounded corners, soft drop shadow at 90 degrees with 30px blur at 8% opacity, containing 5 rows of symptom-checklist items
- Each row: 28px square checkbox on the left (3 of them pre-filled {BORDER_2} with white checkmark, 2 unchecked with navy 2px outline) + symptom text in Inter Medium 24pt navy on the right
- Below card (80-88%): trigger line "{TRIGGER_LINE}" in Inter SemiBold navy 22pt
- Bottom (88-98%): solid CTA button in {CTA_BG}, white bold text "{CTA_TEXT}", 20px rounded corners

STYLE:
- Editorial clinical aesthetic, feels like a credible free health assessment
- All text uses solid flat colors with correct spelling mandatory
- No photographic product hero — this is a pure typographic/UI composition
- Trustworthy, professional, calm — not alarmist
- Scroll-stopping: headline and checklist must be legible at thumbnail
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Checklist card with symptoms
3. Top icon label
4. Trigger line
5. CTA

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): stethoscope icon + label + headline "{HEADLINE}" in 2 lines, navy bold uppercase
- Middle (25-75%): vertical symptom card, 5-6 rows, checkboxes left + symptom right, 3 pre-filled green
- Lower (75-85%): trigger line "{TRIGGER_LINE}" centered navy
- Bottom (85-95%): full-width coral CTA with white bold text

Everything else (style, palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `CONDITION_TOPIC` | sim | — | `"perda de massa muscular pós-55"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"clinical"` | `"clinical"` / `"modern"` / `"premium"` |
| `HEADLINE` | sim | — | `"VOCÊ TEM ALGUM DESTES SINAIS?"` |
| `SYMPTOMS_LIST` | sim | — | `"cansaço ao subir escada · sono ruim · dor articular · perda de força · memória fraca"` |
| `TRIGGER_LINE` | sim | — | `"Se marcou 3+, você precisa ver isto"` |
| `TONE` | sim | `"clinical"` | `"clinical"` / `"empathetic"` / `"direct"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"FAZER MEU CHECK-UP"` | `"VER RESULTADO"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (reconhecimento):**
```
Você tem cansaço para subir escada? Dor nas articulações? Perda de força?

Esses não são sinais de idade — são sinais de deficiência que dá pra corrigir.

Check-up gratuito em 60 segundos. Receba um plano baseado nas suas respostas.
```

**Primary Text — Variação B (autoridade):**
```
5 sinais que médicos associam à sarcopenia depois dos 55:

✅ Cansaço em atividade leve
✅ Sono agitado
✅ Perda de força no aperto
✅ Dor articular
✅ Recuperação lenta

Marcou 3+? Faz o check-up gratuito.
```

**Primary Text — Variação C (direto):**
```
Isso aqui é um check-up, não um teste de personalidade.

5 perguntas. 60 segundos. Resultado honesto.

Clica.
```

**Título do anúncio (headline):**
- A: `Check-up grátis em 60s`
- B: `Você tem estes sinais?`
- C: `Diagnóstico gratuito`

## Variações A/B do Formato

1. **V1 — Fundo Escuro:** inverte para navy #0F172A, cartão branco mantém. Percepção mais "premium health-tech". Use quando audiência é quente.
2. **V2 — Pictogramas:** substitui texto de sintomas por pictogramas (ícone de joelho, escada, cama). Reduz fricção de leitura, ideal para audiência 55+.
3. **V3 — Duas Colunas:** cartão dividido em "Normal" x "Atenção" — comparação lado-a-lado dos sintomas. Maior claridade do gap.

## Compliance (BR)

- **CDC + Art. 37:** não pode prometer diagnóstico médico real. Usar "check-up educativo" + disclaimer no pós-processamento.
- **Meta Ads:** linguagem sobre condições de saúde pessoal é restrita — evitar "você tem" como afirmação; preferir "você reconhece".
- **Produto saúde (Douravita):** ANVISA RDC 243/2018 — suplemento não diagnostica nem trata doença. Manter headline em pergunta, não afirmação.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F522-{produto-slug}-{tema}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicionar em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- QR code para landing do check-up
- Logo Douravita miniatura rodapé
- Disclaimer "Check-up educativo, não substitui médico"
- URL / short link
- Selos ANVISA/ABNT quando aplicável

## Erros Comuns

1. **Lista vaga:** sintomas genéricos ("cansaço", "mal-estar") não ativam reconhecimento. Usar gatilhos específicos e visuais ("subir escada", "abrir pote").
2. **5 checkboxes todos marcados:** parece forçado e induz desconfiança. Ideal: 3 de 5 pré-marcados, 2 em aberto.
3. **CTA vendedor ("Comprar"):** formato é lead-gen, nunca BOFU. Usar "Fazer check-up", "Ver resultado", "Receber plano".
