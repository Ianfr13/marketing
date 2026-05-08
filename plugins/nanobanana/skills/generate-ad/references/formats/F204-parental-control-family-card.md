---
id: F204
template_version: 2.0
name: Parental Control / Family Card
category: SaaS & Apps
subcategory: Family & Safety
industry: tech
ad_type: static
angles:
- confianca-familia
- seguranca-infantil
- autoridade-parental
- objection-handling
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- family-subscription
- parental-lead-gen
- safety-positioning
avoid_for:
- cold-audience-entretenimento
- b2b-enterprise
- produto-single-user
event_tags:
- volta-as-aulas
- dia-das-criancas
- internet-safety-month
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
  - id: gdn_medium_rectangle
    name: GDN Medium Rectangle
    aspect: 300x250
    pixels: 300x250
  - id: gdn_large_rectangle
    name: GDN Large Rectangle
    aspect: 336x280
    pixels: 336x280
  unsupported:
  - id: yt_masthead
    reason: 16:9 não acomoda hierarquia vertical de 'pai + filho + escudo'
  - id: taboola_feed_thumbnail
    reason: Native — tema parental control pode acionar filtro editorial
  - id: taboola_midarticle
    reason: Native — idem
  - id: gdn_leaderboard
    reason: 728x90 — rostos de família ilegíveis em altura baixa
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para escudo + copy
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — expressões do rosto da criança ficam granuladas
template_color_defaults:
  BG_PRIMARY: '#DBEAFE'
  BG_SECONDARY: '#BFDBFE'
  TEXT_PRIMARY: '#1A1A2E'
  ACCENT: '#2563EB'
  TEXT_PRIMARY_2: '#2563EB'
  TEXT_PRIMARY_3: '#F59E0B'
  CTA_TEXT: '#FFFFFF'
---

# Parental Control / Family Card

Anúncio estático que comunica funcionalidades de controle parental e segurança familiar — tempo de tela, sites bloqueados, localização, alertas. Visual combina imagem ou ilustração família + escudo + painel de controles. Usar para vender assinaturas family plan, apps kids-safe, ou produtos que pais compram "para proteger a criança".

## Psicologia

- **Proteção + autoridade parental:** tocar o medo do pai/mãe (ciberbullying, conteúdo impróprio, exposição excessiva) + oferecer controle direto = compra por amor/medo combinados.
- **Controle sem conflito:** pais sabem que "tirar o celular" gera briga — o formato oferece controle suave ("limites automáticos"), removendo o ônus emocional da decisão.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente azul suave (#DBEAFE → #BFDBFE) ou off-white (#F8FAFC) — tons tranquilizadores, não agressivos
- Escudo/cadeado: azul vibrante #2563EB ou verde #10B981 — sempre proteção, nunca vermelho/alarme
- Texto principal: azul-escuro #1A1A2E
- Texto secundário: cinza médio #64748B
- CTA: azul #2563EB com texto branco, ou amarelo-ouro #F59E0B para call-to-action
- Acento de família: rosa suave (#FBCFE8) ou laranja suave (#FED7AA) em detalhes ilustrativos

**Tipografia:**
- Headline: Inter Bold / Nunito Bold 40-52pt — fonte arredondada gera calor
- Features/items: Inter SemiBold 22-26pt
- Body: Inter Regular 18-20pt
- CTA: Inter Bold 22-26pt

**Iluminação:** iluminação natural suave, key light frontal 0°, sensação de "manhã de domingo em família". Nenhuma sombra dura — tudo diffused.

**Shadow:** drop shadow muito suave no escudo central (ângulo 45°, blur 24px, preto 15% opacidade). Cards de feature com sombra vertical leve.

**Fundo:** cor sólida ou gradiente + ilustrações sutis (balão, estrela, coração) em baixa opacidade (0.1) dispersas no fundo.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 10-18%: Headline ("Proteja a rotina digital dos seus filhos")
2. 18-55%: Cena hero — ilustração/foto de pai/mãe com criança usando tablet, escudo azul translúcido sobreposto, família sorrindo (não ansiosa)
3. 55-78%: 3-4 cards brancos com icons + labels: "Tempo de Tela", "Sites Bloqueados", "Localização em Tempo Real", "Alertas de App"
4. 78-88%: CTA full-width
5. 88-100%: Micro-copy de prova ("Mais de 500 mil famílias usam")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12-20%: Headline
- 20-55%: Cena família + escudo (mais dominante que em 4:5)
- 55-82%: Stack vertical dos 3-4 feature cards
- 82-92%: CTA full-width

**16:9:** NÃO SUPORTADO. O formato depende da hierarquia vertical "imagem família → escudo → features → CTA". Em wide, os elementos se espalham e perdem a leitura emocional. Usar F211 (Feature Grid Card) horizontalmente adaptado.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a warm, trustworthy Parental Control / Family Safety ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: soft light-blue gradient from {BG_PRIMARY} to {BG_SECONDARY}, with faint decorative illustrations (tiny star, balloon, heart icons) dispersed at 10% opacity
- Top 10-18%: Headline "{HEADLINE}" in {TEXT_PRIMARY}, Inter Bold or Nunito Bold rounded, max 2 lines, centered or left-aligned
- Main scene 18-55%: warm illustrated or photographic scene of {FAMILY_SCENE_DESCRIPTION}, parent and child together, natural soft lighting front-on, diffused shadows, smiling faces (calm not anxious), translucent blue protective shield shape {ACCENT} at 40% opacity overlaying the scene gently
- Feature cards section 55-78%: 3 or 4 white rounded cards (20px radius) in a row or 2x2 grid, each with:
  - Small colored icon (top — blue, green, orange, or pink)
  - Feature label "{FEATURE_N}" in Inter SemiBold 22pt dark navy
  - One-line sub-description "{FEATURE_N_DESC}" in medium gray 16pt
  - Soft drop shadow at 45 degrees, 16px blur, 12% opacity
- CTA 78-88%: full-width button "{CTA_TEXT}" — {TEXT_PRIMARY_2} or {TEXT_PRIMARY_3} pill with white bold text
- Bottom 88-100%: tiny social proof "{SOCIAL_PROOF}" in 14pt medium gray

STYLE:
- Warm family-brand aesthetic, calming not alarming — think Qustodio, Bark, Apple Screen Time
- Rounded typography and card corners for softness
- Shield iconography is protective (blue/green) never threatening (no red, no sirens)
- All typography solid flat colors, correct spelling mandatory
- Mobile-first legibility
- Illustrations of family feel inclusive (diverse skin tones, varied family structures ok)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Family scene with shield overlay
2. Headline
3. Feature cards
4. CTA button
5. Social proof

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 12-20%: Headline centered
- 20-55%: Family scene enlarged, shield overlay dominant
- 55-82%: Feature cards stacked vertically (3 cards max for 9:16), each full-width
- 82-92%: Full-width CTA button

Everything else (palette, rounded typography, soft lighting) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Qustodio Family"` |
| `PRODUCT_CATEGORY` | sim | — | `"family-app"` (family-app/isp/mobile-operator/subscription) |
| `PRODUCT_STYLE` | sim | `"friendly"` | `"friendly"` / `"enterprise-family"` / `"playful-kids"` |
| `HEADLINE` | sim | — | `"PROTEJA A ROTINA\nDIGITAL DOS SEUS FILHOS"` |
| `FAMILY_SCENE_DESCRIPTION` | sim | — | `"mother and 9-year-old child on couch, child holding tablet, mom smiling and engaged, warm living room light"` |
| `FEATURE_1` | sim | — | `"Tempo de tela"` |
| `FEATURE_1_DESC` | sim | — | `"Limites por app e horário"` |
| `FEATURE_2` | sim | — | `"Sites bloqueados"` |
| `FEATURE_2_DESC` | sim | — | `"Filtro por idade automático"` |
| `FEATURE_3` | sim | — | `"Localização"` |
| `FEATURE_3_DESC` | sim | — | `"Em tempo real + histórico"` |
| `FEATURE_4` | não | — | `"Alertas"` |
| `FEATURE_4_DESC` | não | — | `"Apps novos, palavras-chave"` |
| `CTA_TEXT` | sim | `"PROTEGER MINHA FAMÍLIA"` | `"TESTAR 7 DIAS GRÁTIS"` |
| `SOCIAL_PROOF` | não | — | `"+500 mil famílias confiam"` |
| `TONE` | sim | `"reassuring"` | `"reassuring"` / `"protective"` / `"friendly-authoritative"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (cuidado coletivo):**
```
Sua mãe toma 3 suplementos. Seu pai toma 5. Você ajuda a lembrar de todos?

O plano Família do Douravita foi feito pra isso:
✅ 1 conta, até 5 perfis
✅ Cada pessoa com seus horários e lembretes
✅ Histórico exportável pro médico
✅ Alertas se algum suplemento conflita com outro

R$ 19,90/mês pra família inteira.
```

**Primary Text — Variação B (alívio para filhos adultos):**
```
Você mora longe dos seus pais mas se preocupa se eles estão tomando o que precisa?

Com o plano Família Douravita, você acompanha a suplementação deles no seu próprio celular — sem invadir privacidade, só garantindo que ninguém está esquecendo.

Configure em 5 minutos.
```

**Primary Text — Variação C (direta):**
```
1 assinatura. Toda a família organizada. Saúde em dia, sem briga sobre "quem tomou o quê".
```

**Título do anúncio (headline):**
- A: `Plano Família — até 5 perfis`
- B: `Cuide da saúde de quem você ama`
- C: `Suplementação sem bagunça`

## Variações A/B do Formato

1. **V1 — Dashboard Mockup:** substitui a cena família por mockup do app mostrando 3 perfis familiares lado a lado com dados de cada um. Mais concreto, ideal para retargeting.
2. **V2 — Ilustração Vetor:** substitui foto por ilustração vetorial flat de família em estilo Notion/Slack (figuras estilizadas, não fotorrealistas). Mais universal, evita problemas de representação étnica específica.
3. **V3 — Depoimento Embedded:** substitui 1 dos feature cards por aspas de depoimento de mãe/pai real ("Finalmente a gente não esquece mais"). Mais social-proof-driven.

## Compliance (BR)

- **ECA (Estatuto da Criança e Adolescente):** não sugerir monitoramento excessivo ou invasivo. Preferir linguagem de "cuidar", "proteger", "organizar" — não "vigiar", "espionar", "rastrear".
- **LGPD:** dados de crianças exigem consentimento dos pais (Art. 14). Landing page precisa explicitar consentimento parental no fluxo de cadastro.
- **Meta Ads:** ads direcionados a público abaixo de 18 precisam de targeting limitado. Para produto familiar, target deve ser pais (25-65).
- **Produto saúde (Douravita):** se o plano família inclui menores, suplementação infantil tem ANVISA própria — só exibir esse caso se o produto tiver registro específico para crianças.

## Export Specs

- Formato: PNG (preferido) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F204-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- App Store / Google Play badges
- Logo Douravita em miniatura
- QR code para download
- URL / short link
- Fine-print sobre consentimento parental

## Erros Comuns

1. **Estética de vigilância:** paleta vermelha + olhos + escudo dark = ativa medo em vez de confiança. Sempre azul/verde, família sorrindo, tom caloroso.
2. **Criança com expressão ansiosa:** modelo IA às vezes gera criança olhando preocupada para o celular. Prompt deve especificar "child smiling, engaged, not anxious".
3. **Over-promise de controle:** "Controle 100% o que seu filho vê" é inviável tecnicamente e gera decepção. Usar "filtros automáticos por idade", "limites que você configura".
