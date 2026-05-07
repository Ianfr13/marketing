---
id: F175
template_version: 2.0
name: Partner / Channel Card
category: SaaS & Lead Gen
subcategory: Integration & Ecosystem
industry: tech
ad_type: static
angles: [integracao, co-marketing, autoridade-associada, ecossistema]
funnel_stages: [mofu]
audience_temp: [warm]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [co-marketing, integration-announcement, authority-transfer, enterprise-signal]
avoid_for: [cold-audience-broad, hard-conversion-bofu, consumer-lifestyle]
event_tags: [partnership-launch, integration-go-live, ecosystem-push]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: horizontal }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350" }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumbnail", aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,          name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
    - { id: gdn_billboard,        name: "GDN Billboard",          aspect: "16:9", pixels: "970x250" }
  unsupported:
    - { id: ig_reels_cover,         reason: "Reels cover prioriza rosto/imagem; handshake visual não performa" }
    - { id: taboola_midarticle,     reason: "Native — co-branded layout é ad-like" }
    - { id: gdn_leaderboard,        reason: "728x90 — 2 logos + headline ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para co-branding" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res — logos perdem detalhe" }
---

# Partner / Channel Card

Anúncio estático de co-branding: dois logos lado-a-lado com um sinal de união (×, +, handshake ícone) e headline anunciando integração, parceria ou canal oficial. Usar para "agora você usa o [Produto A] dentro do [Produto B]", acordos de revenda ou integrações técnicas.

## Psicologia

- **Transferência de autoridade:** associar-se a marca reconhecida emprestra credibilidade instantânea — útil para marcas novas em mercado maduro.
- **Redução de risco percebido:** ver que a marca "já fala a língua" do parceiro reduz fricção técnica/comercial no prospect.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente entre as duas brand colors, ou preto premium (#0A0A0A) / branco (#FFFFFF) neutro
- Headline: alto contraste com fundo
- Conector (× + /): tipografia ou ícone slim — nunca decorativo pesado
- CTA: brand color do anunciante (não do parceiro)

**Tipografia:**
- Headline: Inter Bold 42-54pt, tight tracking
- Nomes das marcas (se textual): Inter Medium 24pt
- Sinal conector: mesma família ou ícone minimal
- CTA: Inter Semibold caixa alta

**Iluminação:** sem produto físico — foco em logos. Se logos forem inseridos como vetor, zero textura. Se gerados como placeholders, mencionar "placeholder logo mark" no prompt para substituir em pós.

**Fundo:** solid, gradient brand-to-brand, ou split vertical (metade com brand A color, metade com brand B). 3% grain evita banding.

**Tratamento do conector:** "×" ou "+" grande centralizado entre os dois logos, alto peso tipográfico, ou ícone de handshake minimal. Nunca ambos simultâneos.

## Layout por Aspect Ratio

**1:1 (horizontal — ig_explore, fb_marketplace) — RECOMMENDED:**
1. Topo (0-20%): Pill pequena "NOVA PARCERIA" / "INTEGRAÇÃO OFICIAL"
2. Meio (20-60%): Logo A à esquerda (30% largura), conector "×" central (10%), Logo B à direita (30% largura) — todos alinhados verticalmente, padding de 48px
3. 60-78%: Headline em 2 linhas ("Agora Produto A integra com Produto B")
4. 80-90%: CTA outline
5. 90-100%: Micro-copy "disponível a partir de [data]"

**4:5 (horizontal — ig_feed, fb_feed):**
- Mesma estrutura do 1:1, ajustando altura da headline para ocupar mais espaço

**9:16 (vertical — ig_stories, fb_stories):**
- Safe zones: evitar top 250px e bottom 250px
- 15-25%: Pill "NOVA PARCERIA"
- 25-55%: Logo A topo, "×" central, Logo B embaixo (stack vertical em vez de horizontal)
- 55-80%: Headline em 2-3 linhas
- 80-92%: CTA pill
- 92-100%: Data de disponibilidade

**16:9 (wide — yt_masthead, taboola, gdn_billboard):** SUPORTADO. Logos bem separados horizontalmente com muito respiro, headline à direita. Ideal para comunicar ecosystem play em billboards.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a co-branded Partner / Channel Card ad in {ASPECT_RATIO} aspect ratio announcing {BRAND_A_NAME} plus {BRAND_B_NAME}.

COMPOSITION (co-brand layout):
- Background: smooth linear gradient from {BRAND_A_COLOR} on left to {BRAND_B_COLOR} on right, 3% film grain, no banding
- Top (8-18%): small pill tag "{PARTNERSHIP_LABEL}" in uppercase Inter Medium with +4% tracking, solid white fill 20% opacity, centered
- Middle (22-58%): three elements horizontally centered:
  - Left (22-40% width): simple rounded square placeholder containing "{BRAND_A_LOGO_DESC}" — logo mark style, clean vector aesthetic, solid fill
  - Center (42-58% width): massive connector glyph "×" in Inter Bold, 200pt, color #FFFFFF with subtle 60% opacity, centered vertically
  - Right (60-78% width): simple rounded square placeholder containing "{BRAND_B_LOGO_DESC}" — logo mark style
- 62-78%: headline "{HEADLINE}" in Inter Bold, max 8 words, white #FFFFFF, centered, tight tracking
- 82-91%: outline CTA button "{CTA_TEXT}" with 2px white border, transparent fill, white bold text
- 93-100%: small availability micro-copy "{AVAILABILITY_LINE}" in white 70% opacity

STYLE:
- Clean co-marketing aesthetic, think partner press releases from Stripe/Shopify
- Two brand zones visually balanced, connector is minimal but strong
- Zero decorative elements beyond pill, logos, connector, headline, CTA
- All text with correct spelling mandatory
- Mobile-first legibility
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Two brand logos with connector
2. Headline
3. Partnership pill
4. CTA button
5. Availability micro-copy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-25%: Partnership pill centered
- 25-40%: Brand A logo placeholder centered, large
- 40-50%: "×" connector centered, large
- 50-65%: Brand B logo placeholder centered
- 65-82%: Headline in 2-3 lines
- 82-93%: CTA pill full-width
- 93-100%: Availability micro-copy

Keep palette and typography identical to base.
```

### Override 16:9 (Taboola / Masthead / Billboard)

```
Replace COMPOSITION with two-zone horizontal layout:
- Left zone (0-40% width): Brand A logo placeholder centered vertically
- Center (40-50%): "×" connector huge, vertical centered
- Right zone (50-90% width): vertical stack - partnership pill (top), headline (middle), CTA button (bottom)
- Availability micro-copy at absolute bottom edge

Keep palette identical to base, but adjust gradient to vertical (brand A top, brand B bottom) to suit wide crop.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_A_NAME` | sim | — | `"Douravita"` |
| `BRAND_B_NAME` | sim | — | `"Smart Fit"` |
| `PRODUCT_CATEGORY` | sim | — | `"SaaS"` / `"health-supplement"` / `"fintech"` |
| `PRODUCT_STYLE` | sim | `"premium-technical"` | `"premium-technical"` / `"minimalist"` / `"enterprise-serious"` |
| `HEADLINE` | sim | — | `"Agora na academia, você pega sua creatina"` |
| `PARTNERSHIP_LABEL` | sim | — | `"NOVA PARCERIA"` / `"INTEGRAÇÃO OFICIAL"` / `"DISPONÍVEL AGORA"` |
| `BRAND_A_LOGO_DESC` | sim | — | `"minimalist wordmark D with leaf accent"` |
| `BRAND_B_LOGO_DESC` | sim | — | `"bold red wordmark Smart Fit"` |
| `CTA_TEXT` | sim | `"SAIBA COMO FUNCIONA"` | `"VER UNIDADES"` |
| `AVAILABILITY_LINE` | não | `"disponível a partir de hoje"` | `"em todas as unidades"` |
| `BRAND_A_COLOR` | sim | — | `"#1A1A2E"` |
| `BRAND_B_COLOR` | sim | — | `"#E30613"` |
| `TONE` | sim | `"announcement"` | `"announcement"` / `"celebration"` / `"serious"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (direta):**
```
Agora você pega sua creatina Douravita na própria academia.

A partir desta semana, 120 unidades da Smart Fit vendem creatina Douravita direto no balcão.

Veja as unidades participantes no link.
```

**Primary Text — Variação B (praticidade):**
```
A gente tirou a desculpa: "esqueci de comprar creatina".

Agora ela tá na academia onde você já treina. Smart Fit + Douravita.

Confere a lista de unidades que já vendem.
```

**Primary Text — Variação C (anúncio institucional):**
```
Parceria nova: Smart Fit + Douravita.

A creatina que +8 mil pessoas usam todo mês agora tá disponível na academia que te acompanha. 120 unidades. Brasil todo.

Link pra ver onde achar.
```

**Título do anúncio (headline):**
- A: `Douravita × Smart Fit`
- B: `Creatina agora na academia`
- C: `Nova parceria oficial`

## Variações A/B do Formato

1. **V1 — Split Vertical:** dividir canvas 50/50 com brand A à esquerda (cor + logo) e brand B à direita (cor + logo), headline atravessando o meio. Mais editorial, menos tech.
2. **V2 — Dark Unified:** fundo preto #0A0A0A, ambas as marcas em branco, um único "×" dourado (#D4AF37) central. Estética "parceria premium".
3. **V3 — Handshake Ícone:** substituir "×" por ícone de handshake ou aperto de mão estilizado. Mais humano, menos tech — use quando a parceria for B2C emocional.

## Compliance (BR)

- **CDC Art. 37:** se anunciar disponibilidade "em 120 unidades", lista real precisa estar acessível no link. Caso contrário, propaganda enganosa.
- **Meta Ads:** uso de marca de terceiro (Smart Fit) exige autorização contratual. Guardar contrato / term sheet antes de subir.
- **Saúde (Douravita):** associação com academia pode insinuar endosso técnico — evitar claims de performance esportiva sem disclaimer.

## Export Specs

- Formato: PNG (logos em vetor crisp) preferível; JPG 90% aceitável (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F175-{brandA-slug}-x-{brandB-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logos das duas marcas em vetor real (modelo aproxima mas não reproduz brand identity fiel)
- QR code
- URL / short link da landing da parceria
- Termos legais ("*sujeito a disponibilidade por unidade")
- Badges regulatórios (ANVISA)
- Data exata de lançamento em fine print

## Erros Comuns

1. **Logos desalinhados:** visualmente o desequilíbrio mata a leitura "paridade". Os dois blocos de logo devem ter mesma altura e peso óptico.
2. **Headline genérica:** "Uma nova era" é vazio. A headline precisa dizer o BENEFÍCIO concreto da parceria para o usuário final.
3. **Usar logo de parceiro sem autorização:** risco jurídico + suspensão do ad. Sempre ter contrato antes.
