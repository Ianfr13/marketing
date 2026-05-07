---
id: F187
template_version: 2.0
name: Character/Skin Showcase
category: App, Mobile & Games
subcategory: Cosmetic & Character Drops
industry: tech
ad_type: static
angles: [colecionismo, fomo, identidade, rarity]
funnel_stages: [mofu, bofu]
audience_temp: [warm, hot]
complexity: 3
text_heavy: false
generation_steps: 1
best_for: [conversao-direta, engajamento, in-app-purchase, retargeting-gamer]
avoid_for: [premium-luxo, b2b-enterprise, cold-audience-nao-gamer]
event_tags: [season-launch, battle-pass, limited-drop, anniversary]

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
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — cosmético gamer viola tom editorial" }
    - { id: taboola_midarticle,     reason: "Native — VFX saturado destoa do contexto editorial" }
    - { id: yt_masthead,            reason: "16:9 não comporta hero character vertical em escala" }
    - { id: gdn_leaderboard,        reason: "728x90 — character perde detalhe de skin em tira fina" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço para hero + rarity tag" }
    - { id: fb_right_column,        reason: "Low-res — detalhe de skin não fica legível" }
---

# Character/Skin Showcase

Anúncio estático focado em personagem, skin ou item cosmético de mobile game/app — hero art em pose icônica, aura de raridade e tag de "NEW" ou "LIMITED". Usar em mid/bottom-funnel de players já engajados para empurrar compra in-app, battle pass ou drop de temporada.

## Psicologia

- **Colecionismo + Identidade:** jogadores compram skins para expressar self dentro do game; raridade ativa gatilho de pertencimento a tribo de "quem tem".
- **FOMO de drop limitado:** tag "LIMITED" + aura energética cria janela de decisão curta; player teme perder skin que não volta mais.

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente escuro saturado (#1A1A2E → #16213E) com partículas de luz
- Accent rarity: vermelho/rosa neon (#E94560) para "LIMITED", roxo (#9D4EDD) para "EPIC", dourado (#FFD60A) para "LEGENDARY"
- Texto principal: branco puro (#FFFFFF)
- CTA: accent rarity sólido com texto branco

**Tipografia:**
- Nome do skin/character: sans-serif condensada pesada (Montserrat Bold / Anton) caixa alta, 42-56pt
- Tag de raridade: sans ultra-bold com tracking +8% (RARITY chip)
- CTA: Inter SemiBold 22-24pt

**Iluminação do character:** key light atrás do personagem criando rim light colorido (da cor da raridade); fill light frontal suave 30%. Bordas do character com glow emissivo ~3px da cor da raridade. Drop shadow por baixo: ângulo 90°, blur 30px, preto 50% opacidade.

**Fundo:** gradiente com **8% noise/grain** + partículas de bokeh desfocadas da cor da raridade (opacidade 20-40%). Raio de luz radial atrás do character sugerindo "revelação".

**Saturação:** character em alta fidelidade com cores vibrantes; fundo dessaturado para não competir; accents neon puros.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Character hero centralizado em pose icônica, ocupando 65% da altura
2. Rim light colorido da cor da raridade envolvendo a silhueta
3. Tag de raridade (chip retangular) top-left com rotação 0°
4. Nome do skin em caixa alta logo abaixo do character (parte inferior do frame)
5. Subtítulo curto ("NEW DROP" / "SEASON 5") acima do nome
6. CTA pill na base central ("CLAIM NOW" / "UNLOCK")
7. Badge de preço in-game (moedas/gems) no canto direito

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: top 250px e bottom 250px evitados
- Top 10-20%: Subtítulo + tag de raridade
- 20-75%: Character hero centralizado, maior e full-body
- 75-85%: Nome do skin em destaque
- 85-92%: CTA pill
- 92-100%: Badge de preço (ok cortar)

**16:9:** NÃO SUPORTADO. Hero de character funciona em vertical/quadrado. Para 16:9 use F189 (horizontal lineup de characters).

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-impact Character/Skin Showcase ad in {ASPECT_RATIO} aspect ratio for mobile game "{GAME_NAME}" featuring the character skin "{SKIN_NAME}".

COMPOSITION:
- Background: dark saturated radial gradient from deep navy #1A1A2E outer to #16213E inner, subtle 8% film grain, floating soft bokeh particles in {RARITY_COLOR} at 25% opacity, radial light beam behind character suggesting reveal moment
- Center: full-body hero render of {CHARACTER_DESCRIPTION} in iconic action pose, occupying 65% of image height, high-fidelity stylized game art, cel-shaded or semi-realistic consistent with {ART_STYLE}, facing camera at slight angle
- Character lighting: rim light from behind in {RARITY_COLOR} glowing 3px edge emissive, soft frontal fill light at 30% intensity, drop shadow directly below character at 90 degrees with 30% opacity soft blur
- Top-left: rectangular rarity chip "{RARITY_TAG}" in {RARITY_COLOR} solid fill with white ultra-bold uppercase text, small rounded corners
- Lower-center: skin name "{SKIN_NAME}" in white bold condensed uppercase, large scale
- Just above skin name: small subtitle "{SUBTITLE}" in {RARITY_COLOR} uppercase with wide letter spacing
- Bottom-center: pill-shaped CTA button in {RARITY_COLOR} with white bold text "{CTA_TEXT}", clean typography only
- Top-right corner: small price badge with in-game currency icon (gems or coins) and number "{PRICE}"

STYLE:
- Scroll-stopping gamer aesthetic, VFX-rich but readable
- All text elements use solid flat colors with correct spelling mandatory
- Character is the only photographic/rendered element — all UI flat
- Cinematic dramatic lighting, epic mood
- Mobile-first legibility, readable at Instagram thumbnail size (~200px tall)
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Character hero
2. Skin name
3. Rarity chip
4. CTA button
5. Subtitle
6. Price badge (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (10-20%): subtitle "{SUBTITLE}" + rarity chip "{RARITY_TAG}" centered
- Middle (20-75%): full-body character hero enlarged, centered, same rim light and rendering specs
- Lower (75-85%): skin name "{SKIN_NAME}" white bold uppercase
- Bottom-safe (85-92%): pill CTA in {RARITY_COLOR}
- Below safe (92-100%): price badge (crop-safe)

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `GAME_NAME` | sim | — | `"Longevity Quest"` |
| `CHARACTER_DESCRIPTION` | sim | — | `"elder warrior with silver beard, glowing runes on armor, holding staff"` |
| `SKIN_NAME` | sim | — | `"IRON SENIOR"` |
| `RARITY_TAG` | sim | `"LIMITED"` | `"LEGENDARY"` / `"EPIC"` / `"RARE"` / `"LIMITED"` |
| `RARITY_COLOR` | sim | `"#E94560"` | `"#FFD60A"` (lendário) / `"#9D4EDD"` (épico) |
| `ART_STYLE` | sim | `"stylized cel-shaded"` | `"semi-realistic"` / `"anime"` / `"3D cartoon"` |
| `SUBTITLE` | sim | `"NEW DROP"` | `"SEASON 5"` / `"ANNIVERSARY DROP"` |
| `PRICE` | não | — | `"950 GEMS"` |
| `CTA_TEXT` | não | `"CLAIM NOW"` | `"UNLOCK"` / `"GET SKIN"` |
| `TONE` | sim | `"epic"` | `"epic"` / `"playful"` / `"mysterious"` |
| `PRODUCT_STYLE` | sim | `"premium"` | `"premium"` / `"playful"` |
| `PRODUCT_CATEGORY` | sim | `"mobile-game"` | `"mobile-game"` / `"app-cosmetic"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (fomo de drop):**
```
Skin nova caiu no Longevity Quest. 🏆

Iron Senior — só enquanto durar a temporada.

✅ Animação exclusiva de level-up
✅ Aura dourada permanente
✅ Título "Longevo" no perfil

Essa skin não volta. Pega antes de sexta.
```

**Primary Text — Variação B (identidade/pertencimento):**
```
Os veteranos do Longevity Quest acabaram de ganhar uma skin à altura.

Iron Senior é pra quem treina de verdade — dentro e fora do app.

Desbloqueia com 950 gems até domingo.
```

**Primary Text — Variação C (direta):**
```
Nova skin lendária disponível.

Iron Senior — 950 gems.
Drop de temporada, tempo limitado.
```

**Título do anúncio (headline):**
- A: `Nova Skin Lendária — Iron Senior`
- B: `Drop de Temporada só até Domingo`
- C: `Skin Iron Senior por 950 Gems`

## Variações A/B do Formato

1. **V1 — Split Evolution:** divida frame em dois: character base à esquerda (cinza dessaturado), skin nova à direita (vibrante). Comunica upgrade visual direto; usar para player que já tem character default.
2. **V2 — Trio Lineup:** três variantes de skin lado-a-lado (epic, legendary, mythic) com preço crescente. Bom para battle pass ou bundle — aumenta AOV.
3. **V3 — Close-up Detalhe:** foco em detalhe macro da skin (padrão de armadura, runas) com character menor ao fundo desfocado. Comunica craftsmanship — usar para skins premium acima de 1500 gems.

## Compliance (BR)

- **CDC + Art. 39 (loot box):** se skin vier em caixa aleatória, deve exibir chances de drop na landing page (Portaria SENACON/2022). O anúncio em si não precisa, mas evitar linguagem de aposta.
- **Meta Ads:** in-app purchase para menor de 18 requer targeting 18+; Meta reprova drops com linguagem "vicie-se" ou "gambling-like".
- **Classificação indicativa:** se o game tem rating 10+ ou maior, não anunciar para faixa abaixo (Portaria MJ).

## Export Specs

- Formato: PNG (detalhes de character preservados) ou JPG 92% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F187-{game-slug}-{skin-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma:
- Ícone do CTA (seta/play)
- Logo do game em rodapé
- Selo de classificação indicativa (L, 10, 12, etc.)
- Badge de loja (App Store / Google Play)
- Termos legais ("compras no aplicativo")
- URL / QR code para download

## Erros Comuns

1. **Character muito pequeno:** se ocupa menos que 55% da altura, perde o "uau" da skin — player não percebe o que está sendo vendido.
2. **Raridade sem cor própria:** usar a mesma cor para "epic" e "legendary" confunde hierarquia. Cada rarity_tag tem código de cor esperado pela comunidade gamer — respeite.
3. **CTA genérico ("Saiba mais"):** player gamer espera verbo de ação direto ("Claim", "Unlock", "Desbloquear"); CTA genérico derruba CTR.
