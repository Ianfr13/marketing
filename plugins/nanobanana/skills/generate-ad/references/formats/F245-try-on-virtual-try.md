---
id: F245
template_version: 2.0
name: Try-On / Virtual Try
category: Beauty & Personal Care
subcategory: Virtual Experience & AR
industry: fashion
ad_type: static
angles: [self-identification, interactive, tech-ar, reduce-purchase-anxiety]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [fit-critical-products, reduce-returns, eyewear, makeup, fashion, jewelry]
avoid_for: [pure-consumable, b2b, tech-low-fit-risk]
event_tags: [launch, ar-campaign, shade-finder, fit-tool]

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
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "AR/try-on é promocional tech, viola native editorial" }
    - { id: taboola_feed_square,    reason: "Idem" }
    - { id: taboola_midarticle,     reason: "Idem" }
    - { id: yt_masthead,            reason: "16:9 — face + UI de try-on precisa vertical" }
    - { id: fb_marketplace,         reason: "Marketplace não comporta AR demos" }
    - { id: fb_right_column,        reason: "Low-res destrói overlay de UI AR" }
    - { id: gdn_leaderboard,        reason: "728x90 — impossível" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
---

# Try-On / Virtual Try

Anúncio estático que simula uma **experiência de try-on virtual/AR** — pessoa com produto aplicado (batom, óculos, tintura, joia) sobre mockup de UI de app/câmera com overlays de botão, shade-picker, filtro. Incentiva cliente a experimentar antes de comprar via link AR e reduz ansiedade de fit/shade. Usado em categorias onde "parece em mim?" é a pergunta central.

## Psicologia

- **Redução de risco percebido de compra:** "eu testei antes" faz o cérebro computar fit como confirmado, caindo taxa de devolução mental.
- **Engajamento interativo:** botão/overlay sugere interação — mesmo em estático, convida o clique.

## Visual DNA

**Paleta (uso exato):**
- Fundo: retrato do modelo em ambiente neutro (#F4E8D4 creme / #ECE0D1 areia) — sem distração
- UI overlay: preto translúcido (#1A1A1A 70%) para barras e botões, branco (#FFFFFF) para textos/ícones
- Accent de ação: cor da marca OU azul iOS (#007AFF) / verde WhatsApp (#25D366) — feel de app
- Shade swatches (quando aplicável): círculos com cores dos tons disponíveis
- Texto: branco (#FFFFFF) sobre overlay escuro, grafite (#2A2A2A) fora do overlay

**Tipografia:**
- UI labels: sans-serif system-like (SF Pro, Roboto, Inter) — feel de app nativo
- Headline de produto: serif editorial (Cormorant, Playfair) — contrasta com UI
- Botão CTA: sans-serif bold caps (Inter Bold)
- Shade/tom nome: mono small (Plex Mono)

**Iluminação:** retrato com **luz neutra uniforme** (softbox frontal) — importante pra mostrar produto aplicado com fidelidade. Sombras sutis sob queixo. UI overlays são flat (sem shadow artificial).

**Fundo:** liso neutro, grain 3% fotográfico, SEM props competindo. A atenção é face + UI.

**Saturação:** pele natural, produto aplicado em cor fiel (crítico — é prévia do que o cliente vai ver), UI com alta contraste para legibilidade mobile.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Retrato centralizado ocupando 80% da imagem, modelo com produto aplicado (batom, base, óculos, etc.)
2. Overlay de UI simulado:
   - Barra superior translúcida com ícone de câmera + label "DOURAVITA TRY-ON" + X no canto direito
   - Barra inferior com shade-picker horizontal (6-8 círculos coloridos) + 1 destacado ativo
   - Botão flutuante CTA "TESTE AGORA" ou "EXPERIMENTAR" centralizado inferior
3. Label do shade ativo acima do picker ("TOM: HONEY")
4. Wordmark discreto em um canto

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover — PRINCIPAL):**
- Safe zones: evitar top 250px e bottom 250px
- Formato ideal — imita app de câmera vertical
- Top 8-15%: Barra de app (wordmark, ícone fechar)
- 15-80%: Retrato vertical do modelo com produto aplicado
- 80-88%: Shade/filter picker horizontal centralizado
- 88-95%: Botão CTA full-width destacado

**16:9:** NÃO SUPORTADO. Try-on emula vertical mobile — wide descaracteriza. Usar F237 (Shade Range) para horizontal de beleza.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a virtual try-on style static ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME}, simulating an AR app experience on a model's face.

COMPOSITION (face + app UI overlay):
- Background: {BACKGROUND_COLOR_HEX} seamless neutral backdrop with subtle 3% photographic grain, uniform frontal softbox light from 0 degrees
- Main subject (occupying 80% of frame): photorealistic portrait of {MODEL_DESCRIPTION} with {PRODUCT_APPLIED} visibly applied — {APPLIED_DETAIL}, natural skin texture with visible pores, neutral soft expression looking slightly to one side, no other makeup competing, hair simple
- UI OVERLAY (flat, not photographic):
  - Top bar (translucent black #1A1A1A 70% opacity, 60px tall): small camera icon + label "{BRAND_NAME} TRY-ON" ({TRY_ON_LABEL_EN}) in SF Pro Medium 16pt white, X-close icon right side
  - Bottom picker strip (translucent black #1A1A1A 70% opacity, 100px tall): horizontal row of {SHADE_COUNT} small shade swatch circles ({SHADE_SWATCHES_LIST}), each 40px diameter, one highlighted with white outline ring as "currently selected"
  - Just above bottom picker: small label "TOM: {ACTIVE_SHADE_NAME}" ({ACTIVE_SHADE_NAME_EN}) in IBM Plex Mono white 14pt
  - Floating CTA button (centered below picker, 20px below): pill-shape {ACCENT_HEX} with white text "{CTA_TEXT}" Inter Bold caps 18pt, with subtle 8px soft shadow
- Top-left or bottom-right corner outside the overlays: small brand wordmark {BRAND_NAME} subtle

STYLE:
- App-camera realism — feels like a real AR screenshot from iPhone/Android
- UI elements are perfectly flat, not photographed — clean vector geometry
- Model's portrait retains full natural skin detail UNDERNEATH the UI
- Applied product color (shade) must be realistic — this IS a shade preview
- UI text crisp, same feel as system apps (SF Pro / Roboto)
- All text solid flat color, correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Model portrait with applied product
2. Bottom UI picker strip
3. CTA button
4. Active shade label
5. Top app bar
6. Brand wordmark

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts — principal)

```
Replace COMPOSITION with vertical phone-app simulation (primary format):
- Safe zones: avoid top 250px and bottom 250px
- Top bar (8-15%): App UI top bar full-width translucent with brand + close icon
- Main (15-80%): Vertical portrait of model, applied product clearly visible, uniform front light
- Picker (80-88%): Horizontal shade swatch row centered, active shade highlighted
- CTA (88-95%): Full-width pill button with CTA text

Everything else (palette, lighting, UI feel) identical to base. This is the optimal format — use it as default for the format.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Batom Líquido Douravita Beauty"` |
| `PRODUCT_APPLIED` | sim | — | `"liquid matte lipstick in shade HONEY"` |
| `APPLIED_DETAIL` | sim | — | `"warm honey-nude lipstick applied fully and cleanly on lips, matte finish, natural lip texture still visible, no gloss"` |
| `PRODUCT_CATEGORY` | sim | — | `"beauty-makeup"` |
| `PRODUCT_STYLE` | sim | `"app-realism"` | `"app-realism"` / `"editorial-ar"` / `"minimal-tech"` |
| `MODEL_DESCRIPTION` | sim | — | `"Brazilian woman age 55, warm olive skin, natural dark-brown hair pulled back, bare-face baseline"` |
| `SHADE_COUNT` | sim | `"6"` | `"6"` / `"8"` / `"10"` |
| `SHADE_SWATCHES_LIST` | sim | — | `"nude-pink #D4A8A0, soft rose #C48A8C, honey #B87D5A (active), terracotta #A05540, deep wine #5F2B2B, bold red #C2332C"` |
| `ACTIVE_SHADE_NAME` | sim | — | `"HONEY"` |
| `ACTIVE_SHADE_NAME_EN` | não | — | `"HONEY"` |
| `TRY_ON_LABEL_EN` | sim | `"TRY-ON"` | `"TRY-ON"` / `"EXPERIMENTE"` |
| `CTA_TEXT` | sim | — | `"EXPERIMENTAR AGORA"` / `"ABRIR CÂMERA AR"` |
| `BACKGROUND_COLOR_HEX` | sim | `"#F4E8D4"` | `"#F4E8D4"` / `"#ECE0D1"` |
| `ACCENT_HEX` | sim | `"#D4A574"` | `"#D4A574"` / `"#007AFF"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `TONE` | sim | `"app-realism-minimal"` | `"app-realism-minimal"` / `"editorial-tech"` / `"playful-interactive"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"9:16"` | `"9:16"` / `"4:5"` / `"1:1"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (interativo):**
```
Ansiedade de comprar batom online sem saber se cai bem em você?

A gente resolveu. Linha Nude Natural Douravita Beauty agora tem Try-On AR — aponta a câmera e testa 6 shades antes de comprar.

Link na bio pra abrir o AR direto no seu IG.
```

**Primary Text — Variação B (convite):**
```
HONEY, o nude que combina com pele quente brasileira.

Teste em você antes de pedir. Abre a câmera AR na bio e escolhe o seu tom.

Se não for o HONEY, tem mais 5 esperando.
```

**Primary Text — Variação C (direta):**
```
Não adivinha. Testa.

Try-On AR Douravita Beauty — 6 shades de nude, aplicação virtual em 3 segundos.

Link na bio.
```

**Título do anúncio (headline):**
- A: `Try-On AR — Douravita Beauty`
- B: `Experimenta antes de comprar`
- C: `6 nudes — qual combina com você?`

## Variações A/B do Formato

1. **V1 — Split Before/During:** dividir imagem em metade esquerda (face sem produto) e metade direita (face com produto via AR). Mostra o "antes" e "depois" do try-on no mesmo frame. Mais didático.
2. **V2 — Multi-Shade Grid:** 4 mini-retratos em grid 2×2 mostrando o mesmo modelo com 4 shades diferentes aplicados — "qual é o seu?". Funciona como shade-finder visual.
3. **V3 — Dispositivo Real (mockup):** iPhone real segurado por mão em frame, tela exibindo o try-on. Mais "tangível", mostra o produto em contexto de uso. Estética product shot + UI.

## Compliance (BR)

- **CDC Art. 37:** shade mostrado no AR DEVE corresponder ao produto físico. Diferença visual = propaganda enganosa e reclamação de devolução.
- **Meta Ads:** ads com UI de app simulado podem ser flagged se parecerem "mislead" (cliente acha que é ad nativo do IG). Garantir que ainda parece ad.
- **ANVISA (cosméticos):** try-on de produto de beleza não pode sugerir benefício não comprovado ("clareia pele em 1 uso").
- **Privacidade/AR:** se o CTA leva a AR real que usa câmera do usuário, disclosure de uso de câmera e LGPD obrigatório no destino.

## Export Specs

- Formato: PNG (UI + tipografia crisp) 
- Color space: sRGB (shades precisam fidelidade cromática)
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F245-{produto-slug}-try-on-{shade-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve tentar gerar estes elementos:
- Ícones de app exatos (câmera, X-close, share) — inserir SF Symbols / Material Icons oficiais em vetor
- Logo vetorial da marca
- QR code que abre o AR real
- URL da experiência AR
- Disclaimer ("*experiência ilustrativa")
- Números de versão / build do app

## Erros Comuns

1. **Produto aplicado com cor errada:** se o "HONEY" no swatch é #B87D5A mas o batom no lábio está #D4A8A0 (rosa), o AR perde toda credibilidade. Casar cor swatch × cor aplicada é obrigatório.
2. **UI muito "art":** overlays com gradientes exóticos, drop shadows exagerados, ícones custom. Quebra o feel "real app". Manter UI plana, minimalista, sistema-like.
3. **Modelo "maquiada demais":** se a baseline tem delineador, cílios, sombra e blush, não dá pra isolar o efeito do produto que está sendo testado. Baseline tem que ser "clean".
