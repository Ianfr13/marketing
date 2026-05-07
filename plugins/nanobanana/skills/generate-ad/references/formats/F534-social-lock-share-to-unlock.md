---
id: F534
template_version: 2.0
name: Social Lock / Share to Unlock
category: Viral & Engagement
subcategory: Referral / Gated Content
industry: multi
ad_type: static
angles: [viral, fomo, social-proof, curiosity, reciprocity]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [viral-loop, referral, lead-gen, discount-unlock, community-building]
avoid_for: [premium-luxo, b2b-enterprise, bofu-direct-sale]
event_tags: [launch, seasonal]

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
    - { id: yt_shorts_cover,     name: "YouTube Shorts Cover",   aspect: "9:16", pixels: "1080x1920" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Native — CTA de compartilhamento é transacional demais" }
    - { id: taboola_feed_square,    reason: "Native — cadeado e 'unlock' viola editorial native" }
    - { id: taboola_midarticle,     reason: "Native — estética viral quebra o contexto editorial" }
    - { id: yt_masthead,            reason: "16:9 quebra a hierarquia do cadeado central" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para cadeado + recompensa + CTA" }
    - { id: gdn_mobile_banner,      reason: "320x50 — impossível comunicar o unlock" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: fb_right_column,        reason: "Low-res desktop — micro-copy da recompensa ilegível" }
---

# Social Lock / Share to Unlock

Anúncio estático que mostra uma recompensa (desconto, conteúdo, acesso) parcialmente obscurecida por um cadeado visual — a chave é compartilhar. Usar para viralização orgânica, referral controlado e campanhas de lançamento onde cada impressão paga precisa gerar 1-2 impressões grátis.

## Psicologia

- **Reciprocidade + Curiosidade bloqueada:** o conteúdo parcialmente revelado ativa Efeito Zeigarnik; o preço da "chave" (um share) é trivial comparado à recompensa prometida.
- **Prova social em loop:** cada share é endosso público — novos leads chegam com viés positivo ("meu amigo compartilhou, deve valer").

## Visual DNA

**Paleta (uso exato):**
- Fundo: gradiente roxo-magenta vibrante (#7C3AED → #EC4899) ou azul-teal (#0EA5E9 → #14B8A6)
- Cadeado: branco puro (#FFFFFF) ou dourado (#FBBF24) com brilho metálico suave
- Texto principal: branco (#FFFFFF)
- Recompensa parcialmente revelada: amarelo impacto (#FDE047) ou verde-neon (#22D3EE)
- CTA botão: branco sólido com texto roxo/azul primário, ou preto (#000000) com texto branco
- Acento: "LOCKED" em vermelho-alerta (#EF4444)

**Tipografia:**
- Recompensa (parte visível): sans-serif ultra-bold condensada (Anton, Impact, Montserrat Black) — maior elemento
- Headline: Montserrat Bold caixa alta
- CTA: Inter Bold ou Montserrat Bold
- Micro-copy "Compartilhe para desbloquear": Inter Medium 18pt

**Iluminação do cadeado:** ícone 3D-ish com key light a 45° topo-esquerda, luz **hard** criando specular nítido no metal. Drop shadow do cadeado sob o plano: ângulo 45°, blur 30px, 40% opacidade preto. Glow ring difuso atrás do cadeado (roxo ou dourado, 30% opacidade, blur 60px).

**Fundo:** gradiente saturado + 6% noise/grain para evitar banding. Padrão opcional de confete ou linhas diagonais com 8% opacidade para sensação de "evento".

**Saturação:** fundo alta saturação; cadeado quase desaturado (contraste metal vs. cor); recompensa revelada vibrante para puxar olho.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Headline top-left: "DESBLOQUEIE" em caixa alta branca (max 5 palavras)
2. Cadeado dourado/branco gigante centralizado, rotacionado -10° para dinamismo (45% da altura)
3. Atrás/ao redor do cadeado: recompensa parcialmente visível (ex: "50% OFF" com letras cortadas pelo cadeado, ou texto desfocado com blur)
4. Selo "LOCKED" top-right em vermelho, rotação -8°
5. Micro-copy abaixo do cadeado: "Compartilhe com 1 amigo para revelar"
6. CTA na base: botão com ícone de share (genérico, não plataforma específica) + texto "COMPARTILHAR AGORA"
7. Indicador visual de partículas/confete saindo do cadeado (sugestão de "quebra")

**9:16 (vertical — ig_stories, fb_stories, yt_shorts_cover, ig_reels_cover):**
- Safe zones: evitar top 250px (profile bar) e bottom 250px (nav/swipe)
- Top 10-20%: Headline 1-2 linhas centralizado
- 20-65%: Cadeado dominante centro absoluto, maior que em 4:5 (ocupa 50% da altura), glow atrás
- 65-80%: Recompensa parcialmente revelada (texto cortado/blur) abaixo ou atrás do cadeado
- 80-90%: Micro-copy de instrução + CTA full-width
- "LOCKED" badge na diagonal sobre o cadeado

**16:9:** NÃO SUPORTADO. Formato horizontal wide destrói a centralidade do cadeado como hero. Para 16:9 usar formato F541 (Referral Banner Horizontal) ou adaptar em carousel.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a high-energy Social Lock share-to-unlock ad in {ASPECT_RATIO} aspect ratio for {BRAND_OR_OFFER}.

COMPOSITION (horizontal layout):
- Background: saturated gradient from deep purple #7C3AED to hot pink #EC4899, with 6% film grain texture overlay, no banding, faint diagonal confetti pattern at 8 percent opacity
- Center: large 3D-style padlock icon in polished gold #FBBF24 with subtle white specular highlights, rotated -10 degrees on Z-axis, occupying 45 percent of image height, soft drop shadow at 45 degrees 30px blur 40 percent opacity
- Behind the padlock: diffuse golden glow ring at 30 percent opacity 60px blur
- Surrounding the padlock, partially obscured by it: the reward text "{REWARD_TEXT}" in ultra-bold condensed sans-serif (Impact / Anton style) in bright yellow #FDE047, portions hidden behind the padlock body as if locked, solid flat color typography
- Top-left area (30% width): headline "{HEADLINE}" in white bold uppercase, Montserrat Bold style, max 2 lines, solid flat white
- Top-right corner: small rectangular badge with "LOCKED" in bold white on red #EF4444 background, rotated -8 degrees
- Below the padlock: micro-copy "{UNLOCK_INSTRUCTION}" in white Inter Medium 18pt, centered
- Bottom-center: CTA rectangular button in solid white fill with purple #7C3AED bold text "{CTA_TEXT}", rounded corners 12px, with a generic share-arrow icon to the left of the text — do not use any specific social platform logo
- Scattered confetti particles bursting from the padlock keyhole, in gold and white, small sizes, implying the lock is about to break
- Optional: thin key silhouette floating near the padlock in soft gold

STYLE:
- High-energy viral social media aesthetic, celebratory and rewarding
- Padlock is the single hero element, everything else supports it
- All text elements use solid flat colors with correct spelling mandatory
- Only the padlock has dimensional lighting — all UI text is flat
- Custom illustration feel, no stock-photo aesthetic
- Scroll-stopping: readable at Instagram thumbnail size
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Padlock hero
2. Reward text behind/around padlock
3. Headline
4. LOCKED badge
5. CTA button
6. Confetti particles (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels/Shorts)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top area (10-20%): Headline "{HEADLINE}" centered, white bold uppercase, max 2 lines
- Middle (20-65%): Padlock hero centered and enlarged, reward text "{REWARD_TEXT}" partially visible behind it in bright yellow, golden glow ring
- LOCKED badge rotated diagonally across the padlock
- Mid-lower (65-80%): Unlock instruction micro-copy "{UNLOCK_INSTRUCTION}" centered
- Lower (80-90%): CTA button full-width, white with purple bold text, share arrow icon

Everything else (style, palette, lighting, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_OR_OFFER` | sim | — | `"Cupom exclusivo Douravita"` |
| `HEADLINE` | sim | — | `"DESBLOQUEIE\n50% OFF"` |
| `REWARD_TEXT` | sim | — | `"50% OFF CREATINA"` |
| `UNLOCK_INSTRUCTION` | sim | `"Compartilhe para revelar"` | `"Marque 2 amigos para desbloquear"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` (health/saas/finance/fashion) |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"premium"` / `"tech"` |
| `TONE` | sim | `"hype"` | `"hype"` / `"urgent"` / `"friendly"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"COMPARTILHAR AGORA"` | `"REVELAR OFERTA"` / `"DESBLOQUEAR"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |
| `BRAND_COLOR_OVERRIDE` | não | — | `"#0EA5E9"` (troca roxo por azul teal) |
| `LOCK_STYLE` | não | `"gold"` | `"gold"` / `"silver"` / `"white"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (curiosidade + hype):**
```
Tem um cupom de 50% na creatina Douravita esperando você. 🔒

A única regra: precisa ser compartilhado pra aparecer.

Manda pra 1 amigo que treina — os dois ganham o desconto.
```

**Primary Text — Variação B (reciprocidade):**
```
Regra simples: você compartilha, a gente libera.

50% OFF na creatina premium (aqueles 300g que rendem 90 dias).

Share com 1 pessoa que você sabe que vai gostar — o cupom destrava pra vocês dois.
```

**Primary Text — Variação C (direta / playful):**
```
Cupom trancado. 🔒

Chave = 1 share.

50% OFF na creatina Douravita espera do outro lado.
```

**Título do anúncio (headline):**
- A: `Cupom trancado: 50% OFF`
- B: `Share = 50% de desconto`
- C: `Desbloqueie seu cupom`

## Variações A/B do Formato

1. **V1 — Chave Flutuante:** em vez de cadeado fechado, chave dourada flutuando se aproximando da fechadura, com partículas. Percebido como "prestes a acontecer" — aumenta CTR em audiência quente.
2. **V2 — Cofre Vault:** substituir cadeado por cofre 3D entreaberto com luz vazando de dentro. Funciona melhor para ofertas premium e lançamentos de produto, menos para cupom.
3. **V3 — Correntes Quebrando:** cadeado com correntes estourando em partículas douradas, sensação de "já desbloqueou". Usar em criativos de pós-share / thank-you, ou para CTRs de audiência hot.

## Compliance (BR)

- **CDC + Meta Ads:** a oferta prometida DEVE ser entregue após o share — se o "unlock" for falso (share sem recompensa real), viola Art. 37 CDC (propaganda enganosa) e Meta suspende a conta.
- **Política Meta de incentivos:** não prometer aumentar chance de ganhar por múltiplos shares em sorteios (viola Promotion Guidelines). Cupom direto por share é ok; sorteio por share não é.
- **Produto saúde (Douravita):** evitar visuais que sugiram "ganho milagroso" atrás do cadeado — manter linguagem de oferta/desconto, nunca de resultado clínico.

## Export Specs

- Formato: PNG (preferido, preserva glow e metal do cadeado) ou JPG 92% (arquivos <1MB)
- Color space: sRGB
- Peso máx: 1 MB para carregamento rápido no feed
- DPI: 72 (web)
- Nome do arquivo: `F534-{offer-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo de imagem não deve tentar gerar estes elementos — adicione em overlay via Figma/Canva:
- Ícones de plataforma (WhatsApp, Instagram, Messenger) — usar assets oficiais
- Seta/ícone direcional do CTA (modelo gera torto)
- Logo da marca em miniatura
- QR code / short link
- Termos da promoção em fonte pequena
- Selos regulatórios (ANVISA, CDC)

## Erros Comuns

1. **Recompensa 100% escondida:** se nada da oferta é visível, curiosidade não ativa — precisa mostrar 40-60% do texto/valor por trás do cadeado.
2. **CTA ambíguo ("Clique"):** o formato promete ação social específica, CTA deve dizer "Compartilhar" ou "Marcar Amigo", não genérico.
3. **Cadeado pequeno demais:** se o cadeado ocupa <35% da altura, o símbolo-hero se perde e o formato vira "só mais um desconto". Cadeado deve ser o maior elemento.
