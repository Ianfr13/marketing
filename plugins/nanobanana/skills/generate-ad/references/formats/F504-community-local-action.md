---
id: F504
template_version: 2.0
name: Community / Local Action
category: Nonprofit & Causes
subcategory: Community Mobilization
industry: multi
ad_type: static
angles: [proximidade, pertencimento, acao-tangivel, convocacao-local, social-proof]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [volunteer-signup, event-mobilization, neighborhood-campaign, donation-lead, brand-awareness-local]
avoid_for: [d2c-global, saas-enterprise, premium-luxo]
event_tags: [neighborhood-cleanup, mutirao, local-event, community-day]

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
    - { id: taboola_feed_thumbnail, reason: "Native feed — conteúdo mobilizador não performa em leitor editorial" }
    - { id: taboola_midarticle,     reason: "Native — local action fora do contexto editorial nacional" }
    - { id: yt_masthead,            reason: "Formato 16:9 perde granularidade do rosto/bairro" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para cena comunitária + CTA" }
    - { id: gdn_mobile_banner,      reason: "320x50 inviável para formato com grupo humano" }
    - { id: fb_right_column,        reason: "Low-res desktop compromete leitura da cena grupal" }
---

# Community / Local Action

Anúncio estático que convoca ação local e tangível — mutirões de bairro, limpezas, plantios, feiras comunitárias, ações de vizinhança. Cena de grupo real em ação + local identificável + data/hora específicas + CTA para participar. Usar em tofu/mofu de campanhas hiperlocais com objetivo de presença física ou engajamento de comunidade.

## Psicologia

- **Pertencimento territorial:** ver o próprio bairro/cidade reconhecível na imagem ativa identidade local e reduz barreira para adesão.
- **Ação tangível e delimitada:** causa com início-meio-fim claro (sábado 9h, rua X) converte melhor que causa abstrata — baixa fricção cognitiva.

## Visual DNA

**Paleta (uso exato):**
- Fundo: tom quente dourado #E8A93C (sol + esperança) ou verde natureza #3F7D3F
- Texto principal: branco puro #FFFFFF ou marrom terra #3E2723
- Acento/CTA: laranja vibrante #FF6B35
- Sobreposição escura: preto 40% opacidade (para legibilidade sobre foto)

**Tipografia:**
- Headline: sans-serif friendly-bold (Poppins Bold, Nunito ExtraBold), caixa alta em palavras-âncora
- Data/hora: numeric bold em caixa destacada
- Body/CTA: Poppins SemiBold

**Iluminação da cena:** golden hour natural (17h-18h), luz difusa vinda do lado, halo quente no grupo. Sombras longas e suaves. Evitar flash duro; preferir estética "ensaio documental" — pessoas reais trabalhando juntas, sorrisos espontâneos.

**Fundo:** espaço público reconhecível — praça, rua residencial, parque, calçada. Detalhe que ancora a localidade (árvore típica, fachada, banco de praça). Leve grão fotográfico 6%.

**Saturação:** cores quentes saturadas +10%, preservando tons de pele naturais.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Foto da cena comunitária ocupa 65% do frame (grupo de 4-8 pessoas em ação — varrendo, plantando, montando, conversando)
2. Sobreposição gradiente escuro 40% na parte inferior para legibilidade
3. Headline dominante na base (3 linhas máx, uppercase nas palavras-chave)
4. Caixa de data+hora destacada em canto (ex: "SÁB 14 SET • 9H")
5. Localização textual abaixo da data ("Praça da Sé — SP")
6. CTA retangular laranja no rodapé

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 8-18%: logo da organização ou bandeira do movimento
- 18-60%: foto full-width da cena comunitária em golden hour
- 60-75%: headline caixa alta centralizado
- 75-85%: data + localização em caixa destacada amarela
- 85-95%: CTA full-width laranja

**16:9:** NÃO SUPORTADO. Cena comunitária vertical-quadrada tem melhor densidade humana. Para 16:9, redirecionar a F515 (Data / Research Report) com dados locais ou formato editorial horizontal.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a warm documentary-style community action static ad in {ASPECT_RATIO} aspect ratio for the local action "{ACTION_NAME}".

COMPOSITION (horizontal layout):
- Upper 65% of frame: photorealistic golden-hour scene of {COMMUNITY_SCENE_DESCRIPTION}, 4 to 8 diverse people actively participating, natural spontaneous smiles, visible local context such as {LOCATION_ANCHOR}, warm 17h sunlight from side casting soft long shadows, 6% film grain, documentary editorial aesthetic
- Dark gradient overlay on lower 35% of image, solid black at 40% opacity fading upward into transparent
- Bottom-left over overlay: dominant headline "{HEADLINE}" in white friendly-bold uppercase sans-serif (Poppins Bold style), 3 lines maximum, key words "{KEY_WORDS}" in warm orange #FF6B35
- Right side of overlay: calendar-style box with solid white background and bold dark brown text "{EVENT_DATE_TIME}" (e.g. "SAB 14 SET / 9H")
- Just below date box: location line "{LOCATION_TEXT}" in white medium weight
- Bottom strip: rectangular CTA button solid vibrant orange #FF6B35 with white bold text "{CTA_TEXT}"
- Top-left corner: small organization logo or movement wordmark

STYLE:
- Warm documentary photography, community journalism feel
- Authentic unposed body language, real emotional warmth
- All UI text elements are solid flat colors with correct spelling mandatory
- Only the scene photo has photographic lighting; all text is flat typography
- Scroll-stopping through human warmth and local recognition, not aggressive graphics
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Community scene (people in action)
2. Headline
3. Date and time box
4. Location line
5. CTA button
6. Organization logo

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (8-18%): organization logo or movement banner centered
- Middle-upper (18-60%): full-width community scene photo, golden hour, same warmth and grain
- Middle (60-75%): centered headline "{HEADLINE}" in white uppercase with key words in orange
- Middle-lower (75-85%): date "{EVENT_DATE_TIME}" and location "{LOCATION_TEXT}" in a single highlighted yellow box with dark brown text
- Bottom (85-95%): full-width orange CTA button with white bold text

Everything else (palette, lighting, typography rules, grain level) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `ACTION_NAME` | sim | — | `"Mutirao de Limpeza da Praca da Se"` |
| `COMMUNITY_SCENE_DESCRIPTION` | sim | — | `"group of 6 adults cleaning a public square with gloves and trash bags, varied ages and ethnicities"` |
| `LOCATION_ANCHOR` | sim | — | `"iconic tiled fountain in background, tropical trees framing the scene"` |
| `HEADLINE` | sim | — | `"NOSSA PRACA\nMERECE MAIS\nATENCAO"` |
| `KEY_WORDS` | sim | — | `"MERECE MAIS"` |
| `EVENT_DATE_TIME` | sim | — | `"SAB 14 SET • 9H"` |
| `LOCATION_TEXT` | sim | — | `"Praca da Se — SP"` |
| `CTA_TEXT` | sim | `"QUERO PARTICIPAR"` | `"VEM COM A GENTE"` |
| `TONE` | sim | `"warm-convocatory"` | `"warm-convocatory"` / `"celebratory"` / `"urgent"` |
| `PRODUCT_CATEGORY` | sim | `"community-event"` | `"community-event"` / `"nonprofit"` |
| `PRODUCT_STYLE` | sim | `"documentary-warm"` | `"documentary-warm"` / `"editorial"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `PALETTE_VARIANT` | não | `"golden"` | `"golden"` / `"green-nature"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (convocação local):**
```
Sábado 21, 7h da manhã — na Praça Benedito Calixto.

Vamos caminhar juntos 4km pelas ruas de Pinheiros.
Sem cobrança. Sem ritmo de atleta. Só vizinhança em movimento.

Traz um amigo. Traz sua garrafa. Traz sua história.
Link na bio pra confirmar presença.
```

**Primary Text — Variação B (comunidade + benefício):**
```
Caminhar 30 minutos por dia reduz em 30% o risco de diabetes tipo 2.
Caminhar 30 minutos com vizinhos reduz em 100% a solidão do sábado.

Dia 21, às 7h, na Praça Benedito Calixto. Vem?
```

**Primary Text — Variação C (identidade afetiva):**
```
A Douravita é do bairro.
Então a gente não faz evento "para influencer" — faz evento para quem acorda aqui.

Caminhada em Pinheiros, sábado 7h. Café no fim, por conta da casa.
```

**Título do anúncio (headline):**
- A: `Caminhada de Pinheiros`
- B: `Vem caminhar sábado, 7h`
- C: `A longevidade começa aqui`

## Variações A/B do Formato

1. **V1 — Palette Verde Natureza:** fundo golden → verde #3F7D3F + CTA laranja mantido. Tom mais ecológico, ideal para plantio/limpeza urbana. Melhor em cold audience.
2. **V2 — Foto de Bandeira/Faixa:** substitua grupo em ação por imagem de faixa da organização sendo segurada por voluntários. Tom mais "marcha/manifestação". Converte em audiência engajada previamente.
3. **V3 — Retrato Individual Local:** 1 morador local em close (não grupo), legenda "A dona Cida vai estar lá. E você?". Personaliza, funciona em bairros pequenos/condensados.

## Compliance (BR)

- **Meta Ads — Special Ad Category:** se a "ação local" envolve tema político (protesto, candidatura, pauta eleitoral), precisa autorização de anunciante + disclaimer. Ação neutra (limpeza, plantio, feira) dispensa.
- **CDC + Direito de Imagem:** fotos de pessoas reais exigem autorização de uso de imagem por escrito. Se gerar imagem com IA, marcar no caption "imagem ilustrativa".
- **LGPD + Evento:** coleta de inscrição deve ter consentimento explícito e link para política de privacidade.

## Export Specs

- Formato: PNG ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F504-{acao-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay (Figma/Canva):
- Ícone/seta dentro do CTA
- QR code para mapa/inscrição
- Logo da organização em miniatura (rodapé)
- Fine print ("*evento gratuito, sujeito a mudança")
- URL curto / short link
- Selo "imagem ilustrativa" quando gerado por IA

## Erros Comuns

1. **Data genérica ou ausente:** sem "sábado 9h" visível na imagem, o CTR cai 40% — evento sem data concreta parece causa abstrata.
2. **Localização irreconhecível:** se o bairro não é identificável (sem placa, árvore típica, fachada), perde o gatilho de pertencimento — vira "ação qualquer".
3. **Estética comercial polida:** luz de estúdio ou pessoas obviamente modelos quebra autenticidade. Preferir cenas "feias mas reais" — luz natural, roupa comum.
