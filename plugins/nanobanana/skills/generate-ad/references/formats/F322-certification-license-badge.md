---
id: F322
template_version: 2.0
name: Certification / License Badge
category: Local Services
subcategory: Trust & Authority
industry: multi
ad_type: static
angles: [autoridade, credibilidade, prova-social, confianca]
funnel_stages: [mofu, bofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [lead-gen, conversao-direta, brand-awareness, trust-building]
avoid_for: [premium-luxo-fashion, impulse-commerce, joke-brand]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "16:9 comprime emblemas — selos ficam ilegíveis" }
    - { id: gdn_leaderboard,        reason: "728x90 — selos não reduzem mantendo detalhe" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para selo + headline" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: yt_masthead,            reason: "Wide 16:9 exige reflow — usar F328 para horizontal" }
    - { id: fb_right_column,        reason: "Low-res desktop — texturas de selo viram borrão" }
---

# Certification / License Badge

Anúncio estático que exibe credenciais profissionais (CREA, CRM, OAB, ABNT, CRN, ISO) como elemento hero da composição — reforça autoridade regulada e reduz desconfiança em nichos onde a compra envolve risco percebido (saúde, jurídico, engenharia, finanças).

## Psicologia

- **Autoridade institucional:** o selo oficial funciona como heurística de confiança pré-racional — o cérebro transfere credibilidade do órgão regulador para a marca.
- **Redução de risco:** mostra ao prospect que o profissional está sob fiscalização formal, reduzindo a sensação de estar entregando dinheiro a um desconhecido.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco quase-off (#F8F9FA) com leve gradiente radial para cinza claro (#E9ECEF)
- Texto principal: azul naval (#1A1A2E)
- Selo (stamp): dourado metálico (#C9A227) com traço #8A6F17 ou azul institucional #16213E
- Acento / CTA: vermelho confiança (#E94560) ou verde aprovação (#16A34A)
- Detalhes de linha: cinza médio (#9CA3AF)

**Tipografia:**
- Número do registro: Roboto Mono Bold (monospace transmite "documento oficial")
- Headline: Montserrat Bold caixa alta
- Body: Open Sans Regular
- Nome da instituição no selo: Playfair Display Bold (serifa transmite tradição)

**Iluminação:** key light soft a 45° topo-direita, simulando luz ambiente de escritório. Selo com relief emboss — highlight sutil na borda superior e shadow interna na borda inferior para transmitir profundidade de carimbo real.

**Shadow do selo:** ângulo 135°, blur 8px, preto 20% opacidade — deve parecer colado no papel, não flutuando.

**Fundo:** textura sutil de papel (3% noise) para sugerir documento impresso.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Headline top (15% altura): "PROFISSIONAL CERTIFICADO" ou equivalente, Montserrat Bold
2. Selo circular grande centro-esquerda (ocupa 35% largura) com nome da instituição orbitando a borda
3. Centro-direita: dados do profissional — nome, número de registro, especialidade
4. Subheadline abaixo do bloco central (1-2 linhas)
5. Bottom: CTA retangular + microcopy "Consulte o registro em [site-orgao]"

**9:16 (vertical — ig_stories, fb_stories):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: Headline centralizado
- 25-55%: Selo circular gigante centralizado (50% largura)
- 55-75%: Dados do profissional empilhados, center-aligned
- 75-88%: CTA full-width
- 88-95%: Microcopy de validação

**16:9:** NÃO SUPORTADO. A hierarquia circular do selo quebra em wide. Usar F328 (Multi-Location / Franchise Card) adaptado, ou banner horizontal dedicado.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a professional Certification Badge ad in {ASPECT_RATIO} aspect ratio for {PROFESSIONAL_NAME}.

COMPOSITION (horizontal document-style layout):
- Background: off-white #F8F9FA paper texture with subtle 3% grain and soft radial gradient to light gray #E9ECEF at edges
- Top 15% area: headline "{HEADLINE}" in navy blue #1A1A2E, Montserrat Bold uppercase, centered
- Center-left (35% width): large circular official seal in metallic gold #C9A227, embossed relief effect with soft highlight on top edge and inner shadow on bottom edge, institution name "{INSTITUTION_NAME}" in Playfair Display around the outer ring, central monogram or shield with registration number "{REGISTRATION_NUMBER}", seal shadow at 135 degrees 8px blur 20% opacity
- Center-right: professional data block — name "{PROFESSIONAL_NAME}" in navy bold, specialty "{SPECIALTY}" below in gray, registration line "Reg. {INSTITUTION_ACRONYM} {REGISTRATION_NUMBER}" in Roboto Mono
- Subheadline (below center): "{SUBHEADLINE}" in Open Sans 60% size, single line
- Bottom: rectangular CTA button in {CTA_COLOR} with white bold text "{CTA_TEXT}"
- Below CTA: microcopy "Verifique em {VERIFICATION_URL_TEXT}" in 9pt gray

STYLE:
- Clean institutional editorial design, conveys regulated authority and trust
- Solid flat colors for text, photographic relief only on the seal
- Correct spelling mandatory, all numbers and acronyms crisp and legible
- Professional document aesthetic, not marketing-aggressive
- Scroll-stopping via visual weight of the seal, not via color saturation
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Official seal with registration number
2. Professional name
3. Headline
4. CTA
5. Microcopy verification line

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Headline centered, navy bold uppercase
- Middle-upper (25-55%): Large circular seal centered, 50% of canvas width, embossed gold, institution ring intact
- Middle-lower (55-75%): Professional name, specialty, and registration stacked vertically center-aligned
- Lower (75-88%): CTA button full width
- Bottom (88-95%): Microcopy verification line

Everything else (style, palette, lighting, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PROFESSIONAL_NAME` | sim | — | `"Dr. Ricardo Mendes"` |
| `INSTITUTION_NAME` | sim | — | `"Conselho Regional de Medicina"` |
| `INSTITUTION_ACRONYM` | sim | — | `"CRM-SP"` |
| `REGISTRATION_NUMBER` | sim | — | `"123.456"` |
| `SPECIALTY` | sim | — | `"Medicina Esportiva"` |
| `HEADLINE` | sim | — | `"PROFISSIONAL CERTIFICADO"` |
| `SUBHEADLINE` | sim | — | `"Atendimento regulamentado pelo conselho"` |
| `PRODUCT_CATEGORY` | sim | — | `"medical-service"` (legal/engineering/nutrition/accounting) |
| `PRODUCT_STYLE` | sim | `"institutional"` | `"institutional"` / `"modern-pro"` / `"classic"` |
| `CTA_COLOR` | sim | `"#E94560"` | `"#16A34A"` / `"#1A1A2E"` |
| `CTA_TEXT` | não | `"AGENDAR CONSULTA"` | `"FALAR COM ESPECIALISTA"` |
| `VERIFICATION_URL_TEXT` | sim | — | `"portal.cfm.org.br"` |
| `TONE` | sim | `"institutional"` | `"institutional"` / `"confident"` / `"calm-authority"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoridade pura):**
```
Sua saúde nas mãos de quem a lei reconhece.

A Dra. Marina Oliveira é registrada no CRN-3 sob nº 45.812 — você pode consultar agora no site do conselho.

Toda formulação Douravita passa pela avaliação dela antes de chegar em você.

Agende uma avaliação sem custo.
```

**Primary Text — Variação B (redução de risco):**
```
Antes de confiar em qualquer suplemento, pergunte: quem assina?

No nosso caso, é uma nutricionista com registro ativo no CRN-3, 12 anos de clínica e especialização em longevidade.

Registro público. Você pode conferir.
```

**Primary Text — Variação C (direta):**
```
CRN-3 45.812. Esse é o número que garante que seu protocolo foi desenhado por quem é da área.

Clique e agende sua avaliação nutricional.
```

**Título do anúncio (headline):**
- A: `Nutricionista CRN-3 45.812`
- B: `Sua saúde regulada por conselho`
- C: `Profissional certificado`

## Variações A/B do Formato

1. **V1 — Document Scan:** fundo simula folha A4 com dobra sutil e leve amarelado de papel envelhecido. Transmite "certidão física digitalizada". Ideal para nichos jurídicos/contábeis.
2. **V2 — Dark Executive:** inverte paleta — fundo azul naval #0F172A, selo dourado mantido, texto branco. Percebido como "premium corporate". Use para consultoria B2B ou profissional liberal high-ticket.
3. **V3 — Dual Seal:** dois selos lado-a-lado (ex: CRN + certificação internacional). Reforça stacking de credenciais para nichos competitivos.

## Compliance (BR)

- **CDC Art. 37:** não pode falsificar ou alterar número de registro — fraude. Sempre usar registro real, verificável publicamente.
- **Conselhos profissionais (CFM, CRN, OAB, CREA):** cada conselho tem código de ética próprio sobre publicidade. Medicina e Odontologia proíbem "antes/depois" e promessas de resultado — manter headline factual ("Profissional certificado", não "O melhor do Brasil").
- **Meta Ads:** anúncios de serviço de saúde passam por review manual — incluir número de registro na imagem reduz rejeição.

## Export Specs

- Formato: PNG (selo precisa de bordas nítidas) ou JPG 95% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F322-{profissional-slug}-{conselho}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicionar em overlay via Figma/Canva:
- Logo oficial vetorizado do conselho (modelo inventa detalhes)
- QR code para verificação direta no portal do conselho
- Logo da marca em rodapé
- Termos legais e disclaimer profissional
- URL completa do registro
- Selos adicionais regulatórios (ANVISA, ABNT)

## Erros Comuns

1. **Número de registro inventado:** além de fraude, inspeções automatizadas do Meta cruzam nomes com bases públicas — reprovação + restrição de conta.
2. **Selo decorativo sem instituição reconhecida:** um "selo de qualidade" genérico não ativa o gatilho — precisa ser órgão com autoridade formal (CRM, CRN, ISO, INMETRO).
3. **Headline promocional em cima de selo institucional:** misturar "50% OFF" com CRM quebra a gramática visual de autoridade — esse formato é BOFU de confiança, não de desconto.
