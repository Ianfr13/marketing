---
id: F315
template_version: 2.0
name: Team / Staff Introduction
category: Local Services
subcategory: Trust & Brand Humanization
industry: multi
ad_type: static
angles: [humanizacao, confianca, expertise, face-to-name]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, trust-building, local-services, clinica-professional]
avoid_for: [flash-sale, promotional-heavy, e-commerce-puro-preco]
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
    - { id: taboola_midarticle,    name: "Taboola Mid-article",  aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: yt_masthead,            reason: "16:9 — equipe alinhada horizontal funciona, mas masthead é muito largo" }
    - { id: gdn_leaderboard,        reason: "728x90 — retratos ficam ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — retratos perdem expressão" }
---

# Team / Staff Introduction

Anúncio estático que apresenta a equipe do negócio — foto, nome, função/especialidade. Constrói confiança por humanização antes da venda. Usar para clínicas, escritórios, salões, restaurantes de autor, startups que precisam de face reconhecível e serviços onde o cliente compra a pessoa, não só o serviço.

## Psicologia

- **Rosto Reconhecível Ativa Confiança Pré-Venda:** o cérebro processa rostos em <150ms e cria decisão de confiança mesmo sem conteúdo lido — formato ideal pra aquecer audiência fria.
- **Responsabilidade Visível:** nome + função + foto sinaliza que existem pessoas reais atrás do serviço, reduzindo fricção de "não conheço esse lugar".

## Visual DNA

**Paleta (uso exato):**
- Fundo: neutro sofisticado — off-white (#F8FAFC), cinza claro (#E5E7EB) ou verde escuro (#0F4C3A)
- Card do membro: branco puro com borda sutil ou cinza muito claro
- Nome: cinza escuro (#111827) ou branco se fundo dark
- Função/especialidade: cor da marca ou cinza médio (#6B7280)
- Destaque/badge: cor de marca (Douravita: #1A5D3A)

**Tipografia:**
- Nome: serif editorial moderno (Playfair Display Bold, Fraunces Semibold) ou sans-serif display (Manrope Bold)
- Função: Inter Medium caixa alta letter-spacing 1.5px
- Headline principal: Montserrat Bold
- Body/descrição curta: Inter Regular

**Iluminação do produto:** retratos com iluminação soft frontal + rim light sutil, fundo semi-desfocado (bokeh) para destacar rosto. Golden hour natural ou studio portrait com softbox a 45° no topo-esquerda. Rostos bem iluminados, expressões genuínas (não sorriso comercial forçado).

**Fundo:** neutro com leve gradiente ou textura de papel. Se equipe ≥ 3 pessoas, fundo unificado (mesmo tom) para coesão visual.

**Saturação:** baixa — pele natural, fundo dessaturado, apenas acento de marca com saturação.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 8-18%: Headline "CONHEÇA QUEM CUIDA DE VOCÊ" ou "A EQUIPE DOURAVITA"
2. Meio 22-72%: Grid 2x2 (4 membros) ou linha 1x3 (3 membros) de retratos circulares ou quadrados arredondados
3. Sob cada retrato: nome em serif + função em caixa alta small
4. 75-85%: Tagline "+{YEARS} ANOS JUNTOS CUIDANDO DA SUA SAÚDE"
5. Base: CTA sutil "CONHECER NOSSA HISTÓRIA" ou "AGENDAR COM A EQUIPE"
6. Canto superior: logo da marca em miniatura

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: 250px topo e base
- Top 8-18%: Headline
- 20-80%: Stack vertical de 3 membros, cada um card full-width com foto à esquerda e nome+função à direita
- 80-88%: Tagline de anos/autoridade
- 88-96%: CTA

**16:9 (Taboola / banner wide):** SUPORTADO. Linha horizontal com 4-5 retratos alinhados, nomes abaixo, headline à esquerda ou no topo. Bom formato para "nossa equipe" em artigo editorial.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a team introduction static ad in {ASPECT_RATIO} aspect ratio for {BUSINESS_NAME}.

COMPOSITION (horizontal layout):
- Background: soft neutral in {BG_COLOR} (default off-white #F8FAFC or deep brand green #0F4C3A), with very subtle paper texture overlay at 5% opacity, no banding
- Top-center (8-18% height): headline "{HEADLINE}" in bold serif typography (Playfair Display Bold or Fraunces Semibold), max 2 lines, dark gray #111827 if light background or white if dark background
- Main middle area (22-72%): grid of {TEAM_SIZE} team member portraits
  For 3 members: horizontal row, each portrait occupies 30% width, separated by 24px gaps
  For 4 members: 2x2 grid, each portrait 45% width, 24px gaps
  Each portrait: professional headshot of {MEMBER_N_DESCRIPTION} with soft front lighting, subtle rim light, shoulder-crop, slight bokeh background, warm but natural expression (not forced commercial smile), rounded 16px corners
- Below each portrait: name "{MEMBER_N_NAME}" in serif bold (Playfair Display) at dark gray, followed by role "{MEMBER_N_ROLE}" in smaller uppercase Inter Medium with 1.5px letter-spacing in secondary gray
- Lower area (75-85%): tagline "{TAGLINE}" in Inter Regular italic, centered, slightly muted color
- Bottom center (87-95%): subtle rectangular CTA button with rounded 12px corners, {CTA_COLOR} fill, white bold text "{CTA_TEXT}"
- Top-right corner: small brand logo mark "{BRAND_LOGO_SLOT}" in monochrome

STYLE:
- Editorial magazine aesthetic, trustworthy and premium, never stock-photo generic
- Portraits have photographic lighting; UI and typography are clean flat
- All text uses solid flat colors with correct spelling mandatory
- Neutral color palette with single brand accent
- Faces are the hero — generous white space around them
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Portraits (faces must not be cropped)
2. Names
3. Headline
4. Roles
5. CTA
6. Tagline (can be cropped)
7. Brand logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (8-18%): Headline centered
- Main area (20-80%): 3 horizontal team member cards stacked vertically, each card has portrait on left 35% and name+role on right 65%, same typography specs
- 80-88%: Tagline centered
- 88-96%: Full-width CTA button

Everything else (palette, typography, portrait lighting) identical to base.
```

### Override 16:9 (Taboola / banner wide)

```
Replace COMPOSITION with horizontal alignment:
- Left 25-30%: Headline + brand logo stacked
- Right 70-75%: horizontal row of 4-5 team portraits side by side, names below each

Palette and typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BUSINESS_NAME` | sim | — | `"Clínica Saúde Plena"` |
| `PRODUCT_CATEGORY` | sim | `"professional-service"` | `"professional-service"` / `"clinic"` / `"studio"` |
| `PRODUCT_STYLE` | sim | `"editorial-premium"` | `"editorial-premium"` / `"warm-human"` / `"corporate-trust"` |
| `HEADLINE` | sim | — | `"CONHEÇA QUEM CUIDA DE VOCÊ"` |
| `TEAM_SIZE` | sim | `"3"` | `"3"` / `"4"` |
| `MEMBER_1_NAME` | sim | — | `"Dra. Ana Ribeiro"` |
| `MEMBER_1_ROLE` | sim | — | `"NUTRICIONISTA — ESPECIALISTA 55+"` |
| `MEMBER_1_DESCRIPTION` | sim | — | `"woman in her 40s with warm smile, white lab coat, shoulder-length brown hair"` |
| `MEMBER_2_NAME` | sim | — | `"Dr. Carlos Souza"` |
| `MEMBER_2_ROLE` | sim | — | `"GERIATRA"` |
| `MEMBER_2_DESCRIPTION` | sim | — | `"man in his 50s, glasses, salt and pepper hair, confident calm look"` |
| `MEMBER_3_NAME` | sim | — | `"Marina Costa"` |
| `MEMBER_3_ROLE` | sim | — | `"ATENDIMENTO"` |
| `MEMBER_3_DESCRIPTION` | sim | — | `"young woman in her 30s, friendly smile, casual professional attire"` |
| `TAGLINE` | sim | — | `"Há 12 anos cuidando de pessoas acima dos 55"` |
| `BG_COLOR` | não | `"#F8FAFC"` | `"#F8FAFC"` / `"#0F4C3A"` |
| `CTA_TEXT` | sim | `"CONHECER A EQUIPE"` | `"AGENDAR CONSULTA"` |
| `CTA_COLOR` | não | `"#1A5D3A"` | `"#1A5D3A"` / `"#111827"` |
| `BRAND_LOGO_SLOT` | não | — | `"small wordmark DOURAVITA"` |
| `TONE` | sim | `"warm-editorial"` | `"warm-editorial"` / `"corporate-trust"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (apresentação narrativa):**
```
Quando você manda uma dúvida pro WhatsApp da Douravita, essas três pessoas respondem.

A Dra. Ana cuida da parte nutricional — especialista em saúde depois dos 55.
O Dr. Carlos é nosso geriatra consultor, revisa tudo que recomendamos.
A Marina é quem atende no WhatsApp e conhece cada caso pelo nome.

Não é chatbot. Somos nós.
```

**Primary Text — Variação B (autoridade silenciosa):**
```
A Douravita não é uma empresa. É um time de 12 pessoas cuidando de saúde 55+.

Entre elas: uma nutricionista com 15 anos de clínica, um geriatra consultor e uma equipe de atendimento que conhece cada cliente pelo nome.

Quer conhecer a gente antes de comprar? É justo.
```

**Primary Text — Variação C (warm + CTA):**
```
Toda vez que alguém nos manda mensagem, uma dessas três responde.

É bom saber o rosto de quem tá do outro lado, né?
```

**Título do anúncio (headline):**
- A: `Conheça a equipe Douravita`
- B: `Quem cuida da sua saúde 55+`
- C: `A equipe por trás da Douravita`

## Variações A/B do Formato

1. **V1 — Foto em preto e branco:** converter retratos para P&B. Aparência editorial/The New York Times — intensifica autoridade, funciona pra marcas premium.
2. **V2 — Fundo unificado / foto ambiente:** trocar retratos individuais por uma foto ambiental de toda a equipe no escritório/clínica. Humaniza mais mas perde destaque dos nomes.
3. **V3 — Um membro por vez:** criar série de 3-4 anúncios, cada um com 1 membro em destaque grande + sua bio curta. Funciona como mini-campanha de trust building com frequência capping.

## Compliance (BR)

- **LGPD:** usar fotos dos funcionários exige autorização de uso de imagem assinada (contrato ou termo específico) — guardar arquivo.
- **Profissões regulamentadas:** se mostra "Dr.", "Dra.", "Enfermeira", incluir registro profissional (CRM, CRN, CRE) no link ou disclaimer.
- **Meta Ads:** anúncios com rostos aparecem mais pro algoritmo, mas cuidado com alegações de resultado junto com rosto (interpretação como testemunho pessoal exige compliance extra).

## Export Specs

- Formato: JPG 90% (retratos têm gradações suaves) ou PNG se composição muito vetorial
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F315-{negocio-slug}-equipe-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Não incluir no prompt — overlay via Figma/Canva:
- Seta/ícone do CTA
- Registros profissionais (CRN 12345, CRM 67890) em fonte pequena
- Logo da marca em miniatura
- Disclaimer legal "*imagens dos profissionais com autorização"
- URL/link pra página "sobre nós"
- Handles de redes sociais da equipe (opcional)

## Erros Comuns

1. **Retratos estilo stock-photo:** rostos genéricos 100% corporativos destroem a humanização. Usar fotos reais dos profissionais ou geração com descrição específica (idade, traços, expressão calma real).
2. **Função genérica ("Profissional"):** o gatilho é a especialidade específica. Usar "Nutricionista 55+", "Geriatra", "Especialista em X" — nunca rótulo vago.
3. **Muito texto no card:** este formato é sobre faces, não sobre currículo. Se cada card tem mais de 2 linhas de texto, simplifique — detalhes vão na landing page.
