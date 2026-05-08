---
id: F465
template_version: 2.0
name: Loyalty Points / Rewards Reminder
category: E-Commerce & DTC
subcategory: Retargeting & Remarketing
industry: multi
ad_type: static
angles:
- urgencia-expiracao
- recompensa-acumulada
- gamificacao
- fidelidade
funnel_stages:
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- resgate-pontos
- reativacao-fidelidade
- conversao-retargeting
- redução-passivo
avoid_for:
- cold-audience
- aquisicao
- b2b-enterprise
event_tags:
- pontos-expirando
- aniversario-programa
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
    supported: false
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
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — contador de pontos é lido como loyalty retail, não editorial
  - id: taboola_midarticle
    reason: Native — parece push de app
  - id: yt_masthead
    reason: 16:9 — contador + produto não ganham hierarquia em wide
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para número + produto
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — número de pontos fica ilegível
template_color_defaults:
  BG_PRIMARY: '#1E1B4B'
  BG_SECONDARY: '#3B82F6'
  ACCENT: '#FFFFFF'
  ACCENT_2: '#22D3EE'
  ACCENT_3: '#FACC15'
  ACCENT_4: '#EF4444'
  CTA_BG: '#FACC15'
  CTA_TEXT: '#FFFFFF'
---

# Loyalty Points / Rewards Reminder

Anúncio estático que mostra o saldo de pontos acumulado do cliente + alerta de expiração + produto-exemplo que pode ser resgatado. Tipografia de contador digital gigante, tom neon/gamificado. Usar em audiência de membros ativos 60+ dias sem uso do programa.

## Psicologia

- **Endowment effect:** uma vez que o cliente "tem" pontos, perdê-los dói mais do que ganhar o equivalente — a expiração ativa loss aversion clássica.
- **Gamificação:** ver o número exato do saldo (não "você tem pontos" genérico) cria sensação de conta bancária paralela; o resgate vira jogo.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente roxo-azul profundo (#1E1B4B → #3B82F6) ou preto neon
- Contador de pontos: ciano elétrico (#22D3EE) ou amarelo neon (#FACC15)
- Texto principal: branco puro (#FFFFFF)
- Alerta de expiração: vermelho neon (#EF4444) com glow sutil
- CTA: amarelo neon (#FACC15) com texto preto sólido

**Tipografia:**
- Número de pontos: monospace digital (IBM Plex Mono Bold ou Space Mono Bold) 96pt — parece display de ATM
- Label "SEUS PONTOS": Inter Bold 20pt caixa alta tracking amplo
- Alerta de validade: Inter Bold 22pt
- CTA: Montserrat Black 24pt caixa alta

**Iluminação do produto:** rim light neon (ciano ou amarelo) bordeando o produto, pouca luz frontal. Produto aparece flutuando. Drop shadow colorida sob o produto: ângulo 90°, blur 50px, cor roxa 40%.

**Fundo:** gradiente com 6% grain + leve efeito de partículas de luz (glow bokeh 10% opacidade). Opcional: grid digital sutil no fundo.

**Saturação:** alta no contador (hero), média no produto, baixa no fundo escuro.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10-18%: label "SEUS PONTOS" + nome do programa
2. 18-48%: contador gigante ("2.480 pts") dominante
3. 48-60%: linha de expiração em vermelho com ícone de relógio ("Expiram em 14 dias")
4. 60-80%: produto-exemplo resgatável à direita (40% da largura) com tag "Vale X pts"
5. 80-92%: CTA amarelo neon
6. 92-100%: link fino para ver regras do programa

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: label
- 25-50%: contador gigante centralizado
- 50-60%: alerta de expiração
- 60-80%: produto-exemplo centralizado
- 80-90%: CTA full-width
- 90-100%: link fino

**16:9:** NÃO SUPORTADO. Contador + produto perdem impacto em wide. Usar F461 (win-back) que comporta cupom em horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a gamified loyalty points reminder ad in {ASPECT_RATIO} aspect ratio.

COMPOSITION (horizontal layout, neon digital dashboard aesthetic):
- Background: deep purple to blue gradient {BG_PRIMARY} to {BG_SECONDARY}, with 6% film grain, subtle glow bokeh particles at 10% opacity scattered, faint digital grid lines at 5% opacity
- Top 10-18%: small label "{POINTS_LABEL}" in Inter Bold uppercase tracked, {ACCENT}
- Middle-upper 18-48%: massive points counter "{POINTS_BALANCE}" in monospace bold digital style (IBM Plex Mono / Space Mono), neon {ACCENT_2} or neon {ACCENT_3}, occupying 30% of image height, slight glow effect around digits
- Middle 48-60%: expiration alert line "{EXPIRATION_ALERT}" in neon {ACCENT_4} Inter Bold, accompanied by small clock or hourglass icon, subtle red glow
- Middle-lower 60-80%: photorealistic hero of {PRODUCT_HERO_VISUAL} on the right side (40% width), rim lit with matching neon accent, floating with soft colored drop shadow beneath at 90 degrees 40% opacity 50px blur, small tag nearby reading "{REDEEM_TAG}"
- Lower 80-92%: rectangular CTA button in neon {CTA_BG} with solid black bold text "{CTA_TEXT}"
- Bottom 92-100%: thin white text link "{PROGRAM_LINK_TEXT}"

STYLE:
- Gamified app-dashboard aesthetic, Duolingo / iFood Gold / Nubank Ultravioleta vibe
- Counter digits are the absolute hero — readable from 10 feet
- Neon accents only on counter, CTA and alert — rest is dark and calm
- Product floats with colored rim light, not studio white
- Correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Points balance counter
2. Expiration alert
3. CTA
4. Product hero
5. Label
6. Program link

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): label centered
- Middle-upper (25-50%): counter massive centered
- Middle (50-60%): expiration alert centered
- Middle-lower (60-80%): product hero centered with rim neon light
- Lower (80-90%): CTA full-width neon yellow
- Bottom (90-100%): program link thin

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `POINTS_LABEL` | sim | `"SEUS PONTOS"` | `"SALDO CLUBE DOURAVITA"` |
| `POINTS_BALANCE` | sim | — | `"2.480"` / `"850"` |
| `EXPIRATION_ALERT` | sim | — | `"Expiram em 14 dias"` / `"Usar até 30/05"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black supplement jar"` |
| `REDEEM_TAG` | sim | — | `"Resgate por 2.500 pts"` |
| `CTA_TEXT` | sim | `"RESGATAR AGORA"` | `"USAR PONTOS"` |
| `PROGRAM_LINK_TEXT` | não | `"Ver regras do programa"` | `"Como funciona"` |
| `POINTS_ACCENT_COLOR` | sim | `"#22D3EE"` (ciano) | `"#FACC15"` (amarelo) |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"premium"` |
| `TONE` | sim | `"urgent"` | `"urgent"` / `"playful"` / `"neutral"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (expiração direta):**
```
Seus 2.480 pontos do Clube Douravita expiram em 14 dias. ⏱️

Dá pra trocar por:
🎯 1 pote de Creatina 300g (2.200 pts)
🎯 1 Multivitamínico 60 cápsulas (1.800 pts)
🎯 Frete grátis em qualquer pedido (500 pts)

Passa aqui e escolhe antes que suma.
```

**Primary Text — Variação B (gamificado):**
```
2.480 pts no seu saldo. 14 dias pra usar.

A gente avisa porque ninguém merece ver ponto virar pó. Login, escolha do prêmio, confirmação — menos de 2 minutos.
```

**Primary Text — Variação C (direta neon):**
```
2.480 pontos esperando. Contagem regressiva: 14 dias.
Troca agora, chora depois.
```

**Título do anúncio (headline):**
- A: `Você tem 2.480 pontos`
- B: `Pontos expiram em 14 dias`
- C: `Resgate seu prêmio`

## Variações A/B do Formato

1. **V1 — Progresso para Próximo Nível:** barra de progresso abaixo do contador mostrando "Faltam 520 pts para Nível Ouro". Engaja jogadores de longo prazo, reduz churn.
2. **V2 — Catálogo 3-em-1:** em vez de 1 produto, mostrar 3 possíveis resgates (produto grátis / frete / cupom) em grid. Aumenta chance de resgate em perfis distintos.
3. **V3 — Ticker Horizontal:** contador em formato "ticker" horizontal animado (no print parece estático mas tem motion blur nas bordas) — sensação de "o número está caindo". Urgência máxima.

## Compliance (BR)

- **CDC Art. 31 e Art. 39:** regras de expiração de pontos precisam estar documentadas e acessíveis; data/validade visível é obrigatório para evitar "prática abusiva".
- **Meta Ads:** termos como "expira", "última chance" são permitidos quando verdadeiros. Se o saldo mostrado é dinâmico via catálogo, confirmar pull correto do sistema para evitar discrepância.
- **Produto saúde (Douravita):** produto resgatável em foto não pode ter alegação clínica no rótulo visível ("trata X"). Manter rótulo neutro com nome do produto.

## Export Specs

- Formato: PNG (essencial — glow neon degrada em JPG) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F465-loyalty-{cliente-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone no CTA
- QR code para app
- Logo da marca em miniatura
- Termos legais ("*consulte regras completas")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Número genérico ("Você tem muitos pontos!"):** quebra toda a premissa de endowment. O número real precisa estar visível, mesmo que via dynamic creative.
2. **Sem data de expiração:** formato perde 70% da urgência. Sempre incluir validade específica ("até 30/05", "em 14 dias").
3. **Produto de resgate inacessível:** se o saldo mostrado não cobre nem o resgate exibido, frustra. Mostrar prêmio que cabe no saldo atual do cliente ou perto (até 15% acima).
