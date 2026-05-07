---
id: F270
template_version: 2.0
name: Recovery / Physical Therapy
category: Saúde
subcategory: Recovery & Rehabilitation
industry: health
ad_type: static
angles: [alivio-dor, recuperacao, funcional, mobilidade, pos-treino]
funnel_stages: [tofu, mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, lead-gen, retargeting-warm, nicho-subatendido]
avoid_for: [cold-audience-premium-fitness, b2b-enterprise]
event_tags: [back-to-gym, running-season, marathon-prep]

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
    - { id: taboola_feed_square,  name: "Taboola Feed Square",   aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "16:9 — imagem pessoa + equipamento vertical não adapta" }
    - { id: taboola_midarticle,     reason: "16:9 — detalhamento de anatomia corporal fica pequeno" }
    - { id: yt_masthead,            reason: "16:9 — paleta quente warm não dá hierarquia wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para pessoa + produto + texto" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res desktop — detalhe do equipamento recovery perde" }
---

# Recovery / Physical Therapy

Anúncio estático que foca em recuperação pós-treino ou reabilitação — foam roller, massage gun, banda elástica, gelo, compressas quentes, ou suplementação para recuperação. Hero visual: pessoa em pose de recuperação (alongamento, foam rolling) + destaque do equipamento/produto + 2-3 benefícios específicos (menos dor muscular, sono profundo, volta a treinar mais cedo). Nicho subatendido — atletas amadores 35-60 procuram soluções mas o mercado é dominado por marketing de performance.

## Psicologia

- **Alívio de dor presente:** dor muscular e stiffness são sensações imediatas — produto de recovery ativa decisão rápida (sistema 1) sem precisar educar muito.
- **Identidade atlética (sou atleta / me cuido):** comprar produto de recovery sinaliza "sou sério com treino" — reforça autoimagem positiva mais que compra de suplemento tradicional.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white quente (#FAFAF9) ou terracota suave dessaturado (#FED7AA)
- Accent: laranja-recovery (#EA580C) ou azul-gelo (#0EA5E9)
- Texto principal: grafite (#1F2937)
- Texto secundário: cinza quente (#57534E)
- Destaque métrica: laranja saturado (#EA580C)
- CTA: preto sólido (#111827) ou laranja intenso

**Tipografia:**
- Headline: sans-serif moderno robusto (Inter Bold, Söhne Bold) 40-48pt caixa baixa
- Métricas/números: tabular bold 36-48pt
- Labels: Inter Medium 14pt caixa alta tracking amplo
- CTA: Inter Bold 20pt caixa alta

**Iluminação:** natural morning light — warm side light (5500K) simulando luz de janela ou academia bem iluminada. Iluminação atlética editorial, não clínica. Fill light suave para mostrar textura de pele/tecido muscular. Rim light sutil para separar figura do fundo. Drop shadows médias (blur 30px, opacidade 20%).

**Fundo:** piso de madeira, tapete de yoga, ambiente "studio/pilates/fisio clean" ou solid warm neutral. Sem academia agressiva, sem equipamentos industriais.

**Saturação:** moderada, paleta warm dessaturada com 1 accent saturado (equipamento ou produto em cor vibrante). Aspecto "Instagram wellness pro", não "ad de academia".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 15%: Headline caixa baixa ("Volta a treinar 48h antes. Sem dor.")
2. Centro-esquerda (50% largura): foto de pessoa 35-60 anos fazendo foam rolling em tapete, luz quente lateral, expressão focada-relaxada
3. Centro-direita (40% largura): produto em stack (ex: foam roller + roller ball + banda elástica) com 2-3 ícones de benefício em coluna ("-48h dor pós-treino", "+30% mobilidade", "3 min/dia")
4. Badge discreto topo-direita: "RECOVERY KIT" ou "KIT COMPLETO"
5. Base 15%: CTA laranja "VER O KIT COMPLETO"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: Headline centralizado
- 25-60%: Pessoa em foam rolling / alongamento, centralizado
- 60-80%: Produto + 2 benefícios-chave
- 80-90%: CTA laranja full-width
- 90-100%: micro-copy "Rotina de 3 minutos"

**16:9:** NÃO SUPORTADO. Layout vertical pessoa + produto não adapta em wide sem quebrar hierarquia. Para 16:9 usar variante F261 (Gear Showcase Horizontal).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a warm lifestyle recovery & physical therapy ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: warm off-white #FAFAF9 with subtle hardwood floor texture at the bottom third, gentle vignette, natural morning light ambiance
- Top (15% height): headline "{HEADLINE}" in Inter Bold lowercase, dark charcoal #1F2937, two lines maximum
- Left-center (50% width): photorealistic image of {HERO_SUBJECT} performing {RECOVERY_ACTION} on a neutral yoga mat, warm side light from the right at 5500K, editorial athletic-wellness lighting, focused-relaxed expression, sharp focus on the action
- Right-center (40% width): product stack of {PRODUCT_HERO_VISUAL} arranged cleanly, floating with soft drop shadow, with three benefit icons in a vertical stack beside it — "{BENEFIT_1}", "{BENEFIT_2}", "{BENEFIT_3}" each with a simple minimalist line icon in orange #EA580C
- Top-right corner: small pill-shaped badge with "{BADGE_LABEL}" in uppercase tracked letters on dark background
- Bottom (15% height): full-width rounded CTA button in bright orange #EA580C with white Inter Bold uppercase text "{CTA_TEXT}"

STYLE:
- Instagram wellness-studio aesthetic, warm natural morning feel
- Photorealistic on person and product, flat on text and icons
- Editorial athletic-wellness positioning, not aggressive gym ad
- All typography solid flat colors with correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Person in recovery action
2. Product stack
3. Headline
4. CTA button
5. Benefit icons
6. Badge

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Headline "{HEADLINE}" centered, Inter Bold
- Middle (25-60%): Person doing {RECOVERY_ACTION} centered, warm side light
- Lower-middle (60-80%): Product stack "{PRODUCT_HERO_VISUAL}" with two key benefit bullets beside
- Lower (80-90%): Full-width orange CTA button "{CTA_TEXT}"
- Bottom (90-100%): micro-copy "Rotina de 3 minutos" small gray

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Douravita Recovery Kit"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"orange foam roller, small massage ball, elastic resistance band arranged in a clean composition"` |
| `PRODUCT_CATEGORY` | sim | `"recovery-gear"` | `"recovery-gear"` / `"supplement"` / `"massage-device"` |
| `PRODUCT_STYLE` | sim | `"athletic-wellness"` | `"athletic-wellness"` / `"clinical-pt"` / `"spa-recovery"` |
| `HEADLINE` | sim | — | `"Volta a treinar 48h antes.\nSem dor."` |
| `HERO_SUBJECT` | sim | — | `"athletic Brazilian woman in her early 50s, short hair, wearing casual performance leggings and tank top, focused expression"` |
| `RECOVERY_ACTION` | sim | — | `"foam rolling on the outer thigh"` |
| `BENEFIT_1` | sim | — | `"-48h de dor pós-treino"` |
| `BENEFIT_2` | sim | — | `"+30% de mobilidade"` |
| `BENEFIT_3` | sim | — | `"3 minutos por dia"` |
| `BADGE_LABEL` | sim | `"RECOVERY KIT"` | `"KIT COMPLETO"` / `"NOVO"` |
| `TONE` | sim | `"atletico-pratico"` | `"atletico-pratico"` / `"clinico-terapeutico"` / `"wellness-premium"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"VER O KIT COMPLETO"` | `"QUERO RECUPERAR"` / `"ADICIONAR AO CARRINHO"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (dor específica):**
```
Se você tá treinando depois dos 50 e a dor muscular dura 3-4 dias, não é idade — é falta de dois minerais.

Douravita Recovery Pack:
✅ Creatina 3g (preserva músculo)
✅ Magnésio treonato (dorme melhor e relaxa)
✅ ZMA (zinco + magnésio + B6 pra síntese muscular)

Tomado junto, reduz dor pós-treino em até 48h e devolve você à academia mais cedo. Pack por R$ 189 (avulso daria R$ 267).
```

**Primary Text — Variação B (histórica):**
```
Carla, 54: "Treinava segunda, descansava o resto da semana sentindo o corpo como se tivesse sido atropelada."

Começou o Recovery Pack faz 6 semanas. Agora treina 3x por semana sem dor crônica.

Creatina + magnésio + ZMA. R$ 189 o pack. Pega o teu.
```

**Primary Text — Variação C (direta/científica):**
```
Recuperação muscular depois dos 50 precisa de 3 nutrientes que a comida raramente entrega em dose:

• Creatina (3g)
• Magnésio treonato (200mg)
• ZMA (zinco + mag + B6)

Douravita Recovery Pack entrega os 3 por R$ 189. 30 dias de uso.
```

**Título do anúncio (headline):**
- A: `Recuperar em 48h`
- B: `Pack 3 nutrientes pós-treino`
- C: `Voltar à academia sem dor`

## Variações A/B do Formato

1. **V1 — Clínico/Fisioterapeuta:** troque ambiente por consultório de fisioterapia, pessoa sendo atendida por profissional. Mais "clinical-trust", bom para audiência dor crônica ou pós-cirurgia.
2. **V2 — Só produto (flat-lay):** remova pessoa, coloque produto em flat-lay top-down com toalha, chinelo, garrafa d'água. Aspecto editorial magazine. Performa melhor em audiência fria que não quer ver "exercício" antes de considerar o produto.
3. **V3 — Antes/Depois dor:** divida em 2 metades — esquerda "Dia 1 pós-treino: dor 8/10", direita "Dia 2 com Recovery Pack: 3/10". Ícone de medidor ou emoji. Simplificado mas efetivo pra cold audience.

## Compliance (BR)

- **CDC Art. 37:** promessas de "reduzir dor em 48h" precisam ter base em mecanismo documentado (artigo, estudo interno). Sem evidência → propaganda enganosa.
- **Meta Ads:** categoria saúde bloqueia linguagem de tratamento ("trata lombalgia", "cura lesão"). Usar "ajuda na recuperação", "reduz desconforto muscular".
- **ANVISA:** suplementos não podem ter claim terapêutico. Evitar "lesão", "inflamação aguda" na peça.
- **CREFITO:** se usar fisioterapeuta como endorsement, tem que ter autorização real + CREFITO visível. Não pode parecer "prescrição profissional" sem profissional de verdade.

## Export Specs

- Formato: PNG (preferido, preserva tom warm e textura de madeira) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F270-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Logo da marca miniatura
- Selo ANVISA / CREFITO
- QR code
- Termos legais ("consulte profissional")
- URL curta
- Ícones de store

## Erros Comuns

1. **Ambiente de academia agressivo:** peso pesado, equipamentos industriais, foco em performance máxima quebram o tom "recovery = autocuidado". Preferir ambiente yoga-studio neutro.
2. **Pessoa jovem demais (25-35):** audiência-alvo são 40-60 treinando amador. Colocar modelo de 28 anos afasta identificação. Usar pessoa 45+ visivelmente em boa forma.
3. **Produto genérico sem branding:** se o foam roller ou pote de suplemento não tem logo/cor específica, o cérebro não ancora na marca. Sempre incluir branding visível no produto.
