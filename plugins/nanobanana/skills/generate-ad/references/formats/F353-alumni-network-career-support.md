---
id: F353
template_version: 2.0
name: Alumni Network / Career Support
category: EdTech, Courses & Coaching
subcategory: Post-Purchase Value & Community
industry: education
ad_type: static
angles:
- prova-social-comunidade
- value-stack
- network
- autoridade
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- high-ticket
- objecao-valor
- retargeting
avoid_for:
- cold-audience
- low-ticket-impulso
- premium-luxo
event_tags:
- launch
- enrollment-season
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
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — grid de fotos de pessoas parece anúncio, não editorial
  - id: taboola_feed_square
    reason: Native — mosaic de avatares viola native content
  - id: taboola_midarticle
    reason: Native — formato de celebração de comunidade é promocional
  - id: yt_masthead
    reason: 16:9 — grid de avatares perde densidade em wide; formato é portrait-first
  - id: gdn_leaderboard
    reason: 728x90 — não cabe grid + estatística + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — ilegível
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — avatares ficam borrados
  - id: fb_marketplace
    reason: Marketplace é retail — comunidade de alunos fica deslocada
template_color_defaults:
  BG_PRIMARY: '#F5F1E8'
  BG_SECONDARY: '#0F172A'
  BORDER: '#D4AF37'
  TEXT_PRIMARY: '#D4AF37'
  TEXT_PRIMARY_2: '#064E3B'
  ACCENT: '#10B981'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
---

# Alumni Network / Career Support

Anúncio estático que mostra a força da comunidade/rede de ex-alunos — grid de rostos reais, número total de membros em destaque, benefícios pós-compra listados. Usar para cursos high-ticket onde o "depois da compra" vende tanto quanto o conteúdo.

## Psicologia

- **Prova social por pertencimento:** ver 20+ rostos sorridentes cria sinal "essas pessoas são iguais a mim e estão felizes" — reduz risco percebido em 40-55%.
- **Value stack invisível:** transformar "curso" em "curso + comunidade + suporte + network" multiplica a percepção de valor sem alterar o preço.

## Visual DNA

**Paleta (uso exato):**
- Fundo: creme institucional (#F5F1E8) ou azul noturno (#0F172A)
- Grid de avatares: fotos reais em círculos, bordas finas douradas (#D4AF37, 2px)
- Número grande da comunidade ("+1.200 alunos"): dourado (#D4AF37) ou verde escuro (#064E3B)
- Headline: preto carvão (#0A0A0A) ou branco (#FFFFFF) no fundo escuro
- Bullets de benefícios: verde vivo (#10B981) para checks
- CTA: preto (#000000) com texto branco

**Tipografia:**
- Headline: Montserrat Bold caixa alta, 2 linhas
- Número da rede: sans-serif ultra-bold condensada (Anton, Bebas Neue) — dominante
- Label da rede ("ALUNOS DOURAVITA"): Inter Bold uppercase letter-spacing largo
- Bullets: Inter Medium
- CTA: Montserrat Bold

**Iluminação:** avatares devem ser fotos reais com iluminação homogênea — preferir compressão sutil de contraste para unificar grid diverso. Não gerar avatares fake no prompt; o formato pede fotos de alunos reais adicionadas em pós.

**Fundo:** sólido com 3% noise warm. Opcional: pattern geométrico muito sutil em diagonal (overlay 5% opacidade) — sensação de "tecido" institucional.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Headline topo 15%: "ENTRE PARA UMA COMUNIDADE DE +1.200 ALUNOS"
2. Grid de avatares centro-esquerda (45% da largura, 55% da altura):
   - 5 colunas x 4 linhas de círculos (20 avatares) — ou 4x3 (12 avatares) em layouts mais compactos
   - Avatares circulares com borda dourada fina
3. Área direita (45% da largura):
   - Número gigante "+1.200" em dourado (25% da altura)
   - Label abaixo: "ALUNOS ATIVOS"
   - 3 bullets com check verde: "Grupo privado no WhatsApp" / "Mentorias mensais ao vivo" / "Network vitalício"
4. CTA base 10%: "ENTRAR NA COMUNIDADE"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: avoid top 250px and bottom 250px
- Top 10%: Headline centralizado
- 10-35%: Grid de avatares 4x3 centralizado
- 35-55%: Número gigante + label
- 55-80%: 3 bullets de benefícios stack vertical
- 80-90%: CTA full-width

**16:9:** NÃO SUPORTADO. Grid de avatares + estatística vertical não aproveita o wide — preferir F352 (Comparison) ou formato de carrossel para yt_masthead.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a warm community-proof ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} alumni network.

COMPOSITION (horizontal community layout):
- Background: solid {BACKGROUND_COLOR} ({BG_PRIMARY} warm cream OR {BG_SECONDARY} deep navy), with subtle 3% film grain and optional 5% opacity diagonal linen pattern overlay
- Top 12-18% area: headline "{HEADLINE}" in {HEADLINE_COLOR} bold uppercase, Montserrat Bold, 2 lines max, centered
- Left 45% width: grid of {AVATAR_COUNT} circular portrait placeholders (5 columns x 4 rows, or 4x3 for tighter), each circle 80-100px diameter with 2px thin {BORDER} border. Use diverse adult faces (ages 45-70 for the brand target audience), smiling, varied ethnicities, varied hair colors, photorealistic portrait style, natural soft lighting, slightly muted color grading to unify the grid aesthetically
- Right 45% width vertical stack:
 - Giant number "{COMMUNITY_NUMBER}" in {TEXT_PRIMARY} or {TEXT_PRIMARY_2} ultra-bold condensed sans-serif (Anton / Bebas Neue), occupying 30% of image height
  - Label below: "{COMMUNITY_LABEL}" (ex: "ALUNOS ATIVOS", "MEMBROS DA COMUNIDADE") in {HEADLINE_COLOR} Inter Bold uppercase letter-spacing wide
 - Below label: 3 benefit bullet points "{BENEFIT_1}", "{BENEFIT_2}", "{BENEFIT_3}" each prefixed with a {ACCENT} checkmark flat icon
- Bottom 10%: centered CTA button "{CTA_TEXT}" in {CTA_BG} with white bold text, rectangular rounded corners

STYLE:
- Warm institutional-community feel, prestige + belonging vibe
- All text elements solid flat colors, correct spelling mandatory
- Faces are photorealistic but uniform in lighting (compressed contrast for grid harmony)
- Scroll-stopping: number and headline readable at Instagram thumbnail
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Community number + label
2. Headline
3. Avatar grid (at least 6 visible avatars)
4. CTA
5. 3 benefit bullets
6. Bottom disclaimer (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical community stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 8-16%: Headline centered
- 16-40%: Avatar grid 4 columns x 3 rows centered
- 40-58%: Giant community number + label centered
- 58-82%: 3 benefit bullets stacked vertically
- 82-92%: CTA full-width

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Bootcamp Longevidade Douravita"` |
| `PRODUCT_CATEGORY` | sim | `"digital-course"` | `"digital-course"` / `"coaching"` / `"membership"` |
| `PRODUCT_STYLE` | sim | `"institutional-warm"` | `"institutional-warm"` / `"modern-community"` |
| `HEADLINE` | sim | — | `"ENTRE PARA UMA COMUNIDADE\nDE +1.200 ALUNOS"` |
| `COMMUNITY_NUMBER` | sim | — | `"+1.200"` |
| `COMMUNITY_LABEL` | sim | `"ALUNOS ATIVOS"` | `"ALUNOS ATIVOS"` / `"MEMBROS DOURAVITA"` |
| `AVATAR_COUNT` | sim | `"20"` | `"12"` / `"16"` / `"20"` |
| `BENEFIT_1` | sim | — | `"Grupo privado no WhatsApp"` |
| `BENEFIT_2` | sim | — | `"Mentorias mensais ao vivo"` |
| `BENEFIT_3` | sim | — | `"Network vitalício entre alunos"` |
| `BACKGROUND_COLOR` | sim | `"#F5F1E8"` | `"#F5F1E8"` / `"#0F172A"` |
| `HEADLINE_COLOR` | sim | `"#0A0A0A"` | `"#0A0A0A"` / `"#FFFFFF"` |
| `CTA_TEXT` | não | `"ENTRAR NA COMUNIDADE"` | `"QUERO FAZER PARTE"` |
| `TONE` | sim | `"warm-prestige"` | `"warm-prestige"` / `"empowering"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (comunidade):**
```
+1.200 pessoas entre 55 e 78 anos que estão levando a segunda metade da vida mais a sério.

Grupo privado no WhatsApp.
Mentorias mensais com médico da longevidade.
Network vitalício.

Você não entra num curso. Entra numa comunidade.
```

**Primary Text — Variação B (pertencimento):**
```
Ninguém fala disso:

O maior valor do Bootcamp Longevidade não é o conteúdo.
É o grupo de +1.200 alunos trocando dicas, receitas e resultados todo dia.

Entre e você vai entender.
```

**Primary Text — Variação C (direta):**
```
Curso + comunidade + mentorias ao vivo + network vitalício.
Tudo por 12x R$ 29.

Entre na comunidade Douravita. Link na bio.
```

**Título do anúncio (headline):**
- A: `+1.200 alunos em comunidade ativa`
- B: `Você nunca estuda sozinho`
- C: `Entre para a rede Douravita`

## Variações A/B do Formato

1. **V1 — Fundo Azul Noturno:** troque creme por #0F172A; texto branco, dourado permanece. Percebido como "premium members-only club" — ideal para high-ticket.
2. **V2 — Destaque Único Grande:** em vez do grid de 20 avatares, 1 foto grande de um aluno-destaque com quote curto abaixo + número da rede. Converte melhor em retargeting quente.
3. **V3 — Avatares com Cidades:** cada avatar com pequeno label "São Paulo", "Recife", "Porto" — mostra geografia da rede. Ativa pertencimento regional.

## Compliance (BR)

- **LGPD:** usar foto real de aluno exige consentimento explícito por escrito para uso em peça publicitária. Sem consentimento → risco de multa ANPD. Na produção, manter contrato assinado de cessão de imagem.
- **CDC Art. 37:** número de alunos (+1.200) deve ser verdadeiro. Inflar vira propaganda enganosa. Mantenha registro auditável.
- **Meta Ads:** grids com muitas fotos de pessoas podem disparar review manual — manter aparência natural, não parecer stock photo óbvio.

## Export Specs

- Formato: PNG (preferido — nitidez dos avatares) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F353-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar:
- Fotos reais de alunos (use prompt para placeholders diversos; em produção substitua por fotos com consentimento em Figma)
- QR code
- Logo em miniatura (rodapé)
- Termos legais (LGPD, cessão de imagem)
- URL
- Seta dentro do CTA

## Erros Comuns

1. **Avatares de stock photo óbvios:** o cérebro detecta fake em 0.3s e a prova social vira anti-prova. Invista em fotos reais com consentimento.
2. **Número inflado sem base:** "+5.000 alunos" com apenas 200 matriculados é fraude. Mantenha números reais e auditáveis.
3. **Benefícios vagos:** "acesso à comunidade" não ancora. Cada bullet precisa ser concreto ("grupo WhatsApp ativo", "mentoria mensal com Dr. [Nome]").
