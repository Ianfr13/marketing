---
id: F201
template_version: 2.0
name: Onboarding Checklist Card
category: SaaS & Apps
subcategory: Activation & Onboarding
industry: tech
ad_type: static
authorize:
angles: [simplicidade, clareza, reducao-friccao, quick-win]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [signup-conversion, lead-gen, app-install, free-trial-activation]
avoid_for: [premium-luxo, b2b-enterprise-complex, bofu-hot]
event_tags: [product-launch, free-trial-push, seasonal-activation]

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
    - { id: gdn_medium_rectangle, name: "GDN Medium Rectangle",  aspect: "300x250", pixels: "300x250" }
    - { id: gdn_large_rectangle,  name: "GDN Large Rectangle",    aspect: "336x280", pixels: "336x280" }
  unsupported:
    - { id: yt_masthead,          reason: "16:9 wide não acomoda stack vertical de checklist" }
    - { id: taboola_feed_thumbnail, reason: "Native 1200x628 — formato quebra em wide" }
    - { id: taboola_midarticle,   reason: "Native — checklist parece tutorial, não conteúdo editorial" }
    - { id: gdn_leaderboard,      reason: "728x90 — itens do checklist ilegíveis" }
    - { id: gdn_mobile_banner,    reason: "320x50 — sem espaço para 3+ itens" }
    - { id: gdn_large_mobile,     reason: "320x100 — idem" }
    - { id: fb_right_column,      reason: "Low-res desktop — checkmarks perdem nitidez" }
---

# Onboarding Checklist Card

Anúncio estático que visualiza o processo de ativação do app ou serviço como um checklist de 3-5 passos com checkmarks grandes. Usar para reduzir fricção percebida ("parece complicado") em audiências frias/mornas, especialmente para produtos onde o "tempo até valor" é a principal objeção.

## Psicologia

- **Previsibilidade reduz ansiedade:** ver os passos explícitos transforma incerteza ("vou perder 1h configurando?") em contrato visual ("são só 3 passos").
- **Efeito Zeigarnik invertido:** checklist parcialmente marcado (2 de 4 check) gera impulso de completar — mesmo em anúncio, o cérebro quer "fechar a lista".

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white (#F8F9FA) ou azul muito claro (#EFF6FF) — sensação de "papel limpo"
- Itens do checklist: containers brancos (#FFFFFF) com leve sombra para flutuar
- Checkmark: verde vibrante #10B981 dentro de círculo preenchido
- Texto primário: azul-escuro #1A1A2E
- CTA: azul sólido #2563EB ou verde #10B981 com texto branco
- Detalhe de progresso: barra horizontal ou "3 de 3" numerado

**Tipografia:**
- Headline: Inter Bold / Montserrat Bold 42-52pt
- Item do checklist: Inter SemiBold 24-28pt
- Sub-descrição do item: Inter Regular 16-18pt
- CTA: Inter Bold 22-26pt

**Iluminação:** flat UI design, sombra suave sob cada card do item — ângulo 90° (vertical drop), blur 16px, preto 12% opacidade. Nenhuma iluminação fotográfica — estética de produto SaaS.

**Shadow:** cada linha do checklist tem drop shadow sutil; o CTA tem shadow mais pronunciada (blur 24px, 20% opacidade) para sugerir clicabilidade.

**Fundo:** sólido + padrão ultra-sutil de pontos ou grid 0.05 opacidade. Sem gradientes agressivos.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 12-20%: Headline ("Configure em 3 passos") + subheadline pequeno
2. 20-30%: Barra de progresso horizontal (opcional) ou "Passo 1 de 3"
3. 30-80%: Stack vertical de 3-4 cards brancos, cada um com:
   - Checkmark verde à esquerda (size ~60px)
   - Número do passo em círculo (opcional, alt para checkmark)
   - Título do passo (bold)
   - 1 linha de descrição
4. 80-92%: CTA full-width
5. 92-100%: Micro-copy de prova ("Mais de 10 mil pessoas já ativaram")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12-22%: Headline
- 22-85%: Stack vertical de 3 cards (mais altos, mais espaçados que em 4:5)
- 85-93%: CTA full-width

**16:9:** NÃO SUPORTADO. O formato depende de leitura vertical dos itens; em wide o checklist vira tabela e perde o ritmo de "passo a passo". Usar F211 (Feature Grid Card) ou F202 para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a clean Onboarding Checklist ad card in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: off-white #F8F9FA with very subtle dot pattern at 5% opacity
- Top 12-20%: Headline "{HEADLINE}" in dark navy #1A1A2E, Inter Bold, max 2 lines, left-aligned or centered per PRODUCT_STYLE
- Right below headline: small progress indicator text "{STEP_COUNT} passos simples" in medium gray
- Main area 30-80%: vertical stack of {STEP_COUNT} white rounded cards (24px border radius), each card:
  - Left side: large circular emerald #10B981 filled checkmark, 60px diameter, white check icon inside
  - Right side: bold step title "{STEP_N_TITLE}" in dark navy, 26pt Inter SemiBold
  - Below title: one-line description "{STEP_N_DESC}" in medium gray 18pt
  - Soft drop shadow beneath each card: 90-degree vertical, 16px blur, 12% black opacity
  - Consistent spacing 24px between cards
- Bottom 80-92%: CTA button "{CTA_TEXT}" — solid blue #2563EB or emerald #10B981 with white bold text, pill shape, full width, drop shadow 24px blur 20% opacity
- Very bottom fine-print: social proof micro-copy "{SOCIAL_PROOF}" in 14pt medium gray

STYLE:
- Modern SaaS onboarding UI aesthetic — think Linear, Notion, Superhuman
- Flat UI design, no photographic elements, no 3D illustrations
- All typography solid flat colors, correct spelling mandatory
- Generous white space, calm and approachable
- High contrast for mobile legibility
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Checklist cards (keep all items visible)
3. CTA button
4. Progress indicator
5. Social proof line

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical-optimized stack:
- Safe zones: avoid top 250px and bottom 250px
- 12-22%: Headline centered
- 22-85%: {STEP_COUNT} cards (same styling), now with more vertical spacing 32px between them
- 85-93%: Full-width CTA button

Cards can be slightly taller and bolder since screen real estate is vertical.
Everything else (palette, typography, shadow) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"App Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-app"` (health-app/saas/fintech/ecommerce) |
| `PRODUCT_STYLE` | sim | `"minimalist"` | `"minimalist"` / `"friendly"` / `"enterprise"` |
| `HEADLINE` | sim | — | `"COMECE EM 3 PASSOS"` |
| `STEP_COUNT` | sim | `"3"` | `"3"` / `"4"` (máximo 5, ideal 3) |
| `STEP_1_TITLE` | sim | — | `"Baixe o app grátis"` |
| `STEP_1_DESC` | sim | — | `"Disponível para iOS e Android"` |
| `STEP_2_TITLE` | sim | — | `"Responda 5 perguntas"` |
| `STEP_2_DESC` | sim | — | `"Leva 2 minutos"` |
| `STEP_3_TITLE` | sim | — | `"Receba seu plano personalizado"` |
| `STEP_3_DESC` | sim | — | `"Pronto para usar"` |
| `CTA_TEXT` | sim | `"COMEÇAR AGORA"` | `"BAIXAR GRÁTIS"` |
| `SOCIAL_PROOF` | não | — | `"+12 mil pessoas já ativaram essa semana"` |
| `TONE` | sim | `"friendly"` | `"friendly"` / `"professional"` / `"energetic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (simplicidade):**
```
Descobrir qual suplemento você realmente precisa não precisa ser complicado.

No app Douravita, são literalmente 3 passos:

✅ Baixe (grátis)
✅ Responda 5 perguntas
✅ Receba seu protocolo personalizado

Menos de 5 minutos do início ao fim.
```

**Primary Text — Variação B (redução de fricção):**
```
"Mas eu não sei por onde começar com suplementos..."

A gente simplificou. 3 passos, 5 minutos, um protocolo personalizado na sua mão.

Sem cartão. Sem compromisso. Só clareza.
```

**Primary Text — Variação C (quick-win):**
```
Em menos tempo do que você leva pra escolher filme na Netflix, você pode ter um plano de suplementação feito pra você.

3 passos. 5 minutos. Grátis.
```

**Título do anúncio (headline):**
- A: `Seu plano em 3 passos`
- B: `Ative em menos de 5 minutos`
- C: `Grátis — comece agora`

## Variações A/B do Formato

1. **V1 — Progresso Parcial:** marca 1 dos passos como "feito" (checkmark verde) enquanto os outros aparecem como círculo vazio. Zeigarnik — cérebro quer completar. Bom para retargeting de quem baixou mas não ativou.
2. **V2 — Timeline Horizontal:** em vez de stack vertical, dispõe os 3 passos em linha horizontal conectados por setas. Apenas em 1:1 ou 16:9. Leitura mais rápida.
3. **V3 — Com Ilustrações Minimalistas:** cada card tem uma mini-ilustração line-art à direita do texto (app icon, heart, plan). Mais charmoso, funciona melhor em audiência feminina/lifestyle.

## Compliance (BR)

- **CDC + Art. 37:** não exagerar na simplificação ("em 30 segundos" quando leva 5 minutos = propaganda enganosa). Manter tempos realistas.
- **Meta Ads:** ok para uso padrão. Evitar afirmações médicas nos steps ("receba seu diagnóstico" — usar "protocolo/plano personalizado").
- **Produto saúde (Douravita):** não prometer resultado específico ("em 3 passos para emagrecer 5kg"). Manter linguagem de "plano", "sugestão", "recomendação" — não diagnóstico.

## Export Specs

- Formato: PNG (preferido por nitidez dos checkmarks) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F201-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Seta do CTA (modelo erra direção)
- App store badges (App Store / Google Play oficiais)
- Logo da marca em miniatura no rodapé
- QR code para download
- URL / short link
- Link para termos de uso

## Erros Comuns

1. **Mais de 5 passos:** o formato perde força acima de 5. Se o onboarding é complexo, mostrar só os 3 principais e rotular "+ passos simples após o cadastro".
2. **Descrição longa em cada item:** cada descrição deve caber em 1 linha. >1 linha vira tutorial e perde o apelo de "é simples".
3. **CTA genérico:** "Saiba mais" destrói a promessa de simplicidade. Usar verbo de ação direta ("Baixar", "Começar", "Ativar").
