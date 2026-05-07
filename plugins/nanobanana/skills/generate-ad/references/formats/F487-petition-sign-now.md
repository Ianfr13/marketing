---
id: F487
template_version: 2.0
name: Petition / Sign Now
category: Nonprofit & Social Impact
subcategory: Advocacy / Petition
industry: multi
ad_type: static
angles: [mobilizacao, justica, voz-coletiva, acao-civica]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 2
text_heavy: true
generation_steps: 1
best_for: [advocacy, mobilization, signature-collection, policy-change]
avoid_for: [ecom-produto, b2b-enterprise, conversao-direta-venda]
event_tags: [advocacy-campaign, policy-push, mobilization]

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
    - { id: taboola_feed_thumbnail, reason: "Native — advocacy tem restrições editoriais em native" }
    - { id: taboola_feed_square,    reason: "Native — CTA ativista viola diretrizes editoriais" }
    - { id: taboola_midarticle,     reason: "Native — petição interrompe leitura indevidamente" }
    - { id: yt_masthead,            reason: "16:9 perde verticalidade de assinatura acumulada" }
    - { id: gdn_leaderboard,        reason: "728x90 — sem espaço para demanda + contador + CTA" }
    - { id: gdn_mobile_banner,      reason: "320x50 — estreito" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem" }
    - { id: yt_shorts_cover,        reason: "Petição exige leitura da demanda > 3s" }
    - { id: fb_right_column,        reason: "Categoria Social Issues pode ser restrita em desktop right column" }
---

# Petition / Sign Now

Anúncio estático que mobiliza assinaturas para uma petição/demanda — apresenta a demanda em frase curta ("Pela gratuidade da creatina no SUS para 55+"), contador de assinaturas (prova social), meta visual + CTA de assinatura. Formato de mobilização civil e advocacy.

## Psicologia

- **Prova social do movimento:** contador de assinaturas acumula comprovação de que "tem gente nisso" — o cérebro conforma-se ao grupo.
- **Baixa fricção de ação:** assinar é custo zero aparente — psicologicamente mais fácil que doar, ideal para primeiro engajamento cívico.

## Visual DNA

**Paleta (uso exato):**
- Fundo: cor forte com conotação cívica (vermelho-protesto #DC2626, azul-bandeira #1D4ED8, ou preto #0A0A0A com accent)
- Texto principal: branco #FFFFFF
- Contador de assinaturas: amarelo #FBBF24 ou branco em destaque
- CTA: amarelo #FBBF24 ou branco sobre fundo escuro

**Tipografia:**
- Demanda/headline: Montserrat Black condensada ou Anton Display caixa alta 40-52pt
- Contador: Monospace bold (JetBrains Mono Bold ou similar) para feeling de dado real
- Body: Inter Regular 18-22pt
- CTA: Inter SemiBold 20-24pt

**Iluminação:** formato flat-design preponderante. Se houver punho erguido, bandeira, símbolo cívico — ilustração flat com stroke 3px.

**Fundo:** cor sólida + 3% noise, ou textura de cartaz/papel envelhecido em 4% opacity para feeling de protesto analógico.

**Saturação:** fundo saturado, contador em alto contraste. Tom deliberadamente "editorial cívico", não publicitário.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. Top 10%: label "PETIÇÃO ABERTA" em caixa alta
2. Centro-alto: DEMANDA em tipografia grande, 2-3 linhas bold uppercase
3. Centro-médio: contador "124.532 JÁ ASSINARAM" em destaque com barra de progresso visual em direção à meta
4. Centro-baixo: micro-frase de urgência ("Meta: 200 mil até 30/05")
5. Base: CTA retangular "ASSINAR AGORA — 30 SEGUNDOS"
6. Footer: organização + parceiros do movimento

**9:16 (vertical — ig_stories, fb_stories, ig_reels_cover):**
- Safe zones: top 250px, bottom 250px
- 12-22%: Label "PETIÇÃO ABERTA"
- 22-50%: Demanda em tipografia grande centralizada
- 50-70%: Contador + barra de progresso
- 70-82%: Micro-frase de meta/prazo
- 82-92%: CTA full-width

**16:9:** NÃO SUPORTADO. Demanda precisa de verticalidade para ancorar. Usar F488 (Transparency Horizontal) para wide.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Petition / Sign Now advocacy ad in {ASPECT_RATIO} aspect ratio for {ORGANIZATION_NAME}.

COMPOSITION (vertical-centered layout):
- Background: solid saturated {CAUSE_COLOR} (protest red #DC2626, flag blue #1D4ED8, or deep black #0A0A0A) with subtle 4% opacity aged-paper texture overlay and 3% film grain for analog civic feel, no banding
- Top area (8-15%): narrow banner with uppercase label "PETIÇÃO ABERTA" in Inter SemiBold white with wide letter tracking, slight underline accent
- Center-upper (20-50%): large petition demand "{DEMAND_HEADLINE}" in Montserrat Black condensed or Anton Display typography, uppercase, solid flat white #FFFFFF, 2-3 lines, strong rhythmic typography
- Center-middle (52-68%): signature counter "{SIGNATURE_COUNT} JÁ ASSINARAM" in bold monospace numerals (yellow #FBBF24 or white), flanked by a thin horizontal progress bar showing {PROGRESS_PERCENT}% filled toward the goal, light-gray track with yellow fill
- Center-lower (70-80%): urgency/goal line "Meta: {GOAL_NUMBER} até {DEADLINE}" in Inter Regular 18-22pt white
- Bottom (82-92%): full-width rectangular CTA button in solid yellow #FBBF24 with bold dark text "{CTA_TEXT}" in Inter SemiBold, clean typography only, no icons inside button
- Tiny footer: "{ORGANIZATION_NAME}" + "em parceria com {PARTNERS}" in small white at 80% opacity

STYLE:
- Civic advocacy poster aesthetic, bold typographic poster feel
- All text elements use solid flat colors with correct spelling mandatory
- No photography unless explicitly requested — pure typographic mobilization
- Urgent but dignified — avoid cartoonish or ecom-promotional styling
- Scroll-stopping via bold demand typography + live-feeling counter
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Demand headline
2. Signature counter with progress bar
3. CTA
4. Goal and deadline line
5. Top label
6. Footer (can be cropped)

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories/Reels)

```
Replace COMPOSITION with vertical centered stack layout:
- Safe zones: avoid top 250px and bottom 250px
- 12-22%: "PETIÇÃO ABERTA" label centered uppercase
- 22-50%: Demand "{DEMAND_HEADLINE}" centered, very large Montserrat Black, 2-3 lines
- 52-68%: "{SIGNATURE_COUNT} JÁ ASSINARAM" centered + thin progress bar below
- 70-82%: "Meta: {GOAL_NUMBER} até {DEADLINE}" centered
- 82-92%: Full-width yellow CTA button "{CTA_TEXT}"

Everything else (style, palette, typography rules) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `ORGANIZATION_NAME` | sim | — | `"Instituto Douravita"` |
| `PARTNERS` | não | — | `"ABRASCO, ILC-Brasil"` |
| `DEMAND_HEADLINE` | sim | — | `"CREATINA GRATUITA\nNO SUS PARA 55+"` |
| `SIGNATURE_COUNT` | sim | — | `"124.532"` |
| `PROGRESS_PERCENT` | sim | — | `"62"` |
| `GOAL_NUMBER` | sim | — | `"200.000"` |
| `DEADLINE` | sim | — | `"30/05"` |
| `CAUSE_COLOR` | sim | `"#DC2626"` | `"#DC2626"` / `"#1D4ED8"` / `"#0A0A0A"` |
| `TONE` | sim | `"civic-urgent"` | `"civic-urgent"` / `"dignified"` / `"movement"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `CTA_TEXT` | sim | `"ASSINAR AGORA"` | `"ASSINAR EM 30 SEG"` / `"QUERO ASSINAR"` |
| `PRODUCT_CATEGORY` | sim | `"nonprofit-cause"` | `"nonprofit-cause"` |
| `PRODUCT_STYLE` | sim | `"advocacy"` | `"advocacy"` / `"poster"` / `"editorial"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (demanda direta):**
```
Pela primeira vez, uma petição pede que o SUS distribua creatina para idosos 55+ com sarcopenia.

124.532 já assinaram. Faltam 75 mil pra chegar na meta e protocolar no Ministério da Saúde.

Sua assinatura leva 30 segundos.
```

**Primary Text — Variação B (contexto + ação):**
```
1 em cada 3 idosos 55+ no Brasil tem sarcopenia. A literatura mostra que creatina + exercício reduz perda muscular.

O SUS não cobre.

A gente quer mudar isso. Assine a petição.
```

**Primary Text — Variação C (mobilização):**
```
124 mil brasileiros já assinaram pedindo creatina no SUS.

Faltam 75 mil.

Se você acredita que envelhecer com músculo é direito — entra na lista.
```

**Título do anúncio (headline):**
- A: `Creatina no SUS — assine agora`
- B: `124k já assinaram. Falta você.`
- C: `Pelo direito à longevidade`

## Variações A/B do Formato

1. **V1 — Símbolo cívico central:** substitui contador central por símbolo gigante (punho, pulmão, coração) com demanda embaixo. Mais emblemático, menos numérico.
2. **V2 — Lista de apoiadores:** adiciona abaixo do CTA um rodapé com 5-8 logos de organizações que endossam (outras ONGs, associações). Aumenta credibilidade.
3. **V3 — Fundo branco editorial:** fundo #FFFFFF, demanda em preto, contador em vermelho. Tom mais "jornalístico" que "protesto de rua".

## Compliance (BR)

- **Meta Ads Advocacy:** petições que tocam em política pública exigem categoria "Social Issues / Political Ads" com verificação de identidade do advertiser.
- **LGPD:** página de assinatura deve coletar só o mínimo (nome + e-mail + CPF opcional) e ter política de privacidade clara.
- **CDC + Ministério Público:** alegar que um produto "cura" ou "trata" sem evidência científica vira infração — petição deve pedir "acesso/cobertura", não "cura garantida".

## Export Specs

- Formato: PNG (tipografia-heavy) ou JPG 94% (<1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F487-{org-slug}-peticao-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Ícone/seta dentro do botão CTA
- QR code para página de assinatura
- Logo organização + logo dos parceiros em miniatura
- Termos de uso / política de privacidade em fonte pequena
- URL / short link
- Contador dinâmico ao vivo (render via JS, não imagem)
- Selo "verificado" da plataforma (Change.org, Avaaz, etc.)

## Erros Comuns

1. **Contador estagnado:** mesma imagem com "124.532" rodando 3 meses mostra movimento morto — atualizar ad semanalmente com nova cifra.
2. **Demanda ambígua:** "Por uma vida melhor" não mobiliza. Sempre demanda concreta + beneficiário específico.
3. **CTA genérico "Saiba mais":** assinatura é ato de 30 segundos, CTA deve refletir: "Assinar em 30 seg", "Quero assinar", "Apoiar".
