---
id: F182
template_version: 2.0
name: Feature Highlight Card
category: Mobile Apps & Games
subcategory: Feature Announcement
industry: tech
ad_type: static
angles: [novidade, feature-release, valor-tangivel, diferencial]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm, hot]
complexity: 2
text_heavy: false
generation_steps: 1
best_for: [feature-announcement, product-update, activation-reignite, retargeting]
avoid_for: [brand-awareness-first-touch, premium-luxo, fechamento-urgente]
event_tags: [feature-release, product-update, beta-rollout]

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
    - { id: taboola_feed_thumbnail, reason: "Native — screenshot de feature parece promo" }
    - { id: taboola_feed_square,    reason: "Native — CTA é reprovado" }
    - { id: taboola_midarticle,     reason: "Native — UI screenshot é ad-like demais" }
    - { id: yt_masthead,            reason: "Formato 16:9 — UI vertical de app não adapta" }
    - { id: gdn_leaderboard,        reason: "728x90 — screenshot + CTA ilegível" }
    - { id: gdn_mobile_banner,      reason: "320x50 — sem espaço" }
    - { id: gdn_large_mobile,       reason: "320x100 — espaço insuficiente" }
    - { id: fb_right_column,        reason: "Low-res — UI perde detalhe" }
---

# Feature Highlight Card

Anúncio estático que destaca UMA feature específica do app/produto — screenshot/mockup da UI mostrando a feature em ação + label curta + benefício. Usar para anunciar feature nova, reengajar base dormente, ou educar audiência sobre diferencial.

## Psicologia

- **Clareza específica converte:** uma feature visível reduz abstração de "o que esse app faz?" para "ah, faz isso".
- **Novidade ativa curiosidade:** badge "NOVO" sinaliza inovação e incentiva clique exploratório em usuários ativos.

## Visual DNA

**Paleta (uso exato):**
- Fundo: brand color saturada (#6366F1 roxo, #0EA5E9 azul, #10B981 verde) ou gradient duotone
- UI mockup: neutro (branco/cinza claro) para destacar do fundo
- Badge "NOVO": accent color contrastante (#FBBF24 ou #EC4899)
- Headline: branco (#FFFFFF) em fundo escuro / preto em claro
- CTA: branco outline ou preto sólido

**Tipografia:**
- Headline: Inter Bold 44-56pt
- Feature label: Inter Semibold 22pt
- Benefit micro: Inter Regular 18pt
- UI text (dentro do screenshot): SF Pro Text / Inter Regular 14-16pt
- Badge "NOVO": Inter Black 14pt caixa alta

**Iluminação do mockup:** isometric 3/4 view ou front flat. Se front flat, soft floating shadow a 90°, blur 32px, opacity 15%. Se isométrico, luz soft top-front a 30°, drop shadow 45°.

**Fundo:** gradient duotone (ex: #6366F1 → #EC4899) com 3% grain. Pode adicionar formas orgânicas sutis (blobs) atrás do mockup, com 30% opacity.

**Tratamento da feature destacada:** usar spotlight visual — círculo de highlight atrás do elemento-chave da UI, com glow soft. Ou uma seta fina animada-em-spirit (pontilhada) apontando.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore):**
1. Topo (0-12%): Badge "NOVO" pill pequeno + nome da feature
2. Centro (12-65%): Screenshot/mockup da feature dominante, com spotlight circle atrás
3. 65-78%: Headline em 2 linhas ("Agora você agenda entrega em 3 toques")
4. 78-85%: Benefit micro ("sem precisar lembrar todo mês")
5. 85-95%: CTA outline
6. 95-100%: Brand + data de lançamento

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover) — RECOMMENDED:**
- Safe zones: evitar top 250px e bottom 250px
- 15-22%: Badge "NOVO" + feature name
- 22-65%: Screenshot dominante, ocupando +50% da altura
- 65-80%: Headline em 2-3 linhas
- 80-88%: Benefit micro
- 88-95%: CTA pill
- 95-100%: Brand

**16:9:** NÃO SUPORTADO. UI vertical de app mobile esmaga em wide. Usar formato horizontal dedicado para placements 16:9.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Feature Highlight Card ad in {ASPECT_RATIO} aspect ratio for {APP_NAME}, showcasing the "{FEATURE_NAME}" feature.

COMPOSITION (feature-spotlight layout):
- Background: smooth duotone gradient from {BG_COLOR_1} to {BG_COLOR_2} at 135 degrees, 3% film grain, subtle organic blob shapes in background at 20% opacity
- Top (5-12%): small "NOVO" pill badge in {ACCENT_COLOR} with white bold uppercase text, plus feature name "{FEATURE_NAME}" in Inter Semibold 22pt next to it, white
- Center (14-62%): isometric 3D mockup of mobile app screen showing "{FEATURE_UI_DESC}", white/light UI, clean interface with the feature element visually emphasized. Behind the mockup, soft circular spotlight glow in {ACCENT_COLOR} at 30% opacity, 400px diameter. Mockup has drop shadow at 90 degrees, 15% opacity, 32px blur
- 64-76%: headline "{HEADLINE}" in Inter Bold 48pt, color white, centered, max 8 words, tight tracking
- 77-84%: benefit micro-copy "{BENEFIT_LINE}" in Inter Regular 18pt, white 80% opacity, centered
- 86-94%: outline CTA button "{CTA_TEXT}" with 2px white border, transparent fill, white bold text
- 95-100%: brand wordmark "{BRAND_NAME}" discreet bottom-center, small availability "{RELEASE_DATE}"

STYLE:
- Clean product-update aesthetic, think Instagram feature announcements
- Feature mockup is the hero, spotlight draws attention to the specific element
- Vibrant duotone background, clean flat UI inside mockup
- All text with correct spelling mandatory
- Mobile-first legibility
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Feature mockup with spotlight
2. Headline
3. NOVO badge + feature name
4. CTA button
5. Benefit micro-copy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack:
- Safe zones: avoid top 250px and bottom 250px
- 15-22%: NOVO badge + feature name
- 22-65%: Feature mockup centered and enlarged, same spotlight spec
- 65-80%: Headline in 2-3 lines
- 80-88%: Benefit micro-copy
- 88-95%: CTA pill full-width
- 95-100%: Brand wordmark + release date

Keep duotone gradient, glow, typography identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `APP_NAME` | sim | — | `"Douravita"` |
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `PRODUCT_CATEGORY` | sim | — | `"app"` (app / health-app / saas) |
| `PRODUCT_STYLE` | sim | `"modern"` | `"modern"` / `"minimalist"` / `"playful"` |
| `FEATURE_NAME` | sim | — | `"Agendamento Inteligente"` |
| `FEATURE_UI_DESC` | sim | — | `"mobile screen with delivery frequency picker showing 30/60/90 day options, one option selected with green checkmark"` |
| `HEADLINE` | sim | — | `"Agende sua creatina em 3 toques"` |
| `BENEFIT_LINE` | sim | — | `"sem precisar lembrar todo mês"` |
| `CTA_TEXT` | sim | `"ATIVAR NO APP"` | `"TESTAR AGORA"` |
| `RELEASE_DATE` | não | `"disponível hoje"` | `"disponível em abril"` |
| `BG_COLOR_1` | não | `"#6366F1"` | brand color |
| `BG_COLOR_2` | não | `"#EC4899"` | brand secondary |
| `ACCENT_COLOR` | não | `"#FBBF24"` | `"#10B981"` |
| `TONE` | sim | `"exciting"` | `"exciting"` / `"confident"` / `"informative"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (feature foco):**
```
Feature nova no app Douravita: Agendamento Inteligente.

Você define de quantos em quantos dias quer receber a creatina, e o app lembra de te avisar 3 dias antes. Se quiser adiar, é 1 toque.

Ativa no app, aba "Minha Assinatura".
```

**Primary Text — Variação B (problema→solução):**
```
A creatina acaba, você esquece, fica 5 dias sem. A gente odeia isso tanto quanto você.

Por isso lançamos o Agendamento Inteligente: escolhe a frequência uma vez, o app cuida do resto.

Já tá disponível pra quem tem o app.
```

**Primary Text — Variação C (direta):**
```
3 toques. É só isso que você precisa fazer pra nunca mais ficar sem creatina.

Agendamento Inteligente no app Douravita — rolou hoje.

Abre o app.
```

**Título do anúncio (headline):**
- A: `Novo: Agendamento Inteligente`
- B: `3 toques. Zero esquecimento.`
- C: `Feature nova no app`

## Variações A/B do Formato

1. **V1 — Dark Mode:** fundo preto #0A0A0A com mockup em modo escuro e accent neon. Estética "tech premium". Use quando audiência for devs/early adopters.
2. **V2 — Vídeo-Still:** mockup com leve blur motion (loop frozen) sugerindo interação. Mais dinâmico, maior attention mas pior CPA.
3. **V3 — Before/After UI:** dividir screen em 2 (UI antes sem feature / UI agora com feature). Educa feature que substitui fluxo antigo.

## Compliance (BR)

- **CDC Art. 37:** feature anunciada precisa estar disponível na data comunicada. Se é beta fechado, especificar ("disponível para clientes Clube").
- **Meta Ads:** formato limpo e positivo tende a aprovar. Cuidado com "NOVO" se a feature já estiver lá há +90 dias (falso-gatilho).
- **Saúde (Douravita):** feature de agendamento/logística é livre. Se a feature for "recomendação de dose", exige disclaimer médico.

## Export Specs

- Formato: PNG (UI com texto pequeno crisp) preferível; JPG 90% aceitável (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F182-{app-slug}-{feature-slug}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Screenshot real do app (substituir mockup gerado quando a UI é importante pra fidelidade)
- Logo da marca em alta-fidelidade
- QR code pra deep-link da feature
- Termos legais ("*disponível via update 3.2+")
- URL / short link
- Selos LGPD

## Erros Comuns

1. **Mockup UI genérica:** se a interface do screenshot parece qualquer app, não transfere valor pro app real. Fidelidade visual é crítica.
2. **Features múltiplas no mesmo ad:** 2+ features diluem foco. Uma por criativo — testar variações se tiver várias.
3. **Badge "NOVO" permanente:** deixar "NOVO" por 6 meses queima credibilidade. Remover após 60-90 dias.
