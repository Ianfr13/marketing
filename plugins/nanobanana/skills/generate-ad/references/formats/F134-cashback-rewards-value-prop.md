---
id: F134
template_version: 2.0
name: Cashback / Rewards Value Prop
category: E-Commerce & DTC
subcategory: Loyalty & Value
industry: multi
ad_type: static
angles: [cashback, rewards, loyalty, economia, retencao]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, retencao, segunda-compra, loyalty-program, retargeting]
avoid_for: [cold-audience, single-purchase-product, b2b-enterprise]
event_tags: [launch-loyalty, anniversary, recurring-buyer-campaign]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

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
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
    - { id: gdn_billboard,       name: "GDN Billboard",          aspect: "970x250", pixels: "970x250" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — percentual de cashback chama atenção como promo, viola editorial" }
    - { id: taboola_feed_square,    reason: "Native — programa de recompensa parece retail" }
    - { id: taboola_midarticle,     reason: "Native — hierarquia de value-back fora do contexto editorial" }
    - { id: gdn_leaderboard,        reason: "728x90 — moeda/selo e percentual ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para value prop + produto" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res desktop — percentual de retorno perde legibilidade" }
---

# Cashback / Rewards Value Prop

Anúncio estático que comunica o programa de cashback ou recompensas (ex.: "Ganhe 10% de volta em créditos") usando ícone de moeda/moedas flutuantes, percentual em destaque e CTA para cadastro. Usado para incentivar primeira compra com a promessa de retorno, ou para reativar base existente com saldo acumulado.

## Psicologia

- **Ganho certo vs. desconto incerto:** cashback percebido como "já meu" (vou receber) tem valor emocional maior que desconto (evita perda). O cérebro valoriza o "ganho garantido" mais que "desconto percentual equivalente".
- **Loop de retenção:** cada compra com cashback cria saldo que só pode ser usado na próxima compra — o saldo vira âncora psicológica que traz o cliente de volta.

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde sucesso (#10B981) ou roxo premium (#7C3AED), ou gradient dourado (#D4AF37 → #F59E0B)
- Moedas/ícones de valor: dourado metálico (#D4AF37) com highlights, moedas flutuantes 3D
- Percentual destaque: branco (#FFFFFF) ou amarelo (#FACC15) sobre cor vibrante
- Texto suporte: branco translúcido para hierarquia
- CTA: preto sólido com texto branco, ou dourado metálico com texto preto

**Tipografia:**
- Percentual ("10%" ou "15%"): Montserrat Black ultra-bold, 96-120pt — elemento dominante
- Label ("DE VOLTA EM CRÉDITOS" / "CASHBACK"): Inter SemiBold caixa alta, 22-26pt
- Headline: Montserrat Bold caixa alta, 32-40pt
- Sub-headline: Inter Regular, 18-20pt
- CTA: Montserrat Bold caixa alta, 22pt

**Iluminação:** key light suave para o produto a 45°, luz **soft** para tom amigável. Moedas 3D com luz direcional mais forte para brilho metálico. Drop shadow do produto: ângulo 45°, blur 20px, preto 30% opacidade.

**Fundo:** gradiente com **5% noise**. Inclui moedas douradas flutuando no espaço negativo ao redor do produto — algumas nítidas (em foco), outras com leve motion blur (sensação de "caindo"). Pode incluir partículas douradas pequenas (confete dourado) para reforçar atmosfera de recompensa.

**Saturação:** verde/roxo de fundo em alta saturação; dourado das moedas com brilho forte; produto em tom natural.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Percentual gigante "10%" ou "15%" centralizado-direita em ultra-bold (40% de altura)
2. Label "DE VOLTA EM CRÉDITOS" abaixo do percentual
3. Produto hero à esquerda (35% da largura), com moedas douradas flutuando ao redor
4. Headline top-center em 1-2 linhas: "COMPRE AGORA, GANHE DE VOLTA"
5. Sub-headline: "Use seu crédito na próxima compra"
6. Micro-badge opcional "Sem taxa, sem prazo de uso"
7. CTA retangular na base: "ATIVAR CASHBACK"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-20%: Headline bold uppercase
- 20-50%: Produto hero centralizado com moedas flutuando ao redor
- 50-70%: Percentual gigante "10%" + label "DE VOLTA EM CRÉDITOS"
- 70-82%: Sub-headline + micro-badge
- 82-92%: CTA full-width
- 92-100%: Termos do programa (ok perder)

**16:9 (yt_masthead, gdn_billboard):** SUPORTADO. Produto à esquerda com moedas flutuando, percentual gigante no centro, headline no topo direito, CTA na extrema direita. Funciona em wide porque a percepção de ganho é forte em qualquer formato e a hierarquia horizontal se adapta bem.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium Cashback / Rewards value-prop ad in {ASPECT_RATIO} aspect ratio for the {REWARDS_PROGRAM_NAME}.

COMPOSITION (horizontal layout):
- Background: vibrant gradient from success green #10B981 (or premium purple #7C3AED) with 5% subtle noise, gold confetti particles scattered across the composition and 4-6 photorealistic gold coins floating at different depths and angles, some in sharp focus and some with slight motion blur suggesting fall
- Top center: bold uppercase headline "{HEADLINE}" in white Montserrat Bold, 2 lines maximum
- Left side (35% width): photorealistic hero shot of {PRODUCT_HERO_VISUAL}, soft studio lighting with key light from top-left at 45 degrees, subtle specular highlights, drop shadow beneath at 45 degrees 30% opacity 20px blur, surrounded by 2-3 floating gold coins
- Center-right: massive percentage "{PERCENT}%" in ultra-bold Montserrat Black white, occupying 40% of image height, slight glow edge for premium feel
- Directly below the percentage: uppercase label "{REWARDS_LABEL}" (default "DE VOLTA EM CRÉDITOS") in Inter SemiBold white at 90% opacity, centered
- Below the label: supporting sub-headline "{SUBHEADLINE}" in Inter Regular white at 75% opacity
- Below sub-headline: small badge with check icon + text "{TRUST_MICRO}" (e.g., "Sem taxa, sem prazo") in Inter SemiBold
- Bottom center: solid black (or gold metallic #D4AF37) rectangular CTA button with white/black uppercase bold text "{CTA_TEXT}", clean typography
- Optional small footnote bottom-corner: "{PROGRAM_TERMS}" in tiny white text at 60% opacity (e.g., "Válido para clientes do programa Rewards")

STYLE:
- Premium loyalty-program commercial design, positive and aspirational
- Gold and vibrant background signal prosperity/reward
- All typography uses solid flat colors with correct spelling mandatory
- Only the hero product and gold coins have photographic/3D lighting — percentage and UI elements stay flat with subtle glow
- Scroll-stopping: readable at Instagram thumbnail size (~200px tall)
- Clear visual hierarchy: percentage → product with coins → headline → CTA
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Percentage number
2. Product hero with coins
3. Rewards label
4. Headline
5. CTA
6. Sub-headline
7. Trust micro-badge
8. Program terms (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): Headline "{HEADLINE}" centered, white bold uppercase
- Middle-upper (20-50%): Product hero centered with gold coins floating around at different sizes and depths
- Middle (50-70%): Massive "{PERCENT}%" centered with "{REWARDS_LABEL}" below
- Middle-lower (70-82%): Sub-headline + trust micro-badge
- Lower (82-92%): CTA full-width solid black or gold with bold text
- Bottom (92-100%): Program terms footnote

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (Masthead/Billboard)

```
Replace COMPOSITION with wide horizontal layout:
- Left third: Product hero with gold coins floating around, drop shadow
- Center third: Massive percentage "{PERCENT}%" with rewards label below, vertically centered
- Right third: Headline "{HEADLINE}" top, CTA button bottom, with gold confetti particles filling negative space
- Full width: gold gradient accent strip at the bottom edge

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `REWARDS_PROGRAM_NAME` | sim | — | `"Douravita Rewards"` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, premium supplement, 300g size"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium-rewards"` | `"premium-rewards"` / `"friendly"` / `"institutional"` |
| `PERCENT` | sim | — | `"10"` (5-20 typical) |
| `REWARDS_LABEL` | sim | `"DE VOLTA EM CRÉDITOS"` | `"CASHBACK"` / `"EM PONTOS"` |
| `HEADLINE` | sim | — | `"COMPRE AGORA,\nGANHE DE VOLTA"` |
| `SUBHEADLINE` | sim | — | `"Use seu crédito na próxima compra"` |
| `TRUST_MICRO` | não | `"Sem taxa, sem prazo de uso"` | `"Sem letra miúda"` / `"Crédito imediato"` |
| `CTA_TEXT` | não | `"ATIVAR CASHBACK"` | `"QUERO MEU CRÉDITO"` / `"COMEÇAR"` |
| `PROGRAM_TERMS` | não | — | `"Válido para clientes Douravita Rewards"` |
| `TONE` | sim | `"positive-rewards"` | `"positive-rewards"` / `"premium"` / `"friendly"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#7C3AED"` (substitui verde por roxo premium) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (ganho direto):**
```
Compra de R$ 149? Ganha R$ 15 de volta. 💰

Todo pedido na Douravita gera 10% de cashback automático no Douravita Rewards.

✅ Sem taxa
✅ Sem prazo de uso
✅ Usa onde quiser no site

Virou cliente, vira economia.
```

**Primary Text — Variação B (loop de retenção):**
```
Por que a gente dá 10% de volta em todo pedido?

Porque sabemos que se você gostar da creatina Douravita, vai voltar. E queremos que, quando voltar, a próxima compra já comece com desconto.

É simples: comprou, ganhou crédito. Usou, ganhou crédito de novo.
```

**Primary Text — Variação C (institucional):**
```
O Douravita Rewards devolve 10% em créditos a cada compra.

Funciona pra todo mundo, em qualquer produto, sem letra miúda.
```

**Título do anúncio (headline):**
- A: `10% de volta em créditos`
- B: `Cashback em toda compra`
- C: `Compre e ganhe de volta`

## Variações A/B do Formato

1. **V1 — Cofrinho Central:** substitua percentual solo por um cofrinho porquinho dourado com moedas caindo dentro + percentual menor ao lado. Mais lúdico, CTR alto em audiência mais jovem.
2. **V2 — Escada de Benefícios:** em vez de percentual único, mostre níveis "10% até R$ 150 / 15% até R$ 300 / 20% acima". Funciona melhor para incentivar tickets altos.
3. **V3 — Saldo Mostrado:** se for retargeting de base, mostrar "Você tem R$ 34 em crédito esperando". Ultra-personalizado, converte muito em segunda compra.

## Compliance (BR)

- **CDC + Art. 37:** todas as regras do cashback precisam estar claras no site (prazo, tipos de produto, forma de uso). Anúncio pode destacar o benefício, mas não pode omitir condições.
- **Bacen/Procon:** cashback pode ser regulado como "crédito" se muito específico. Preferir "crédito na loja" ou "pontos" para evitar enquadramento em regras bancárias.
- **Meta Ads:** percentuais altos (>20% cashback) podem ser reprovados por "parecer scam". Manter 5-15% para aprovação estável.
- **Produto saúde (Douravita):** sem claim terapêutico — foco 100% em benefício financeiro/loyalty.

## Export Specs

- Formato: PNG (preferido, brilho das moedas) ou JPG 90% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F134-{programa-slug}-{percent}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Moedas 3D fotorrealistas (se IA gerar chanfro estranho, substituir por asset 3D SVG/PNG)
- Seta/ícone dentro do botão CTA
- QR code
- Logo da marca em miniatura (rodapé)
- Termos legais em fonte pequena ("*consulte regras do programa")
- URL / short link
- Saldo personalizado do usuário (via integração, não na imagem)
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Percentual baixo parecendo desconto:** "5% de cashback" em formato idêntico a promo gera confusão com desconto. Abaixo de 7% de cashback, o visual precisa ser MUITO claro que é retorno, não abatimento na hora.
2. **Regras escondidas:** se o cashback só vale em produto X ou depende de ticket mínimo, e isso não aparece no anúncio, o cliente quebra expectativa no checkout e cancela. Sempre incluir `TRUST_MICRO` com a regra principal.
3. **Estética de desconto agressiva:** usar paleta vermelha/urgência descaracteriza. Cashback é "ganho positivo" — paleta verde/dourado/roxo premium. Vermelho quebra a promessa emocional.
