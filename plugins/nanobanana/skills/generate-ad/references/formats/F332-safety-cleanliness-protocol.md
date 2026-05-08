---
id: F332
template_version: 2.0
name: Safety / Cleanliness Protocol
category: Local Services
subcategory: Trust & Operations
industry: multi
ad_type: static
angles:
- confianca
- protocolo
- seguranca
- padrao-operacional
funnel_stages:
- mofu
- bofu
funnel_stage_primary: bofu
audience_temp:
- warm
- hot
complexity: 2
text_heavy: true
generation_steps: 1
best_for:
- conversao-direta
- quebra-objecao
- clinica-salao-restaurante
- first-visit
avoid_for:
- dtc-puro-online-sem-servico
- commodity-baixo-envolvimento
event_tags:
- pos-pandemia
- inverno-gripes
- retomada
- reabertura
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
  - id: taboola_feed_square
    name: Taboola Feed Square
    aspect: '1:1'
    pixels: 1080x1080
  unsupported:
  - id: taboola_feed_thumbnail
    reason: 16:9 native — checklist vertical + foto perde em wide
  - id: taboola_midarticle
    reason: Native — conteúdo visualmente prescritivo destoa de editorial
  - id: yt_masthead
    reason: 16:9 não acomoda lista vertical de protocolos
  - id: gdn_leaderboard
    reason: 728x90 — checklist ilegível
  - id: gdn_mobile_banner
    reason: 320x50 — sem espaço para ícones e itens
  - id: gdn_large_mobile
    reason: 320x100 — idem
  - id: fb_right_column
    reason: Low-res — detalhes operacionais não leem
template_color_defaults:
  BG_PRIMARY: '#FAFAFA'
  BG_SECONDARY: '#DBEAFE'
  TEXT_PRIMARY: '#1A1A2E'
  TEXT_PRIMARY_2: '#C9A227'
  ACCENT: '#16A34A'
  BORDER: '#E5E7EB'
  CTA_BG: '#1A1A2E'
  TEXT_MUTED: '#6B7280'
  CTA_TEXT: '#FFFFFF'
---

# Safety / Cleanliness Protocol

Anúncio estático que lista protocolos operacionais de segurança e higiene como checklist visível — remove a objeção silenciosa "será que é limpo/seguro?" que trava primeira visita em clínicas, salões, restaurantes, consultórios, academias. Útil especialmente para reabertura, retomada pós-pandemia ou reforço de padrões.

## Psicologia

- **Redução de ansiedade de primeira visita:** listar protocolo visível desativa a ruminação "não sei se vou me sentir seguro" — o prospect enxerga o que vai encontrar antes de ir.
- **Sinalização de cuidado operacional:** empresa que expõe processo comunica que tem processo — ausência de protocolo escrito geralmente significa ausência de protocolo real.

## Visual DNA

**Paleta (uso exato):**
- Fundo: branco clínico (#FAFAFA) ou azul sereno (#DBEAFE) — cores associadas a limpeza e saúde
- Texto principal: navy #1A1A2E
- Checkmarks: verde sucesso (#16A34A) ou azul confiança (#2563EB)
- Ícones: outline minimalista, traço 2px, mesma cor primária dos checks
- Acento numérico: dourado (#C9A227) para número de protocolos ("12 PROTOCOLOS")
- CTA: navy sólido com texto branco, ou branco sobre navy

**Tipografia:**
- Headline: Montserrat Bold
- Itens da lista: Inter Medium — legibilidade crítica
- Número do item (opcional): Inter SemiBold
- Body: Inter Regular

**Iluminação:** se houver foto (ambiente limpo, equipamento sendo higienizado), luz bright soft com high-key — aparência limpa, quase sem sombras duras. Espaço real mostrando organização.

**Shadow:** muito sutil (#000 5% em blur 15px) apenas para depth dos cards/lista.

**Fundo:** pode ser cor chapada ou foto muito desaturada de ambiente — máximo 20% foto, senão compete com lista.

## Layout por Aspect Ratio

**1:1 / 4:5 (horizontal):**
1. Top: headline "NOSSO PROTOCOLO DE SEGURANÇA" + chip "12 ITENS VERIFICÁVEIS"
2. Centro-esquerda (40% largura): foto do ambiente limpo/profissional em ação (opcional, pode ser ícone grande)
3. Centro-direita: lista vertical de 5-6 checklist items — cada linha: check verde + ícone outline + frase curta ("Esterilização hospitalar", "Luvas e máscaras em cada atendimento", "Protocolo ANVISA RDC 15")
4. Bottom: CTA + microcopy "Protocolo completo em nosso site"

**9:16 (vertical):**
- Safe zones: evitar top 250px e bottom 250px
- Top (15-25%): Headline + chip de número
- 25-85%: Checklist vertical com 6-8 itens, ícones à esquerda, texto à direita
- 85-92%: CTA full-width
- 92-100%: Microcopy

**16:9:** NÃO SUPORTADO. Lista vertical de 6+ itens é o coração do formato — em wide precisa reduzir itens ou diminuir legibilidade. Usar formato banner dedicado ou card horizontal simplificado.

## Prompt Template Nano Banana Pro

### Base (aspect 1:1 e 4:5)

```nano-banana-template
Create a Safety and Cleanliness Protocol ad in {ASPECT_RATIO} aspect ratio for {BRAND_NAME}.

COMPOSITION (horizontal list-centric layout):
- Background: clinical {BG_PRIMARY} solid with 3% subtle grain, optional 10% soft blue tint {BG_SECONDARY} in upper-right corner
- Top area (12-20%): headline "{HEADLINE}" in {TEXT_PRIMARY} Montserrat Bold, and below it a small chip "{PROTOCOL_COUNT_CHIP}" in {TEXT_PRIMARY_2} pill with navy text
- Center-left (38% width): a clean minimal visual anchor — either a large outlined icon in navy {MAIN_ICON_TYPE} or a subtle photograph of {AMBIENT_PHOTO_DESCRIPTION} (clean clinical environment, bright high-key lighting, shallow DOF, no people or only hands at work)
- Center-right (55% width): vertical checklist — 5 rows, each with:
 - {ACCENT} checkmark circle at left
  - Small outline icon in navy at center-left of row
  - Protocol text in Inter Medium navy: "{PROTOCOL_1}", "{PROTOCOL_2}", "{PROTOCOL_3}", "{PROTOCOL_4}", "{PROTOCOL_5}"
 - Rows evenly spaced with thin divider lines in {BORDER}
- Bottom: rectangular CTA button in {CTA_BG} with white bold text "{CTA_TEXT}"
- Below CTA: microcopy "{FULL_PROTOCOL_MICROCOPY}" in 10pt {TEXT_MUTED}

STYLE:
- Clean clinical editorial commercial design, conveys process discipline and transparency
- Solid flat colors for UI, optional high-key photo only for the anchor visual
- Correct spelling mandatory, checklist items legible at Instagram thumbnail size
- Scroll-stopping via the visible structure of a real process
- Output text in {LANGUAGE}

LAYER PRIORITY (if model must crop, keep in this order):
1. Headline with protocol count
2. Checklist items (keep all 5)
3. CTA
4. Anchor visual
5. Microcopy

Aspect ratio: {ASPECT_RATIO}
```

### Override 9:16 (Stories)

```
Replace COMPOSITION with vertical stack layout:
- Safe zones: avoid top 250px and bottom 250px
- Top (15-25%): Headline + count chip centered
- Middle (25-85%): Full vertical checklist with 6-8 rows, icons left, text right, green checks leftmost
- Lower (85-92%): CTA button full-width
- Bottom (92-100%): Microcopy

Everything else (palette, icon style, typography) identical to base.
```

## Variáveis

| Variável | Obrigatória | Default | Exemplo |
|----------|-------------|---------|---------|
| `BRAND_NAME` | sim | — | `"Clínica Parceira Douravita"` |
| `HEADLINE` | sim | — | `"NOSSO PROTOCOLO DE ATENDIMENTO"` |
| `PROTOCOL_COUNT_CHIP` | sim | — | `"12 ITENS VERIFICÁVEIS"` |
| `MAIN_ICON_TYPE` | sim | — | `"large shield with check icon"` / `"hand washing icon"` |
| `AMBIENT_PHOTO_DESCRIPTION` | não | — | `"gloved hands preparing sterile equipment on stainless steel counter"` |
| `PROTOCOL_1` | sim | — | `"Esterilização hospitalar de instrumental"` |
| `PROTOCOL_2` | sim | — | `"Luvas e máscaras novas em cada atendimento"` |
| `PROTOCOL_3` | sim | — | `"Ambiente higienizado entre clientes"` |
| `PROTOCOL_4` | sim | — | `"Protocolo ANVISA RDC 15/2012"` |
| `PROTOCOL_5` | sim | — | `"Auditoria interna mensal"` |
| `CTA_TEXT` | não | `"CONHECER PROTOCOLO COMPLETO"` | `"AGENDAR SEGURO"` |
| `FULL_PROTOCOL_MICROCOPY` | sim | — | `"Protocolo completo em douravita.com.br/protocolos"` |
| `PRODUCT_CATEGORY` | sim | — | `"health-service"` / `"beauty-service"` / `"food-service"` |
| `PRODUCT_STYLE` | sim | `"clinical-clean"` | `"clinical-clean"` / `"warm-pro"` |
| `TONE` | sim | `"calm-transparent"` | `"calm-transparent"` / `"institutional"` |
| `LANGUAGE` | sim | `"Portuguese (Brazil)"` | `"Portuguese (Brazil)"` |
| `ASPECT_RATIO` | sim | `"4:5"` | `"4:5"` / `"1:1"` / `"9:16"` |

## Copy Sugerida para o Post (legenda Meta)

**Primary Text — Variação A (transparência):**
```
Antes de agendar, você precisa saber o que a gente faz — e o que não faz.

Nosso protocolo clínico tem 12 itens auditáveis, do preparo do ambiente ao descarte de material. Todos conformes à ANVISA RDC 15/2012 e revisados trimestralmente.

Não é marketing. É processo. Clica pra ver o protocolo inteiro.
```

**Primary Text — Variação B (segurança):**
```
Primeira consulta na clínica? Você merece saber exatamente o que esperar.

✅ Instrumental esterilizado na sua frente
✅ Ambiente higienizado entre cada paciente
✅ Avaliação assinada por nutricionista CRN-3
✅ Auditoria interna trimestral

Protocolo completo no site. Agende sem dúvida.
```

**Primary Text — Variação C (direta):**
```
12 protocolos. Tudo auditável.
Esterilização hospitalar, nutricionista CRN-3, ANVISA RDC 15.

Agende sua consulta — é seguro.
```

**Título do anúncio (headline):**
- A: `Protocolo clínico transparente`
- B: `12 itens de segurança`
- C: `Veja antes de agendar`

## Variações A/B do Formato

1. **V1 — Foto Operacional:** substitui anchor icon por foto real do processo (esterilização, lavagem, preparo). Aumenta credibilidade.
2. **V2 — Selo de Certificação:** adiciona 2-3 selos oficiais (ISO, ANVISA, ABNT) acima da lista. Amplia sinal de autoridade.
3. **V3 — Dark Clinical:** inverte paleta — fundo navy #0F172A, texto branco, checks verdes. Percebido como "high-end clinical" (clínica premium).

## Compliance (BR)

- **CDC Art. 30-37:** afirmações de protocolo devem ser cumpridas. Cada item listado é compromisso contratual com o consumidor — descumprimento gera dever de reparação.
- **ANVISA RDC 15/2012:** serviços de saúde têm requisitos formais de controle de infecção — citar a norma vincula ao cumprimento dela.
- **Meta Ads:** serviços de saúde passam por review manual — protocolos claros diminuem rejeição, mas afirmações médicas (prevenção, cura) podem reprovar.
- **Conselhos profissionais:** se envolve profissional regulamentado (CRN, CRM), seguir código de ética do conselho sobre publicidade.

## Export Specs

- Formato: PNG (checklist + ícones finos preferem sem compressão)
- Color space: sRGB
- Peso máx: 1 MB
- DPI: 72 (web)
- Nome do arquivo: `F332-{marca-slug}-protocolo-{aspect}.png`

## Pós-Processamento (fora do Nano Banana Pro)

- Ícones outline dos 5-8 itens vetorizados consistentes
- Logo Douravita
- Selos regulatórios (ANVISA, ABNT, ISO)
- QR code para protocolo completo
- URL completa da landing de protocolo
- Disclaimer legal de validade do protocolo

## Erros Comuns

1. **Lista vaga:** "ambiente limpo", "higiene em dia" não ativam o trigger — precisa de específicos verificáveis ("esterilização ANVISA RDC 15", "troca de material entre clientes").
2. **Excesso de itens (>8):** a partir do 8º item o cérebro desliga — priorizar 5-6 mais impactantes.
3. **Visual hospitalar genérico de stock:** jaleco branco genérico + sorriso plástico = baixa credibilidade. Foto real da operação (mesmo menos polida) converte mais.
