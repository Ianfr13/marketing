---
id: F338
template_version: 2.0
name: Student Success / Case Study
category: Educação
subcategory: EdTech, Courses & Coaching
industry: education
ad_type: static
angles:
- prova-social
- transformation
- case-study
- credibilidade
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- social-proof
- retargeting
- trust-building
avoid_for:
- cold-audience-desconfiada
- b2b-enterprise-formal
- premium-luxo
event_tags:
- launch
- cohort-open
- evergreen
- black-friday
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
    reason: Native — case com foto de aluno parece testimonial promocional
  - id: taboola_feed_square
    reason: Native — resultado numérico parece advertorial
  - id: yt_masthead
    reason: 16:9 — layout retrato+quote não escala
  - id: gdn_leaderboard
    reason: 728x90 — rosto + quote + número não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para storytelling visual
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — aspas e número ilegíveis
template_color_defaults:
  BG_PRIMARY: '#F8F9FA'
  BADGE_BG: '#10B981'
  BADGE_TEXT: '#1A1A2E'
  BG_PRIMARY_2: '#475569'
  ACCENT: '#10B981'
  CTA_BG: '#E94560'
  CTA_TEXT: '#FFFFFF'
---

# Student Success / Case Study

Anúncio estático com foto de um ex-aluno real + resultado concreto (número ou transformação) + quote curto sobre o antes/depois. É a prova social mais pesada do catálogo de EdTech — use em MOFU/BOFU para destravar conversão em audiência que já viu o curso mas ainda hesita.

## Psicologia

- **Identificação + transformação visível:** o prospect vê alguém parecido com ele contando como era antes e como está hoje — reduz "isso não funciona pra mim".
- **Resultado numérico concreto:** "saí de 0 para 20 clientes" ancora expectativa realista e dispara aspiração (efeito modelagem social de Bandura).

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white premium #F8F9FA ou bege quente #F5F0E8 (percepção testemunho/editorial)
- Faixa de destaque do resultado: verde sucesso (#10B981) ou azul confiança (#1E3A8A)
- Texto principal: cinza-grafite #1A1A2E
- Quote: itálico em cinza médio #475569
- Número-hero do resultado: verde sólido #10B981, 80-100pt
- CTA: coral (#E94560) ou azul (#1E3A8A) sólido com texto branco
- Tag "ALUNO" / "CASE": pequena pill em verde ou dourado

**Tipografia:**
- Nome do aluno: Montserrat Bold 32-40pt caixa alta
- Quote: Playfair Display Italic ou Lora Italic 28-36pt (humaniza)
- Número do resultado: Montserrat Black condensed 80-120pt
- Descrição do resultado: Inter SemiBold 22-26pt
- CTA: Montserrat Bold caixa alta 26pt

**Iluminação do retrato:** luz natural estilo "cliente real, não ator" — key light a 45° soft, preferencialmente luz de janela, sem studio flash duro. Expressão natural (sorriso genuíno, pode haver imperfeições). Fundo borrado (bokeh de ambiente doméstico ou casual, não studio).

**Fundo do card:** off-white com **3% noise/grain**, cantos com leve sombra interna (efeito card elevado, card-shadow 0 8px 24px rgba(0,0,0,0.08)).

**Saturação:** tons levemente dessaturados no retrato (look editorial), verde vivo no número-hero para atrair o olho.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Retrato do aluno à esquerda (38% da largura), recortado do peito para cima, expressão natural
2. Tag "ALUNO DA TURMA X" acima do nome
3. Nome do aluno + localização ("MARIA, 58 — RJ") no topo-direito
4. Aspas graúdas (") decorativas em cinza claro atrás do quote
5. Quote de 1-2 linhas centralizado à direita em itálico
6. Número-hero do resultado bottom-right em verde (ex: "+8kg DE MASSA" ou "20 CLIENTES/MÊS")
7. CTA na base full-width
8. Logo do curso discreto (bottom-left, 8% largura)

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: tag "ALUNO" + nome centralizado
- 10-45%: retrato grande centralizado (peito para cima)
- 45-70%: quote em itálico centralizado, entre aspas decorativas grandes
- 70-85%: número-hero em verde
- 85-95%: CTA full-width

**16:9:** NÃO SUPORTADO. Retrato + quote + número-hero perdem em wide. Para banner 16:9 use F331 (Testimonial Carousel horizontal) adaptado.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial Student Success / Case Study ad in {ASPECT_RATIO} aspect ratio for {COURSE_NAME}.

COMPOSITION (horizontal layout):
- Background: {BG_PRIMARY} with gentle card-shadow effect and subtle 3% grain, no banding
- Left 38% width: photorealistic natural portrait of {STUDENT_VISUAL}, framed from chest up, genuine warm smile, relaxed pose, natural window lighting from top-left at 45 degrees soft key, subtle shadow fill, bokeh of casual home or office behind, no studio flash look
- Top-right: small {BADGE_BG} pill tag "{CASE_TAG}" with white text, then student name "{STUDENT_NAME}" in bold uppercase graphite {BADGE_TEXT}, Montserrat Bold 32-40pt, and location line "{STUDENT_LOCATION}" smaller Inter Regular beneath
- Center-right: large decorative gray quote mark (") as background watermark, then student quote "{STUDENT_QUOTE}" in Playfair Display or Lora italic serif, {BG_PRIMARY_2}, 2 lines max
- Bottom-right: massive hero result "{HERO_RESULT}" in {ACCENT}, Montserrat Black condensed 80-120pt, for example "+8kg DE MASSA" or "20 CLIENTES/MÊS"
- Below hero result: short Inter SemiBold caption "{RESULT_CAPTION}" describing the transformation
- Bottom strip: full-width {CTA_BG} rectangular CTA button with white uppercase text "{CTA_TEXT}"
- Bottom-left: small course logo at 8% width

STYLE:
- Editorial testimonial aesthetic, warm human tone, trustworthy real-customer feel
- All text solid flat colors with correct spelling mandatory
- Only the portrait has photographic lighting — all UI elements are flat vector
- Not influencer-glossy, not stock-photo — looks like a real former student, age matches target
- Scroll-stopping at 200px thumbnail height
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Student portrait (face + chest)
2. Hero result number
3. Student quote
4. Student name + location
5. CTA
6. Result caption

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 10%: tag "{CASE_TAG}" + student name "{STUDENT_NAME}" + location centered
- Middle (10-45%): enlarged portrait centered, chest-up, natural lighting
- Middle-lower (45-70%): student quote in italic serif centered, decorative gray quote marks above
- Lower (70-85%): hero result "{HERO_RESULT}" in green #10B981 centered + caption below
- Bottom (85-95%): full-width coral CTA button

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `COURSE_NAME` | sim | — | `"Protocolo 55+ Douravita"` |
| `STUDENT_NAME` | sim | — | `"MARIA SILVA"` |
| `STUDENT_LOCATION` | sim | — | `"58 anos — Rio de Janeiro"` |
| `STUDENT_VISUAL` | sim | — | `"brazilian woman, late 50s, short silver hair, warm genuine smile, comfortable casual shirt, natural skin with age marks visible"` |
| `STUDENT_QUOTE` | sim | — | `"Achei que não daria tempo de recuperar minha força. Em 4 meses voltei a subir escada sem parar."` |
| `CASE_TAG` | sim | `"ALUNA"` | `"ALUNO"` / `"CASE DE SUCESSO"` / `"TURMA 12"` |
| `HERO_RESULT` | sim | — | `"+4kg DE MASSA"` |
| `RESULT_CAPTION` | sim | — | `"em 4 meses seguindo o protocolo"` |
| `CTA_TEXT` | sim | `"QUERO ESSE RESULTADO"` | `"INSCREVER AGORA"` |
| `TONE` | sim | `"warm-authentic"` | `"warm-authentic"` / `"editorial"` / `"inspirational"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `PRODUCT_CATEGORY` | sim | `"online-course"` | `"online-course"` / `"coaching"` / `"mentorship"` |
| `PRODUCT_STYLE` | sim | `"editorial-testimonial"` | `"editorial-testimonial"` / `"premium"` / `"casual"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `RESULT_COLOR_OVERRIDE` | não | `"#10B981"` | `"#1E3A8A"` (troca verde por azul) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (storytelling curto):**
```
A Maria tinha 58 anos e mal conseguia subir dois lances de escada sem descansar.

4 meses depois de começar o Protocolo 55+, ela ganhou 4kg de massa magra e voltou a caminhar 5km sem dor.

Não é mágica. É creatina + carga progressiva, do jeito certo.

Última semana de inscrições 👆
```

**Primary Text — Variação B (prova numérica):**
```
+4kg de massa magra. 58 anos. 4 meses.

Esse é o resultado real da Maria, aluna da Turma 12 do Protocolo 55+ Douravita.

Ela não é atleta. Nunca foi. Só seguiu o passo a passo.

Próxima turma abre domingo. Vagas limitadas.
```

**Primary Text — Variação C (quebra de objeção):**
```
"Na minha idade não adianta mais."

A Maria pensava exatamente isso aos 58.

Hoje ela tem +4kg de massa magra e recuperou força pra rotina.

Veja o caso completo e decide se faz sentido pra você 👆
```

**Título do anúncio (headline):**
- A: `+4kg de massa aos 58 anos`
- B: `Case real: Maria, Turma 12`
- C: `4 meses, 4kg, sem academia`

## Variações A/B do Formato

1. **V1 — Before/After Split:** divida a imagem em dois painéis verticais — esquerda "ANTES" (foto casual, desanimada) + direita "DEPOIS" (foto pós-transformação). Mantém quote e resultado embaixo unificando as duas metades.
2. **V2 — Quote Dominante:** reduza o retrato para 20% da largura (bottom-left como selo) e deixe o quote ocupar 60% da tela em grande tipografia. Bom para audiência mais literária / 45+ leitora.
3. **V3 — Paleta Dark Premium:** fundo grafite #1A1A2E, quote em branco, resultado em amarelo #FFD60A. Percepção "case-study corporativo / alta performance" — usar para cursos premium de coaching.

## Compliance (BR)

- **CDC + Art. 37:** resultados numéricos devem ser reais e verificáveis, com consentimento por escrito do aluno. Evitar cherry-picking extremo ("aluno top 1% como se fosse média"). Inclua micro-copy "*resultado individual, não garantia" no pós-processamento.
- **Meta Ads:** proibido before/after que sugira cura, emagrecimento dramático ou transformação corporal agressiva — políticas de saúde bloqueiam. Foco em habilidade ("voltou a subir escada"), não em imagem corporal.
- **LGPD:** foto e nome do aluno exigem autorização expressa de uso de imagem. Arquivar termo de cessão antes do ar.
- **Saúde 55+ (Douravita):** nunca atribuir à creatina "cura" ou "reversão" de condição clínica. Focar em performance funcional (escada, caminhada, carga).

## Export Specs

- Formato: PNG (preferido para pele editorial) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F338-{aluno-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- Disclaimer "*resultado individual, não garantido" em fonte 10pt
- Logo do curso alta-resolução (rodapé)
- Selo "CASE VERIFICADO" ou ícone de check oficial
- URL / short link
- QR code para landing

## Erros Comuns

1. **Quote genérico:** "Adorei o curso, mudou minha vida" não converte. Usar quote com conflito inicial ("Achei que não daria tempo...") + resultado concreto.
2. **Número sem contexto temporal:** "20 clientes" sem dizer em quanto tempo parece inflado. Sempre emoldurar: "em X meses".
3. **Foto de stock:** prospects reconhecem instantaneamente. Se não tem foto real do aluno, usar ilustração abstrata ou foto do próprio instrutor contando o case — nunca Unsplash genérico.
