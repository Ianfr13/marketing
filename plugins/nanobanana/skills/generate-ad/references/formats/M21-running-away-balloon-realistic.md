---
id: M21
template_version: 2.0
name: Running Away Balloon (Realistic)
category: E-Commerce & DTC
subcategory: Meme — Photo Template
industry: multi
ad_type: meme-static
angles: [transformation, abandonar-habito, fomo, comparison]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 2
best_for: [brand-awareness, pattern-interrupt, meme-social, retargeting-leve, feed-native]
avoid_for: [premium-luxo, b2b-enterprise, compliance-rigida]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: horizontal }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,        name: "Instagram Feed",     aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,     name: "Instagram Stories",  aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_feed,        name: "Facebook Feed",      aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,     name: "Facebook Stories",   aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,     name: "Instagram Explore",  aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_marketplace, name: "Facebook Marketplace", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Meme — violam diretrizes editoriais native" }
    - { id: taboola_feed_square,    reason: "Meme — não é native content aceito" }
    - { id: taboola_midarticle,     reason: "Meme — native rejeita humor viral" }
    - { id: fb_right_column,        reason: "Baixa resolução perde texto Impact outline" }
    - { id: gdn_leaderboard,        reason: "728x90 — meme não lê em banner estreito" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para composição do meme" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: yt_masthead,            reason: "16:9 — meme é portrait-first" }
---

# Running Away Balloon (Realistic)

Meme foto-realista baseado no template "Running Away Balloon" — uma pessoa segurando uma corda e, ao lado, um balão flutuando para longe. Use para comunicar abandono de um hábito ruim / produto antigo em favor do novo. Angle central: transformação e FOMO leve.

## Psicologia

- **Reconhecimento + Pattern interrupt:** o cérebro identifica o template em <1s (familiaridade), prende a atenção para ler os rótulos e decodifica a mensagem como "conteúdo", não como anúncio.
- **Transformação personificada:** o balão = o hábito/produto que está indo embora; a pessoa = o usuário pós-mudança. Faz o viewer se identificar com o "depois".

## Visual DNA

**Paleta (fotográfica do template original):**
- Fundo externo: céu azul claro desbotado (#9EC7E4 a #C9E0F2)
- Pele/roupa: tons naturais, levemente desaturados (look de foto de celular antigo)
- Balão: vermelho saturado (#D92D20) ou cor do template original
- Texto panel label: branco puro (#FFFFFF) com outline preto (#000000) 6-8px

**Tipografia:**
- Labels estilo Impact bold caixa alta, letter-spacing 0, outline preto grosso — padrão meme clássico
- Fonte: Impact, Anton, Oswald Bold (fallback: qualquer sans-serif condensada black)

**Iluminação:** luz natural de dia nublado/aberto, key light difusa vinda do topo, sombras suaves (blur 30-40px, opacidade 20%). Mantém aspecto amador/snapshot — não iluminação de estúdio.

**Textura:** leve grão fotográfico (3-5% noise), compressão JPEG perceptível nos detalhes para reforçar estética meme "reencontrado na internet".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Enquadramento do template original preservado: pessoa à esquerda segurando a corda, balão subindo à direita
2. Label BRANCO com outline preto posicionado SOBRE a pessoa (rótulo 1, max 4 palavras) — representa o usuário/público
3. Label BRANCO com outline preto posicionado SOBRE o balão (rótulo 2, max 4 palavras) — representa o que está sendo deixado para trás
4. Rótulos ocupam 12-18% da altura do frame, alinhados horizontalmente com o elemento
5. Zero footer, zero logo, zero CTA dentro da imagem

**9:16 (vertical — ig_stories, fb_stories):**
- Template original é naturalmente horizontal; para 9:16, mantém a composição centralizada verticalmente com ~25% de espaço vazio em cima e embaixo (safe zones)
- Safe zones: top 250px e bottom 250px ficam em céu/fundo neutro
- Labels maiores em 9:16 para compensar a distância de leitura (altura ~14% do frame)
- Pessoa fica na parte inferior-central, balão sobe em direção ao topo

**16:9:** NÃO SUPORTADO. Meme é portrait/square-first; em wide perde impacto. Para campanha horizontal use formato estático equivalente (F-series comparison).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Use the "Running Away Balloon" meme photo template as the base image. Recreate the EXACT photographic composition, framing, lighting, and character positions from the template: a person standing outdoors holding a string, and a red balloon floating away into the sky beside them. Match the snapshot-style amateur photo aesthetic of the original meme, natural outdoor lighting under an open sky, slight JPEG-era grain, desaturated natural skin tones.

Add two panel labels in white Impact-style ultra-bold uppercase typography with thick black outline (6-8px), standard meme caption style:

Label on the person: "{LABEL_PERSON}" — positioned over or just above the person's head, max 4 words
Label on the balloon: "{LABEL_BALLOON}" — positioned over or near the floating balloon, max 4 words

The person represents the viewer after switching to {PRODUCT_NAME} (or adopting the new behavior). The balloon represents {OLD_THING_LEAVING} — the habit, product or problem being left behind.

STYLE:
- Photorealistic photograph, identical to the reference meme format
- Amateur snapshot look, NOT studio polish
- Correct spelling mandatory on all labels
- Output text in {LANGUAGE}
- Labels are flat white with solid black outline — no shadow, no gradient, no fill variation
- Keep the original meme composition intact — do not add props, logos, watermarks, CTAs, or extra characters
- Aspect ratio: {ASPECT_RATIO}

LAYER PRIORITY (if model must crop, keep in this order):
1. Person holding the string
2. Balloon in the sky
3. Label on the person
4. Label on the balloon
5. Surrounding sky/background
```

### Override 9:16 (Stories)

```
Recompose the template vertically while preserving the snapshot feel:
- Safe zones: avoid top 250px and bottom 250px
- Person positioned in lower-center (50-70% vertical range)
- Balloon floating in upper-center (15-40% vertical range)
- String connecting them runs diagonally through the middle
- Labels scaled ~30% larger than base to compensate for vertical viewing distance
- Keep sky/background continuous across the vertical frame

Everything else (palette, lighting, typography rules, meme look) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"bold"` / `"irreverent"` |
| `LABEL_PERSON` | sim | — | `"EU COM CREATINA"` (max 4 palavras) |
| `LABEL_BALLOON` | sim | — | `"MINHA PREGUIÇA DE TREINAR"` (max 4 palavras — simplificar se >4) |
| `OLD_THING_LEAVING` | sim | — | `"whey sem creatina"` / `"energético caro"` |
| `TONE` | sim | `"playful"` | `"playful"` / `"sarcastic"` / `"bold"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `TEMPLATE_REFERENCE_PATH` | sim | — | `"brand-assets/meme-references/realistic/running-away-balloon-template.png"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (identificação direta):**
```
Sabe aquele cansaço que batia toda tarde, depois do almoço?

Tomei creatina por 60 dias e ele foi embora. Literalmente.

Não é promessa, é mecanismo: creatina repõe energia celular (ATP) que o corpo perde com a idade. Quem passou dos 50 sente a diferença em 3-4 semanas.
```

**Primary Text — Variação B (tom sarcástico):**
```
Meu cansaço das 3h da tarde tchau 👋

60 dias de creatina e a preguiça virou balão solto.

Creatina Douravita 300g — 90 dias de consumo no pote.
```

**Primary Text — Variação C (prova social):**
```
12 mil pessoas já trocaram o "cansaço da idade" pela creatina mais pura do Brasil.

Não é milagre — é o suplemento com mais estudos científicos do mundo (700+ papers).

Pote de 300g, 90 dias rendendo.
```

**Título do anúncio (headline):**
- A: `Cansaço das 3h? Deixa partir.`
- B: `A creatina que 12 mil brasileiros já usam`
- C: `300g de creatina pura — R$ 89`

## Variações A/B do Formato

1. **V1 — Balão grande dominante:** aumenta o balão para ~40% do frame, reduz a figura humana. Dá peso emocional ao que está indo embora (bom para pain point forte). Usar quando `TONE: sarcastic`.
2. **V2 — Close-up na mão soltando:** recorta só a mão soltando a corda + balão subindo. Mais íntimo, funciona melhor em 9:16. Remove o corpo inteiro.
3. **V3 — Outdoor ensolarado:** substitui céu nublado por céu ensolarado saturado (#3B82F6), dá sensação de libertação/upgrade. Usar quando o ângulo é aspiracional (aposentadoria ativa, longevidade).

## Compliance (BR)

- **Meta Ads — Memes:** aprovação estável quando o produto/benefício está nos rótulos, não em footer. Evite rótulos que prometam resultado quantificável sem disclaimer.
- **CDC Art. 37:** o label não pode afirmar benefício não comprovado ("cura diabetes", "emagrece 10kg"). Manter em linguagem subjetiva ("meu cansaço", "minha preguiça").
- **ANVISA (se suplemento):** não usar palavras proibidas nos rótulos ("cura", "trata", "previne doença"). Foco em estilo de vida, não em alegação terapêutica.
- **Direito autoral do meme:** templates virais são de uso livre consolidado para adaptação; não usar personagens licenciados (ex.: Disney) dentro da composição.

## Export Specs

- Formato: PNG (preferido para preservar outline do texto) ou JPG 92% (arquivo <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `M21-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva se necessário:
- Logo da marca em miniatura (apenas se obrigatório por política interna — meme puro não usa)
- URL / short link
- Selos regulatórios (ANVISA, INMETRO)
- Hashtags dentro da imagem
- QR code ou CTA button sobre a imagem

## Erros Comuns

1. **Label com mais de 4 palavras:** meme perde legibilidade em thumbnail. Cortar até caber em uma linha só.
2. **Trocar o template original por nova composição:** se o modelo "criar" uma cena nova em vez de replicar o template, o reconhecimento do meme quebra. Forçar `TEMPLATE_REFERENCE_PATH` sempre.
3. **Promessa específica no label:** "PERDI 15KG" convida reprovação da Meta e da ANVISA. Manter abstrato ("meu cansaço", "minha preguiça").
