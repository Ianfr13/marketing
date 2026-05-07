---
id: F463
template_version: 2.0
name: Referral Reminder / Indique
category: E-Commerce & DTC
subcategory: Retargeting & Remarketing
industry: multi
ad_type: static
angles: [indicacao, win-win, prova-social, recompensa-mutua]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [programa-indicacao, ltv-expansion, boca-a-boca-pago, cliente-embaixador]
avoid_for: [cold-audience, b2b-enterprise, premium-luxo]
event_tags: [referral-program, mga]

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
    - { id: taboola_feed_thumbnail, reason: "Native — conteúdo transacional (programa de indicação) não é editorial" }
    - { id: taboola_midarticle,     reason: "Native — ilustração amigável lida como spam" }
    - { id: yt_masthead,            reason: "16:9 — a ilustração de duas pessoas precisa de altura" }
    - { id: gdn_leaderboard,        reason: "728x90 — duas figuras + recompensa não cabem" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para narrativa dupla" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res — texto de recompensa fica ilegível" }
---

# Referral Reminder / Indique

Anúncio estático que lembra o cliente de indicar amigos em troca de recompensa mútua. Layout parte em dois blocos: "Você ganha X" + "Seu amigo ganha Y". Usar em segmento de clientes satisfeitos (NPS alto) ou após segunda compra, quando a memória do produto está fresca.

## Psicologia

- **Troca justa (win-win):** o cérebro aceita indicar quando a reciprocidade é explícita — o amigo também ganha, não só quem indica.
- **Prova social pré-cozinhada:** a marca "empresta" credibilidade do cliente para o lead frio — a indicação pessoal é o sinal de confiança mais forte em DTC.

## Visual DNA

**Paleta (uso exato):**
- Fundo: pastel suave (#FFF4E6 ou #E6F4FF) dependendo do mood — caloroso ou confiante
- Headings: azul escuro (#1A1A2E)
- Texto de apoio: cinza grafite (#4B5563)
- Bloco "você": verde menta (#16A34A) ou rosa claro
- Bloco "amigo": laranja suave (#F97316) ou azul
- CTA: preto sólido (#000000) com texto branco

**Tipografia:**
- Headline: Montserrat ExtraBold 40pt caixa alta
- Valor da recompensa: Inter Black 56pt (dominante)
- Label ("Você ganha" / "Seu amigo ganha"): Inter Medium 20pt caixa alta
- CTA: Montserrat Bold 22pt

**Iluminação do produto/ilustração:** flat illustration style com sombras chapadas (não fotográfico). Se usar foto do produto, iluminação soft de catálogo — key 45° topo-esquerda, blur shadow 25px 20% opacidade.

**Fundo:** gradiente pastel suave com 4% noise. Opcional: linhas onduladas decorativas ou bolhas de confetti discretas conectando os dois blocos.

**Saturação:** média nos dois blocos contrastantes, baixa no fundo.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10-25%: headline "INDIQUE. GANHEM JUNTOS." ou equivalente
2. 25-70%: dois blocos lado a lado — esquerda "VOCÊ GANHA [valor]", direita "SEU AMIGO GANHA [valor]", cada um com ícone simples e cor própria
3. 70-82%: linha de contexto ("Cupom aplicado na 1ª compra do amigo")
4. 82-92%: CTA retangular preto
5. 92-100%: código de indicação ou termos pequenos

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: headline centralizada
- 25-55%: dois blocos empilhados verticalmente (você em cima, amigo embaixo)
- 55-70%: linha de contexto + código
- 70-85%: CTA full-width
- 85-100%: termos pequenos

**16:9:** NÃO SUPORTADO. Os dois blocos lado a lado ficam esticados e perdem peso. Usar F464 (Survey Card) em wide se for comunicação para base.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a friendly referral program reminder ad in {ASPECT_RATIO} aspect ratio.

COMPOSITION (horizontal layout, two-block win-win):
- Background: soft pastel gradient {BACKGROUND_PALETTE} with 4% subtle grain texture, optional decorative wavy lines connecting the two reward blocks
- Top 10-25%: headline "{HEADLINE}" in Montserrat ExtraBold uppercase, navy #1A1A2E, centered, max two lines
- Middle 25-70%: two reward blocks side by side separated by thin divider or curvy arrow
  - Left block: colored panel {YOU_COLOR} rounded corners, label "VOCÊ GANHA" in Inter Medium uppercase small, large bold value "{YOU_REWARD}" in Inter Black white, small icon above (coin, gift, star)
  - Right block: colored panel {FRIEND_COLOR} rounded corners, label "SEU AMIGO GANHA" in Inter Medium uppercase small, large bold value "{FRIEND_REWARD}" in Inter Black white, small icon above (heart, gift, waving hand)
- 70-82%: context line "{CONTEXT_LINE}" in graphite gray Inter Regular, centered
- 82-92%: rectangular black CTA button with white bold text "{CTA_TEXT}"
- Bottom 92-100%: referral code "{REFERRAL_CODE}" in small monospace dark, or terms micro-copy

STYLE:
- Friendly flat illustration aesthetic, Dropbox/Uber referral program vibe
- Two contrasting colors for the two blocks to show balance
- All typography clean, flat fills, no gradients on text
- Cheerful but not childish, adult-friendly illustration
- Correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Two reward blocks (you + friend)
2. Headline
3. CTA
4. Context line
5. Referral code

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): headline centered
- Middle-upper (25-40%): "VOCÊ GANHA" block full-width with value
- Middle-lower (40-55%): "SEU AMIGO GANHA" block full-width with value, slightly offset color
- Lower (55-70%): context line + referral code
- Lower CTA (70-85%): full-width black button
- Bottom (85-100%): terms micro-copy

Everything else (palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `HEADLINE` | sim | `"INDIQUE. GANHEM JUNTOS."` | `"CHAMA UM AMIGO"` |
| `YOU_REWARD` | sim | — | `"R$ 30"` / `"30% OFF"` |
| `FRIEND_REWARD` | sim | — | `"R$ 30"` / `"10% OFF na 1ª compra"` |
| `YOU_COLOR` | sim | `"#16A34A"` (verde) | `"#16A34A"` / `"#E94560"` |
| `FRIEND_COLOR` | sim | `"#F97316"` (laranja) | `"#F97316"` / `"#2563EB"` |
| `BACKGROUND_PALETTE` | sim | `"warm cream #FFF4E6 to pale peach"` | `"cool mint #E6F9F0"` |
| `CONTEXT_LINE` | sim | — | `"Cupom aplicado na 1ª compra do amigo"` |
| `REFERRAL_CODE` | não | — | `"CODIGO123"` |
| `CTA_TEXT` | sim | `"COMPARTILHAR AGORA"` | `"COPIAR CÓDIGO"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `TONE` | sim | `"friendly"` | `"friendly"` / `"playful"` / `"neutral"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `PRODUCT_STYLE` | sim | — | `"premium"` / `"playful"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (matemática do win-win):**
```
R$ 30 pra você. R$ 30 pro seu amigo. 🎁

Toda vez que alguém compra creatina usando seu código, vocês dois ganham R$ 30 na próxima compra.

Sem limite de indicações. Sem pegadinha.
Copia o código e manda no grupo.
```

**Primary Text — Variação B (social prova):**
```
A gente não paga influenciador — paga você.

Se alguém te perguntou "onde você compra creatina?", agora dá pra responder com R$ 30 pros dois.

Seu código está aqui embaixo. 👇
```

**Primary Text — Variação C (direta amigável):**
```
Chama um amigo. Os dois ganham R$ 30.
Código na imagem. Válido pra sempre.
```

**Título do anúncio (headline):**
- A: `Indique um amigo, ganhem R$ 30`
- B: `Chama o amigo, ganha os dois`
- C: `Seu código de indicação`

## Variações A/B do Formato

1. **V1 — Balança Ilustrada:** substitua os dois retângulos por uma balança visual com recompensas dos dois lados, equilibrada. Mais simbólico.
2. **V2 — Passo a Passo:** três ícones horizontais "1. Copie → 2. Envie → 3. Ganhem" em vez de dois blocos de recompensa. Melhor para audiência que nunca indicou antes.
3. **V3 — Leaderboard:** no topo da imagem, pequeno ranking "Top 5 indicadores deste mês" como prova social. Aumenta gamificação.

## Compliance (BR)

- **CDC + LGPD:** recompensa de indicação precisa ter regras públicas (valor mínimo de compra, validade, limite por mês). Evitar "convite sem regras" — é ambíguo para fins fiscais.
- **Meta Ads:** programa de indicação com recompensa financeira pode disparar revisão extra (anti-MLM). Manter linguagem simples: "cupom", "desconto", nunca "comissão" ou "ganhos recorrentes".
- **Produto saúde (Douravita):** mesmo em referral, não atrelar recompensa a promessa clínica ("indique e cure seu amigo"). Oferta é financeira, ponto.

## Export Specs

- Formato: PNG (preferido — contraste dos dois blocos sofre com JPG) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F463-referral-{cliente-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone dentro do CTA
- QR code com deeplink do código
- Logo da marca em miniatura
- Termos legais ("*limite R$ 300/mês por indicador")
- URL / short link
- Selos regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Recompensas desiguais:** se "você ganha R$ 50" e "amigo ganha R$ 10", quebra a percepção de reciprocidade e o indicador hesita. Manter 1:1 ou muito próximo.
2. **Código ilegível:** se o REFERRAL_CODE está em fonte muito pequena ou sobre fundo com pouco contraste, o usuário não copia. Monospace, alto contraste, sempre.
3. **CTA abstrato ("Saiba mais"):** formato exige ação imediata de compartilhar. Usar "Compartilhar código", "Copiar link", "Enviar no WhatsApp".
