---
id: F396
template_version: 2.0
name: Sazonal BR / Black Friday Brasil
category: Brasil & LATAM
subcategory: Seasonal / Event-Based
industry: multi
ad_type: static
angles: [urgencia-sazonal, desconto-agressivo, fomo-calendario, brasilidade]
funnel_stages: [bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, flash-sale, pico-sazonal, campanha-tematica]
avoid_for: [evergreen, brand-awareness, premium-luxo-nao-sazonal]
event_tags: [black-friday, black-friday-brasil, cyber-monday, dia-dos-pais-br, dia-das-maes-br, natal, dia-do-consumidor]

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
    - { id: taboola_feed_thumbnail, reason: "Native — visual agressivo Black Friday viola diretrizes editoriais" }
    - { id: taboola_midarticle,     reason: "Native — promocional puro" }
    - { id: yt_masthead,            reason: "16:9 — hierarquia vertical do desconto quebra em wide" }
    - { id: gdn_leaderboard,        reason: "728x90 — percentual gigante + contador + produto não cabem" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: fb_right_column,        reason: "Low-res — desconto ilegível em miniatura" }
---

# Sazonal BR / Black Friday Brasil

Anúncio estático temático para datas comemorativas brasileiras (Black Friday, Dia das Mães, Dia dos Pais, Natal, Dia do Consumidor), com desconto agressivo, contador de tempo e estética visual característica da data. Usar para o pico de conversão em janela sazonal curta (24h a 7 dias).

## Psicologia

- **Urgência de calendário:** a data é fixa e pública — "só hoje na Black Friday" é percebido como verdadeiro porque todo mundo sabe que ela acaba.
- **Permissão social de comprar:** datas sazonais dão licença mental para gastar ("é Black Friday, posso aproveitar") — reduz culpa pós-compra.

## Visual DNA

**Paleta (uso exato — varia por data):**
- **Black Friday:** preto absoluto (#000000) + amarelo neon (#FFEE00) + vermelho alerta (#EF4444)
- **Dia das Mães:** rosa pastel (#F9A8D4) + dourado (#D4AF37) + verde oliva (#84CC16)
- **Dia dos Pais:** azul marinho (#1E293B) + caramelo (#B45309) + branco (#FFFFFF)
- **Natal:** verde pinheiro (#166534) + vermelho natalino (#B91C1C) + dourado (#EAB308)
- **Dia do Consumidor:** azul Brasil (#002776) + amarelo Brasil (#FFCC29) + branco
- CTA: sempre cor contrastante com a paleta (geralmente branco/preto sólido)

**Tipografia:**
- Percentual de desconto: sans-serif ultra-bold condensada (Anton, Impact) em tamanho GIGANTE
- Headline: Montserrat Black caixa alta
- Contador de tempo: mono-space digital (Inter Tight Bold)
- Body/CTA: Inter SemiBold

**Iluminação do produto:** key light hard a 45°, saturada conforme a paleta da data (rim light rosa para Dia das Mães, verde para Natal). Drop shadow: ângulo 45°, blur 30px, preto 40% opacidade.

**Fundo:** gradiente ou sólido temático + 6% noise. Adicionar elementos decorativos flat da data: confete (Black Friday), flores (Dia das Mães), pinheiros estilizados (Natal), bola de futebol (Dia dos Pais opcional).

**Saturação:** alta — datas sazonais competem por atenção no feed.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top (12%): faixa temática com nome do evento ("BLACK FRIDAY 2026") em tipografia dominante
2. Centro-esquerda: produto hero (35% da largura) com rim light saturado da paleta
3. Centro-direita: percentual gigante "ATÉ -X% OFF" ocupando 35% da altura
4. Contador horizontal "ACABA EM 02:14:37" em mono-space abaixo do percentual
5. Ornamentos flat da data nas bordas (confete, flores, etc.)
6. CTA base: "COMPRAR NA [EVENTO]"
7. Micro-texto: "Oferta válida até 23:59 do dia X"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px / bottom 250px
- Top (10-20%): Nome do evento + contador
- 20-50%: Produto hero centralizado
- 50-75%: Percentual de desconto dominante
- 75-88%: CTA full-width
- 88-100%: Micro-texto validade

**16:9:** NÃO SUPORTADO. Hierarquia vertical de desconto não sobrevive ao wide. Usar F121 (Price-Drop Banner) adaptado à paleta sazonal para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Brazilian seasonal event ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} themed for {EVENT_NAME}.

COMPOSITION (horizontal layout):
- Background: saturated {PRIMARY_COLOR} (see palette per event) with 6% film grain texture overlay, decorative flat ornaments of {EVENT_ORNAMENTS} (e.g. yellow confetti for Black Friday, pink flowers for Dia das Mães, pine sprigs for Natal) scattered subtly in corners at 30% opacity
- Top strip (12% of image height): bold banner with the event name "{EVENT_NAME_DISPLAY}" (e.g. "BLACK FRIDAY 2026" / "DIA DAS MÃES") in massive ultra-bold condensed sans-serif, {ACCENT_COLOR} background with white text or vice-versa
- Center-left (35% width): photorealistic hero shot of {PRODUCT_HERO_VISUAL}, studio lighting with hard key light from top-left at 45 degrees, rim light in {ACCENT_COLOR} on the opposite side for thematic mood, drop shadow beneath at 45 degrees with 40% opacity blur
- Center-right: massive discount "ATÉ -{DISCOUNT_PERCENT}%\nOFF" in {CONTRAST_COLOR} ultra-bold condensed sans-serif (Anton / Impact style), stacked 2 lines, occupying 35% of image height, solid flat color
- Below discount: horizontal countdown timer "ACABA EM {HOURS}:{MINUTES}:{SECONDS}" in monospace digital style, same {CONTRAST_COLOR}
- Ornamental flat icons of {EVENT_ORNAMENTS} around the corners
- Bottom center: {CTA_COLOR} rectangular CTA button with bold white text "{CTA_TEXT}" (e.g. COMPRAR NA BLACK FRIDAY)
- Thin bottom strip: small text "Oferta válida até 23:59 do dia {END_DATE}"

STYLE:
- Bold, thematic, high-energy commercial design, scroll-stopping at thumbnail
- All text elements use solid flat colors with correct spelling mandatory
- Only the product has photographic lighting — all UI elements are flat
- Decorative ornaments are flat illustrations, not photorealistic
- Palette strictly follows the event theme
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Discount percentage
2. Event name top strip
3. Product hero
4. Countdown timer
5. CTA
6. Ornaments (can be cropped freely)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): event name banner + countdown timer floating below
- Middle-upper (20-50%): product hero centered, enlarged, rim-lit in accent color
- Middle-lower (50-75%): discount percentage dominant center
- Lower (75-88%): CTA button full-width
- Bottom strip: end date microtext
- Ornaments scattered in margins

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"everyday"` |
| `EVENT_NAME` | sim | — | `"black-friday"` / `"dia-das-maes"` / `"natal"` |
| `EVENT_NAME_DISPLAY` | sim | — | `"BLACK FRIDAY 2026"` |
| `PRIMARY_COLOR` | sim | — | `"#000000"` (BF) / `"#F9A8D4"` (DDM) |
| `ACCENT_COLOR` | sim | — | `"#FFEE00"` (BF) / `"#D4AF37"` (DDM) |
| `CONTRAST_COLOR` | sim | — | `"#FFEE00"` / `"#FFFFFF"` |
| `CTA_COLOR` | sim | — | `"#FFFFFF"` / `"#000000"` |
| `EVENT_ORNAMENTS` | sim | — | `"yellow confetti"` / `"pink tulips"` / `"pine sprigs"` |
| `DISCOUNT_PERCENT` | sim | — | `"60"` |
| `HOURS` / `MINUTES` / `SECONDS` | sim | — | `"14"` / `"32"` / `"08"` |
| `END_DATE` | sim | — | `"24/11"` |
| `HEADLINE` | não | — | `"BLACK FRIDAY\nDOURAVITA"` |
| `TONE` | sim | `"energetic"` | `"energetic"` / `"urgent"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"APROVEITAR AGORA"` | `"COMPRAR NA BLACK FRIDAY"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (Black Friday pura):**
```
BLACK FRIDAY DOURAVITA — ATÉ 60% OFF 🖤

Começou. Vai até 23:59 da sexta.

🔥 Creatina 300g por R$ 59 (de R$ 149)
🔥 Multivitamínico 60 cáps com FRETE GRÁTIS
🔥 Kit Longevidade R$ 199 (de R$ 347)

Link na bio ou botão embaixo. Enquanto durar estoque.
```

**Primary Text — Variação B (ancoragem):**
```
R$ 149 por R$ 59 na Black Friday. Só até sexta 23:59.

Mesma creatina. Mesma pureza. 60% mais barato.

Se você adiou, esse é o momento.
```

**Primary Text — Variação C (urgência final):**
```
Última hora da Black Friday Douravita.

Restam 3 horas. Depois volta pro preço cheio.

Creatina 300g — R$ 59.
```

**Título do anúncio (headline):**
- A: `Black Friday Douravita — 60% OFF`
- B: `Creatina 300g por R$ 59 até sexta`
- C: `Última hora: Black Friday acaba em X horas`

## Variações A/B do Formato

1. **V1 — Hero Preto Monocromático:** para Black Friday, toda a composição em tons de preto/cinza com apenas o percentual em amarelo neon. Sensação "luxury discount" — useful para premium.
2. **V2 — Countdown Dominante:** inverta a hierarquia: timer gigante ocupando 40% da imagem + percentual menor. Pra últimas 24h do evento.
3. **V3 — Kit/Bundle em Destaque:** mostra 3-4 produtos enfileirados (kit) com preço bundle. Aumenta ticket médio significativamente em datas sazonais.

## Compliance (BR)

- **CDC Art. 37 + Lei 8.078:** desconto precisa ser real. "ATÉ 60%" só pode ser usado se pelo menos UM produto tem esse percentual real. Preços riscados precisam corresponder ao praticado nos 30 dias anteriores.
- **PROCON:** Black Friday é o evento mais fiscalizado — "maquiagem de preço" (subir em outubro pra baixar em novembro) rende autuação instantânea.
- **Meta Ads:** descontos acima de 70% entram em revisão; preferir "ATÉ X%" com produto âncora.
- **Produto saúde (Douravita):** manter claim no preço/desconto, jamais combinar com efeito terapêutico.

## Export Specs

- Formato: PNG (preferido) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F396-{produto-slug}-{evento}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Countdown timer dinâmico (JS/real-time feed via API se usar canvas dinâmico)
- Ícone de seta / ícone do botão CTA
- Logo da marca em miniatura
- Termos legais ("*oferta válida até HH:MM do dia X ou enquanto durar estoque")
- URL / short link
- Selos ANVISA / ABNT

## Erros Comuns

1. **Sem produto âncora com o desconto prometido:** se o ad diz "ATÉ 70% OFF" e no site o maior desconto real é 40%, é propaganda enganosa + rejeição no Meta.
2. **Tema sazonal errado para o produto:** vender creatina com rosa pastel em Dia das Mães pode funcionar, mas precisa de copy específica ("pra mãe que treina") — sem isso, quebra coerência.
3. **Usar paleta Black Friday fora do período:** exibir ad em janeiro com "BLACK FRIDAY" no headline gera desconfiança. Sempre datar claramente.
