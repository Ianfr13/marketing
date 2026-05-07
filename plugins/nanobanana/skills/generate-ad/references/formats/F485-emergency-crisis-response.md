---
id: F485
template_version: 2.0
name: Emergency / Crisis Response
category: Nonprofit & Social Impact
subcategory: Emergency Appeal
industry: multi
ad_type: static
angles: [urgencia-real, crise, resposta-imediata, solidariedade]
funnel_stages: [mofu, bofu]
audience_temp: [cold, warm, hot]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [disaster-relief, crisis-fundraising, rapid-response, emergency-appeal]
avoid_for: [lifecycle-regular, humor-playful, luxury-brand-ecom]
event_tags: [natural-disaster, humanitarian-crisis, emergency-response]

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
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1920x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — imagem de crise não se adequa a leitura editorial" }
    - { id: taboola_feed_square,    reason: "Native — emergência explícita viola editorial" }
    - { id: taboola_midarticle,     reason: "Native — crise interrompe leitura indevidamente" }
    - { id: gdn_leaderboard,        reason: "728x90 — visual de crise não cabe" }
    - { id: gdn_mobile_banner,      reason: "320x50 — estreito demais" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: yt_shorts_cover,        reason: "Emergência exige leitura de contexto > 2s" }
    - { id: fb_right_column,        reason: "Low-res — tom sério requer alta-def" }
---

# Emergency / Crisis Response

Anúncio estático de resposta rápida a crise humanitária — enchente, terremoto, conflito, emergência sanitária. Combina selo "EMERGÊNCIA" em vermelho, imagem documentary da crise (respeitosa), localização afetada + call-to-action de ajuda imediata. Um dos formatos mais convertivos do nonprofit quando a crise é real e recente.

## Psicologia

- **Compaixão identificável:** cena específica + vítima nomeada converte mais que estatística abstrata (efeito Paul Slovic — "identified victim").
- **Urgência genuína + agência:** crise real reduz hesitação; CTA claro oferece caminho de ação imediata, aliviando desamparo do espectador.

## Visual DNA

**Paleta (uso exato):**
- Vermelho emergência: #DC2626 (faixa/selo)
- Fundo dominante: tom neutro/documentary (preto #0A0A0A, cinza escuro #1F2937, ou foto real)
- Texto principal: branco #FFFFFF
- CTA: amarelo #FBBF24 ou branco sobre vermelho

**Tipografia:**
- Selo "EMERGÊNCIA": Montserrat Black uppercase condensada
- Localização/headline: Montserrat Bold 36-44pt
- Body: Inter Regular 18-22pt
- CTA: Inter SemiBold 20-24pt

**Iluminação do hero (documentary):** luz natural real, nunca superstylized. Tom desaturado leve para gravidade. Drop shadow mínimo. ÉTICA: imagem respeitosa, sem retrato de sofrimento extremo de identificáveis. Preferir cenário (casa destruída, ajuda sendo entregue) a rosto em dor.

**Fundo:** foto documentary real (com direitos) OU fundo preto/cinza escuro com overlay. Grain/ruído visual natural ok (3-6%).

**Saturação:** foto levemente desaturada (-20%) para tom documental; selo vermelho em alta saturação para contraste urgente.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10%: faixa vermelha "EMERGÊNCIA — {LOCATION}" em branco bold uppercase
2. Hero documentary ocupa 55% da altura central (foto real da cena)
3. Abaixo da foto: headline "Milhares precisam de ajuda agora" em branco bold sobre preto
4. Subheadline: contexto curto + urgência temporal ("Desde ontem, 12 mil pessoas desabrigadas")
5. CTA amarelo na base "AJUDAR AGORA"
6. Micro-footer: logo da organização + "Resposta em curso"

**9:16 (vertical — ig_stories, fb_stories, ig_reels_cover):**
- Safe zones: top 250px, bottom 250px
- 12-18%: Faixa vermelha "EMERGÊNCIA — {LOCATION}"
- 18-65%: Foto documentary full-bleed entre safe zones
- 65-80%: Headline + subheadline contexto
- 80-92%: CTA full-width amarelo

**16:9 (wide — yt_masthead):**
- Split: foto à esquerda (55% da largura), bloco de texto à direita com faixa vermelha, headline, subheadline e CTA empilhados

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an Emergency / Crisis Response humanitarian ad in {ASPECT_RATIO} aspect ratio for {ORGANIZATION_NAME}.

COMPOSITION (horizontal layout):
- Top banner (8-12%): full-width saturated red #DC2626 bar with uppercase white bold text "EMERGÊNCIA — {LOCATION}" in Montserrat Black condensed, slight grain texture
- Central hero (12-65%): documentary photograph of {CRISIS_VISUAL}, desaturated by approximately 20% for gravity, natural lighting preserved, authentic non-staged composition, dignified portrayal of affected area or aid-in-progress, respectful framing that avoids close-up identifiable suffering
- Below photo (65-75%): headline "{HEADLINE}" in bold white Montserrat on dark #0A0A0A background strip, 1-2 lines, uppercase or sentence case
- 75-85%: subheadline "{CONTEXT_LINE}" in white Inter Regular 18-22pt giving concrete crisis stats with timestamp
- Bottom (85-95%): full-width rectangular CTA button in saturated yellow #FBBF24 with bold dark text "{CTA_TEXT}" in Inter SemiBold, clean typography only, no icons inside button
- Tiny footer: "{ORGANIZATION_NAME} — resposta em curso" in small white at 80% opacity

STYLE:
- Documentary humanitarian aesthetic, serious and respectful
- All text elements use solid flat colors with correct spelling mandatory
- Only the hero photograph has natural documentary lighting — all UI elements are flat
- Ethical representation — show context and aid response, not exploitative close-ups of victims
- Scroll-stopping via red urgency banner + real imagery
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Emergency banner with location
2. Hero photograph
3. CTA
4. Headline
5. Context line
6. Footer (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with vertical full-bleed layout:
- Safe zones: avoid top 250px and bottom 250px
- 12-18%: Red "EMERGÊNCIA — {LOCATION}" banner full-width
- 18-65%: Documentary photograph full-bleed between safe zones, desaturated 20%
- 65-80%: Headline "{HEADLINE}" centered + "{CONTEXT_LINE}" below
- 80-92%: Full-width yellow CTA button "{CTA_TEXT}"

Everything else (style, palette, typography rules) identical to base.
```

### Override 16:9 (yt_masthead)

```
Replace COMPOSITION with horizontal split layout:
- Left 55% of width: documentary photograph of {CRISIS_VISUAL}, desaturated 20%
- Right 45% of width: stacked vertically — red "EMERGÊNCIA — {LOCATION}" banner at top, "{HEADLINE}" in bold white middle, "{CONTEXT_LINE}" below, yellow CTA button at bottom

Everything else identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `ORGANIZATION_NAME` | sim | — | `"Instituto Douravita"` |
| `LOCATION` | sim | — | `"Rio Grande do Sul"` / `"Norte de Moçambique"` |
| `CRISIS_VISUAL` | sim | — | `"aerial view of flood-affected residential area, aid workers distributing supplies, morning overcast light"` |
| `HEADLINE` | sim | — | `"12 MIL IDOSOS DESABRIGADOS\nPRECISAM DE AJUDA"` |
| `CONTEXT_LINE` | sim | — | `"Desde 18/04, enchentes atingiram 17 cidades. Nosso time está no terreno agora."` |
| `TONE` | sim | `"urgent-serious"` | `"urgent-serious"` / `"solidarity"` / `"documentary"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"AJUDAR AGORA"` | `"DOAR URGENTE"` / `"APOIAR RESPOSTA"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-cause"` | `"nonprofit-cause"` |
| `PRODUCT_STYLE` | sim | `"documentary"` | `"documentary"` / `"editorial"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (fatos + chamada):**
```
Desde 18/04, as enchentes no RS deixaram 12 mil idosos 55+ desabrigados.

O Instituto Douravita está no terreno levando:
✅ Kit de longevidade (multi + creatina)
✅ Água mineral e ração básica
✅ Escuta e orientação nutricional

R$ 30 garante 1 kit. Qualquer valor ajuda.
```

**Primary Text — Variação B (narrativa):**
```
Dona Maria, 68 anos, perdeu tudo segunda-feira. Casa, remédios, a creatina que ela tomava há 2 anos.

Nosso time chegou ontem em Canoas levando o kit. Agora precisamos chegar em mais 17 cidades.

Link na bio pra apoiar a resposta.
```

**Primary Text — Variação C (emergência direta):**
```
EMERGÊNCIA RS — 12 MIL IDOSOS DESABRIGADOS.

Cada hora conta. Cada doação chega em um kit que nosso time entrega nas próximas 48h.

Doar agora: link na bio.
```

**Título do anúncio (headline):**
- A: `Emergência RS — ajude agora`
- B: `12 mil idosos precisam de você`
- C: `Resposta em curso — apoie`

## Variações A/B do Formato

1. **V1 — Foto preto e branco:** foto documentary convertida em B&W para sobriedade máxima, apenas o selo "EMERGÊNCIA" em vermelho. Usa para crises com alta sensibilidade (vítimas fatais).
2. **V2 — Mapa da região afetada:** substitui foto hero por ilustração do mapa com ponto vermelho pulsante no local. Menos emocional, mais informativo. Bom para audiências racionais.
3. **V3 — Barra de progresso de resposta:** adiciona mini-barra "R$ 80k / R$ 200k arrecadados" acima do CTA. Prova social imediata.

## Compliance (BR)

- **Código de Ética Nonprofit BR + ABONG:** imagem de vítimas identificáveis requer consentimento. Preferir planos abertos, cenários, ajuda-em-curso.
- **Meta Ads:** campanhas de emergência aceleram aprovação se conta está verificada como Non-Profit. Falsa crise = conta banida permanente.
- **LGPD:** nome de vítimas ("Dona Maria") na legenda exige consentimento expresso e pode ser anonimizado ("uma moradora").

## Export Specs

- Formato: JPG 92% (foto documentary) ou PNG para versões com menos foto
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F485-{org-slug}-{crise-slug}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Ícone/seta dentro do botão CTA
- QR code para doação emergencial
- Logo da organização em miniatura
- Créditos da foto (fotógrafo + data + local)
- URL / short link direto à landing da emergência
- Selos de transparência / CNPJ OSCIP
- Barra de progresso dinâmica (render via JS, não imagem)

## Erros Comuns

1. **Foto exploratória:** close-up de rosto em sofrimento deprime engajamento em BR (-50% em testes). Preferir cenário + ajuda em ação.
2. **Headline genérica:** "Ajude as vítimas" não ancora. Sempre localização + número + recorte temporal ("desde quando").
3. **Crise genérica ou datada:** manter ad no ar após crise resolvida queima marca. Pausar campanha quando resposta termina e atualizar com relatório pós-ação.
