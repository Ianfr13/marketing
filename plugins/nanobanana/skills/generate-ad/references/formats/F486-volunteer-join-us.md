---
id: F486
template_version: 2.0
name: Volunteer / Join Us
category: Nonprofit & Social Impact
subcategory: Volunteer Recruitment
industry: multi
ad_type: static
angles:
- pertencimento
- causa
- propósito
- comunidade
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- volunteer-recruitment
- community-building
- lead-gen-cadastro
- brand-awareness
avoid_for:
- conversao-direta-ecom
- b2b-enterprise
- promocional-agressivo
event_tags:
- volunteer-month
- recruitment-drive
- community-call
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
    supported: false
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
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — convite direto a voluntariado quebra tom editorial
  - id: taboola_feed_square
    reason: Native — CTA de cadastro no criativo é reprovado
  - id: taboola_midarticle
    reason: Native — interrompe leitura editorial
  - id: yt_masthead
    reason: 16:9 perde grupo vertical de voluntários sorrindo
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para foto + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — estreito
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — rosto humano pixela
template_color_defaults:
  BG_PRIMARY: '#059669'
  BG_SECONDARY: '#F97316'
  BG_SECONDARY_2: '#0EA5E9'
  ACCENT: '#FFFFFF'
  CTA_BG: '#FFFFFF'
  CTA_TEXT: '#FFFFFF'
---

# Volunteer / Join Us

Anúncio estático que recruta voluntários — apresenta foto autêntica de voluntários em ação, headline convidativa ("Faça parte", "Junte-se"), resumo do que voluntários fazem + CTA de cadastro. Foco em pertencimento, propósito e comunidade.

## Psicologia

- **Pertencimento e identidade:** mostrar grupo em ação ativa a necessidade de pertencimento (Maslow) — espectador projeta-se no grupo retratado.
- **Propósito > Benefício:** voluntariado não converte por recompensa material; converte por sentido de "ser parte de algo maior que você".

## Visual DNA

**Paleta (uso exato):**
- Fundo: cor quente vibrante da causa (verde #059669, laranja #F97316, ou azul-ensinador #0EA5E9)
- Texto principal: branco #FFFFFF
- Accent secundário: amarelo #FBBF24 ou branco
- CTA: branco com texto cor-cause ou amarelo sobre cor-cause

**Tipografia:**
- Headline convidativa: Montserrat Bold 36-44pt ou Playfair Bold Italic para tom caloroso
- Body: Inter Regular 18-22pt
- CTA: Inter SemiBold 20-24pt
- Label: Inter SemiBold uppercase

**Iluminação do hero humano:** golden hour natural, soft diffused, sorrisos reais (não stock). Drop shadow mínimo. Composição preferencial: grupo de 3-5 voluntários em ação, não posados.

**Fundo:** cor sólida ou foto de cena de voluntariado com overlay colorido 40%. Ou dupla-exposição sutil (foto de voluntários + cor).

**Saturação:** fundo saturado/caloroso; pele humana em tons naturais. Vibe comunitária, não corporativa.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10%: label "VOLUNTARIADO DOURAVITA"
2. Foto de grupo de voluntários à esquerda-centro (48% da largura), golden hour, ação real
3. Direita: headline grande convidativa "FAÇA PARTE" em 1-2 linhas
4. Subheadline: "3h por semana. 1 idoso impactado por mês." (o que o voluntário faz)
5. Lista de 3 benefícios/atividades em bullets curtos
6. CTA retangular base "QUERO SER VOLUNTÁRIO"
7. Micro-footer: logo organização + CTA secundário "conheça o time"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px, bottom 250px
- 12-22%: Label "VOLUNTARIADO"
- 22-55%: Foto de grupo centralizada
- 55-70%: Headline + subheadline
- 70-82%: Lista curta de atividades (3 bullets)
- 82-92%: CTA full-width

**16:9:** NÃO SUPORTADO. Formato requer foto com verticalidade humana (grupo retratado). Usar F488 (Transparency Horizontal) para wide institucional.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Volunteer / Join Us recruitment ad in {ASPECT_RATIO} aspect ratio for {ORGANIZATION_NAME}.

COMPOSITION (horizontal layout):
- Background: solid warm saturated {CAUSE_COLOR} (forest {BG_PRIMARY}, vibrant {BG_SECONDARY}, or friendly sky {BG_SECONDARY_2}) with subtle 3% film grain overlay, no banding
- Top area (8-15%): small uppercase label "{PROGRAM_LABEL}" in Inter SemiBold with wide letter tracking, {ACCENT}
- Left-center (48% width): photorealistic documentary photograph of {VOLUNTEER_GROUP_VISUAL}, golden hour natural lighting with soft diffused warmth, authentic candid moment of 3-5 people in action (not posed), genuine smiles and engaged expressions, minimal drop shadow 12px 18% opacity, community-documentary aesthetic
- Right-center: inviting headline "{HEADLINE}" in bold Montserrat or elegant Playfair Bold Italic, white, 1-2 lines, warm and invitational tone
- Below headline: subheadline "{TIME_COMMITMENT_LINE}" in Inter Regular 18-22pt white describing time/impact ratio
- Activity list (3 bullets): three short lines with small bullet symbols, each describing a volunteer activity
- Bottom center: rectangular CTA button in {CTA_BG} with cause-color bold text "{CTA_TEXT}" in Inter SemiBold, clean typography only, no icons inside button
- Tiny footer: "{ORGANIZATION_NAME} — junte-se ao time" in small white at 80% opacity

STYLE:
- Warm community documentary aesthetic, sense of belonging and purpose
- All text elements use solid flat colors with correct spelling mandatory
- Only the group photograph has natural lighting — all UI elements are flat
- Inclusive, welcoming tone — avoid "heroic saviors" narrative, show collaborative action
- Scroll-stopping via authentic human group in action
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Volunteer group photo
2. Headline invitation
3. CTA
4. Time commitment line
5. Activity bullets
6. Program label and footer (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- 12-22%: Program label "{PROGRAM_LABEL}" centered uppercase
- 22-55%: Group photograph centered and enlarged
- 55-70%: Headline "{HEADLINE}" centered + "{TIME_COMMITMENT_LINE}" below
- 70-82%: Three activity bullets centered
- 82-92%: Full-width CTA button "{CTA_TEXT}" in white

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `ORGANIZATION_NAME` | sim | — | `"Instituto Douravita"` |
| `VOLUNTEER_GROUP_VISUAL` | sim | — | `"group of 4 diverse Brazilian adults 25-60, wearing casual clothes with organization t-shirts, smiling and packing donation kits in a community center, golden hour warm light"` |
| `PROGRAM_LABEL` | sim | `"VOLUNTARIADO DOURAVITA"` | `"FAÇA PARTE DO TIME"` |
| `HEADLINE` | sim | — | `"FAÇA PARTE DA\nMUDANÇA QUE VOCÊ QUER VER"` |
| `TIME_COMMITMENT_LINE` | sim | — | `"3 horas por semana — 1 idoso 55+ impactado por mês"` |
| `ACTIVITY_1` | sim | — | `"Visita + escuta a idosos 55+"` |
| `ACTIVITY_2` | sim | — | `"Oficinas de nutrição e longevidade"` |
| `ACTIVITY_3` | sim | — | `"Distribuição de kits de saúde"` |
| `CAUSE_COLOR` | sim | `"#059669"` | `"#059669"` / `"#F97316"` / `"#0EA5E9"` |
| `TONE` | sim | `"warm-inviting"` | `"warm-inviting"` / `"motivational"` / `"inclusive"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"QUERO SER VOLUNTÁRIO"` | `"JUNTAR-SE AO TIME"` / `"CADASTRAR AGORA"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-cause"` | `"nonprofit-cause"` |
| `PRODUCT_STYLE` | sim | `"documentary"` | `"documentary"` / `"editorial"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (convite direto):**
```
3 horas por semana. 1 idoso 55+ impactado por mês.

O Instituto Douravita está abrindo novas vagas de voluntariado pra quem quer entrar pra revolução da longevidade.

O que você faria:
✅ Visitas de escuta a idosos
✅ Oficinas de suplementação
✅ Distribuição de kits

Cadastro no link.
```

**Primary Text — Variação B (pertencimento):**
```
Tem um grupo de 42 voluntários entrando em casas de idosos 55+ todo mês — levando informação, escuta e kit de longevidade.

A gente tá aumentando o time.

Se você acha que envelhecer com saúde é direito, não privilégio — a gente te espera.
```

**Primary Text — Variação C (propósito):**
```
Sabe aquela sensação de que o mundo tá triste e você quer fazer alguma coisa?

3h por semana voluntariando no Instituto Douravita muda isso.

Link na bio.
```

**Título do anúncio (headline):**
- A: `Faça parte do time Douravita`
- B: `3h/semana muda uma vida`
- C: `Voluntariado aberto — cadastre-se`

## Variações A/B do Formato

1. **V1 — Foto solo:** substitui grupo por um voluntário sozinho com uma idosa, moment autêntico. Mais íntimo, melhor para audiências mais velhas.
2. **V2 — Fundo foto full-bleed:** foto ocupa imagem inteira com overlay escuro 50% e texto sobreposto. Mais cinematográfico, menos graphic-design.
3. **V3 — Tema escuro editorial:** fundo #0F172A, foto destacada, tipografia serif. Tom "cause premium" — bom para atrair voluntários executivos/profissionais.

## Compliance (BR)

- **Consentimento de imagem:** voluntários fotografados precisam assinar cessão de direito de imagem. Preferir fotos com angle que não identifica idosos sem consentimento.
- **Meta Ads:** convite a voluntariado sem promessa de remuneração é ok em qualquer categoria; se houver "auxílio" ou "ajuda de custo", mencionar na LP.
- **Lei 9.608/98 (Voluntariado BR):** campanha deve deixar claro que é voluntariado — sem vínculo trabalhista. Incluir nota na LP.

## Export Specs

- Formato: JPG 92% (foto-pesado) ou PNG se tiver muito texto sobre cor sólida
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F486-{org-slug}-voluntariado-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Ícone/seta dentro do botão CTA
- QR code para formulário de cadastro
- Logo organização em miniatura
- Créditos de foto (fotógrafo + consentimento)
- URL / short link
- Selos de transparência

## Erros Comuns

1. **Foto posada/stock:** grupo sorrindo para câmera reduz credibilidade. Preferir momento cândido de ação real.
2. **Compromisso vago:** não dizer quanto tempo / o que fazer afasta. Sempre especificar "{X}h por semana" + atividades concretas.
3. **CTA "Saiba mais":** voluntariado é conversão-pesada; usar CTA que assume ação ("Quero ser voluntário", "Cadastrar").
