# Pipeline Flow — Contrato Operacional Etapa a Etapa

**Propósito:** documentação canônica de cada etapa do pipeline UGC novo
(pós-`briefing.yaml`, pós-`camera-table.yaml`, pós-`clip_mode=cadenced`).
Single source of truth para INPUT, OUTPUT, VALIDAÇÃO-QUE-ABORTA, CUSTO e
GATE de cada uma das 10 etapas (0..9).

Quando outro doc conflitar com este aqui, este vence.

Refs cruzadas:
- `references/specs/decisions.md` — decisões 1..11
- `references/specs/contracts.md` — schemas IO
- `references/specs/briefing-schema.yaml` — schema do briefing
- `references/specs/camera-table.yaml` — cadência canônica
- `references/specs/ffmpeg-contracts.md` — montagem
- `references/orchestrator-spec.md` — skeleton skill.py
- `references/pipeline-overview.md` — overview narrativo

---

## Diagrama de flow

```
[0] briefing.yaml ──► [1] budget guard ──► [2] upload produto ──► [3] character
                                                                      │
                                                                      ▼
[9] download+montage+SRT ◄── [8] clips Seedance ◄── [7] clip cadence ◄── [6] boards
                                                                      ▲
                                                                      │
                                          [5] band coverage ◄── [4] monologue+arc_roles
```

---

## Tabela compacta

| # | Etapa | Input | Output | Aborta se | Custo |
|---|---|---|---|---|---|
| 0 | Briefing load+validate | path `briefing.yaml` | dict validado + `state.briefing` | schema inválido, assets ausentes, valores fora de range | $0 |
| 1 | Budget guard | duration + camera_strategy | `ExternalGuard` armado | custo estimado > hard cap | $0 |
| 2 | Upload produto | `briefing.produto.imagem` | `state.product.public_url` | arquivo inexistente, upload falha | $0 |
| 3 | Character (gpt-image-2) | `briefing.personagem` | `state.character.{png, public_url}` | 0 candidatos OK | ~$0.20–$0.30 (3 candidatos × ~$0.10) |
| 4 | Monologue + arc_roles | `briefing.video.brief`, `duration_s`, N | `state.monologue.chunks[]` com 3 cuts | `validate_monologue` 6 checks + cuts-sum-check, após 1 retry | ~$0.05 |
| 5 | Band coverage check | `chunks[].arc_role` | `state.bands_distribution` | `enforce` E N>=3 E não cobre TIGHT+MID+WIDE | $0 |
| 6 | Boards (gpt-image-2/edit) | char+prod URLs, arc_role, slot1 | `state.boards[k]` | NSFW após 3 tiers OU count!=N | ~$0.10–0.20×N (a confirmar via smoke real) |
| 7 | Clip cadence assembly | boards + camera-table arc_roles + 3 dialogue_cuts | `state.clips[k].prompt` | `seedance_lint.py` falha | $0 |
| 8 | Clips Seedance (Wavespeed) | prompt + board url | `state.clips[k].mp4` | NSFW após 3 tiers OU count!=N | ~$2.70×N fast / ~$3.24×N std |
| 9 | Download + montage + SRT | `clips[k].url` | `output/final.mp4` + `output/subs.srt` | ffprobe falha OU final ausente | $0 |

---

## Detalhe por etapa

### 0. Briefing load + validate

**INPUT**
- `--briefing path/to/briefing.yaml` (única CLI primária v1; substitui `--product/--duration/--brief` legados).
- Schema canônico: `references/specs/briefing-schema.yaml`.

**OUTPUT**
- `briefing: dict` validado em memória.
- `state.briefing` (cópia integral salva no `pipeline_state.json` — etapa
  0 trava a fundação imutável da run).

**VALIDAÇÃO ABORT**
1. Schema check: TODOS os campos obrigatórios presentes
   (`personagem.age`, `personagem.ethnicity`, `personagem.hair`,
   `personagem.outfit`, `personagem.distinctive_features`,
   `personagem.vibe`,
   `local.tipo`, `local.paleta`, `local.ancoras_visuais`,
   `local.hora_do_dia`,
   `produto.nome`, `produto.formato`, `produto.imagem`,
   `video.duration_s`, `video.brief`, `video.language`,
   `camera_strategy.clip_mode`, `camera_strategy.band_coverage`,
   `camera_strategy.prev_board_ref`).
2. `produto.imagem` resolve para arquivo existente em disco.
3. `personagem.age` ∈ [18, 99].
4. `video.duration_s` ∈ [15, 220].
5. `camera_strategy.clip_mode == "cadenced"` (único valor permitido v1; `simple` é v2 reservado).
6. `camera_strategy.band_coverage` ∈ {`enforce`, `warn`, `off`}.
7. `camera_strategy.prev_board_ref == "off"` (único valor permitido v1 — anti-aging fix 19/05; `on` é v2 reservado).

**CUSTO** $0.

**GATE** pipeline NÃO inicia sem briefing válido. Zero default invisível:
campo faltando aborta com mensagem listando exatamente quais campos.

**REFS** `briefing-schema.yaml`, Decisão 8 (anti-aging refs).

---

### 1. Budget guard

**INPUT**
- `briefing.video.duration_s` (afeta # de clips e custo Wavespeed).
- `briefing.camera_strategy` (cadenced não muda custo, mas
  variantes futuras podem mudar — guard é configurável).

**OUTPUT**
- Instância `ExternalGuard` com caps por provider
  (Luma: target $2 / hard $5; Wavespeed: target $60 / hard $120).

**VALIDAÇÃO ABORT**
- Custo estimado (`N * $0.115 + N * $3.24`) > hard cap do provider.

**CUSTO** $0.

**REFS** `plugins/nanobanana/skills/generate-ad/lib/external_guard.py`.

---

### 2. Upload produto

**INPUT**
- `briefing.produto.imagem` (path local validado em [0]).

**OUTPUT**
- `state.product.public_url` (catbox.moe — `https://files.catbox.moe/<id>.<ext>`).
- `state.product.local_path`.

**VALIDAÇÃO ABORT**
- Arquivo não existe (já filtrado em [0], rechecado).
- POST catbox retorna status != 200 OU corpo vazio OU corpo não-URL.

**CUSTO** $0 (catbox gratuito; trade-off de exposure pública — Decisão 6).

**REFS** `scripts/api/catbox.py`, Decisão 6.

---

### 3. Character keyframe

**INPUT**
- `briefing.personagem` (age, ethnicity, hair, outfit,
  distinctive_features, vibe).
- Provider: Wavespeed `openai/gpt-image-2/text-to-image` (default v1).
  Luma `uni-1-max` fica como fallback opt-in via `IMAGE_MODEL=lumalabs`.
- **Histórico (smoke 19/05):** Luma `uni-1-max` amplificava detalhes
  etários (manchas/sulcos) — character de 67 saía parecendo 75+.
  Trocamos pra `gpt-image-2` que preserva beleza natural.

**OUTPUT**
- `state.character.png` (local path, baixado imediato).
- `state.character.public_url` (re-uploaded para catbox para reuso como ref).
- `state.character.gen_id`.
- `state.character.provider`.

**VALIDAÇÃO ABORT**
- N=3 candidatos gerados, todos falharam (failed/NSFW) → aborta.
- Resposta sem `output[0].url`.

**CUSTO** ~$0.20/candidato gpt-image-2 (estimativa; a confirmar em smoke).
3 candidatos: ~$0.60.

**GATE** `--only-character` permite parar aqui para review visual.

**REFS** `scripts/steps/character.py`, `references/character-calibration.md`,
`references/prompts/character.md` (template novo + anti-patterns).

---

### 4. Monologue + arc_roles assignment

**INPUT**
- `briefing.video.brief`, `briefing.video.duration_s`.
- `N = floor(duration_s / 15)`.
- `arc_roles[]` calculado por `assign_arc_roles(N)` (Decisão 2).

**OUTPUT**
- `state.monologue.chunks[]`. Cada chunk:
  ```yaml
  arc_role: HOOK
  dialogue_pt_br: "texto completo do clip de 15s"
  dialogue_cut1: "primeiros ~5s"
  dialogue_cut2: "~5s do meio"
  dialogue_cut3: "~5s do final"
  word_count: 17
  ```

**VALIDAÇÃO ABORT**
- `validate_monologue` 6 checks (Decisão 5): word count 10-20/chunk,
  first word rule, banned phrases (ANVISA + AI-giveaway), arc role
  coverage, total words vs duration, single voice PT-BR.
- **NOVO check (cadenced):** para cada chunk, `dialogue_cut1 +
  dialogue_cut2 + dialogue_cut3` deve concatenar (separado por espaço)
  no `dialogue_pt_br` completo, tolerância de pontuação.
- 1 retry com violations como feedback. Segundo fail → aborta.

**CUSTO** ~$0.05 (1 LLM call, +$0.05 se retry).

**REFS** Decisão 2, Decisão 5, `scripts/steps/monologue.py`.

---

### 5. Band coverage check (NOVO)

**INPUT**
- `state.monologue.chunks[].arc_role` (lista de N entradas).
- `camera-table.yaml.arc_roles[role].slot1+slot2+slot3.distance` — agregado
  de TODOS os slots (a regra v2 olha o vídeo completo, não só os keyframes).

**OUTPUT**
- `state.bands_distribution = {distribution: {TIGHT: int, MID: int, WIDE: int}, missing_bands: [...], ok: bool}` — counts agregam N×3 distances (slot1+slot2+slot3 de cada arc_role).

**VALIDAÇÃO ABORT**
- Se `briefing.camera_strategy.band_coverage == "enforce"` E `N >= 2` E o
  conjunto agregado `{TIGHT, MID, WIDE}` não está totalmente coberto → aborta.
- Se `N == 1` (vídeo curto, tipicamente FULL_ARC): regra não aplica. Slot1+slot2+slot3 do FULL_ARC cobre TIGHT+TIGHT+WIDE (sem MID) por design — vídeo de 15s não precisa de MID dedicado.
- Se `warn` → loga warning, segue com `ok=False` no state.
- Se `off` → skip, `ok=True` sempre.

**CUSTO** $0.

**GATE** aborta ANTES de queimar crédito Luma. Decisão arquitetural:
distribuição ruim de bands compromete o vídeo inteiro — vale parar.

**REFS** `camera-table.yaml`, Decisão 10.

---

### 6. Boards (gpt-image-2/edit)

**INPUT** por board k:
- Provider: Wavespeed `openai/gpt-image-2/edit`.
- Refs: `[character_url, product_url?]` (1-4 imagens aceitas pelo
  endpoint). Identidade e continuidade visual vêm 100% das refs.
- `state.character.public_url` (ref obrigatória).
- `state.product.public_url` (ref obrigatória apenas em boards
  product-on-frame; senão omitida).
- `arc_role` (pra resolver cadência via camera-table → slot1).
- `briefing.camera_strategy.prev_board_ref == "off"` → refs sempre apenas
  `[character, product?]`. NUNCA passa board anterior (anti-aging,
  Decisão 8).

**OUTPUT**
- `state.boards[k].public_url`, `local_path`, `gen_id`, `cost_usd`.

**VALIDAÇÃO ABORT**
- NSFW após 3 tiers (Tier 1 SAFE_SUFFIX, Tier 2 simplify, Tier 3 regen
  do char) → aborta com log em `state.nsfw_log`.
- `len(state.boards) != N` ao fim do batch → aborta.
- Resposta sem `output[0].url`.

**CUSTO** ~$0.10–0.20×N (a confirmar via smoke; Luma cobrava
~$0.11×N + $0.003×refs).

**REFS** `scripts/steps/boards.py`, `references/prompts/boards.md`
(template novo curto), Decisão 3, Decisão 8.

---

### 7. Clip cadence assembly (NOVO)

**INPUT**
- `state.boards[k].public_url`.
- `camera-table.yaml.arc_roles[arc_role]` — slot1, slot2, slot3
  COMPLETOS (POV, distance, framing, action por slot).
- `state.monologue.chunks[k]` — 3 dialogue_cuts.

**OUTPUT**
- `state.clips[k].prompt` — string montada com 3 cuts internos e
  marcador literal `Hard cut to.` entre cut1→cut2 e cut2→cut3.
  Formato canônico em `references/prompts/clips.md`.

**VALIDAÇÃO ABORT**
- `scripts/lint/seedance_lint.py` falha (verifica: presença dos 3
  blocos slot1/slot2/slot3, frase âncora `She speaks in Portuguese
  with a warm Brazilian accent:`, ausência de banned phrases, total
  ~15s, sem on-screen text/subtitles).

**CUSTO** $0 (apenas string assembly).

**REFS** `camera-table.yaml`, `references/prompts/clips.md`,
`scripts/lint/seedance_lint.py`.

---

### 8. Clips Seedance (Wavespeed 2.0 fast)

**INPUT**
- `state.clips[k].prompt`.
- `state.boards[k].public_url` (campo `image`).
- `duration` do clip (default 15s; último clip pode ser <15s para
  fechar duration exata).
- `aspect_ratio: 9:16`, `resolution: 720p`, `generate_audio: true`.

**OUTPUT**
- `state.clips[k].url` (URL Wavespeed efêmera — baixar imediato).
- `state.clips[k].gen_id`, `cost_usd`, `provider: wavespeed`.

**VALIDAÇÃO ABORT**
- NSFW após 3 tiers (Tier 1 SAFE_CLIP_SUFFIX, Tier 2 regen board com
  pose simplificada + re-submit clip, Tier 3 fail).
- `len(state.clips) != N` ao fim → aborta.

**CUSTO** ~$2.70/clip × N (fast, default Decisão 7) OU ~$3.24/clip × N
(standard). Ex.: N=15 fast → $40.50.

**REFS** `scripts/steps/clips.py`, Decisão 7, Decisão 9.

---

### 9. Download + montage + SRT

**INPUT**
- `state.clips[k].url` (todos os N).

**OUTPUT**
- `output/clip_k.mp4` para cada k.
- `output/final.mp4` (concat ffmpeg `-c copy`).
- `output/subs.srt` (Whisper ou estimado dos `dialogue_pt_br`).

**VALIDAÇÃO ABORT**
- `ffprobe` falha em qualquer `clip_k.mp4` (corrupted/missing
  audio/duration off).
- `output/final.mp4` não gerado (concat retornou non-zero).

**CUSTO** $0.

**REFS** `scripts/steps/montage.py`, `references/specs/ffmpeg-contracts.md`.

---

## Estados de retomada

`pipeline_state.json` reflete cada etapa via `last_completed_step`:

| Após etapa | `last_completed_step` | Campos populados |
|---|---|---|
| 0 | `briefing` | `briefing` (snapshot completo) |
| 1 | `budget_guard` | `budget.{caps_by_provider, estimated_total}` |
| 2 | `product` | `product.{local_path, public_url}` |
| 3 | `character` | `character.{gen_id, url, provider, cost_usd}` |
| 4 | `monologue` | `monologue.{chunks, arc_roles, validated_at}` |
| 5 | `band_coverage` | `bands_distribution` |
| 6 | `boards` | `boards[1..N]` completo |
| 7 | `clip_prompts` | `clips[k].prompt` para todos os k |
| 8 | `clips` | `clips[k].{url, gen_id, cost_usd}` |
| 9 | `final` | `final_video.{path, duration_s}`, `srt.path` |

Resume regra: `--resume` lê `last_completed_step` e pula até a próxima.
Etapas 0 e 1 sempre re-rodam (validação barata, garante consistência se
briefing.yaml mudou entre runs — mas se mudou, aborta com diff).

---

## Mensagens de abort canônicas

Texto exato impresso por cada validação (grep-friendly):

```
[ABORT 0.1] briefing schema invalid: missing required fields: <list>
[ABORT 0.2] briefing.produto.imagem not found: <path>
[ABORT 0.3] briefing.video.duration_s=<n> out of range [15, 220]
[ABORT 0.4] briefing.camera_strategy.clip_mode='<v>' must be 'cadenced' (v1 only; 'simple' reserved v2)
[ABORT 0.5] briefing.camera_strategy.band_coverage='<v>' not in {enforce, warn, off}
[ABORT 0.6] briefing.camera_strategy.prev_board_ref='<v>' must be 'off' (v1 only; 'on' reserved v2)
[ABORT 0.7] briefing changed since previous run — refusing resume

[ABORT 1.1] estimated cost $<x> exceeds hard cap $<y> for provider <p>

[ABORT 2.1] product upload failed: catbox returned status=<s> body=<b>

[ABORT 3.1] character generation failed: 3 candidates, 0 successful
[ABORT 3.2] character response missing output[0].url (gen_id=<id>)

[ABORT 4.1] validate_monologue failed after 1 retry: <violations>
[ABORT 4.2] cuts-sum-check failed for chunk <k>: dialogue_cut1+2+3 != dialogue_pt_br

[ABORT 5.1] band_coverage=enforce: bands distribution {T:<a>,M:<b>,W:<c>} missing required bands for N=<n>

[ABORT 6.1] board <k> NSFW after 3 tiers — see state.nsfw_log
[ABORT 6.2] board count mismatch: expected <N>, got <m>
[ABORT 6.3] board <k> response missing output[0].url

[ABORT 7.1] seedance_lint failed for clip <k>: <reasons>

[ABORT 8.1] clip <k> NSFW after 3 tiers — see state.nsfw_log
[ABORT 8.2] clip count mismatch: expected <N>, got <m>

[ABORT 9.1] ffprobe failed for clip_<k>.mp4: <details>
[ABORT 9.2] final.mp4 not generated: ffmpeg exit=<code>
```

> **Nota providers (smoke 19/05):** mensagens `[ABORT 3.X]` e `[ABORT 6.X]`
> agora vêm de respostas Wavespeed (gpt-image-2), não mais Luma. O texto
> de cada abort não muda — apenas a origem da falha.

---

## Custos por duração

Cadenced NÃO altera custo de clip — Wavespeed cobra por DURAÇÃO, não
por # de cortes internos. Tabela com `seedance-2.0-fast` (default
calibração — Decisão 7) e `standard` lado a lado.

Números de `gpt-image-2/edit` abaixo são **estimados — confirmar via
smoke real**. Antes (Luma `uni-1-max`): boards $0.11×N + $0.003×refs.

| Duração | N | gpt-image-2/edit (boards, est.) | WS fast (clips) | WS std (clips) | **Total fast** | **Total std** |
|---|---|---|---|---|---|---|
| 15s  | 1  | $0.15 + $0.60 char (est.) | $2.70  | $3.24  | **~$3.45**  | **~$3.99**  |
| 30s  | 2  | $0.30 + $0.60 char (est.) | $5.40  | $6.48  | **~$6.30**  | **~$7.38**  |
| 60s  | 4  | $0.60 + $0.60 char (est.) | $10.80 | $12.96 | **~$12.00** | **~$14.16** |
| 120s | 8  | $1.20 + $0.60 char (est.) | $21.60 | $25.92 | **~$23.40** | **~$27.72** |
| 220s | 15 | $2.25 + $0.60 char (est.) | $40.50 | $48.60 | **~$43.35** | **~$51.45** |

Cadenced (3 cuts internos) = mesmo custo. Retries (NSFW, monologue,
candidato extra) NÃO incluídos — orçamento real deve adicionar buffer
de ~20%.

---

*Pipeline UGC — 10 etapas (0..9). Briefing-driven, camera-table-driven,
cadenced. Última atualização: 2026-05-19.*
