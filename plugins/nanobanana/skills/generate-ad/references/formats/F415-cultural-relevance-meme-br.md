---
id: F415
template_version: 2.0
name: Cultural Relevance / Meme BR
category: Lifestyle & Creator
subcategory: Cultural Meme (Brasil)
industry: multi
ad_type: static
angles: [humor, identificacao, viralizacao, cultural-relevance]
funnel_stages: [tofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [brand-awareness, engajamento-organico, reach, rejuvenescimento-marca]
avoid_for: [premium-luxo, b2b-enterprise, produto-regulado-critico]
event_tags: [meme-week, trending-week, dia-nao-oficial-br]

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
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — meme viola código editorial" }
    - { id: taboola_feed_square,    reason: "Native — humor direto não parece conteúdo" }
    - { id: taboola_midarticle,     reason: "Native — formato quebra experiência do artigo" }
    - { id: yt_masthead,            reason: "16:9 descontextualiza a piada visual" }
    - { id: fb_marketplace,         reason: "Contexto de compra direto não combina com humor" }
    - { id: gdn_leaderboard,        reason: "728x90 não comporta piada + produto" }
    - { id: gdn_mobile_banner,      reason: "320x50 mata qualquer setup de meme" }
    - { id: fb_right_column,        reason: "Low-res desktop apaga punchline visual" }
---

# Cultural Relevance / Meme BR

Anúncio estático que pega um meme brasileiro do momento (ou formato reconhecível — "a gente tá cansada", "não é coincidência", "ninguém perguntou mas", Bruxa Solange, etc.) e aplica ao produto sem descaracterizar o humor. Usar em topo de funil para quebrar cegueira de feed e gerar engajamento orgânico.

## Psicologia

- **Identificação cultural:** meme brasileiro viral ativa "sou eu" em milissegundos — a marca se associa ao afeto já existente pela referência.
- **Paradoxo da venda honesta:** ad que admite ser ad com humor gera mais confiança que ad "sério" — reduz reactância publicitária.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco off #FAFAFA ou amarelo meme #FFE04B (fundo WhatsApp-printscreen)
- Texto principal: preto puro #000000
- Destaque/call-out: vermelho #E94560 ou azul link #1D4ED8
- Produto: mantido em cor natural

**Tipografia:**
- Texto meme: Impact / Anton com contorno preto 3px, caixa alta (se estilo classic meme)
- OU Arial/Helvetica Bold se estilo "print de conversa" / "tweet"
- Headline/disclaimer: Inter Regular 16pt

**Iluminação do produto:** flat, sem drama. Produto inserido na composição como "elemento de zoeira" — pode ter máscara de corte rústica, outline preto 2px (estilo colagem), leve rotação.

**Sombras:** mínimas ou ausentes — estética "feito no Paint" / "feito no celular" é desejada.

**Fundo:** chapado ou template reconhecível (print de WhatsApp, tweet, notícia G1, conversa do grupo da família). Grain opcional 2%.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Template do meme ocupa ~70% do frame (ex: print de tweet, balão de fala, formato classic Impact)
2. Produto inserido como "resposta", "gabarito" ou punchline visual — ocupa canto inferior ou é elemento da piada
3. Small-print disclaimer no rodapé: "um anúncio da Douravita que não quer ser ignorado"
4. Sem CTA tradicional — o meme é o CTA (o engajamento vem nos comentários)
5. Logo pequeno top-right como "patrocinado"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: setup do meme (primeira parte da piada)
- 25-70%: desenvolvimento visual do meme
- 70-85%: punchline com produto inserido
- 85-95%: disclaimer pequeno "@douravita — ad honesto"
- Stickers/emojis nativos do Stories são bem-vindos visualmente

**16:9:** NÃO SUPORTADO. Memes BR são criados para retrato/quadrado — esticar wide quebra o ritmo visual da piada. Se precisar 16:9, usar F118 (Brand Humor Banner).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Brazilian meme-style ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}, referencing the meme format "{MEME_REFERENCE}".

COMPOSITION (horizontal layout):
- Background: {MEME_BACKGROUND_STYLE} (e.g., WhatsApp chat screenshot style with light green #DCF8C6 bubbles on off-white #FAFAFA, OR classic Impact-text meme with solid white background, OR simulated tweet card with black text on white)
- Top 60% of frame: the meme setup "{MEME_SETUP_TEXT}" in {MEME_FONT_STYLE}, large readable text, Brazilian Portuguese
- Bottom 35%: the punchline "{MEME_PUNCHLINE_TEXT}" with the product "{PRODUCT_HERO_VISUAL}" inserted as visual element, rough cut-out style (2px black outline, slight rotation 5 degrees, intentionally DIY aesthetic)
- Top-right corner: small muted "{BRAND_NAME}" text in gray with tiny "Patrocinado" label beneath
- Bottom strip (3%): disclaimer text in small gray "{SMALL_DISCLAIMER_PT}" in Inter Regular 14pt

STYLE:
- Authentic Brazilian meme aesthetic, slightly rough and handmade (not polished corporate)
- All text elements use solid flat colors with correct spelling mandatory
- Product feels inserted into a joke, not hero-shot — it is the punchline, not the star
- Color palette restrained to meme-familiar colors (WhatsApp green, Impact black, Twitter blue)
- No drop shadows on text, no gradients on backgrounds — flat digital native look
- Readable at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Meme setup text
2. Meme punchline with product
3. Brand name + patrocinado label
4. Background template
5. Disclaimer

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-35%): meme setup text "{MEME_SETUP_TEXT}", centered, large scale
- Middle (35-70%): visual development of the meme (main graphic / template body)
- Lower (70-85%): punchline "{MEME_PUNCHLINE_TEXT}" with product cut-out inserted
- Bottom strip (85-95%): small "@{BRAND_HANDLE} — ad honesto" disclaimer

Everything else (palette, font style, rough aesthetic) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `BRAND_HANDLE` | sim | — | `"douravita"` |
| `MEME_REFERENCE` | sim | — | `"o gabarito / a resposta certa"` |
| `MEME_BACKGROUND_STYLE` | sim | — | `"classic Impact meme with solid white background"` |
| `MEME_FONT_STYLE` | sim | — | `"Impact bold with 3px black outline, all uppercase"` |
| `MEME_SETUP_TEXT` | sim | — | `"QUANDO PERGUNTAM QUAL CREATINA EU TOMO"` |
| `MEME_PUNCHLINE_TEXT` | sim | — | `"O GABARITO"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black Douravita creatine jar with gold label, front-facing"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/beauty/tech/fashion/food) |
| `PRODUCT_STYLE` | sim | — | `"meme-casual"` (meme-casual/ironic/absurd) |
| `TONE` | sim | `"humor-brasileiro"` | `"humor-brasileiro"` / `"ironico"` / `"absurdo"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `SMALL_DISCLAIMER_PT` | não | `"um anúncio que não quer ser ignorado"` | `"eu sei, é um ad. lida."` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (auto-consciente):**
```
sim, é um ad. mas vai admitir que você quase salvou no rolo 😂

creatina douravita 300g — o gabarito que a academia toda usa.

link no bio ou "comprar agora" aí do lado 👉
```

**Primary Text — Variação B (direto playful):**
```
a gente podia ter feito um ad sério. com modelo musculoso. fundo cinza. "fórmula avançada".

a gente escolheu não.

creatina douravita 300g — o gabarito.
```

**Primary Text — Variação C (cultural BR):**
```
tem dia que o brasileiro não tá a fim de anúncio bonito, tá a fim de rir.

então toma: a creatina douravita 300g é O GABARITO e pronto.

(e tá 40% OFF, já que você parou aqui)
```

**Título do anúncio (headline):**
- A: `O gabarito da creatina`
- B: `Douravita — o gabarito`
- C: `A resposta certa é essa`

## Variações A/B do Formato

1. **V1 — Print de WhatsApp:** formato "conversa do grupo da família" com balões verdes/brancos, produto enviado como "figurinha" na última mensagem. Alta performance em audiência 35+.
2. **V2 — Tweet screenshot:** simular print de tweet viral com @ do perfil, verificação, curtidas fake realistas, produto citado no texto do tweet. Performance boa em audiência 18-34.
3. **V3 — Classic Impact meme:** duas partes (top + bottom text) com Impact branco contornado. Formato mais atemporal e reconhecível — menor risco de envelhecer rápido.

## Compliance (BR)

- **CDC + CONAR:** anúncio com humor ainda é anúncio — precisa ter indicação clara "patrocinado" / "anúncio" / "ad". Meta já marca automaticamente, mas reforçar no copy reduz reactância.
- **Meta Ads:** memes que citam marcas reais (Bruxa Solange, Nazaré, Faustão) podem ter problema de direitos. Preferir referências genéricas ("o gabarito", "não é coincidência") ou personagens próprios.
- **Produto saúde (Douravita):** humor não pode fazer claim terapêutico disfarçado. "O gabarito da creatina" = ok. "O gabarito pra você ficar forte" = pode gerar reprovação por claim de efeito.

## Export Specs

- Formato: PNG (preferido — preserva contorno de texto) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F415-{meme-slug}-{produto}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Emojis nativos do Instagram/Stories (modelo distorce)
- Stickers/GIFs (quando usado em Stories)
- Selo "Patrocinado" oficial do Meta (já aparece automaticamente no feed)
- URL / short link
- Logo grande da marca (propositalmente ausente — o joke mora na sutileza)
- Selos regulatórios ANVISA (obrigatório em pós se claim de saúde)

## Erros Comuns

1. **Meme "velho" (mais de 6 meses):** viralidade tem data. Se a referência saiu de moda, o ad parece cringe. Validar em TikTok/Twitter antes de rodar.
2. **Humor corporativo forçado:** "meme feito por diretor de marketing de 50 anos" é pior que ad sério. Se não confiar, contratar creator BR para ajustar tom.
3. **Produto como herói:** se o produto aparece maior que a piada, vira ad tradicional disfarçado — perde o benefício psicológico. Produto = punchline, não setup.
