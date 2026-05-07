---
id: F271
template_version: 2.0
name: Community / Accountability Group
category: Saúde
subcategory: Community & Accountability
industry: health
ad_type: static
angles: [comunidade, pertencimento, accountability, grupo-fechado, identidade-social]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [lead-gen, community-enrollment, retention, brand-loyalty]
avoid_for: [bofu-hard-sale, solo-product-no-community, b2b-enterprise]
event_tags: [new-year, challenge-start, community-launch, january-reset]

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
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — grid de avatares + CTA parece promo, não content" }
    - { id: taboola_feed_square,    reason: "Native — convite a grupo fechado não se encaixa editorial" }
    - { id: taboola_midarticle,     reason: "Native — idem" }
    - { id: yt_masthead,            reason: "16:9 — mockup de grupo WhatsApp vertical não adapta wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — grid de avatares + CTA ilegível" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res desktop — avatares perdem nitidez" }
---

# Community / Accountability Group

Anúncio estático que promove entrada em um grupo de accountability (WhatsApp, Telegram, Discord, Circle). Hero visual: grid de avatares reais de membros + citação curta de um deles + contador "2.847 membros ativos". Usar para audiência que tentou sozinha e falhou — a comunidade é a "safety net" que resolve a falta de consistência. Formato alto em retenção de longo prazo (quem entra em grupo fica mais tempo que quem compra produto avulso).

## Psicologia

- **Identidade social de pertencimento:** entrar em grupo de pessoas com mesma meta sinaliza "sou desse tipo de pessoa agora" — efeito autoprofecia (Cialdini) trava o comportamento.
- **Accountability redução de abandono:** apenas 8% completam meta solo vs 65% em grupo com check-in (Statistic Brain). Gatilho de medo de "decepcionar o grupo" > medo de "decepcionar a si mesmo".

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde-menta suave (#D1FAE5), azul-céu (#DBEAFE) ou off-white (#FAFAFA)
- Accent: verde WhatsApp (#25D366) ou azul social (#3B82F6)
- Texto principal: grafite (#111827)
- Texto secundário: cinza médio (#6B7280)
- Avatares: variados (diversidade real de gênero/idade/etnia)
- CTA: verde WhatsApp sólido

**Tipografia:**
- Headline: sans-serif bold amigável (Inter Bold, Söhne Bold) 36-44pt caixa baixa
- Contador de membros: Inter Bold tabular 28-32pt
- Nome na citação: Inter SemiBold 16pt
- Citação: Inter Regular italic 16pt caixa baixa
- CTA: Inter Bold 22pt caixa alta tracking amplo

**Iluminação dos avatares:** simular fotos naturais de usuários — cada avatar com luz diferente (selfie natural, foto profissional, foto com família). Diversidade intencional. Drop shadow suave nos cards de avatar se necessário.

**Fundo:** sólido ou gradiente leve (2 tons próximos). Pode incluir elementos decorativos sutis (balão de mensagem semi-transparente, checkmark verde pequeno) para reforçar "grupo de chat".

**Saturação:** média-alta — paleta warm amigável. Accent verde/azul saturado. Avatares com cores naturais (pele, roupas) realistas.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 15%: Headline caixa baixa ("Você não tá sozinha nessa.")
2. Centro (60% largura/altura): grid de 9-12 avatares circulares (3×3 ou 4×3) com rostos reais diversos (pessoas 40-65, gêneros mistos), 1 avatar central maior com citação sobreposta
3. Abaixo do grid: "+ {PARTICIPANT_COUNT} membros ativos" em Inter Bold tabular
4. Citação destacada em card flutuante ao lado: "Entrei achando que não ia aguentar. Tô no dia 89." — Maria, 57
5. Base 15%: CTA verde WhatsApp "ENTRAR NO GRUPO" com ícone WhatsApp pequeno (opcional via pós-produção)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: Headline centralizado
- 25-55%: Grid de avatares em 3 colunas × 4 linhas + avatar hero maior no centro
- 55-75%: Contador de membros + citação destacada
- 75-90%: CTA verde full-width
- 90-100%: micro-copy "Grupo fechado no WhatsApp"

**16:9:** NÃO SUPORTADO. Grid de avatares é visualmente vertical — wide deixa a grade espalhada e sem hierarquia. Para 16:9 usar variante F269 (testimonial horizontal single-person).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a warm community-enrollment ad in {ASPECT_RATIO} aspect ratio for {COMMUNITY_NAME}.

COMPOSITION (horizontal layout):
- Background: soft mint green #D1FAE5 with very subtle dotted pattern at 3% opacity, warm friendly vibe
- Top (15% height): headline "{HEADLINE}" in Inter Bold lowercase, dark charcoal #111827, two lines maximum
- Center (60% width): grid of 9-12 circular avatar photos arranged 3×3 or 4×3, each avatar showing a different real-looking {MEMBER_DEMOGRAPHIC} person with natural selfie lighting, diverse ages ({AGE_RANGE}) and genders, soft drop shadow behind each avatar circle, one central avatar slightly larger than the others
- Overlay floating card beside the central avatar (rounded corners, white background with soft shadow): quote "{MEMBER_QUOTE}" in Inter italic lowercase, followed by member name and age "{MEMBER_NAME}, {MEMBER_AGE}" in Inter SemiBold
- Below the avatar grid: tabular number and text "+ {PARTICIPANT_COUNT} membros ativos" in Inter Bold dark charcoal
- Top-right corner: small chat-bubble decorative element in accent green at 30% opacity
- Bottom (15% height): full-width rounded CTA button in WhatsApp green #25D366 with white Inter Bold uppercase text "{CTA_TEXT}"

STYLE:
- Warm social community aesthetic, inviting friendly vibe
- Avatars have natural photographic lighting — text and UI are flat
- No aggressive promo elements, no urgency, feels like an invitation not a sale
- All typography solid flat colors with correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Central larger avatar with quote card
2. Surrounding avatar grid (can drop a few edge ones)
3. Headline
4. Participant counter
5. CTA button
6. Decorative chat bubble

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Headline "{HEADLINE}" centered, Inter Bold lowercase
- Middle (25-55%): Avatar grid 3 columns × 4 rows with central avatar enlarged
- Lower-middle (55-75%): Participant counter "+ {PARTICIPANT_COUNT} membros ativos" + floating quote card "{MEMBER_QUOTE}" with "{MEMBER_NAME}, {MEMBER_AGE}"
- Lower (75-90%): Full-width WhatsApp green CTA button "{CTA_TEXT}"
- Bottom (90-100%): micro-copy "Grupo fechado no WhatsApp" small gray

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `COMMUNITY_NAME` | sim | — | `"Grupo Douravita +55"` |
| `PRODUCT_CATEGORY` | sim | `"accountability-community"` | `"accountability-community"` / `"support-group"` / `"challenge-group"` |
| `PRODUCT_STYLE` | sim | `"warm-social"` | `"warm-social"` / `"athletic-peer-group"` / `"wellness-circle"` |
| `HEADLINE` | sim | — | `"Você não tá sozinha nessa."` |
| `MEMBER_DEMOGRAPHIC` | sim | — | `"Brazilian people in their 50s and 60s, diverse genders and ethnicities"` |
| `AGE_RANGE` | sim | `"45-65"` | `"45-65"` / `"30-50"` |
| `PARTICIPANT_COUNT` | sim | — | `"2.847"` / `"+8 mil"` |
| `MEMBER_QUOTE` | sim | — | `"Entrei achando que não ia aguentar. Tô no dia 89."` |
| `MEMBER_NAME` | sim | — | `"Maria"` |
| `MEMBER_AGE` | sim | — | `"57"` |
| `TONE` | sim | `"acolhedor-convite"` | `"acolhedor-convite"` / `"energetico"` / `"peer-support"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"ENTRAR NO GRUPO"` | `"QUERO PARTICIPAR"` / `"RECEBER O LINK"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BACKGROUND_TONE` | não | `"mint-green"` | `"sky-blue"` / `"off-white"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (acolhedor):**
```
Começar de novo depois dos 50 é mais fácil quando não é sozinha.

O Grupo Douravita reúne 2.847 brasileiros que decidiram cuidar da saúde juntos:

💬 Check-in diário no WhatsApp (2min)
🏋️ Planilha compartilhada de progresso
🧠 Lives semanais com a nutricionista
❤️ Gente que realmente entende

É grátis pra quem compra qualquer produto Douravita. Link na bio ou no botão.
```

**Primary Text — Variação B (testemunho):**
```
"Tentei creatina sozinha 3 vezes. Esqueci em 2 semanas toda vez."

— Maria, 57

Agora ela tá no dia 89 do desafio, no grupo fechado da Douravita. Com check-in diário, planilha e 2.847 outros brasileiros na mesma.

Abertura da próxima turma: segunda. Entra grátis com qualquer compra.
```

**Primary Text — Variação C (social proof):**
```
2.847 pessoas acima dos 50 já tomaram creatina por 30 dias seguidos esse ano.

Juntas, num grupo de WhatsApp. Check-in diário, suporte real, planilha de progresso.

O Grupo Douravita é grátis pra clientes. Link do próximo lote abre segunda.
```

**Título do anúncio (headline):**
- A: `Grupo de accountability +50`
- B: `2.847 juntos no desafio`
- C: `Não tá sozinha`

## Variações A/B do Formato

1. **V1 — Mockup WhatsApp:** substitua grid de avatares por mockup real de conversa WhatsApp com 4-5 mensagens curtas de membros (nomes, horários, avatares pequenos). Mais "sneak peek" do que "brochure" — melhor em audiência fria que precisa ver como é.
2. **V2 — Foto de encontro presencial:** foto de grupo real reunido (se for híbrido com eventos). Percepção "comunidade de verdade não só digital". Use se houver component offline.
3. **V3 — 3 testimonials em card:** remova grid, coloque 3 cards de testemunho (foto + nome + frase de 1 linha) em coluna. Mais denso em prova, melhor para mofu cético.

## Compliance (BR)

- **CDC Art. 37:** contador de participantes tem que ser real. "2.847 membros" precisa ser verificável, não número redondo inventado.
- **Meta Ads:** coleta de WhatsApp para grupo exige fluxo LGPD no formulário (checkbox consentimento), não só no click do ad.
- **LGPD:** fotos de membros no grid precisam ter autorização explícita de uso de imagem (formulário assinado). Fotos de banco são OK se licenciadas; fotos de "gente parecida" geradas por IA são aceitáveis se não se passa por pessoa real.
- **ANVISA:** grupo de accountability em si não é regulado, mas se combina com produto-saúde, o mesmo compliance do produto se aplica.

## Export Specs

- Formato: PNG (preferido, avatares circulares + texto crisp) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F271-{community-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Logo oficial WhatsApp / Telegram (brand guideline) — adicionar em Figma/Canva com logo oficial
- Logo da marca miniatura
- QR code para link do grupo
- Termos legais ("aceito receber mensagens")
- URL curta
- Ícone de cadeado ("grupo fechado") — adicionar em overlay

## Erros Comuns

1. **Avatares muito homogêneos:** se todos os rostos são mesma idade/gênero, perde realism de "comunidade de verdade". Diversidade intencional é critical.
2. **Contador inventado ("+10 mil"):** números redondos sem prova ativam ceticismo. Usar número específico ("2.847") e ter planilha interna pra provar se Meta pedir.
3. **Citação genérica ("recomendo pra todos"):** não soa autêntico. Preferir quote específico e um pouco "não polido" ("não ia aguentar", "tentei 3 vezes e falhei") — parece testemunho real.
