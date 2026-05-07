---
id: F289
template_version: 2.0
name: Cashback on Purchases
category: Finance
subcategory: Fintech — Cashback & Rewards
industry: finance
ad_type: static
angles: [recompensa, economia-recorrente, gratificacao, ancoragem]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, ativacao-cartao, retargeting, uplift-limite]
avoid_for: [luxo-premium-private, b2b-enterprise, cold-audience]
event_tags: [black-friday, cyber-monday, natal, volta-as-aulas]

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
    - { id: taboola_feed_thumbnail, name: "Taboola Feed",        aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,            name: "YouTube Masthead",    aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: gdn_leaderboard,        reason: "728x90 — % + categorias não cabem" }
    - { id: gdn_mobile_banner,      reason: "320x50 — cashback % ilegível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res desktop — perde legibilidade da moeda voando" }
---

# Cashback on Purchases

Anúncio estático com moedas/notas "voando" de volta para o cartão ou carteira — percentual de cashback em destaque, com 2-3 categorias/lojas parceiras listadas. Usar para ativação de uso do cartão, campanhas sazonais de alto volume (BF, Natal) ou retargeting de clientes inativos.

## Psicologia

- **Recompensa visível:** moedas retornando ativa o circuito de dopamina — sinal de "toda compra paga de volta".
- **Ancoragem percentual:** "5% de cashback" se compara mentalmente com desconto imediato — mas com sensação de ganho recorrente.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente verde-dinheiro → petróleo (#00A865 → #0E2A3B) OU amarelo-ouro (#F4C542) com cinza
- Percentual de cashback: amarelo-ouro (#F4C542) ou branco (#FFFFFF) em destaque máximo
- Moedas/notas: ilustração de cédulas brasileiras ou moedas douradas
- Tipografia primária: branco (#FFFFFF) sobre escuro; grafite (#1A1A1A) sobre amarelo
- CTA: preto sólido (#000000) ou branco

**Tipografia:**
- "5%" ou "10%": sans-serif ultra-bold (Inter ExtraBold, Neue Haas Grotesk Display Black) — 120-180pt
- Headline: Inter Bold — 30-38pt
- Categorias/parceiros: Inter SemiBold — 18-22pt
- CTA: Inter Bold caixa alta

**Iluminação:** cartão/carteira com key light 45°, specular suave. Moedas com glow amarelo sutil. Luz semi-hard.

**Sombra:** cartão com drop shadow 45° blur 30px 25% opacidade. Moedas com micro-shadow individual (simulando profundidade 3D).

**Fundo:** gradiente com 2% noise. Opcional: rastro/trail de partículas douradas seguindo as moedas.

**Saturação:** acento amarelo/verde saturado (ouro real), resto médio.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Centro-esquerda (50% largura): cartão de crédito inclinado 10°, com 4-6 moedas/notas "voando" em direção a ele em trajetória curva
2. Direita (40% largura): percentual gigante "5%" + palavra "cashback" menor abaixo
3. Top-right: headline em 2 linhas
4. Bottom-right: 3 categorias com ícones minimalistas ("Mercado 5%", "Restaurantes 3%", "Online 2%")
5. CTA pílula bottom-right
6. Micro-legal rodapé

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15%: headline centralizada
- 15-50%: cartão + moedas voando, centralizado
- 50-70%: percentual gigante centralizado "5%" com "cashback" abaixo
- 70-82%: 3 categorias em bullets horizontais com ícones
- 82-92%: CTA pílula full-width
- 92-100%: micro-legal

**16:9 (wide — yt_masthead, taboola):** SUPORTADO. Layout horizontal: esquerda 45% = cartão + moedas voando com movimento; direita 50% = percentual gigante + headline + categorias + CTA.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a vibrant Cashback ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: rich gradient from deep money-green #00A865 to dark teal #0E2A3B, with 2% film grain, subtle gold particle trail elements, no banding
- Center-left (50% width): photorealistic credit card {CARD_COLOR_DESCRIPTION} tilted at 10 degrees, semi-hard studio key light from top-left at 45 degrees, clean specular highlights on card surface, drop shadow beneath at 45 degrees with 30px blur and 25% opacity
- 4-6 photorealistic Brazilian real banknotes or golden coins flying in curved trajectories toward the card, each with subtle gold glow halo and individual micro-shadows suggesting 3D depth
- Right 40% of frame: MASSIVE percentage "{CASHBACK_PERCENT}%" in ultra-bold sans-serif (Neue Haas Grotesk Display Black), bright gold #F4C542, occupying 40% of image height, zero shadow on text, flat typography
- Just below percentage: word "CASHBACK" in Inter Bold uppercase, white, 40% smaller
- Top-right: headline "{HEADLINE}" in Inter Bold, white, 2 lines
- Below percentage: vertical list of 3 category pills "{CATEGORY_1}", "{CATEGORY_2}", "{CATEGORY_3}" each with tiny category icon (shopping bag, fork, globe) and its own % rate
- Bottom-right: rounded pill CTA button in black with white bold text "{CTA_TEXT}"
- Bottom-left: tiny legal line "{LEGAL_LINE}" in white 55% opacity

STYLE:
- Money-in-motion aesthetic with editorial polish
- Card is the hero with photographic studio lighting; coins/notes are flying; text is flat
- Percentage must dominate visually — readable even at thumbnail
- All text uses solid flat colors, correct spelling mandatory
- Brazilian banknotes rendered with Portuguese face realistic but generic (no recognizable figures)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Massive cashback percentage
2. Credit card with flying coins/notes
3. Headline
4. CTA button
5. Category list
6. Legal line (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (12-22%): Headline "{HEADLINE}" centered, white bold
- Upper-middle (22-50%): Credit card centered, tilted, with 4-6 coins/notes flying toward it in curved trajectory
- Middle (50-70%): MASSIVE percentage "{CASHBACK_PERCENT}%" centered in gold, "CASHBACK" label below
- Lower-middle (70-82%): 3 category pills arranged horizontally with icons
- Lower (82-92%): Full-width black rounded pill CTA with white text
- Bottom (92-98%): Legal line

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (YouTube Masthead / Taboola)

```
Replace COMPOSITION with wide horizontal layout:
- Left 45%: credit card tilted + coins/notes flying toward it in wider arc
- Right 50%: massive cashback percentage (top), headline (below), 3 category pills (middle), CTA pill (bottom)
- Background: gradient widened with more coin trail particles

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Cartão Inter Gold"` |
| `CARD_COLOR_DESCRIPTION` | sim | — | `"matte black credit card with gold edge"` |
| `PRODUCT_STYLE` | sim | `"fintech-dinamico"` | `"fintech-dinamico"` / `"premium-black"` / `"playful"` |
| `PRODUCT_CATEGORY` | sim | `"cartao-credito"` | `"cartao-credito"` / `"conta-digital"` |
| `CASHBACK_PERCENT` | sim | — | `"5"` |
| `HEADLINE` | sim | — | `"Toda compra\nvolta pra você."` |
| `CATEGORY_1` | sim | — | `"Mercado — 5%"` |
| `CATEGORY_2` | sim | — | `"Restaurantes — 3%"` |
| `CATEGORY_3` | sim | — | `"Online — 2%"` |
| `TONE` | sim | `"recompensa-direta"` | `"recompensa-direta"` / `"playful"` / `"premium"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"Pedir Cartão"` | `"Ativar"` / `"Começar"` |
| `LEGAL_LINE` | sim | `"*Cashback creditado em até 30 dias. Consulte regras."` | `"*Sujeito a aprovação cadastral"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#EB3A3A"` (fundo vermelho) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (recompensa direta):**
```
5% de cashback no mercado. 3% em farmácia. 2% em tudo online.

Pagou com Douracard, o dinheiro volta pra sua conta em 30 dias.

Em 1 ano, o brasileiro médio gasta R$ 12 mil em mercado. Você ia deixar R$ 600 na mesa?
```

**Primary Text — Variação B (cálculo / prova):**
```
R$ 4.500 gastos no cartão em 3 meses = R$ 225 de volta na sua conta.

É isso que o cashback faz no Douracard. Sem pontos, sem milhas pra resgatar — dinheiro de verdade, na sua conta.

Peça o seu em 3 minutos.
```

**Primary Text — Variação C (direta):**
```
Cartão que paga de volta. 5% mercado, 3% farmácia.

Peça grátis. Sem anuidade.
```

**Título do anúncio (headline):**
- A: `5% de cashback — dinheiro de volta`
- B: `Cartão que te paga pra usar`
- C: `R$ 600 por ano de volta`

## Variações A/B do Formato

1. **V1 — Fundo amarelo ouro:** substitua verde/petróleo por amarelo-ouro sólido (#F4C542), texto em preto, cartão escuro. Percebido como "premium aspiracional". Melhor para cartão com anuidade ou linha platinum.
2. **V2 — Dashboard do app em vez de cartão:** substitua cartão físico por mockup do app mostrando "R$ 47,50 de cashback este mês" no dashboard. Mais digital / educa o uso recorrente.
3. **V3 — Calculator style:** mostre equação visual — "Gasto: R$ 1.000 → Cashback: R$ 50" com setas grandes. Funciona como ad educativo em TOFU para quem não entende cashback.

## Compliance (BR)

- **BACEN / CMN 4.725/2019:** programas de cashback de cartão devem ter regras claras acessíveis. Se houver teto mensal, cashback escalonado ou vencimento de saldo, incluir em LEGAL_LINE.
- **CDC Art. 37 + Art. 31:** "5% em tudo" sem asterisco é enganoso se na verdade só vale para categoria x. Declarar categorias/limites no ad.
- **Meta Ads — política financeira:** exige autorização de anunciante financeiro para anúncios de cartão. Claim de "sem anuidade" deve ser verdade permanente, não promocional.
- **LGPD:** cartão mockup não pode ter número de CC real ou nome real.

## Export Specs

- Formato: PNG (preferido para nitidez do %) ou JPG 92% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F289-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo Douracard / instituição
- Bandeiras (Visa, Mastercard)
- QR code para pedir cartão
- Seta do CTA
- Selo BACEN / autorização
- Termos legais longos (tabela completa)
- URL / short link

## Erros Comuns

1. **% genérica sem categoria:** "5% cashback" sem explicar em quê soa enganoso. O usuário clica, descobre que é só viagem, e churn vai ao céu. Sempre listar 2-3 categorias com % real.
2. **Cédulas reais:** modelo pode gerar notas brasileiras com rosto reconhecível. Banco Central restringe reprodução fiel — manter estilizada/fictícia.
3. **Promessa de retorno exagerada:** "ganhe R$ 2.000 por mês em cashback" é reprovado + induz a uso compulsivo. Usar exemplos realistas (R$ 50-200 mensais).
