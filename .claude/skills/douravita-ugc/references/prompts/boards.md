# boards.md — gpt-image-2/edit prompt template (storyboard frame)

Este template produz **um único storyboard frame em 9:16**. Cada board = 1 PNG = slot 1 do clip Seedance que vem em seguida. O frame mostra a personagem em uma ação específica do beat.

**Provider canônico v1 (2026-05-19):** `openai/gpt-image-2/edit` via Wavespeed, com `images=[character_url, product_url?]`. Identidade (rosto, idade, cabelo, outfit) e continuidade visual (cozinha, luz, produto) vêm 100% das refs — o texto **descreve apenas a ação física**, nunca redesenha a personagem.

> **Histórico:** versão anterior usava Lumalabs `uni-1-max`. Smoke real 2026-05-19 mostrou que `uni-1-max` amplifica detalhes etários (rugas, manchas, sulcos) quando o prompt menciona idade — mesmo via placeholder. Testes lado-a-lado com `gpt-image-2/edit` no mesmo prompt e refs entregaram identidade preservada e beleza intacta. Decisão: trocar provider de boards pra gpt-image-2.

> **Vocabulário canônico:** ver [`references/specs/decisions.md`](../specs/decisions.md) (Decisão 3 — glossário Board/Frame/Clip) e [`references/specs/camera-table.yaml`](../specs/camera-table.yaml) (POVs, distâncias em SCREAMING_SNAKE_CASE, cadência por arc_role).

---

## Template

```
{slot1_action_short}. {slot1_distance_natural} {slot1_pov_natural}, 9:16 phone-selfie. Single unified photographic frame — the woman from IMAGE1 inside her kitchen, one continuous scene composed as a single photograph. {product_phrase}
```

Apenas **uma frase de ação + framing + composition anchor + lock positivo de IMAGE2 (quando aplica)**. Toda a identidade da pessoa vem da IMAGE1; identidade do produto vem da IMAGE2. **Total: 30-55 palavras.**

> **Composition anchor (sempre presente):** smoke 20/05 mostrou que `gpt-image-2/edit` com 2 refs ocasionalmente entrega split-screen / colagem (IMAGE1 esquerda + IMAGE2 direita) em vez de cena composta. A frase "Single unified photographic frame... one continuous scene composed as a single photograph" trava a composição em prosa positiva (princípio "se não fala, ele não faz" — afirmar o que SE QUER, não negar o que se evita).

> **`{product_phrase}` é vazio quando o produto NÃO aparece neste board** (HOOK, HOOK+SETUP, MAIN, APPLY — arc_roles fora de `_PRODUCT_VISIBLE_ARC_ROLES` em `boards.py`). Nesses casos só IMAGE1 é passado como ref. Decisão 12 (2026-05-20): produto só em REVEAL/CLOSER/APPLY+CLOSER/FULL_ARC pra construir reveal narrativo e não saturar a marca.

> **Quando produto visível**, `{product_phrase}` injeta: *"The {produto_nome} jar in her hand matches IMAGE2 exactly — same label, same colors, same typography, same shape, same cap, same proportions across all frames where it appears."* — lock fiel ao IMAGE2 + força escala consistente entre boards que mostram o pote.

### Exemplos renderizados (mesmo briefing, arc_roles diferentes)

```
HOOK / HOOK+SETUP (TIGHT_CLOSE_UP SELFIE):
"Holding the Creatina pote from IMAGE2 close to her face with her right hand, leaning toward the camera, smiling curiously. Tight close-up selfie, 9:16 phone-selfie."

MAIN (MEDIUM TRIPOD slot 1):
"Explaining with the Creatina pote held at chest height in both hands. Medium tripod shot, 9:16 phone-on-tripod."

APPLY+CLOSER (THREE_QUARTER SELFIE slot 1):
"Extending the Creatina pote toward the lens in a warm invitation gesture, body open, smiling. Three-quarter selfie, 9:16 phone-selfie."

CLOSER (TIGHT_CLOSE_UP SELFIE):
"Gesturing the recommendation directly to camera with her free hand, eyes warm. Tight close-up selfie, 9:16 phone-selfie."
```

### Placeholders

Os 2 placeholders abaixo vêm de `camera-table.yaml` por `arc_role`. O resto da identidade vem das refs — **não há mais placeholders de `setting`, `produto`, ou identidade no texto**.

| Placeholder | Fonte | Notas |
|---|---|---|
| `{slot1_action_short}` | `camera-table.yaml.arc_roles[arc_role].slot1.action` | Frase descritiva da ação física + (quando aplica) menção ao produto via `IMAGE2`. Ver tabela abaixo pra adaptação por arc_role. |
| `{slot1_distance_natural}` | derivado de `camera-table.yaml.arc_roles[arc_role].slot1.distance` | Mapeamento: `TIGHT_CLOSE_UP` → `"Tight close-up"`, `MACRO` → `"Macro close-up of hands"`, `MEDIUM_CLOSE_UP` → `"Medium close-up"`, `MEDIUM` → `"Medium"`, `MEDIUM_WIDE` → `"Medium-wide"`, `THREE_QUARTER` → `"Three-quarter"`, `FULL_BODY_WIDE` → `"Wide full-body"`. **Frase legível pelo gpt-image-2**, não SCREAMING_CASE bruto. |
| `{slot1_pov_natural}` | derivado de `camera-table.yaml.arc_roles[arc_role].slot1.pov` | Mapeamento: `SELFIE` → `"phone-selfie"`, `TRIPOD` → `"phone-on-tripod, locked-off"`. |

### Adaptação de `slot1.action` por arc_role

A `action` da `camera-table.yaml` foi calibrada pra Luma; pra gpt-image-2/edit funcionar melhor, simplificar removendo qualificadores redundantes (refs já carregam isso). A função `_build_template_vars` em `boards.py` deve aplicar:

- substituir `"the woman"` / `"the creator"` por sujeito implícito (frase começa com verbo: `"Holding..."`, `"Extending..."`).
- substituir descrições do produto (`"the product"`) por `"the {product_nome} pote from IMAGE2"`.
- truncar qualificadores emocionais redundantes (`emotional_beat` já está embutido nas refs estilísticas).

Exemplo:
- camera-table: `"leaning into the lens with eyebrows raised, delivering the hook line directly to camera"` →
- prompt: `"Leaning into the lens with eyebrows raised, holding the Creatina pote from IMAGE2 near her cheek"`

---

## Refs (Wavespeed `images=[]`)

Ordem fixa:
1. **IMAGE1** — `state.character.public_url` (sempre presente — gerado em Etapa 3 via `gpt-image-2/text-to-image`).
2. **IMAGE2** — `state.product.public_url` (presente sempre que o board mostra o produto — HOOK+SETUP, REVEAL, APPLY, APPLY+CLOSER, CLOSER tipicamente).

Boards sem produto (raro — apenas se algum arc_role for puro "talking-head sem prop"): passar só `[character_url]` e omitir menção a IMAGE2 no prompt.

> **`gpt-image-2/edit` aceita 1-4 imagens.** Hoje usamos 2 (character + produto). Reservar slots 3-4 pra v2 (ex: ref de pose, ref de outro produto em combo).

---

## API params

```
endpoint:       https://api.wavespeed.ai/api/v3/openai/gpt-image-2/edit
auth:           Authorization: Bearer $WAVESPEED_KEY
payload:
  prompt:       <template renderizado>
  images:       [<character_url>, <product_url>?]
  aspect_ratio: "9:16"
  output_format: "png"
```

Custo: confirmar via pricing Wavespeed `gpt-image-2/edit` em smoke real. Estimativa preliminar ~$0.10-0.20 por board (similar ao Luma uni-1-max que cobramos antes).

Output URL TTL: tratar como <24h, baixar imediatamente após `data.status == "completed"`.

---

## Regras visuais obrigatórias

Mesmas regras do template antigo, mas a maioria já é satisfeita automaticamente pelas refs:

- 9:16 vertical, fotorrealista — declarado no prompt (`"9:16 phone-selfie"`).
- Label do produto visível — gpt-image-2/edit preserva o produto da IMAGE2 com label fielmente (smoke 19/05 confirmou).
- Identidade facial bate com IMAGE1 — testado empiricamente, gpt-image-2/edit preserva muito melhor que Luma uni-1-max.
- Mesmo cenário, outfit, luz — refs cuidam (vs Luma que precisava de placeholders de setting/paleta).
- Solo subject, sem text/watermark — provider raramente adiciona; se aparecer em smoke, adicionar `"no on-image text, no watermark"` ao template.
- Exatamente duas mãos — gpt-image-2 tem prior mais limpo em mãos que Luma; se gerar mão extra, adicionar guardrail textual.

**Não duplicar instruções já carregadas pelas refs.** O prompt curto é uma feature, não bug.

---

## NSFW retry tiers

Wavespeed gpt-image-2/edit sinaliza moderação via `data.status == "failed"` com `data.error` contendo `content_moderated` ou similar:

- **Tier 1:** anexar qualificador safe ao final do prompt: `"Modest framing, conservative pose."` Re-submeter.
- **Tier 2:** simplificar `slot1_action_short` para `"Holding the product calmly at chest height with both hands"` (remove ação física que pode disparar moderação — gestos amplos, expressões intensas).
- **Tier 3:** regenerar o character keyframe via `character.md` com SAFE_OUTFIT_SUFFIX e re-derivar boards downstream.

Logar em `state.nsfw_log[]` com `{phase: "boards", board_id, tier, failure_code, request_id}`.

---

## Anti-patterns

### Aging drift — gatilhos textuais (lições do smoke 19/05)

Estes termos amplificam aging quando o provider é `gpt-image-2/edit` E aparecem no prompt:

- **Número de idade explícito** (`"67-year-old"`, `"in her 60s"`). A idade vem 100% da ref IMAGE1 — não mencionar no texto do board.
- **Descritor etário pejorativo** (`"senior woman"`, `"older lady"`, `"avó"`). Sempre evitar.
- **Negação que evoca conceito** (`"NOT a grandmother"`, `"not old"`). Negação evoca; usar omissão.
- **Adjetivos de "mulher madura idealizada"** (`"refined upper-middle-class"`, `"Globo novela cast for senior roles"`, `"advertising-campaign-grade"`, `"professional cut and color, well-maintained"`). Empurram pra registro DR cosmético.
- **Descritor de identidade re-feito no texto** (`"Brazilian woman with chestnut hair"`, `"warm hazel eyes"`, `"mole on cheek"`). Quando o texto descreve identidade, gpt-image-2/edit prefere a ref **mas degrada quando texto colide leve com ref**. Texto descreve só ação.

### Frame integrity

- Texto on-frame de qualquer tipo (números, headers, captions, marca como overlay).
- Split-screen, grid 2x2, storyboard sheet com múltiplos painéis — 1 board = 1 frame coeso.
- Múltiplas cópias da personagem (espelho, reflexão, duas posições da mesma pessoa).
- Expressões teatrais exageradas (boca muito aberta em choque, olhos arregalados) — tom é review calmo, não reality TV.
- Props desnecessários (laptop, anotações, outros suplementos) — só o produto e o contexto do cenário das refs.

### Prompt complexo

- **Prompt longo (>50 palavras)** — gpt-image-2/edit responde melhor a prompts curtos e diretos. Texto longo competindo com refs gera resultados inconsistentes (smoke 19/05: 53 palavras = ok; 368 palavras = identidade colapsa).
- **Múltiplas ações empilhadas num único frame** (`"holding product, then pouring, then drinking"`) — 1 board = 1 momento físico. Pipeline temporal vive nos clips Seedance, não no board.
