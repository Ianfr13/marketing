---
id: F526
template_version: 2.0
name: Split Test / Vote A-B
category: Engagement
subcategory: Interactive Poll
industry: multi
ad_type: static
angles: [engagement, participation, social-proof, comparison]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [engajamento, comentarios, awareness, lead-gen]
avoid_for: [bofu-direto, premium-luxo, retargeting-hot]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: horizontal }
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
    - { id: taboola_feed_thumbnail, reason: "Native — poll/voto é interactive UI, viola editorial" }
    - { id: taboola_midarticle,     reason: "Native — CTA de voto não combina com content passivo" }
    - { id: yt_masthead,            reason: "Formato 16:9 — cards A/B podem funcionar mas prefere F526 em feed vertical" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para 2 opções visuais" }
    - { id: gdn_mobile_banner,      reason: "320x50 — ilegível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — duas opções perdem nitidez" }
---

# Split Test / Vote A-B

Anúncio estático que apresenta duas opções lado a lado (opção A vs opção B) e convida o prospect a votar/escolher. Usar para engajamento alto em comentários e criar ritual de participação com audiência fria/morna.

## Psicologia

- **Participação ativa = posse mental:** votar em A ou B faz o usuário tomar posição — aumenta engajamento e compartilhamento (efeito IKEA).
- **FOMO de resultado:** usuário quer saber se a maioria concorda — sentimento de comunidade + curiosidade sobre o "veredito".

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul-noite sólido (#0B1120) ou gradiente #0F172A → #1E293B
- Card A: fundo branco (#FFFFFF) com border rosa (#EC4899) 4px
- Card B: fundo branco (#FFFFFF) com border azul (#3B82F6) 4px
- Texto nas cards: navy escuro (#0F172A)
- VS central: branco 180pt + shadow coral
- Instrução vote: amarelo-flash (#FACC15)

**Tipografia:**
- Headline: Inter Black caixa alta, 38pt
- "A" e "B" grandes: Archivo Black 100pt dentro dos cards
- "VS" central: Space Grotesk Black 180pt com slight rotação -3°
- Label das opções: Inter SemiBold 24pt
- Instrução voto: Inter Bold 26pt
- CTA: Inter Bold 24pt

**Iluminação:** flat-design UI. Cards com drop shadow ângulo 90°, blur 32px, preto 40% opacidade. "VS" central com glow coral sutil. Imagens de produto dentro dos cards com lighting neutro.

**Fundo:** sólido escuro com 3% noise. Linhas radiais sutis partindo do centro (opcional, 5% opacidade) para reforçar o "embate".

**Ícones:** setas "👈" e "👉" animadas, opcional emoji de coração/fogo próximo da opção "popular". Ícone A e B em círculos maiúsculos no topo de cada card.

## Layout por Aspect Ratio

**1:1 (horizontal — ig_explore, fb_marketplace, meta_audience_network — RECOMMENDED):**
1. Top 12%: headline "QUAL VOCÊ ESCOLHE?" branco bold caixa alta
2. Center split (15-80%): dois cards lado a lado, separados por "VS" central gigante
3. Card A (esquerda): círculo rosa com "A" + imagem opção A + label "Creatina 300g"
4. Card B (direita): círculo azul com "B" + imagem opção B + label "Whey 1kg"
5. Abaixo (80-88%): instrução "COMENTA A OU B NO POST" em amarelo
6. Bottom 12%: microcopy "A maioria já escolheu — ver resultado no link"

**4:5 (horizontal split — ig_feed, fb_feed):**
Mesma estrutura, mais espaço vertical permite CTA dedicado no rodapé.

**9:16 (vertical — ig_stories, fb_stories):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-22%): headline em 2 linhas
- Middle (22-80%): cards EMPILHADOS verticalmente, A em cima + "VS" + B embaixo
- 80-88%: instrução vote em amarelo
- 88-95%: CTA opcional

**16:9:** NÃO SUPORTADO. Formato comparativo em wide funciona mas é redundante com F526 em 1:1. Usar F522 ou F525 para wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Vote A vs B split-test ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal dual-card layout):
- Background: deep navy #0B1120 with 3% subtle noise texture
- Top (8-18%): headline "{HEADLINE}" in white Inter Black uppercase 38pt, centered, max 2 lines
- Center (18-82%): two white cards side by side with 20px rounded corners and strong drop shadow 90 degrees 32px blur 40% opacity black, separated by MASSIVE uppercase "VS" in Space Grotesk Black 180pt white with coral red soft glow, slightly rotated -3 degrees
- Left card (5-48% width): 4px pink #EC4899 border, circle badge with capital "A" at top-left, photographic image of {OPTION_A_VISUAL} centered in upper 60% of card, label "{OPTION_A_LABEL}" in navy Inter SemiBold 24pt at the bottom
- Right card (52-95% width): 4px blue #3B82F6 border, circle badge with capital "B" at top-left, photographic image of {OPTION_B_VISUAL} centered in upper 60% of card, label "{OPTION_B_LABEL}" in navy Inter SemiBold 24pt at the bottom
- Below cards (82-90%): instruction "{VOTE_INSTRUCTION}" in bright yellow #FACC15 Inter Bold 26pt uppercase
- Bottom (90-98%): microcopy "{MICROCOPY}" in white Inter Medium 20pt centered

STYLE:
- Bold comparative UI aesthetic, social-media poll vibe
- All text uses solid flat colors with correct spelling mandatory
- Product images inside cards have clean neutral studio lighting
- The "VS" must dominate the center — strongest visual
- Scroll-stopping: bright contrast + VS glyph catches the eye
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. VS central glyph
2. Both option cards with products
3. Headline
4. Vote instruction
5. Microcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stacked layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-22%): headline "{HEADLINE}" white bold uppercase, 2 lines
- Middle-upper (22-50%): Option A card full-width, pink border, "A" badge, product + label
- Center (50-55%): massive "VS" glyph between cards
- Middle-lower (55-83%): Option B card full-width, blue border, "B" badge, product + label
- Lower (83-92%): vote instruction in yellow bold uppercase
- Bottom (92-98%): microcopy

Everything else (style, palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita — linha suplementos"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial"` | `"editorial"` / `"playful"` / `"premium"` |
| `HEADLINE` | sim | — | `"QUAL VOCÊ ESCOLHE?"` |
| `OPTION_A_VISUAL` | sim | — | `"matte-black jar of Creatina Douravita 300g"` |
| `OPTION_A_LABEL` | sim | — | `"Creatina — força"` |
| `OPTION_B_VISUAL` | sim | — | `"white plastic jar of Whey Douravita 1kg"` |
| `OPTION_B_LABEL` | sim | — | `"Whey — recuperação"` |
| `VOTE_INSTRUCTION` | sim | — | `"COMENTA A OU B"` |
| `MICROCOPY` | sim | — | `"Ver resultado da votação no link"` |
| `TONE` | sim | `"playful"` | `"playful"` / `"serious"` / `"urgent"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (voto direto):**
```
Depois dos 55, o que você prioriza: CREATINA (A) ou WHEY (B)?

Comenta A ou B — a gente compila o resultado e manda o que a maioria escolheu por desconto essa semana.
```

**Primary Text — Variação B (educativo):**
```
A resposta certa entre Creatina e Whey depende do seu objetivo.

Comenta A se quer FORÇA.
Comenta B se quer RECUPERAÇÃO.

No link, o guia completo pra quem ainda não decidiu.
```

**Primary Text — Variação C (direto):**
```
Vota A ou B nos comentários. Resposta no link.
```

**Título do anúncio (headline):**
- A: `Criatina ou Whey?`
- B: `Comenta A ou B`
- C: `Qual você escolhe?`

## Variações A/B do Formato

1. **V1 — Barra de Resultado:** mostra "A: 72% / B: 28%" em barra abaixo do VS. Prova social numérica + ativa FOMO do voto minoritário.
2. **V2 — Fundo Branco:** inverte — fundo #FFFFFF e cards com borders mais suaves. Percepção "clean commerce" ao invés de "poll de feed".
3. **V3 — Três Opções:** A/B/C com três cards menores (foto + label). Funciona para nichos com + variação (sabor, tamanho, dose).

## Compliance (BR)

- **CDC + Art. 37:** a "votação" não pode enviesar resultado falso para induzir compra. Se mostra porcentagem, usar dados reais ou marcar como "ficcional".
- **Meta Ads:** polls simulados no criativo (fingindo ser enquete nativa) podem ser reprovados. Manter UI claramente parte da peça, não do app.
- **Produto saúde (Douravita):** não afirmar "A é melhor que B" — manter como preferência/escolha do usuário.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F526-{produto-slug}-AvsB-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicionar em overlay via Figma/Canva:
- Seta/ícone dentro do botão CTA
- QR code
- Logo Douravita miniatura rodapé
- Disclaimer legal
- URL / short link
- Selos ANVISA/ABNT

## Erros Comuns

1. **Cards desiguais:** se A aparece maior/mais iluminado que B, enviesa a percepção e mata a participação. Manter simetria exata.
2. **VS fraco ou ausente:** sem o glyph central dominante, o formato vira "duas fotos lado a lado" sem tensão de escolha.
3. **Instrução ausente:** se falta "COMENTA A OU B", o usuário não sabe como participar. CTA gestual precisa ser explícito.
