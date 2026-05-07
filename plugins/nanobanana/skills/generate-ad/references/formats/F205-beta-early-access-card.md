---
id: F205
template_version: 2.0
name: Beta / Early Access Card
category: SaaS & Apps
subcategory: Launch & Acquisition
industry: tech
ad_type: static
angles: [exclusividade, fomo, curiosidade, insider, pioneirismo]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [waitlist-signup, product-launch, community-building, early-adopter-acquisition]
avoid_for: [produto-maduro-estavel, bofu-conversao-imediata, premium-luxo]
event_tags: [product-launch, beta-open, waitlist-drop, private-alpha]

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
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
    - { id: gdn_medium_rectangle, name: "GDN Medium Rectangle",  aspect: "300x250", pixels: "300x250" }
    - { id: gdn_large_rectangle,  name: "GDN Large Rectangle",    aspect: "336x280", pixels: "336x280" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — selo 'BETA' com urgência viola tom editorial" }
    - { id: taboola_midarticle,  reason: "Native — idem" }
    - { id: fb_marketplace,      reason: "Marketplace é BOFU de produto disponível — BETA confunde" }
    - { id: gdn_leaderboard,     reason: "728x90 — selo + counter + CTA não cabem" }
    - { id: gdn_mobile_banner,   reason: "320x50 — formato estreito demais" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem" }
    - { id: fb_right_column,     reason: "Low-res — selo BETA perde destaque" }
---

# Beta / Early Access Card

Anúncio estático para construir waitlist ou acesso antecipado — selo "BETA" / "EARLY ACCESS", contador de vagas limitadas, CTA de inscrição. Usar no pré-lançamento de produto, ao abrir um novo feature em escala progressiva, ou para construir comunidade fundadora de early adopters com storytelling de exclusividade.

## Psicologia

- **Escassez + exclusividade:** estar "entre os primeiros" satisfaz desejo de pertencimento a grupo privilegiado; vagas limitadas ativam loss aversion (perder lugar = dor).
- **Curiosidade pelo novo:** formato BETA sinaliza "produto em construção, você pode moldar" — ativa curiosidade e reciprocidade ("vou dar feedback útil porque me escolheram").

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto puro (#000000) ou roxo escuro (#1E1B4B) — estética de produto premium, futurista
- Selo "BETA": cor vibrante contrastante — amarelo #FBBF24, ciano #06B6D4, ou rosa neon #EC4899
- Texto principal: branco #FFFFFF
- Texto secundário: cinza claro #94A3B8
- CTA: branco sólido com texto preto, ou cor vibrante (amarelo/ciano) com texto preto
- Acento neon: cor gradient do selo aparece em underlines, borders sutis

**Tipografia:**
- Selo "BETA / EARLY ACCESS": Inter Black / Monospace 24-32pt, letter-spacing bem expandido, frequentemente em caixa alta
- Headline: Inter Bold / Space Grotesk Bold 42-56pt
- Counter ("387 vagas restantes"): Inter SemiBold 22-28pt
- CTA: Inter Bold 22-26pt

**Iluminação:** fundo escuro + glow colorido sutil do selo BETA (outer glow 16px, mesma cor do selo, 40% opacidade). Dá sensação de "produto novo que brilha".

**Shadow:** elementos principais têm glow em vez de sombra tradicional. Selo BETA tem glow ao redor; cards têm borda sutil em vez de shadow.

**Fundo:** sólido + padrão de pontos/grade fino 0.08 opacidade + leve noise digital 3-5%. Estética "terminal / dev tools".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 8-15%: Selo "BETA" ou "EARLY ACCESS" — retangular com border neon, tipografia monospace
2. 15-35%: Headline ("Você está entre os primeiros")
3. 35-55%: Visual hero — mockup de produto, ilustração abstrata, ou arte 3D minimalista com glow
4. 55-68%: Counter de urgência ("387 de 500 vagas preenchidas") com barra de progresso
5. 68-78%: 2-3 benefícios exclusivos de early access ("Acesso vitalício com desconto", "Canal privado com fundadores")
6. 78-90%: CTA full-width ("ENTRAR NA LISTA")
7. 90-100%: Micro-copy ("Sem cartão. Cancele quando quiser.")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-18%: Selo BETA dominante
- 18-35%: Headline
- 35-60%: Visual hero enlarged
- 60-72%: Counter + progress bar
- 72-85%: Benefícios empilhados
- 85-92%: CTA full-width

**16:9 (wide — yt_masthead, gdn):**
- Split: esquerda 45% = selo BETA + headline + counter + CTA empilhados verticalmente; direita 55% = visual hero + 2 benefícios
- Suportado porque a hierarquia visual se adapta bem ao wide com mockup de produto lateral

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a premium, tech-forward Beta / Early Access ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: pure black #000000 or deep indigo #1E1B4B with subtle 4% digital noise and fine 0.08 opacity dot-grid pattern
- Top 8-15%: rectangular BETA badge — monospace label "{BETA_LABEL}" (BETA / EARLY ACCESS / PRIVATE ALPHA) in {ACCENT_COLOR} with 2px matching border, outer glow 16px at 40% opacity, letterspacing expanded 0.2em, centered or top-left
- 15-35%: Headline "{HEADLINE}" in white Inter Bold or Space Grotesk Bold 52pt, max 2 lines, high contrast
- Middle 35-55%: visual hero — {HERO_VISUAL_DESCRIPTION} (abstract 3D render, product mockup, or geometric art) centered, with subtle glow matching the accent color
- 55-68%: urgency counter "{COUNTER_TEXT}" in Inter SemiBold 24pt white, with thin horizontal progress bar beneath filled {PROGRESS_PERCENT} in {ACCENT_COLOR}
- 68-78%: 2 to 3 benefit bullets with small checkmarks in accent color, each bullet "{BENEFIT_N}" in white Inter Medium 20pt
- Bottom 78-90%: full-width CTA button "{CTA_TEXT}" — solid white pill with black bold text, or accent-color pill with black text per PRODUCT_STYLE
- Very bottom 90-100%: fine-print "{FINE_PRINT}" in 14pt gray

STYLE:
- Premium startup-launch aesthetic — think Linear, Arc, Raycast beta announcements
- Dark-first palette with one vibrant accent color (yellow, cyan, or magenta)
- Monospace or geometric sans-serif for tech credibility
- Glow effects subtle, never gaudy
- All typography solid flat colors, correct spelling mandatory
- Mobile-first legibility despite dark theme
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. BETA badge
2. Headline
3. CTA button
4. Counter + progress
5. Visual hero
6. Benefit bullets

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 10-18%: BETA badge dominant top
- 18-35%: Headline centered
- 35-60%: Hero visual enlarged
- 60-72%: Counter + full-width progress bar
- 72-85%: Benefits stacked (max 3)
- 85-92%: Full-width CTA button

Everything else (palette, glow, typography) identical to base.
```

### Override 16:9 (YouTube Masthead / GDN)

```
Replace COMPOSITION with horizontal split:
- Left 45%: BETA badge top-left, Headline, Counter + progress, CTA stacked vertically
- Right 55%: Hero visual centered, 2 benefits listed beneath
- Vertical divider subtle, in accent color at 20% opacity

Palette, glow, typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Cursor IDE"` |
| `PRODUCT_CATEGORY` | sim | — | `"saas-beta"` (saas/app/hardware/course) |
| `PRODUCT_STYLE` | sim | `"techy-dark"` | `"techy-dark"` / `"minimal-bright"` / `"premium-beta"` |
| `BETA_LABEL` | sim | `"BETA"` | `"BETA"` / `"EARLY ACCESS"` / `"PRIVATE ALPHA"` / `"LISTA DE ESPERA"` |
| `ACCENT_COLOR` | sim | `"#FBBF24"` | `"#FBBF24"` amarelo / `"#06B6D4"` ciano / `"#EC4899"` rosa |
| `HEADLINE` | sim | — | `"VOCÊ ESTÁ ENTRE\nOS PRIMEIROS"` |
| `HERO_VISUAL_DESCRIPTION` | sim | — | `"abstract 3D geometric shape with soft glow, minimal, rendered in keyshot style"` |
| `COUNTER_TEXT` | sim | — | `"387 de 500 vagas preenchidas"` |
| `PROGRESS_PERCENT` | sim | — | `"77%"` |
| `BENEFIT_1` | sim | — | `"Desconto vitalício de 50%"` |
| `BENEFIT_2` | sim | — | `"Canal privado com fundadores"` |
| `BENEFIT_3` | não | — | `"Prioridade em novos features"` |
| `CTA_TEXT` | sim | `"ENTRAR NA LISTA"` | `"GARANTIR VAGA"` / `"SOLICITAR ACESSO"` |
| `FINE_PRINT` | não | — | `"Sem cartão. Sem compromisso."` |
| `TONE` | sim | `"exclusive"` | `"exclusive"` / `"curiosity-driven"` / `"insider"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (exclusividade):**
```
Estamos abrindo 500 vagas para os fundadores do App Douravita.

Quem entra agora recebe:
✅ Acesso vitalício por R$ 9,90/mês (preço normal será R$ 29,90)
✅ Grupo privado direto com nosso time
✅ Poder de influenciar o que construímos

312 vagas já preenchidas. Últimas 188.

Entre na lista — sem cartão, sem compromisso.
```

**Primary Text — Variação B (curiosity-driven):**
```
A gente construiu um app novo pra quem toma suplemento todo dia. E a gente não quer abrir pra todo mundo ainda.

500 pessoas. Fundadores. Feedback direto. Preço especial pra vida toda.

Resto do mercado só vê em maio.

Clique se quer entrar.
```

**Primary Text — Variação C (direta / scarcity):**
```
188 vagas sobrando. Depois acaba.

Acesso antecipado ao App Douravita por R$ 9,90/mês — para sempre.
```

**Título do anúncio (headline):**
- A: `500 vagas. 188 restantes.`
- B: `Seja um fundador do App Douravita`
- C: `Acesso antecipado — R$ 9,90/mês vitalício`

## Variações A/B do Formato

1. **V1 — Código de Convite:** substitui counter por campo de "código de convite" com 6 caracteres (ex: "DV2026") visível. Sensação de exclusividade ainda maior — só entra quem tem código.
2. **V2 — Contador Decrescente ao Vivo:** em vez de counter estático, usa tipografia de "countdown timer" (DD:HH:MM:SS até fechamento). Funciona melhor para campanhas com prazo final, não cap de vagas.
3. **V3 — Founders Wall:** substitui hero por grid de avatares (bona fide ou placeholder) dos primeiros inscritos. Prova social concreta. Melhor conversão em warm audience.

## Compliance (BR)

- **CDC + Art. 37:** se a promessa é "acesso em maio/2026", o produto precisa realmente estar disponível nesta data — atraso além de 30 dias gera direito a reembolso/cancelamento sem custo. Contar vagas falsamente (contador fake) é propaganda enganosa.
- **Meta Ads:** ads de "waitlist" devem linkar para landing com form real, não direto para página de vendas. Meta reprova se a promessa "só 500 vagas" não for cumprida (checagem via relatório de impressões).
- **Produto saúde (Douravita):** BETA/early access não pode implicar que o produto não foi aprovado — suplementos precisam de registro ANVISA mesmo na fase beta. "Beta" deve se referir ao app/plataforma, não ao produto físico.

## Export Specs

- Formato: PNG (preferido pela nitidez do texto monospace) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F205-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Counter dinâmico (se quiser atualizar o número em tempo real, usar overlay via API)
- Seta/ícone do CTA
- Logo da marca em miniatura
- QR code
- URL / short link da landing de waitlist
- Fine print de termos

## Erros Comuns

1. **Escassez falsa:** contador que não diminui ou reinicia é detectado pelo usuário e destrói confiança. Se usar contador, que seja real.
2. **BETA sem benefício claro:** "Entre na lista" sem dizer o que ganha é conversão <1%. Sempre expor 2-3 vantagens concretas de ser early.
3. **Headline genérico:** "Em breve" ou "Novo produto" não para scroll. Precisa de promessa + exclusividade ("Seja um dos 500 primeiros").
