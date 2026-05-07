---
id: F325
template_version: 2.0
name: Same Day / Express Service
category: Local Services
subcategory: Speed & Urgency
industry: multi
ad_type: static
angles: [velocidade, urgencia, disponibilidade, conveniencia]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, local-lead-gen, retargeting-local, impulse]
avoid_for: [produto-artesanal-lento, cold-audience-sem-intencao]
event_tags: [last-minute, weekend-push, same-day]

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
    - { id: taboola_feed_thumbnail, reason: "Native — cronômetro e urgência violam tom editorial" }
    - { id: taboola_feed_square,    reason: "Native — CTA agressivo reprovado" }
    - { id: taboola_midarticle,     reason: "Native — call-out de velocidade destoa de conteúdo" }
    - { id: yt_masthead,            reason: "16:9 dilui foco do cronômetro central" }
    - { id: gdn_leaderboard,        reason: "728x90 não acomoda cronômetro + serviço" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para motion visual de velocidade" }
    - { id: gdn_large_mobile,       reason: "320x100 — mesma limitação" }
    - { id: fb_right_column,        reason: "Low-res desktop — cronômetro fica ilegível" }
---

# Same Day / Express Service

Anúncio estático que promete entrega ou execução no mesmo dia — a promessa de velocidade é o produto. Usar para serviços locais (entrega, reparo, salão, clínica, consultoria) e e-commerce com fulfillment same-day. Mobiliza quem tem necessidade imediata.

## Psicologia

- **Urgência resolvida:** prospect com dor imediata ("geladeira quebrou", "cabelo ruim pra festa hoje") converte em quem promete resolver hoje — reduz latência de decisão de dias para minutos.
- **Conveniência > preço:** pesquisa de behavioral economics mostra que, em alta urgência, o preço é secundário à disponibilidade. Velocidade vira USP dominante.

## Visual DNA

**Paleta (uso exato):**
- Fundo: amarelo elétrico (#FFD60A) ou laranja táxi (#FF6B35) — alta visibilidade, urgência
- Texto principal: preto sólido (#000000) para contraste máximo
- Acento de velocidade: vermelho (#DC2626) para "AGORA" / "HOJE"
- CTA: preto #000 com texto branco, ou inverso (branco com texto preto)

**Tipografia:**
- Número de horas / "HOJE": Anton ou Impact condensado ultra-bold
- Headline: Montserrat Black caixa alta
- Body: Inter Bold
- CTA: Montserrat ExtraBold

**Iluminação:** produto/serviço com motion blur sutil na base (sugestão de movimento rápido) ou linhas de velocidade estilizadas atrás. Se envolve pessoa, rosto nítido + background em motion streak.

**Shadow:** drop shadow com ângulo deslocado (ex: 60° ao invés de 45°) e blur direcional horizontal — reforça vetor de velocidade.

**Fundo:** pode ter elementos gráficos de velocidade — ícone de raio, cronômetro estilizado, streak lines em 10% opacidade.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal):**
1. Top-left: chip "HOJE" ou "2H" ultra-destacado com ícone de raio/relógio
2. Headline dominante top-center (3 linhas max): "INSTALAÇÃO HOJE", "CORTE EM 2 HORAS"
3. Centro: produto/serviço hero com motion streak à esquerda
4. Centro-direita: bloco "ATÉ AS 18H" ou "ATENDIMENTO AGORA"
5. Bottom: CTA em preto sólido + área/bairros atendidos em microcopy

**9:16 (vertical):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-25%): Chip "HOJE" + Headline
- 25-50%: Produto/serviço hero com streaks de velocidade
- 50-70%: Bloco temporal ("ATÉ 18H") + bullets de condição (2 linhas)
- 70-85%: CTA full-width
- 85-95%: Microcopy de cobertura geográfica

**16:9:** NÃO SUPORTADO. A verticalidade do "cronômetro + produto" não se mantém em wide. Usar banner horizontal dedicado (F325H) ou migrar para F334.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-energy Same Day Express Service ad in {ASPECT_RATIO} aspect ratio for {SERVICE_NAME}.

COMPOSITION (horizontal speed-themed layout):
- Background: electric yellow #FFD60A solid with subtle horizontal speed streaks at 10% opacity pointing left-to-right
- Top-left chip: bold rounded rectangle black #000000 with lightning bolt icon and text "{TIME_CHIP}" in white ultra-bold
- Headline "{HEADLINE}" top-center below chip, black Montserrat Black uppercase, 2-3 lines max, massive scale (occupies 30% height)
- Center: photorealistic hero of {SERVICE_HERO_VISUAL} with subtle directional motion blur on left side suggesting forward movement, clean rendering, drop shadow at 60 degrees 15px horizontal blur 30% opacity
- Center-right floating tag: "{TIME_BLOCK_TAG}" in red #DC2626 pill with white bold text
- Bottom area: rectangular CTA button in black #000000 with white bold text "{CTA_TEXT}"
- Below CTA: microcopy "{COVERAGE_AREA}" in 10pt black 80%

STYLE:
- Urgent energetic commercial design, velocity is the product
- Solid flat text colors, only hero has photographic lighting + motion blur hint
- Correct spelling mandatory, time-related numbers ultra-crisp and large
- Scroll-stopping via chromatic yellow + scale of time callout
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Time chip with lightning
2. Headline
3. Time block tag (e.g., "ATÉ 18H")
4. Service hero
5. CTA
6. Coverage microcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Time chip + Headline stacked center-aligned
- Middle-upper (25-50%): Service hero centered with horizontal motion streaks
- Middle-lower (50-70%): Time block tag + 2 condition bullets stacked
- Lower (70-85%): CTA button full-width
- Bottom (85-95%): Coverage microcopy

Everything else (palette, motion-blur style, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `SERVICE_NAME` | sim | — | `"Entrega Douravita Express"` |
| `SERVICE_HERO_VISUAL` | sim | — | `"courier scooter with supplement box, urban background blurred"` |
| `PRODUCT_CATEGORY` | sim | — | `"logistics-service"` (local-service / delivery / repair) |
| `PRODUCT_STYLE` | sim | `"urgent"` | `"urgent"` / `"pro-clean"` / `"playful-fast"` |
| `TIME_CHIP` | sim | — | `"HOJE"` / `"2H"` / `"ATÉ 18H"` |
| `HEADLINE` | sim | — | `"SUA CREATINA\nCHEGA HOJE"` |
| `TIME_BLOCK_TAG` | sim | — | `"PEDIDOS ATÉ 14H"` |
| `CTA_TEXT` | não | `"PEDIR AGORA"` | `"GARANTIR ENTREGA HOJE"` |
| `COVERAGE_AREA` | sim | — | `"Disponível em São Paulo capital"` |
| `TONE` | sim | `"urgent"` | `"urgent"` / `"pro-reliable"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#FF6B35"` (laranja táxi) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (dor imediata):**
```
Acabou a creatina e tem treino hoje?

Pedidos até 14h chegam no mesmo dia — São Paulo capital e ABC.

Nada de esperar 3-5 dias úteis. Passa o endereço, o motoboy sai agora.
```

**Primary Text — Variação B (serviço virou produto):**
```
A gente entrega no mesmo dia em São Paulo. Sem taxa mágica, sem letrinha.

Pedido antes das 14h = na sua porta até às 19h. Garantido.

Creatina, multivitamínico, colágeno. Tudo.
```

**Primary Text — Variação C (direta):**
```
HOJE. Na sua porta. Antes das 19h.

Pedidos até 14h para toda São Paulo capital.
Clica e finaliza.
```

**Título do anúncio (headline):**
- A: `Entrega hoje em SP`
- B: `Pedidos até 14h chegam hoje`
- C: `Creatina na porta hoje`

## Variações A/B do Formato

1. **V1 — Countdown Live:** substitui "HOJE" por contador dinâmico ("FALTAM 2H43 PARA ENTREGA HOJE") via ad dinâmico. Maior conversão em horas próximas ao corte.
2. **V2 — Map Overlay:** background é mapa estilizado da região atendida com pin piscando. Ideal para segmentação geográfica precisa.
3. **V3 — Dark Urgent:** troca amarelo por fundo preto #000 com amarelo usado apenas no texto principal. Percebido como "express premium" — bom para ticket alto.

## Compliance (BR)

- **CDC Art. 30-35:** promessa de entrega same-day tem que ser cumprida — descumprimento gera reembolso obrigatório + eventual dano moral. Ajustar a oferta a janela real, não "marketing".
- **Meta Ads:** se ad promete "hoje", Meta pode exigir que a oferta seja entregue no período anunciado — evitar claims não verificáveis.
- **Geo-targeting:** restringir entrega ao público geográfico onde a operação cumpre — senão vira reclamação pública no review.

## Export Specs

- Formato: PNG (texto grande) ou JPG 92%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F325-{servico-slug}-{regiao}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Ícone de raio/relógio vetorizado
- Seta/ícone no CTA
- Logo Douravita
- QR code ou URL para pedido
- Contador dinâmico (se ad dinâmico)
- Disclaimer legal de prazo e cobertura

## Erros Comuns

1. **Prometer "HOJE" sem corte de horário visível:** cliente pede às 23h esperando entrega na virada. Sempre mostrar hora limite ("PEDIDOS ATÉ 14H").
2. **Cobertura ambígua:** "entregamos em SP" mas só atende capital gera reclamação. Deixar bairros/região explícito na microcopy.
3. **Visual sem urgência percebida:** fundo branco calmo + "mesmo dia" perde o trigger. O formato exige paleta de alta voltagem (amarelo/laranja) — manter.
