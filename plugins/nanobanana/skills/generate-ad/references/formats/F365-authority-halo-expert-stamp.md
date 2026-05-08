---
id: F365
template_version: 2.0
name: Authority Halo / Expert Stamp
category: Cognitive Triggers & Psychology
subcategory: Authority & Credentialing
industry: multi
ad_type: static
angles:
- autoridade
- credibilidade
- endosso-especialista
- selo-institucional
funnel_stages:
- mofu
- bofu
funnel_stage_primary: mofu
audience_temp:
- cold
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- trust-building
- high-ticket
- health-finance
avoid_for:
- cold-cheap-impulso
- playful-brands
- young-audience
event_tags:
- launch
- credentialing-campaign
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
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_feed_thumbnail
    name: Taboola Feed Thumbnail
    aspect: '16:9'
    pixels: 1200x628
  - id: taboola_midarticle
    name: Taboola Mid-Article
    aspect: '16:9'
    pixels: 1200x628
  - id: yt_masthead
    name: YouTube Masthead
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 — retrato do especialista + selo não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_marketplace
    reason: Marketplace é retail — endosso de especialista soa fora de contexto
  - id: fb_right_column
    reason: Low-res — rosto + selo ficam embaralhados
template_color_defaults:
  BG_PRIMARY: '#F5F1E8'
  BG_SECONDARY: '#FAFAFA'
  BG_SECONDARY_2: '#1E3A8A'
  BG_SECONDARY_3: '#D4AF37'
  BADGE_BG: '#D4AF37'
  ACCENT: '#111827'
  TEXT_MUTED: '#4B5563'
  CTA_BG: '#000000'
  CTA_TEXT: '#1E3A8A'
---

# Authority Halo / Expert Stamp

Anúncio estático que transfere autoridade de um especialista/instituição para o produto — retrato profissional, credencial abaixo do nome, selo institucional, quote curto. Usar para produtos onde risco percebido é alto (saúde, finanças, educação high-ticket) e o prospect precisa de "carimbo técnico" antes de converter.

## Psicologia

- **Halo da autoridade (Cialdini):** quando um especialista credenciado endossa, a confiança se transfere ao produto — decisão reflexa, sem análise profunda.
- **Heurística de credencial:** o cérebro usa título ("Dr.", "PhD", "CRM 12345") como atalho para competência, reduzindo custo cognitivo de avaliar o produto.

## Visual DNA

**Paleta (uso exato):**
- Fundo: bege institucional (#F5F1E8), branco editorial (#FAFAFA) ou azul navy (#1E3A8A)
- Retrato do especialista: foto profissional em alta qualidade, vestimenta clínica/formal
- Selo circular institucional: dourado (#D4AF37) ou prateado (#E5E7EB) com texto central
- Nome do especialista: preto (#111827) serif bold
- Credencial (ex.: "CRM 12345 · Cardiologista"): cinza escuro (#4B5563) Inter Medium
- Quote: preto ou branco (depende do fundo)
- CTA: preto (#000000) com texto branco OU azul navy (#1E3A8A) com branco

**Tipografia:**
- Nome do especialista: serif editorial bold (Playfair Display Bold, EB Garamond Bold)
- Credencial: Inter Medium 14-16pt letter-spacing sutil
- Quote: serif ou sans-serif em itálico médio, entre aspas tipográficas ("")
- Headline: Montserrat Bold uppercase (opcional, acima do retrato)
- CTA: Montserrat Bold
- Selo: Inter Bold uppercase letter-spacing largo

**Iluminação do especialista:** retrato com luz de estúdio profissional — key light 45° soft vindo do lado oposto ao logo/selo. Fundo desfocado (f/4 equivalente) em tom neutro. Especialista olhando levemente para a câmera (confiança) ou em ¾ (contemplativo).

**Fundo:** sólido com 3% grain. Opcional: 2 linhas finas douradas decorativas (padrão formal). Sem distração — o especialista é o herói.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Headline topo 10%: "APROVADO POR QUEM ENTENDE" (opcional)
2. Retrato do especialista ocupa 45% da largura esquerda (35-55% da altura)
3. Selo circular dourado sobreposto canto superior direito do retrato
4. Área direita (50% largura):
   - Nome do especialista em serif bold
   - Credencial 1-2 linhas cinza
   - Quote entre aspas (3-5 linhas)
   - Logo/marca institucional associada
5. CTA base 12%: "COMEÇAR COM CONFIANÇA"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: avoid top 250px and bottom 250px
- Top 10%: Headline
- 10-50%: Retrato do especialista centralizado com selo sobreposto
- 50-60%: Nome + credencial
- 60-82%: Quote centralizada
- 82-92%: CTA full-width

**16:9 (wide — yt_masthead, Taboola):** SUPORTADO. Retrato à esquerda (40%), nome + credencial + quote empilhados no centro (40%), CTA + selo à direita (20%). Ideal para campanhas institucionais premium.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an authority-endorsement ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, featuring expert {EXPERT_TYPE} endorsement.

COMPOSITION (horizontal authority layout):
- Background: solid {BACKGROUND_COLOR} ({BG_PRIMARY} institutional beige OR {BG_SECONDARY} editorial white OR {BG_SECONDARY_2} deep navy), with 3% fine noise texture, optional 2 thin decorative {BG_SECONDARY_3} lines framing the edges
- Top 8-12% area (optional): headline "{HEADLINE}" (ex: "APROVADO POR QUEM ENTENDE") in {HEADLINE_COLOR} Montserrat Bold uppercase, centered, 1 line
- Left 45% of image: professional studio portrait of {EXPERT_DESCRIPTION} (ex: "distinguished 50s Brazilian doctor, white lab coat, stethoscope visible, warm confident expression, looking slightly toward camera"), photographed with soft key light at 45 degrees from opposite side, neutral out-of-focus background at f/4 depth of field, editorial-medical photography aesthetic
- Overlapping top-right of the portrait: circular gold seal badge {BADGE_BG} rotated -5 degrees, containing "{SEAL_TEXT}" (ex: "APROVADO POR ESPECIALISTA") in uppercase Inter Bold white text, with ornamental laurel border
- Right 50% of image, vertical stack:
  - Expert name "{EXPERT_NAME}" in serif bold {ACCENT} (Playfair Display / EB Garamond), prominent size
 - Below name: credential line "{EXPERT_CREDENTIAL}" (ex: "CRM 12345 · Geriatra · 20 anos de prática") in {TEXT_MUTED} Inter Medium letter-spacing
  - Below credential, a quote enclosed in typographic quotation marks: "{QUOTE_TEXT}" in serif italic or Inter Medium italic, 3-5 lines
  - At bottom-right: small institutional logo mark "{INSTITUTION_LOGO}" (flat vector text "USP", "Harvard Medical", "Mayo Clinic", etc.) in muted gray
- Bottom 12%: CTA button "{CTA_TEXT}" in {CTA_BG} with white bold text OR {CTA_TEXT} with white, rectangular rounded corners, full-width or centered

STYLE:
- Editorial-medical authority feel, warm gravitas, premium trust
- Portrait is photorealistic and polished; all UI elements flat
- The gold seal has subtle metallic sheen — everything else flat
- All text solid flat colors, correct spelling mandatory
- Scroll-stopping: portrait + seal visible at thumbnail
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Expert portrait with gold seal
2. Expert name + credential
3. Quote
4. CTA
5. Headline
6. Institution logo (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical authority layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 8-15%: Optional headline centered
- 15-50%: Expert portrait centered with gold seal overlapping top-right of face area
- 50-60%: Expert name centered serif bold, credential below in smaller gray
- 60-85%: Quote centered with quotation marks
- 85-94%: CTA full-width button
- 94-98%: Institution logo small centered

Everything else identical to base.
```

### Override 16:9 (yt_masthead, Taboola)

```
Replace COMPOSITION with horizontal wide layout:
- Left 40%: Expert portrait with gold seal overlapping
- Center 40%: Name + credential stacked above the quote
- Right 20%: CTA button stacked above institution logo
- Top 8% full-width: Headline centered

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` / `"digital-course"` / `"medical-device"` |
| `PRODUCT_STYLE` | sim | `"institutional-warm"` | `"institutional-warm"` / `"medical-clinical"` / `"editorial-trust"` |
| `EXPERT_TYPE` | sim | — | `"doctor"` / `"professor"` / `"researcher"` / `"pharmacist"` |
| `EXPERT_DESCRIPTION` | sim | — | `"distinguished 50s Brazilian geriatrician, white lab coat, stethoscope, warm confident expression"` |
| `EXPERT_NAME` | sim | — | `"Dr. Roberto Almeida"` |
| `EXPERT_CREDENTIAL` | sim | — | `"CRM 12345 · Geriatra · 20 anos de prática"` |
| `QUOTE_TEXT` | sim | — | `"Creatina é o suplemento com mais evidência científica para longevidade muscular após os 55."` |
| `SEAL_TEXT` | sim | `"APROVADO POR ESPECIALISTA"` | `"RECOMENDADO"` / `"EXPERT APPROVED"` |
| `INSTITUTION_LOGO` | não | — | `"HC-USP"` / `"Douravita Research"` |
| `HEADLINE` | não | — | `"APROVADO POR QUEM ENTENDE"` |
| `BACKGROUND_COLOR` | sim | `"#F5F1E8"` | `"#F5F1E8"` / `"#FAFAFA"` / `"#1E3A8A"` |
| `HEADLINE_COLOR` | sim | `"#111827"` | `"#111827"` / `"#FFFFFF"` |
| `CTA_TEXT` | não | `"COMEÇAR COM CONFIANÇA"` | `"QUERO MINHA CREATINA"` |
| `TONE` | sim | `"gravitas"` | `"gravitas"` / `"clinical-warm"` / `"editorial-authority"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoridade direta):**
```
"Creatina é o suplemento com mais evidência científica para preservar força e cognição após os 55."
— Dr. Roberto Almeida, Geriatra · CRM 12345

Faz 20 anos que ele recomenda pros próprios pacientes.
Agora você pode tomar o mesmo padrão clínico.
```

**Primary Text — Variação B (educativo):**
```
Perguntei pro Dr. Roberto (geriatra há 20 anos) qual o UM suplemento que ele recomenda pra todo paciente acima de 55.

A resposta dele, em 1 minuto:
Creatina.

E ele explica o porquê no vídeo da bio.
```

**Primary Text — Variação C (direta):**
```
Especialista recomenda. Você decide.

Dr. Roberto Almeida · Geriatra · CRM 12345.
Creatina Douravita. 300g. 90 dias de uso.
```

**Título do anúncio (headline):**
- A: `Aprovado por geriatra brasileiro`
- B: `O que especialistas recomendam`
- C: `Confie em quem entende`

## Variações A/B do Formato

1. **V1 — Fundo Navy Premium:** troque bege por #1E3A8A; texto branco, selo dourado se destaca muito. Percebido como "institucional high-end" — ideal para high-ticket (R$ 500+) ou audiência AB.
2. **V2 — 3 Especialistas em Grid:** em vez de 1 retrato dominante, 3 retratos menores em linha (cada um com selo + credencial abreviada). Multiplica autoridade percebida, reduz impacto individual.
3. **V3 — Logo Institucional em Destaque:** em vez do selo genérico, destaque logo de instituição reconhecida (USP, HC, universidade). Transfere autoridade institucional — requer parceria ou citação formal de estudo.

## Compliance (BR)

- **CFM/Lei 9.294:** publicidade com médico exige identificação completa (nome + CRM + especialidade) e não pode prometer cura ou eficácia absoluta. Limites éticos do CFM para publi de médico.
- **CDC Art. 37:** se o "especialista" é figurante ou ator, vira propaganda enganosa. Use profissional real com contrato de cessão de imagem e quote real.
- **ANVISA RDC 96/2008:** suplementos não podem ter endosso médico com claim terapêutico. Quote deve ser sobre "suporte", "preservação", nunca "tratamento" ou "cura".
- **Meta Ads:** política de "health claims" proíbe linguagem médica diagnóstica. Aprovar revisão manual é mais provável se quote for genérica ("evidência científica para longevidade muscular").

## Export Specs

- Formato: JPG 90% (retrato fotográfico comprime bem) ou PNG se texto dominar
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F365-{produto-slug}-{especialista-slug}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Foto real de especialista (gere placeholder editorial e substitua em produção por foto com contrato)
- Selo institucional oficial (USP, HC) — adicionar em Figma com aprovação
- QR code com link para estudo
- Logo de entidade regulatória (ANVISA, CFM) — não deve aparecer em ad
- Assinatura manuscrita do especialista
- URL

## Erros Comuns

1. **Especialista genérico sem CRM/credencial específica:** "Dr. Carlos, Médico" sem número/especialidade parece fake. Sempre incluir registro profissional específico e área.
2. **Quote exagerada/medicalizada:** "Creatina cura sarcopenia" é claim terapêutico proibido. Preferir "suporte à manutenção de força muscular".
3. **Stock photo óbvio:** foto de banco com "médico sorrindo de polegar pra cima" destrói credibilidade em 0.5s. Invista em retrato editorial real ou AI-generated com pós-processamento cuidadoso.
