---
id: F275
template_version: 2.0
name: Mental Health / Therapy App
category: Saúde
subcategory: Mental Health & Therapy Apps
industry: health
ad_type: static
angles:
- acolhimento
- prova-social
- acessibilidade
- desestigmatizacao
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: false
generation_steps: 1
best_for:
- lead-gen
- app-install
- trial-signup
- brand-awareness
avoid_for:
- premium-luxo
- b2b-enterprise
- hard-sell-bofu
event_tags:
- mental-health-month
- janeiro-branco
- setembro-amarelo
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
  - id: taboola_feed_thumbnail
    name: Taboola Feed
    aspect: '16:9'
    pixels: 1200x628
  unsupported:
  - id: yt_masthead
    reason: Formato 16:9 wide — hierarquia vertical do app mockup quebra
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para mockup + headline empático
  - id: gdn_mobile_banner
    reason: 320x50 — impossível comunicar tom de acolhimento
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res desktop — mockup do app fica ilegível
template_color_defaults:
  BG_PRIMARY: '#A8C9B1'
  BG_SECONDARY: '#F5F1E8'
  TEXT_PRIMARY: '#2D4A3E'
  TEXT_PRIMARY_2: '#6B7280'
  CTA_BG: '#E8917C'
  CTA_TEXT: '#FFFFFF'
---

# Mental Health / Therapy App

Anúncio estático para app de terapia online, saúde mental ou counseling — mostra mockup do app em ambiente humano e acolhedor, com tom que desestigmatiza. Usar para captar leads frios de quem já considera terapia mas tem barreira de acesso/custo, ou para impulsionar trial gratuito em campanhas de awareness.

## Psicologia

- **Permissão social:** ver uma interface limpa e acolhedora valida que "procurar ajuda é normal" — reduz a barreira de estigma.
- **Acessibilidade percebida:** mockup do app no celular comunica "cabe no seu bolso e no seu tempo" — quebra objeção de agenda e custo.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente suave verde-salva → creme (#A8C9B1 → #F5F1E8) OU azul-névoa (#D8E4E8)
- Tipografia principal: verde-floresta (#2D4A3E)
- Destaque/CTA: coral quente (#E8917C) ou mostarda suave (#E0B14F)
- Texto secundário: cinza-pedra (#6B7280)
- Mockup UI: branco off-white (#FAFAF7) com acentos em verde suave

**Tipografia:**
- Headline: serif humanizada (DM Serif Display, Fraunces) — 38-48pt, tom conversacional
- Subheadline: sans-serif leve (Inter Regular, Söhne Buch) — 20-26pt
- UI do mockup: sans-serif geométrica (SF Pro, Inter Medium)

**Iluminação:** luz natural difusa simulada, key light soft a 30° — sem hard shadows. Mockup do celular com soft shadow ambiente (ângulo 45°, blur 40px, 15% opacidade preto).

**Fundo:** textura orgânica sutil (grão de papel 3%, ou blur de folhagem/tecido natural). Nada de gradiente saturado — tom terapêutico.

**Saturação:** média-baixa, paleta dessaturada propositalmente — comunica calma.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Lado direito (45% da largura): mockup de smartphone vertical com a tela do app visível — interface de conversa/agendamento
2. Lado esquerdo (50%): headline em serif grande ocupando top 40%
3. Sub-headline em sans-serif logo abaixo, 2-3 linhas
4. Badges de prova social (CFP/CRP, LGPD, 4.8★ App Store) em linha horizontal meio-baixo
5. CTA pílula arredondada coral em bottom-left com texto "Começar Agora"
6. Elementos orgânicos sutis (folha, círculo macio) como decoração de canto — max 2

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 20%: headline em serif, centralizada, 2 linhas
- 20-60%: mockup do smartphone centralizado, ocupando ~45% da altura
- 60-75%: subheadline + 3 badges de confiança em linha
- 75-88%: CTA pílula coral full-width
- 88-100%: linha de micro-compliance (ex: "Sessões com psicólogos CFP")

**16:9:** NÃO SUPORTADO. Formato vertical-first — mockup do celular perde protagonismo em wide. Usar F276 (Supplement Spotlight) ou F278 (Biohacking) se o nicho precisar de wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a calming, human-centered Mental Health Therapy App ad in {ASPECT_RATIO} aspect ratio for {APP_NAME}.

COMPOSITION (horizontal layout):
- Background: soft gradient from sage {BG_PRIMARY} to {BG_SECONDARY}, with subtle 3% paper-grain texture overlay, organic and calming mood
- Right 45% of frame: photorealistic smartphone mockup (modern phone, rounded corners, no visible brand) held vertically, displaying the app interface — clean UI with a {UI_SCREEN_TYPE} screen (conversation thread with therapist, appointment calendar, or mood tracker), white background UI with sage green accents, readable type
- Left 50% of frame: headline "{HEADLINE}" in humanist serif typography (DM Serif Display / Fraunces style), forest {TEXT_PRIMARY}, 2-3 lines max, occupying top 40% of left column
- Below headline: subheadline "{SUBHEADLINE}" in light sans-serif (Inter Regular), stone {TEXT_PRIMARY_2}, 2 lines
- Middle-lower left: row of trust badges — "{TRUST_BADGE_1}", "{TRUST_BADGE_2}", "{TRUST_BADGE_3}" in small pill-shaped containers with soft borders
- Bottom-left: rounded pill CTA button in {CTA_BG}, white bold text "{CTA_TEXT}"
- Decorative organic elements: 1-2 soft abstract leaf or circle shapes in background corners, low opacity

STYLE:
- Warm, humanizing, non-clinical — editorial wellness magazine aesthetic
- Soft natural light from top-left at 30 degrees, no harsh shadows
- Smartphone has subtle ambient drop shadow beneath, 45-degree angle, 40px blur, 15% opacity
- All text uses solid flat colors, correct spelling mandatory
- Desaturated palette communicates calm — avoid high-saturation red/yellow
- Interface on phone screen is legible at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Smartphone mockup with app UI
2. Headline serif
3. CTA button
4. Subheadline
5. Trust badges
6. Decorative shapes (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-25%): Headline "{HEADLINE}" centered, serif, forest green, 2 lines
- Middle (25-60%): Smartphone mockup centered, vertical, showing the {UI_SCREEN_TYPE} screen, same lighting specs
- Lower-middle (60-75%): Subheadline plus horizontal row of 3 trust badges
- Lower (75-88%): Full-width rounded pill CTA in warm coral with white bold text
- Bottom (88-98%): Small compliance line in stone gray

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Zenklub"` |
| `UI_SCREEN_TYPE` | sim | `"conversation"` | `"conversation"` / `"calendar"` / `"mood-tracker"` / `"onboarding"` |
| `HEADLINE` | sim | — | `"Terapia que cabe\nno seu dia"` |
| `SUBHEADLINE` | sim | — | `"Psicólogos credenciados, sessão pelo celular, primeiro atendimento gratuito."` |
| `TRUST_BADGE_1` | sim | `"CFP registrado"` | `"CFP registrado"` / `"CRP verificado"` |
| `TRUST_BADGE_2` | sim | `"LGPD"` | `"LGPD"` / `"Sigilo garantido"` |
| `TRUST_BADGE_3` | sim | `"4.8 App Store"` | `"4.8★ App Store"` / `"+ 50 mil usuários"` |
| `TONE` | sim | `"acolhedor"` | `"acolhedor"` / `"direto"` / `"empoderador"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"Começar Agora"` | `"Primeira Sessão Grátis"` / `"Baixar o App"` |
| `PRODUCT_STYLE` | sim | `"wellness"` | `"wellness"` / `"clinical-modern"` / `"minimalist"` |
| `PRODUCT_CATEGORY` | sim | `"mental-health-app"` | `"mental-health-app"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#3A6B4F"` (tom de marca específico) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (acolhimento):**
```
Você não precisa estar "em crise" pra começar.

Ansiedade leve, pensamento acelerado, noite mal dormida — tudo isso merece atenção também.

No Douravita Mente você tem:
- Psicólogos credenciados no CFP
- Sessão pelo celular, no seu horário
- Primeira conversa gratuita

Sem compromisso. Só um espaço pra respirar.
```

**Primary Text — Variação B (prova social):**
```
Mais de 50 mil brasileiros já começaram a cuidar da mente pelo celular.

Sessão com psicólogo credenciado, sem sair de casa, a partir de R$ 69.

A primeira é por nossa conta.
```

**Primary Text — Variação C (direta / permissão):**
```
Terapia não é luxo. É manutenção.

Assim como a gente cuida do corpo com suplemento, a cabeça também precisa. Experimente o app gratuitamente por 7 dias.
```

**Título do anúncio (headline):**
- A: `Terapia que cabe no seu dia`
- B: `1ª sessão grátis com psicólogo`
- C: `Cuide da mente pelo celular`

## Variações A/B do Formato

1. **V1 — Fundo névoa azul:** substitua sage green pelo azul-névoa (#D8E4E8 → #F0F3F5), mantenha CTA coral. Percebido como "clínico-moderno", melhor para audiência 35+.
2. **V2 — Foto humana em vez de mockup:** substitua o smartphone por foto de pessoa real (55+, em casa, luz natural) segurando xícara, com texto "conversando com terapeuta pelo celular" em callout. Mais emocional, menos tech.
3. **V3 — Stack de prova social grande:** remova mockup do celular; coloque 3 depoimentos curtos em cards empilhados ocupando 60% da imagem. Melhor para audiência que já conhece a categoria mas resiste à marca.

## Compliance (BR)

- **CFP / Resolução 011/2018:** anúncio de psicoterapia online exige menção ao registro do profissional. Incluir "Atendimento com psicólogos registrados no CFP/CRP" em badge ou micro-copy.
- **LGPD:** por tratar dados sensíveis de saúde mental, o anúncio deve evitar prometer "cura" ou diagnóstico. Usar verbos de acompanhamento ("apoio", "acompanhamento", "espaço de escuta"), nunca "tratamento garantido".
- **Meta Ads — política de saúde:** não usar imagens que gerem pressão emocional excessiva (pessoa chorando, ideação suicida). Tom deve ser de solução acessível, não de urgência dramática.
- **ANVISA (se cruzar com suplemento Douravita):** se o ad mencionar magnésio/melatonina, não associar o suplemento à cura de ansiedade. Manter claim dentro de "auxilia no relaxamento".

## Export Specs

- Formato: PNG (preferido para nitidez no mockup do app) ou JPG 90% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F275-{app-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo da marca em tamanho pequeno no rodapé
- Ícone da App Store / Google Play
- QR code para download
- URL / short link ou CTA de link na bio
- Selos regulatórios específicos (CFP número, CNPJ, ANVISA)
- Termos legais em fonte pequena

## Erros Comuns

1. **Saturação alta demais:** vermelho/amarelo vivo soa comercial agressivo — mental health pede paleta dessaturada ou o ad parece spam de medicação.
2. **Tom de "cura milagrosa":** headlines tipo "acabe com a ansiedade em 7 dias" são reprovadas pelo Meta e pela ética CFP. Usar linguagem de apoio, não de resolução definitiva.
3. **Mockup genérico sem UI legível:** mockup com tela vazia ou placeholder perde o ponto — precisa mostrar interface real (conversa, agenda, diário) para comunicar o produto.
