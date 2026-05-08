---
id: F200
template_version: 2.0
name: Data Privacy / Security Card
category: SaaS & Apps
subcategory: Trust & Security
industry: tech
ad_type: static
angles:
- confianca
- seguranca
- autoridade
- objection-handling
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- trust-building
- enterprise-signup
- objection-killer
avoid_for:
- cold-audience-entretenimento
- premium-luxo-fashion
- kids-apps
event_tags:
- lgpd-awareness
- gdpr-update
- data-privacy-day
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
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: taboola_feed_thumbnail
    name: Taboola Feed Thumb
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
  - id: gdn_medium_rectangle
    name: GDN Medium Rectangle
    aspect: 300x250
    pixels: 300x250
  unsupported:
  - id: gdn_leaderboard
    reason: 728x90 — não comporta hierarquia de selo + copy + CTA
  - id: gdn_mobile_banner
    reason: 320x50 — selo ilegível em altura <100px
  - id: gdn_large_mobile
    reason: 320x100 — idem mobile banner
  - id: fb_right_column
    reason: Low-res — símbolos de segurança perdem nitidez
template_color_defaults:
  BG_PRIMARY: '#0A1128'
  BG_SECONDARY: '#1A1A2E'
  TEXT_MUTED: '#CBD5E1'
  ACCENT: '#10B981'
  CTA_TEXT: '#10B981'
---

# Data Privacy / Security Card

Anúncio estático que transforma as medidas de privacidade e segurança do app ou serviço em argumento de venda visual. Usar quando o prospect tem medo de fornecer dados (saúde, finanças, kids), quando LGPD/GDPR está em alta, ou como peça de objection-handling para warm audience.

## Psicologia

- **Redução de risco percebido:** ameaça de vazamento de dados é dor top-of-mind em 2024+. Mostrar escudo + selos desarma o freio de entrada.
- **Autoridade por símbolo:** ícones de cadeado, escudo e selos de certificação (SOC 2, LGPD) funcionam como prova social institucional sem precisar de texto longo.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente azul-marinho profundo (#0A1128 → #1A1A2E) — sinaliza confiança, bancos, seriedade
- Cor de destaque (escudo/cadeado): verde esmeralda #10B981 ou azul elétrico #3B82F6
- Texto principal: branco puro (#FFFFFF)
- Texto secundário: cinza claro (#CBD5E1)
- CTA: branco sólido com texto azul-marinho OU verde #10B981 com texto branco

**Tipografia:**
- Headline: Inter Bold / Montserrat Bold, caixa alta ou title case — 42-56pt
- Subheadline: Inter Regular 22-28pt
- Micro-copy dos selos: Inter Medium 14-16pt
- CTA: Inter SemiBold 20-24pt

**Iluminação:** ambiente escuro com key light azul frio a 30° pelo topo, gerando rim light sutil no ícone de escudo central. Glow suave #10B981 emanando do cadeado (inner glow 20px).

**Shadow:** drop shadow do escudo 45°, blur 32px, preto 40% opacidade — dá volume sem poluir.

**Fundo:** gradiente + **5-8% noise/grain** + leve hexágono wireframe no background (0.15 opacidade) — estética tech sem virar clichê blockchain.

**Saturação:** baixa-média, paleta contida. Apenas o elemento de destaque (escudo verde/azul) vibra.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Headline top (top 15-20%): máximo 6 palavras, branco bold
2. Subheadline abaixo (20-25%): 1 linha explicativa
3. Ícone hero de escudo ou cadeado centralizado (35-55%), com glow verde/azul
4. Trust badges row (55-70%): 3-4 selos lado a lado — "LGPD", "SSL 256-bit", "SOC 2", "ISO 27001"
5. Lista curta de benefícios (70-85%): 3 bullets com ícones de check verde
6. CTA retangular bottom (85-95%): full-width

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-25%: Headline centralizado
- 25-45%: Ícone de escudo dominante (maior que no 4:5)
- 45-60%: 3 selos empilhados verticalmente
- 60-80%: 3 bullets de benefício
- 80-90%: CTA full-width

**16:9 (wide — yt_masthead, taboola, gdn_medium_rectangle):**
- Layout split: esquerda 40% = escudo + selos; direita 60% = headline + sub + CTA empilhados
- Badge row em linha horizontal única
- Suportado porque o formato não depende de produto hero volumétrico

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-trust Data Privacy and Security ad card in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}.

COMPOSITION (horizontal layout):
- Background: deep navy gradient from {BG_PRIMARY} to {BG_SECONDARY}, subtle 6% film grain, faint hexagonal wireframe pattern overlay at 0.15 opacity for tech aesthetic
- Top 15-20%: Headline "{HEADLINE}" in white Inter Bold uppercase, max 2 lines, centered or left-aligned per PRODUCT_STYLE
- Subheadline right below: "{SUBHEADLINE}" in {TEXT_MUTED}, Inter Regular
- Center (35-55% of frame): large 3D-rendered shield or padlock icon, brushed metal finish with emerald {ACCENT} inner glow, rim light from top-left at 30 degrees, drop shadow at 45 degrees 32px blur 40% opacity
- Trust badges row (55-70%): 3 to 4 rectangular or circular badges aligned horizontally with icons and short labels "{BADGES_LIST}", monochrome white line-art icons on dark background, uniform sizing
- Benefit list (70-85%): 3 bullet points with small emerald check icons, each bullet "{BULLET_N}" in white Inter Medium 20pt
- Bottom 85-95%: CTA button "{CTA_TEXT}" — solid white pill button with deep navy text, or emerald {CTA_TEXT} with white text per PRODUCT_STYLE
- Fine micro-copy "{COMPLIANCE_NOTE}" in 14pt light gray at bottom edge (optional)

STYLE:
- Enterprise SaaS aesthetic, trustworthy, clean, institutional — think Stripe, 1Password, Notion Enterprise
- All typography solid flat colors, correct spelling mandatory
- Only the shield icon has 3D rendering and light — everything else is flat UI
- High contrast for mobile legibility, avoid glassmorphism clutter
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Shield/padlock hero icon
2. Headline
3. Trust badges row
4. CTA button
5. Benefit bullets
6. Compliance note

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-25%: Headline centered, white Inter Bold
- 25-45%: Shield/padlock icon enlarged, dominant center
- 45-60%: Three trust badges stacked vertically, each with icon + short label
- 60-80%: Three benefit bullets with check icons
- 80-90%: Full-width CTA button

Everything else (palette, icon style, typography) identical to base.
```

### Override 16:9 (Taboola / YouTube Masthead)

```
Replace COMPOSITION with side-by-side split:
- Left 40%: shield icon + 3 horizontal badges beneath
- Right 60%: Headline (top), subheadline, 2 bullets, CTA button stacked vertically
- Subtle vertical divider line in #3B82F6 at 20% opacity between the two halves

Palette, lighting, typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Banco Inter Kids"` |
| `PRODUCT_CATEGORY` | sim | — | `"fintech-app"` (fintech/health-app/saas/kids-app) |
| `PRODUCT_STYLE` | sim | `"enterprise"` | `"enterprise"` / `"minimalist"` / `"playful-safe"` |
| `HEADLINE` | sim | — | `"SEUS DADOS\nESTÃO BLINDADOS"` |
| `SUBHEADLINE` | sim | — | `"Criptografia de ponta usada por bancos"` |
| `BADGES_LIST` | sim | — | `"LGPD Compliant, SSL 256-bit, SOC 2 Type II, ISO 27001"` |
| `BULLET_1` | sim | — | `"Nenhum dado vendido a terceiros"` |
| `BULLET_2` | sim | — | `"Exclusão total em 1 clique"` |
| `BULLET_3` | sim | — | `"Auditoria externa anual"` |
| `CTA_TEXT` | sim | `"CONHECER MAIS"` | `"CRIAR CONTA SEGURA"` |
| `COMPLIANCE_NOTE` | não | — | `"Certificados verificáveis no site"` |
| `TONE` | sim | `"institutional"` | `"institutional"` / `"reassuring"` / `"tech-forward"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (reasseguramento direto):**
```
Seu histórico de saúde fica só com você. Ponto.

Na Área do Paciente Douravita, seus dados são criptografados de ponta a ponta e armazenados em servidor no Brasil, em total conformidade com a LGPD.

✅ Nenhum dado compartilhado com terceiros
✅ Exclusão da conta em 1 clique
✅ Auditoria externa independente anual

Cadastro gratuito.
```

**Primary Text — Variação B (autoridade técnica):**
```
A mesma criptografia usada por bancos para proteger seus dados bancários — agora protegendo seu histórico de suplementação.

Área do Paciente Douravita é certificada ISO 27001 e compliant com a LGPD desde o primeiro dia.

Crie sua conta segura.
```

**Primary Text — Variação C (educativa / LGPD):**
```
A LGPD te dá o direito de saber onde seus dados estão. Nós te damos a transparência.

Servidor no Brasil. Criptografia ponta a ponta. Auditoria externa pública.

Seu histórico, suas regras.
```

**Título do anúncio (headline):**
- A: `Seus dados, protegidos por criptografia bancária`
- B: `LGPD compliant + ISO 27001`
- C: `Histórico de saúde privado de verdade`

## Variações A/B do Formato

1. **V1 — Escudo Verde Dominante:** ícone central de escudo em emerald #10B981 ocupando 45% da altura, fundo navy uniforme sem hexágonos. Percebido como "simples e seguro" (ideal para audiências 55+ que estranham estética techy).
2. **V2 — Badge-First:** remove o escudo central e eleva a row de 4 selos a 40% da altura do frame, headline em cima. Funciona quando o prospect já conhece marca — prova é o driver.
3. **V3 — Split Dashboard:** metade esquerda mostra mockup de tela do app com cadeado visível; metade direita lista benefícios. Mais concreto, melhor para lead-gen de SaaS enterprise.

## Compliance (BR)

- **LGPD:** nunca afirmar "100% seguro" ou "invulnerável" — usar linguagem probabilística ("criptografia de ponta", "em conformidade com", "auditoria anual"). Afirmação absoluta pode gerar exposição em caso de incidente.
- **Meta Ads:** claims de certificação (SOC 2, ISO 27001, LGPD) devem ser verdadeiros e verificáveis — Meta pode solicitar prova. Landing page deve exibir os selos e datas de auditoria.
- **Produto saúde (Douravita):** dados de saúde são categoria sensível na LGPD (Art. 5º, II). Linkar para política de privacidade específica para dados de saúde; não apenas política geral.

## Export Specs

- Formato: PNG (preferido) ou JPG 90%
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F200-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logos oficiais dos selos (LGPD badge oficial, ISO 27001 logo registrado)
- Ícone/seta do botão CTA
- Logo Douravita em miniatura no rodapé
- URL curta de verificação dos certificados
- QR code para política de privacidade
- Data da última auditoria (atualizada manualmente)

## Erros Comuns

1. **Claim absoluto:** "100% seguro" ou "impossível de hackear" — Meta reprova e gera risco legal. Sempre usar linguagem probabilística.
2. **Selos inventados:** badges de certificação sem certificação real equivalem a propaganda enganosa. Só listar o que o produto realmente tem.
3. **Excesso de jargão:** "AES-256-GCM com HMAC-SHA3" não vende — traduzir para "criptografia usada por bancos" ou "o mesmo nível do WhatsApp".
