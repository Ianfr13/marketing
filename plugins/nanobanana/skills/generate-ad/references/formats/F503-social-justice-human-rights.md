---
id: F503
template_version: 2.0
name: Social Justice / Human Rights
category: Nonprofit & Causes
subcategory: Advocacy & Rights
industry: multi
ad_type: static
angles: [causa, moral-appeal, social-proof, urgencia-coletiva, identidade]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [donation-lead, petition-signup, brand-awareness, community-building, advocacy]
avoid_for: [premium-luxo, bofu-transacional, b2c-impulso]
event_tags: [human-rights-day, pride-month, international-womens-day, black-history-month]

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
    - { id: taboola_feed_thumbnail, reason: "Native feed não aceita mensagem ativista como editorial" }
    - { id: taboola_midarticle,     reason: "Native — causas sociais viés político reprovado" }
    - { id: yt_masthead,            reason: "Formato 16:9 dilui a verticalidade do retrato humano dominante" }
    - { id: gdn_leaderboard,        reason: "728x90 insuficiente para headline + rosto humano" }
    - { id: gdn_mobile_banner,      reason: "320x50 — formato exige presença emocional, inviável" }
    - { id: fb_right_column,        reason: "Low-res desktop — face humana perde impacto emocional" }
---

# Social Justice / Human Rights

Anúncio estático para causas de justiça social, direitos humanos e ativismo — rosto humano em primeiro plano, headline de impacto moral, CTA para assinatura/doação/compartilhamento. Usar em campanhas de conscientização, captação de apoiadores e mobilização em datas-marco.

## Psicologia

- **Identificação moral:** rosto humano direto na câmera ativa empatia e faz o espectador sentir-se convocado a agir.
- **Prova coletiva:** número de apoiadores/assinantes funciona como social proof de movimento, reduzindo o custo social de aderir.

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto profundo #0A0A0A ou vermelho terroso #8B1A1A (urgência moral)
- Destaque: amarelo #FFD100 (atenção/esperança) ou branco puro #FFFFFF
- Texto principal: branco #FFFFFF
- Acento crítico: vermelho sangue #DC2626 para palavra-gatilho

**Tipografia:**
- Headline: sans-serif bold alta legibilidade (Montserrat Bold, Inter Bold), caixa alta, tracking apertado
- Palavra-âncora: destacada em bloco amarelo ou sublinhada em vermelho
- Body/CTA: Inter Medium

**Iluminação do rosto:** luz dramática Rembrandt — key light a 45° superior, fill fraco (ratio 4:1), sombra triangular sob o olho oposto. Olhar direto na câmera, expressão séria-resoluta (sem sorriso). Grão fotográfico 8% (estética documental).

**Fundo:** preto ou desfocado documental (multidão em bokeh). Nunca cenário comercial/clean.

**Saturação:** dessaturada em 20% (paleta terrosa-séria), exceto pelo amarelo/vermelho de destaque.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Retrato humano ocupa 55% da imagem (esquerda ou centro), corte do peito para cima, olhar direto
2. Headline em caixa alta à direita (ou sobreposto na parte inferior), 3-5 linhas, palavra-gatilho destacada
3. Número de apoiadores em faixa inferior (ex: "+247.000 assinaram")
4. CTA retangular amarelo com texto preto bold
5. Logo da causa pequeno no canto superior direito

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-25%: logo da causa + micro-headline
- 25-65%: retrato humano full-frame, olhar direto na câmera
- 65-85%: headline dominante caixa alta com palavra-gatilho em amarelo
- 85-92%: prova social ("+247k apoiadores")
- 92-100%: CTA full-width

**16:9:** NÃO SUPORTADO. Formato exige verticalidade do retrato humano para impacto emocional. Para wide, redirecionar a F504 (Community / Local Action) ou formato editorial dedicado.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a documentary-style social justice advocacy static ad in {ASPECT_RATIO} aspect ratio for the cause "{CAUSE_NAME}".

COMPOSITION (horizontal layout):
- Left 55% of frame: close-up portrait of {SUBJECT_DESCRIPTION}, chest-up framing, looking directly into camera with serious resolute expression, Rembrandt-style dramatic lighting with key light at 45 degrees top-left creating triangular shadow on opposite cheek, fill light ratio 4:1, subtle 8% film grain, desaturated skin tones by 20 percent
- Background: solid deep black #0A0A0A OR softly blurred documentary-style crowd in bokeh
- Right 45%: headline "{HEADLINE}" in white bold uppercase sans-serif (Montserrat Bold style), 3 to 5 lines, tight tracking, with key trigger word "{TRIGGER_WORD}" highlighted in solid yellow #FFD100 block behind it OR underlined in blood red #DC2626
- Bottom strip: social proof text "{SOCIAL_PROOF}" in white medium weight (e.g. "+247,000 ja assinaram")
- Bottom-right: rectangular CTA button solid yellow #FFD100 with black bold text "{CTA_TEXT}"
- Top-right corner: small cause logo or wordmark

STYLE:
- Editorial documentary photography aesthetic, photojournalistic restraint
- High emotional gravity, serious tone, no commercial polish
- All UI text elements are solid flat colors with correct spelling mandatory
- Only the human portrait has photographic lighting; all text is flat typography
- Scroll-stopping through human eye contact, not aggressive graphics
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Human face and eyes
2. Headline with trigger word
3. Social proof number
4. CTA button
5. Cause logo
6. Background context

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-25%): small cause logo centered + micro-headline
- Middle-upper (25-65%): full-frame portrait of {SUBJECT_DESCRIPTION}, same Rembrandt lighting and expression, direct eye contact
- Middle-lower (65-85%): dominant headline "{HEADLINE}" in white uppercase with "{TRIGGER_WORD}" in yellow block
- Lower (85-92%): social proof text "{SOCIAL_PROOF}" centered
- Bottom (92-100%): full-width yellow CTA button with black bold text

Everything else (palette, lighting ratios, typography rules, grain level) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CAUSE_NAME` | sim | — | `"Direito a Aposentadoria Digna"` |
| `SUBJECT_DESCRIPTION` | sim | — | `"elderly Brazilian woman, 70s, gray hair pulled back, weathered hands visible, plain dark shirt"` |
| `HEADLINE` | sim | — | `"NINGUEM DEVERIA\nENVELHECER\nCOM MEDO"` |
| `TRIGGER_WORD` | sim | — | `"MEDO"` |
| `SOCIAL_PROOF` | sim | — | `"+247.000 ja assinaram"` |
| `CTA_TEXT` | sim | `"ASSINAR AGORA"` | `"ASSINAR AGORA"` / `"QUERO APOIAR"` |
| `TONE` | sim | `"serious-resolute"` | `"serious-resolute"` / `"hopeful"` / `"urgent"` |
| `PRODUCT_CATEGORY` | sim | `"advocacy-cause"` | `"advocacy-cause"` / `"nonprofit"` |
| `PRODUCT_STYLE` | sim | `"documentary"` | `"documentary"` / `"photojournalism"` / `"editorial"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `PALETTE_VARIANT` | não | `"black"` | `"black"` / `"terracotta-red"` |
| `CAUSE_LOGO_POSITION` | não | `"top-right"` | `"top-right"` / `"bottom-left"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (convocação moral):**
```
Envelhecer no Brasil virou sinônimo de medo.

Medo de cair. Medo de esquecer. Medo de depender.

Mas isso é uma escolha coletiva — e pode ser mudada.

Junta-se aos mais de 82 mil que já assinaram pelo direito a uma longevidade com dignidade.
```

**Primary Text — Variação B (prova + urgência):**
```
82.734 brasileiros já assinaram. Falta você.

A carta aberta pela Longevidade Digna será entregue em Brasília no dia 30.
Cada assinatura é uma linha a mais na mesa do Congresso.

Assina em 10 segundos. Link na bio.
```

**Primary Text — Variação C (identidade):**
```
Se você tem uma mãe, um pai, um avô — este anúncio é sobre eles.

E se você vai viver até os 85, é sobre você também.

Assinar leva 10 segundos. O impacto é de uma geração.
```

**Título do anúncio (headline):**
- A: `Assine pela Longevidade Digna`
- B: `Falta sua assinatura`
- C: `+82 mil já apoiam. E você?`

## Variações A/B do Formato

1. **V1 — Fundo Vermelho Terroso:** troque fundo preto por vermelho sangue dessaturado #8B1A1A. Tom mais emergencial, ideal para campanhas de denúncia. Retenção maior em cold audience.
2. **V2 — Retrato em Grupo:** substitua 1 rosto por composição de 3 rostos lado a lado (diversidade visível). Mensagem de coletividade/movimento. Funciona melhor em 1:1.
3. **V3 — Tipografia Esmagadora:** headline ocupa 70% do frame, rosto aparece pequeno em recorte inferior. Prioriza a mensagem verbal. Use em audiência já aquecida pelo tema.

## Compliance (BR)

- **Meta Ads — Special Ad Category:** campanhas sobre "Questões Sociais, Eleições ou Política" exigem autorização do anunciante (identity confirmation) e declaração obrigatória. Sem isso → reprovação automática.
- **CDC + Lei de Doações:** se o CTA envolve doação, obrigar link para página com CNPJ da organização, canal de transparência financeira, e finalidade do recurso. Sem transparência → denúncia por publicidade enganosa.
- **LGPD:** captação de assinaturas exige consentimento explícito sobre uso do e-mail/dado. Link para política de privacidade obrigatório antes do envio.

## Export Specs

- Formato: PNG (preferido para preservar texto nítido) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F503-{causa-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Gerar em overlay externo (Figma/Canva) — o modelo tende a errar estes:
- Ícone/seta dentro do botão CTA
- QR code para página de assinatura
- Logo da organização em miniatura (rodapé)
- Fine print legal ("*dados protegidos pela LGPD")
- URL curto / short link
- Selo de transparência / ICNPJ / OSCIP

## Erros Comuns

1. **Rosto sorridente:** quebra a gravidade moral. Expressão precisa ser séria-resoluta, nunca feliz ou neutra-distante.
2. **Headline comercial:** palavras como "oferta", "desconto", "grátis" destroem a credibilidade da causa. Usar verbos morais ("ninguém deveria", "exija", "não aceite").
3. **Sem prova social:** anúncios de causa sem número de apoiadores parecem marginais. Adicionar contador (mesmo aproximado) dobra a taxa de adesão.
