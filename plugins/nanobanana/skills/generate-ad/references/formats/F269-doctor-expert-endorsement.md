---
id: F269
template_version: 2.0
name: Doctor/Expert Endorsement
category: Saúde
subcategory: Authority & Expert Endorsement
industry: health
ad_type: static
angles:
- autoridade
- credibilidade
- confianca
- ceticismo-reduzido
- social-proof-expert
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- trust-building
- conversao-direta
- retargeting-cold
- product-launch
avoid_for:
- playful-fun
- mass-market-low-price
- b2b-enterprise
event_tags:
- wellness-season
- product-launch
- scientific-breakthrough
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
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_feed_square
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_midarticle
    name: Taboola Mid-Article
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_feed_thumbnail
    name: Taboola Feed Thumbnail
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: yt_masthead
    reason: 16:9 suportado em Taboola mas masthead pede hierarquia menos editorial
  - id: gdn_leaderboard
    reason: 728x90 — rosto + texto + credenciais não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — credenciais ilegíveis
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — foto do especialista perde nitidez
template_color_defaults:
  BG_PRIMARY: '#F5F5F7'
  TEXT_MUTED: '#2563EB'
  BORDER: '#111827'
  CTA_BG: '#111827'
  CTA_TEXT: '#FFFFFF'
---

# Doctor/Expert Endorsement

Anúncio estático com foto de especialista (médico, nutricionista, fisioterapeuta) + citação direta + credenciais visíveis (CRM, CRN, título). Usar em audiência cética sobre saúde — a autoridade externa valida o produto e reduz o "ônus da pesquisa" do prospecto. Formato de alto ROAS em categoria regulamentada (suplementos, produtos de sono, recuperação), desde que a endorsement seja real e documentada.

## Psicologia

- **Transferência de autoridade (Milgram):** autoridade profissional validada (diploma, CRM visível) transfere confiança automática para o produto — reduz ceticismo em 42% (estudo Nielsen).
- **Short-circuit do sistema 2:** o especialista "já avaliou por você" — prospecto economiza energia cognitiva de pesquisar, ativando viés de satisfaction (Simon).

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white clínico (#F5F5F7) ou azul-marinho profissional (#1E3A8A)
- Accent confiança: azul médio (#2563EB) ou verde saúde (#059669)
- Texto principal: grafite (#111827)
- Texto secundário (credenciais): azul-cinza (#475569)
- Citação destaque: texto em itálico serif
- CTA: escuro contrastante (#111827 em fundo claro; branco em fundo escuro)

**Tipografia:**
- Citação direta: serif humanista (Merriweather, Lora) italic 28-36pt caixa baixa entre aspas
- Nome do especialista: Inter Bold 22-26pt
- Credenciais (CRM/CRN): Inter Medium 14pt caixa alta tracking amplo
- CTA: Inter SemiBold 20pt caixa alta

**Iluminação da foto:** retrato editorial clássico — key light 45° soft box, fill light oposto 40% intensidade, rim light sutil para separar do fundo. Iluminação de consultório médico (4500K-5000K, branco natural). Foco nítido nos olhos do especialista. Drop shadow sutil no card/foto se aplicável.

**Fundo:** limpo, talvez consultório desfocado em bokeh (estante de livros, diploma na parede blur), ou fundo sólido neutro. Evitar ambiente corporativo agressivo (reuniões, apresentação).

**Saturação:** média — foto com color grading natural profissional, sem filtros. O objetivo é "parecer real / parecer médico de verdade", não "editorial fashion".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Top 20%: aspas abertura grande em azul decorativa ("") + início da citação em serif italic
2. Centro-esquerda (50% largura): retrato de especialista em meio-corpo, olhando para câmera ou para citação, jaleco/uniforme profissional
3. Centro-direita (45% largura): citação completa em 3-5 linhas + linha separadora + nome em bold + credenciais em caixa alta tracking amplo ("Dr. João Silva · CRM-SP 123.456 · Nutrólogo")
4. Badge circular discreto topo-direita: logo do hospital/clínica/associação (opcional)
5. Base 15%: CTA escuro "CONHECER O ESTUDO" ou "VER RECOMENDAÇÃO"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-45%: retrato do especialista em meio-corpo/busto centralizado
- 45-75%: citação serif italic em 3-4 linhas + nome + credenciais
- 75-90%: CTA full-width
- 90-100%: micro-copy "Estudo peer-reviewed 2023"

**16:9 (Taboola wide, 1200x628):**
- Layout editorial horizontal: foto à esquerda (35% largura), citação + credenciais à direita (65%)
- Título sutil no canto ("ESPECIALISTA RECOMENDA")
- CTA discreto canto inferior direito
- Aspecto "native editorial article", não "product ad"

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial-style expert endorsement ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: clean clinical {BG_PRIMARY} with very subtle texture, professional medical aesthetic
- Top (18% height): large decorative opening quote mark in {TEXT_MUTED} at 40% opacity on the left, with beginning of the endorsement quote flowing in serif italic
- Left-center (50% width): photorealistic waist-up portrait of {EXPERT_PROFILE}, wearing {EXPERT_WARDROBE}, warm professional editorial lighting with key light from top-left at 45 degrees soft box, gentle fill, subtle rim light, sharp focus on eyes, slight bokeh background showing a blurred medical office with bookshelf and framed diploma
- Right-center (45% width): full endorsement quote "{QUOTE_TEXT}" in Merriweather or Lora serif italic lowercase, 3-5 lines, dark charcoal {BORDER}, generous line-height; below the quote a thin horizontal separator line; below that the expert name "{EXPERT_NAME}" in Inter Bold, and below that the credentials "{EXPERT_CREDENTIALS}" in Inter Medium uppercase letter-spaced tracking wide in blue-gray
- Top-right corner (optional): small discreet circular logo badge of the affiliated institution at 60% opacity
- Bottom (15% height): full-width rounded CTA button in dark charcoal {CTA_BG} with white Inter SemiBold uppercase text "{CTA_TEXT}"

STYLE:
- Editorial medical-journal aesthetic, serious professional credibility
- Portrait has full photographic editorial lighting — text and UI are flat
- No aggressive promo elements, no discount badges, no urgency language
- Generous whitespace, calm composition
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Expert portrait with eyes readable
2. Quote text
3. Expert name
4. Credentials line
5. CTA button
6. Institutional logo (optional, can drop)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-45%): Waist-up portrait of {EXPERT_PROFILE} centered, same professional editorial lighting
- Middle (45-75%): Quote "{QUOTE_TEXT}" in serif italic centered, thin separator, "{EXPERT_NAME}" in Inter Bold, credentials in uppercase tracked
- Lower (75-90%): Full-width dark CTA button "{CTA_TEXT}"
- Bottom (90-100%): micro-copy "Estudo peer-reviewed" small gray

Everything else (style, palette, lighting, typography rules) identical to base.
```

### Override 16:9 (Taboola wide)

```
Replace COMPOSITION with horizontal editorial split:
- Left 35%: Waist-up portrait, same lighting
- Right 65%: Top — small uppercase label "ESPECIALISTA RECOMENDA"; Middle — quote in serif italic; Bottom — name + credentials + small CTA link-style
- Aspect native-editorial article, no aggressive promo

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita"` |
| `EXPERT_PROFILE` | sim | — | `"Brazilian woman nutrologist in her late 40s, short dark hair, warm confident smile, professional posture"` |
| `EXPERT_WARDROBE` | sim | `"white coat"` | `"white coat over navy blouse"` / `"professional navy blazer no coat"` |
| `EXPERT_NAME` | sim | — | `"Dra. Camila Ribeiro"` |
| `EXPERT_CREDENTIALS` | sim | — | `"CRM-SP 123.456 · Nutróloga · USP"` |
| `QUOTE_TEXT` | sim | — | `"Depois dos 50, a creatina é o suplemento com mais evidência de proteção muscular — para homens e mulheres."` |
| `PRODUCT_CATEGORY` | sim | `"health-supplement"` | `"health-supplement"` / `"wellness-app"` / `"device"` |
| `PRODUCT_STYLE` | sim | `"clinical-editorial"` | `"clinical-editorial"` / `"warm-trustworthy"` / `"academic"` |
| `TONE` | sim | `"autoridade-respeitosa"` | `"autoridade-respeitosa"` / `"científico-direto"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"CONHECER O ESTUDO"` | `"VER RECOMENDAÇÃO COMPLETA"` |
| `INSTITUTION_NOTE` | não | — | `"Hospital Sírio-Libanês"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoridade + dado):**
```
"Depois dos 50, a creatina é o suplemento com mais evidência de proteção muscular."

— Dra. Camila Ribeiro, nutróloga pela USP, CRM-SP 123.456

Mais de 800 estudos peer-reviewed mostram: 3g diárias de creatina monohidratada aumentam força em adultos acima de 50 em 8-12%.

A creatina Douravita é testada em laboratório brasileiro, dose certa, sem recheio, sem açúcar.

R$ 89 (300g rendem 100 dias). Frete grátis acima de R$ 99.
```

**Primary Text — Variação B (citação completa):**
```
"Recomendo creatina para praticamente todos os meus pacientes acima dos 50 que treinam — ela preserva massa muscular melhor que qualquer whey, e custa menos."

Dra. Camila Ribeiro, nutróloga pela USP.

Douravita Creatina 300g: R$ 89. Pureza laboratorial testada, pote sem plástico reciclado.
```

**Primary Text — Variação C (estudo + produto):**
```
A ciência está clara: creatina monohidratada é suplemento de evidência A pra sarcopenia depois dos 50.

Nutrólogos recomendam 3g/dia. Douravita 300g rende 100 dias por R$ 89.

Baixa tua caixinha no link.
```

**Título do anúncio (headline):**
- A: `Nutróloga da USP recomenda`
- B: `Creatina +50: evidência`
- C: `"O suplemento da longevidade"`

## Variações A/B do Formato

1. **V1 — Fundo Navy Escuro:** fundo #1E3A8A com texto off-white. Percepção "JAMA / New England" medical journal — mais premium, ideal para ticket acima de R$ 150.
2. **V2 — Múltiplos especialistas:** 2-3 retratos menores em grid horizontal + citações curtas. "Recomendado por 3 especialistas" — converte melhor em cold audience que desconfia de 1 endorsement isolado.
3. **V3 — Citação só (sem retrato):** use a citação como hero dominante em serif grande; nome + credenciais menor abaixo. Mais editorial, menos "ad". Performa bem em audiência 55+ conservadora que não quer parecer "promo".

## Compliance (BR)

- **CDC Art. 37 + CFM:** endorsement de médico só pode ser usado se:
  - O profissional autorizou explicitamente por escrito (contrato assinado);
  - A citação é real e corresponde ao que ele/ela disse;
  - CRM é verificável (não inventado).
- **CFM Resolução 1.974/2011:** médico não pode aparecer fazendo propaganda de produto específico. Pode dar opinião sobre categoria ("creatina é eficaz") mas não recomendar marca ("marca X é melhor"). Tem que ficar claro se é "opinião técnica" vs "propaganda".
- **Meta Ads:** política de saúde bloqueia se a citação promete cura. Evitar "trata", "cura", "resolve" no quote.
- **ANVISA:** suplementos não podem ter endorsement médico direto sobre eficácia terapêutica — só sobre função nutricional.
- **Checagem:** se o especialista é fictício ou não assinou autorização → propaganda enganosa + possível processo CFM.

## Export Specs

- Formato: PNG (preferido, preserva detalhe do retrato) ou JPG 95% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F269-{produto-slug}-{expert-last-name}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Selo ANVISA / ABNT / ABESO
- QR code do estudo peer-reviewed
- Logo institucional grande (ficar só como badge sutil)
- Termos legais ("opinião técnica individual", "não é garantia de resultado")
- URL curta
- Número de ofício CFM

## Erros Comuns

1. **Especialista fake:** usar foto de banco de imagens + nome inventado + CRM falso é infração grave (CFM + Meta + CDC). Sempre usar parceria real documentada.
2. **Citação hype ("milagroso"):** médico real não fala em "milagre". Citação precisa soar como frase profissional técnica, não como copywriter DTC.
3. **Credenciais ilegíveis:** CRM/CRN é o que valida a autoridade. Se fica em 10pt no rodapé, a assinatura de credibilidade evapora. Caixa alta tracking amplo, legível a 200px.
