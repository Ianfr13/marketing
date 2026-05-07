---
id: F174
template_version: 2.0
name: Year-in-Review / Annual Report Card
category: SaaS & Lead Gen
subcategory: Brand Storytelling & Milestones
industry: multi
ad_type: static
angles: [retrospectiva, autoridade, gratidao, escala-historica]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [brand-awareness, community-engagement, authority-build, customer-love]
avoid_for: [cold-audience-hardsell, bottom-funnel-urgente, premium-luxo-minimal]
event_tags: [year-end, anniversary, milestone, brand-recap]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical, recommended: true }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920", recommended: true }
    - { id: ig_reels_cover,      name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — múltiplos stats parecem infográfico promo" }
    - { id: taboola_feed_square,    reason: "Native — CTA de botão na imagem é reprovado" }
    - { id: taboola_midarticle,     reason: "Native — visual infográfico compete com editorial" }
    - { id: yt_masthead,            reason: "Formato 16:9 quebra stack de stats verticais" }
    - { id: gdn_leaderboard,        reason: "728x90 — múltiplos números ilegíveis" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para report stack" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res — stack de stats perde legibilidade" }
---

# Year-in-Review / Annual Report Card

Anúncio estático que compila os destaques do ano da marca/produto em formato de report visual — 3 a 5 stats com labels, selos de marco e CTA soft. Usar em fim de ano, aniversário da marca ou lançamento de relatório público. Tom: gratidão + autoridade.

## Psicologia

- **Prova social acumulada:** múltiplos números validam a marca sem soar arrogante — cada stat reforça o próximo.
- **Gatilho de pertencimento:** mostrar "foi um ano grande porque você estava aqui" converte clientes passivos em advogados da marca.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cor brand saturada (ex: #6366F1 roxo corporate, #1A1A2E navy, #064E3B esmeralda) OU bege editorial (#F5F1E8)
- Stat numbers: branco puro (#FFFFFF) em fundo escuro / azul escuro (#0A1628) em fundo claro
- Labels: cinza-claro (#E5E7EB) em fundo escuro / cinza médio (#4B5563) em claro
- Acentos: gold foil (#D4AF37) ou prata (#C0C0C0) para selos de marco
- CTA: branco contorno (outline) em fundo escuro

**Tipografia:**
- Headline de capa: Serif editorial (Playfair Display, Canela, GT Super) 52-68pt
- Número de stat: sans-serif ultra-bold (Inter Display Black) 120-180pt
- Label de stat: Inter Medium caixa alta tracking +4%
- Body: Inter Regular 18pt

**Iluminação:** sem produto físico dominante. Se houver ornamento (fita, medalha, laurel), aplicar soft glow gold. Drop shadow em stat cards: ângulo 90°, blur 24px, preto 15% opacidade.

**Fundo:** solid brand color com 3% grain. Pode adicionar ornamentos editoriais sutis (linha fina dourada, laurels finos, caracteres tipográficos grandes em watermark com 8% opacity) — lembra capa de Annual Report impresso.

**Tratamento de selos:** circle badges ou ribbons com tipografia clássica caixa alta ("2025 WRAP", "ANO 3"). Textura metálica sutil, zero gradiente arco-íris.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Topo (0-18%): Headline editorial "2025 em números" + small "ANNUAL REPORT" em caixa alta
2. Meio (18-75%): 3 stats em grid vertical (ou 4 em grid 2x2), cada stat: número gigante + label curta
3. 75-85%: Linha de "obrigado" personalizado (thank-you copy)
4. 85-95%: CTA soft ("Ver o ano completo" / "Ler o relatório")
5. 95-100%: Brand wordmark + selo de ano discreto

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover) — RECOMMENDED:**
- Safe zones: evitar top 250px e bottom 250px
- 15-25%: Headline editorial + "ANNUAL REPORT"
- 25-75%: Stack vertical de 4 stats empilhados, cada um com número + label
- 75-85%: Thank-you line
- 85-95%: CTA pill
- 95-100%: Brand + selo de ano

**16:9:** NÃO SUPORTADO. Stack vertical é a essência do formato — wide quebra a narrativa "rolar para ver os stats". Usar formato infográfico dedicado para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial Year-in-Review report ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}, recapping {YEAR}.

COMPOSITION (editorial report layout):
- Background: solid {BG_BRAND_COLOR} with 3% film grain, large watermark character "{YEAR}" in the background at 8% opacity, classical serif font, centered
- Top (8-20%): editorial headline "{HEADLINE}" in serif display font (Playfair Display / Canela style), color {TEXT_COLOR}, max 6 words, elegant tracking. Above headline, small uppercase tag "ANNUAL REPORT . {YEAR}" in Inter Medium with +4% tracking
- Middle band (22-72%): three stat blocks stacked vertically, each block:
  - Massive number "{STAT_N_VALUE}" in ultra-bold grotesque sans (Inter Display Black), solid {TEXT_COLOR}, no drop shadow
  - Below, short label "{STAT_N_LABEL}" in Inter Medium uppercase with +4% tracking, 35% of number height
  - Thin divider line {ACCENT_COLOR} 1px between stat blocks, 60% opacity
- 74-82%: gratitude line "{THANK_YOU_LINE}" in serif italic, centered
- 84-93%: outline CTA button "{CTA_TEXT}" with 2px border {TEXT_COLOR}, transparent fill
- 94-100%: brand wordmark bottom-left, small gold foil seal "{YEAR} WRAP" bottom-right

STYLE:
- Editorial annual report aesthetic, think Stripe Sessions / Shopify Year-in-Review
- Typography-first, mix of serif display and grotesque sans for hierarchy
- Restrained palette with one brand color + neutrals + one gold accent
- All text with correct spelling mandatory
- Gratitude tone, not salesy
- Mobile-first legibility: stats readable at thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline + annual report tag
2. Three stat blocks
3. Thank-you line
4. CTA button
5. Brand wordmark + year seal

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-25%: Headline + annual report tag
- 25-75%: Four stat blocks stacked vertically, each block takes ~12% height (slightly more compact than horizontal version)
- 75-85%: Thank-you line
- 85-94%: CTA pill full-width
- 94-100%: Brand wordmark + year seal

Keep palette, typography, watermark identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"editorial-premium"` | `"editorial-premium"` / `"minimalist"` / `"premium"` |
| `YEAR` | sim | — | `"2025"` |
| `HEADLINE` | sim | — | `"2025 em números"` |
| `STAT_1_VALUE` | sim | — | `"+8.200"` |
| `STAT_1_LABEL` | sim | — | `"ASSINANTES DO CLUBE"` |
| `STAT_2_VALUE` | sim | — | `"98%"` |
| `STAT_2_LABEL` | sim | — | `"ENTREGAS NO PRAZO"` |
| `STAT_3_VALUE` | sim | — | `"3 anos"` |
| `STAT_3_LABEL` | sim | — | `"AO LADO DE VOCÊ"` |
| `THANK_YOU_LINE` | sim | — | `"Obrigado por chegar até aqui com a gente."` |
| `CTA_TEXT` | sim | `"LER O RELATÓRIO"` | `"VER O ANO COMPLETO"` |
| `BG_BRAND_COLOR` | não | `"#1A1A2E"` | `"#064E3B"` (esmeralda) / `"#F5F1E8"` (bege) |
| `TEXT_COLOR` | não | `"#FFFFFF"` | `"#0A1628"` (em fundo claro) |
| `ACCENT_COLOR` | não | `"#D4AF37"` | `"#C0C0C0"` (prata) |
| `TONE` | sim | `"grateful"` | `"grateful"` / `"proud"` / `"editorial"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"9:16"` | `"9:16"` / `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (carta aberta):**
```
2025 foi o maior ano da Douravita até hoje.

+8.200 pessoas acima dos 55 entraram no Clube.
342 mil potes saíram daqui pra casa de alguém.
98% das entregas chegaram no prazo.

Obrigado por estar junto. Link pra ler o ano completo.
```

**Primary Text — Variação B (ângulo legado):**
```
Três anos atrás a Douravita era uma marca pequena. Hoje é casa de +8.200 assinantes.

A gente não chegou aqui sozinho. Você é parte do motivo.

Relatório 2025 completo no link.
```

**Primary Text — Variação C (humano direto):**
```
98% de entrega no prazo não é métrica de marketing. É promessa cumprida.

342 mil potes. 8.200 assinantes. 3 anos.

Obrigado. De verdade.
```

**Título do anúncio (headline):**
- A: `Douravita 2025 em números`
- B: `O ano em que chegamos a 8.200`
- C: `Relatório anual — aberto`

## Variações A/B do Formato

1. **V1 — Bege Editorial:** fundo #F5F1E8, texto #0A1628, selo gold. Estética "impresso premium", menos tech. Use quando a audiência for maduro/educado.
2. **V2 — Gráfico de Timeline:** adicionar linha do tempo horizontal abaixo dos stats, marcando 3-5 eventos do ano (ex: "Mar: 1.000 assinantes", "Jul: nova fábrica"). Mais denso mas ganha storytelling.
3. **V3 — Single Stat Hero:** simplificar para 1 stat dominante (ex: "+8.200 pessoas") em vez de 3-4. Mais impactante em cold; perde autoridade para audiência warm.

## Compliance (BR)

- **CDC Art. 37:** cada stat precisa ter fonte auditável; guardar planilha de onde saiu cada número.
- **Meta Ads:** format tipicamente passa bem — zero urgência, tom institucional. Cuidado se stat sugerir resultado médico ("98% ganharam massa").
- **Saúde (Douravita):** stats de operação (entrega, assinantes) são livres. Stats de resultado clínico precisam de disclaimer de estudo/fonte e NÃO podem prometer efeito individual.

## Export Specs

- Formato: PNG (texto crisp) preferível; JPG 90% aceitável (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F174-{brand-slug}-{ano}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo da marca em alta-fidelidade
- Selo de ano metálico real (gold foil texture autêntica)
- QR code
- Fontes das stats em rodapé ("*Dados internos Jan-Dez 2025")
- URL do relatório completo
- Selos ANVISA/LGPD

## Erros Comuns

1. **Stats demais (6+):** fadiga de leitura. Limitar a 3-4 stats dominantes.
2. **Tom de venda:** o formato é gratidão/autoridade — se virar "compre agora", quebra a magia. CTA precisa ser soft ("Ler", "Ver").
3. **Números sem contexto:** "+342 mil" sem "potes" ou unidade fica abstrato. Label é obrigatória e precisa ser curta e clara.
