---
id: F484
template_version: 2.0
name: Matching Gift / Double Your Impact
category: Nonprofit & Social Impact
subcategory: Matching Campaign
industry: multi
ad_type: static
angles: [multiplicador, urgencia, oportunidade, matching]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [giving-tuesday, year-end-giving, urgency-fundraising, corporate-match]
avoid_for: [cold-audience, ecom-transacional, b2b-enterprise-tecnico]
event_tags: [giving-tuesday, year-end, matching-campaign, limited-time]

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
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — visual de multiplicador é promocional, viola editorial" }
    - { id: taboola_feed_square,    reason: "Native — CTA agressivo no criativo é reprovado" }
    - { id: taboola_midarticle,     reason: "Native — urgência de matching não combina com leitura" }
    - { id: yt_masthead,            reason: "16:9 não comporta fórmula vertical 1+1=2" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço pra matching + CTA" }
    - { id: gdn_mobile_banner,      reason: "320x50 — estreito" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — matching math pixela" }
---

# Matching Gift / Double Your Impact

Anúncio estático que anuncia campanha de matching — toda doação é dobrada por um patrocinador corporativo ou fundo, por tempo limitado. Combina multiplicador visual ("R$ 50 vira R$ 100"), selo do patrocinador e urgência temporal. Altíssima conversão em giving-tuesday e year-end.

## Psicologia

- **Multiplicador percebido:** efeito de "free lunch" — o cérebro processa doação dobrada como oportunidade única, reduzindo hesitação.
- **Urgência ancorada em escassez real:** prazo do matching cria gatilho legítimo de ação imediata (não é urgência fabricada).

## Visual DNA

**Paleta (uso exato):**
- Fundo: cor saturada da causa com contraste alto (roxo #7C3AED, vermelho #DC2626, ou azul-royal #1D4ED8)
- Texto multiplicador: amarelo #FBBF24 ou branco
- Selo patrocinador: branco com borda fina
- CTA: amarelo #FBBF24 sobre fundo escuro, ou preto #000000 em fundo claro

**Tipografia:**
- Fórmula "R$ 50 = R$ 100": Montserrat Black monospace 44-56pt
- Headline: Montserrat Bold 32-40pt
- Body: Inter Regular 18-22pt
- CTA: Inter SemiBold 20-24pt
- Selo sponsor: Inter SemiBold

**Iluminação:** formato flat-design majoritário. Se houver ilustração (mãos, símbolo ×2), stroke flat 3px. Se houver hero humano, golden hour documentary como F483.

**Fundo:** cor sólida + 3% noise. Opcional: overlay sutil de ícone ×2 gigante 5% opacity atrás da fórmula.

**Saturação:** fundo saturado, fórmula em destaque máximo, selo sponsor em branco limpo.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 12%: selo "MATCHING ATIVO ATÉ {DEADLINE}" em faixa
2. Centro-esquerda: fórmula visual grande "R$ 50 → R$ 100" com seta ou símbolo ×2
3. Centro-direita: headline 1-2 linhas + nome do patrocinador ("Patrocinado por {SPONSOR}")
4. Abaixo: micro-frase "Cada real doado vira dois"
5. CTA retangular na base "DOAR E DOBRAR"
6. Micro-footer: logo organização + logo sponsor lado a lado

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px, bottom 250px
- 12-22%: Selo "MATCHING ATÉ {DEADLINE}" centralizado
- 22-55%: Fórmula "R$ 50 = R$ 100" GIGANTE centralizada com símbolo ×2 grande
- 55-72%: Headline + nome do sponsor
- 72-85%: Micro-frase de explicação
- 85-92%: CTA full-width

**16:9:** NÃO SUPORTADO. A fórmula perde força em wide — melhor split em F488 (transparency wide) para horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Matching Gift / Double Your Impact ad in {ASPECT_RATIO} aspect ratio for {ORGANIZATION_NAME}.

COMPOSITION (horizontal layout):
- Background: solid saturated {CAUSE_COLOR} (royal purple #7C3AED, deep red #DC2626, or royal blue #1D4ED8) with subtle 3% film grain, optional 5% opacity faded "×2" giant symbol behind the formula, no banding
- Top banner (8-15%): narrow white rectangle or yellow accent bar with bold dark text "MATCHING ATIVO ATÉ {DEADLINE}", uppercase, Inter SemiBold
- Left-center (50% width): large visual formula "{CURRENCY_SYMBOL}{YOUR_AMOUNT} → {CURRENCY_SYMBOL}{MATCHED_AMOUNT}" in Montserrat Black monospace numerals, saturated yellow #FBBF24 numbers, bright white arrow or multiplication symbol in the middle, occupying ~40% of image height
- Right-center: headline "{HEADLINE}" in white bold Montserrat 1-2 lines + sponsor attribution "Patrocinado por {SPONSOR_NAME}" in smaller Inter SemiBold white
- Below center: explanatory line "Cada real vira dois até {DEADLINE}" in Inter Regular white 18-22pt
- Bottom center: full-width rectangular CTA button in solid yellow #FBBF24 with bold dark text "{CTA_TEXT}" in Inter SemiBold, clean typography only, no icons inside button
- Tiny footer: organization logo text + "em parceria com {SPONSOR_NAME}" in small white at 80% opacity

STYLE:
- Energetic campaign design with mathematical clarity, momentum feeling
- All text elements use solid flat colors with correct spelling mandatory
- Flat graphic design — no photography unless explicitly requested
- Urgent but legitimate — the multiplier is real, not manipulative
- Scroll-stopping via formula math + time pressure
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Matching formula
2. Deadline banner
3. CTA
4. Headline
5. Sponsor name
6. Footer (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- 12-22%: Deadline banner "MATCHING ATÉ {DEADLINE}" centered
- 22-55%: Formula "{CURRENCY_SYMBOL}{YOUR_AMOUNT} → {CURRENCY_SYMBOL}{MATCHED_AMOUNT}" centered, yellow Montserrat Black numerals, very large with bold arrow or ×2 symbol between numbers
- 55-72%: Headline "{HEADLINE}" centered + sponsor name below
- 72-85%: Explanatory line centered
- 85-92%: Full-width yellow CTA button "{CTA_TEXT}"

Everything else (style, palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `ORGANIZATION_NAME` | sim | — | `"Instituto Douravita"` |
| `SPONSOR_NAME` | sim | — | `"Fundação Bradesco"` |
| `YOUR_AMOUNT` | sim | — | `"50"` |
| `MATCHED_AMOUNT` | sim | — | `"100"` |
| `CURRENCY_SYMBOL` | sim | `"R$"` | `"R$"` / `"$"` |
| `DEADLINE` | sim | — | `"31/12"` / `"domingo"` / `"fim do mês"` |
| `HEADLINE` | sim | — | `"SUA DOAÇÃO VALE\nO DOBRO ATÉ 31/12"` |
| `CAUSE_COLOR` | sim | `"#7C3AED"` | `"#7C3AED"` / `"#DC2626"` / `"#1D4ED8"` |
| `TONE` | sim | `"urgent-legitimate"` | `"urgent-legitimate"` / `"celebratory"` / `"institutional"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"DOAR E DOBRAR"` | `"DOBRAR MEU IMPACTO"` / `"DOAR AGORA"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-cause"` | `"nonprofit-cause"` |
| `PRODUCT_STYLE` | sim | `"campaign"` | `"campaign"` / `"editorial"` / `"corporate"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (fórmula direta):**
```
Até 31/12, toda doação para o Instituto Douravita é DOBRADA pela Fundação Bradesco.

R$ 50 vira R$ 100. R$ 100 vira R$ 200.

É a hora certa de dobrar o impacto da sua generosidade.
```

**Primary Text — Variação B (narrativa):**
```
A Fundação Bradesco topou bancar matching: cada real doado ao Instituto Douravita, eles colocam outro real.

Mas é só até 31/12. Depois volta ao normal.

Se você ia doar em janeiro, dobra hoje.
```

**Primary Text — Variação C (urgência + prova social):**
```
Doadores já destravaram R$ 40 mil em matching até agora — faltam R$ 60 mil pra fechar o teto da Fundação.

Cada R$ que você doa vira R$ 2. Até 31/12 só.

Pra entrar no matching: link na bio.
```

**Título do anúncio (headline):**
- A: `Sua doação vale o dobro até 31/12`
- B: `Matching Bradesco ativo`
- C: `Dobre seu impacto`

## Variações A/B do Formato

1. **V1 — Ícone ×2 dominante:** substitui fórmula numérica por símbolo "×2" gigante centralizado, com legenda curta abaixo. Mais simbólico, menos matemático.
2. **V2 — Contador ao vivo:** adiciona mini-barra "R$ 40.000 / R$ 100.000 matching usados" embaixo da fórmula. Prova social + escassez real.
3. **V3 — Fundo branco corporate:** fundo branco, fórmula em cor do sponsor, selo corporate destacado. Para audiências B2B de CSR.

## Compliance (BR)

- **CDC + LGPD:** matching deve ser real e auditável — contrato com patrocinador anexado em transparência. Se falso, configura propaganda enganosa e crime contra consumidor.
- **Meta Ads:** "sua doação é dobrada" exige página categorizada como Non-Profit com CNPJ OSCIP/OS. Posts sem comprovação são reprovados.
- **Produto saúde (Instituto Douravita):** matching para causa de informação/educação é ok; matching não pode ser vinculado a compra de suplemento (mistura cause-marketing com venda vira promoção regulada).

## Export Specs

- Formato: PNG (preserva nitidez da fórmula) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F484-{org-slug}-matching-{sponsor}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Logo do sponsor em alta resolução
- Ícone/seta dentro do botão CTA
- QR code para página de matching
- Termos de matching em fonte pequena ("até R$ 100k total")
- URL / short link
- CNPJ + selo de transparência

## Erros Comuns

1. **Sem prazo:** matching sem deadline não gera urgência. Sempre incluir data visível no topo.
2. **Sponsor genérico:** "um patrocinador" não ancora. Nome da marca visível é prova social crucial.
3. **Fórmula invertida:** "R$ 100 → R$ 50" é visualmente ilegível. Sempre pequeno → grande, esquerda → direita.
