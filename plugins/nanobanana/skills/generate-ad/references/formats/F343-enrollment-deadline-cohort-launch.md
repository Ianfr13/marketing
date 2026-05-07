---
id: F343
template_version: 2.0
name: Enrollment Deadline / Cohort Launch
category: Educação
subcategory: EdTech, Courses & Coaching
industry: education
ad_type: static
angles: [urgencia, deadline, fomo, cohort-based]
funnel_stages: [bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, launch, deadline-day, retargeting-hot]
avoid_for: [evergreen-sempre-aberto, cold-audience, tofu-awareness]
event_tags: [launch, cohort-close, deadline-day, black-friday, last-chance]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — countdown/deadline agressivo viola diretrizes editoriais" }
    - { id: taboola_feed_square,    reason: "Native — urgência hard não combina com ambiente native" }
    - { id: taboola_midarticle,     reason: "Native — deadline gritado parece anúncio retail" }
    - { id: yt_masthead,            reason: "16:9 — countdown vertical não escala" }
    - { id: gdn_leaderboard,        reason: "728x90 — countdown + CTA ilegíveis em slim" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — countdown ilegível" }
---

# Enrollment Deadline / Cohort Launch

Anúncio estático com countdown dominante (horas, dias ou "ÚLTIMO DIA") + data de fechamento da turma + CTA de inscrição urgente. É o formato padrão de D-3 a D-0 em lançamentos e coortes fechadas. Dispara urgência genuína quando a próxima turma só abre daqui 3+ meses.

## Psicologia

- **Escassez temporal real:** deadline fixo com data visível ativa loss aversion — decidir agora ou esperar meses.
- **FOMO de grupo:** "turma 12 fecha domingo" sugere que outros já entraram e o prospect está ficando pra trás (prova social implícita via coorte).

## Visual DNA

**Paleta (uso exato):**
- Fundo: vermelho profundo #991B1B gradiente para laranja #DC2626, ou preto #0F172A com elementos vermelhos
- Countdown box: preto #000 sólido com texto branco e dígitos amarelos #FFD60A
- "ÚLTIMO DIA" / "FECHA EM": branco puro #FFFFFF caixa alta
- Data de fechamento: amarelo impacto #FFD60A
- CTA: amarelo #FFD60A ou branco com texto preto (contraste máximo)
- Elementos de alerta (faixas, triângulos): preto #000 + branco #FFFFFF para sensação "tapered warning"

**Tipografia:**
- Countdown (dígitos): Montserrat Black condensed 120-160pt (elemento mais dominante)
- "DIAS / HORAS / MIN": Inter SemiBold 20pt caixa alta
- Headline: Montserrat Bold caixa alta 44-56pt
- Data explícita: Montserrat Black 48-60pt
- CTA: Montserrat Bold 32pt

**Iluminação:** sem produto principal — formato é puro tipográfico. Countdown box com sombra forte (45°, blur 24px, preto 60%) para parecer fisicamente elevado. Opcional: leve glow vermelho atrás do countdown para dramatizar urgência.

**Fundo:** gradient vermelho ou sólido com **5% noise** + faixas diagonais sutis "warning tape" (preto+amarelo) nas bordas superior e inferior, muito discretas.

**Saturação:** vermelho em saturação máxima; countdown em preto/amarelo com contraste extremo; sem cores frias.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Faixa de alerta preto-amarelo fina no topo (5% altura) com texto "ATENÇÃO / LAST CALL"
2. Headline em 2 linhas abaixo ("INSCRIÇÕES FECHAM / DOMINGO 23H59")
3. Centro: bloco countdown gigante preto com 3 caixas: "02 DIAS | 14 HORAS | 32 MIN" em amarelo
4. Abaixo do countdown: data explícita por extenso ("12 DE MAIO — 23H59")
5. Sub-info: "próxima turma só em agosto"
6. CTA full-width dominante na base
7. Logo do curso bottom-left 8%

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: faixa alerta + headline curta
- 12-55%: countdown em 3 caixas verticais grandes centralizadas
- 55-70%: data explícita + aviso de próxima turma
- 70-85%: CTA full-width dominante

**16:9:** NÃO SUPORTADO. Countdown vertical perde impacto em wide. Para 16:9 usar banner dedicado F125 (Price-Drop Banner Horizontal) adaptado com countdown.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-urgency Enrollment Deadline ad in {ASPECT_RATIO} aspect ratio for {COURSE_NAME}.

COMPOSITION (horizontal layout):
- Background: saturated red gradient from #991B1B to #DC2626 with 5% grain and very subtle warning-tape diagonal stripes (black + yellow) in top edge and bottom edge, stripes are thin and low-opacity
- Top strip: thin black bar with yellow bold uppercase text "{ALERT_LABEL}" like "ATENÇÃO — ÚLTIMO DIA"
- Upper area: headline "{AD_HEADLINE}" in white bold uppercase Montserrat Bold, 2 lines max, for example "INSCRIÇÕES FECHAM DOMINGO 23H59"
- Center: massive countdown block, solid black #000 rectangle with 60% opacity 24px blur drop shadow and soft red glow behind, containing 3 compartments each showing "{COUNTDOWN_NUMBER}" in yellow #FFD60A Montserrat Black condensed 120-160pt with tiny unit labels "DIAS / HORAS / MIN" in white Inter SemiBold 20pt below each number
- Below countdown: explicit date "{DEADLINE_DATE}" in yellow #FFD60A Montserrat Black 48-60pt
- Below date: small Inter SemiBold white line "{NEXT_COHORT_NOTE}" like "próxima turma só em agosto"
- Bottom strip: full-width yellow #FFD60A rectangular CTA button with black bold uppercase text "{CTA_TEXT}"
- Bottom-left: small course logo at 8% width

STYLE:
- High-urgency last-chance aesthetic, broadcast/emergency visual codes
- All text solid flat colors with correct spelling mandatory
- Countdown block has realistic elevation shadow; all other elements flat
- Red + black + yellow dominates; no cool colors
- Scroll-stopping at 200px thumbnail height
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Countdown block
2. Deadline date
3. Headline
4. CTA
5. Alert label
6. Next cohort note

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 12%: alert tape + headline "{AD_HEADLINE}" centered white uppercase
- Middle (12-55%): countdown block centered, 3 stacked compartments, each with large yellow number
- Middle-lower (55-70%): explicit date "{DEADLINE_DATE}" centered + next cohort note
- Bottom (70-85%): full-width yellow CTA button with black text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `COURSE_NAME` | sim | — | `"Protocolo 55+ Douravita"` |
| `AD_HEADLINE` | sim | — | `"INSCRIÇÕES FECHAM\nDOMINGO 23H59"` |
| `ALERT_LABEL` | sim | `"ATENÇÃO — ÚLTIMO DIA"` | `"LAST CALL"` / `"FECHANDO HOJE"` |
| `COUNTDOWN_NUMBER` | sim | — | `"02 | 14 | 32"` (dias/horas/min) |
| `DEADLINE_DATE` | sim | — | `"12 DE MAIO — 23H59"` |
| `NEXT_COHORT_NOTE` | sim | — | `"próxima turma só em agosto"` |
| `CTA_TEXT` | sim | `"GARANTIR MINHA VAGA"` | `"INSCREVER AGORA"` / `"QUERO ENTRAR"` |
| `TONE` | sim | `"urgent-deadline"` | `"urgent-deadline"` / `"last-chance-calm"` / `"aggressive"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_CATEGORY` | sim | `"online-course"` | `"online-course"` / `"cohort"` / `"masterclass"` |
| `PRODUCT_STYLE` | sim | `"urgent-broadcast"` | `"urgent-broadcast"` / `"premium-last-call"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#0F172A"` (troca vermelho por preto premium) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (deadline direto):**
```
Domingo 23h59 as inscrições da Turma 12 fecham.

A próxima turma só abre em agosto — 3 meses depois.

Se você já tava pensando, esse é o momento. Se não, sem estresse — volta em agosto.

👆 Garantir agora
```

**Primary Text — Variação B (custo de oportunidade):**
```
"Depois eu me inscrevo."

Só que depois são 3 meses esperando a próxima turma.

3 meses sem o Protocolo, sem a comunidade, sem o suporte semanal.

Domingo 23h59 fecha. 👆
```

**Primary Text — Variação C (fomo social):**
```
A Turma 12 tá com 87% das vagas preenchidas.

Fecha domingo 23h59. Próxima só em agosto.

Se você tá aí pensando, pensa rápido. 👆
```

**Título do anúncio (headline):**
- A: `Inscrições fecham domingo 23h59`
- B: `Última chance — Turma 12`
- C: `Próxima turma só em agosto`

## Variações A/B do Formato

1. **V1 — Countdown Analógico:** substitua as 3 caixas digitais por um relógio circular analógico grande com ponteiros apontando para o horário-limite. Visual mais elegante, menos "liquidação retail".
2. **V2 — Fundo Preto Premium:** troque vermelho por preto #0F172A + countdown em branco + data em amarelo. Percepção "luxo / last chance premium" — usar para cursos de ticket alto (R$ 2.000+).
3. **V3 — Vagas Preenchidas Visível:** adicione abaixo do countdown uma barra de progresso "87% PREENCHIDAS — 13% RESTANTES" em verde+cinza. Junta escassez temporal + escassez de vaga.

## Compliance (BR)

- **CDC + Art. 37:** deadline anunciado deve ser cumprido. Se abre nova janela poucos dias depois com "desculpa", é propaganda enganosa (prática comum e perigosa no mercado de infoproduto).
- **Meta Ads:** countdowns com "últimas 2 horas!" muito usado em escala levanta bandeira de plataforma. Usar deadlines reais com data explícita, não só número sem contexto.
- **Saúde 55+ (Douravita):** urgência não pode se atrelar a promessa de saúde ("última chance de curar sua osteoporose" = reprovado). Urgência só sobre a oferta comercial (preço, turma), nunca sobre o resultado clínico.

## Export Specs

- Formato: PNG (preferido para dígitos nítidos) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F343-{turma-slug}-{data}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- Countdown dinâmico real (Sendtric para e-mail, JS na landing) — no ad estático o número é fixo
- Logo alta-resolução
- Disclaimer "*próxima turma estimada para agosto/2026"
- URL / short link
- QR code para inscrição mobile

## Erros Comuns

1. **Countdown não é o maior elemento:** se a headline ou o CTA competem visualmente com o countdown, perde a função. Countdown DEVE ser o primeiro item que o olho encontra.
2. **Deadline genérico sem data explícita:** "últimas vagas!" sem dizer QUANDO fecha = sem urgência real. Data + hora exatas sempre.
3. **Reabrir depois que fechou:** queima reputação da marca por lançamentos inteiros à frente. Se a turma reabre, usar formato diferente (F341 Live Class extra, não outro Deadline).
