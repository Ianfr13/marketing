---
id: F410
template_version: 2.0
name: CPF na Nota / Doacao
category: Brasil & LATAM
subcategory: Causa & Impacto Social
industry: multi
ad_type: static
angles:
- causa-social
- proposito
- identificacao-fiscal
- beneficio-duplo
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- brand-awareness
- marca-com-proposito
- diferenciacao
- engagement
avoid_for:
- premium-luxo-puro
- b2b-enterprise
- campanha-sem-causa-real
event_tags:
- outubro-rosa
- novembro-azul
- natal-solidario
- dia-doacao
aspect_ratios:
  '1:1':
    pixels: 1080x1080
    layout: horizontal
  '4:5':
    pixels: 1080x1350
    layout: horizontal
    recommended: true
  '9:16':
    pixels: 1080x1920
    layout: vertical
  '16:9':
    pixels: 1200x628
    layout: wide
    supported: false
placements:
  supported:
  - id: ig_feed
    name: Instagram Feed
    aspect: '4:5'
    pixels: 1080x1350
    recommended: true
  - id: ig_stories
    name: Instagram Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_reels_cover
    name: Instagram Reels Cover
    aspect: '9:16'
    pixels: 1080x1920
  - id: ig_explore
    name: Instagram Explore
    aspect: '1:1'
    pixels: 1080x1080
  - id: fb_feed
    name: Facebook Feed
    aspect: '4:5'
    pixels: 1080x1350
  - id: fb_stories
    name: Facebook Stories
    aspect: '9:16'
    pixels: 1080x1920
  - id: fb_marketplace
    name: Facebook Marketplace
    aspect: '1:1'
    pixels: 1080x1080
  - id: meta_audience_network
    name: Meta Audience Network
    aspect: '1:1'
    pixels: 1080x1080
  - id: yt_shorts_cover
    name: YouTube Shorts Cover
    aspect: '9:16'
    pixels: 1080x1920
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — causa social fora de contexto editorial
  - id: taboola_feed_square
    reason: Native — copy de causa não combina
  - id: taboola_midarticle
    reason: Native feel específico para conteúdo
  - id: yt_masthead
    reason: 16:9 — hierarquia de causa-produto se perde
  - id: gdn_leaderboard
    reason: 728x90 — copy de causa + produto não cabem
  - id: gdn_mobile_banner
    reason: 320x50 — insuficiente
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — nome da instituição ilegível
template_color_defaults:
  BG_PRIMARY: '#EF7CA4'
  BG_SECONDARY: '#2B72B8'
  BG_SECONDARY_2: '#2E8B57'
  ACCENT: '#F5B800'
  CTA_BG: '#000000'
  CTA_TEXT: '#FFFFFF'
default_hero: photorealistic hero shot of {PRODUCT_HERO_VISUAL}, soft warm key light
  from top-left at 45 degrees (4000K), subtle specular, drop shadow at 45 degrees
  angle 20px soft blur 25% opacity
template_text_defaults:
  CAUSE_COLOR: '#EF7CA4'
  CAUSE_NAME: Coração Saudável 55+
  DONATION_STATEMENT: Cada compra apoia o programa Coração Saudável.
  INSTITUTION_NAME: Instituto Coração Brasil
  INSTITUTION_SHORT: ICB
  TRANSPARENCY_NOTE: 100% do valor doado vai para exames preventivos.
---

# CPF na Nota / Doacao

Estático que vincula compra a doação — "CPF na nota doa X% para ONG Y" ou "a cada compra, 1 real para [instituição]". Gancho de propósito ativa gatilho emocional em audiência classe B/C consciente. Usar para marca com causa real, não greenwashing.

## Psicologia

- **Beneficio duplo cognitivo:** "eu compro o que queria + ajudo alguém" ativa dois circuitos de recompensa simultâneos (gratificação pessoal + altruísmo percebido) — eleva conversão e reduz culpa em compra supérflua.
- **Identidade moral pública:** ao "comprar com CPF na nota", consumidor age como agente do bem mesmo sem custo adicional — posta e compartilha orgânico.

## Visual DNA

**Paleta (uso exato):**
- Fundo: rosa-outubro (#EF7CA4) / azul-novembro (#2B72B8) / verde-esperança (#2E8B57) conforme causa
- Texto principal: branco (#FFFFFF)
- Destaque (coração/símbolo): amarelo-ouro (#F5B800) ou branco
- CTA: preto sólido com texto branco
- Logo ONG: manter fidelidade à marca da instituição

**Tipografia:**
- Headline: sans-serif bold humanista (Inter Bold, Source Sans) — tom solidário, não agressivo
- Valor doado: ultra-bold condensada quando aplicável
- Body: Inter Regular
- Logo/nome ONG: conforme manual de marca da instituição

**Iluminação do produto:** key light 45° top-left, luz soft warm (4000K), specular sutil. Drop shadow 45°, blur 20px, preto 25%. Produto limpo, sem motion.

**Fundo:** cor chapada com ícones relacionados à causa em baixa opacidade (coração, laço, mão estendida) espalhados como padrão sutil 4%. 6% noise.

**Saturação:** média, tom acolhedor.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Produto hero à esquerda (35%)
2. Destaque central: ícone grande (coração, laço) + texto "CPF NA NOTA DOA R$ X"
3. Headline top-right: "SUA COMPRA, CAUSA REAL"
4. Faixa horizontal na parte inferior do topo com nome da instituição + logo pequeno
5. Selo "PARCERIA [INSTITUIÇÃO]" circular top-right
6. CTA preto retangular na base
7. Microcopy com prazo e transparência ("*doações auditadas mensalmente em douravita.com.br/impacto")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 15-20%: headline + logo da ONG
- 20-48%: Produto hero centralizado
- 48-75%: ícone grande de causa + valor/percentual doado destacado
- 75-88%: CTA full-width
- 88-100%: microcopy de transparência

**16:9:** NÃO SUPORTADO. Narrativa causa-produto precisa vertical. Redirecionar para F121 com linha rodapé mencionando causa.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a purpose-driven cause-related ad in {ASPECT_RATIO} aspect ratio for {PRODUCT_NAME} linking purchase to donation for {CAUSE_NAME}.

COMPOSITION (horizontal layout):
- Background: flat {CAUSE_COLOR} (e.g. {BG_PRIMARY} for breast cancer / {BG_SECONDARY} for prostate awareness / {BG_SECONDARY_2} for sustainability), with faint 4% pattern of small cause icons (hearts, ribbons, open hands) in low-opacity white scattered across, subtle 6% noise
- Left (35% width): {HERO_SCENE}
- Center: large cause icon (heart / ribbon / hand) in {ACCENT} or white, paired with bold text "{DONATION_STATEMENT}" (e.g. "CPF NA NOTA DOA R$ 2 PARA {CAUSE_NAME}") in white humanist sans-serif bold (Inter / Source Sans)
- Top-right: headline "{HEADLINE}" (e.g. "SUA COMPRA\nVIRA CAUSA REAL") in white Inter Bold uppercase, max 2 lines
- Top-strip horizontal band: small institution logo placeholder + "{INSTITUTION_NAME}" in white Inter SemiBold
- Top-right corner: circular white badge with cause color bold text "PARCERIA {INSTITUTION_SHORT}", rotated -8 degrees
- Bottom center: solid {CTA_BG} rectangular CTA button with white bold text "{CTA_TEXT}"
- Bottom micro-text: "*{TRANSPARENCY_NOTE}" (e.g. "doações auditadas mensalmente em douravita.com.br/impacto") in white Inter Regular

STYLE:
- Warm, purpose-forward, non-agressive — acolhedor not pushy
- Emotion signaled by cause color and icon, not by shock imagery
- All text solid flat colors with correct spelling mandatory
- Only hero product has photographic lighting — cause elements flat
- No performative imagery (children crying, hospital beds) — abstract symbolic only
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Cause icon + donation statement
2. Product hero
3. Headline
4. Institution name strip
5. Partnership badge
6. CTA
7. Transparency micro-text

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-20%): headline + institution name strip
- Middle-upper (20-48%): product hero centered
- Middle-lower (48-75%): big cause icon centered + donation statement below
- Lower (75-88%): full-width black CTA button
- Bottom (88-100%): transparency micro-text

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"matte-black plastic jar with gold foil label, 300g supplement"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | — | `"purpose-warm"` (purpose-warm/institutional/premium) |
| `CAUSE_NAME` | sim | — | `"Outubro Rosa"` / `"Novembro Azul"` / `"GRAACC"` |
| `CAUSE_COLOR` | sim | — | `"#EF7CA4"` / `"#2B72B8"` / `"#2E8B57"` |
| `INSTITUTION_NAME` | sim | — | `"GRAACC — Grupo de Apoio à Criança com Câncer"` |
| `INSTITUTION_SHORT` | sim | — | `"GRAACC"` |
| `DONATION_STATEMENT` | sim | — | `"CPF NA NOTA DOA R$ 2 PARA O GRAACC"` |
| `HEADLINE` | sim | — | `"SUA COMPRA\nVIRA CAUSA REAL"` |
| `TRANSPARENCY_NOTE` | sim | — | `"doações auditadas mensalmente em douravita.com.br/impacto"` |
| `TONE` | sim | `"acolhedor-direto"` | `"acolhedor-direto"` / `"institucional"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `CTA_TEXT` | não | `"COMPRAR E DOAR"` | `"COMPRAR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (direto causa):**
```
Sua creatina vira apoio real.

A cada Creatina Douravita 300g comprada com CPF na nota, R$ 2 vão direto para o GRAACC, que apoia crianças com câncer em tratamento no Hospital Samaritano.

Auditamos todo mês. Relatório aberto.
```

**Primary Text — Variação B (transparência):**
```
Em março doamos R$ 4.870 para o GRAACC. Em abril queremos dobrar.

Compra a Creatina Douravita 300g com CPF na nota. R$ 2 de cada pote vira transporte, remédio ou material para crianças em tratamento.
```

**Primary Text — Variação C (curta/forte):**
```
Seu CPF vale R$ 2 pra quem precisa.

Creatina Douravita 300g — compra com CPF na nota e nós doamos R$ 2 ao GRAACC.
```

**Título do anúncio (headline):**
- A: `CPF na nota doa R$ 2`
- B: `Compra que vira causa`
- C: `Douravita + GRAACC`

## Variações A/B do Formato

1. **V1 — Meta de Arrecadação:** adiciona barra de progresso ("Já arrecadamos R$ 12.500 de R$ 50.000") em vez de selo circular. Ativa cooperação coletiva, bom para campanha sazonal.
2. **V2 — Depoimento da Instituição:** substitui ícone por foto real (com consentimento) de beneficiário / profissional da ONG + 1 frase de aspas. Aumenta emoção, requer cuidado ético.
3. **V3 — Causa Ambiental:** fundo verde #2E8B57 com padrão de folhas, ONG ambiental (SOS Mata Atlântica). Parceria diferente, mesmo layout.

## Compliance (BR)

- **CDC + Lei da Transparência:** valor da doação e destinação devem ser verificáveis. Divulgar relatório (mensal ou trimestral) público.
- **Meta Ads:** campanha com causa precisa ser real — parceria formalizada por contrato com a ONG. Falso "greenwashing" é reprovado e gera denúncia.
- **Produto saúde (Douravita):** ANVISA neutro — formato social. Evitar associar a causa ao produto de forma que sugira benefício clínico (ex: "creatina que cura câncer" é violação grave).
- **Receita Federal:** se empresa abate a doação como incentivo fiscal (Art. 13 Lei 9.249), não pode comunicar como "doação do cliente" — é contribuição empresarial.

## Export Specs

- Formato: PNG (preferido) ou JPG 90% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72
- Nome do arquivo: `F410-{produto-slug}-{causa-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo oficial da ONG (SVG autorizado)
- Logo da marca Douravita
- Selos regulatórios
- QR code para relatório de impacto
- URL/short link para página de transparência
- Seta/ícone de CTA
- Termos legais (valor exato, período, auditoria)

## Erros Comuns

1. **Greenwashing sem parceria real:** comunicar doação sem contrato/prova gera denúncia a Procon e Senacon. Sempre formalizar antes de anunciar.
2. **Imagem apelativa de vítima:** fotos explícitas de crianças doentes, hospitais — reprovado por Meta e gera crítica ética. Usar símbolos abstratos.
3. **Valor genérico "uma parte do lucro":** público exige número/percentual claro. "R$ 2 por pote" converte mais que "parte do lucro".
