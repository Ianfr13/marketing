---
id: F430
template_version: 2.0
name: Factory / Making-Of Process
category: Launches & Crowdfunding
subcategory: Transparency & Behind-the-Scenes
industry: multi
ad_type: static
angles: [transparencia, autoridade, qualidade, bastidores]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, autoridade, construcao-confianca, launch]
avoid_for: [flash-sale, bofu-puro, cold-audience-retail]
event_tags: [launch, brand-campaign, founders-story]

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
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumbnail", aspect: "16:9", pixels: "1200x628" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: yt_masthead,            reason: "Cena vertical de fábrica perde contexto em wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — cena documental não lê em banner estreito" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem resolução para textura industrial" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res desktop perde o grão fotográfico documental" }
---

# Factory / Making-Of Process

Anúncio estático documental que mostra a fábrica ou a bancada onde o produto é feito, com foco em textura, mãos trabalhando e equipamento industrial/artesanal. Usar para construir autoridade em lançamento, quebrar objeção de "é confiável?" e gerar engajamento orgânico em audiência fria.

## Psicologia

- **Transparência = Confiança:** ver como o produto é feito reduz ceticismo e aumenta o valor percebido — o cérebro trata visibilidade como garantia.
- **Efeito IKEA + Prova de Esforço:** mostrar processo dispara reciprocidade — "tanto trabalho por trás, deve ser bom" — especialmente em categorias com desconfiança (suplemento, food).

## Visual DNA

**Paleta (uso exato):**
- Base do ambiente: cinzas industriais (#2A2E35, #4B5563)
- Aço inoxidável / equipamento: #C0C7D0 com highlights #F3F4F6
- Luz de janela / ambiente quente: âmbar #F59E0B aplicado como rim light
- Texto sobreposto: branco #FFFFFF sobre faixa preta 70% opacity
- Acento de marca: aplicar em um único detalhe (rótulo, etiqueta, EPI)

**Tipografia:**
- Headline: Inter SemiBold caixa baixa, minimalista (documental, não gritada)
- Pequeno label "MADE IN [LOCAL]" em DM Mono Bold maiúsculas

**Iluminação:** key light dura vinda de janela industrial lateral (45° acima), fill natural quente, specular em metal brunido. Preservar sombras profundas para dramatização documental. Shadow na figura humana: ângulo 30°, blur 40px, opacidade 45%.

**Fundo:** profundidade de campo rasa (f/2.8-f/4) com bokeh de luminárias ao fundo; grão de filme 8% para estética editorial (Monocle / NYT Style Mag).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Cena documental ocupa 100% do frame (sem caixas sobrepostas cheias)
2. Foco em mãos enluvadas manuseando matéria-prima ou máquina
3. Headline em faixa preta 70% na base, max 7 palavras
4. Label pequeno "MADE IN [LOCAL]" no canto superior-esquerdo
5. Produto finalizado em pequeno inset circular inferior-direito (opcional)
6. Sem CTA visual — CTA vai no copy do post

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 0-15%: label "MADE IN [LOCAL]" e logo pequeno
- 15-75%: cena vertical (máquina em altura, operador, ou close em produto sendo tampado)
- 75-88%: headline curta em faixa preta
- 88-100%: mini-inset do produto final + micro-CTA

**16:9:** NÃO SUPORTADO no feed. Para placement Taboola 16:9, usar crop horizontal da mesma cena — mas não recomendado como primário.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a documentary-style behind-the-scenes ad in {ASPECT_RATIO} aspect ratio showing the making-of process of {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Full-frame cinematic shot of a {FACTORY_TYPE} environment (clean industrial workshop / artisan bench / laboratory)
- Foreground: close-up of gloved hands or skilled hands performing a key step in the {PROCESS_ACTION} (e.g. weighing powder, sealing a jar, inspecting a label)
- Mid-ground: {EQUIPMENT_DETAIL} (stainless steel machinery / lab glassware / industrial mixer) with brushed metal surfaces catching hard side light
- Background: shallow depth of field, bokeh from overhead industrial pendant lights, slight warm haze
- Lighting: hard key light from a large industrial window at 45 degrees upper-left, warm amber rim light #F59E0B, deep natural shadows preserved for dramatic documentary feel
- Color grade: muted cool gray base (#2A2E35, #4B5563) with warm amber highlights, editorial photography tone (Monocle / NYT Style Mag)
- 8% film grain overlay for authentic documentary texture
- Bottom 15%: semi-transparent black bar 70% opacity with white headline "{HEADLINE}" in Inter SemiBold sentence-case
- Top-left corner: tiny monospace label "MADE IN {LOCATION}" in DM Mono Bold uppercase, white
- Optional bottom-right circular inset (15% size): the finished {PRODUCT_NAME} photographed cleanly, clear glass border

STYLE:
- Documentary editorial photography, shallow f/2.8 depth of field
- All text in solid flat colors, correct spelling mandatory
- Hands and skin tones natural and believable, no uncanny CGI feel
- Product label visible and legible even in background shots
- Mobile-first legibility: headline readable at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Hands performing the process action
2. Key equipment detail
3. Headline bar
4. MADE IN label
5. Finished product inset (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical documentary layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 0-15%: MADE IN {LOCATION} label top-left, small brand logo top-right
- Middle 15-75%: vertical-crop cinematic scene — either a tall shot of industrial equipment with a worker in frame, or an over-the-shoulder vertical of hands performing {PROCESS_ACTION}
- Lower 75-88%: black 70% opacity bar with headline "{HEADLINE}"
- Bottom 88-100%: circular inset of the finished {PRODUCT_NAME} + small white CTA "{CTA_TEXT}"

Everything else (grading, lighting, grain, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"artisanal"` | `"artisanal"` / `"industrial"` / `"lab-precision"` |
| `FACTORY_TYPE` | sim | — | `"clean pharmaceutical laboratory with stainless benches"` |
| `PROCESS_ACTION` | sim | — | `"weighing creatine monohydrate on a digital lab scale"` |
| `EQUIPMENT_DETAIL` | sim | — | `"stainless-steel powder filling machine with digital readout"` |
| `LOCATION` | sim | `"BRAZIL"` | `"SÃO PAULO"` / `"BRAZIL"` |
| `HEADLINE` | sim | — | `"Cada pote é pesado à mão."` |
| `TONE` | sim | `"documentary"` | `"documentary"` / `"artisan-warm"` / `"precision-lab"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | não | `"CONHECER A FÁBRICA"` | `"VER PROCESSO"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_ACCENT_COLOR` | não | `"#F59E0B"` | `"#1E3A8A"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (transparência):**
```
Nosso laboratório em São Paulo segue protocolo farmacêutico.

Cada pote de Creatina Douravita é:
✅ Pesado 3 vezes (±0,01g)
✅ Testado por lote
✅ Lacrado e rastreado

Não é marketing. É o mínimo que você merece.
```

**Primary Text — Variação B (founder / autoridade):**
```
Antes de vender, a gente faz. E antes de fazer, a gente testa.

A creatina que chega na sua casa passou por 7 etapas de controle — mesmo padrão exigido para medicamentos.

Transparência é o nosso diferencial.
```

**Primary Text — Variação C (curiosidade):**
```
A maioria das marcas não quer que você veja isso. 👀

A gente abre as portas do laboratório pra provar que qualidade não é storytelling — é processo.

Deslize e conheça como sua creatina é feita.
```

**Título do anúncio (headline):**
- A: `Feito à vista, não à venda`
- B: `Padrão farmacêutico, preço justo`
- C: `Conheça nosso laboratório`

## Variações A/B do Formato

1. **V1 — Close Macro em Matéria-Prima:** substituir cena de fábrica por macro extremo do pó/grão/ingrediente puro sobre bancada cinza, com headline "CREATINA 99,9% PURA". Zero operador humano — foco em produto cru.
2. **V2 — Retrato do Fundador na Bancada:** incluir o fundador (meia-idade, avental branco, postura calma) olhando direto para a câmera, com o produto em processo ao fundo. Transfere autoridade pessoal.
3. **V3 — Split Process / Product:** metade do frame mostra processo (fábrica), outra metade mostra resultado final (pote fechado sobre fundo limpo). Antes/depois industrial.

## Compliance (BR)

- **CDC + Art. 37:** se a imagem mostra "fábrica própria", a empresa precisa efetivamente produzir internamente — imagem de fábrica terceirizada rotulada como própria = publicidade enganosa.
- **Meta Ads:** cenas com EPI/jaleco são aprovadas. Evitar imagens de máquinas perigosas em operação sem EPI visível (reprovado em revisão manual).
- **ANVISA (suplemento Douravita):** não prometer efeito terapêutico; focar em "qualidade do processo", não em "cura" ou "emagrecimento".

## Export Specs

- Formato: PNG (preservar nuances de sombra) ou JPG 92% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F430-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em miniatura (rodapé)
- Selo de certificação (ISO, GMP, ANVISA)
- URL / short link
- Legal fine print ("*consulte site")
- Ícone de play (se usar como thumb de vídeo depois)
- QR code

## Erros Comuns

1. **Estética "stock corporativo":** fábrica limpa demais, iluminação fluorescente fria, pessoas sorrindo pra câmera — descaracteriza documental e vira propaganda B2B. Use grão de filme e sombras naturais.
2. **Headline promocional:** "30% OFF" ou "COMPRE AGORA" quebram o tom documental. Headline deve ser contemplativa ("Cada pote é pesado à mão.").
3. **Produto ausente:** se o espectador não consegue associar a cena com o produto (sem rótulo visível, sem inset), o anúncio constrói autoridade mas não converte.
