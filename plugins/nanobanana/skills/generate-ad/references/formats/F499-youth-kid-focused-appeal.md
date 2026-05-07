---
id: F499
template_version: 2.0
name: Youth / Kid-Focused Appeal
category: Nonprofit & Causes
subcategory: Child Welfare & Education
industry: multi
ad_type: static
angles: [empatia, protecao, doacao, causa-social]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [captacao-doacoes, awareness-causa, engajamento-emocional, recorrencia-mensal]
avoid_for: [conversao-ecommerce, premium-luxo, b2b-enterprise]
event_tags: [dia-das-criancas, back-to-school, unicef-campaigns, year-end-giving]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumbnail", aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: meta_audience_network, reason: "Fraude por clique alta em placements de causa — exclusão manual recomendada" }
    - { id: fb_right_column,     reason: "Low-res desktop — rosto infantil perde nitidez, perde impacto emocional" }
    - { id: gdn_leaderboard,     reason: "728x90 — sem espaço para retrato + CTA de doação" }
    - { id: gdn_mobile_banner,   reason: "320x50 — insuficiente para formato emocional" }
    - { id: gdn_large_mobile,    reason: "320x100 — idem mobile banner" }
    - { id: yt_masthead,         reason: "Formato 16:9 quebra composição portrait-first" }
---

# Youth / Kid-Focused Appeal

Anúncio estático de captação para causas centradas em crianças e adolescentes. Retrato íntimo da criança-beneficiária no centro, copy curto de apelo à proteção e CTA direto para doação única ou recorrente. Usar em campanhas de ONG, UNICEF-like, patrocínio individual e captação de fim de ano.

## Psicologia

- **Efeito vítima identificável:** uma criança específica (rosto, nome, idade) gera 3x mais doação que estatística agregada — Paul Slovic demonstrou que empatia escala ao indivíduo, não ao número.
- **Instinto parental/protetor:** imagem de criança com olhar direto no observador ativa circuito de proteção pré-cognitivo, reduzindo fricção à doação.

## Visual DNA

**Paleta (uso exato):**
- Fundo: tom terroso quente (#E8D5B7) ou azul esperança dessaturado (#4A6FA5)
- Texto principal: branco puro (#FFFFFF) ou creme (#FAF3E7)
- Acento CTA: amarelo-ouro #F4B942 ou verde-vida #2A9D8F
- Overlay vignette: preto 20% nas bordas para focar o rosto

**Tipografia:**
- Headline: serif humanista (Lora, Merriweather, Playfair) — evoca jornal/humanidade
- Nome da criança / subhead: sans-serif (Inter, Open Sans Semibold)
- CTA: sans-serif bold caixa alta (Montserrat ExtraBold)

**Iluminação:** luz natural soft vinda de janela lateral a 30°, Rembrandt lighting no rosto (pequeno triângulo de luz na bochecha oposta). Catchlight nítido nos olhos — essencial para conexão emocional. Evitar flash direto. Textura de pele preservada, sem retoque excessivo.

**Fundo:** leve desfoque cinematográfico (f/2.8 equivalente), nunca pura cor chapada. 3% grain de filme 35mm para aparência editorial/documental.

**Saturação:** levemente dessaturada (-10%) para reforçar documentalidade. Produto (criança) mantém tom de pele natural.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Retrato da criança ocupa 60-70% da imagem (close médio, olhar direto na câmera)
2. Vignette nos cantos guia o olho ao rosto
3. Headline em 2 linhas no rodapé inferior sobre faixa semitransparente
4. Nome + idade + localização da criança em linha fina abaixo do headline
5. CTA botão ouro na base
6. Logo da ONG em miniatura rodapé (adicionado em pós-processamento)

**9:16 (vertical — ig_stories, fb_stories):**
- Safe zones: top 250px (profile bar) e bottom 250px (swipe) preservados
- Top 15%: Headline emocional em serif branco
- 15-75%: Retrato vertical da criança em close-up, olhar direto
- 75-88%: Nome + idade + 1 linha de contexto
- 88-95%: CTA botão ouro full-width

**16:9:** NÃO SUPORTADO como principal. Retrato vertical perde composição em wide. Se necessário wide, usar crop horizontal com criança à esquerda e copy à direita (formato F500 estrutura).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a documentary-style donation appeal ad in {ASPECT_RATIO} aspect ratio for {ORGANIZATION_NAME}.

COMPOSITION (portrait-led layout):
- Photorealistic close-up portrait of a {CHILD_AGE}-year-old {CHILD_DESCRIPTION} child, looking directly into the camera with a calm, honest expression, natural catchlights in the eyes, Rembrandt-style soft window light from 30 degrees upper-left, subtle triangle of light on the opposite cheek, preserved skin texture, no heavy retouching, 35mm film aesthetic with 3% grain overlay
- Background: softly blurred {BACKGROUND_SETTING} at f/2.8 shallow depth, warm earthy tone #E8D5B7 desaturated by 10%, subtle vignette darkening the four corners to 20% black to focus gaze on the face
- Portrait occupies 60 to 70 percent of the frame, cropped as medium close-up from chest up
- Lower 30 percent: semi-transparent black overlay gradient fading upward, containing the headline "{HEADLINE}" in white serif typography (Lora Bold style), maximum two lines, warm and human tone
- Below headline: single line in lighter weight reading "{CHILD_NAME}, {CHILD_AGE} anos, {CHILD_LOCATION}"
- Bottom of frame: gold-yellow #F4B942 rectangular CTA button with bold uppercase text "{CTA_TEXT}" in deep brown #3E2C1C typography, clean flat color only

STYLE:
- Documentary photography aesthetic, editorial polish, no stock-photo feel
- Dignified portrayal respecting the child — never pity-porn, never tears on cue
- All text is solid flat color with correct spelling mandatory
- Only the portrait has photographic lighting — all text overlays are flat graphic
- Emotional but restrained, reminiscent of UNICEF and Save the Children campaigns
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Child's face and eyes
2. Headline
3. Child identifier line (name, age, location)
4. CTA button
5. Background vignette

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (8-18%): Headline "{HEADLINE}" in white serif, centered, max 2 lines
- Middle (18-75%): Full-bleed vertical portrait of the child, eyes positioned at the upper third intersection, same Rembrandt lighting specs, same film aesthetic
- Lower middle (78-85%): Child identifier line "{CHILD_NAME}, {CHILD_AGE} anos" centered white
- Lower (86-94%): Full-width gold CTA button with bold uppercase "{CTA_TEXT}"

Everything else (style, palette, lighting, photographic rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `ORGANIZATION_NAME` | sim | — | `"Instituto Douravita Infância"` |
| `CHILD_AGE` | sim | — | `"7"` |
| `CHILD_DESCRIPTION` | sim | — | `"Brazilian northeast rural"` (ethnic/context descriptor, respectful) |
| `CHILD_NAME` | sim | — | `"Isadora"` (fictional or with consent) |
| `CHILD_LOCATION` | sim | — | `"Petrolina, PE"` |
| `BACKGROUND_SETTING` | sim | — | `"modest home interior with wooden walls"` |
| `HEADLINE` | sim | — | `"R$ 30 por mês mudam tudo para a Isadora."` |
| `CTA_TEXT` | sim | `"QUERO APADRINHAR"` | `"DOAR AGORA"` / `"APADRINHAR R$30/MÊS"` |
| `TONE` | sim | `"dignified-hopeful"` | `"urgent-appeal"` / `"dignified-hopeful"` / `"gratitude"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-cause"` | `"nonprofit-cause"` |
| `PRODUCT_STYLE` | sim | `"documentary"` | `"documentary"` / `"editorial"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (história individual):**
```
A Isadora tem 7 anos e caminha 4 km até a escola todos os dias.

Com R$ 30 por mês, você garante material escolar, merenda e transporte para ela durante um ano inteiro.

Não é caridade. É investir no futuro de uma criança com nome e rosto.
```

**Primary Text — Variação B (impacto direto):**
```
R$ 1 por dia resolve um problema real: 72% das crianças de comunidades rurais abandonam a escola até os 14 anos.

Apadrinhe a Isadora (ou outra criança) e receba fotos, cartas e boletins trimestrais.

Transparência total, impacto verificável.
```

**Primary Text — Variação C (apelo curto):**
```
Olha nos olhos dela.

Agora imagina R$ 30 por mês mudando essa história.

É isso.
```

**Título do anúncio (headline):**
- A: `Apadrinhe por R$ 30/mês`
- B: `Uma criança, um nome, um futuro`
- C: `R$ 1 por dia muda uma vida`

## Variações A/B do Formato

1. **V1 — Foto de Irmãos:** duas crianças no frame em vez de uma. Aumenta senso de família mas pode diluir o efeito vítima identificável — testar com audiências já aquecidas.
2. **V2 — Fundo Azul Esperança:** trocar fundo terroso por azul dessaturado #4A6FA5 + headline amarelo. Percepção mais institucional, menos pobreza-porn, bom para doadores classe A/B.
3. **V3 — Quote de Primeira Pessoa:** substituir headline narrativo por quote da criança em aspas ("Eu quero ser professora quando crescer." — Isadora, 7). Aumenta autenticidade.

## Compliance (BR)

- **CDC + LGPD:** uso de imagem de menor exige termo assinado por responsável legal + autorização específica para uso publicitário. Se criança real, contrato arquivado; se imagem ilustrativa de modelo, obrigatório rodapé "imagem ilustrativa".
- **Meta Ads — Política de causas sociais:** anúncios de captação para ONG exigem verificação de identidade e podem ser categorizados como "anúncios sobre questões sociais". Inserir disclaimer da organização.
- **Receita Federal / MROSC:** ONG beneficiada deve ter CNPJ, declaração de utilidade pública ou OSCIP, e certificado de regularidade. Transparência fiscal obrigatória em landing page.

## Export Specs

- Formato: JPG 92% (retrato se beneficia de leve compressão fotográfica) ou PNG se texto for pesado
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F499-{organizacao-slug}-{crianca-nome}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione em overlay:
- Logo da ONG em miniatura no rodapé
- Selo de utilidade pública / OSCIP / CEBAS
- Disclaimer "imagem ilustrativa" se criança for modelo, não beneficiária real
- URL curto ou QR code para landing de doação
- Ícone de cadeado / seguro de pagamento
- Termos legais em fonte pequena

## Erros Comuns

1. **Pity-porn:** criança chorando, barriga inchada ou roupa rasgada reduz doação em audiências classe A (parece exploração). Retrato digno com olhar calmo converte melhor.
2. **Headline abstrato:** "Ajude as crianças do Brasil" perde para "R$ 30 mudam tudo para Isadora, 7 anos" — sempre ancorar em indivíduo + valor específico.
3. **CTA genérico ("Saiba mais"):** formato é BOFU emocional — o CTA precisa ser transacional de doação ("Doar R$ 30", "Apadrinhar Agora") para não quebrar o momento emocional do clique.
