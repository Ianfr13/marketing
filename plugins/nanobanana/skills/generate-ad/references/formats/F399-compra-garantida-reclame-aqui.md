---
id: F399
template_version: 2.0
name: Compra Garantida / Reclame Aqui
category: Brasil & LATAM
subcategory: Trust / Social Proof Brasileiro
industry: multi
ad_type: static
angles:
- trust
- reducao-de-risco
- prova-social-institucional
- conversao
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- cold
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- cold-audience
- ticket-alto
- cetica
- ecommerce-novo
- reducao-cac
avoid_for:
- produto-fisico-sem-reputacao
- marca-recem-criada-sem-historico
- b2b-enterprise
event_tags: []
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: horizontal
  '4:5':
    pixels: 1080x1350
    layout: horizontal
    recommended: true
  '9:16':
    pixels: 1080x1920
    layout: vertical
  '16:9':
    pixels: 1200x628
    layout: wide
    supported: true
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
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  - id: fb_right_column
    name: Facebook Right Column
    aspect: '1:1'
    pixels: 1080x1080
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_feed_thumbnail
    name: Taboola Feed Thumbnail
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 — múltiplos selos não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — selos ilegíveis
template_color_defaults:
  BG_PRIMARY: '#FFFFFF'
  BG_SECONDARY: '#EFF6FF'
  TEXT_PRIMARY: '#1E3A8A'
  BADGE_BG: '#F5821F'
  BADGE_BG_2: '#10B981'
  BADGE_BG_3: '#1E40AF'
  CTA_BG: '#10B981'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, clean corporate studio
  lighting from top-left at 45 degrees, soft specular highlights, subtle drop shadow
  beneath at 45 degrees with 15% opacity blur, product straight on
template_text_defaults:
  BADGE_BG: '#10B981'
  BADGE_BG_2: '#F59E0B'
  BADGE_BG_3: '#3B82F6'
  RA_SCORE: '9.2'
  REVIEW_COUNT: '3.847'
  TEXT_PRIMARY: '#FFFFFF'
---

# Compra Garantida / Reclame Aqui

Anúncio estático com múltiplos selos de confiança brasileiros (Reclame Aqui RA1000, Compra Garantida, Site Blindado, eBit, Google Reviews) alinhados como uma faixa de credibilidade. Usar para reduzir risco percebido em cold audience, aumentar conversão em ticket alto e criar contraste com ecommerces sem histórico.

## Psicologia

- **Transferência de confiança:** selos de instituições reconhecidas (Reclame Aqui, eBit) emprestam credibilidade de terceiros à marca — efeito halo.
- **Redução de risco percebido:** ver "Compra Garantida", "7 dias para arrependimento", "SSL" lado a lado dissolve a ansiedade típica de cold audience em produto novo.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco puro (#FFFFFF) ou azul bancário claro (#EFF6FF)
- Texto principal: azul profundo (#1E3A8A) ou preto antracite (#111111)
- Selo Reclame Aqui: laranja oficial (#F5821F) + dourado medalha
- Selo Compra Garantida: verde sucesso (#10B981)
- Selo Site Blindado: azul (#1E40AF)
- CTA: verde (#10B981) ou azul bancário (#1E40AF)
- Accent confiança: dourado (#D4AF37) para medalhas

**Tipografia:**
- Headline: Inter Bold / Montserrat Bold caixa alta
- Texto selos: Inter SemiBold
- Rating/estrelas: Inter Bold
- Body/CTA: Inter SemiBold

**Iluminação do produto:** key light soft a 45° vinda do topo-esquerda, "corporativa limpa". Specular discreto. Drop shadow: ângulo 45°, blur 25px, preto 15% opacidade.

**Fundo:** branco flat ou gradiente azul bancário muito suave — passa formalidade corporativa. Zero noise.

**Saturação:** baixa — estética bancária/oficial.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top (10%): headline "COMPRA 100% SEGURA" em bold
2. Centro-esquerda: produto hero (30% da largura)
3. Centro-direita: stack vertical de 3-4 selos (Reclame Aqui + Compra Garantida + Site Blindado + 5 estrelas Google)
4. Abaixo dos selos: "Nota 9.2 no Reclame Aqui" e "4.9 ★ Google (2.348 reviews)"
5. CTA base: "COMPRAR COM SEGURANÇA"
6. Micro-texto: "7 dias pra arrependimento • Dinheiro de volta • SSL 256 bits"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px / bottom 250px
- Top (10-20%): Headline + badge principal
- 20-50%: Produto hero centralizado
- 50-78%: Stack de selos em grid 2x2 + ratings
- 78-90%: CTA full-width
- 90-100%: Garantias microtexto

**16:9 (suportado — Taboola, wide banners):**
- Esquerda 40%: produto hero
- Direita 60%: headline + selos horizontais + CTA

## Prompt Template Nano Banana Pro

### Base (aspect 1:1, 4:5 e 16:9)

```nano-banana-template
Create a Trust Badges / Compra Garantida ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: flat {BG_PRIMARY} or very subtle light blue gradient {BG_SECONDARY}, zero texture, clean banking aesthetic
- Top strip (10% of image height): headline "{HEADLINE}" (e.g. "COMPRA 100% SEGURA") in bold {TEXT_PRIMARY} uppercase, Inter Bold style, centered or left-aligned
- Center-left (30% width): {HERO_SCENE}
- Center-right: vertical stack of 3-4 rectangular trust badges, each with flat icon + label:
 1. Reclame Aqui RA1000 badge ({BADGE_BG} background, gold medal icon, white text "RA1000 • Nota {RA_SCORE}")
 2. Compra Garantida badge ({BADGE_BG_2} rectangle, lock icon, white text "COMPRA GARANTIDA")
 3. Site Blindado / SSL badge ({BADGE_BG_3}, shield icon, white text "SITE BLINDADO • SSL")
  4. Google Reviews badge (white background with google colors, "★★★★★ 4.9 ({REVIEW_COUNT} avaliações)")
- Below stack of badges: small dark navy text "Nota {RA_SCORE}/10 no Reclame Aqui"
- Bottom center: green rectangular CTA button {CTA_BG} with bold white text "{CTA_TEXT}" (e.g. COMPRAR COM SEGURANÇA)
- Thin bottom strip: dark gray small text "7 dias pra arrependimento • Dinheiro de volta • SSL 256 bits"

STYLE:
- Corporate trust aesthetic, clean, bank-formal
- All text elements use solid flat colors with correct spelling mandatory
- Only the product has photographic lighting — all UI elements are flat
- Badges are rectangular with crisp edges, medals and shields rendered as flat icons
- Feels official, reduces purchase anxiety
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Trust badges stack
2. Product hero
3. Headline
4. CTA
5. Rating details
6. Guarantee microtext (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): headline "COMPRA 100% SEGURA" + main RA badge
- Middle-upper (20-50%): product hero centered
- Middle-lower (50-78%): 2x2 grid of trust badges + Google stars rating
- Lower (78-90%): CTA button full-width green
- Bottom strip: 7 dias + SSL microtext

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"everyday"` |
| `HEADLINE` | sim | — | `"COMPRA 100% SEGURA"` |
| `RA_SCORE` | sim | — | `"9.2"` (nota real no Reclame Aqui) |
| `REVIEW_COUNT` | sim | — | `"2.348"` |
| `TONE` | sim | `"trust"` | `"trust"` / `"corporate"` / `"calming"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"COMPRAR COM SEGURANÇA"` | `"QUERO GARANTIA"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |
| `GUARANTEE_TEXT` | não | `"7 dias pra arrependimento"` | `"30 dias satisfação garantida"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (trust explícito):**
```
Douravita — Nota 9.2 no Reclame Aqui. RA1000 há 2 anos consecutivos.

✅ Compra Garantida
✅ 30 dias pra devolver se não gostar
✅ SSL 256 bits (o mesmo do banco)
✅ 4.9 ★ no Google (2.348 avaliações)

Se você nunca comprou com a gente, esse é o sinal verde.
```

**Primary Text — Variação B (redução de objeção):**
```
"Mas e se não funcionar?"

Se você comprar a Creatina Douravita e não gostar, devolve em 30 dias e a gente estorna 100%. Sem pergunta, sem burocracia.

É por isso que temos nota 9.2 no Reclame Aqui e mais de 2.000 avaliações 5 estrelas no Google.

Pode comprar tranquilo.
```

**Primary Text — Variação C (prova institucional):**
```
Certificados que comprovam:

📊 Reclame Aqui: Nota 9.2 • Selo RA1000
🛡️ Site Blindado • SSL 256 bits
⭐ Google Reviews: 4.9 (2.348)
✅ Compra Garantida 30 dias

Douravita — não falta prova de confiança.
```

**Título do anúncio (headline):**
- A: `Nota 9.2 no Reclame Aqui`
- B: `Compra 100% segura, 30 dias de garantia`
- C: `Selo RA1000 • SSL • 4.9 estrelas`

## Variações A/B do Formato

1. **V1 — Selo Único Dominante:** ao invés de stack de 4 selos, apenas 1 gigante centralizado (ex: "NOTA 9.2 RECLAME AQUI") ocupando 50% da imagem. Mais impacto, menos dispersão.
2. **V2 — Tabela de Comparação Marca vs Concorrentes:** 3 colunas mostrando Douravita vs Marca X vs Marca Y, comparando notas RA, SSL, garantia. Útil pra warm audience que compara.
3. **V3 — Review Real em Destaque:** foto circular de cliente + review real copiado do Reclame Aqui + nota + data. Combina trust institucional com prova social humana.

## Compliance (BR)

- **Reclame Aqui / eBit:** uso de selos (RA1000, RA500) exige que a marca tenha a certificação atual — verificar validade antes de publicar.
- **CDC Art. 37:** se a nota exibida (9.2) cair abaixo disso, o ad precisa ser atualizado — continuar com nota antiga é propaganda enganosa.
- **Lei do SAC (Decreto 6.523):** prometer "dinheiro de volta em 30 dias" vira obrigação legal — precisa cumprir sob pena de PROCON.
- **Meta Ads:** formato é aprovado estavelmente (trust = baixo risco de policy).
- **Produto saúde (Douravita):** claim no trust institucional/garantia, jamais em efeito terapêutico.

## Export Specs

- Formato: PNG (preferido — logos/selos precisam de nitidez) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F399-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Selos oficiais vetoriais (Reclame Aqui, Site Blindado, eBit) — IA erra consistentemente
- Logo Google Reviews oficial (precisa ser exato)
- Logo da marca em miniatura
- Ícone dentro do CTA
- Termos legais ("*30 dias contados do recebimento, produto lacrado")
- URL / short link
- Selos ANVISA / ABNT

## Erros Comuns

1. **Selos falsos ou expirados:** exibir RA1000 sem ter a certificação ativa = processo + queda imediata do listing. Sempre checar dashboard do Reclame Aqui antes.
2. **Nota inflada:** arredondar 8.7 pra 9.0 "porque fica bonitinho" gera reclamação — usar sempre o valor real atualizado.
3. **Mais de 5 selos:** stack muito longo parece "excesso de desculpa" — efeito contrário, reduz credibilidade. Manter 3-4 selos estratégicos.
