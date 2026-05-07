---
id: F468
template_version: 2.0
name: Social Proof / Recent Purchase
category: E-Commerce & DTC
subcategory: Retargeting & Remarketing
industry: multi
ad_type: static
angles: [social-proof, fomo, prova-volume, validacao-manada]
funnel_stages: [mofu, bofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [quebrar-ceticismo, validacao-social, conversao-hesitante, retargeting]
avoid_for: [premium-luxo, nicho-ultra-pequeno, b2b-enterprise]
event_tags: []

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
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — feed de notificações parece spam em ambiente editorial" }
    - { id: taboola_midarticle,     reason: "Native — lembra plugin de trustpulse, rejeitado" }
    - { id: yt_masthead,            reason: "16:9 — stack de notificações precisa de altura" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem altura para múltiplas notificações" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — nomes e cidades ficam ilegíveis" }
---

# Social Proof / Recent Purchase

Anúncio estático que simula um feed de notificações de compras reais ("Maria de BH acabou de comprar"). 3-5 cards empilhados com nome parcial, cidade, produto e timestamp recente. Usar em audiência hesitante (clicou mas não comprou) para quebrar ceticismo com prova de volume e tração.

## Psicologia

- **Manada (Cialdini):** ver muitas outras pessoas comprando ativa o viés de validação social — "se tantos compram, deve ser bom".
- **Recência + proximidade:** timestamps de minutos ("há 3 min") e cidades brasileiras criam sensação de tempo real e relevância cultural, aumentando confiança.

## Visual DNA

**Paleta (uso exato):**
- Fundo: neutro claro (#F8F9FA) ou escuro mode (#0F172A)
- Cards de notificação: branco (#FFFFFF) ou cinza claro com borda fina (#E5E7EB)
- Headings: azul escuro (#1A1A2E)
- Ícones de verificação/produto: verde (#16A34A) ou azul brand
- Timestamp: cinza médio (#6B7280)
- CTA: preto sólido (#000000) com texto branco

**Tipografia:**
- Headline ("EM TEMPO REAL"): Inter Bold 28pt caixa alta
- Nome do comprador (card): Inter SemiBold 22pt
- Linha de produto/cidade: Inter Regular 18pt
- Timestamp: Inter Medium 14pt cinza
- CTA: Montserrat Bold 22pt

**Iluminação do produto:** miniaturas dentro dos cards em iluminação flat, soft-box uniforme, sem drama (parece thumbnail de e-commerce). Sem shadow individual (os cards têm shadow própria).

**Fundo:** flat com 2% noise. Cards com drop shadow sutil: ângulo 90°, blur 8px, preto 10%, para dar profundidade tipo iOS notification.

**Saturação:** baixa no geral — cards são neutros, apenas ponto verde/azul de "verificado" tem saturação.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 8-18%: headline "COMPRARAM AGORA" / "EM TEMPO REAL" + contador diário discreto ("+238 hoje")
2. 18-82%: stack vertical de 3-4 cards de notificação
   - Cada card: avatar circular genérico ou inicial + nome parcial ("Maria S.") + linha "comprou Creatina 300g" + cidade + timestamp
   - Produto em thumb pequeno à direita de cada card
   - Selo verde "verificado" opcional
3. 82-92%: CTA preto
4. 92-100%: texto fino "Atualizado em tempo real"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-22%: headline
- 22-82%: stack de 5 cards (mais altos, mais cards em vertical)
- 82-90%: CTA full-width
- 90-100%: legenda de atualização

**16:9:** NÃO SUPORTADO. Stack vertical é o hero — em wide, cards ficam achatados e ilegíveis. Usar F469 (low-stock) em wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a social proof recent-purchases feed ad in {ASPECT_RATIO} aspect ratio.

COMPOSITION (horizontal layout, notification feed aesthetic):
- Background: clean off-white #F8F9FA with 2% subtle grain
- Top 8-18%: headline "{HEADLINE}" in Inter Bold uppercase, navy #1A1A2E, left-aligned, with small counter chip "{COUNTER_CHIP}" on the right in green pill badge
- Middle 18-82%: vertical stack of {CARD_COUNT} notification cards, each card is a rounded white rectangle with thin #E5E7EB border, soft drop shadow below at 90 degrees 10% opacity 8px blur
  - Each card contains: small circular avatar with colored initials on the left, middle column with purchaser name "{BUYER_NAME}" in Inter SemiBold on top line and purchase description "acabou de comprar {PRODUCT_NAME}" in Inter Regular smaller below with city "{BUYER_CITY}", small green verified check icon, rightmost column small product thumbnail of {PRODUCT_HERO_VISUAL}, far right small gray timestamp "{TIMESTAMP}" in Inter Medium
  - Cards separated by small vertical gap (~16px)
- Lower 82-92%: rectangular black CTA button with white bold text "{CTA_TEXT}"
- Bottom 92-100%: tiny italic gray text "{UPDATE_NOTE}"

STYLE:
- iOS-style notification cards, Stripe / Bluesky clean UI aesthetic
- Cards feel alive and fresh, not cluttered
- Names are partial (first name + last initial) — protects privacy while feeling real
- Brazilian cities (São Paulo, Belo Horizonte, Curitiba, Recife, Porto Alegre, Salvador)
- Correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Top 3 notification cards
2. Headline
3. CTA
4. Counter chip
5. Remaining cards
6. Update note

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-22%): headline + counter chip
- Middle (22-82%): vertical stack of 5 notification cards, same format
- Lower (82-90%): CTA full-width black button
- Bottom (90-100%): update note

Everything else (palette, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `HEADLINE` | sim | `"COMPRARAM AGORA"` | `"EM TEMPO REAL"` |
| `COUNTER_CHIP` | sim | — | `"+238 HOJE"` / `"LIVE"` |
| `CARD_COUNT` | sim | `"4"` | `"3"` / `"4"` / `"5"` (9:16) |
| `BUYER_NAME` | sim | — | lista: `["Maria S.", "Rafael C.", "Juliana M.", "Pedro G."]` |
| `BUYER_CITY` | sim | — | lista: `["São Paulo, SP", "Belo Horizonte, MG", "Curitiba, PR"]` |
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"small matte-black supplement jar thumbnail"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium"` |
| `TIMESTAMP` | sim | — | lista: `["há 2 min", "há 5 min", "há 12 min", "há 18 min"]` |
| `CTA_TEXT` | sim | `"PEDIR O MEU"` | `"NÃO FICAR DE FORA"` |
| `UPDATE_NOTE` | não | `"Atualizado em tempo real"` | `"Dados dos últimos 60 minutos"` |
| `TONE` | sim | `"neutro-informativo"` | `"neutro-informativo"` / `"urgente"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (prova de volume):**
```
Nos últimos 60 minutos, 83 pessoas compraram Creatina Douravita. 🧾

📍 Maria — São Paulo
📍 Rafael — BH
📍 Juliana — Curitiba
📍 Pedro — Recife

Não é anúncio de influenciador: é gente comum que decidiu começar. Se virou maioria, tem motivo.
```

**Primary Text — Variação B (quebra de ceticismo):**
```
Se você ainda está na dúvida, olha quem não está:

238 compras só hoje, de 17 cidades diferentes. Sem influencer, sem campanha massiva — só boca a boca de quem testou.

Clica aí pra ver se a tua cidade já apareceu no feed.
```

**Primary Text — Variação C (FOMO direto):**
```
238 pessoas hoje. 4 só nos últimos 18 minutos.
Creatina Douravita está rodando. Entra nessa.
```

**Título do anúncio (headline):**
- A: `238 compraram hoje`
- B: `Em tempo real agora`
- C: `Por que tanta gente está comprando`

## Variações A/B do Formato

1. **V1 — Mapa do Brasil:** substitua a stack de cards por mapa do Brasil com pontos pulsantes mostrando compras por estado. Mais visual, menos texto, ótimo em feed.
2. **V2 — Ticker Horizontal:** cards em linha horizontal rolando (aparência estática no print mas com sugestão de movimento/scroll). Funciona melhor em 1:1.
3. **V3 — Gráfico Crescente:** ao invés de cards, linha crescente "Compras hoje: 238 (+42% vs ontem)" com 3-4 avatares abaixo. Mais data-driven, apela a audiência analítica.

## Compliance (BR)

- **LGPD:** nunca mostrar nome completo ou sobrenome completo do comprador sem consentimento. Usar iniciais ou primeiro nome + inicial do sobrenome. Cidade é aceitável.
- **Meta Ads:** notificações devem refletir compras reais. Inventar clientes fictícios é "falsa representação" e pode derrubar conta. Ligar a plataforma a feed real de pedidos é o caminho seguro.
- **CDC Art. 37:** prova social implícita precisa ser verdadeira. Se "238 hoje" é mentira, é propaganda enganosa passível de multa.
- **Produto saúde (Douravita):** cards não podem incluir depoimento ("Maria diz: acabou com minha dor") — só fato de compra. Depoimentos com resultado exigem CRN/CRF.

## Export Specs

- Formato: PNG (preferido — cards com shadow sutil pixelizam em JPG) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F468-social-proof-{produto-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone no CTA
- QR code
- Logo da marca em miniatura
- Termos legais ("*dados agregados das últimas 24h")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Todos os nomes de uma cidade só:** quebra o efeito manada. Diversificar entre capitais (SP, BH, Curitiba, Recife, Salvador, Porto Alegre) para parecer tração nacional.
2. **Timestamps longos ("há 2 horas"):** formato vive de recência. Máximo aceitável: "há 30 min". Ideal: todos sub-20 minutos.
3. **Cards com muitos detalhes:** se cada card tem 3-4 linhas, vira muro de texto. Manter 2 linhas: nome+produto numa, cidade+timestamp na outra.
