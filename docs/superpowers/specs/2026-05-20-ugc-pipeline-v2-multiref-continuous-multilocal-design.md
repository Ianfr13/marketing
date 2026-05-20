# UGC Pipeline v2 — Multi-local + Multi-ref + Clip Modes

**Data:** 2026-05-20
**Autor:** Brainstorming session com Ian
**Status:** Design aprovado — REVISED para modo additive
**Origem:** Pedido de vídeo de 146s da dona Rosa cortando leitão na chácara + cozinha.
**Skill afetada:** `.claude/skills/douravita-ugc/`

---

## REVISION 2026-05-20 — Modo additive (opção α)

Descoberta pós-brainstorm: o codebase **já implementa `briefing_version: 2` em modo additive** (campos opcionais `cenas_chave`, `voz_notes`, `seedance_model`, etc — ver `briefing.py::_validate_v2_optional_fields` e `tests/test_briefing_v2.py`). Ian aprovou manter spec **additive** ao invés de breaking.

**Deltas ao spec original:**

| Item | Original (breaking) | REVISED (additive) |
|---|---|---|
| `briefing_version` | bump pra 3 / breaking em v1 | **fica em 2**; v1 continua aceito (sem locais[]) |
| `locais[]` | obrigatório | **opcional**; se ausente, fallback pra `local` (single). Se presente, valida cobertura disjunta. |
| `clip_mode` enum | `{continuous, tracking_shot}` (cadenced morto) | `{cadenced, continuous, tracking_shot}` — **`continuous` é alias de `cadenced`** (mesmo template v3.2 atual). `tracking_shot` é novo. |
| `boards_overrides` | opcional já | igual — opcional |
| Migration script | `migrate_v1_to_v2.py` obrigatório | **dropado** — não é mais necessário |
| ABORT 0.17 (v1 detected) | abort | **removido** — v1 segue rodando |
| `local_slug` em chunks/boards/state | sempre populado | populado apenas se `locais[]` presente; senão omitido (legacy path) |
| State backwards-compat | quebra v1 | preserva — campos novos opcionais no state também |

Todo o restante do spec (data flow, API client, prompt assembly, state additions, testing) permanece — mas aplicado **só quando os campos novos estão presentes**. Quando ausentes, pipeline roda caminho legacy sem mudança de comportamento.

---

## 1. Objetivo

Extender o pipeline UGC v1 com 4 capacidades genéricas:

1. **Multi-local** — N locais por vídeo, com ranges disjuntos de boards por local.
2. **Clip modes oficiais** — `continuous` (rename de cadenced v3.2) + `tracking_shot` (novo, plano-sequência).
3. **Multi-ref Seedance** — clip pode receber até 3 refs (board + 2 extras) via endpoint `reference-to-video`.
4. **Multi-ref boards** — `gpt-image-2/edit` aceita até 4 refs (char + product + 2 extras pra props).

Capacidade genérica, schema breaking (`briefing_version: 2`), cleanup de nomenclatura legacy.

## 2. Briefing schema v2

`briefing_version: 2`. Mudanças vs v1:

- `local` (objeto único) → `locais` (lista de N objetos, cada um com `slug`, `tipo`, `paleta`, `ancoras_visuais`, `hora_do_dia`, `boards: [K,...]`).
- `camera_strategy.clip_mode` enum: `{continuous, tracking_shot}` (era só `cadenced`).
- Novo opcional `boards_overrides: {K: {extra_refs: [{path, role, name}]}}`.

**Validações novas** (somam às 11 v1):

| # | Regra | Mensagem ABORT |
|---|---|---|
| 12 | `locais[]` não-vazio, cada `boards[]` ⊆ `[1..N]` | `[ABORT 0.12] locais[].boards inválido` |
| 13 | União de `locais[*].boards[]` == `[1..N]`, sem overlap | `[ABORT 0.13] cobertura de locais não-disjunta ou incompleta` |
| 14 | `clip_mode ∈ {continuous, tracking_shot}` | `[ABORT 0.14] clip_mode inválido: 'cadenced' é v1 legacy; rode migrate script` |
| 15 | `boards_overrides[K].extra_refs[]` máx 2 itens | `[ABORT 0.15] extra_refs[K] excede cap de 2 (cap=4 menos char+product)` |
| 16 | `extra_refs[*].path` existe + `role ∈ {object,style,environment}` + `name` é slug | `[ABORT 0.16] extra_ref inválido em boards_overrides[K]` |
| 17 | Se v1 detectado (`briefing_version: 1` ou `local:` presente) | `[ABORT 0.17] schema v1 detectado; rode scripts/migrate_briefing_v1_to_v2.py` |

**Script de migração:** `scripts/migrate_briefing_v1_to_v2.py` converte os 3 briefings v1 existentes (`example-cristina-creatina.yaml`, `smoke-60s-frango.yaml`, `smoke-60s-v3.yaml`). Roda 1 vez no momento da release.

## 3. Data flow nas 10 etapas

| Etapa | Mudança |
|---|---|
| 0. Briefing load | Valida v2 schema + resolve `extra_refs[].path` |
| 2. Upload assets | Sobe `extra_refs` (deduped por path) → `state.extra_refs[name]` |
| 4. Monologue | Orquestrador injeta `local_slug` por chunk (determinístico, segue Decisão 2). `validate_monologue()` ganha Check 7. |
| 5. Band coverage | Roda **por local** separadamente. Mensagem de abort cita slug do local violador. |
| 6. Boards | Refs = `[char, product, *extras]` cap 4. Prompt usa `local_for_board(K)`. Linha condicional pra board de transição. |
| 7. Clip cadence/prompt | Template selector por `clip_mode`. `tracking_shot` usa 1 slot só, força camera handheld. |
| 8. Clips | Endpoint condicional: i2v single-ref se `extra_refs[K]` vazio; `reference-to-video` multi-ref senão. Fallback automático i2v se 4xx. |

Etapas 1, 3, 9 inalteradas.

## 4. API client (`scripts/api/wavespeed.py`)

Nova função:

```python
def submit_reference_video(
    *,
    prompt: str,
    first_frame_url: str,
    reference_images: list[str],   # 1-2 URLs catbox
    duration: int = 8,
    aspect_ratio: str = "9:16",
    resolution: str = "720p",
    generate_audio: bool = True,
    model_variant: str = "bytedance/seedance-2.0/reference-to-video",
) -> str:
    """Multi-ref endpoint. board K = first_frame; refs extras = reference_image."""
```

**Endpoint hipotético** (validar na implementação):
`POST https://api.wavespeed.ai/api/v3/bytedance/seedance-2.0/reference-to-video`

**Estratégia de payload** (otimista, 2 formatos):

1. Tentar formato flat: `{prompt, image, reference_images: [...], duration, ...}`.
2. Se 4xx, tentar formato `content[]` com roles: `{content: [{type, role, image_url}], ...}`.
3. Smoke real com 1 chamada antes de orquestrar em loop.

**Fallback**: se endpoint não existe / 404 / persistente 4xx → cair pra `submit_video()` single-ref usando só o board; logar warning `multiref_fallback` em `state.warnings[]`; refs extras ignoradas no clip.

**Custo**: registra `cost_usd: "unknown"` até confirmar pricing. `external_guard.py` mantém hard cap genérico por provider.

## 5. Prompt assembly (`boards.py` + `clips.py` + `_prompts.py`)

### `boards.py`

`build_board_image_refs(state, K)`:
```
refs = [character_url]
if product_url: refs.append(product_url)
for ref in briefing.boards_overrides[K].extra_refs:
    refs.append(state.extra_refs[ref.name].public_url)
assert 1 <= len(refs) <= 4
```

Helper novo `_prompts.local_for_board(briefing, K) -> dict` retorna o `locais[i]` cujo `boards[]` contém K.

Template de board K usa `local_for_board(K)` pra setting (tipo/paleta/âncoras/hora). Linhas condicionais:
- Transition board: `"Subject begins to move toward {next_local.tipo}; threshold visible."`
- Com extras: `"Subject is holding {extra.name} (see IMAGE3)."`

### `clips.py`

Selector novo em `_build_clip_template_vars()`:

```python
if clip_mode == "continuous":
    return _build_continuous_vars(...)    # atual, rename
elif clip_mode == "tracking_shot":
    return _build_tracking_vars(...)      # NOVO
```

`_build_tracking_vars()`:
- 1 slot só (`slot1` de `camera_table.get_slot(arc_role, 1)`).
- `camera_motion` forçado pra `"smooth handheld tracking shot, camera follows subject"`.
- Novo placeholder `{spatial_continuity}`:
  - Cross-local: `"Camera follows subject from {local_K.tipo} into {local_next.tipo}, smooth walk"`.
  - Same-local: `"Camera follows subject within {local.tipo}, fluid movement"`.
- Slot2 placeholders ficam strings vazias.

`_process_one_clip()`:

```python
extras = state.get_extra_refs_for_board(K)
if not extras:
    gid = wavespeed.submit_video(image=board_url, prompt=..., ...)
else:
    gid = wavespeed.submit_reference_video(
        first_frame_url=board_url, reference_images=extras, prompt=..., ...
    )
```

### Templates

`references/prompts/clips.md` bump pra v4.0: 2 variantes (continuous + tracking_shot).
`references/prompts/boards.md` bump pra v4.0: bloco condicional pra extras + transição.

## 6. Decisions.md updates

**Decisão 12** — Multi-local schema com ranges disjuntos.
**Decisão 13** — `clip_mode` enum oficial (continuous + tracking_shot).
**Decisão 14** — Multi-ref ladder e fallback. `extra_refs[K]` cap **2** (limitado pelo gpt-image-2/edit cap 4 — char + product + 2 extras). O mesmo pool de extras alimenta os dois layers: gpt-image-2/edit (board PNG) e Seedance reference-to-video (clip MP4). Seedance aceitaria mais, mas o board é o gargalo. Endpoint multi-ref otimista — fallback automático i2v single-ref se 4xx.

**Patch Decisão 3** (glossário): adicionar `Local` e `Extra Ref` (ativos). Atualizar "1 board = 1 clip" → "1 board = 1 PNG; 1 clip = 1 MP4 com 1-3 refs".

**Patch Decisão 6** (catbox): extra_refs também sobem pra catbox na etapa 2, deduped por path.

## 7. State schema (additions à Decisão 10)

```json
{
  "briefing": { /* snapshot v2 — ABORT 0.7 se mudar */ },
  "extra_refs": { "leitao": {"local_path", "public_url", "uploaded_at"} },
  "monologue.chunks[K]": { ..., "local_slug": "chacara_externa" },
  "boards.K": { ..., "local_slug", "extra_ref_names": [], "is_transition_board": bool },
  "clips.K": { ..., "endpoint_used": "image-to-video|reference-to-video|image-to-video (fallback)" },
  "warnings": [{"phase","item_id","code","message","ts"}]
}
```

State v1 incompatível (sem `briefing`/`extra_refs`/`local_slug`). `--resume` em state v1 aborta com mensagem clara.

## 8. Testing strategy

**Unit tests (zero custo):**
- `test_briefing_v2_schema.py` — 6 validações novas (12-17).
- `test_local_for_board.py` — helper com vários layouts.
- `test_validate_monologue_check7.py` — chunk sem `local_slug` falha.
- `test_band_coverage_per_local.py` — abort cita slug do local.
- `test_build_board_image_refs.py` — cap 4 refs, ordem correta.
- `test_tracking_shot_template_vars.py` — sem slot2.
- `test_migrate_v1_to_v2.py` — converte 3 briefings existentes sem perda.
- `test_state_v1_incompat.py` — resume em state v1 aborta.

**Smoke MOCK** (zero custo, obrigatório antes de real):
- `briefings/smoke-v2-leitao-feijoada.yaml` end-to-end com `MOCK_MODE=true`. Confirma schema, upload extras, monologue local_slug, boards prompt, clips endpoint selector, state v2.

**Smoke REAL minimal** (~$5):
- 1 vídeo 30s (2 boards, 2 clips), 2 locais, 1 extra_ref. Valida endpoint Seedance multi-ref real. Ajusta payload se fallback dispara.

**Out of scope de testes:**
- Conteúdo subjetivo dos prompts (não dá pra testar).
- Qualidade audiovisual do MP4 final (review manual).

## 9. Migration path

1. Implementar tudo em branch `ugc/dynamic-prompts` (atual).
2. Rodar `scripts/migrate_briefing_v1_to_v2.py` nos 3 briefings v1 existentes → commit das versões v2.
3. Smoke MOCK passa.
4. Smoke REAL minimal passa (ou ajusta endpoint).
5. Criar briefing `briefings/dona-rosa-leitao-feijoada.yaml` v2 (146s, multi-local, tracking_shot, extra_ref leitão).
6. Rodar real ~$2.50.

## 10. Riscos conhecidos

| Risco | Mitigação |
|---|---|
| Endpoint Wavespeed multi-ref não existe | Fallback automático pra i2v single-ref; pipeline completa sem refs extras. |
| Payload Seedance multi-ref difere dos 2 formatos testados | Smoke real de 1 clip antes de orquestrar em loop. |
| `tracking_shot` quebra lip-sync (camera muito agressiva) | Smoke real específico de tracking_shot antes de produção. |
| Custo multi-ref desconhecido | Hard cap genérico do `external_guard.py` previne explosão. |
| Transição entre locais visualmente inconsistente | `prev_board_ref=off` continua off; transição vem de prompt + face ref + tracking_shot smooth follow. |

## 11. Não-objetivos (v2 não faz)

- Modo `cadenced` com hard cuts internos (morto desde v3.1).
- Refs audio/video pro Seedance (`reference_audio`, `reference_video`) — só `reference_image`.
- Multi-local com narrative non-linear (flashback, paralelo) — só sequência linear A→B→C.
- Refs cross-clip (ex: clip 5 reusar ref do clip 3 sem declarar) — cada board declara suas próprias.
- Endpoint Seedance Pro 2K — fica em 720p.
- Migration de state v1 — só rodar pipelines novos.

---

*Spec aprovado para writing-plans phase.*
