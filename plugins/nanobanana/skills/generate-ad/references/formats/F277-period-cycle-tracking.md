---
id: F277
template_version: 2.0
name: Period / Cycle Tracking
category: Saúde
subcategory: Women's Health & Cycle Apps
industry: health
ad_type: static
angles:
- autoconhecimento
- controle
- inclusao
- empoderamento-feminino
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
- app-install
- lead-gen
- trial-signup
- brand-awareness
avoid_for:
- b2b-enterprise
- hard-sell-bofu
- premium-luxo
event_tags:
- womens-health-month
- outubro-rosa
- mothers-day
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — app UI dominante parece promo, viola editorial
  - id: yt_masthead
    reason: Formato 16:9 — vertical do celular quebra composição
  - id: gdn_leaderboard
    reason: 728x90 — sem espaço para calendário de ciclo legível
  - id: gdn_mobile_banner
    reason: 320x50 — UI microscópica
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — calendário cíclico fica ilegível
template_color_defaults:
  BG_PRIMARY: '#F8D4D0'
  BG_SECONDARY: '#E4D5F0'
  ACCENT: '#FEFCFA'
  TEXT_PRIMARY: '#6B2843'
  TEXT_PRIMARY_2: '#8B7B85'
  CTA_BG: '#E8564D'
  CTA_TEXT: '#FFFFFF'
---

# Period / Cycle Tracking

Anúncio estático para apps de rastreamento menstrual, fertilidade ou saúde feminina — mockup do celular mostrando visualização circular do ciclo com cores suaves, headline de autoconhecimento/controle. Usar para captar instalações de app em audiência feminina 18-45, reforçando privacidade e dados com dignidade.

## Psicologia

- **Autoconhecimento como poder:** visualizar o ciclo transforma "sintoma confuso" em "padrão previsível" — sensação de controle desbloqueia a conversão.
- **Comunidade e normalização:** cores suaves e linguagem acolhedora sinalizam "espaço seguro, sem julgamento" — crítico no nicho, que sofreu décadas de tabu.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente rosa-poeira → lilás (#F8D4D0 → #E4D5F0) OU creme quente (#FAF3E8)
- Tipografia principal: bordô suave (#6B2843) ou grafite quente (#3A2E2E)
- Destaque/CTA: coral vivo (#E8564D) ou roxo profundo (#8B5FBF)
- Texto secundário: cinza-malva (#8B7B85)
- UI do app: branco off-white (#FEFCFA) com acentos em rosa e lilás

**Tipografia:**
- Headline: serif feminina contemporânea (Fraunces, Playfair Display) — 36-46pt
- Subheadline: sans humanista (Söhne, Inter) — 20-24pt
- UI do mockup: geométrica (SF Pro, Inter Medium)

**Iluminação:** luz natural suave, key light a 30° topo, muito difuso — tom diário/íntimo. Mockup do celular com soft shadow ambiente (45°, blur 40px, 15% opacidade preto).

**Fundo:** gradiente suave com 3% de grão de papel. Elementos orgânicos (círculos translúcidos, pétalas, ondas) como decoração sutil.

**Saturação:** média, tons pastéis com 1-2 acentos saturados (coral/roxo) para destaque.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Lado direito (45% largura): mockup de smartphone vertical mostrando tela de calendário circular do ciclo, com fases coloridas distintas (menstruação, folicular, ovulação, lútea)
2. Lado esquerdo (50%): headline em serif top 40%, empático
3. Subheadline 2-3 linhas logo abaixo
4. 3 features em bullets com ícones minimalistas (mid-low): "Previsão do ciclo", "Sintomas", "Privacidade"
5. CTA pílula coral em bottom-left
6. 2-3 círculos/pétalas decorativos de fundo em opacity baixa

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 18%: headline serif centralizada, 2 linhas
- 18-60%: mockup do smartphone centralizado, tela do ciclo circular visível
- 60-75%: subheadline + 3 features em bullets horizontais
- 75-88%: CTA pílula full-width coral
- 88-100%: micro-compliance (LGPD, dados sensíveis)

**16:9:** NÃO SUPORTADO. Calendário circular do ciclo + celular vertical perdem impacto em wide. Usar F278 (Biohacking) se nicho feminino cruzar com wellness geral.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a feminine, empowering Period and Cycle Tracking app ad in {ASPECT_RATIO} aspect ratio for {APP_NAME}.

COMPOSITION (horizontal layout):
- Background: soft pastel gradient from dusty rose {BG_PRIMARY} to soft lilac {BG_SECONDARY}, with 3% paper-grain texture, warm intimate mood
- Right 45% of frame: photorealistic smartphone mockup (modern phone, rounded corners, no brand) held vertically, displaying the app's circular cycle calendar view — concentric rings showing menstrual (coral), follicular (soft yellow), ovulation (bright pink), luteal (lavender) phases, clean white UI {ACCENT} with feminine accents, legible type
- Left 50% of frame: headline "{HEADLINE}" in contemporary serif (Fraunces / Playfair Display style), soft burgundy {TEXT_PRIMARY}, 2-3 lines, occupying top 40% of left column
- Below headline: subheadline "{SUBHEADLINE}" in humanist sans-serif (Söhne Buch), {TEXT_PRIMARY_2}, 2 lines
- Middle-lower left: column of 3 feature bullets with tiny circular icons — "{FEATURE_1}", "{FEATURE_2}", "{FEATURE_3}"
- Bottom-left: rounded pill CTA button in {CTA_BG}, white bold text "{CTA_TEXT}"
- Decorative elements: 2-3 soft translucent circle shapes or abstract petals in corners at low opacity

STYLE:
- Warm, empowering, editorial wellness feminine aesthetic
- Soft diffused natural light from top at 30 degrees, no harsh shadows
- Smartphone has subtle ambient drop shadow beneath, 45-degree angle, 40px blur, 15% opacity
- All text uses solid flat colors, correct spelling mandatory
- Pastel palette with 1-2 saturated accents — never clinical sterile, never childish pink
- Interface on phone screen legible at thumbnail size
- No female body imagery, no clinical medical iconography — the app UI is the hero
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Smartphone mockup with circular cycle calendar
2. Headline serif
3. CTA button
4. Subheadline
5. Feature bullets
6. Decorative petal shapes (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (15-28%): Headline "{HEADLINE}" centered, serif, burgundy, 2 lines
- Middle (28-60%): Smartphone mockup centered, showing circular cycle calendar, same lighting specs
- Lower-middle (60-75%): Subheadline plus 3 feature bullets arranged horizontally with icons
- Lower (75-88%): Full-width coral rounded pill CTA with white bold text
- Bottom (88-98%): Small compliance line in warm gray (LGPD / privacy statement)

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Clue"` / `"Flo"` |
| `HEADLINE` | sim | — | `"Conheça seu ciclo\nem 3 toques."` |
| `SUBHEADLINE` | sim | — | `"Previsão de menstruação, janela fértil e sintomas — no seu bolso, sem compartilhar dados."` |
| `FEATURE_1` | sim | — | `"Previsão do ciclo"` |
| `FEATURE_2` | sim | — | `"Sintomas + humor"` |
| `FEATURE_3` | sim | — | `"Privacidade total"` |
| `TONE` | sim | `"acolhedor"` | `"acolhedor"` / `"empoderador"` / `"cientifico-suave"` |
| `PRODUCT_STYLE` | sim | `"wellness-feminino"` | `"wellness-feminino"` / `"clinical-modern"` / `"minimalist-pastel"` |
| `PRODUCT_CATEGORY` | sim | `"period-tracking-app"` | `"period-tracking-app"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"Baixar Grátis"` | `"Começar"` / `"Instalar o App"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#8B5FBF"` (roxo como acento primário) |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (autoconhecimento):**
```
Fogacho, noite mal dormida, humor oscilando. Não é "coisa da sua cabeça" — é sua fase da vida.

No Douravita Ciclo você acompanha:
- Padrão dos seus fogachos
- Qualidade do sono
- Humor dia a dia

E encontra o suplemento certo pra cada padrão.
```

**Primary Text — Variação B (comunidade / normalização):**
```
40+ mil mulheres já usam o Douravita Ciclo para entender o próprio corpo sem palpite e sem achismo.

Privacidade total — seus dados não são vendidos pra ninguém.

Grátis, pelo celular.
```

**Primary Text — Variação C (direta / empoderamento):**
```
Seu corpo te avisa. Aprenda a ouvir.

Douravita Ciclo — rastreador de ciclo e perimenopausa. Download gratuito.
```

**Título do anúncio (headline):**
- A: `Conheça seu ciclo em 3 toques`
- B: `Perimenopausa sem achismo`
- C: `App gratuito de saúde feminina`

## Variações A/B do Formato

1. **V1 — Paleta escura premium:** substitua pastel por fundo bordô profundo (#3C1A28) com tipografia em rosa-claro (#F8D4D0). Percebido como mais sério/editorial; bom para audiência 40+.
2. **V2 — Lifestyle photo em vez de mockup:** troque smartphone por foto de mulher real (45+, em casa, luz natural, sem rosto dramático) olhando para o celular com o app aberto visível. Mais humano, menos UI.
3. **V3 — Data viz em grande:** remova mockup do celular e coloque a visualização circular do ciclo em tamanho gigante (70% do frame), com headline menor. Funciona como "infográfico explicativo" em TOFU educacional.

## Compliance (BR)

- **LGPD + dados sensíveis:** dados menstruais são categoria sensível (art. 5º II LGPD). Qualquer claim de "privacidade" no ad deve corresponder à política real do app. Incluir "Dados protegidos — LGPD" em micro-copy.
- **Meta Ads — política saúde reprodutiva:** desde 2022 Meta exige cautela com anúncios de fertilidade/contraceptivos. Evitar termos "engravidar garantido", "contracepção natural" — usar "rastreamento" e "previsão".
- **CDC Art. 37:** se o app tem plano pago, deixar claro que o rastreador básico é gratuito (não induzir a achar que tudo é free se não for).
- **ANVISA (se cruzar com suplemento Douravita):** claims de suplementos para menopausa devem usar "auxilia" e "contribui para", nunca "trata" ou "cura sintomas".

## Export Specs

- Formato: PNG (preferido pela nitidez da UI circular) ou JPG 90% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F277-{app-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Logo Douravita/app em miniatura no rodapé
- Ícones App Store / Google Play
- QR code para download
- URL / short link
- Selo LGPD oficial, termos de privacidade
- Seta do CTA
- Termos legais em fonte pequena

## Erros Comuns

1. **Rosa infantilizado:** saturação alta de pink soa adolescente/Barbie. Mulheres adultas (target principal) rejeitam — usar rosa-poeira desaturado, nunca magenta puro.
2. **Imagens corporais explícitas:** Meta reprova e a audiência considera invasivo. O app UI é o hero, não o corpo. Nada de ilustração de útero/ovário anatômico.
3. **Claim de contracepção/fertilidade absoluta:** "evite gravidez com o app" ou "engravide em 2 meses" são reprovados + potencialmente ilegais. Usar "rastreio", "previsão", "autoconhecimento".
