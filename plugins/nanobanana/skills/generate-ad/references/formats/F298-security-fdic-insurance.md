---
id: F298
template_version: 2.0
name: Security / FDIC Insurance
category: Finance
subcategory: Trust & Security
industry: finance
ad_type: static
angles: [seguranca, autoridade, confianca, reducao-risco]
funnel_stages: [mofu, bofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conversao-direta, lead-gen, trust-building]
avoid_for: [premium-luxo, brand-awareness, cold-only]
event_tags: [banking-crisis, market-volatility]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Feed",        aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
  unsupported:
    - { id: gdn_mobile_banner,      reason: "320x50 não comporta selo + copy" }
    - { id: gdn_large_mobile,       reason: "320x100 ilegível para selos regulatórios" }
---

# Security / FDIC Insurance

Anúncio estático focado em reduzir fricção de confiança em produto financeiro via selo de garantia (FDIC, FGC no Brasil, BACEN). Usar para BOFU de fintech/bancário ou MOFU de seguros onde o medo de perder dinheiro é a objeção principal.

## Psicologia

- **Redução de risco percebido:** selo oficial + cadeado + cor institucional trava o "e se falir?" antes da dúvida aparecer.
- **Autoridade de terceiro:** sigla regulatória (FDIC/FGC) carrega credibilidade que a marca sozinha não tem.

## Visual DNA

**Paleta (uso exato):**
- Fundo: azul-institucional (#0F3D6E) ou branco (#FFFFFF) com header azul
- Selo: círculo dourado/bronze (#B8860B) ou verde-bandeira (#0F7B3A)
- Texto principal: branco (#FFFFFF) ou navy (#0F3D6E) sobre branco
- Destaque: verde confiança (#22C55E) para valor protegido
- Cinza-estrutura: #4A5568

**Tipografia:**
- Headline: Montserrat Bold 40pt caixa alta
- Valor protegido: Anton Black numérico grande
- Body: Inter Regular 18pt
- Selo: Inter Black em arco dentro do círculo

**Iluminação:** selo com leve drop shadow (blur 10px, opacity 25%) — sensação de crachá físico aplicado. Sem brilho pop: tom sóbrio, institucional.

**Fundo:** cor sólida ou gradiente muito sutil. Noise 2% para evitar banding JPEG.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed):**
1. Top-center: headline 2 linhas "{HEADLINE}" (ex.: "SEU DINHEIRO / PROTEGIDO ATÉ {COVERAGE_VALUE}")
2. Centro-esquerda: ícone cadeado simbólico ou cofre com porta entreaberta, vector style
3. Centro-direita: selo circular dourado com "{INSURANCE_ACRONYM} / INSURED" em arco + checkmark
4. Abaixo: valor protegido "{CURRENCY}{COVERAGE_VALUE}" em verde grande
5. Rodapé: CTA primária + linha institucional "Member {INSURANCE_ACRONYM}"

**9:16 (vertical — ig_stories, fb_stories):**
- Top 15%: headline
- 15-45%: ícone cadeado/cofre centralizado
- 45-70%: selo circular dominante ao centro
- 70-85%: valor protegido
- 85-100%: CTA + tag regulatória

**16:9:** SUPORTADO. Layout: headline à esquerda, selo + valor à direita, CTA no canto direito. Usado em yt_masthead e Taboola native (formato institucional aceita ambos).

## Prompt Template Nano Banana Pro

### Base (1:1 e 4:5)

```nano-banana-template
Create an institutional finance trust ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: deep navy blue #0F3D6E solid with 2% film grain, subtle geometric pattern at 4% opacity in corner
- Top-center: headline "{HEADLINE}" in white Montserrat Bold uppercase, 2 lines centered, serif-adjacent gravitas
- Center-left: vector icon of a closed padlock or open vault door with gold accents, line-art style, white and gold #B8860B
- Center-right: circular gold seal with bronze gradient, text arc reading "{INSURANCE_ACRONYM} INSURED" inside gold ring, large white checkmark at center, slight drop shadow 10px blur 25% opacity
- Just below seal area: protected value "{CURRENCY_SYMBOL}{COVERAGE_VALUE}" in confidence green #22C55E, Anton-style bold numerals
- Sub-label: "{COVERAGE_LABEL}" (e.g. "per account holder") in white small caps
- Bottom strip: CTA button in white or gold with navy text "{CTA_TEXT}"
- Under CTA: thin institutional line "Member {INSURANCE_ACRONYM} - {REGULATORY_TAG}"

STYLE:
- Institutional banking aesthetic, sober and trustworthy, no emoji no bright fluorescent colors
- Gold seal looks like a physical embossed badge
- All text solid flat, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Insurance seal
2. Headline
3. Coverage value
4. Padlock/vault icon
5. CTA
6. Regulatory tag

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 15%: Headline centered
- 15-45%: Padlock/vault icon centered and larger
- 45-70%: Circular gold seal dominant at center
- 70-85%: Protected value in green
- 85-100%: CTA + regulatory tag

Everything else (style, palette, typography) identical to base.
```

### Override 16:9 (Masthead/Taboola)

```
Replace COMPOSITION with landscape layout:
- Left 45%: Headline large + sub-headline + coverage value stacked
- Right 45%: Circular gold seal dominant + padlock icon beside
- Far right 10%: CTA button stacked with regulatory tag beneath
- Keep navy background, institutional palette
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Nubank"` / `"XP Investimentos"` |
| `PRODUCT_STYLE` | sim | `"institutional"` | `"institutional"` / `"modern-trust"` |
| `PRODUCT_CATEGORY` | sim | `"banking"` | `"banking"` / `"investment"` |
| `HEADLINE` | sim | — | `"SEU DINHEIRO\nPROTEGIDO ATÉ R$ 250.000"` |
| `INSURANCE_ACRONYM` | sim | — | `"FGC"` / `"FDIC"` |
| `COVERAGE_VALUE` | sim | — | `"250.000"` |
| `COVERAGE_LABEL` | não | `"por CPF"` | `"por instituição"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` |
| `REGULATORY_TAG` | sim | — | `"Autorizado pelo BACEN"` |
| `CTA_TEXT` | não | `"ABRIR CONTA"` | `"PROTEGER MEU DINHEIRO"` |
| `TONE` | sim | `"institutional"` | `"institutional"` / `"reassuring"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (reasseguramento):**
```
Seu dinheiro está seguro. Literalmente garantido pelo FGC até R$ 250 mil por CPF.

Isso significa que mesmo no pior cenário possível, o que é seu continua sendo seu.

Abra sua conta em 3 minutos.
```

**Primary Text — Variação B (contexto de crise):**
```
Quando o mercado treme, quem tem garantia do FGC dorme tranquilo.

R$ 250.000 por CPF e por instituição — regra do Banco Central, não promessa de marketing.
```

**Primary Text — Variação C (direta):**
```
FGC até R$ 250 mil. Autorizado pelo BACEN. Fim.

Nada de letra miúda. Abra sua conta hoje.
```

**Título do anúncio (headline):**
- A: `Protegido pelo FGC`
- B: `R$ 250 mil garantidos`
- C: `Segurança do Banco Central`

## Variações A/B do Formato

1. **V1 — Selo Central Dominante:** elimina ícone de cadeado, selo circular cresce 50% e ocupa centro puro. CTR geralmente maior em audiência cold.
2. **V2 — Dois Selos:** mostra FGC + selo extra (BACEN, ABECS). Mais denso mas reforça autoridade dupla.
3. **V3 — Background Branco:** fundo branco com header navy + selo em verde-bandeira em vez de dourado. Feel mais moderno, menos "banco tradicional".

## Compliance (BR)

- **BACEN Res. 4.658:** qualquer menção a FGC deve incluir cobertura exata ("até R$ 250.000 por CPF por conglomerado") em pós-processamento como fine print.
- **Meta Ads:** categoria "Serviços financeiros" exige verificação de conta + disclosure de endereço comercial no ad account.
- **CDC Art. 37:** uso de sigla regulatória (FGC) só é permitido se a instituição for efetivamente associada — sem isso é propaganda enganosa.

## Export Specs

- Formato: PNG (preferido — selos têm detalhes finos) ou JPG 92%, arquivos <1MB
- Color space: sRGB
- DPI: 72
- Nome do arquivo: `F298-{brand-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicionar em overlay via Figma/Canva:
- Selo oficial vetorial do FGC/FDIC (arquivo oficial, não gerado)
- Logo do BACEN em alta resolução
- Fine print legal completo ("Cobertura limitada...")
- URL + código ISIN quando aplicável
- Logo da marca em tamanho correto

## Erros Comuns

1. **Selo mal-renderizado:** tipografia em arco dentro de círculo falha em ~40% das gerações. Sempre substituir por vetor oficial no pós.
2. **Headline vaga ("dinheiro seguro"):** precisa do valor exato ancorado ("até R$ 250.000") — sem número a credibilidade cai 60%.
3. **Palette saturada:** cores vibrantes quebram o código visual institucional; audiência cold associa com golpe.
