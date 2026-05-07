---
id: F355
template_version: 2.0
name: Mobile Learning / Study Anywhere
category: EdTech, Courses & Coaching
subcategory: Convenience & Accessibility
industry: education
ad_type: static
angles: [conveniencia, flexibilidade, acessibilidade, mobile-first]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, objecao-tempo, retargeting, app-install]
avoid_for: [premium-luxo, brand-awareness-puro, cold-audience]
event_tags: [back-to-school, commute-season, launch]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical, recommended: true }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350" }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920", recommended: true }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — mockup de celular agressivo não combina com editorial" }
    - { id: taboola_feed_square,    reason: "Native — mockup de app parece retail/app ad" }
    - { id: taboola_midarticle,     reason: "Native — viola native content" }
    - { id: yt_masthead,            reason: "16:9 — mockup vertical de celular desperdiça wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — mockup de celular não cabe + texto" }
    - { id: gdn_mobile_banner,      reason: "320x50 — ilegível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_marketplace,         reason: "Marketplace é retail — curso mobile é off-topic" }
    - { id: fb_right_column,        reason: "Low-res — tela do app fica borrada" }
---

# Mobile Learning / Study Anywhere

Anúncio estático com mockup fotorealista de smartphone (mão segurando) mostrando a tela do curso/app. Cenário de uso real — caminhando no parque, no ônibus, na cama. Headline que remove objeção de tempo: "Aprenda em 10 minutos por dia". Usar para cursos online onde a fricção principal é "não tenho tempo".

## Psicologia

- **Redução de objeção ambiental:** ver o curso literalmente sendo consumido num contexto cotidiano quebra o "eu não tenho onde/quando estudar".
- **Prova de conveniência visual:** a mão segurando o celular faz o cérebro simular a experiência — efeito de ação motora antecipada eleva intenção de compra em 25-35%.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cenário real desfocado (bokeh de parque, janela de ônibus, quarto aconchegante) — tons terrosos suaves
- Overlay de cor: gradiente sutil na borda (10% opacidade) para legibilidade do texto
- Mockup do celular: moldura preta fosca (#1F1F1F), tela vibrante
- Tela do app: cores da marca do curso (azul #1E3A8A ou verde #059669)
- Headline: branco puro (#FFFFFF) com sombra texto sutil para contraste sobre o bokeh
- CTA: amarelo vivo (#FACC15) ou laranja (#F97316) com texto preto

**Tipografia:**
- Headline: Montserrat Bold caixa alta, 2 linhas
- Subheadline: Inter Medium, 1 linha
- Micro-benefits (3 bullets opcionais): Inter Medium
- Tela do app (mockup): Inter Regular para legibilidade em miniatura
- CTA: Montserrat Bold uppercase

**Iluminação:** cena fotorealista com luz natural soft — parece foto de lifestyle tirada com smartphone. Hora dourada preferida (manhã cedo ou fim de tarde). O celular na mão tem leve reflexo na tela (realismo) mas a UI permanece legível.

**Fundo:** bokeh real com blur de profundidade de campo (f/2.8 equivalente). 5% de grain fotográfico quente para sensação de "foto real no feed".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Cenário lifestyle ocupa 100% do fundo — ex.: pessoa no banco de parque segurando celular
2. Celular centralizado ou ligeiramente à direita (40% da largura)
3. Headline sobreposta top-left 25%: "APRENDA [SKILL]\nEM 10 MIN POR DIA"
4. Subheadline: "Do seu celular, quando quiser"
5. 3 bullets laterais (opcional) com ícones: celular / relógio / headset
6. CTA base 10%: "BAIXAR O APP" ou "COMEÇAR AGORA"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover) — RECOMENDADO:**
- Safe zones: avoid top 250px and bottom 250px
- Cenário vertical full-bleed (bokeh atrás)
- Celular central ocupando 50-60% da altura
- Top 15%: Headline centralizado
- 75-88%: 3 micro-benefits lado a lado OU subheadline
- 88-95%: CTA full-width

**16:9:** NÃO SUPORTADO. Formato é portrait-first (celular vertical dominante). Usar F349 (Payment Plan) ou F350 (Timeline) para wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a lifestyle Mobile Learning ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal lifestyle scene):
- Background: photorealistic lifestyle scene — {SCENE_DESCRIPTION} (ex: "person sitting on park bench in golden hour light holding a smartphone, warm bokeh background with trees and soft sunlight"), shot with f/2.8 shallow depth of field, 5% warm photographic grain, natural soft lighting
- Hand prominently holding a modern smartphone centered-right in the frame (40% width), phone screen fully visible and legible, matte black phone frame
- Phone screen displays a clean course app UI: top bar with course title "{COURSE_TITLE}" in {BRAND_COLOR}, thumbnail of a video lesson with play button, progress bar showing "{PROGRESS}", next lesson tile below with "{LESSON_TITLE}"
- Top-left 25% of image: headline "{HEADLINE}" in white #FFFFFF Montserrat Bold uppercase with subtle 2px dark text shadow for legibility, max 2 lines
- Below headline: subheadline "{SUBHEADLINE}" in white Inter Medium single line
- Optional: 3 small horizontal benefit pills with flat icons + micro-text "{BENEFIT_1}", "{BENEFIT_2}", "{BENEFIT_3}" placed lower-left
- Bottom 10%: CTA button "{CTA_TEXT}" in solid {CTA_COLOR} (#FACC15 yellow or #F97316 orange) with black bold text, rectangular rounded corners, centered or left-aligned

STYLE:
- Natural lifestyle photography, documentary/editorial look
- Phone UI is flat design, sharp and legible despite being in photo
- Warm golden hour color grading
- All text elements solid flat colors, correct spelling mandatory
- Scroll-stopping: headline readable at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Phone with app screen
2. Headline
3. CTA
4. Subheadline
5. Benefit pills (can be cropped)
6. Full lifestyle scene (ok to tighten)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical lifestyle layout:
- Safe zones: avoid top 250px and bottom 250px
- Full-bleed photorealistic scene, phone positioned centrally occupying 50-60% of image height
- Top 10-22%: Headline centered in white bold with subtle shadow
- Below headline: Subheadline centered single line
- 75-85%: Three small benefit pills side by side OR single micro-benefit line
- 88-95%: Full-width CTA button

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Bootcamp Longevidade Douravita"` |
| `PRODUCT_CATEGORY` | sim | `"digital-course"` | `"digital-course"` / `"app"` / `"membership"` |
| `PRODUCT_STYLE` | sim | `"lifestyle-natural"` | `"lifestyle-natural"` / `"modern-tech"` |
| `SCENE_DESCRIPTION` | sim | — | `"mature adult 55+ sitting on park bench in golden hour, warm bokeh"` |
| `COURSE_TITLE` | sim | — | `"Longevidade 55+"` |
| `BRAND_COLOR` | sim | `"#059669"` | `"#1E3A8A"` / `"#059669"` |
| `PROGRESS` | sim | `"Aula 3 de 24"` | `"45% concluído"` |
| `LESSON_TITLE` | sim | — | `"Módulo 2: Energia ao Acordar"` |
| `HEADLINE` | sim | — | `"APRENDA EM 10 MIN\nPOR DIA"` |
| `SUBHEADLINE` | sim | — | `"Do seu celular, quando quiser"` |
| `BENEFIT_1` | não | `"10 min/dia"` | — |
| `BENEFIT_2` | não | `"Offline"` | — |
| `BENEFIT_3` | não | `"Acesso vitalício"` | — |
| `CTA_TEXT` | não | `"COMEÇAR AGORA"` | `"BAIXAR O APP"` |
| `CTA_COLOR` | sim | `"#FACC15"` | `"#FACC15"` / `"#F97316"` |
| `TONE` | sim | `"relaxed-aspirational"` | `"relaxed-aspirational"` / `"energetic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"9:16"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (objeção tempo):**
```
"Eu não tenho tempo."

10 minutos.
É o que você precisa por dia.
No ônibus, no café, antes de dormir.

Bootcamp Longevidade — 100% pelo celular.
```

**Primary Text — Variação B (lifestyle):**
```
Imagina aprender longevidade na fila do banco, no parque ou antes de dormir.

Agora faz isso.

Curso completo no celular. 10 min por dia. Acesso vitalício.
```

**Primary Text — Variação C (direta):**
```
Baixe o app. Estude onde quiser. 10 min por dia.
Bootcamp Longevidade Douravita — só no celular.
```

**Título do anúncio (headline):**
- A: `Estude no celular, 10 min/dia`
- B: `Aprenda onde quiser`
- C: `Seu celular virou sua faculdade`

## Variações A/B do Formato

1. **V1 — Cena de Manhã:** pessoa tomando café no início do dia com o celular. Funciona melhor para audiência de rotina matinal/aposentada.
2. **V2 — Cena Outdoor Caminhada:** pessoa caminhando com fones + celular. Ativa conexão saúde + aprendizado. Bom para público fitness 55+.
3. **V3 — UI do App em Destaque:** reduza o cenário lifestyle a 30% e aumente a tela do app para 50% — mostra o produto em detalhe. Converte melhor em retargeting quente.

## Compliance (BR)

- **LGPD:** se o cenário usa pessoa real, obrigatório consentimento de imagem. Modelos em AI-generated NÃO devem ser passadas como "aluno real" na copy — isso vira propaganda enganosa.
- **CDC Art. 37:** "aprenda em 10 min/dia" precisa ser realista para o conteúdo. Se as aulas tem 45 min, a claim é enganosa.
- **Meta Ads:** política aceita mockups de app; problemas surgem quando a tela mostrada não corresponde ao produto real — manter fidelidade.

## Export Specs

- Formato: JPG 90% (cenário fotográfico comprime bem) ou PNG se UI dominar
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F355-{produto-slug}-{variante}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- UI perfeita do app (quase sempre sai com texto estranho — melhor gerar o phone vazio e inserir UI real em Figma)
- QR code
- Logo do curso em miniatura
- Seta dentro do CTA
- Badge de "App Store" / "Google Play" — adicionar em overlay
- URL

## Erros Comuns

1. **Tela do celular ilegível:** o modelo frequentemente borra a UI. Gere com UI simplificada e substitua por screenshot real em pós.
2. **Cenário clichê (modelo sorrindo para a câmera):** mata autenticidade. Prefira cena natural de uso — ele olhando para o celular, não para nós.
3. **Headline escondida no bokeh:** sem text shadow/backdrop, texto claro perde legibilidade em fundos variados. Sempre incluir shadow sutil ou faixa semi-opaca atrás.
