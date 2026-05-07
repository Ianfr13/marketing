---
id: F385
template_version: 2.0
name: Contrast Effect / Before vs. After Extreme
category: E-Commerce & DTC
subcategory: Transformation & Proof
industry: health
ad_type: static
angles: [transformacao, prova-visual, contraste, resultado]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [conversao-direta, prova-visual, retargeting, transformation]
avoid_for: [b2b-enterprise, luxo-puro, cold-audience]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,               name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,            name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,        name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,            name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,               name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,            name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,        name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network",  aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — before/after em saúde viola regra editorial" }
    - { id: taboola_feed_square,    reason: "Native — idem" }
    - { id: taboola_midarticle,     reason: "Native — idem" }
    - { id: yt_masthead,            reason: "Wide dilui comparação vertical" }
    - { id: gdn_leaderboard,        reason: "728x90 — 2 fotos + texto ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Thumbnail mata detalhe da transformação" }
---

# Contrast Effect / Before vs. After Extreme

Anúncio estático com duas imagens lado a lado (ou sobrepostas) mostrando um estado "antes" e "depois" da experiência com o produto. Alto impacto visual e cognitivo — o cérebro processa contrastes muito mais rápido que argumentos.

## Psicologia

- **Efeito contraste:** julgamento relativo amplifica diferenças — depois parece "muito melhor" quando o antes está visível simultaneamente.
- **Prova visual:** transformação fotográfica reduz a resistência racional — ver é acreditar antes de ler evidência.

## Visual DNA

**Paleta (uso exato):**
- Lado "antes": dessaturado, tons frios (#6B7280 cinza-azulado), leve desfoque, mood triste
- Lado "depois": saturado, tons quentes (dourado #F7B500, verde vida #10B981), nitidez total
- Divisor: linha vertical #FFFFFF 4px ou texto "ANTES | DEPOIS" em serif
- Texto: branco #FFFFFF caixa alta forte

**Tipografia:**
- Labels "ANTES"/"DEPOIS": sans-serif condensada caixa alta (Oswald, Bebas)
- Headline: Inter Bold
- Tamanhos: labels 28pt / headline 44pt

**Iluminação do "antes":** flat, cinza, luz fluorescente dura imitando banheiro/escritório. Sombras quase ausentes.

**Iluminação do "depois":** golden hour ou soft window light, cálida, volumétrica. Catchlight nos olhos.

**Fundo:** cada metade com seu próprio tratamento; divisor claro.

**Saturação:** antes -40% / depois +15% vs. referência normal.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Split vertical 50/50, divisor branco 4px
2. Esquerda "ANTES": sujeito em estado triste/cansado/postura caída, luz fria, dessaturado
3. Direita "DEPOIS": mesmo sujeito (mesma roupa/ângulo), estado energizado/feliz, luz quente
4. Labels "ANTES" top-left e "DEPOIS" top-right (caixa alta brancas)
5. Headline no rodapé em faixa preta: duração/tempo ("4 semanas com Douravita")
6. Logo canto inferior direito

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: topo 250px, base 250px
- Split horizontal 50/50 (não vertical — stories precisam de stack)
- 15-50%: "ANTES" topo, label flutuando
- Linha branca divisória horizontal
- 50-85%: "DEPOIS" base
- 85-92%: headline de duração + logo

**16:9:** NÃO SUPORTADO. Wide precisaria de 2 colunas mas perde escala de rostos. Use F385 apenas em feed/stories.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a before/after contrast ad in {ASPECT_RATIO} aspect ratio showing the transformation of {SUBJECT_DESCRIPTION} after using {PRODUCT_NAME} for {DURATION}.

COMPOSITION (horizontal split 50/50):
- Vertical split down the center with a clean white 4px divider line
- Left half "ANTES": same subject shot from same angle, shown in {BEFORE_STATE} — tired posture, dull eyes, flat cool fluorescent lighting temperature 5600K, desaturated palette dominant gray #6B7280, zero warmth, mood heavy
- Right half "DEPOIS": same subject same clothing same angle, shown in {AFTER_STATE} — energized posture, bright eyes with catchlight, warm golden hour light temperature 3200K, saturated palette with dominant gold #F7B500 and vital green #10B981
- Top corners: uppercase labels "ANTES" (left) and "DEPOIS" (right) in Oswald/Bebas condensed bold white 28pt
- Bottom strip: black bar 120px tall with centered white headline "{HEADLINE}" in Inter Bold 44pt uppercase — includes {DURATION} reference
- Bottom-right corner (within black strip): brand mark "{BRAND_NAME}" 5% width

STYLE:
- Editorial transformation photography, Annie Leibovitz / fashion before-after reference
- Subject consistency mandatory (same face, same clothes, same pose) — model must preserve identity
- Lighting is the main transformer, not makeup or editing
- All text elements use solid flat colors with correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Both subject portraits (equally)
2. White divider line
3. ANTES / DEPOIS labels
4. Headline band
5. Brand mark

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with horizontal split stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-48%: ANTES portrait (full width) with label "ANTES" top-left
- 48-52%: white divider horizontal 4px line
- 52-85%: DEPOIS portrait (full width) with label "DEPOIS" top-left
- 85-92%: black strip with headline + brand mark
Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Multivitamínico Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"clinical"` |
| `SUBJECT_DESCRIPTION` | sim | — | `"Brazilian woman 58, curly gray hair"` |
| `BEFORE_STATE` | sim | — | `"tired, dull skin, slumped posture, 7am bathroom mirror"` |
| `AFTER_STATE` | sim | — | `"bright eyes, upright posture, golden morning light kitchen"` |
| `DURATION` | sim | — | `"4 semanas"` |
| `HEADLINE` | sim | — | `"4 SEMANAS DE DIFERENÇA"` |
| `BRAND_NAME` | sim | `"Douravita"` | `"Douravita"` |
| `TONE` | sim | `"honest"` | `"honest"` / `"clinical"` / `"warm"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (testemunho):**
```
Dona Lúcia começou em março.

No começo, dormia mal, acordava sem disposição.

4 semanas depois: foto da direita.

Não é mágica. É rotina + Multivitamínico Douravita.
```

**Primary Text — Variação B (resultado):**
```
Foto 1: primeira semana.
Foto 2: quarta semana.

Mesma pessoa. Mesmo celular. Mesma hora da manhã.

A diferença é o que o corpo recebeu no meio.
```

**Primary Text — Variação C (curta):**
```
Antes: cansada.
Depois: com energia pra caminhar 5km.

Douravita. 4 semanas.
```

**Título do anúncio (headline):**
- A: `4 semanas de diferença`
- B: `Antes e depois real`
- C: `Resultado em 1 mês`

## Variações A/B do Formato

1. **V1 — Split horizontal:** antes em cima, depois embaixo. Melhor para stories (vertical natural).
2. **V2 — Overlay progressivo:** meia foto antes, meia depois, com wipe transparente no meio (efeito X-Ray). Mais elegante, menos dramático.
3. **V3 — 3 estágios:** dia 1 / semana 2 / mês 1. Triplica ancoragem, mas exige 3 fotos consistentes — maior custo de produção.

## Compliance (BR)

- **CDC Art. 37:** transformação deve ter disclaimer "resultados podem variar". Antes/depois em saúde exige prova documentada.
- **Meta Ads:** before/after em saúde/beleza é altamente regulado — Meta reprova se implicar cura. Headlines devem focar em estado/humor, não patologia.
- **ANVISA:** suplemento não pode ter claim de transformação visual corporal (perda de peso, anti-aging). Formato aceito apenas para "disposição", "energia", "bem-estar".

## Export Specs

- Formato: JPG 90% (fotografia) ou PNG
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F385-{produto-slug}-{variante}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo refinado final
- URL / short link
- Selos regulatórios (ANVISA)
- Disclaimer "Resultados podem variar"
- QR code
- Botão CTA com seta

## Erros Comuns

1. **Sujeitos diferentes:** se o modelo gera rosto diferente em "antes" e "depois", perde prova. Force "same face, same pose, same clothing" no prompt.
2. **Mudança inacreditável:** diferença extrema demais (como se fossem pessoas diferentes) vira descrédito. Manter plausível — luz + postura + olhar.
3. **Sem duração explícita:** "antes/depois" sem tempo claro gera suspeita. Headline precisa do número de semanas/dias.
