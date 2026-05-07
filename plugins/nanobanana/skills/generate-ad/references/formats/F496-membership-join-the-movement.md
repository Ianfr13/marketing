---
id: F496
template_version: 2.0
name: Membership / Join the Movement
category: Nonprofit & Causes
subcategory: Recurring Giving & Membership
industry: multi
ad_type: static
angles: [tribe, identidade, recurring, community, belonging]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [lead-gen, recurring-donor-acquisition, brand-community, brand-awareness]
avoid_for: [premium-luxo, b2b-enterprise, flash-sale]
event_tags: [giving-tuesday, membership-drive, movement-launch]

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
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — apelo tribal não casa com editorial neutro" }
    - { id: taboola_feed_square,    reason: "Native — movement-brand não performa em contexto de notícia" }
    - { id: taboola_midarticle,     reason: "Native — mid-article pede sobriedade" }
    - { id: yt_masthead,            reason: "16:9 quebra stack do convite à tribo" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para benefícios + CTA tribal" }
    - { id: gdn_mobile_banner,      reason: "320x50 — insuficiente" }
    - { id: fb_right_column,        reason: "Low-res desktop destrói estética manifesto" }
---

# Membership / Join the Movement

Anúncio estático que transforma doação recorrente em filiação a um movimento — não é "dê R$ 30/mês", é "seja membro da tribo que acredita em X". Visual manifesto-style com grid de rostos, emblema do movimento e lista de benefícios exclusivos. Usar para captação de doadores recorrentes (core revenue de ONGs).

## Psicologia

- **Identidade social > transação:** pessoas doam recorrentemente por quem se tornam, não pelo que compram. O ato de "se filiar" ativa identidade ("eu sou membro do X") — retenção 4x maior que doação avulsa.
- **Benefícios tangíveis de pertencimento:** camiseta, newsletter exclusiva, lives com pesquisadores — não são perks, são marcadores de status dentro da tribo que justificam a permanência.

## Visual DNA

**Paleta (uso exato):**
- Fundo: preto manifesto #0A0A0A ou crema terracota #E8C9A8
- Texto primário: branco #FFFFFF (em preto) ou terracota escura #5C3A21 (em crema)
- Destaque: verde-ativismo #16A34A ou magenta manifesto #E11D48
- Emblema/selo: badge circular com ícone do movimento em ouro #D4A84B ou destaque
- CTA: destaque sólido com texto branco

**Tipografia:**
- Nome do movimento: sans-serif display bold (Druk, Anton, Montserrat Black)
- Headline/manifesto: sans-serif humanista (Inter Bold, Source Sans Bold)
- Lista de benefícios: sans-serif regular (Inter, DM Sans)

**Iluminação do grid de rostos:** se usar fotos de membros, tratamento duotone (preto+destaque), luz direta alto contraste. Senão, ilustrações flat de rostos diversos.

**Fundo:** preto liso com grain 6% cinematográfico OU crema terracota com textura de papel-cartão. Opcional: emblema circular grande de fundo translúcido 20%.

**Saturação:** alta no destaque, neutra no resto. Cores da tribo são a assinatura.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Topo: kicker small-caps branco "MOVIMENTO" ou ano de fundação "DESDE 2019"
2. Nome do movimento em display bold gigante (25% da altura), split em duas linhas
3. Emblema/selo circular ao lado ou sobreposto ao nome, em destaque
4. Grid horizontal de 5-6 rostos de membros (duotone) — estilo mosaico
5. Lista curta de 3 benefícios com bullets (✓) em destaque
6. CTA retangular destaque base: "Ser Membro · R$ 30/mês"
7. Prova social: "+12 mil membros ativos" abaixo do CTA

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 12%: kicker "MOVIMENTO · DESDE 2019"
- 12-32%: nome do movimento em display + emblema sobreposto
- 32-55%: grid vertical de 4-6 rostos de membros
- 55-75%: lista de 3 benefícios com checkmarks
- 75-86%: CTA full-width com valor recorrente
- 92%: prova social pequena

**16:9:** NÃO SUPORTADO. Formato precisa do grid vertical de rostos + lista. Para wide, usar F492.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a manifesto-style membership recruitment ad in {ASPECT_RATIO} aspect ratio for the "{MOVEMENT_NAME}" movement by {CAUSE_NAME}.

COMPOSITION (horizontal layout):
- Background: deep manifesto black #0A0A0A with subtle 6 percent cinematic grain, matte finish
- Top-center (8 percent): small-caps tracked kicker "{MOVEMENT_KICKER}" in white sans-serif
- Upper-center (25 percent height): movement name "{MOVEMENT_NAME}" in massive sans-serif display bold (Druk / Anton / Montserrat Black style), solid white, split in 2 lines, dramatic scale
- Adjacent to the name: circular emblem badge with minimal icon of "{MOVEMENT_SYMBOL}" in highlight color {HIGHLIGHT_COLOR}, thin white outline ring
- Middle (25 percent height): horizontal mosaic grid of 5-6 member portraits in duotone treatment (black shadows + {HIGHLIGHT_COLOR} midtones), diverse faces ages 25-65, tight packing
- Below grid (18 percent): three benefit lines, each starting with checkmark icon in {HIGHLIGHT_COLOR}, white sans-serif regular text — "{BENEFIT_1}", "{BENEFIT_2}", "{BENEFIT_3}"
- Bottom (12 percent): solid {HIGHLIGHT_COLOR} rectangular CTA button with white bold text "{CTA_TEXT}"
- Just below CTA: small social proof line "{SOCIAL_PROOF}" in white sans-serif regular smaller, centered

STYLE:
- Manifesto poster aesthetic, Criterion Collection polish, political-campaign energy
- All text elements use solid flat colors with correct spelling mandatory
- Only the duotone portraits have visual richness; everything else stays flat and bold
- Feels like a movement founders call to arms, not a donation pitch
- High contrast, scroll-stopping through scale and conviction
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Movement name
2. Emblem badge
3. CTA button with recurring price
4. Portrait grid
5. Benefits list
6. Social proof line

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-18%): small-caps kicker "{MOVEMENT_KICKER}" centered white
- 18-34%: movement name "{MOVEMENT_NAME}" in massive white display bold, 2 lines, with emblem badge overlapping right side
- 34-55%: vertical mosaic grid of 4-6 member portraits in duotone
- 55-78%: three benefit lines with checkmarks, centered, stacked vertically
- 78-88%: full-width CTA button in highlight color with white bold text including recurring price
- 93%: small social proof line centered white

Everything else (palette, grain, duotone treatment, tone) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `CAUSE_NAME` | sim | — | `"Instituto Douravita"` |
| `MOVEMENT_NAME` | sim | — | `"+55 ANOS ATIVOS"` |
| `MOVEMENT_KICKER` | sim | `"MOVIMENTO · DESDE 2019"` | `"ANO 7 · 12 MIL MEMBROS"` |
| `MOVEMENT_SYMBOL` | sim | — | `"stylized running figure"` |
| `HIGHLIGHT_COLOR` | sim | `"#16A34A"` | `"#16A34A"` / `"#E11D48"` / `"#F97316"` |
| `BENEFIT_1` | sim | — | `"Relatório científico mensal exclusivo"` |
| `BENEFIT_2` | sim | — | `"Lives quinzenais com pesquisadores"` |
| `BENEFIT_3` | sim | — | `"Camiseta oficial + adesivos do movimento"` |
| `CTA_TEXT` | sim | — | `"SER MEMBRO · R$ 30/MÊS"` |
| `SOCIAL_PROOF` | sim | — | `"+ de 12.284 membros ativos hoje"` |
| `TONE` | sim | `"manifesto"` | `"manifesto"` / `"tribal"` / `"aspirational"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-membership"` | `"nonprofit-membership"` |
| `PRODUCT_STYLE` | sim | `"manifesto"` | `"manifesto"` / `"activist"` / `"editorial"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (manifesto convite):**
```
Envelhecer não é declínio. É disciplina.

Tem 12 mil brasileiros acima dos 55 que já assinaram esse manifesto — e que por R$ 30/mês recebem a ciência, a comunidade e as ferramentas pra continuar ativos, fortes e curiosos.

Você está convidado a ser o próximo.
```

**Primary Text — Variação B (comunidade e benefícios):**
```
O que você recebe sendo membro do +55 Ativos:

→ Relatórios mensais com a ciência mais recente em longevidade
→ Lives com pesquisadores que normalmente cobram R$ 2 mil a consulta
→ Kit físico com camiseta, garrafa e adesivos
→ Acesso ao grupo fechado com 12 mil membros

R$ 30 por mês. Cancela quando quiser.
```

**Primary Text — Variação C (curto e incisivo):**
```
Não é doação. É filiação.

+55 Ativos é o movimento de brasileiros que levam longevidade a sério.
R$ 30/mês. Cancele quando quiser.
```

**Título do anúncio (headline):**
- A: `Seja Membro +55 Ativos — R$ 30/mês`
- B: `12.284 Membros. Você é o próximo.`
- C: `O Movimento da Longevidade Saudável`

## Variações A/B do Formato

1. **V1 — Fundo Terracota:** troque preto por #E8C9A8 com texto terracota escura. Sensação "editorial de manifesto dos anos 70" — funciona em movimentos culturais/ambientais.
2. **V2 — Sem Grid de Rostos:** substitua mosaico por ilustração simbólica única em cheio (punho, muda de árvore, figura correndo). Mais abstrato, ideal quando não há fotos de membros.
3. **V3 — Emblema Dominante:** remova o grid e faça o emblema circular ocupar 40% do frame, como selo. Usar em lançamento de novo movimento (awareness primeiro, membros depois).

## Compliance (BR)

- **CDC Art. 37:** valor da mensalidade e política de cancelamento claros — "cancele quando quiser" só se for verdade sem burocracia.
- **Meta Ads:** "Social Issues" exige declaração de patrocinador. Benefícios materiais (camiseta, kit) devem estar descritos na landing para não gerar falsa expectativa.
- **LGPD:** cadastro recorrente é dado pessoal + financeiro; base legal = execução de contrato. Política de privacidade precisa detalhar uso de email + segmentação.

## Export Specs

- Formato: PNG (preserva duotone sem bandas) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F496-{movimento-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve gerar estes elementos — adicione em overlay:
- Logo oficial da causa em vetor
- Emblema do movimento em alta resolução (normalmente já existe brand)
- QR code para landing de assinatura
- Fine print sobre cobrança recorrente e cancelamento
- URL curta com UTM de membership
- Ícone/flecha do botão CTA

## Erros Comuns

1. **Tratar como doação mensal e não como filiação:** "doe R$ 30/mês" converte 2x menos que "seja membro por R$ 30/mês". Linguagem de identidade, não transação.
2. **Sem emblema/símbolo do movimento:** sem marcador visual da tribo, o formato vira banner de doação comum. Criar o símbolo antes de rodar o formato.
3. **Grid de rostos estereotipado (só jovens urbanos):** se o público é 55+, os rostos do grid precisam refletir essa diversidade etária. Senão, quebra identificação.
