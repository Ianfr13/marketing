---
id: F228
template_version: 2.0
name: Leftovers / Reuse Recipe
category: Food & Beverage
subcategory: Recipe Inspiration / Reuse
industry: food
ad_type: static
angles:
- educacao
- engajamento
- economia
- sustentabilidade
funnel_stages:
- tofu
- mofu
funnel_stage_primary: tofu
audience_temp:
- cold
- warm
complexity: 3
text_heavy: true
generation_steps: 1
best_for:
- brand-awareness
- engajamento
- lead-gen
- educacional
avoid_for:
- bofu-urgente
- liquidacao
- b2b-enterprise
event_tags:
- monday-reset
- post-holiday
- sustainability-week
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
  unsupported:
  - id: taboola_feed_thumbnail
    reason: Native — receita com CTA brand é promocional
  - id: taboola_feed_square
    reason: Native — passo-a-passo visual parece infográfico comercial
  - id: taboola_midarticle
    reason: Native — precisa ficar como conteúdo editorial, não ad
  - id: yt_masthead
    reason: Stack vertical de ingredientes + steps não funciona em 16:9
  - id: gdn_leaderboard
    reason: 728x90 — receita ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res desktop — steps ilegíveis
template_color_defaults:
  BG_PRIMARY: '#F5EFE6'
  BADGE_BG: '#3E2723'
  ACCENT: '#E63946'
  ACCENT_2: '#F59E0B'
  ACCENT_3: '#10B981'
  ACCENT_4: '#2563EB'
  CTA_BG: '#0A0A0A'
  CTA_TEXT: '#FFFFFF'
---

# Leftovers / Reuse Recipe

Anúncio estático com receita rápida (3-4 passos) reaproveitando sobras ou ingredientes comuns, com prato final hero no topo, lista de ingredientes à esquerda e passos numerados à direita. Usar para conteúdo de valor (engajamento orgânico-like pago), posicionamento "a marca que te ajuda no dia-a-dia" e captura de leads via receita salvável.

## Psicologia

- **Utilidade percebida = reciprocidade:** receita útil e gratuita ativa gatilho de reciprocidade — público sente "deve algo" à marca (save + follow + compra futura).
- **Validação de competência:** "eu sei cozinhar isso" aumenta autoestima; marca associada ao momento fica memorável.

## Visual DNA

**Paleta (uso exato):**
- Fundo: bege claro (#F5EFE6) ou papel kraft (#D4B88A) — tom "caderno de receitas"
- Prato final hero: cores naturais saturação +10%
- Números dos passos (1, 2, 3, 4): círculos coloridos fortes (#E63946 / #F59E0B / #10B981 / #2563EB) em sequência
- Texto principal: marrom escuro (#3E2723) ou preto carvão (#1A1A2E)
- Lista de ingredientes: checkboxes pretas
- CTA: preto sólido

**Tipografia:**
- Headline "RECEITA RÁPIDA": Playfair Display italic, 44pt
- Nome da receita: Poppins SemiBold, 38pt
- Números dos passos: Anton condensed, 60pt dentro dos círculos
- Texto dos passos: Inter Medium, 20pt line-height 1.5
- Ingredientes: Inter Medium, 22pt
- Tempo total badge: Inter Bold, 18pt uppercase

**Iluminação do prato:** natural daylight-inspired 5000K top-45° soft light (estilo food blog caseiro). Sem drama, sem specular excessivo. Contact shadow 50° blur 30px preto 20%.

**Fundo:** papel kraft/bege com textura 5%, opcional doodles finos (ervas, talheres desenhados à mão em preto, opacidade 15%).

**Saturação:** prato +10%, acompanhamentos naturais. Círculos dos passos saturados para chamar atenção sequencial.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 12%: Headline "RECEITA RÁPIDA" em serif italic + badge "⏱ 10MIN"
2. Centro-topo (30%): prato final hero top-down 45°
3. Abaixo: nome da receita centralizado em Poppins
4. Centro-meio: divisão horizontal
5. Esquerda (40%): lista de 4-6 ingredientes com checkboxes
6. Direita (55%): 4 passos numerados com círculos coloridos (1 vermelho, 2 laranja, 3 verde, 4 azul) + texto curto
7. Base: CTA preto full-width "SALVE A RECEITA"

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px e bottom 250px
- Top 10%: Headline "RECEITA 10MIN"
- 10-40%: Prato final hero centralizado
- 40-48%: Nome da receita
- 48-72%: 4 passos numerados em stack vertical (círculo + texto ao lado)
- 72-85%: Lista de ingredientes em 2 colunas
- 85-95%: CTA

**16:9:** NÃO SUPORTADO. Receita 4-passos + ingredientes + prato hero não respira em wide. Usar F220 (Menu Showcase) para horizontal de food.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create an editorial Leftovers / Reuse Recipe ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (recipe-card layout):
- Background: {BG_PRIMARY} or kraft paper {BG_COLOR} with 5% paper texture, subtle hand-drawn doodle accents at 15% opacity (herb sprigs, utensils) in the corners
- Top (8-18%): headline "{HEADLINE}" in Playfair Display italic, dark brown {BADGE_BG}, with a small rectangular badge "{TIME_BADGE}" next to it in Inter Bold uppercase
- Upper-center (18-45%): photorealistic top-down 45-degree hero shot of {FINAL_DISH_VISUAL}, daylight 5000K soft key light from top-left, natural colors saturated +10%, contact shadow beneath at 50 degrees with 20% opacity
- Beneath dish (45-52%): recipe name "{RECIPE_NAME}" in Poppins SemiBold dark brown, centered
- Middle section (52-87%): horizontal divided layout — LEFT column (40% width): label "INGREDIENTES" in Inter Bold uppercase, beneath it list of 4-6 ingredients "{INGREDIENT_LIST}" each with a black square checkbox in Inter Medium; RIGHT column (55% width): 4 numbered steps, each starting with a colored circular number (step 1 {ACCENT}, step 2 {ACCENT_2}, step 3 {ACCENT_3}, step 4 {ACCENT_4}), each number in Anton condensed large white inside the circle, step text "{STEP_TEXT}" in Inter Medium beside the number
- Bottom strip (90-98%): full-width CTA button in {CTA_BG} with white bold text "{CTA_TEXT}"

STYLE:
- Handmade recipe-book / food-blog aesthetic, warm and inviting
- Doodle accents are VERY subtle, never cartoonish
- All text elements use solid flat colors with correct spelling mandatory
- Numbered circles create sequential visual rhythm for steps
- Scroll-stopping via appetite trigger + utility promise
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Final dish hero
2. Recipe name
3. Four numbered steps
4. Ingredient list
5. Headline and time badge
6. CTA button

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (8-15%): Headline "{HEADLINE}" + time badge
- Upper (15-42%): Final dish hero centered top-down
- Middle (42-50%): Recipe name "{RECIPE_NAME}" centered
- Lower-middle (50-72%): Four numbered steps stacked vertically (colored circle + text beside each)
- Lower (72-85%): Ingredient list in 2-column grid with checkboxes
- Bottom (85-95%): CTA full-width black button

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita Receitas"` |
| `HEADLINE` | sim | `"RECEITA RÁPIDA"` | `"10 MIN E TÁ PRONTO"` |
| `RECIPE_NAME` | sim | — | `"Pancake Fit com Creatina"` |
| `FINAL_DISH_VISUAL` | sim | — | `"stack of fluffy pancakes drizzled with honey, banana slices on top, dusting of powder beside it"` |
| `PRODUCT_CATEGORY` | sim | — | `"food"` (food/beverage/recipe) |
| `PRODUCT_STYLE` | sim | `"handmade"` | `"handmade"` / `"minimalist"` / `"editorial"` |
| `TIME_BADGE` | sim | — | `"⏱ 10 MIN"` |
| `INGREDIENT_LIST` | sim | — | `"2 ovos · 1 banana · 1 scoop creatina Douravita · 2 col. aveia · canela a gosto · mel"` |
| `STEP_TEXT` | sim | — | `"1 Amasse a banana · 2 Bata tudo no liquidificador · 3 Frite por 1 min cada lado · 4 Finalize com mel"` |
| `TONE` | sim | `"friendly"` | `"friendly"` / `"editorial"` / `"energetic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `BG_COLOR` | sim | `"#F5EFE6"` | `"#D4B88A"` (kraft) |
| `CTA_TEXT` | não | `"SALVE A RECEITA"` | `"VER MAIS RECEITAS"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (utilidade):**
```
Pancake fit com creatina — 10 minutos, 1 scoop, 4 ingredientes.

Pós-treino de segunda resolvido. Salva aí pra fazer amanhã de manhã.

Dica: use Creatina Douravita pra garantir a dose correta sem alterar sabor.
```

**Primary Text — Variação B (receita salvável):**
```
SALVA ESSA RECEITA 📌

Pancake Fit com Creatina — pronto em 10min:

✅ 2 ovos
✅ 1 banana
✅ 1 scoop Creatina Douravita
✅ 2 col. aveia

Bate, frita, come. Simples assim.
```

**Primary Text — Variação C (educativa):**
```
Não sabia como tomar creatina no café da manhã?

Essa pancake resolve: creatina já vai na massa, sem alterar sabor, e você ainda começa o dia com proteína e carboidrato balanceados.

Receita completa na imagem.
```

**Título do anúncio (headline):**
- A: `Pancake fit em 10min`
- B: `Receita pós-treino salvável`
- C: `Creatina direto no café`

## Variações A/B do Formato

1. **V1 — Fundo Kraft Escuro:** troca bege por #D4B88A kraft paper + texto marrom. Visual "caderno de avó" rústico.
2. **V2 — Foto em Close de Um Passo:** em vez de prato final + 4 passos, mostrar close fotográfico de 1 passo-chave (flip da pancake) em destaque + lista condensada. Mais apetitoso, menos didático.
3. **V3 — Vídeo Stop-motion Thumbnail:** formato adaptado para cover de carrossel ou Reels, com passo em foco sobre fundo dos ingredientes espalhados (flat-lay). Usa mesma receita mas com trigger "ver vídeo".

## Compliance (BR)

- **ANVISA (suplementos):** receita com creatina não pode prometer "cura fadiga", "emagrece" — manter em nutrição, sabor, conveniência.
- **CDC + Art. 37:** se receita for patrocinada por marca, declarar relação comercial visível ("Receita com Creatina Douravita").
- **Meta Ads:** conteúdo educativo passa bem; evitar alegações nutricionais específicas sem base ("tem 30g de proteína" exige info nutricional real).

## Export Specs

- Formato: PNG (nitidez da tipografia + checkboxes)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F228-{receita-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Ícones vetoriais finos (panela, colher) se doodles muito carregados
- Logo da marca em miniatura (rodapé)
- Botão "SAVE" nativo IG em overlay (mensagem visual)
- URL / short link para página de receitas
- Info nutricional em caixa pequena no rodapé
- QR code para PDF da receita completa

## Erros Comuns

1. **Passos genéricos ("misture bem"):** passo precisa ser visual e específico ("bata 30s no liquidificador"). Utilidade percebida cai se instrução é vaga.
2. **Prato final mal iluminado:** se comida não parece apetitosa, receita inteira perde peso. Investir na foto hero do prato final.
3. **Círculos dos passos em cores neutras/iguais:** quebra a leitura sequencial. Paleta vermelho-laranja-verde-azul guia o olho 1→2→3→4.
