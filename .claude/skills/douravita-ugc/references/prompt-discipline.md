# prompt-discipline.md — Disciplinas cross-cutting do pipeline UGC

Adaptado de **OSideMedia/higgsfield-ai-prompt-skill v3.7.9** `DISCIPLINE.md`. Patterns que aparecem em produção AI-cinema sob pressão real e se aplicam ao nosso pipeline UGC. Excluídos: patterns de seleção de modelo (estamos travados em Seedance 2.0 + Luma uni-1-max) e patterns multi-stage de cinema feature (nosso pipeline tem 9 etapas, não Master Production Chain).

Três tiers: workflow (como autorar prompts), output (o que emitir), arquitetural (como compor multi-step).

---

## Tier 1 — Workflow

### Pre-Prompt Confirmation Gate

Confirme intenção em forma curta antes de compor um prompt longo. Quando travado, prefira **uma pergunta estreita** sobre três open-ended.

**Quando aplicar.** Qualquer requisição que vá disparar work caro downstream (geração Luma ou Wavespeed). O subcomando `/douravita-ugc iniciar` já obriga `--brief` + `--target` + `--duration` — esses são o gate.

**Como falha.** Compor prompt baseado em interpretação ambígua queima ~$3 (1 clip Seedance fast 15s) ou ~$5.75 (50 boards Luma calibração). Confirmação custa 1 turno conversacional.

### Inventory-Extraction Checklist Before Composing

Catalogue silenciosamente o que o usuário forneceu antes de compor: produto / target / duração / brief / ângulo / arc roles desejados. Se um campo está vazio, levante antes de gerar.

**Quando aplicar.** Toda invocação de `iniciar` ou subagente que autora prompts.

**Antipattern.** Inferir target ("imagino que é mulher 60 anos") quando o usuário deu brief vago — gera personagem fora do avatar Douravita e queima calibração.

### Iteration-is-craft

O burn de iteração **é o trabalho**, não a falha. Produção AI-cinema séria roda a ~1% image-acceptance e ~1.5% video-acceptance. O loop de iteração É o craft; tratar cada take rejeitado como falha encerra o projeto no Day 7.

**Para nosso pipeline.**

- Calibração de personagem: 30 gerações Luma (~$3) — graduação em 3+ identity holds back-to-back.
- Calibração de boards: 50 gerações Luma (~$5.75) — graduação em 80% usáveis.
- Calibração de clips: 30 Fast + 5 Standard (~$108) — graduação em PT-BR claro + lip-sync aceitável + energia consistente.

Total de calibração documentado: **$116.75**. Esse não é budget perdido; é o craft.

### Lock-before-generate

Trave personagem, cena, câmera, luz, e cobertura **antes** de prompting — não durante. Decisões durante o loop driftam da intenção original; decisões antes funcionam como âncoras que o loop testa.

**Aplicação UGC.**

- **Personagem locada** após Fase 1 (Character Anchor Block + 3 alavancas de variedade fixadas).
- **Câmera locada** via `camera-playbook.md` (3 eixos: POV / distância / movimento) antes do board ser gerado.
- **Boards locados** antes dos clips. Re-shoot de clip = mesmo board, prompt ajustado em 1 variável.

### Falsifiable Success Criteria

Defina o que "output bom" significa em termos falsificáveis ANTES de gerar, para que o loop de iteração tenha critério de parada. A disciplina previne o failure mode de post-hoc rationalization — alegar sucesso independente do resultado porque nenhum teste específico foi commitado upfront.

**Para clips UGC, 5 critérios canônicos:**

1. Identity hold — mesma face do board, sem morph
2. Lip-sync — boca move plausivelmente pelas sílabas
3. PT-BR brasileiro audível — não PT-PT, não monotônico
4. Câmera no contrato — STATIC se foi pedido STATIC, etc.
5. Roupa/luz consistente com board input

Se o clip falha em qualquer um, é regen — mas só depois de identificar **qual variável** mover.

### Single-Variable Iteration

Mude **exatamente uma variável** por regeneração. Multi-variable iteration faz diagnóstico impossível.

Exceção: fan-out estilístico de prompt já locado (3 variações de luz de uma cena aprovada).

Detalhes operacionais em `seedance-prompt-craft.md` § Iteration Rule.

### Prompt-window hygiene

Iteração também acumula clutter — edits antigos que não se aplicam mais, refs stale anexadas de shots anteriores, cláusulas contradictórias empilhadas. Quatro hábitos:

- **Deletar blocos obsoletos.** Quando um bloco era sobre a garrafa mas você moveu para o gesto de mão, deletar o bloco da garrafa. Senão o modelo às vezes puxa o prop stale.
- **Não appendar — substituir in-place.** Edits que append em vez de substituir coletam cláusulas contradictórias (`tight close-up` da versão antiga, `wide` da nova). Sintoma: output degrada em artefatos de model-confusion.
- **Remover refs stale.** Quando assets mudam entre shots, remover a ref agora obsoleta da janela de prompt.
- **Sanitize pass.** Quando o prompt cresce além de ~2-3k chars, peça consolidação — preserva estrutura load-bearing, dropa qualifiers obsoletos.

---

## Tier 2 — Output

### Visual-Marker-Only Output Discipline

Descreva personagens e objetos por **marcadores visíveis** (roupa, build, postura, ação, cabelo), não por nomes próprios, labels de idade, ou atributos não-observáveis.

**Hard rule Seedance: age-blind.** Nunca descrever a personagem por idade no prompt do clip. Trigger words a evitar: `boy, girl, child, kid, young, teen, little`. Para nosso target 55+, descrever por:

- **Build/posture:** `a woman with grey-streaked shoulder-length hair, slight build, sitting upright`
- **Wardrobe:** `beige cotton cardigan, no makeup, simple silver chain`
- **Behavior:** `sits forward toward the camera, hands folded, voice measured`

A idade aparece **na imagem do board** (input), não no texto do clip.

### Single-Variable Iteration

(Ver acima — registrada também em Tier 1 porque é workflow E output.)

### Anti-Bombast

Registro de production-direction. Evitar voz de marketing, urgência performática, confiança falsa, e stacks de adjetivos que descrevem o que o output deve **ser** em vez do que o prompt deve **fazer**.

Substituir `epic`, `beautiful`, `cinematic masterpiece`, `ultra realistic`, `dramatic` por mecanismos físicos nomeados:
- `window light from screen-left, warm afternoon palette`
- `subtle handheld sway, breathing wobble only`
- `she leans slightly toward the camera, voice dropping a register`

Lista anti-slop completa em `seedance-prompt-craft.md` § Anti-Slop Vocabulary.

#### Anti-Bombast Paradox

A própria regra pode escorregar para bombast sobre restrição. Aplica-se a si mesma: descreva a regra no registro plano que ela pede em outros lugares. Demonstre via BAD/GOOD em vez de elogiar a regra.

### Skill-with-baked-context

Skills devem cozer o contexto que precisam (ferramentas nomeadas, critérios de decisão, catálogo de anti-pattern, exemplos worked) em vez de pedir o usuário para fornecer contexto que a skill poderia ter.

**No nosso pipeline.** O usuário supplies o produto + brief + duração; a skill supplies:

- vocabulary canônico (`camera-playbook.md`, `speech-quality.md`)
- gates objetivos (`validate_monologue`, `detect_nsfw`)
- arc roles + atoms (`specs/decisions.md` Decisão 1, 2)
- API contracts (`specs/contracts.md`)
- failure modes nomeados (`seedance-prompt-craft.md` § FAILURE-MODES)

---

## Tier 3 — Arquitetural

### Explicit-Stop Between Phases

Multi-phase workflows **não colapsam** em uma única resposta; cada fase produz um artefato que a próxima fase consome.

**No nosso pipeline.** As 9 etapas (budget guard → upload → personagem → monólogo → boards → clips → download → montagem → SRT) são gates explícitos. `pipeline_state.json` é o artefato handoff entre etapas. `--resume` pega no `last_completed_step`.

**Pitfall.** Pular para clip sem boards graduados = pipeline collapse. Boards são input do Seedance.

### Closing-Block-Baked-Into-Every-Prompt

Um fragmento de texto compartilhado anexado a todo prompt garante consistência cross-prompt. Definido uma vez, aplicado sem redraft.

**Para clips UGC, closing block obrigatório:**

```
No background music, no narration voiceover, no on-screen captions, no
text overlay. Solo subject, no other speakers, no off-screen narrator.
Natural phone-camera grain preserved throughout. Identity, wardrobe,
and lighting consistent from first to last frame — no drift, no morphing.
```

Aplicar em **todo** clip Seedance, mesmo em calibração. Ver `references/prompts/clips.md` § Template.

### Pre-Delivery Discipline

Antes de entregar output ao Wavespeed, roda um self-repair pass contra checklist de failure modes comuns. Catch issues em construction-time em vez de depois do credit burn. Toma 60-90s; o saving compounds através do loop de iteração.

**Para nosso pipeline.** O linter `scripts/lint/seedance_lint.py` automatiza isso. Rodar antes de toda chamada `wavespeed_submit`.

---

## Source attribution

Patterns derivados de `DISCIPLINE.md` em **OSideMedia/higgsfield-ai-prompt-skill v3.7.9** (MIT), filtrados para o caso UGC. Excluídos:

- **3-Stage Chain / 4-Phase Loop architectural pattern** — útil para cinema feature multi-shot; nosso pipeline tem 9 etapas lineares específicas
- **Strict-Order Workflow** Cinema Studio 2.5 (10-Step) — Higgsfield-only
- **Skill-with-baked-context** demonstrações específicas de Soul Cinema + GPT Image 2 — usamos Luma uni-1-max + Wavespeed
- **Triple-Redundant Runtime** para multi-shot — nosso pipeline é mono-shot por clip (1 clip = 1 take contínuo)
