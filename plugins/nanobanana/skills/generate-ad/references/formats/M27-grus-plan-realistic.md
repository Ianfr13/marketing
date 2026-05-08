---
id: M27
template_version: 2.0
name: Gru's Plan (Realistic)
category: E-Commerce & DTC
subcategory: Meme — Photo Template
industry: multi
ad_type: meme-static
angles: [plan-reality, setup-reveal, humor-fail, pain-point]
funnel_stages: [tofu, mofu]
audience_temp: [cold, warm]
complexity: 3
text_heavy: false
generation_steps: 2
best_for: [brand-awareness, pain-point, meme-social, pattern-interrupt, empathy]
avoid_for: [premium-luxo, b2b-enterprise, compliance-rigida]
event_tags: []

aspect_ratios:
  "1:1":  { pixels: "1080x1080", layout: grid-4panel, recommended: true }
  "4:5":  { pixels: "1080x1350", layout: grid-4panel }
  "9:16": { pixels: "1080x1920", layout: vertical-stack-4panel }
  "16:9": { pixels: "1200x628",  layout: wide, supported: false }

placements:
  supported:
    - { id: ig_feed,        name: "Instagram Feed",     aspect: "4:5",  pixels: "1080x1350", recommended: true }
    - { id: ig_stories,     name: "Instagram Stories",  aspect: "9:16", pixels: "1080x1920" }
    - { id: fb_feed,        name: "Facebook Feed",      aspect: "4:5",  pixels: "1080x1350" }
    - { id: fb_stories,     name: "Facebook Stories",   aspect: "9:16", pixels: "1080x1920" }
    - { id: ig_explore,     name: "Instagram Explore",  aspect: "1:1",  pixels: "1080x1080" }
    - { id: fb_marketplace, name: "Facebook Marketplace", aspect: "1:1", pixels: "1080x1080" }
  unsupported:
    - { id: taboola_feed_thumbnail, reason: "Meme — violam diretrizes editoriais native" }
    - { id: taboola_feed_square,    reason: "Native — referência pop inadequada" }
    - { id: taboola_midarticle,     reason: "Native — 4-panel quebra fluxo editorial" }
    - { id: fb_right_column,        reason: "Low-res não lê 4 painéis" }
    - { id: gdn_leaderboard,        reason: "728x90 — 4-panel não cabe em banner" }
    - { id: gdn_mobile_banner,      reason: "320x50 — idem mobile" }
    - { id: gdn_large_mobile,       reason: "320x100 — idem mobile banner" }
    - { id: yt_masthead,            reason: "16:9 — grid quadrado 2x2 não adapta bem" }
funnel_stage_primary: tofu
---

# Gru's Plan (Realistic)

Meme foto-realista (ou renderização do template original, do filme Meu Malvado Favorito) com 4 painéis sequenciais: Gru apresentando um plano passo a passo, sendo que o passo 3 revela um problema absurdo, e o passo 4 ele volta a insistir no mesmo plano mesmo assim. Use para comunicar pain-point sobre hábitos/planos que as pessoas sabem que não vão dar certo — mas insistem.

## Psicologia

- **Reveal em 4 atos:** estrutura clássica de storytelling comprimida; viewer entende a piada acumulando informação até o twist no painel 3.
- **Self-recognition:** quase todo mundo já teve um "plano" assim. O painel 4 (insistência apesar do problema) é o momento de identificação/vergonha alheia confortável.

## Visual DNA

**Paleta (do template):**
- Amarelo Gru (#FFC300), roupas pretas/cinza do personagem preservadas
- Fundo sala de reuniões do filme: roxo-azulado (#5B48A3) com tela azulada ao fundo
- Texto dos painéis (no quadro apresentação): branco puro (#FFFFFF) sobre quadro escuro, ou preto sobre quadro claro
- Labels externos (se houver): branco com outline preto 6-8px

**Tipografia:**
- Texto do quadro de apresentação: sans-serif bold regular (simulando apresentação real): Helvetica Bold, Arial Bold, Inter Bold
- Labels externos (opcional): Impact bold caixa alta

**Iluminação:** preserva a iluminação de cena do filme — luz frontal no personagem, tela de apresentação levemente iluminada ao fundo.

**Textura:** sem grão — template é renderização CG limpa, manter coerente.

## Layout por Aspect Ratio

**1:1 / 4:5 (grid 2x2 — ig_feed, fb_feed, ig_explore, fb_marketplace):**
1. 4 painéis dispostos em grade 2x2 (recomendado) OU empilhados verticalmente em 9:16
2. Painel 1 (top-left): Gru apontando para slide com PLAN_STEP_1 — o plano começa
3. Painel 2 (top-right): Gru apontando para slide com PLAN_STEP_2 — passo seguinte, ainda positivo
4. Painel 3 (bottom-left): Gru apontando para slide com PLAN_STEP_3 — revela o problema/absurdo
5. Painel 4 (bottom-right): Gru aparece pequeno/frustrado, ainda olhando para PLAN_STEP_3 (mesmo texto) — "mesmo assim, ele tenta"
6. Cada painel com texto legível, max 6-8 palavras por painel
7. Zero footer, zero logo, zero CTA

**9:16 (vertical stack — ig_stories, fb_stories):**
- 4 painéis empilhados verticalmente, cada um ocupando ~22% do frame
- Safe zones top/bottom 250px
- Divisores finos horizontais entre painéis
- Textos ampliados ~25% para leitura vertical

**16:9:** NÃO SUPORTADO. Grid 2x2 perde proporção em wide; vertical stack fica estreito demais.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Use the "Gru's Plan" meme photo template as the base image. Recreate the EXACT composition and rendering style from the template: a 4-panel meme showing Gru (from Despicable Me) standing next to a presentation screen/easel, pointing to a list of steps. Match the CG rendering style of the original film exactly — "realistic" here means "match the template as-is".

Panel structure (2x2 grid for 1:1/4:5, or vertical stack for 9:16):

Panel 1 (top-left): Gru mid-pose, confidently pointing at the presentation screen with step 1 visible. Presentation text: "{PLAN_STEP_1}" — max 6 words, readable on the screen.

Panel 2 (top-right): Gru continuing the explanation, pointing at step 2. Presentation text shows steps 1 and 2, with step 2 highlighted: "{PLAN_STEP_2}" — max 6 words, continuing positively.

Panel 3 (bottom-left): Gru pointing at step 3. Presentation text shows all three steps, with step 3 being the reveal of the problem/absurd twist: "{PLAN_STEP_3}" — max 8 words.

Panel 4 (bottom-right): Gru looking smaller or slightly defeated/frustrated but still looking at the SAME presentation with step 3 visible — emphasizing that he's going through with the plan despite realizing the problem. No new text on the screen; presentation shows same step 3.

STYLE:
- Match the CG/rendered aesthetic of the original film exactly
- Preserve Gru's character design, pose, and the presentation setup
- Correct spelling mandatory on all presentation text
- Text on the presentation screen: readable sans-serif bold (like a real slide), not Impact meme-text
- Output text in {LANGUAGE}
- Do NOT add logos, watermarks, footers, CTAs, or extra characters
- Aspect ratio: {ASPECT_RATIO}

LAYER PRIORITY (if model must crop, keep in this order):
1. Panel 3 (the reveal — most important)
2. Panel 4 (the "still going through with it" moment)
3. Panels 1 and 2 (setup)
4. Presentation text in all panels
```

### Override 9:16 (Stories — vertical 4-panel stack)

```
Stack the 4 panels vertically:
- Safe zones: avoid top 250px and bottom 250px
- Panel 1: 12-30% vertical
- Panel 2: 30-50% vertical
- Panel 3: 50-75% vertical (slightly larger — this is the reveal)
- Panel 4: 75-90% vertical
- Thin horizontal divider between each panel
- Text on presentations scaled ~20% larger than base

Everything else (rendering style, character, palette) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `PRODUCT_NAME` | sim | — | `"Creatina Douravita 300g"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-supplement"` |
| `PRODUCT_STYLE` | sim | `"playful"` | `"playful"` / `"self-deprecating"` / `"witty"` |
| `PLAN_STEP_1` | sim | — | `"COMEÇAR A TREINAR"` (max 6 palavras) |
| `PLAN_STEP_2` | sim | — | `"COMPRAR UM SUPLEMENTO"` (max 6 palavras) |
| `PLAN_STEP_3` | sim | — | `"COMPRAR O MAIS BARATO QUE TEM"` (max 8 palavras) |
| `TONE` | sim | `"self-deprecating"` | `"self-deprecating"` / `"playful"` / `"witty"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` / `"English (US)"` |
| `ASPECT_RATIO` | sim | `"1:1"` | `"1:1"` / `"4:5"` / `"9:16"` |
| `TEMPLATE_REFERENCE_PATH` | sim | — | `"brand-assets/meme-references/realistic/grus-plan-template.webp"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (empatia + educação):**
```
O plano é bom. A execução sabota.

90% das creatinas vendidas no Brasil têm pureza abaixo de 85% — ou seja, 15g de cada 100g que você toma é amido/dextrose.

Douravita é Creapure® (99.9%). Paga R$ 89 e não R$ 40 em amido.
```

**Primary Text — Variação B (humor autoironia):**
```
Eu, todo janeiro:
1. Voltar a treinar
2. Comprar creatina
3. Comprar a de R$ 40 do mercado

Depois reclamo que "creatina não funcionou comigo". Sim, funcionou — no fabricante.
```

**Primary Text — Variação C (direto ao ponto):**
```
O terceiro passo sempre trai o plano.

Douravita Creatina 300g — Creapure® alemã, 99.9% pura, R$ 89. Sem pegadinha.
```

**Título do anúncio (headline):**
- A: `O passo 3 que arruína todo plano`
- B: `Por que sua creatina não funciona`
- C: `R$ 40 em amido ou R$ 89 em creatina?`

## Variações A/B do Formato

1. **V1 — 3 painéis apenas:** remove o painel 4 (frustração) e termina no painel 3 (reveal). Formato mais compacto, funciona para `TONE: witty`.
2. **V2 — Produto no painel 4:** substitui a frustração do Gru no painel 4 pelo pote do produto com legend "A SOLUÇÃO". Transforma o meme em pitch direto — menos humor, mais conversão.
3. **V3 — Paleta escura:** fundo mais escuro/dramático em todos os painéis, tipografia do slide em amarelo alerta. Dá peso educacional (para formatos BOFU com audiência informada).

## Compliance (BR)

- **Meta Ads:** meme popular, aprovação estável. Evite PLAN_STEP_3 com linguagem que pareça instrução médica perigosa.
- **CDC Art. 37:** se PLAN_STEP_3 menciona erro comum de consumidores ("COMPRAR GENÉRICO"), não ataque marcas específicas nominalmente.
- **ANVISA (se suplemento):** não use passos que impliquem tratamento/cura. Foco em hábito, compra, escolha.
- **Direito autoral:** Gru / Despicable Me é IP da Universal/Illumination. O meme é uso consolidado no folclore digital; para uso comercial de alta tiragem, considerar versão autoral (personagem genérico fazendo apresentação). Campanha orgânica e brandings leves: aceito pelo uso tradicional.

## Export Specs

- Formato: PNG (preferido — grid com texto exige nitidez) ou JPG 92% (arquivo <1MB)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `M27-{produto-slug}-{variante}-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

O modelo não deve gerar estes elementos — adicione via Figma/Canva:
- Logo da marca (meme dispensa)
- URL / short link
- Selos regulatórios
- Hashtags dentro da imagem
- CTA button sobreposto

## Erros Comuns

1. **Painel 4 com texto novo:** modelo às vezes gera um "step 4" na apresentação. Deve ser o MESMO step 3 com o Gru menor/frustrado, reforçando a insistência.
2. **Texto do slide ilegível:** 4 painéis em 1080px deixam cada painel com ~500px; fonte precisa ser alta. Reforçar "readable sans-serif bold".
3. **Reveal no painel errado:** o twist SEMPRE vai no painel 3, não no 4. Se o modelo inverter, o meme não funciona.
