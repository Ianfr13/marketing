---
id: F331
template_version: 2.0
name: Community Involvement / Local Support
category: Local Services
subcategory: Purpose & Community
industry: multi
ad_type: static
angles: [proposito, comunidade, valores, pertencimento-local]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: true
generation_steps: 1
best_for: [brand-awareness, afinidade-de-marca, retention, storytelling]
avoid_for: [urgencia-conversao-direta, commodity-puro-preco]
event_tags: [dia-do-bem, setembro-amarelo, outubro-rosa, doacao, causa-social]

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: horizontal }
  "4:5":  { pixels: "1080x1350", layout: horizontal, recommended: true }
  "9:16": { pixels: "1080x1920", layout: vertical }
  "16:9": { pixels: "1200x628",  layout: wide, supported: true }

placements:
  supported:
    - { id: ig_feed,             name: "Instagram Feed",         aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,          name: "Instagram Stories",      aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,          name: "Instagram Explore",      aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_feed,             name: "Facebook Feed",          aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,          name: "Facebook Stories",       aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_marketplace,      name: "Facebook Marketplace",   aspect: "1:1",  pixels: "1080x1080" }
    - { id: meta_audience_network, name: "Meta Audience Network", aspect: "1:1", pixels: "1080x1080" }
    - { id: taboola_feed_thumbnail, name: "Taboola Feed Thumb",  aspect: "16:9", pixels: "1200x628" }
    - { id: taboola_feed_square, name: "Taboola Feed Square",    aspect: "1:1",  pixels: "1080x1080" }
    - { id: taboola_midarticle,  name: "Taboola Mid-Article",    aspect: "16:9", pixels: "1200x628" }
    - { id: yt_masthead,         name: "YouTube Masthead",       aspect: "16:9", pixels: "1200x628" }
  unsupported:
    - { id: gdn_leaderboard,     reason: "728x90 — foto humana + texto não reduz" }
    - { id: gdn_mobile_banner,   reason: "320x50 — sem espaço para conteúdo de propósito" }
    - { id: gdn_large_mobile,    reason: "320x100 — mesma limitação" }
    - { id: fb_right_column,     reason: "Low-res — rosto das pessoas da comunidade pixelado" }
---

# Community Involvement / Local Support

Anúncio estático documental que mostra a marca em ação com uma comunidade local — evento, doação, apoio a causa, voluntariado, parceria com ONG. O formato transmite propósito genuíno (não performativo) e constrói afinidade de marca em TOFU/MOFU. Ideal para storytelling de marca e campanhas de causa.

## Psicologia

- **Identificação por valores:** o prospect que compartilha valores com a marca compra por pertencimento, não por preço — isso gera retention muito mais alto que desconto.
- **Prova moral + social:** "essa marca faz algo que importa" ativa simultaneamente reciprocidade simbólica ("quero apoiar") e sinalização de grupo ("eu sou do time que cuida").

## Visual DNA

**Paleta (uso exato):**
- Fundo: foto documental colorida com grain natural, paleta equilibrada por color grade warm
- Texto principal: branco (#FFFFFF) sobre imagem escurecida ou navy (#1A1A2E) sobre faixa clara
- Acento de causa: cor emblemática (rosa outubro rosa #EC4899, amarelo setembro amarelo #FBBF24, verde ambiental #16A34A)
- CTA: sóbrio — preto sólido ou cor da causa
- Frase da marca em caixa (opcional): branco transparente 85% sobre foto

**Tipografia:**
- Headline: Montserrat Bold — não caixa alta, minúscula para tom mais humano
- Citação ou data: Playfair Display Italic
- Body: Inter Regular
- CTA: Montserrat SemiBold

**Iluminação:** foto real/documental — luz natural, sem chroma key, sem claim fabricado. Pessoas reais (funcionários, voluntários, beneficiários) com expressão natural. Gradiente sutil nas bordas (vignette) para foco na cena.

**Shadow:** quase nenhum — formato é editorial documental, não catálogo comercial.

**Fundo:** foto authentic-real — pode ter grain de filme 5% para reforçar "captado no momento", não stock/AI.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal):**
1. Foto hero documental (80% da frame) com cena real — time da marca entregando cestas, plantando árvore, apoiando evento local
2. Overlay semitransparente bottom (gradiente preto 0→60% de baixo para cima) para leitura do texto
3. Bottom area: headline em 2 linhas com verbo de ação ("Apoiamos 1200 famílias em 2024")
4. Linha fina com propósito ou parceiro ("Em parceria com Casa de Apoio XYZ")
5. CTA discreto bottom-right ("CONHEÇA A CAUSA") + logo ONG se aplicável

**9:16 (vertical):**
- Safe zones: evitar top 250px e bottom 250px
- Foto vertical full-bleed
- Top (15-25%): Tag da causa ou data ("OUTUBRO ROSA 2025")
- 25-70%: Cena documental
- 70-85%: Headline + linha de parceria
- 85-92%: CTA
- 92-100%: Microcopy de como participar

**16:9 (wide — Taboola/YT):**
- Foto documental em wide com texto à esquerda sobre painel semi-transparente
- Formato SUPORTADO porque storytelling acomoda bem em panorâmica
- Pixels: 1200x628 para Taboola thumb (texto à esquerda, cena à direita)

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Community Involvement documentary ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal documentary layout):
- Full-frame background: photorealistic documentary photograph of {COMMUNITY_SCENE_DESCRIPTION}, natural daylight, candid authentic moment, real people with natural expressions, not staged or stock, warm color grade, subtle film grain 5%
- Visual anchor: a specific action moment — hands exchanging something, eye contact between volunteer and beneficiary, group photo with genuine smiles
- Bottom gradient overlay: black from 0% opacity at top to 60% opacity at bottom edge, covering lower 40% of frame for text legibility
- Over the gradient, left-aligned text block:
  - Top line: small caps tag "{CAUSE_TAG}" in {CAUSE_ACCENT_HEX} Montserrat SemiBold
  - Headline "{HEADLINE}" in white Montserrat Bold mixed case, 2 lines max
  - Thin subline "{PARTNERSHIP_LINE}" in Playfair Display Italic white 70% opacity
- Bottom-right: subtle rectangular CTA button in {CTA_COLOR} with white bold text "{CTA_TEXT}"
- Top-right corner: small {CAUSE_ACCENT_HEX} ribbon icon if appropriate to the cause

STYLE:
- Editorial documentary aesthetic, quiet and warm, not promotional-loud
- Real-people authenticity paramount — avoid AI-perfect faces, stock-poses, or forced smiles
- Correct spelling mandatory
- Text placement never covers subject faces
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Main subject(s) in the scene
2. Headline
3. Cause tag
4. CTA
5. Partnership line
6. Ribbon icon

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Full-bleed vertical documentary photo
- Top (15-25%): Cause tag centered on subtle backdrop
- Middle (25-70%): Scene with subject framed in Rule of Thirds
- Middle-lower (70-85%): Headline + partnership line on gradient overlay
- Lower (85-92%): CTA button
- Bottom (92-100%): Microcopy on how to participate

Everything else (documentary style, grain, typography) identical to base.
```

### Override 16:9 (Wide — Taboola/YT)

```
Replace COMPOSITION with horizontal split:
- Right 60%: documentary scene photo
- Left 40%: semi-transparent panel over photo with cause tag, headline, partnership line, CTA stacked

All styling (documentary aesthetic, grain, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Douravita"` |
| `COMMUNITY_SCENE_DESCRIPTION` | sim | — | `"volunteers handing small supplement packs to a group of elderly women at a community center in Brazil, warm morning light, genuine smiles, no staged poses"` |
| `CAUSE_TAG` | sim | — | `"APOIO LOCAL 2025"` / `"OUTUBRO ROSA"` / `"SETEMBRO AMARELO"` |
| `CAUSE_ACCENT_HEX` | sim | — | `"#FBBF24"` / `"#EC4899"` / `"#16A34A"` |
| `HEADLINE` | sim | — | `"Apoiamos 1.200 famílias 55+ em 2024"` |
| `PARTNERSHIP_LINE` | não | — | `"Em parceria com Instituto Envelhecer Bem"` |
| `CTA_COLOR` | sim | `"#000000"` | `"#EC4899"` |
| `CTA_TEXT` | não | `"CONHECER A CAUSA"` | `"PARTICIPAR"` |
| `PRODUCT_CATEGORY` | sim | — | `"brand-purpose"` |
| `PRODUCT_STYLE` | sim | `"documentary-warm"` | `"documentary-warm"` / `"quiet-editorial"` |
| `TONE` | sim | `"humble-purposeful"` | `"humble-purposeful"` / `"warm-reportage"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` / `"16:9"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (relato):**
```
Em 2024, 1.200 pessoas 55+ de São Paulo receberam avaliação nutricional e 3 meses de suplementação Douravita sem custo.

Não é PR — é o que a gente acredita. Longevidade não devia ser privilégio.

A cada pote comprado por você, uma dose é entregue por nós pro Instituto Envelhecer Bem.
```

**Primary Text — Variação B (convite):**
```
Longevidade tem que chegar em mais gente.

Por isso, a cada compra Douravita, parte do que entra vira apoio direto ao Instituto Envelhecer Bem — que atende pessoas 55+ em vulnerabilidade em SP.

1.200 atendidos em 2024. A meta em 2025 é dobrar.

Clica pra entender como funciona.
```

**Primary Text — Variação C (direta):**
```
A cada Douravita comprada, 1 dose vai pra quem precisa e não pode comprar.
1.200 pessoas atendidas em 2024.

Saiba mais sobre o projeto.
```

**Título do anúncio (headline):**
- A: `Apoio local 55+ Douravita`
- B: `1.200 pessoas atendidas em 2024`
- C: `O que fazemos além de vender`

## Variações A/B do Formato

1. **V1 — Number Dominant:** número gigante ("1.200") como hero tipográfico + foto reduzida no canto. Bom quando o dado é o impacto principal.
2. **V2 — Portrait Focus:** close-up de uma beneficiária específica com quote dela sobre o impacto. Humaniza o número.
3. **V3 — Behind-the-Scenes:** foto dos funcionários empacotando as doações, com mood "trabalho real, não vitrine". Autenticidade máxima, menos polish.

## Compliance (BR)

- **CDC Art. 37:** quando anúncio vincula causa social, a vinculação tem que ser real e auditável. Afirmações tipo "a cada compra, X é doado" exigem relatório de cumprimento publicado.
- **Lei Federal 9.790/99 (OSCIPs):** se há parceria com ONG/associação, citar nome correto + CNPJ no rodapé ou landing.
- **Meta Ads:** conteúdo de causa não pode explorar pessoas vulneráveis para vender produto — balanceio entre marketing e respeito à causa é verificado no review.
- **LGPD:** pessoas fotografadas precisam assinar termo de uso de imagem específico para a campanha.

## Export Specs

- Formato: JPG 88% (foto documental comprime bem)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F331-{causa-slug}-{ano}-{aspect}.jpg`

## Pós-Processamento (fora do Nano Banana Pro)

- Logo Douravita
- Logo da ONG parceira (direito de uso verificado)
- Ícone da causa (fita rosa, amarela, verde)
- QR code para página do projeto
- Disclaimer legal de parceria
- URL completa da landing de impacto

## Erros Comuns

1. **Performance ativismo:** foto montada com poses heroicas vira greenwashing visível — o prospect sente. Preferir fotos reais de operação, ainda que menos polidas.
2. **Dado não auditável:** "apoiamos milhares" sem número verificável vira greenwashing. Usar número exato + link para relatório.
3. **CTA conversional na cena de causa:** "COMPRE AGORA" sobre foto de ação social destoa — o formato pede CTA de "conheça", "participe", "entenda". Conversão vem em outro momento do funil.
