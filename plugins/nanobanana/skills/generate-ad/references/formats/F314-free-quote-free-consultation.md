---
id: F314
template_version: 2.0
name: Free Quote / Free Consultation
category: Local Services
subcategory: Lead Gen — Service Business
industry: multi
ad_type: static
angles: [zero-risco, lead-gen, autoridade-profissional, first-step]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [lead-gen, agendamento, reform-home-services, health-consultation]
avoid_for: [e-commerce-dtc, hot-audience-ready-to-buy, brand-awareness-puro]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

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
    - { id: taboola_feed_thumbnail, name: "Taboola Feed",        aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_feed_square,    name: "Taboola Feed Square", aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: yt_masthead,            reason: "16:9 — hierarquia de oferta vertical quebra" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para checklist + CTA" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — texto de benefícios perde leitura" }
---

# Free Quote / Free Consultation

Anúncio estático de geração de lead via oferta de orçamento ou consulta gratuita. Destaca a palavra "GRÁTIS" em tipografia dominante, lista 2-4 benefícios e direciona para formulário, WhatsApp ou agendamento. Usar para serviços de reforma, advocacia, arquitetura, clínicas, consultoria, seguros.

## Psicologia

- **Redução de Risco Zero:** "grátis" remove a primeira barreira de custo — o cérebro trata o orçamento como informação útil, não como venda.
- **Autoridade Profissional:** o fato de oferecer avaliação sem cobrar sinaliza que o profissional está confiante no próprio valor e ganha por volume, não por consulta.

## Visual DNA

**Paleta (uso exato):**
- Fundo: verde confiança (#065F46 → #10B981) ou azul corporativo (#1E3A8A → #3B82F6)
- Destaque "GRÁTIS": amarelo alerta (#FBBF24) ou branco (#FFFFFF)
- Texto principal: branco (#FFFFFF)
- Check marks: verde claro (#34D399) ou branco
- CTA: cor contrastante pop (#DC2626 vermelho ou #F59E0B laranja)
- Acento secundário: cinza claro (#E5E7EB)

**Tipografia:**
- "GRÁTIS": sans-serif display ultra-bold condensed (Bebas Neue, Anton) — 140px+
- Headline do serviço: Montserrat Bold caixa alta
- Benefícios: Inter Medium
- CTA: Inter SemiBold caixa alta

**Iluminação do produto:** se houver foto do profissional, iluminação soft frontal com rim light — aparência de retrato corporativo, não stock. Drop shadow sob o profissional a 45° blur 25px opacidade 25%.

**Fundo:** sólido ou gradiente suave. Adicionar 4% noise para evitar banding. Pode ter elementos abstratos (círculos semi-transparentes) em 10% opacidade.

**Saturação:** média-alta nos elementos principais, fundo baixa saturação para dar destaque ao CTA e ao "GRÁTIS".

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10-20%: Headline "{SERVICE_TYPE} COM\nAVALIAÇÃO GRÁTIS"
2. 22-45%: Palavra "GRÁTIS" em escala massiva, amarela, ocupando 30% da altura
3. 45-70%: Lista vertical de 3-4 benefícios com check marks verdes
4. 70-82%: Foto do profissional à direita ou ilustração de serviço (opcional)
5. 82-90%: Linha de confirmação "SEM COMPROMISSO • RESPOSTA EM 24H"
6. Base: CTA "SOLICITAR ORÇAMENTO" ou "AGENDAR CONSULTA"
7. Top-right selo opcional "+1.200 ATENDIMENTOS"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: 250px topo e base
- Top 10-22%: Headline em 2 linhas
- 22-45%: "GRÁTIS" massivo centralizado
- 45-72%: Benefícios em lista vertical com check marks
- 72-82%: Linha de "sem compromisso"
- 82-92%: CTA full-width
- 92-100%: Selo de social proof

**16:9 (Taboola / banner wide):** SUPORTADO. Layout com "GRÁTIS" massivo à esquerda (50%), lista de benefícios + CTA à direita (50%). Funciona bem em Taboola native e banners de lead-gen.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a free consultation lead-gen static ad in {ASPECT_RATIO} aspect ratio for {BUSINESS_NAME}.

COMPOSITION (horizontal layout):
- Background: solid or gradient fill in {BRAND_COLOR} (default deep green #065F46 to brighter green #10B981) with 4% film grain and subtle semi-transparent circles at 10% opacity for depth, no banding
- Top-center (10-20% height): headline "{SERVICE_HEADLINE}" in white Montserrat Bold uppercase, 1-2 lines, solid flat white
- Middle-upper (22-45%): massive word "GRÁTIS" (or "FREE") in yellow #FBBF24 Bebas Neue ultra-bold uppercase, occupying 30% of image height, centered, slight 4-degree rotation for energy
- Middle-lower (45-70%): vertical list of {BENEFIT_COUNT} benefits, each with a solid white check circle icon containing a green check mark, and text "{BENEFIT_LINE_N}" in white Inter Medium, left-aligned, consistent spacing
- Right side (optional 50-80%): professional portrait of {PROFESSIONAL_DESCRIPTION} in soft front lighting with subtle rim light, cropped at shoulder, drop shadow at 45 degrees blur 25px 25% opacity, corporate warm aesthetic
- Lower area (72-82%): tagline strip "{REASSURANCE_LINE}" in white Inter Regular uppercase with 1px letter-spacing, on semi-transparent black strip
- Bottom center (85-95%): large rectangular CTA button with rounded 12px corners, {CTA_COLOR} fill (red #DC2626 or orange #F59E0B for pop), white bold uppercase text "{CTA_TEXT}"
- Top-right corner: small pill badge with text "{SOCIAL_PROOF_BADGE}" in white on semi-transparent dark

STYLE:
- Professional service aesthetic, trustworthy corporate, never stock-photo generic
- All text uses solid flat colors with correct spelling mandatory
- Only the professional portrait has photographic lighting — UI elements flat
- High contrast between "GRÁTIS" and green background
- Mobile-first legibility, scroll-stopping at thumbnail
- Warm human feel despite corporate palette
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Word "GRÁTIS"
2. Service headline
3. CTA
4. Benefit list (first 2 items)
5. Professional portrait (can be cropped)
6. Reassurance line
7. Social proof badge

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-22%): Headline centered
- Upper-middle (22-48%): "GRÁTIS" massive centered
- Middle (48-72%): Benefits stacked vertically with check marks
- Lower-middle (72-82%): Reassurance line
- 82-92%: Full-width CTA button
- Professional portrait: small circular avatar beside headline, not full-right block

Everything else (palette, typography) identical to base.
```

### Override 16:9 (Taboola / banner wide)

```
Replace COMPOSITION with horizontal split layout:
- Left 50%: "GRÁTIS" massive centered vertically, slightly rotated
- Right 50% stack: top headline, middle benefits list with checks, bottom CTA
- Professional portrait: small top-right corner, not dominant

Palette and typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BUSINESS_NAME` | sim | — | `"Escritório Silva Advocacia"` |
| `SERVICE_TYPE` | sim | — | `"arquitetura"` / `"advocacia"` / `"nutrição"` / `"reforma"` |
| `PRODUCT_CATEGORY` | sim | `"professional-service"` | `"professional-service"` / `"home-service"` / `"health-consult"` |
| `PRODUCT_STYLE` | sim | `"trust-corporate"` | `"trust-corporate"` / `"warm-approachable"` / `"premium-minimal"` |
| `SERVICE_HEADLINE` | sim | — | `"REFORMA DO SEU APÊ\nCOM ORÇAMENTO GRÁTIS"` |
| `BENEFIT_COUNT` | sim | `"3"` | `"3"` or `"4"` |
| `BENEFIT_LINE_1` | sim | — | `"Resposta em até 24h"` |
| `BENEFIT_LINE_2` | sim | — | `"Visita técnica incluída"` |
| `BENEFIT_LINE_3` | sim | — | `"Sem compromisso de contratar"` |
| `BENEFIT_LINE_4` | não | — | `"Equipe com 10+ anos de experiência"` |
| `PROFESSIONAL_DESCRIPTION` | não | — | `"middle-aged woman architect with glasses, friendly smile, blazer"` |
| `REASSURANCE_LINE` | sim | `"SEM COMPROMISSO • RESPOSTA EM 24H"` | `"100% GRATUITO E SEM COMPROMISSO"` |
| `SOCIAL_PROOF_BADGE` | não | — | `"+1.200 CLIENTES ATENDIDOS"` |
| `BRAND_COLOR` | não | `"#065F46"` | `"#1E3A8A"` / `"#065F46"` |
| `CTA_TEXT` | sim | `"SOLICITAR ORÇAMENTO"` | `"AGENDAR CONSULTA"` / `"FALAR NO WHATSAPP"` |
| `CTA_COLOR` | não | `"#DC2626"` | `"#DC2626"` / `"#F59E0B"` |
| `TONE` | sim | `"trust-corporate"` | `"trust-corporate"` / `"warm-approachable"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (zero risco):**
```
Você não precisa saber qual suplemento tomar. Esse é o trabalho da gente.

Na avaliação nutricional gratuita da Douravita, uma especialista em saúde 55+ analisa seu caso e indica o que faz sentido pro seu corpo — sem empurrar produto.

Agende aqui. Resposta em 24h.
```

**Primary Text — Variação B (autoridade + quantidade):**
```
Mais de 5.000 pessoas acima dos 55 já passaram pela nossa avaliação nutricional grátis.

A maioria descobre que tomava suplemento errado — ou de menos, ou demais. 

Agende sua conversa gratuita com quem entende de envelhecer bem.
```

**Primary Text — Variação C (direta):**
```
15 minutos. Grátis. Com uma nutricionista especializada em 55+.

É o suficiente pra você entender se sua suplementação atual faz sentido ou se tá só jogando dinheiro fora.
```

**Título do anúncio (headline):**
- A: `Consulta nutricional grátis`
- B: `Agende sua avaliação 55+`
- C: `Especialista em saúde 55+ — grátis`

## Variações A/B do Formato

1. **V1 — Só texto / sem foto:** remover retrato profissional, amplificar "GRÁTIS" e os benefícios. Mais limpo, funciona melhor quando o profissional ainda não tem foto profissional.
2. **V2 — Depoimento curto:** substituir linha de reassurance por testemunho breve de cliente ("Agendei e resolvi em 20min — Maria, 58"). Aumenta social proof mas pode reduzir clareza da oferta.
3. **V3 — Comparativo preço:** adicionar "Consulta particular: R$ 300 | Aqui: R$ 0". Intensifica ancoragem de valor, ideal para serviços onde o público não sabe o preço de mercado.

## Compliance (BR)

- **CDC Art. 37:** se declarar "grátis", precisa ser gratuito sem obrigação futura — não criar pegadinha de "grátis até o 2º atendimento".
- **Profissões regulamentadas:** advocacia (OAB), medicina (CFM), nutrição (CFN), arquitetura (CAU) têm regras sobre publicidade — incluir número de registro no link e evitar promessa de resultado.
- **Meta Ads:** categoria de serviço precisa ser declarada no Business Manager; alguns serviços de saúde exigem verificação extra.

## Export Specs

- Formato: JPG 90% (melhor pra retratos) ou PNG se composição 100% vetorial
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F314-{negocio-slug}-{servico}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Não incluir no prompt — overlay via Figma/Canva:
- Seta/ícone do CTA
- Ícone do WhatsApp (se CTA for WhatsApp)
- Logo da marca em miniatura
- Número de registro profissional (OAB, CRN, CREA)
- Disclaimer legal "*sem compromisso de contratação"
- URL/deep link do formulário

## Erros Comuns

1. **"GRÁTIS" pequeno demais:** se a palavra não ocupa ≥25% da altura, o gatilho psicológico não dispara. É a palavra mais importante do anúncio — dimensione pra liderar.
2. **Benefícios vagos:** "atendimento de qualidade" não converte. Benefícios precisam ser específicos ("resposta em 24h", "visita técnica inclusa", "especialista em X").
3. **CTA de baixo compromisso ("Saiba mais"):** essa é a pior escolha — se a oferta é grátis, o CTA precisa ser agressivo: "Agendar Agora", "Solicitar Orçamento", "Falar no WhatsApp".
