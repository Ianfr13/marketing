---
id: F458
template_version: 2.0
name: Win-Back / We Miss You
category: E-Commerce & DTC
subcategory: Retargeting & Retention
industry: multi
ad_type: static
angles: [win-back, reativacao, pessoal, reconquista]
funnel_stages: [bofu]
audience_temp: [warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [reativacao-cliente, win-back, retention, ltv-recovery]
avoid_for: [cold-audience, first-time-buyer, tofu, brand-awareness]
event_tags: [winback, reactivation, loyalty-restore]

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
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — tom emocional 'sentimos sua falta' lê como retail-spam" }
    - { id: taboola_feed_square,    reason: "Native — referência a usuário inativo fere diretrizes" }
    - { id: taboola_midarticle,     reason: "Native — tom pessoal demais" }
    - { id: yt_masthead,            reason: "16:9 — carta manuscrita vertical quebra em wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para texto carinhoso + cupom" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — texto manuscrito borra" }
---

# Win-Back / We Miss You

Anúncio estático de reativação para clientes inativos — estética de "carta pessoal" ou bilhete manuscrito da marca + cupom de retorno + tom carinhoso (não agressivo). Usar para reativar base fria dos últimos 90-180 dias, recuperar LTV, antes de descontinuar o lead.

## Psicologia

- **Reciprocidade afetiva:** mensagem pessoal ("sentimos sua falta") ativa dever moral sutil de considerar voltar.
- **Incentivo com deadline suave:** cupom nominal + prazo curto remove a fricção da reativação sem pressão agressiva.

## Visual DNA

**Paleta (uso exato):**
- Fundo: papel cremoso (#FAF9F6) ou rosa-suave (#FFF1F2) — tons quentes e pessoais
- Texto principal: preto (#111827) ou tinta-azul #1E3A8A se manuscrito
- Cor carinho/accent: coral #F97316 ou rosa-quente #F43F5E
- Cupom/code: amarelo-suave #FEF3C7 com texto preto
- CTA: preto sólido com texto branco ou cor-accent

**Tipografia:**
- "SENTIMOS SUA FALTA": Playfair Display italic ou script casual (Caveat, Homemade Apple) 40-54pt
- Corpo da "carta": Inter Regular 18-22pt, leading generoso
- Cupom code: IBM Plex Mono Bold 28-32pt
- CTA: Inter Bold

**Iluminação do produto (se houver):** soft natural, estilo "foto de café da manhã" com sombra orgânica (blur 28px, 12% opacidade). Produto pequeno, elemento secundário.

**Fundo:** papel texturizado com **4% grain** + leve sombra de dobra no papel (efeito "carta real"). Pode incluir elemento decorativo sutil (envelope, coração, flor) na margem.

**Saturação:** tons quentes e baixa saturação — sensação de "feito à mão, não de campanha". Muito diferente dos formatos de urgência.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top-center: headline "SENTIMOS SUA FALTA" em script/serif italic, tom carinhoso
2. Corpo curto da "carta" (3-4 linhas) em Inter Regular, alinhamento centro
3. Cupom em destaque no centro-inferior: caixa amarelo-suave com código mono "{COUPON_CODE}" + "VALIDO ATÉ {EXPIRY}"
4. Valor do desconto ("R${X} OFF") em destaque dentro da caixa
5. Produto pequeno opcional ao fundo/canto (logo-ish)
6. Assinatura manuscrita da marca no canto ("— equipe Douravita")
7. CTA retangular base: "VOLTAR À LOJA"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-30%: Headline "SENTIMOS SUA FALTA" em script grande
- 30-55%: Corpo da carta centralizado
- 55-75%: Cupom em destaque (caixa amarelo-suave + código + valor)
- 75-82%: Assinatura manuscrita
- 82-92%: CTA full-width
- 92-98%: Micro-copy validade

**16:9:** NÃO SUPORTADO. Estética de carta é vertical/quadrada por natureza. Skip em wide; usar e-mail para win-back em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an emotional Win-Back / Reactivation ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME} — warm letter-from-the-brand aesthetic.

COMPOSITION (horizontal layout, personal letter feel):
- Background: warm cream paper #FAF9F6 with visible 4% paper grain texture, subtle fold/crease shadow on the edges, plus a very faint decorative element in the margin (small heart, envelope icon, or delicate botanical line-art) in soft coral
- Top-center: handwritten-style headline "{HEADLINE}" (e.g. "SENTIMOS SUA FALTA") in script font (Caveat / Homemade Apple / Playfair Display italic), warm ink-blue #1E3A8A color, 48pt, natural imperfect strokes
- Below headline: short personal message "{LETTER_BODY}" in Inter Regular dark gray #374151, 3-4 lines centered, leading generous, like a handwritten note from a friend
- Middle-center: rectangular soft yellow #FEF3C7 coupon card with subtle dashed border — inside:
  * Top: uppercase label "CUPOM ESPECIAL PARA VOCÊ" in Inter Bold gray small
  * Center: large code "{COUPON_CODE}" in IBM Plex Mono Bold 32pt black
  * Bottom: discount value "{DISCOUNT_LABEL}" (e.g. "R$ 30 OFF") in Inter Bold coral
  * Bottom line: "válido até {EXPIRY_DATE}" in Inter Regular gray 14pt
- Lower-right: small handwritten signature "— equipe {BRAND_NAME}" in script font coral
- Optional lower-left: tiny product silhouette of {PRODUCT_HERO_VISUAL} as background watermark at 15% opacity
- Bottom center: solid coral #F97316 rectangular CTA button with white Inter Bold text "{CTA_TEXT}"

STYLE:
- Warm personal letter / handwritten-note aesthetic, emotional and sincere, zero aggressive urgency
- Paper grain and subtle crease shadow for authenticity, editorial and tender
- All text uses solid flat colors with correct spelling mandatory
- Handwritten elements have natural imperfect stroke quality
- Product (if present) is background watermark, not hero
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline "{HEADLINE}"
2. Coupon card with code
3. Letter body
4. CTA
5. Signature
6. Product watermark (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-30%): Handwritten headline "{HEADLINE}" centered in script font
- Middle-upper (30-55%): Letter body centered, 4-5 lines
- Middle-lower (55-75%): Coupon card centered with code + discount value + validity
- Lower (75-82%): Handwritten signature
- Lower (82-92%): Coral CTA button full-width
- Bottom (92-98%): Validity micro-copy

Everything else (style, palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_HERO_VISUAL` | não | — | `"matte-black creatine jar silhouette"` (watermark opcional) |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/fashion/beauty) |
| `PRODUCT_STYLE` | sim | — | `"warm-personal"` (warm-personal/editorial-letter/playful) |
| `HEADLINE` | sim | — | `"SENTIMOS SUA FALTA"` / `"QUE BOM TER VOCÊ DE VOLTA?"` |
| `LETTER_BODY` | sim | — | `"Já faz 3 meses que não nos vemos. A gente preparou um presente pra sua volta."` |
| `COUPON_CODE` | sim | — | `"VOLTE30"` / `"SENTIFALTA"` |
| `DISCOUNT_LABEL` | sim | — | `"R$ 30 OFF"` / `"20% na próxima compra"` |
| `EXPIRY_DATE` | sim | — | `"30/05/2026"` |
| `CTA_TEXT` | não | `"VOLTAR À LOJA"` | `"USAR CUPOM"` / `"RESGATAR"` |
| `TONE` | sim | `"warm-personal"` | `"warm-personal"` / `"editorial"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (carta pessoal):**
```
Oi, tudo bem? 💙

Já faz uns 3 meses desde que você esteve por aqui. A gente separou um presente pra sua volta — nada demais, só um gesto.

Cupom VOLTA30 = R$ 30 de desconto em qualquer produto.
Válido até 30/05.

Se fizer sentido, a gente te espera.
— equipe Douravita
```

**Primary Text — Variação B (tom simpático sem pieguice):**
```
A gente não vai fingir que não notou que você não voltou. 🙂

Por isso mandamos aqui um R$ 30 de presente, válido até 30/05, pra qualquer produto Douravita.

Cupom: VOLTA30.
Sem pressão.
```

**Primary Text — Variação C (curto):**
```
R$ 30 OFF na sua volta.
Cupom: VOLTA30 (até 30/05).

Se quiser. 💙
```

**Título do anúncio (headline):**
- A: `Sentimos sua falta`
- B: `R$ 30 OFF | VOLTA30`
- C: `Um presente pra sua volta`

## Variações A/B do Formato

1. **V1 — Post-it Note:** substitua a "carta" por um post-it amarelo colado em fundo madeira — tom mais casual e playful. Reduz formalidade, aumenta CTR em audiência jovem.
2. **V2 — Polaroid + Memória:** adicione uma foto polaroid do cliente (genérica, UGC-style) com "lembra daquela vez?". Mais emocional, funciona bem pós-6 meses de inatividade.
3. **V3 — Timeline Minimalista:** remova a estética de carta e use cronologia minimalista ("3 meses atrás você comprou | hoje temos novidades"). Mais "corporate carinhoso", melhor para marcas premium.

## Compliance (BR)

- **LGPD:** win-back só com base de usuários opt-in prévio; retenção de dados dentro do prazo regulatório. E-mail + ad deve respeitar "descadastro".
- **CDC:** cupom precisa ser resgatável na condição anunciada (sem pegadinhas de "válido apenas em produtos X").
- **Meta Ads:** linguagem "sentimos sua falta" é aprovada desde que não mencione especificidades do histórico do usuário.
- **Produto saúde (Douravita):** sem claim terapêutico — tom é emocional/relacional, foco em cupom e rotina.

## Export Specs

- Formato: PNG (texto manuscrito precisa nitidez de fonte script)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F458-{brand-slug}-winback-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code do cupom
- Logo da marca em miniatura
- Termos legais do cupom ("*uso único, não acumulativo")
- URL curto
- Seletor de idioma (se multi-região)

## Erros Comuns

1. **Tom agressivo/urgente:** win-back exige suavidade. "ÚLTIMA CHANCE 🔥" mata o formato — o gatilho é afeto, não medo.
2. **Cupom sem valor claro:** "VOLTA30" sem "R$ 30 OFF" visível não comunica benefício. Sempre par: código + valor.
3. **Headline genérica:** "Aproveite nossa oferta" não aciona reciprocidade. Precisa ser pessoal ("Sentimos sua falta", "Tá sumido/a?").
