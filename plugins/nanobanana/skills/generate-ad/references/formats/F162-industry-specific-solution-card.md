---
id: F162
template_version: 2.0
name: Industry-Specific Solution Card
category: B2B, SaaS & Lead Gen
subcategory: Vertical & Niche Targeting
industry: multi
ad_type: static
angles: [relevance, niche-targeting, authority, pain-specific]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [lead-gen, niche-retargeting, vertical-campaigns, account-based]
avoid_for: [mass-awareness, commodity-broad, flash-sale]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Native",      aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_midarticle,  name: "Taboola Midarticle",     aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: yt_masthead,         reason: "16:9 wide — ilustração setorial perde densidade" }
    - { id: gdn_leaderboard,     reason: "728x90 — ícones + texto + benefícios não cabem" }
    - { id: gdn_mobile_banner,   reason: "320x50 — inviável" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem" }
    - { id: fb_right_column,     reason: "Low-res desktop — detalhes setoriais ilegíveis" }
---

# Industry-Specific Solution Card

Anúncio estático direcionado a um vertical específico (clínicas, academias, farmácias, salões, escolas) com ícones e linguagem da indústria no card. Usar quando há campanhas segmentadas por vertical e a relevância setorial é a principal alavanca de CTR.

## Psicologia

- **Relevância percebida:** cérebro filtra anúncios em <0.3s; ver o próprio setor nomeado ("Para clínicas de nutrição") trava a atenção antes do skip.
- **Especificidade constrói autoridade:** linguagem setorial (termos técnicos, contexto do dia-a-dia) sinaliza "eles entendem meu problema" — reduz objeção consultiva.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cor setorial (ex: saúde #0EA5E9 azul clínico, fitness #F97316 laranja energia, educação #7C3AED roxo, finance #059669 verde)
- Card interno: branco #FFFFFF ou off-white #F8F9FA
- Ícone principal setorial: monocromático em cor contrastante
- Texto primário: #0F172A
- Headline com destaque setorial: cor accent
- CTA: preto sólido #000000 ou cor setorial saturada

**Tipografia:**
- Etiqueta setorial top: Inter SemiBold 20pt caixa alta com letter-spacing amplo
- Headline: Montserrat Bold 44-52pt em 2-3 linhas
- Benefícios: Inter Regular 20pt com ícones ao lado
- CTA: Montserrat Bold caixa alta 22pt

**Iluminação do ícone/ilustração setorial:** ilustração flat ou semi-3D em isométrico, sem sombras fortes; cores chapadas. Drop shadow sutil (0px 8px 20px opacity 15%) para elevação.

**Fundo:** gradiente suave setorial + formas geométricas abstratas (blobs) em opacidade 15% representando o mundo daquele setor (ex: estetoscópio leve para saúde, haltere leve para fitness). 3% noise.

**Saturação:** média-alta — a cor setorial precisa "gritar" o vertical sem ofuscar o texto.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Etiqueta setorial top: "PARA CLÍNICAS DE NUTRIÇÃO" ou "PARA ACADEMIAS 55+" em caixa pill colorida
2. Headline em 2-3 linhas logo abaixo, ocupando 35% da altura
3. Ícone/ilustração setorial grande à direita (40% da largura) — estetoscópio estilizado, balança, whey shaker, etc.
4. Lista de 3 benefícios com ícones específicos do setor (checkmarks ou bullets em cor accent)
5. Bottom-left: mini-depoimento/credencial ("Usado por 200+ clínicas")
6. Bottom-right: CTA pill

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 5-15%: Etiqueta setorial pill
- 15-40%: Headline bold dominante
- 40-65%: Ilustração setorial grande centralizada
- 65-80%: 3 benefícios empilhados
- 80-90%: CTA pill
- 90-95%: Credencial micro

**16:9 (suportado — taboola):**
- Split 55/45: esquerda = etiqueta + headline + benefícios + CTA; direita = ilustração setorial grande.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a vertical-targeted Industry-Specific Solution Card in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal layout):
- Background: soft gradient of {INDUSTRY_COLOR} from lighter to darker shade, with abstract geometric blobs in white at 15% opacity representing the industry world (e.g., stethoscope shapes for healthcare, dumbbell shapes for fitness), subtle 3% noise texture
- Top-left (5-12%): pill-shaped label "{INDUSTRY_TAG}" in Inter SemiBold uppercase with wide letter-spacing, white text on semi-transparent dark pill
- Upper-left (15-45%): headline "{HEADLINE}" in Montserrat Bold 48pt, white color with one key word highlighted in {ACCENT_COLOR}, max 3 lines, left-aligned
- Right 40%: large flat-design illustration of {INDUSTRY_ICON_DESCRIPTION}, isometric style, mono-color in {ACCENT_COLOR} or white, soft drop shadow 0px 8px 20px opacity 15%, no photographic lighting
- Center-left (50-75%): list of three benefit bullets, each with a small industry-specific icon in {ACCENT_COLOR} and text in white Inter Regular 20pt: "{BENEFIT_1}", "{BENEFIT_2}", "{BENEFIT_3}"
- Bottom-left (80-90%): credential micro-text "{CREDENTIAL_TEXT}" in white Inter Regular 18pt at 85% opacity
- Bottom-right (80-95%): pill-shaped CTA button "{CTA_TEXT}" in solid black #000000 with white bold text, rounded corners

STYLE:
- B2B vertical-focused aesthetic, competent and specialized
- Illustration flat design, no photorealism
- Typography flat solid color with correct spelling mandatory
- Industry color dominant — must read as "this is for THIS vertical" at first glance
- High contrast, scroll-stopping in feed
- Readable at Instagram thumbnail size (~200px)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Industry tag label
2. Headline
3. Industry illustration
4. Benefits list
5. CTA button
6. Credential text

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- Top (5-12%): Industry tag pill
- 12-35%: Headline larger, 3-4 lines
- 35-60%: Industry illustration centered, larger
- 60-80%: Three benefits stacked
- 80-90%: CTA pill
- 90-95%: Credential micro
- Everything else identical to base
```

### Override 16:9 (Taboola)

```
Replace COMPOSITION with split:
- Left 55%: tag, headline, benefits, CTA stacked vertically
- Right 45%: industry illustration dominating right side
- Everything else identical to base
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita B2B"` |
| `PRODUCT_STYLE` | sim | — | `"b2b-specialized"` |
| `PRODUCT_CATEGORY` | sim | — | `"vertical-solution"` |
| `INDUSTRY_TAG` | sim | — | `"PARA CLÍNICAS DE NUTRIÇÃO"` |
| `INDUSTRY_COLOR` | sim | — | `"#0EA5E9"` (saúde) / `"#F97316"` (fitness) |
| `INDUSTRY_ICON_DESCRIPTION` | sim | — | `"stylized stethoscope with heart monitor wave, flat isometric"` |
| `ACCENT_COLOR` | sim | `"#FFFFFF"` | `"#FFFFFF"` / `"#FBBF24"` |
| `HEADLINE` | sim | — | `"Seus pacientes 55+ merecem um suplemento que não trava na adesão."` |
| `BENEFIT_1` | sim | — | `"Entrega direta na clínica"` |
| `BENEFIT_2` | sim | — | `"Preço B2B 30% abaixo"` |
| `BENEFIT_3` | sim | — | `"Material educativo white-label"` |
| `CREDENTIAL_TEXT` | sim | — | `"Usado por 200+ clínicas no Brasil"` |
| `CTA_TEXT` | sim | `"Falar com vendas"` | `"Pedir amostra"` / `"Agendar demo"` |
| `TONE` | sim | `"specialized-direct"` | — |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | — |
| `ASPECT_RATIO` | sim | `"4:5"` | — |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (vertical nominalizado):**
```
Se você gerencia uma clínica de nutrição, já sabe: creatina para paciente 55+ trava na adesão na primeira semana.

A Douravita B2B entrega direto na sua clínica, com sabor neutro (dissolve em água fria) e material educativo com a sua marca.

200+ clínicas no Brasil já testaram. Amostra grátis.
```

**Primary Text — Variação B (dor específica):**
```
Paciente abre o pote, sente o gosto ruim, para de tomar. A clínica perde a consultoria. O paciente perde o resultado.

A gente reformulou a creatina pensando nesse problema.

Peça uma amostra gratuita pra testar na sua clínica:
```

**Primary Text — Variação C (social proof setorial):**
```
Dra. Juliana Lemos (Clínica Longevis) trocou de fornecedor há 6 meses. Resultado: 3x mais adesão ao protocolo de creatina.

Se você atende pacientes 55+, vamos mandar uma amostra pra você testar.
```

**Título do anúncio (headline):**
- A: `Para clínicas de nutrição`
- B: `Creatina que não trava`
- C: `Solução B2B Douravita`

## Variações A/B do Formato

1. **V1 — Comparativo vertical:** adicione mini-tabela "Fornecedor genérico vs Douravita" focada no setor. Aumenta peso de autoridade, requer mais texto.
2. **V2 — Múltiplos verticais (tab navigation):** no topo, 3 pills setoriais (Clínicas | Academias | Farmácias) com uma destacada. Útil para o mesmo criativo servir a públicos segmentados.
3. **V3 — Foto real do setor:** troque a ilustração por foto real do ambiente (clínica, academia). Maior realismo, menor escalabilidade entre verticais.

## Compliance (BR)

- **Meta Ads:** nomear indústrias regulamentadas (saúde, farmácia) requer conta verificada; alegações clínicas precisam ficar na landing, não no criativo.
- **CDC:** "Usado por 200+ clínicas" precisa ser verdade auditável — manter log de clientes para auditoria.
- **Produto saúde (Douravita):** em vertical saúde, ANVISA exige que suplementos não sejam posicionados como "tratamento" mesmo em material B2B — manter linguagem em "suporte nutricional".

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F162-{vertical-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar via Figma/Canva:
- Logos reais de clientes (aumenta social proof)
- Logo Douravita B2B no rodapé
- QR code para agendamento
- URL curta
- Selos regulatórios (ANVISA, ABNT)
- Disclaimer de uso profissional

## Erros Comuns

1. **Vertical genérico ("Para empresas"):** diluir o targeting mata a alavanca principal do formato — sempre nomear UM vertical por criativo.
2. **Ilustração off-brand do setor:** usar estetoscópio genérico para vertical "academias" confunde. A ilustração precisa ser óbvia para o leigo do setor.
3. **Credencial não-verificável:** "Usado por milhares de clínicas" soa marketing; "Usado por 200+ clínicas" (número específico) converte.
