---
id: F444
template_version: 2.0
name: Ambassador / Affiliate Program
category: Community & Partnerships
subcategory: Recruitment & Affiliate
industry: multi
ad_type: static
audience_temp: [warm, hot]
angles: [oportunidade, comunidade, renda-extra, pertencimento]
funnel_stages: [tofu, mofu]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [lead-gen, community-building, brand-advocacy, creator-recruitment]
avoid_for: [conversao-direta, cold-audience, premium-luxo, b2b-enterprise]
event_tags: [program-launch, recruitment-wave, creator-invite]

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
    - { id: taboola_feed_thumbnail, reason: "Native — recrutamento agressivo viola tom editorial" }
    - { id: taboola_feed_square,    reason: "Native — percepção de MLM/pirâmide" }
    - { id: taboola_midarticle,     reason: "Native — CTA promocional reprova" }
    - { id: yt_masthead,            reason: "16:9 — formato vertical do creator-group quebra" }
    - { id: gdn_leaderboard,        reason: "728x90 — grid de creators não cabe" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para benefícios" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — fotos dos embaixadores ficam borradas" }
---

# Ambassador / Affiliate Program

Anúncio estático de recrutamento para programa de embaixadores/afiliados — colagem de fotos de creators reais + destaque do que a marca oferece (comissão, produto, comunidade) + CTA de aplicação. Usar para recrutar criadores, growth via UGC, construir exército de prova social.

## Psicologia

- **Pertencimento + Oportunidade:** ver rostos reais de gente "como eu" gerando renda valida que é possível e desejável.
- **Benefício tangível + status:** combinar comissão (%) + produto grátis + acesso exclusivo bate a ambiguidade típica de "programa de afiliados".

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente roxo-marinho (#1E1B4B → #312E81) ou solid cor-marca vibrante
- Texto principal: branco puro (#FFFFFF)
- Destaque/números: amarelo-gold #FACC15 para comissões
- CTA: coral #F97316 ou cor-marca com texto branco
- Accent: rosa-neon #EC4899 para micro-elementos

**Tipografia:**
- Headline ("SEJA UM EMBAIXADOR"): Montserrat Black caixa alta
- Benefícios: Inter Bold 24-28pt
- Números/comissões: fonte display (Druk ou Anton) grande
- CTA: Inter Bold

**Iluminação das fotos dos embaixadores:** estilo retrato natural, luz de janela ou soft box, tons quentes, look editorial "creator profile". Fotos circulares ou quadradas com border de 3px cor-accent.

**Fundo:** gradient solid com **4% noise** + partículas abstratas sutis (círculos leves) simbolizando "comunidade" sem distrair.

**Saturação:** fotos dos creators saturadas +10% para pop; fundo mantém tom rico mas não berrante.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline top-center ("SEJA EMBAIXADOR {BRAND_NAME}")
2. Grid/colagem de 4-6 fotos circulares de embaixadores (reais ou representativos), levemente sobrepostas, centro-esquerda
3. Bloco de 3 benefícios à direita em lista vertical com ícones (comissão/produto/comunidade)
4. Selo circular "{SLOT_TAG}" (ex: "100 vagas") top-right
5. CTA retangular base-central
6. Micro-copy de deadline abaixo do CTA

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: Headline grande
- 25-50%: Colagem de 4-6 fotos circulares em grid 2x3 ou 3x2
- 50-80%: 3 benefícios em stack vertical, cada um com ícone + label + valor
- 80-90%: CTA full-width
- 90-100%: Deadline micro-copy

**16:9:** NÃO SUPORTADO. Colagem de 4-6 fotos + benefícios verticais não cabe em wide. Usar F211 (Testimonial Wall) para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a recruitment ad for an Ambassador / Affiliate Program in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: rich gradient from deep purple #1E1B4B to indigo #312E81 with subtle 4% grain and faint abstract circular particles, no banding
- Top-center: bold headline "{HEADLINE}" in Montserrat Black uppercase white, kerning tight, 2 lines max
- Center-left (45% width): collage of {CREATOR_COUNT} circular portrait photos of diverse content creators ({CREATOR_DEMOGRAPHIC}), photographed with natural editorial window light, warm tones, each portrait bordered with a 3px {ACCENT_COLOR} ring, portraits slightly overlapping in organic cluster, each creator smiling or active
- Right (45% width): vertical stack of {BENEFIT_COUNT} benefit rows — each row has a simple flat icon on the left, Inter Bold white label (e.g. "COMISSÃO"), and a large yellow #FACC15 bold value (e.g. "ATÉ 30%")
- Top-right corner: circular coral #F97316 badge with white bold text "{SLOT_TAG}", rotated -5 degrees
- Bottom center: solid coral #F97316 rectangular CTA button with white Inter Bold text "{CTA_TEXT}"
- Below CTA: thin white 60% opacity micro-copy "{DEADLINE_LINE}"

STYLE:
- Modern creator-economy aesthetic, inclusive and aspirational, community-focused energy
- High contrast, mobile-first legibility, scroll-stopping
- All text elements use solid flat colors with correct spelling mandatory
- Only the creator portraits have photographic lighting — all UI, icons, and badges are flat
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Creator portrait collage
2. Benefit stack
3. Headline
4. Slot tag badge
5. CTA
6. Deadline micro-copy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-25%): Headline centered white Montserrat Black
- Middle-upper (25-50%): Creator photo grid (2×3 or 3×2) circular portraits with accent ring
- Middle-lower (50-80%): Benefit stack of 3 rows, each with icon + label + gold value, full-width
- Lower (80-90%): Coral CTA button full-width
- Bottom (90-95%): Deadline micro-copy

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/beauty/fashion/tech) |
| `PRODUCT_STYLE` | sim | — | `"community-premium"` (community-premium/playful/lifestyle) |
| `HEADLINE` | sim | — | `"SEJA EMBAIXADOR\nDOURAVITA"` |
| `CREATOR_COUNT` | sim | `"5"` | `"4"` / `"5"` / `"6"` |
| `CREATOR_DEMOGRAPHIC` | sim | — | `"brazilian adults 55+ active and healthy, diverse gender and ethnicity, lifestyle-focused"` |
| `BENEFIT_COUNT` | sim | `"3"` | `"3"` / `"4"` |
| `SLOT_TAG` | não | `"VAGAS LIMITADAS"` | `"100 VAGAS"` / `"PRÉ-INSCRIÇÃO"` |
| `ACCENT_COLOR` | não | `"#EC4899"` | `"#EC4899"` / `"#FACC15"` / `"#00D4FF"` |
| `CTA_TEXT` | não | `"QUERO PARTICIPAR"` | `"APLICAR AGORA"` / `"CANDIDATAR"` |
| `DEADLINE_LINE` | não | `"inscrições até 30/05"` | `"seleção mensal"` |
| `TONE` | sim | `"empowering-community"` | `"empowering-community"` / `"professional"` / `"playful"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (oportunidade direta):**
```
A Douravita está montando seu time de embaixadores 55+. 💪

Se você já toma creatina, colágeno ou magnésio e tem rede social ativa, pode ganhar:

✅ Comissão de até 30% em cada venda
✅ Kit mensal de suplementos de graça
✅ Acesso a comunidade fechada de longevidade

São 50 vagas. Inscrições até 30/05.
```

**Primary Text — Variação B (pertencimento):**
```
A gente acredita que quem vive a Douravita todo dia é quem melhor conta a Douravita.

Por isso, abrimos nosso programa de embaixadores.
Se você passou dos 55, cuida da saúde e gosta de conversar sobre longevidade — bora?

50 vagas, seleção mensal.
```

**Primary Text — Variação C (curto / curioso):**
```
Ganhe pra falar do que você já fala. 👇

Programa de Embaixadores Douravita — abre hoje.
Só até 30/05.
```

**Título do anúncio (headline):**
- A: `Seja Embaixador Douravita`
- B: `Ganhe até 30% de comissão`
- C: `50 vagas — programa de afiliados`

## Variações A/B do Formato

1. **V1 — Solo Creator Hero:** substitua a colagem por UM embaixador em foto grande (estilo "meet Maria, 62 anos"). Mais pessoal, funciona melhor para audiência warm que já conhece a marca. Reduz "diversidade aspiracional".
2. **V2 — Dashboard Income:** troque a grid de fotos por mockup de dashboard mostrando comissão real ("R$ 4.280 este mês"). Mais tangível, mas arrisca parecer get-rich-quick — usar só com números verificáveis.
3. **V3 — Timeline/Como Funciona:** troque benefícios por 3 steps visuais (1. Aplique → 2. Receba kit → 3. Ganhe). Reduz objeção de complexidade, mas perde espaço pro "quanto ganha".

## Compliance (BR)

- **CDC + Lei 7.492 (crimes financeiros):** evitar linguagem de "renda passiva garantida" ou "pirâmide" — programa de afiliado legítimo tem comissão por venda real, divulgação clara.
- **Meta Ads:** recrutamento de afiliados com promessa de dinheiro é scrutinizado — sempre mostrar "comissão por venda", nunca "ganhe R$ X/mês" sem condicional.
- **LGPD:** coleta de dados para aplicação exige consentimento + política de privacidade.
- **Produto saúde (Douravita):** embaixadores não podem fazer claim terapêutico nas suas postagens. Incluir guideline no kit.

## Export Specs

- Formato: PNG (fotos de rosto precisam de nitidez) ou JPG 92%
- Color space: sRGB
- Peso máx: 1.2 MB
- DPI: 72 (web)
- Nome do arquivo: `F444-{brand-slug}-ambassador-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Seta/ícone do botão CTA
- QR code de inscrição
- Logo da marca em miniatura (rodapé)
- Termos legais do programa ("*comissão sujeita a termos")
- URL curto do formulário
- Ícones específicos de benefícios (podem ser gerados, revisar alinhamento)

## Erros Comuns

1. **Fotos de creators que parecem stock:** destrói credibilidade. Use UGC real ou direção de arte que simule autenticidade (nada de "3 people smiling at camera" genérico).
2. **Benefício vago ("ganhe dinheiro"):** precisa número. "COMISSÃO 30%" converte 3x mais que "ganhe com a marca".
3. **Sem escassez:** programa permanente sem slot-tag vira anúncio perene ignorado. Sempre criar seleção/wave com deadline.
