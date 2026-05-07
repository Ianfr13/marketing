---
id: F159
template_version: 2.0
name: Customer Quote / Testimonial B2B
category: B2B, SaaS & Lead Gen
subcategory: Social Proof & Testimonials
industry: tech
ad_type: static
angles: [social-proof, authority, resultado-especifico, peer-validation]
funnel_stages: [mofu, bofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [lead-gen, trial-signup, case-study, retargeting]
avoid_for: [flash-sale, awareness-massivo, produtos-de-impulso]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Native",      aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_midarticle,  name: "Taboola Midarticle",     aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: gdn_leaderboard,     reason: "728x90 — sem espaço para foto + citação + assinatura" }
    - { id: gdn_mobile_banner,   reason: "320x50 — impossível renderizar testimonial legível" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem" }
    - { id: fb_right_column,     reason: "Low-res desktop — texto da citação ilegível" }
---

# Customer Quote / Testimonial B2B

Anúncio estático com citação direta de um cliente B2B, foto do depoente, cargo, empresa e resultado quantificado. Usar quando a barreira principal é "isso funciona para empresas como a minha?" e o ciclo de venda é consultivo.

## Psicologia

- **Peer validation:** depoimentos de clientes similares (mesma indústria/porte) são processados como prova direta, não como marketing.
- **Resultado específico quantificado:** números (3x mais leads, redução de 40% no churn) ativam confiança analítica; números redondos viram âncora mental.

## Visual DNA

**Paleta (uso exato):**
- Fundo: off-white #F8F9FA ou azul-marinho profundo #0F172A
- Card de citação: branco #FFFFFF com borda #E5E7EB 1px
- Texto da citação: cinza escuro #1F2937
- Aspas grandes decorativas: azul corporativo #1E40AF ou verde #10B981, opacidade 20%
- Nome/cargo: #111827 bold / #6B7280 regular
- Logo da empresa do cliente: preto #000000 ou monocromático
- CTA: azul corporativo #1E40AF ou verde #10B981

**Tipografia:**
- Citação: serif (Georgia, Lora) ou Inter Regular 28-34pt em itálico leve
- Nome: Montserrat SemiBold 22pt
- Cargo/empresa: Inter Regular 16-18pt
- Resultado destaque: Montserrat Black 48pt

**Iluminação do retrato:** foto corporativa profissional, key light 45° soft, fundo neutro desfocado (escritório/parede clean). Sem sombras duras.

**Fundo:** sólido ou gradiente suave vertical. 3% noise para evitar banding.

**Saturação:** cores contidas — é B2B, não lifestyle. Apenas a aspa decorativa e o resultado destaque usam saturação média.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Quote mark gigante decorativo top-left (ocupa 15% da altura)
2. Citação em 3-5 linhas, max 140 caracteres, ocupando 50% central da altura
3. Foto do depoente circular (150-180px) à esquerda abaixo da citação
4. À direita da foto: nome em bold, cargo + empresa em linha secundária
5. Abaixo: logo da empresa do cliente em cinza/mono
6. Selo destacado com resultado quantificado: "3x mais leads qualificados" em caixa de cor
7. CTA bottom

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10-15%: Quote mark decorativo
- 15-55%: Citação em fonte maior (42-48pt)
- 55-70%: Foto circular centralizada + nome + cargo empilhados
- 70-85%: Resultado quantificado em caixa destaque
- 85-95%: CTA

**16:9 (suportado — taboola, yt_masthead):**
- Layout split: 40% esquerda = foto retangular do depoente em meio-corpo; 60% direita = citação + nome + resultado + CTA empilhados verticalmente.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a professional B2B testimonial ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: solid {BACKGROUND_COLOR} with subtle 3% noise texture
- Top-left: large decorative quotation mark in {ACCENT_COLOR} at 20% opacity, serif style, sized to occupy 15% of image height
- Center area (20-60% vertical): customer quote "{QUOTE_TEXT}" in dark gray #1F2937 serif italic (Georgia/Lora style) or Inter Regular, line-height 1.3, max 5 lines, left-aligned
- Below quote, left side: circular portrait photo of {PERSONA_DESCRIPTION}, 170px diameter, professional corporate headshot, soft studio lighting from 45 degrees, neutral office-bokeh background, warm skin tones
- To the right of photo: customer name "{CUSTOMER_NAME}" in Montserrat SemiBold 22pt dark navy, job title "{CUSTOMER_ROLE}" in Inter Regular 18pt medium gray #6B7280 on next line, company name "{CUSTOMER_COMPANY}" on third line
- Below name block: monochrome logo of {CUSTOMER_COMPANY} in dark gray
- Right side of photo area: rounded rectangle highlight badge in {ACCENT_COLOR} containing massive white text "{RESULT_METRIC}" in Montserrat Black
- Bottom strip: CTA button "{CTA_TEXT}" in {ACCENT_COLOR} with white bold text, full-width with 60px margin, rounded corners

STYLE:
- Corporate, trustworthy, editorial magazine aesthetic
- Photography realistic with soft natural lighting on portrait, no overexposure
- All text solid flat color with correct spelling mandatory
- No stock-photo feel; portrait must look like real person, not model
- Composition restrained — the quote is the hero
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Quote text
2. Portrait photo
3. Name and role
4. Result metric badge
5. Company logo
6. CTA

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stacked layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-15%): Quotation mark decorative, larger
- 15-55%: Quote text centered, 42-48pt, max 6 lines
- 55-70%: Circular portrait 220px centered, with name/role below
- 70-85%: Result metric badge full-width, huge typography
- 85-95%: CTA button full-width
- Everything else (style, palette, typography) identical to base
```

### Override 16:9 (Taboola/Masthead)

```
Replace COMPOSITION with split layout:
- Left 40%: half-body portrait of customer, natural office environment
- Right 60%: quote (top), name + role + company (middle), result metric badge (bottom-right), CTA (bottom-right)
- Smaller quotation mark in top-left of right panel
- Everything else identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita B2B"` |
| `PRODUCT_STYLE` | sim | — | `"corporate-trustworthy"` |
| `PRODUCT_CATEGORY` | sim | — | `"b2b-service"` |
| `BACKGROUND_COLOR` | sim | `"#F8F9FA"` | `"#F8F9FA"` / `"#0F172A"` |
| `ACCENT_COLOR` | sim | `"#1E40AF"` | `"#1E40AF"` / `"#10B981"` |
| `QUOTE_TEXT` | sim | — | `"Aumentamos a retenção dos nossos atletas em 3x depois que trocamos de fornecedor."` |
| `CUSTOMER_NAME` | sim | — | `"Marina Costa"` |
| `CUSTOMER_ROLE` | sim | — | `"Diretora de Nutrição"` |
| `CUSTOMER_COMPANY` | sim | — | `"Academia Vitality"` |
| `PERSONA_DESCRIPTION` | sim | — | `"Brazilian woman, 45, short dark hair, navy blazer, warm smile, corporate setting"` |
| `RESULT_METRIC` | sim | — | `"3x mais retenção"` |
| `CTA_TEXT` | sim | `"Ver case completo"` | `"Falar com vendas"` / `"Agendar demo"` |
| `TONE` | sim | `"corporate"` | `"corporate"` / `"direct"` / `"empathetic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | — |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (case-study):**
```
"Depois que a Douravita virou nossa fornecedora, nossos pacientes passaram a aderir ao tratamento com creatina em 3x mais consistência." — Dr. Roberto Almeida, Clínica Longevis.

Leia o case completo: como a Longevis reduziu churn de pacientes 55+ em 6 meses.

👉 Link na bio
```

**Primary Text — Variação B (resultado + convite):**
```
3x mais adesão. Esse é o número que a Clínica Longevis alcançou depois de trocar o fornecedor.

Se você gerencia uma clínica, academia ou farmácia e quer ver o case completo (com números, processos e o que mudou), é só clicar.

Sem compromisso.
```

**Primary Text — Variação C (peer validation direto):**
```
"Pensei que era só mais um fornecedor. Não era."

Leia o que o Dr. Roberto Almeida (Clínica Longevis) disse depois de 6 meses usando a Douravita B2B.
```

**Título do anúncio (headline):**
- A: `Clínicas que trocaram de fornecedor`
- B: `3x mais adesão ao tratamento`
- C: `Case Longevis + Douravita`

## Variações A/B do Formato

1. **V1 — Foto grande retrato (hero):** troque o retrato circular pequeno por foto meio-corpo ocupando 50% esquerdo da imagem; cita e nome ficam sobrepostos em faixa branca à direita. Mais humano, menos "slide de apresentação".
2. **V2 — Dark navy premium:** fundo #0F172A, card de citação branco flutuante, métrica destacada em verde-neon #10B981. Visual enterprise/SaaS.
3. **V3 — Com micro-métricas:** abaixo da métrica principal, adicione 2 sub-métricas menores ("Tempo de implantação: 7 dias" / "ROI positivo em 45 dias"). Aumenta autoridade.

## Compliance (BR)

- **CDC + Art. 37:** depoimento precisa ser real, com autorização de imagem e uso do nome. Não use atores representando clientes.
- **Meta Ads:** citações com promessas financeiras ("3x mais vendas") requerem disclaimer "resultados individuais podem variar" — incluir no caption.
- **Produto saúde (Douravita):** profissionais de saúde (CRM/CRN visível) em depoimentos só podem falar de adesão/logística, não de cura/tratamento. Toda alegação de resultado clínico precisa passar por revisão ANVISA.

## Export Specs

- Formato: PNG (preferido, mantém texto crisp) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F159-{cliente-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva após gerar:
- Logo real da empresa do cliente (o modelo inventa logos)
- Selo verificado/checkmark de autenticação
- URL / short link do case study
- Disclaimer legal "resultados individuais podem variar"
- Selos regulatórios (CRM, CRN, CFN)
- Assinatura digital/QR code se aplicável

## Erros Comuns

1. **Citação genérica:** "Excelente produto, recomendo!" não converte. A citação precisa ter verbo de resultado + número específico + contexto de dor resolvida.
2. **Foto tipo stock:** pessoas genéricas sorrindo com headset matam credibilidade. Prefira foto real com cenário de escritório/clínica coerente.
3. **Métrica sem contexto temporal:** "3x mais leads" sem "em 6 meses" soa inflado. Sempre ancorar no tempo.
