---
id: F176
template_version: 2.0
name: Migration / Switching Offer
category: SaaS & Lead Gen
subcategory: Competitive Conquest
industry: multi
ad_type: static
angles: [comparacao, switching-incentive, comparacao-concorrente, risk-reversal]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [conquest-campaign, competitive-switching, churn-competitor, upgrade-path]
avoid_for: [cold-audience-broad, brand-awareness-soft, premium-luxo]
event_tags: [migration-offer, switch-deal, competitive-push]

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
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — comparação explícita viola editorial" }
    - { id: taboola_feed_square,    reason: "Native — CTA agressivo reprovado" }
    - { id: taboola_midarticle,     reason: "Native — tom competitivo é ad-like" }
    - { id: yt_masthead,            reason: "Formato 16:9 quebra comparação split" }
    - { id: gdn_leaderboard,        reason: "728x90 — comparação não cabe" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para 2 colunas" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res — comparação perde legibilidade" }
---

# Migration / Switching Offer

Anúncio estático que oferece incentivo claro para trocar de concorrente — tipicamente split visual "Antes (concorrente) vs Agora (nossa marca)" com bônus de migração (mês grátis, desconto, onboarding assistido). Usar em conquest campaigns e retargeting de lookalikes de base inimiga.

## Psicologia

- **Custo afundado invertido:** ao oferecer bônus compensatório (mês grátis, migração gratuita), o anúncio neutraliza o custo psicológico de "já paguei o outro".
- **Comparação lado-a-lado:** o cérebro processa diferença binária mais rápido que lista de features — aumenta clareza da decisão.

## Visual DNA

**Paleta (uso exato):**
- Lado "antes" (concorrente/status quo): cinza frio (#64748B), bege apagado (#D6C7B0) ou vermelho suave de alerta (#FCA5A5)
- Lado "agora" (sua marca): brand color saturada — azul vivo (#2563EB), verde (#10B981) ou brand color principal
- Acento/CTA: amarelo impacto (#FFD60A) ou brand complementar
- Texto: preto (#0A0A0A) ou branco (#FFFFFF) por contraste de lado

**Tipografia:**
- Labels "ANTES / AGORA": Inter Bold caixa alta 14pt tracking +6%
- Headline central: Inter Bold 40-48pt
- Feature comparison rows: Inter Medium 18pt
- Oferta/bônus badge: Inter Black 22pt dentro de pill amarela
- CTA: Inter Semibold 20pt caixa alta

**Iluminação:** sem produto físico hero. Se houver screenshots de UI (do antes e do depois), flat mockup style, drop shadow soft a 90°, blur 16px, opacity 10%.

**Fundo:** split vertical bem visível (linha de separação sutil 1px ou gap de 16px). Cada lado tem sua cor dominante. Adicionar 3% grain para evitar banding em cores chapadas.

**Tratamento dos ícones ✓ ✗:** flat style, verde sólido para ✓ do lado "agora", cinza claro para ✗ do lado "antes". Nunca emoji nativo — ícone vetor.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Topo (0-14%): Headline central atravessando os dois lados ("Troca e ganha 2 meses grátis")
2. Meio (14-75%): Split vertical
   - Esquerda (0-48% largura): label "ANTES" + nome/logo do concorrente (ou "Seu plano atual") + 3 bullets de dor (✗)
   - Direita (52-100% largura): label "AGORA" + sua marca + 3 bullets de ganho (✓)
3. 75-85%: Pill com oferta de migração ("2 MESES GRÁTIS NA TROCA")
4. 85-94%: CTA "MIGRAR AGORA"
5. 94-100%: Risk reversal ("migração em 15 min, sem perder dados")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- 15-22%: Headline
- 22-48%: Bloco "ANTES" — label + marca + 3 bullets
- 48-54%: Divisor horizontal com seta pra baixo
- 54-80%: Bloco "AGORA" — label + marca + 3 bullets
- 80-88%: Pill de oferta
- 88-95%: CTA pill
- 95-100%: Risk reversal

**16:9:** NÃO SUPORTADO. Split vertical esmaga features na largura. Usar formato de 1 coluna com timeline antes→depois para placements wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Migration / Switching Offer ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}, inviting users to switch from {COMPETITOR_NAME_OR_GENERIC}.

COMPOSITION (split-comparison layout):
- Background: vertical split with thin 1px divider line at 50% width
  - Left half: {BEFORE_BG_COLOR} (muted gray or pale red) with 3% film grain
  - Right half: {AFTER_BG_COLOR} (vibrant brand color) with 3% film grain
- Top band spanning both halves (6-18%): headline "{HEADLINE}" in Inter Bold, max 8 words, color adapts per half (dark on left, white on right), centered
- Left column (22-72%):
  - Label "ANTES" in Inter Bold uppercase tracking +6%, color #64748B
  - Competitor brand label or "{COMPETITOR_NAME_OR_GENERIC}" in Inter Medium 24pt
  - Three pain bullets with ✗ icons in muted gray, one per line:
    - "{BEFORE_PAIN_1}"
    - "{BEFORE_PAIN_2}"
    - "{BEFORE_PAIN_3}"
- Right column (22-72%):
  - Label "AGORA" in Inter Bold uppercase tracking +6%, color white or contrast
  - Brand name "{BRAND_NAME}" in Inter Medium 24pt
  - Three gain bullets with ✓ icons in {ACCENT_GREEN}:
    - "{AFTER_GAIN_1}"
    - "{AFTER_GAIN_2}"
    - "{AFTER_GAIN_3}"
- Middle band (76-84%): bright yellow #FFD60A pill spanning 70% width centered, black bold text "{MIGRATION_OFFER}", 16px padding
- Bottom band (86-93%): solid black pill CTA "{CTA_TEXT}" centered, white bold text
- Very bottom (94-100%): small risk reversal text "{RISK_REVERSAL}" centered

STYLE:
- Clean comparison aesthetic with clear visual hierarchy between sides
- Vivid contrast between "before" muted and "after" vibrant
- Flat icons (✓ ✗) as vector style, no emoji
- All text with correct spelling mandatory
- Mobile-first legibility, both sides readable at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline
2. Two comparison columns with bullets
3. Migration offer yellow pill
4. CTA button
5. Risk reversal micro-copy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stacked comparison:
- Safe zones: avoid top 250px and bottom 250px
- 15-22%: Headline centered
- 22-48%: "ANTES" block full-width with {BEFORE_BG_COLOR} background, label + competitor name + 3 pain bullets with ✗
- 48-54%: Divider row with down-arrow icon in accent color
- 54-80%: "AGORA" block full-width with {AFTER_BG_COLOR} background, label + brand + 3 gain bullets with ✓
- 80-88%: Yellow offer pill centered
- 88-95%: CTA pill
- 95-100%: Risk reversal

Keep palette, typography, icon style identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita Clube"` |
| `COMPETITOR_NAME_OR_GENERIC` | sim | — | `"Outros clubes"` / `"Sua farmácia"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` / `"SaaS"` / `"fintech"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"minimalist"` / `"playful"` |
| `HEADLINE` | sim | — | `"Troca e ganhe 2 meses de creatina grátis"` |
| `BEFORE_PAIN_1` | sim | — | `"Lembrar de ir à farmácia"` |
| `BEFORE_PAIN_2` | sim | — | `"Preço sobe toda promoção"` |
| `BEFORE_PAIN_3` | sim | — | `"Marca genérica sem laudo"` |
| `AFTER_GAIN_1` | sim | — | `"Chega em casa todo mês"` |
| `AFTER_GAIN_2` | sim | — | `"Preço travado de assinante"` |
| `AFTER_GAIN_3` | sim | — | `"Laudo de pureza em cada lote"` |
| `MIGRATION_OFFER` | sim | — | `"2 MESES GRÁTIS NA TROCA"` |
| `CTA_TEXT` | sim | `"MIGRAR AGORA"` | `"TROCAR E GANHAR"` |
| `RISK_REVERSAL` | não | `"Sem fidelidade. Cancele quando quiser."` | `"Ativação em 5 minutos"` |
| `BEFORE_BG_COLOR` | não | `"#F3F4F6"` | `"#FCA5A5"` (pale red) |
| `AFTER_BG_COLOR` | não | `"#2563EB"` | `"#10B981"` / brand color |
| `ACCENT_GREEN` | não | `"#10B981"` | — |
| `TONE` | sim | `"direct"` | `"direct"` / `"confident"` / `"urgent"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (direta):**
```
Se você compra creatina na farmácia ou em marketplace, olha só:

Ativa o Clube Douravita hoje e os 2 primeiros meses são por nossa conta.

Depois, R$ 69/mês com pureza laboratorial e entrega garantida.
```

**Primary Text — Variação B (provocativa):**
```
Ir na farmácia buscar creatina é o plano que ninguém escolhe — é o plano que a gente aceita.

A gente fez o Clube pra você escolher melhor. E os 2 primeiros meses ficam de graça pra quem migrar essa semana.
```

**Primary Text — Variação C (comparativa):**
```
Farmácia: R$ 120 o pote, precisa ir buscar, marca qualquer.
Clube Douravita: R$ 69/mês, chega em casa, laudo ANVISA.

Migra esta semana → 2 meses grátis. Link abaixo.
```

**Título do anúncio (headline):**
- A: `2 meses grátis na migração`
- B: `Troque e ganhe`
- C: `Da farmácia pro Clube`

## Variações A/B do Formato

1. **V1 — Icon-Led:** substituir bullets textuais por ícones grandes (ex: ícone de carro + casa para "entrega em casa"). Mais visual, CTR maior em cold.
2. **V2 — UI Screenshots:** mostrar screenshots reais lado-a-lado (app antigo vs app novo). Mais crível em SaaS; exige autorização se for concorrente.
3. **V3 — Testemunho Pequeno:** trocar pill de oferta por quote de cliente que migrou ("Troquei e não voltei mais — João, 58"). Humaniza, funciona melhor com audiência madura.

## Compliance (BR)

- **CDC Art. 37:** comparação com concorrente deve ser VERDADEIRA e COMPROVÁVEL. Comparação depreciativa genérica ("concorrentes são ruins") viola.
- **Meta Ads:** citar nome real de concorrente pode gerar denúncia. Preferir "outros clubes", "farmácia tradicional", "sua atual".
- **Saúde (Douravita):** comparação de "pureza" exige laudo real anexável; sem isso vira alegação enganosa ANVISA.

## Export Specs

- Formato: PNG (texto crisp) preferível; JPG 90% aceitável (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F176-{brand-slug}-migration-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo da marca em alta-fidelidade
- QR code
- Termos legais ("*oferta sujeita a análise")
- URL / short link
- Ícones vetor fino de ✓ ✗ se o modelo render errado
- Selos regulatórios (ANVISA, LGPD)

## Erros Comuns

1. **Citação direta de concorrente:** risco jurídico + suspensão Meta. Usar genérico ("seu plano atual", "outros").
2. **Bullets desbalanceados:** 5 bullets no "antes" vs 3 no "depois" confunde. Manter simetria 3x3.
3. **Oferta sem prazo:** se o bônus de migração não tem data, perde urgência. Sempre colocar "até [dia]" no copy, mesmo que o formato não mostre.
