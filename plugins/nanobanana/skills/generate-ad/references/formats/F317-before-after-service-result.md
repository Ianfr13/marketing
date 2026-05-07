---
id: F317
template_version: 2.0
name: Before/After Service Result
category: Local Services
subcategory: Visual Proof & Transformation
industry: multi
ad_type: static
angles: [prova-visual, transformacao, autoridade-execucao, social-proof]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [conversao-direta, lead-gen, trust-building, retargeting]
avoid_for: [cold-audience-tofu-brand, regulated-health-claims, premium-anti-promocional]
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
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — before/after com claims é red flag editorial" }
    - { id: taboola_feed_square,    reason: "Native — transformação promete e pode virar clickbait" }
    - { id: taboola_midarticle,     reason: "Native — idem" }
    - { id: yt_masthead,            reason: "16:9 split-screen precisa adaptação; usar variação 16:9" }
    - { id: gdn_leaderboard,        reason: "728x90 — imagens split perdem detalhe" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: fb_right_column,        reason: "Low-res — comparação fica ruim" }
---

# Before/After Service Result

Anúncio estático com split vertical ou horizontal mostrando o resultado de um serviço: antes sujo/velho/quebrado, depois limpo/novo/resolvido. Usar para limpeza, reforma, pintura, dentista estético, transformação visual, jardinagem, detailing automotivo. É a prova visual mais poderosa do catálogo local.

## Psicologia

- **Prova Visual Imediata:** o cérebro processa comparação em <300ms — não precisa ler, entende o valor em si mesma.
- **Projeção Aspiracional:** o espectador automaticamente projeta a transformação no próprio espaço/caso, ativando desejo com zero argumentação verbal.

## Visual DNA

**Paleta (uso exato):**
- Divisor central: linha branca (#FFFFFF) de 4-6px ou gradiente diagonal
- Labels "ANTES"/"DEPOIS": alto contraste — branco sobre fundo dark ou preto sobre fundo claro
- Fundo dos rótulos: preto #0A0A0A (antes) e verde #10B981 (depois) por convenção
- CTA: cor da marca ou vermelho urgência (#DC2626)
- Borda do frame: branca 12-16px (opcional — dá formato de "polaroid")

**Tipografia:**
- "ANTES" / "DEPOIS": sans-serif display bold condensada (Bebas Neue, Anton) caixa alta
- Headline: Montserrat Bold
- Nome do serviço: Inter SemiBold
- CTA: Inter SemiBold caixa alta

**Iluminação do produto:** crítica aqui — as duas fotos (antes e depois) precisam ter **mesma iluminação, mesmo ângulo, mesma distância**. Se diferentes, parece manipulação. Luz natural diurna ou setup flat commercial.

**Fundo:** fotos reais do cliente ou renderização fiel do mesmo ambiente. Se compositado, manter consistência geométrica (mesma perspectiva, mesmas sombras).

**Saturação:** o "depois" pode ter leve boost de saturação/brilho para enfatizar melhoria — mas sem exagero (>15% já parece filtro mentiroso).

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Divisão vertical central com linha branca 4px, ou diagonal 15° para mais dinamismo
2. Esquerda 50%: foto "antes" com label "ANTES" em chip preto top-left
3. Direita 50%: foto "depois" com label "DEPOIS" em chip verde top-right
4. Topo 10-20%: headline "RESULTADO EM 1 DIA" ou "{SERVICE_NAME}: O ANTES E DEPOIS"
5. Base 85-95%: CTA "AGENDAR O MEU"
6. Opcional: ícone circular da marca centralizado sobre o divisor

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: 250px topo e base
- Divisão HORIZONTAL (não vertical): topo "antes", base "depois"
- Top 0-45%: foto "antes" com label "ANTES" chip preto
- 45-50%: linha divisória branca com chip central mostrando nome do serviço
- 50-95%: foto "depois" com label "DEPOIS" chip verde
- Bottom 90-96%: CTA flutuante com leve backdrop

**16:9 (Taboola / banner wide):** SUPORTADO. Layout 50/50 horizontal com slider visual (triângulo divisor simulando comparação deslizante). Funciona em banners editoriais de reforma/limpeza.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a before/after service result static ad in {ASPECT_RATIO} aspect ratio for {BUSINESS_NAME}.

COMPOSITION (horizontal split layout):
- Background: the image is split vertically into two equal halves with a 4px pure white #FFFFFF vertical divider line running top to bottom
- Left half: photo of {BEFORE_DESCRIPTION} — dull/dirty/worn/damaged/untreated state of {SUBJECT}, natural daylight, documentary photography style, realistic no filter
- Right half: photo of {AFTER_DESCRIPTION} — clean/new/restored/treated/renovated state of the same {SUBJECT} from the same angle, same lighting, same distance, subtle +10% brightness and saturation boost only
- Top-left chip (on left half, 10-18% from top): solid black #0A0A0A rounded pill with white Bebas Neue uppercase text "ANTES"
- Top-right chip (on right half): solid green #10B981 rounded pill with white Bebas Neue uppercase text "DEPOIS"
- Top-center overlay (5-15% height): headline "{HEADLINE}" in white Montserrat Bold uppercase on a semi-transparent black strip centered across the top, max 2 lines
- Optional centered over divider (40-50% height): small circular brand emblem "{BRAND_EMBLEM_SLOT}"
- Bottom-center CTA (87-95%): rectangular button with rounded 12px corners, {CTA_COLOR} fill, white bold uppercase text "{CTA_TEXT}", on a short subtle backdrop bar

STYLE:
- Documentary photo realism for both sides, consistent perspective and lighting is CRITICAL
- "Before" and "after" must be the same subject and same angle — only the treated state differs
- No exaggerated color manipulation — realistic improvement only
- All UI text uses solid flat colors with correct spelling mandatory
- Mobile-first legibility, scroll-stopping at thumbnail
- Never forced or fake-looking split — treat as journalistic proof
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Before photo (with ANTES chip)
2. After photo (with DEPOIS chip)
3. White divider line
4. Headline
5. CTA
6. Brand emblem (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with horizontal split (top/bottom) layout:
- Safe zones: avoid top 250px and bottom 250px
- Top 5-45%: "Before" photo fills full width, black chip "ANTES" top-left
- Middle 45-52%: horizontal white divider 4px with small central service name chip
- 52-92%: "After" photo fills full width, green chip "DEPOIS" top-right
- Top overlay (within safe zone): headline centered
- Bottom (92-96%): CTA button with backdrop

Everything else (palette, typography, realism rule) identical to base.
```

### Override 16:9 (Taboola / banner wide)

```
Replace COMPOSITION with wide horizontal split:
- Left 48%: Before photo
- Center 4%: white diagonal divider 12 degrees with service name chip
- Right 48%: After photo
- Top strip: headline
- Bottom strip: CTA button

Palette and typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BUSINESS_NAME` | sim | — | `"Renova Pinturas"` |
| `PRODUCT_CATEGORY` | sim | — | `"local-service-transformation"` |
| `PRODUCT_STYLE` | sim | `"documentary-realistic"` | `"documentary-realistic"` / `"premium-clean"` |
| `SERVICE_NAME` | sim | — | `"Limpeza de estofado"` |
| `SUBJECT` | sim | — | `"gray fabric sofa"` |
| `BEFORE_DESCRIPTION` | sim | — | `"stained, dirty, worn fabric sofa with visible spots and dark patches"` |
| `AFTER_DESCRIPTION` | sim | — | `"completely clean restored fabric sofa, uniform color, no visible marks"` |
| `HEADLINE` | sim | — | `"RESULTADO EM 2 HORAS"` |
| `CTA_TEXT` | sim | — | `"AGENDAR O MEU"` |
| `CTA_COLOR` | não | `"#DC2626"` | `"#DC2626"` / `"#10B981"` |
| `BRAND_EMBLEM_SLOT` | não | — | `"small circular brand logo in center"` |
| `TONE` | sim | `"confident-proof"` | `"confident-proof"` / `"warm-service"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (prova + convite):**
```
Antes: 12 potes de suplemento diferentes, metade vencido, ninguém sabe o que serve pra quê.

Depois: 4 produtos certos, tomados na hora certa, indicados por uma nutricionista que entende de 55+.

A gente faz essa transformação em 15 dias. Sem custo de consulta.
```

**Primary Text — Variação B (foco no resultado):**
```
90 dias atrás ela tomava 8 suplementos sem saber pra quê.

Hoje toma 3, escolhidos por uma nutricionista, e finalmente sente diferença.

Essa transformação é o que a gente faz na Douravita.
```

**Primary Text — Variação C (direta):**
```
Antes: caos.
Depois: plano.

Avaliação nutricional grátis com especialista em 55+.
```

**Título do anúncio (headline):**
- A: `O antes e depois da sua suplementação`
- B: `Transformação em 90 dias`
- C: `Menos potes, mais resultado`

## Variações A/B do Formato

1. **V1 — Slider triangular:** adicionar um triângulo indicador central sugerindo "arraste pra ver". Mais lúdico, funciona bem em Stories onde o usuário espera interatividade.
2. **V2 — Múltiplos casos em grid:** 4 mini-comparações antes/depois em grid 2x2. Mais prova acumulada, menos impacto individual — bom pra retargeting.
3. **V3 — Depoimento sobreposto:** adicionar aspa com fala do cliente ("Fiz há 2 meses, impressionante — Maria, 58") no meio da linha divisória. Adiciona autoridade narrativa.

## Compliance (BR)

- **CDC Art. 37:** before/after não pode ser falso, retocado ou de terceiros sem autorização. Precisa autorização de uso de imagem do cliente assinada.
- **Meta Ads:** categoria "health & wellness" tem política específica que proíbe before/after de corpo/peso — usar before/after de OBJETO (prateleira, casa, carro) é seguro, before/after de PESSOA em contexto de saúde/estética é alto risco de reprovação.
- **ANVISA (se saúde Douravita):** suplemento não pode prometer transformação corporal — antes/depois precisa ser de comportamento/organização, nunca de peso/medida.

## Export Specs

- Formato: JPG 90% (fotos comprimem bem) ou PNG se houver áreas vetoriais grandes
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F317-{negocio-slug}-{servico-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Não incluir no prompt — overlay via Figma/Canva:
- Seta/ícone do CTA
- Logo da marca em miniatura
- Disclaimer legal "*resultado pode variar por caso"
- URL/link de agendamento
- QR code do WhatsApp
- Data do antes e data do depois (para credibilidade)

## Erros Comuns

1. **Iluminação/ângulo diferentes:** se o "antes" é sombrio e o "depois" é claro, a comparação vira fake. Usar mesmo setup fotográfico ou deixar claro que é ilustrativo.
2. **Sem label explícito:** o cérebro não assume qual é antes/depois — sempre rotular com chips "ANTES" e "DEPOIS".
3. **CTA ausente ou fraco:** o poder visual do before/after precisa ser convertido — sempre CTA forte "Agendar", "Quero o Meu", "Transformar o Meu".
