---
id: G11
template_version: 2.0
name: Shareable Meme
category: DTC Creative
subcategory: Connection-Based
industry: multi
ad_type: dtc-creative
angles: [connection-humor, shareability, relatable-humor, viral-potential]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 4
text_heavy: true
generation_steps: 1
best_for: [viral-reach, brand-affinity, ig_feed, ig_explore, community-push]
avoid_for: [premium-luxury, b2b-enterprise, regulated-medical, conservative-audiences]
event_tags: [viral-moment, community-campaign, seasonal-humor]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: meme-classic, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: vertical-meme, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical-meme }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: yt_masthead,            reason: "16:9 — meme sobre TV não é formato nativo YT masthead" }
    - { id: gdn_leaderboard,        reason: "728x90 — meme não cabe com legibilidade" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível renderizar piada visual" }
    - { id: taboola_feed_thumbnail, reason: "Native — meme humor viola tom editorial" }
    - { id: fb_right_column,        reason: "Low-res — humor depende de legibilidade" }
---

# Shareable Meme

Ad construído como meme — visual + texto que faz o viewer rir, sentir "isso é exatamente comigo", e COMPARTILHAR com 3 amigos. O objetivo secundário é conversão; o objetivo primário é REACH via share orgânico. "A experiência de foursome que você sonha" (Dormify). "Me toda noite: só mais um episódio" (OLLY Sleep). Humor relatable do ICP, produto aparece discreto. Aumenta AOV porque share expande o funnel sem custo.

## Psicologia

- **Identity expression via share:** compartilhar meme = sinalizar pertencimento de tribo. "Eu sou esse tipo de pessoa que ri disso" → share = self-expression.
- **Humor + repetition = memorability:** ads engraçados ficam 4-5x mais na memória que ads sérios (Stanford Humor Research).
- **Exponential reach:** 1 share = 50-200 novos eyeballs sem custo de mídia. Meme ad bem feito tem CAC 3-5x menor que ad "sério" equivalente.
- **Parasocial brand bonding:** marca que "entende a piada da tribo" vira "amiga" → preferência vs competidores "sérios".

## Visual DNA

**Paleta:**
- Depende do meme — pode ser foto meme tradicional (high contrast, text white-on-black-bar clássico Impact), ilustração, ou composição editorial
- Produto geralmente pequeno, posicionado discretamente (canto, bolso, fora de foco)
- Cores podem ser vibrantes/humor-pop ou monocromáticas dependendo do tom

**Formatos de meme suportados:**
1. **"Me [situação]" format:** foto que personifica um momento relatable, legenda topo/base estilo meme clássico
2. **Two-panel comparison:** "POV: tua rotina antes / POV: tua rotina com [produto]" — humor de contraste
3. **Expectation vs Reality:** "O que eu planejei fazer aos 60 / O que eu realmente faço aos 60" — com produto no panel "reality"
4. **Relatable Screenshot:** imagem que simula tweet/WhatsApp/SMS real com piada identitária
5. **Drake Meme-Adjacent:** 2 painéis "Drake recusando / Drake aprovando" — versão ilustrada ou editorial
6. **Reaction Image:** foto reação + legenda que descreve o momento específico da rotina do ICP

**Tipografia (crítica para meme):**
- Impact caps branco com outline preto (meme clássico) OU Helvetica Neue Bold caps branco (meme moderno)
- Tamanho: 8-12% da altura do texto
- Posição: top + bottom (Impact clássico) OU uma linha só dominante
- Tracking apertado, alinhamento centralizado

**Iluminação:**
- Foto meme usa "feel de foto amadora real" (luz de smartphone, flash chapado, ambiente cotidiano) MESMO que seja art-directed por trás
- Deliberadamente anti-polish em alguns casos — o charme do meme é autenticidade aparente

**Modelo (se foto realista):**
- Expressão exagerada mas genuína (blasé irônico, drama cômico, resignação humorística)
- Gestos específicos do momento representado
- Roupas cotidianas do ICP (pijama, roupa de casa, uniforme de trabalho)

## Layout por Aspect Ratio

**1:1 (ig_explore — ideal para meme clássico):**
- Imagem ocupa 100% com text overlay top + bottom (ou apenas uma faixa)
- Produto pode aparecer pequeno no canto inferior

**4:5 (ig_feed, fb_feed — recomendado):**
- Mesma lógica + 10% mais altura para texto
- Se é two-panel, panels horizontais empilhados ocupando 50% cada

**9:16 (stories/reels/shorts):**
- Meme vertical: texto em top safe zone + imagem central + text na bottom safe zone
- Ideal para relatable screenshot format

**16:9:** NÃO SUPORTADO. Meme precisa verticalidade/quadrado para feel "mobile-first".

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
You are a world-class creative strategist and commercial photographer creating a bold, conceptual Shareable Meme advertisement for {BRAND_NAME}. This is NOT a traditional polished ad — this is an ad that has to LOOK and FEEL like an organic meme someone would actually share with their friends. Think OLLY's "3am scroll" meme ads, Liquid Death's absurdist IG posts, Dormify's dorm-life relatable memes.

THE CONCEPT: {MEME_CONCEPT_SENTENCE}. The ad speaks directly to a specific shared experience of the {ICP_SHORT} — something they'll see and instantly say "LMAO that's literally me" and send to 3 friends with the same lifestyle.

MEME FORMAT: {MEME_FORMAT}
- If "me/pov format": a single photo with top caption in white Impact caps with black outline reading "{TOP_CAPTION}" and bottom caption "{BOTTOM_CAPTION}"
- If "two-panel": image split into top half / bottom half (or left/right for 1:1), each with its own caption
- If "expectation-vs-reality": split panels labeled "WHAT I THOUGHT RETIREMENT WAS" / "WHAT RETIREMENT ACTUALLY IS" or similar
- If "relatable-screenshot": styled as a WhatsApp or SMS conversation screenshot with realistic UI elements
- If "reaction-image": a single photo of the model reacting (exaggerated but genuine expression) with caption describing the specific moment

COMPOSITION ({ASPECT_RATIO}):
- Visual scene: {VISUAL_SCENE_DESCRIPTION}
- Model(s): {MODEL_DESCRIPTION_FOR_MEME}
- Setting: {MEME_SETTING} — real, lived-in, cotidian, NOT studio
- Product placement: {PRODUCT_PLACEMENT_IN_MEME} — small, discreet, often off-center or in peripheral vision — the product is NOT the star, the JOKE is
- Meme text overlay:
  - Top caption: "{TOP_CAPTION}" in white Impact (or Helvetica Neue Bold) caps with 3-4px black outline, centered, 10% image height, tracking tight
  - Bottom caption: "{BOTTOM_CAPTION}" in same typography, centered, same size
  - OR if single caption: "{SINGLE_CAPTION}" positioned at {CAPTION_POSITION}

TYPOGRAPHY RULES:
- Classic meme: Impact caps, white fill, black 3-4px stroke outline — the Impact-with-outline look is instantly recognizable as "meme"
- Modern meme: Helvetica Neue Bold caps with subtle black drop shadow — more "IG native"
- Text color: white #FFFFFF ON outlined (impossible to misread against any background)
- No italics, no serifs, no fancy fonts — the uglier the meme font, the funnier

LIGHTING & VISUAL FEEL:
- Deliberately "amateur smartphone feel" — slight hard flash, cotidian ambient light, NOT studio glamour
- Feels CAPTURED not COMPOSED — even if art-directed underneath
- Slight color noise/grain allowed — evokes "real photo posted online"
- If using illustrated panels: hand-drawn cartoon feel, simple colors, Drake-meme-adjacent aesthetic

HYPERREAL TEXTURES (when photorealistic):
- Real cotidian textures: pillow creases, couch cushions, kitchen mess, pajamas with visible wear
- Genuine but exaggerated expressions
- Product label legible when visible

REFERENCE IMAGE 1 (must follow if provided): This is the ACTUAL product. Reproduce the packaging with photographic accuracy when it appears in the frame (even if small).

COLOR DISCIPLINE:
- Meme colors typically vibrant and everyday — no monochromatic commitment required like G01
- Product retains true packaging colors
- Text: white with black outline (classic) or white with drop shadow (modern)

ANTI-GENERIC DIRECTIVE:
This should NOT look like a polished brand ad. This should look like someone screenshot a real moment from their life, added a caption, and posted it because it was too relatable not to share. If the lighting is studio-clean, dirty it up. If the model's pose is catalog-stiff, push to exaggerated-candid. The meme succeeds when someone sees it and can't tell immediately it's a branded ad — they just know it's HILARIOUS and THEIR LIFE.

Text crisp, legible, correctly spelled in {LANGUAGE}. ONE typo in a meme = instant failure.

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical meme format respecting Meta safe zones:
- Top safe zone (10-22%): top caption
- Center dominant (25-78%): meme image/scene
- Bottom safe zone (82-90%): bottom caption
- Product if present in mid-scene at 50-65% vertical
- Everything else (typography, amateur-feel lighting, anti-generic) identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil DOURAVITA CREATINA label, 300g"` |
| `ICP_SHORT` | sim | — | `"brasileiros 55+"` / `"aposentados ativos"` / `"vovós whatsapp"` |
| `MEME_CONCEPT_SENTENCE` | sim | — | `"a sarcastic 'me vs. reality' meme about being 60+ and everyone assuming you're going to sit in a chair watching novela all day"` |
| `MEME_FORMAT` | sim | — | `"me/pov format"` / `"two-panel"` / `"expectation-vs-reality"` / `"relatable-screenshot"` / `"reaction-image"` |
| `VISUAL_SCENE_DESCRIPTION` | sim | — | `"a 62-year-old Brazilian woman in active workout clothes, doing a plank on her living room mat, looking at the camera with a mock-annoyed expression as if saying 'told you so'"` |
| `MODEL_DESCRIPTION_FOR_MEME` | sim | — | `"a 60-year-old Brazilian woman with natural silver hair in a ponytail, wearing bright workout leggings and a tank top, face showing realistic age lines, genuine smirk of 'I proved you wrong'"` |
| `MEME_SETTING` | sim | — | `"her living room with a yoga mat, a plant in background, afternoon light coming through the window, everyday home mess visible (a water bottle, a towel, remote control on couch)"` |
| `PRODUCT_PLACEMENT_IN_MEME` | sim | — | `"the creatina jar visible on the edge of the coffee table behind her, slightly out of focus but label readable, as part of the daily scene"` |
| `TOP_CAPTION` | sim | — | `"MEUS FILHOS:"` |
| `BOTTOM_CAPTION` | sim | — | `"'MÃE, NÃO SE ESFORCE DEMAIS'"` |
| `SINGLE_CAPTION` | não | — | — |
| `CAPTION_POSITION` | não | — | — |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (sarcasm reinforce):**
```
Meus filhos ainda não entenderam. 💅

Vovó aos 62 > vocês aos 30. Só tô falando. 🤷‍♀️

Creatina Douravita 300g — o segredo da galera que "não deveria fazer tanta coisa na idade."
```

**Primary Text — Variação B (conversion through humor):**
```
Encaminha esse post pro teu filho que te manda áudio de 7 minutos falando pra tu "não exagerar."

Aos 60+ a gente faz plank, caminha 5km, cuida do neto E toma Creatina Douravita.
Que seja.
```

**Primary Text — Variação C (community rally):**
```
Se você é dos 60+ que todo mundo subestima, compartilha com uma amiga que se encaixa.

Creatina Douravita 300g é feita pra quem não pediu conselho pra envelhecer devagar.
R$ 89, 3 meses de pote, pureza laboratorial.
```

**Título do anúncio (headline):**
- A: `Vovó aos 62 > vocês aos 30`
- B: `Eles não entendem`
- C: `Pra vovós que não param`

## Variações A/B do Formato

1. **V1 — Two-Panel "Expectation vs Reality":** painel 1 = "O que meu filho acha que eu faço aos 60" (mostra idoso parado na cadeira assistindo tv), painel 2 = "O que eu realmente faço" (mostra caminhada/academia/dança).
2. **V2 — Relatable WhatsApp Screenshot:** simula conversa WhatsApp entre mãe 60+ e filho — "Filho: mãe tu tá fazendo academia? / Mãe: sim filho / Filho: não exagera / Mãe: [foto da Creatina Douravita]".
3. **V3 — "Nobody / Me" format:** "NINGUÉM: ... / NINGUÉM ABSOLUTAMENTE NINGUÉM: ... / VOVÓ AOS 62 DEPOIS DA CREATINA: [foto fazendo plank]".
4. **V4 — Drake-style Two-Panel:** painel 1 Drake refusing "achar que vou parar aos 60", painel 2 Drake approving "Creatina + caminhada + vovô rock". Versão ilustrada OU com personagem real brasileiro.
5. **V5 — POV Reaction:** foto close de senhora 60+ olhando pra câmera com cara de "sério?" + caption "POV: TEU MÉDICO ME DISSE PRA 'IR MAIS DEVAGAR'".
6. **V6 — Geração Z Reverse:** vovó zoando neto Gen Z — "NETO: TÔ MUITO CANSADO / VOVÓ 62 ANOS, 2 DOSES DE CREATINA: [jumps over neto]".

## Compliance (BR)

- **Saúde/Suplementos (ANVISA):** meme não pode fazer claim médico. "Faz plank aos 60" é demonstração de atividade, não claim médico — OK.
- **Meta Ads:** memes são bem performados MAS podem ser reprovados se piada parecer "body-shaming" ou "idade-shaming". Cuidado com tom — humor tem que ser PRO-ICP, não contra.
- **CONAR:** meme sarcástico que explicitamente critica recomendação médica ("tu médico tá errado") pode ser problematizado. Preferir sarcasm contra "os filhos" ou "estereótipo geral", não contra autoridade.
- **Douravita 55+:** tom de meme tem que ser EMPOWERING 55+ ("somos mais fortes do que acham"), nunca ridicularizar 55+ ("vovó confusa com tecnologia" = aliena). Testar internamente com 3 pessoas 55+ antes de publicar.

## Export Specs

- Formato: PNG (texto meme precisa nitidez absoluta) ou JPG 92%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `G11-{produto-slug}-{meme-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Text overlay final em Figma (Impact com outline preto é difícil de Nano Banana renderizar perfeitamente — fazer manual)
- Logo de marca MUITO pequeno no rodapé (ou omitir — memes orgânicos raramente têm logo grande)
- Se é "screenshot" format, UI do WhatsApp/SMS em overlay (fontes SF Pro / Roboto próprias da Apple/Google)
- Adicionar "grain" em Lightroom se imagem saiu polida demais

## Erros Comuns

1. **Piada que não é meme:** "Creatina é importante haha" não é meme. Meme exige tensão cômica: expectation vs reality, ironia, absurdo relatable.
2. **Produto grande demais:** meme vira propaganda óbvia. Produto pequeno/discreto, piada é a estrela.
3. **Tom corporativo:** "Divirta-se com Creatina Douravita!" mata meme. Tom tem que ser casual, autentico, quase "não-branded".
4. **Humor que aliena ICP:** piada sobre "vovó confusa" vende para Gen Z mas aliena 55+ (que é quem compra). Humor tem que ser PELO ICP, não sobre ele.
5. **Tipografia errada:** Arial normal destrói meme. Impact caps com outline OU Helvetica Neue Bold.
6. **Lighting estúdio:** meme amador-feel + lighting de catálogo = dissonância. Dirty the lighting — amateur smartphone feel.
7. **Texto longo:** meme eficaz tem 3-8 palavras por caption. "COMO EU ME SINTO QUANDO MINHA FAMÍLIA..." já é overkill.
