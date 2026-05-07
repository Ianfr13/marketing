---
id: F301
template_version: 2.0
name: NFT / Digital Collectible
category: Finance
subcategory: Crypto & Web3
industry: finance
ad_type: static
angles: [novidade, colecionismo, hype, exclusividade]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, lead-gen, community-build]
avoid_for: [conservative-audience, b2b-enterprise, senior-55+]
event_tags: [drop, launch, mint-week]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — crypto/NFT viola diretriz editorial Taboola" }
    - { id: taboola_midarticle,     reason: "Native — Taboola bane promoções crypto" }
    - { id: yt_masthead,            reason: "Meta pode reprovar por categoria crypto sensível" }
    - { id: gdn_mobile_banner,      reason: "320x50 não renderiza arte do NFT" }
    - { id: gdn_large_mobile,       reason: "320x100 idem" }
    - { id: fb_right_column,        reason: "Crypto tem baixa taxa de aprovação em right column" }
---

# NFT / Digital Collectible

Anúncio estático para drop de NFT / colecionável digital. Arte do token como hero, escassez numérica explícita ("#047/1000"). Usar para TOFU de comunidade cripto ou MOFU pré-mint — audiência já aquecida em Discord/Twitter.

## Psicologia

- **Escassez numerada:** "#047 of 1000" é scarcity artificial validada (hard-coded on-chain) — CTR alto em colecionador.
- **Hype visual:** arte vibrante + efeito holográfico aciona FOMO estético antes da razão.

## Visual DNA

**Paleta (uso exato):**
- Fundo: roxo-neon (#8B5CF6 → #EC4899) gradiente ou dark-crypto (#0F0F1E)
- Destaque: ciano-holográfico (#06B6D4) + magenta (#EC4899)
- Texto: branco puro (#FFFFFF)
- Accent: dourado iridescente (#FFD60A)
- Borda holográfica: gradient rainbow 40% opacity

**Tipografia:**
- Headline: display futurista (Space Grotesk Bold, Orbitron) 44pt
- Número do token: mono digital (JetBrains Mono) 32pt
- CTA: Space Grotesk SemiBold 22pt

**Iluminação:** arte do NFT com glow holográfico (blur 60px, multi-color, 40% opacity). Partículas/dust em brilho à volta (bokeh digital).

**Fundo:** gradiente animado-simulado (streaks de luz) + 5% noise. Grid sutil web3 (1px linhas, 8% opacity).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**
1. Centro: arte do NFT em card quadrado com borda holográfica (60% width)
2. Top-left: número do token "#{TOKEN_NUMBER}/{TOTAL_SUPPLY}"
3. Top-right: selo "VERIFIED" ou "{COLLECTION_NAME}"
4. Abaixo do card: headline "{HEADLINE}" + tagline
5. Rodapé: CTA + tag blockchain ("on Ethereum" / "on Polygon")

**9:16 (vertical — ig_stories, fb_stories):**
- Top 10-20%: collection name + token number
- 20-70%: arte do NFT dominando o centro
- 70-85%: headline + floor price
- 85-100%: CTA + blockchain tag

**16:9:** NÃO SUPORTADO. Arte quadrada do NFT perde força em wide; usar F330 (Video Testimonial) ou vídeo animado para masthead.

## Prompt Template Nano Banana Pro

### Base (1:1 e 4:5)

```nano-banana-template
Create an NFT drop announcement ad in {ASPECT_RATIO} aspect ratio for {COLLECTION_NAME}.

COMPOSITION (horizontal layout):
- Background: deep web3 gradient from violet #8B5CF6 to magenta #EC4899 with subtle streaks of light, 5% noise, faint 1px grid pattern at 8% opacity
- Center: square card 60% of image width displaying the NFT artwork "{ARTWORK_DESCRIPTION}", surrounded by iridescent holographic border (rainbow gradient 3px stroke) with soft multi-color glow at 60px blur 40% opacity behind card
- Top-left corner: token number "#{TOKEN_NUMBER}/{TOTAL_SUPPLY}" in white JetBrains Mono monospace bold
- Top-right corner: small verified badge with collection name "{COLLECTION_NAME}"
- Just below card: headline "{HEADLINE}" in white Space Grotesk Bold uppercase
- Sub-headline below: tagline "{TAGLINE}" in lighter weight
- Bottom strip: CTA button in bright cyan #06B6D4 with white text "{CTA_TEXT}", below it small tag "{BLOCKCHAIN_TAG}"
- Subtle digital dust particles / bokeh around the artwork

STYLE:
- Web3 / crypto digital aesthetic, iridescent holographic accents, vibrant and futuristic
- Artwork is hero, everything else is digital chrome frame
- All text solid flat, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. NFT artwork
2. Token number
3. Headline
4. CTA
5. Collection badge
6. Blockchain tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 10-20%: Collection name + token number
- 20-70%: NFT artwork dominant centered, holographic border
- 70-85%: Headline + floor price small
- 85-100%: Cyan CTA button + blockchain tag

Everything else (style, palette, lighting) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `COLLECTION_NAME` | sim | — | `"Douravita Genesis"` |
| `PRODUCT_STYLE` | sim | `"web3-neon"` | `"web3-neon"` / `"minimalist-web3"` |
| `PRODUCT_CATEGORY` | sim | `"nft"` | `"nft"` |
| `ARTWORK_DESCRIPTION` | sim | — | `"cyberpunk lion head with holographic mane"` |
| `TOKEN_NUMBER` | sim | — | `"047"` |
| `TOTAL_SUPPLY` | sim | — | `"1000"` |
| `HEADLINE` | sim | — | `"MINT NOW"` / `"DROP AO VIVO"` |
| `TAGLINE` | sim | — | `"1000 peças. 1000 vidas."` |
| `BLOCKCHAIN_TAG` | sim | — | `"on Polygon"` |
| `FLOOR_PRICE` | não | — | `"0.08 ETH"` |
| `CTA_TEXT` | não | `"MINTAR AGORA"` | `"JOIN WHITELIST"` |
| `TONE` | sim | `"hype"` | `"hype"` / `"refined-web3"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (hype drop):**
```
Drop ao vivo. 1000 peças. Mint público em 4h.

Quem tem essa arte no Genesis leva pra vida:
- Acesso vitalício ao clube
- Drops futuros free mint
- Canal privado com o artista

Link na bio.
```

**Primary Text — Variação B (utility-first):**
```
NFT sem utility é jpg caro.

O Genesis Douravita dá: acesso Discord, whitelist em todos os drops futuros, split de 5% das vendas secundárias.

Mint sábado, 20h BRT.
```

**Primary Text — Variação C (comunidade):**
```
Não é só arte. É pertencimento.

1000 holders. 1 comunidade. Pra sempre.
```

**Título do anúncio (headline):**
- A: `Genesis — 1000 peças`
- B: `Mint sábado 20h`
- C: `Última whitelist aberta`

## Variações A/B do Formato

1. **V1 — Minimalista White:** fundo branco puro, NFT com sombra suave, tipografia preta. Menos hype, mais "blue-chip". Usar para coleções premium (Art Blocks style).
2. **V2 — Grid de 4 NFTs:** mostra 4 variações da coleção (raridades) em grid 2x2. Funciona para anunciar a coleção inteira, não um drop único.
3. **V3 — Animação estática:** NFT com "frame de GIF" sugerido (duplicação translucida atrás) — parece que tá se movendo. Mais scroll-stopping.

## Compliance (BR)

- **CVM Resolução 175 (2023):** NFTs com "yield" ou "profit share" podem ser classificados como security — exige registro. Manter copy em "colecionável / acesso à comunidade", não em "investimento".
- **Meta Ads:** crypto/NFT em categoria restrita — exige pré-aprovação do domínio + disclosure explícito.
- **CDC:** mint price e royalty % devem estar visíveis no hotsite — não esconder em small print.

## Export Specs

- Formato: PNG (preferido — detalhes holográficos finos) ou JPG 92%, <1MB
- Color space: sRGB
- DPI: 72
- Nome do arquivo: `F301-{collection-slug}-{token}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo da blockchain (Ethereum/Polygon/Solana) em vetor
- QR code do contract address
- Discord/Twitter/OpenSea logos
- Disclaimer "Não é investimento financeiro"
- Smart contract hash em small print

## Erros Comuns

1. **Arte genérica AI-art:** coleções que não têm personalidade visível (estilo, artista, narrativa) floppam. Gerar arte distinta, não "mais um Bored Ape".
2. **Sem number / total supply:** esconder "#047/1000" elimina o gatilho de scarcity — sempre mostrar na imagem.
3. **CTA financeirizado:** "invista R$ 200" → trigger Meta rejection + CVM risk. Usar "mintar", "garantir vaga", "join community".
