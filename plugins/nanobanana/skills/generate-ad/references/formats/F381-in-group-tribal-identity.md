---
id: F381
template_version: 2.0
name: In-group / Tribal Identity
category: Lifestyle
subcategory: Community & Identity
industry: multi
ad_type: static
angles: [identidade, pertencimento, tribo, status]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [brand-awareness, lead-gen, conversao-direta, community-building]
avoid_for: [mass-market-comoditizado, premium-luxo-solitario]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,               name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,            name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_reels_cover,        name: "Instagram Reels Cover",  aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,            name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,               name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,            name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,        name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network",  aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_feed_square,   name: "Taboola Square",         aspect: "1:1",  pixels: "1080x1080" }
  unsupported:
    - { id: yt_masthead,           reason: "Wide não transmite aperto de grupo" }
    - { id: gdn_leaderboard,       reason: "728x90 — multi-pessoas ilegíveis" }
    - { id: gdn_mobile_banner,     reason: "320x50 — rostos ficam micro" }
    - { id: gdn_large_mobile,      reason: "320x100 — idem" }
    - { id: fb_right_column,       reason: "Thumbnail pequeno perde sinais de tribo" }
funnel_stage_primary: tofu
---

# In-group / Tribal Identity

Anúncio que posiciona o produto como símbolo de pertencimento a uma tribo específica: atletas 55+, mães que priorizam longevidade, profissionais que treinam antes das 6h. A mensagem é "isso é nosso" — ativa identidade social antes de argumento de produto.

## Psicologia

- **Identidade social (Tajfel):** pessoas compram símbolos que confirmam a qual grupo pertencem; produto vira insígnia da tribo.
- **Diferenciação interna/externa:** formato comunica "nós vs. eles" sem hostilidade — eleva o "nós" com códigos visuais reconhecíveis pela tribo.

## Visual DNA

**Paleta (uso exato):**
- Fundo: tom de terra ou cinza quente (#D4C9B8, #2C2C2C) — dependendo se tribo é "outdoor" ou "urbano"
- Destaque de tribo: cor simbólica (laranja #FF6B35 para atletas, verde-oliva #556B2F para longevidade)
- Texto: branco #FFFFFF ou preto #0A0A0A
- Produto: cor natural, sem retoque

**Tipografia:**
- Headline: sans-serif condensada (Oswald, Bebas Neue) — força tribal
- Manifesto/body: Inter Medium
- Tamanho headline: 48-64pt caixa alta

**Iluminação:** natural ambiente, luz forte lateral 30° direita, sombras contrastadas. Estética "não-publicitária" — parece foto da tribo, não foto de campanha.

**Sombras:** duras, blur 8px, opacidade 45%. Textura de fundo com 8% grain.

**Saturação:** baixa-média. Tribo se reconhece em imagens "verdadeiras", não em alta saturação de revista.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Grupo de 3-5 pessoas em semicírculo ou lado-a-lado, ocupando 60% do frame (lado esquerdo-centro)
2. Uniformidade visual sutil: todos com mesmo tipo de roupa, acessório ou postura
3. Produto/símbolo discreto em 1-2 pessoas (camiseta, pote segurado, copo)
4. Manifesto em 2-3 linhas à direita ou bottom: frase de identidade ("Pra quem treina antes do sol")
5. Logo pequeno canto inferior

**9:16 (vertical — ig_stories, fb_stories):**
- Safe zones: topo 250px, base 250px
- 15-70%: grupo vertical empilhado ou cena em pé (foto de grupo clássica)
- 70-85%: manifesto centralizado
- 85-92%: logo

**16:9:** NÃO SUPORTADO. Grupo em wide dispersa e perde aperto tribal. Use formato dedicado F402 (regional) ou F405 para 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a tribal-identity lifestyle ad in {ASPECT_RATIO} aspect ratio positioning {PRODUCT_NAME} as the insignia of {TRIBE_DESCRIPTION}.

COMPOSITION (horizontal layout):
- Main subject: group of {GROUP_SIZE} people depicting {TRIBE_DESCRIPTION}, arranged in semi-circle or side-by-side, occupying 60% of frame on left-center
- Visual cohesion: all subjects share subtle uniform signal ({UNIFORM_SIGNAL}) — same shirt style, same posture, same object held
- 1-2 subjects visibly using {PRODUCT_NAME} as part of the gesture ({PRODUCT_HERO_VISUAL})
- Environment: {ENVIRONMENT_DESCRIPTION}, natural ambient light, 30-degree side key from right, contrasty hard shadows blur 8px 45% opacity
- Background texture: 8% film grain overlay, slight warm/cool cast matching {TRIBE_MOOD}
- Right-center or bottom: manifesto text "{MANIFESTO}" in condensed bold uppercase sans-serif (Oswald/Bebas style), 2-3 lines, solid flat color
- Bottom-right corner: brand mark "{BRAND_NAME}" small, 6% of width

STYLE:
- Documentary tribal photography, Jimmy Nelson reference — feels like a real group, not a casting
- Low-medium saturation, natural skin, Kodak Gold 200 color palette
- Zero advertising polish — raw, grounded, owned
- All text elements use solid flat colors with correct spelling mandatory
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Group silhouette cohesion
2. Uniform signal ({UNIFORM_SIGNAL})
3. Product in gesture
4. Manifesto text
5. Brand mark

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-70% of frame: vertical group portrait (stacked or standing tall formation) depicting {TRIBE_DESCRIPTION}
- 70-82%: manifesto "{MANIFESTO}" centered, max 3 lines
- 82-90%: brand mark centered
Everything else (lighting, palette, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_HERO_VISUAL` | sim | — | `"black jar held casually"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"grounded"` | `"grounded"` / `"minimalist"` / `"rugged"` |
| `TRIBE_DESCRIPTION` | sim | — | `"Brazilian men and women 55-65 who train early"` |
| `UNIFORM_SIGNAL` | sim | — | `"matte training shirts, same posture, chalk on hands"` |
| `ENVIRONMENT_DESCRIPTION` | sim | — | `"empty gym at dawn"` / `"park trail 6am"` |
| `GROUP_SIZE` | sim | `"4"` | `"3"` / `"4"` / `"5"` |
| `TRIBE_MOOD` | sim | — | `"stoic"` / `"warm"` / `"quiet intensity"` |
| `MANIFESTO` | sim | — | `"Pra quem levanta antes do sol."` |
| `BRAND_NAME` | sim | `"Douravita"` | `"Douravita"` |
| `TONE` | sim | `"grounded"` | `"grounded"` / `"proud"` / `"quiet"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (manifesto):**
```
Tem gente que treina pra ficar bonito.
Tem gente que treina pra continuar inteiro.

A Douravita é pra essa segunda galera.

Creatina 300g — formulada pra corpo que já rodou o bastante pra saber o que funciona.
```

**Primary Text — Variação B (inclusão):**
```
Se você tá lendo isso antes das 7h, você é da tribo.

Se ainda levanta pra treinar mesmo depois dos 55, você é da tribo.

Bem-vindo. Sua creatina chegou.
```

**Primary Text — Variação C (identidade direta):**
```
Não é suplemento fitness.
É suplemento de quem não desiste do corpo.

Douravita. Pra longevidade real.
```

**Título do anúncio (headline):**
- A: `Pra quem não para aos 55`
- B: `A creatina da tribo que treina de madrugada`
- C: `Você é da gente`

## Variações A/B do Formato

1. **V1 — Preto e branco:** foto em P&B contrastada (D76 style). Aumenta percepção de autenticidade documental, perde cor de marca.
2. **V2 — Retrato individual:** substitua grupo por close-up de 1 pessoa representativa da tribo (cansada/orgulhosa). Mais íntimo, menos "tribo visível".
3. **V3 — Vista aérea da tribo:** top-down shot do grupo em círculo com produto no centro. Menos emocional mas muito compartilhável.

## Compliance (BR)

- **CDC Art. 37:** manifesto não pode promover discriminação ou excluir injustamente (ex: "só homens", "só ricos").
- **Meta Ads:** uso de pessoas reais exige consentimento. IA generativa deve evitar semelhança com figuras públicas.
- **ANVISA:** manifesto sobre produto saúde não pode prometer performance específica ou cura.

## Export Specs

- Formato: JPG 90% (fotografia) ou PNG
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F381-{tribo-slug}-{variante}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

Adicionar em overlay via Figma/Canva:
- Logo refinado final
- URL / short link
- Selos regulatórios (ANVISA)
- Termos legais em fonte pequena
- QR code
- Botão CTA com seta

## Erros Comuns

1. **Grupo "diverso demais":** se cada pessoa parece de uma tribo diferente, a unificação falha. Escolha 1 eixo de coesão (idade, atividade, look) e mantenha.
2. **Produto dominante:** se o pote vira herói visual, perde o sinal tribal. Produto é detalhe orgânico na cena.
3. **Manifesto publicitário:** frases como "a escolha dos vencedores" matam tribal vibe. Use linguagem da própria tribo, sem polidez de agência.
