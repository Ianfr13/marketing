# UGC Pipeline v2 — Multi-local + Multi-ref + Clip Modes Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Adicionar 3 capacidades opcionais ao pipeline UGC v2 (additive): multi-local com ranges disjuntos, multi-ref Seedance via `reference-to-video`, e modo `tracking_shot` (plano-sequência). Sem breaking change — briefings v1/v2 atuais continuam funcionando.

**Architecture:** Todos os campos novos são opcionais. `briefing_version` permanece em 2. Quando campos ausentes, pipeline segue caminho legacy. Endpoint multi-ref Seedance otimista com fallback automático para i2v single-ref se 4xx. Spec base: `docs/superpowers/specs/2026-05-20-ugc-pipeline-v2-multiref-continuous-multilocal-design.md`.

**Tech Stack:** Python 3.11, requests, pyyaml, ffmpeg, pytest. Worktree: `/root/projects/marketing/.worktrees/ugc-dynamic-prompts/`. Skill base: `.claude/skills/douravita-ugc/`.

---

## Phase A — Briefing schema (briefing.py)

### Task A1: Aceitar `locais[]` opcional

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/briefing.py`
- Test: `.claude/skills/douravita-ugc/scripts/tests/test_briefing_locais.py`

- [ ] Write test for: (a) locais ausente OK (b) locais válido com cobertura disjunta OK (c) locais com overlap aborta (d) locais sem cobrir todos N boards aborta (e) locais com boards fora de [1..N] aborta.
- [ ] Add `_validate_locais(briefing, n_clips)` helper em briefing.py. Coloca em `_validate_v2_optional_fields`.
- [ ] Cobertura: união(locais[i].boards) == {1..N}, sem overlap, cada boards[] não-vazia.
- [ ] Cada local precisa de `slug` (kebab-case), `tipo`, `paleta`, `ancoras_visuais` (lista 3-5 strings), `hora_do_dia`.
- [ ] N derivado: `n_clips = floor(duration_s/15)` (mesma fórmula de `calculate_pipeline`).
- [ ] ABORT 0.12-0.13 messages.
- [ ] Run pytest; commit `feat(ugc): briefing aceita locais[] opcional com ranges disjuntos`.

### Task A2: Aceitar `boards_overrides[K].extra_refs[]` opcional

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/briefing.py`
- Test: `.claude/skills/douravita-ugc/scripts/tests/test_briefing_overrides.py`

- [ ] Write test: (a) overrides ausente OK (b) override com extra_ref válido OK (c) cap 2 extras por board (d) role inválido aborta (e) path inexistente aborta (mock_mode skip).
- [ ] Validar em `_validate_v2_optional_fields`. Cap 2 extras por board (gpt-image-2/edit cap 4 minus char+product).
- [ ] Roles válidos: `{object, style, environment}`.
- [ ] Resolver `path` relativo ao briefing.yaml; checar existência (skip se mock_mode).
- [ ] ABORT 0.15-0.16.
- [ ] Run pytest; commit `feat(ugc): briefing aceita boards_overrides[K].extra_refs opcional`.

### Task A3: Estender `clip_mode` enum

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/briefing.py`
- Test: `.claude/skills/douravita-ugc/scripts/tests/test_briefing_clip_mode.py`

- [ ] Write test: cadenced OK (legacy), continuous OK (alias), tracking_shot OK (new), foo aborta.
- [ ] Em `validate_briefing`, aceitar enum `{cadenced, continuous, tracking_shot}`. Default ausente → `cadenced`.
- [ ] Helper `resolve_clip_mode(briefing) -> Literal["cadenced", "tracking_shot"]` — mapeia `continuous` → `cadenced` (alias).
- [ ] Run pytest; commit `feat(ugc): clip_mode aceita continuous (alias) + tracking_shot`.

## Phase B — State (state.py)

### Task B1: Adicionar `extra_refs` dict + setter

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/state.py`
- Test: `.claude/skills/douravita-ugc/scripts/tests/test_state_extra_refs.py`

- [ ] Test: set_extra_ref(name, local_path, public_url) popula state["extra_refs"][name]; get_extra_ref_url(name) retorna URL.
- [ ] Implementar `set_extra_ref(name, local_path, public_url)` + `get_extra_ref_url(name)` em PipelineState.
- [ ] Default `state["extra_refs"] = {}` em `_default_state()`.
- [ ] Commit `feat(ugc): state suporta extra_refs (multi-ref para boards/clips)`.

### Task B2: `local_slug` em monologue chunks + boards; `warnings[]`

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/state.py`
- Test: `.claude/skills/douravita-ugc/scripts/tests/test_state_local_slug.py`

- [ ] Test: set_board com local_slug + extra_ref_names + is_transition_board popula corretamente. log_warning popula state["warnings"][].
- [ ] Estender `set_board()` para aceitar `local_slug`, `extra_ref_names`, `is_transition_board` opcionais.
- [ ] Estender `set_clip()` para aceitar `endpoint_used` opcional.
- [ ] Implementar `log_warning(phase, item_id, code, message)`.
- [ ] Default `state["warnings"] = []`.
- [ ] Commit `feat(ugc): state — local_slug + warnings[] + endpoint_used`.

## Phase C — Helpers (_prompts.py)

### Task C1: `local_for_board()` helper

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/steps/_prompts.py`
- Test: `.claude/skills/douravita-ugc/scripts/tests/test_local_for_board.py`

- [ ] Test: (a) briefing com locais[] → retorna o local cujo boards contém K (b) briefing sem locais[] → retorna shape compatible com legacy `local` (c) K fora de [1..N] aborta.
- [ ] Implementar `local_for_board(briefing, board_idx, n_clips) -> dict`. Retorna dict com `slug, tipo, paleta, ancoras_visuais, hora_do_dia`.
- [ ] Se briefing tem `locais[]`, varre e acha o local cujo `boards[]` contém K.
- [ ] Senão, retorna `briefing["local"]` com `slug = "default"` injetado.
- [ ] Implementar `is_transition_board(briefing, board_idx, n_clips) -> bool`. True se K é último board do local A E K+1 está em local B != A.
- [ ] Implementar `next_local_for_board(briefing, K, n_clips) -> dict | None`. Para o prompt da transição.
- [ ] Commit `feat(ugc): _prompts — local_for_board + is_transition_board helpers`.

## Phase D — Pipeline steps

### Task D1: `product.py` — upload `extra_refs`

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/steps/product.py`

- [ ] No final do `run(briefing, state, ...)`, iterar todos os `extra_refs` únicos (deduped por path).
- [ ] Para cada, mock ou catbox.upload_file → state.set_extra_ref(name, local_path, public_url).
- [ ] Log com count.
- [ ] Commit `feat(ugc): product step também sobe extra_refs (multi-ref pool)`.

### Task D2: `monologue.py` — `local_slug` per chunk

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/steps/monologue.py`

- [ ] Após gerar chunks, orquestrador (não LLM) preenche `chunk[i]["local_slug"]` = `local_for_board(briefing, i+1, n).slug`.
- [ ] Pular se briefing sem `locais[]` (legacy).
- [ ] Não tocar `validate_monologue` (mantém v1; multi-local é metadata extra).
- [ ] Commit `feat(ugc): monologue chunks ganham local_slug determinístico`.

### Task D3: `boards.py` — extras + local_for_board

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/steps/boards.py`

- [ ] Em `build_board_image_refs(state, K)`: após char+product, iterar `briefing["boards_overrides"][K]["extra_refs"]` e adicionar `state.get_extra_ref_url(name)`. Assert cap 4.
- [ ] No prompt builder: usar `local_for_board(briefing, K, n)` para `{setting_*}`. Adicionar linha condicional pra transition_board e pra extras.
- [ ] Salvar `local_slug + extra_ref_names + is_transition_board` no `state.set_board(...)`.
- [ ] Commit `feat(ugc): boards usa local_for_board + extra_refs no gpt-image-2/edit`.

### Task D4: `clips.py` — clip_mode selector + multi-ref dispatch

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/steps/clips.py`

- [ ] Refatorar `_build_clip_template_vars` para selecionar template por `resolve_clip_mode(briefing)`. `cadenced` (alias `continuous`) → caminho atual. `tracking_shot` → novo `_build_tracking_vars`.
- [ ] `_build_tracking_vars`: 1 slot (slot1 só), camera_motion forçado "smooth handheld tracking shot, camera follows subject", spatial_continuity placeholder novo (cross-local ou same-local).
- [ ] Em `_process_one_clip`: se há `extras = state.get_extra_refs_for_board(K)`, chamar `wavespeed.submit_reference_video(...)`; senão `submit_video(...)` (atual).
- [ ] Se `submit_reference_video` falha com 4xx persistente → catch + fallback automático pra `submit_video(image=board_url, ...)` + `state.log_warning("clips", K, "multiref_fallback", ...)`.
- [ ] Salvar `endpoint_used` no `state.set_clip(...)`.
- [ ] Commit `feat(ugc): clips selector + multi-ref dispatch + fallback`.

### Task D5: `seedance_lint.py` — aceitar tracking_shot

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/lint/seedance_lint.py`

- [ ] Adicionar variante de regex/heurística que aceita prompts sem marcador "Hard cut to.": tracking_shot é 1-slot único.
- [ ] Função `lint_prompt(prompt, clip_mode)`: se `tracking_shot`, valida ausência de hard cuts ao invés de presença.
- [ ] Commit `chore(ugc): lint aceita tracking_shot mode`.

## Phase E — API client

### Task E1: `wavespeed.py` — `submit_reference_video`

**Files:**
- Modify: `.claude/skills/douravita-ugc/scripts/api/wavespeed.py`
- Modify: `.claude/skills/douravita-ugc/scripts/api/mock.py`

- [ ] Adicionar `bytedance/seedance-2.0/reference-to-video` ao `_VALID_VARIANTS`.
- [ ] Implementar `submit_reference_video(first_frame_url, reference_images, prompt, duration, ...)`. Payload otimista flat: `{prompt, image: first_frame_url, reference_images: [...], duration, ...}`.
- [ ] Endpoint: `https://api.wavespeed.ai/api/v3/bytedance/seedance-2.0/reference-to-video`.
- [ ] Validar `1 <= len(reference_images) <= 3`.
- [ ] Polling reusa `poll(pred_id)`.
- [ ] Mock equivalente em `api/mock.py`.
- [ ] Commit `feat(ugc): wavespeed.submit_reference_video (multi-ref Seedance)`.

## Phase F — Templates & docs

### Task F1: `clips.md` v4.0 — variante tracking_shot

**Files:**
- Modify: `.claude/skills/douravita-ugc/references/prompts/clips.md`

- [ ] Bumpar header pra v4.0.
- [ ] Adicionar seção `## Variant: tracking_shot` com template novo (1 slot, camera handheld follow, spatial_continuity placeholder).
- [ ] Manter `## Variant: continuous` (renomeado de cadenced) intacto.
- [ ] Adicionar §"Bloco condicional para refs extras" — quando clip recebe extras, prompt menciona objetos por nome.
- [ ] Commit `docs(ugc): clips.md v4.0 — tracking_shot variant + extras block`.

### Task F2: `boards.md` v4.0 — extras + transição

**Files:**
- Modify: `.claude/skills/douravita-ugc/references/prompts/boards.md`

- [ ] Bumpar header pra v4.0.
- [ ] Adicionar bloco condicional `{transition_line}` que aparece quando board é de transição.
- [ ] Adicionar bloco condicional `{extras_mention}` quando há extra_refs.
- [ ] Commit `docs(ugc): boards.md v4.0 — transition + extras blocks`.

### Task F3: `decisions.md` — Decisions 12-14 + patches

**Files:**
- Modify: `.claude/skills/douravita-ugc/references/specs/decisions.md`

- [ ] Adicionar Decisão 12 (multi-local additive), 13 (clip_mode enum), 14 (multi-ref ladder + fallback).
- [ ] Patch Decisão 3: adicionar `Local` e `Extra Ref` ao glossário.
- [ ] Patch Decisão 6: extra_refs sobem pra catbox na etapa 2 também.
- [ ] Commit `docs(ugc): decisions.md — Decisions 12-14 + patches 3 & 6`.

### Task F4: `briefing-schema.yaml` — documentar novos campos

**Files:**
- Modify: `.claude/skills/douravita-ugc/references/specs/briefing-schema.yaml`

- [ ] Adicionar `locais[]` (opcional) com docs por campo.
- [ ] Adicionar `boards_overrides{K}` (opcional).
- [ ] Atualizar `camera_strategy.clip_mode` enum.
- [ ] Adicionar regras 12-16 na seção de validation.
- [ ] Commit `docs(ugc): briefing-schema.yaml — locais[] + boards_overrides + clip_mode v2`.

## Phase G — Smoke MOCK

### Task G1: Criar briefing `dona-rosa-leitao-feijoada.yaml`

**Files:**
- Create: `.claude/skills/douravita-ugc/briefings/dona-rosa-leitao-feijoada.yaml`

- [ ] Multi-local: chacara_externa (boards 1-4) + cozinha_rustica (boards 5-9).
- [ ] duration_s: 146 → N=9 clips.
- [ ] clip_mode: tracking_shot.
- [ ] boards_overrides: boards 1-5 com extra_ref leitão. (Cap = 2 extras OK; só 1 extra aqui.)
- [ ] brief: testemunho sarcopenia 15 anos atrás → creatina resolveu.
- [ ] produto: Creatina Douravita usando creatina-frente.jpg.
- [ ] Commit `feat(ugc): briefing dona-rosa-leitao-feijoada (146s, multi-local + tracking_shot + leitão ref)`.

### Task G2: Placeholder leitão ref

**Files:**
- Create: `.claude/skills/douravita-ugc/briefings/assets/leitao-cru.jpg` (placeholder PNG ou copy de creatina-frente.jpg só pro MOCK passar)

- [ ] Copiar creatina-frente.jpg → leitao-cru.jpg pro smoke MOCK rodar (arquivo precisa existir). Ian troca antes do REAL.
- [ ] Commit `chore(ugc): placeholder leitao-cru.jpg para smoke MOCK rodar`.

### Task G3: Run MOCK smoke end-to-end

- [ ] `cd .claude/skills/douravita-ugc && MOCK_MODE=true python scripts/skill.py --briefing briefings/dona-rosa-leitao-feijoada.yaml --output /tmp/smoke-v2-leitao --state /tmp/smoke-v2-leitao/state.json`
- [ ] Verificar state.json final: boards 1-5 com `extra_ref_names: ["leitao"]`, boards com `local_slug` ("chacara_externa" ou "cozinha_rustica"), board 4 com `is_transition_board: true`, clips com `endpoint_used: "reference-to-video"` quando tem extras.
- [ ] Verificar warnings[] vazio (mock multiref não falha).
- [ ] Commit `chore(ugc): MOCK smoke v2 leitão validado — state.json correto`.

## Self-review (auditoria pós-execução)

- [ ] Spec coverage: cada item do spec REVISED tem task? sim.
- [ ] Placeholder scan: nada de TBD/TODO no código produzido.
- [ ] Type consistency: `local_slug` (str), `extra_ref_names` (list[str]), `is_transition_board` (bool), `endpoint_used` (str enum).
- [ ] v1 backward compat: nenhum briefing v1 atual quebrou (test_briefing_v2.py::test_v1_briefing_still_accepted continua passando).

## Riscos pendentes (não resolvidos por este plano)

- Endpoint Wavespeed `reference-to-video` não validado em REAL. Fallback automático cobre — pior caso, smoke real do leitão roda sem refs extras nos clips (i2v puro). Ian valida quando rodar real.
- Custo multi-ref desconhecido; budget guard genérico previne explosão.
- `tracking_shot` lip-sync não testado em REAL — só MOCK.

## Pós-plan

Próximos passos quando Ian acordar:
1. Revisar diffs/commits em `ugc/dynamic-prompts`.
2. Conferir smoke MOCK passou.
3. Trocar `briefings/assets/leitao-cru.jpg` por foto real do leitão.
4. Decidir: rodar smoke MOCK próprio? ou pular direto pro REAL (~$2.50)?
5. Se REAL: monitorar primeiro clip pra ver se endpoint multi-ref responde. Se 4xx, fallback dispara automaticamente.
