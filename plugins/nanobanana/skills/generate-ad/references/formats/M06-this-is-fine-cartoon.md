---
id: M06
template_version: 2.0
name: This Is Fine (Cartoon)
category: Meme & Native Social
subcategory: Denial-Pain Meme
industry: multi
ad_type: meme-static
angles:
- denial-pain
- call-out
- identity
- humor
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- engagement
- call-out
- pain-activation
- brand-awareness
avoid_for:
- premium-luxo
- b2b-enterprise
- audiencia-sensivel-saude-mental
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: horizontal
    recommended: true
  '4:5':
    pixels: 1080x1350
    layout: horizontal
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
    recommended: true
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — meme viola editorial
  - id: taboola_feed_square
    reason: Native
  - id: taboola_midarticle
    reason: Native
  - id: fb_right_column
    reason: Low-res
  - id: gdn_leaderboard
    reason: 728x90 — cena horizontal ampla não cabe
  - id: gdn_mobile_banner
    reason: 320x50 — impossível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: yt_masthead
    reason: 16:9 — composição vertical do fogo perde
template_color_defaults:
  BORDER: '#FFFFFF'
  ACCENT: '#C08A5B'
  BG_PRIMARY: '#E65100'
  BG_SECONDARY: '#F2A800'
  BG_SECONDARY_2: '#7E7E7E'
---

# This Is Fine (Cartoon)

Meme estático em formato This Is Fine ilustrado. Um cachorro cartoon sentado a uma mesa, xícara de café na pata, sala pegando fogo ao redor — balão de fala "isso é normal". Use para evidenciar que o cliente está em negação sobre uma dor concreta que o produto resolve.

## Psicologia

- **Reconhecimento de negação:** o cliente se identifica imediatamente com o cachorro; a dor escondida vira visível sem agressão direta.
- **Humor como permissão:** transforma uma verdade incômoda em algo engraçado, reduzindo resistência ao pitch.

## Visual DNA

**Paleta:**
- Fundo cena: amarelo fogo (#F2A800) no chão + laranja (#E65100) nas chamas, com cinza fumaça (#7E7E7E)
- Cachorro: marrom claro bege (#C08A5B), chapéu redondo verde (#558B2F) ou marrom
- Xícara: branca (#FFFFFF) com detalhe marrom
- Balão de fala: branco com contorno preto
- Texto: preto sólido (#000000)

**Tipografia:**
- Balão de fala: sans-serif humanist bold, caixa alta moderada
- Label superior (opcional): Impact branco com contorno preto

**Iluminação:** flat cartoon. Leve brilho laranja (reflex das chamas) no cachorro.

**Sombra:** contorno 3-4px preto. Leve sombra sob o cachorro.

**Fundo:** chamas desenhadas flat com 2-3 tons de laranja/amarelo. Fumaça cinza nos cantos.

**Saturação:** alta nas chamas (quente), moderada no cachorro.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Cena única centralizada
2. Topo 10-20%: label opcional ("EU LIDANDO COM {PAIN_TOPIC}") em Impact branco com outline preto
3. Centro 50-70%: cachorro de chapéu sentado à mesa com xícara, chamas ao redor (ocupando ~40% da imagem em volta)
4. Balão de fala saindo da boca do cachorro: "{QUOTE_TEXT}" — geralmente "ISSO É NORMAL" ou variante
5. Base 15-20%: label com produto "{RESOLUTION_LABEL}"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top/bottom 250px
- Top 15-25%: label "eu lidando com X"
- 25-70%: cena cachorro + chamas (ampliada)
- 70-85%: balão de fala
- 85-95%: resolution label

**16:9:** NÃO SUPORTADO. Cena tem composição centrada vertical; wide distorce o fogo ao redor. Usar M11 Distracted Boyfriend para wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a cartoon This Is Fine meme in {ASPECT_RATIO} aspect ratio. Single centered scene on a burning room backdrop with flat yellow-orange flames.

TOP LABEL (optional narrative):
- Uppercase bold Impact text "{NARRATIVE_LABEL}" in {BORDER} with 4px solid black outline, positioned in top 10-20%, max 8 words. If not provided, omit.

CENTER SCENE:
- Cartoon dog with light brown fur {ACCENT} and a small round green hat, sitting upright at a small square table in the center of the image. Dog has a calm neutral expression, slight resigned smile. Holding a white coffee mug with one paw. Bold black outlines 3px, flat cartoon colors.
- Surrounding the dog: stylized flat cartoon flames in layered {BG_PRIMARY} and {BG_SECONDARY} tones, flames dancing at the edges and background of the scene. Grey smoke {BG_SECONDARY_2} drifting in the corners. The dog is completely unbothered.
- Speech bubble emerging from the dog's mouth: white rounded speech bubble with 3px black outline, containing uppercase humanist sans-serif black text "{QUOTE_TEXT}" (max 6 words).

BOTTOM LABEL (resolution):
- Uppercase bold humanist sans-serif text "{RESOLUTION_LABEL}" in {BORDER} with 3px black outline, positioned in bottom 15%, max 8 words. Include product name "{PRODUCT_NAME}" naturally here.

STYLE:
- Pure cartoon illustration, NOT photorealistic. Bold outlines, flat cartoon colors, zero gradients.
- Dog character inspired by the K.C. Green "This Is Fine" webcomic style — small cartoon dog with hat, resigned demeanor.
- Flames are stylized/flat, NOT photorealistic fire.
- The meme IS the ad: no logo bar, no footer, no watermark, no CTA button.
- All text uses solid flat colors with correct spelling mandatory.
- Output text in {LANGUAGE}.

LAYER PRIORITY (if model must crop, keep in this order):
1. Dog at table with coffee mug
2. Speech bubble with quote
3. Bottom resolution label (contains product)
4. Top narrative label
5. Flames and smoke (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace for 9:16 vertical:
- Safe zones: avoid top 250px and bottom 250px
- Top 15-25%: narrative label
- 25-70%: dog scene centered, scaled up ~15%
- 70-85%: speech bubble below dog (larger)
- 85-95%: resolution label
- Flames extend along vertical sides

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"direct"` |
| `NARRATIVE_LABEL` | não | — | `"EU VENDO MEU FRETE DE WHEY CHEGAR EM 15 DIAS"` |
| `QUOTE_TEXT` | sim | `"ISSO É NORMAL"` | `"ISSO É NORMAL"` / `"TÁ TUDO BEM"` |
| `RESOLUTION_LABEL` | sim | — | `"FRETE EM 48H COM DOURAVITA"` |
| `TONE` | sim | `"playful"` | `"playful"` / `"sarcastic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `DOG_HAT_COLOR` | não | `"#558B2F"` | `"#558B2F"` / `"#8B4513"` |
| `FLAME_INTENSITY` | não | `"medium"` | `"low"` / `"medium"` / `"high"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (identificação):**
```
Creatina acaba toda semana. "Isso é normal", você diz.

Não é. Creatina Douravita 300g rende 90 dias. Um pote por trimestre. Fim do incêndio.
```

**Primary Text — Variação B (call-out curto):**
```
Pote acabando, recomprando toda semana, frete do outro estado.

Não, isso NÃO é normal. Douravita 300g → 90 dias de uso, frete em 48h.
```

**Primary Text — Variação C (direta + humor):**
```
Você vivendo incêndio com whey de R$ 200 e creatina de farmácia.

Nós com um pote Douravita em casa: "tá tudo bem."
```

**Título do anúncio (headline):**
- A: `Para de apagar incêndio`
- B: `300g que duram 90 dias`
- C: `Não é normal`

## Variações A/B do Formato

1. **V1 — Chamas Roxas/Cyber:** trocar paleta de fogo para roxo (#7B2CBF) e rosa neon (#FF006E) — versão estética "vaporwave", atrai público 25-34.
2. **V2 — Cachorro Preto:** cachorro com pelagem preta + chapéu vermelho — mais dramático, funciona com copy mais pesado ("saindo caro").
3. **V3 — Sem Balão de Fala:** remover balão e deixar apenas o cachorro calmo nas chamas + label inferior grande — versão "silent scream", mais artística.

## Compliance (BR)

- **Direito de imagem:** This Is Fine é webcomic de KC Green ("Gunshow", 2013). Usar como meme template é uso comum mas evitar logotipo/marca específica. Ok para uso publicitário estilizado.
- **CDC:** ok — humor identitário.
- **Meta Ads:** ok. Evitar usar se a dor retratada for saúde mental séria (depressão, ansiedade) — meme banaliza e Meta pode restringir.
- **ANVISA:** resolution label focar em preço/rendimento, não efeito corporal.

## Export Specs

- Formato: PNG (preferido — preserva contornos e cores chamas) ou JPG 95%
- Color space: sRGB
- Peso máx: 900 KB
- DPI: 72 (web)
- Nome do arquivo: `M06-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo footer — NÃO
- CTA button — NÃO
- URL / short link — legenda
- Selos ANVISA
- QR code
- Legal fine print

## Erros Comuns

1. **Fogo photorealistic:** se o modelo render chamas reais, perde o tom cartoon. Reforçar "stylized flat flames, NOT photorealistic fire".
2. **Resolution label vago:** "Douravita resolve" não converte. Ser específico: "300g rende 90 dias".
3. **Balão de fala com texto longo:** >6 palavras quebra a leitura. Manter curto ("ISSO É NORMAL" é o clássico).
