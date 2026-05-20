---
name: douravita-ugc
description: Pipeline completo para gerar vídeos UGC talking-head (criadora 55+ revisando produto Douravita) — 9:16 vertical, áudio sincronizado em PT-BR, legendas SRT. **v2 — `briefing.yaml` dirige tudo**: personagem, local, produto, duração, brief, camera_strategy. Clip mode único = `cadenced` (3 hard-cuts internos por clip, cadência POV/distância vinda de `camera-table.yaml`). Band coverage check aborta antes de queimar crédito Luma se a distribuição TIGHT/MID/WIDE for ruim. Orquestra Lumalabs `uni-1-max` (personagem + boards) + Wavespeed Seedance 2.0 i2v (clips com áudio) + ffmpeg (concat + SRT). Duration-agnostic — suporta 15s..220s (definido no briefing.video.duration_s). Use SEMPRE que o usuário pedir "gerar vídeo UGC", "criar UGC", "review talking-head", "vídeo vertical 9:16", "criadora falando sobre produto", "depoimento em vídeo", "testemunho em vídeo", "mulher 55+ falando de creatina/ômega/colágeno/suplemento", "Lumalabs", "uni-1-max", "Wavespeed", "Seedance", "briefing UGC", "cadenced clips", ou mencionar duração de vídeo com produto Douravita. Triggers de subcomando: "/douravita-ugc iniciar", "/douravita-ugc calibrar-personagem", "/douravita-ugc calibrar-boards", "/douravita-ugc calibrar-clips", "/douravita-ugc retomar". NÃO use para criativo estático/carousel (use generate-ad), script de VSL longa (use vsl-copywriting), advertorial editorial (use advertorial-copy), email (use email-sequence), ou post de IG/FB texto-only (use canais). Em dúvida UGC vs VSL: UGC é vídeo curto (15-220s) com 1 criadora em selfie/tripod; VSL é vídeo longo (5min+) com narrador + b-roll.
argument-hint: "[subcomando] [args]"
allowed-tools: Read, Write, Edit, Bash, Glob, Grep, Task
---

# Douravita UGC — Pipeline de vídeo talking-head

> **Comece aqui.** Tudo agora vem de um `briefing.yaml` único (personagem, local, produto, duração, brief, camera_strategy) — não há mais `--product/--brief/--duration` na CLI. Copie `briefings/example-cristina-creatina.yaml` como ponto de partida e rode `python scripts/skill.py --briefing briefings/<slug>.yaml`. Schema canônico em `references/specs/briefing-schema.yaml`; fluxo das 10 etapas em `references/specs/pipeline-flow.md`.
>
> **v1 — providers:** Wavespeed `gpt-image-2` (character + boards) + Wavespeed Seedance 2.0 (clips). Luma `uni-1-max` fica como fallback opt-in via `IMAGE_MODEL=lumalabs` (smoke 19/05 mostrou que Luma amplifica aging — ver `references/prompts/character.md`).

Gera vídeo UGC review vertical 9:16 com criadora IA (mulher 55+, target menopausa/longevidade) falando sobre produto Douravita. Orquestra Lumalabs `uni-1-max` (personagem + boards 9:16) + Wavespeed Seedance 2.0 i2v (clips com áudio PT-BR sincronizado, `clip_mode=cadenced` único modo v1) + ffmpeg (concat stream copy + SRT). Saída: `final.mp4` + `subs.srt` em `output/`. Duration-agnostic — pipeline escala N boards/N clips a partir de `briefing.video.duration_s`.

## Fontes da verdade

Antes de rodar qualquer subcomando, leia o que for relevante:

- `references/specs/briefing-schema.yaml` — **schema canônico do briefing.yaml** (campos obrigatórios, ranges, valores enum). Toda run começa aqui.
- `references/specs/camera-table.yaml` — cadência POV+distância por `arc_role` (slot1/slot2/slot3). Dirige boards (slot1) e cadenced clips (slot1+2+3).
- `references/specs/pipeline-flow.md` — **fluxo canônico das 10 etapas (0..9)** com INPUT/OUTPUT/ABORT/CUSTO por etapa + mensagens de abort grep-friendly.
- `references/specs/decisions.md` — **fonte canônica** de vocabulário, processo e gates (arc roles, glossário, validate_monologue, NSFW threshold, state schema). Se outro doc conflitar com esse, esse ganha.
- `references/specs/contracts.md` — assinaturas tipadas das funções públicas do pipeline (`monologue_to_clip_payload`, `validate_monologue`, `assign_arc_roles`, clients Luma/Wavespeed).
- `references/specs/ffmpeg-contracts.md` — operações ffmpeg (concat, SRT, ffprobe).
- `references/orchestrator-spec.md` — contrato do `skill.py`: args, exit codes, estado, retomada, módulos `api/` e `steps/`.
- `references/camera-playbook.md` — vocabulário canônico de câmera (POV/distância/movimento, bands, cadências por arc role).
- `references/speech-quality.md` — naturalidade canônica de fala (pacing, beats silenciosos, sotaque PT-BR, anti-AI giveaway).
- `references/seedance-prompt-craft.md` — construção de prompt Seedance 2.0 destilada para UGC: Intent over Precision, Identity vs Motion, Character Anchor Block, Continuation Formula, Iteration Rule, 6-Pass Diagnostic, 8 failure modes. **MUST READ antes de escrever prompt de clip.**
- `references/prompt-discipline.md` — disciplinas cross-cutting: lock-before-generate, iteration-is-craft, single-variable iteration, anti-bombast, falsifiable success criteria.
- `references/pipeline-overview.md` — arquitetura das 9 etapas, paralelismo, dependências.
- `references/monologue-writing.md` — como escrever o monólogo segmentado por board (atoms, palavras/segundo).
- `references/nsfw-handling.md` — recovery em 3 tiers por provider (Luma vs Wavespeed). NSFW rebuild threshold `K ≤ floor(N/3)` (Decisão 11).
- `briefings/example-cristina-creatina.yaml` — **briefing concreto de exemplo** (copie como ponto de partida).
- `references/character-calibration.md` — fase 1 (30 gerações Luma + 3 alavancas de variedade).
- `references/boards-calibration.md` — fase 2 (50 gerações Luma, framing/band coverage entre boards).
- `references/clips-calibration.md` — fase 3 (30 Fast + 5 Standard, POV cadence, áudio sincronizado).
- `references/opening-examples.md` — exemplos de hooks por arc role.
- `references/pipeline-decisions.md` — log histórico de decisões de pipeline (não confundir com `specs/decisions.md`).
- `references/production-gaps.md` — gaps técnicos conhecidos.
- `references/reference-files-guide.md` — como construir e iterar arquivos de referência.
- `references/calibration-log-template.md` — template para registrar cada experimento.
- `references/claude-code-guide.md` — guia operacional (workflow conversacional, dicas).
- `references/prompts/{character,boards,clips,monologue}.md` — templates de prompt versionados.
- `references/prompts/system/{_core_voice,plan,character,visual}.md` — **system prompts versionados** das 3 calls Sonnet 4.6 (LLM-as-orchestrator, D1-D14). `_core_voice.md` é compartilhado nos 3.
- `references/prompts/archive/` — sentinela documental dos templates legacy. Files físicos permanecem em `references/prompts/{character,boards,clips,monologue}.md` até flip default.
- `docs/superpowers/specs/2026-05-19-douravita-ugc-prompt-generator.md` — spec completo da migração LLM-as-orchestrator.
- `docs/superpowers/plans/2026-05-19-douravita-ugc-prompt-generator.md` — plano de execução em 24 tasks.
- `MIGRATION.md` — plano de transição Higgsfield → Luma+Wavespeed (provider mapping, custos, open questions).

Subagentes (se invocados via Task) leem suas próprias specs. Não repassar conteúdo.

## Subcomandos

### `/douravita-ugc iniciar`

Pipeline completo das 10 etapas (0..9). Ponto de entrada padrão.

```bash
python scripts/skill.py \
  --briefing briefings/<slug>.yaml \
  [--state ./pipeline_state.json] \
  [--output ./output] \
  [--person <path/pessoa.jpg>]
```

`personagem`, `local`, `produto`, `video.duration_s`, `video.brief`, `video.language`, `camera_strategy` **agora vêm todos do `briefing.yaml`** — pipeline aborta com `[ABORT 0.1] briefing schema invalid: missing required fields: <list>` se faltar qualquer campo. Não há defaults invisíveis. Produz: `output/clip_1.mp4 ... clip_N.mp4`, `output/final.mp4`, `output/subs.srt`, `pipeline_state.json`. Contrato em `references/orchestrator-spec.md` + fluxo canônico em `references/specs/pipeline-flow.md`.

### `/douravita-ugc calibrar-personagem`

Fase 1 — gera só o personagem (etapa 3) e para. 30 iterações recomendadas, variando as 3 alavancas de variedade (ver `references/character-calibration.md`).

```bash
MOCK_MODE=false python scripts/skill.py \
  --briefing briefings/<slug>.yaml --only-character
```

Registrar cada resultado em `logs/calibracao_personagem/log_<YYYYMMDD>_sessao_<n>.md` (template em `references/calibration-log-template.md`). Critério de graduação em `references/character-calibration.md`.

### `/douravita-ugc calibrar-boards`

Fase 2 — gera personagem + 1 board e para. 50 iterações.

```bash
python scripts/skill.py --briefing briefings/<slug>.yaml --only-boards
```

Use briefing com `video.duration_s: 15` para N=1 board. Registrar em `logs/calibracao_boards/`. Ver `references/boards-calibration.md`.

### `/douravita-ugc calibrar-clips`

Fase 3 — pipeline curto para iterar prompts Seedance cadenced. 30 iterações em `seedance-2.0-fast` + 5 sanity em `seedance-2.0` standard (Decisão 7).

```bash
python scripts/skill.py --briefing briefings/<slug>.yaml
```

Use briefing com `video.duration_s: 15` (N=1 clip). Registrar em `logs/calibracao_clips/`. Ver `references/clips-calibration.md`.

### `/douravita-ugc retomar`

Retoma pipeline interrompido a partir de `pipeline_state.json`. Cada etapa concluída é skipada (chave `last_completed_step` no state — Decisão 10).

```bash
python scripts/skill.py --resume --state ./pipeline_state.json
```

Detalhes em `references/orchestrator-spec.md`.

## Argumentos principais

| Flag | Tipo | Função |
|------|------|--------|
| `--briefing` | path | **Obrigatório** (fora de `--resume`). Path para `briefings/<slug>.yaml`. Substitui `--product/--duration/--brief`. |
| `--person` | path | Opcional — foto pronta da pessoa, bypass do character gen (etapa 3). |
| `--resume` | bool | Retoma de `pipeline_state.json`. Lê `briefing_path` salvo no state. |
| `--state` | path | Arquivo de estado (default `./pipeline_state.json`). |
| `--output` | path | Diretório de output (default `./output`). |
| `--only-character` | bool | Para após etapa 3 (calibração de personagem). |
| `--only-boards` | bool | Para após etapa 6 (calibração de boards). |
| `--monologue-file` | path | Opcional — JSON array de chunks já escritos; injeta validated=True e pula etapa 4. |
| `MOCK_MODE` | env | `true` para rodar sem gastar créditos (placeholders). |
| `LUMA_AGENTS_API_KEY` | env | Auth do Lumalabs `uni-1-max`. |
| `WAVESPEED_KEY` | env | Auth do Wavespeed Seedance 2.0. |
| `CATBOX_USERHASH` | env | Opcional — vazio = upload anônimo; preenchido = arquivos tied à conta catbox. |
| `IMAGE_MODEL` | env | Default v1 = `gpt-image-2` (Wavespeed) para character + boards. Setar `IMAGE_MODEL=lumalabs` faz rollback opt-in pro Luma `uni-1-max` (fallback histórico — smoke 19/05 mostrou que amplifica aging). |
| `NSFW_REBUILD_THRESHOLD` | env | Override do threshold de rebuild de prior boards (default `floor(N/3)`, Decisão 11). |
| `XFADE_DURATION_S` | env | Crossfade entre clips na montagem (default `0.3s`). `0` desliga (concat raw). Requer ffmpeg ≥ 4.3 (Decisão 15). |
| `FFMPEG_BIN` | env | **Opt-in override**. Se ausente, `montage` resolve auto: cache local → PATH (se ≥4.3) → download lazy do static 7.0 pra `~/.cache/douravita-ugc/ffmpeg-static/`. Setar só pra forçar binário específico. |
| `OPENROUTER_API_KEY` | env | **Required quando `UGC_DYNAMIC_PROMPTS=true`** — auth do OpenRouter (vai pro Sonnet 4.6 das 3 calls). |
| `OPENROUTER_MODEL` | env | Default `anthropic/claude-sonnet-4.6`. Override pra testar Opus 4.7 / Gemini / GPT-4o via OpenRouter. |
| `TMPUP_API_KEY` | env | Required pra usar tmpup como upload primário (D12). Sem ela, fallback catbox. |
| `SEEDANCE_MODEL` | env | `standard` (default) ou `fast`. Override por-pipeline da escolha do briefing.camera_strategy.seedance_model. |
| `UGC_DYNAMIC_PROMPTS` | env | Feature flag D1-D14. `true` ativa as 3 calls Sonnet (PLAN/CHARACTER/VISUAL). `false` (default) usa templates legacy. |

> Flags `--product/--duration/--brief` foram **removidas** da CLI primária. Permanecem como flags `[DEPRECATED]` no parser apenas para warning — se passadas junto com `--briefing`, são ignoradas. Todos esses valores agora vivem no `briefing.yaml`.

Contrato completo (incluindo `MAX_CONCURRENT_IMAGES`, `MAX_CONCURRENT_VIDEOS`, `JOB_TIMEOUT`, `LUMA_POLL_INTERVAL`, `WAVESPEED_POLL_INTERVAL`) em `references/orchestrator-spec.md`.

## Fluxo do pipeline (10 etapas — 0..9)

> **D1-D14 (2026-05-19) — LLM-as-Orchestrator:** quando `UGC_DYNAMIC_PROMPTS=true`,
> as etapas 3-6 são substituídas por 3 calls Sonnet 4.6 (PLAN, CHARACTER, VISUAL)
> que orquestram dinamicamente o vídeo a partir do briefing v2 expandido.
> Pipeline gera **N+1 boards** com frame continuity (D10). Validators 2-layer
> (Python lints + Sonnet judge) + retry unificado (D11). Upload via tmpup (D12).
> Spec: `docs/superpowers/specs/2026-05-19-douravita-ugc-prompt-generator.md`.

Fonte canônica com INPUT/OUTPUT/ABORT/CUSTO por etapa: `references/specs/pipeline-flow.md`. Resumo aqui:

0. **Briefing load + validate** — lê `--briefing path/to/briefing.yaml`, valida schema completo + ranges + enums + existência de `produto.imagem`. Snapshot salvo em `state.briefing` (trava a fundação imutável da run). Zero default invisível — faltou campo, aborta com `[ABORT 0.1]..[0.7]`.
1. **Budget guard** — `lib/external_guard.py` aplica hard caps em USD por provider derivados de `briefing.video.duration_s` e `camera_strategy`. Aborta se custo estimado > hard cap.
2. **Upload produto** — sobe `briefing.produto.imagem` para catbox.moe e popula `state.product.public_url`. Mecânica do catbox detalhada na §Hosting.
3. **Character keyframe** — Wavespeed `openai/gpt-image-2/text-to-image` 9:16 a partir de `briefing.personagem` (default v1; fallback Luma `uni-1-max` via `IMAGE_MODEL=lumalabs`). 3 candidatos, escolhe o melhor. **Sem seed** — variedade vem das 3 alavancas. Bypass via `--person`. Gate `--only-character` para aqui. Histórico do switch: `references/prompts/character.md`.
4. **Monologue + arc_roles + dialogue_cuts split** — LLM segmenta `briefing.video.brief` em N chunks (N = floor(duration_s/15)) com `arc_roles[]` determinados por `assign_arc_roles(N)` (Decisão 2). Cada chunk traz `dialogue_pt_br` + 3 sub-cuts `dialogue_cut1/2/3` (~5s cada) para alimentar o modo cadenced. **Gate**: `validate_monologue()` 6 checks + cuts-sum-check. 1 retry com violations como feedback, segundo fail aborta.
5. **Band coverage check** — agrega slot1+slot2+slot3 da `camera-table.yaml` para cada `arc_role` da sequência. Se `briefing.camera_strategy.band_coverage == "enforce"` E `N ≥ 2` E o conjunto agregado `{TIGHT, MID, WIDE}` não cobre todas as bands → aborta com `[ABORT 5.1]` ANTES de queimar crédito Luma. Modos `warn` (loga) e `off` (skip) disponíveis.
6. **Boards (gpt-image-2/edit)** — Wavespeed `openai/gpt-image-2/edit` gera N PNGs 9:16 com refs `[character_url, product_url?]` (1-4 imagens aceitas). `prev_board_ref=off` (anti-aging — Decisão 8). Prompt curto descreve apenas a ação física via `arc_role → camera-table.slot1`; identidade e continuidade visual vêm 100% das refs. 1 board = 1 PNG 9:16 = 1 clip (Decisão 3). Template em `references/prompts/boards.md`.
7. **Clip cadence assembly** — monta `state.clips[k].prompt` cadenced com 3 blocos `slot1 / slot2 / slot3` + marcador literal `Hard cut to.` entre cut1→cut2 e cut2→cut3 + os 3 `dialogue_cut1/2/3` correspondentes + frase âncora PT-BR. Roda `scripts/lint/seedance_lint.py`; lint fail → `[ABORT 7.1]`. Custo $0 (apenas string assembly).
8. **Clips Seedance (Wavespeed 2.0 fast)** — i2v `bytedance/seedance-2.0/image-to-video`, 9:16, 720p, `generate_audio: true`, lotes paralelos. Cada clip = 3 cuts internos (cadenced v1) de ~5s cada com marcador literal `Hard cut to.` entre cut1→cut2 e cut2→cut3 (audio PT-BR segue contínuo através dos cuts).
9. **Download + montage + SRT** — baixa cada clip imediato (URLs Wavespeed são efêmeras), verifica integridade com ffprobe, concat `ffmpeg -c copy` → `final.mp4`, gera `subs.srt` (Whisper se disponível, senão estimado dos `dialogue_pt_br`).

Detalhes de cada etapa, validações exatas e mensagens de abort grep-friendly em `references/specs/pipeline-flow.md`.

## Estado e retomada

`pipeline_state.json` é o schema canônico definido em Decisão 10 — campos: `started_at`, `last_completed_step`, `trace_id`, `product`, `character`, `monologue`, `boards{}`, `clips{}`, `nsfw_log[]`, `cost_total_usd`, `final_video`. Cada item de board/clip carrega `gen_id`, `provider`, `local_path`, `public_url`, `cost_usd` (Decimal serializado como string), `created_at`, `retry_count`. Para retomar: `--resume`. State antigo da era Higgsfield (sem `provider`/`cost_usd`) é **incompatível** — rodar pipelines novos.

## Custos e MOCK_MODE

**Sempre rode `MOCK_MODE=true` primeiro** para validar lógica sem gastar créditos. Mock retorna IDs/URLs plausíveis (`[MOCK-LUMA] abc...` / `[MOCK-WS] xyz...`), simula 5% `content_moderated` (Luma) + 2% `failed` genérico.

> **Custos `gpt-image-2` são estimados** (pricing real a confirmar via smoke). Tabela abaixo ainda reflete a era Luma boards — atualizar após primeiro smoke real com novo provider. Tabela autoritativa atualizada vive em `references/specs/pipeline-flow.md`.

| Duração | Boards | Clips | Luma | Wavespeed (std) | **Total std** | **Total fast (-17%)** |
|---------|--------|-------|------|-----------------|---------------|------------------------|
| 15s | 1 | 1 | $0.22 | $3.24 | **~$3.46** | ~$2.92 |
| 30s | 2 | 2 | $0.33 | $6.48 | **~$6.81** | ~$5.73 |
| 60s | 4 | 4 | $0.56 | $12.96 | **~$13.52** | ~$11.36 |
| 120s | 8 | 8 | $1.02 | $25.92 | **~$26.94** | ~$22.62 |
| 220s | 15 | 15 | $1.83 | $48.60 | **~$50.43** | ~$42.21 |

Inclui 1 personagem + N boards + N clips. Não inclui retries NSFW/drift. Tabela detalhada em `MIGRATION.md`. Calibração total real: **$116.75** (Decisão 7).

> **Custos não mudam de v1 simple → v1 cadenced.** Wavespeed cobra por DURAÇÃO do clip, não por # de hard-cuts internos. Cadenced só muda o prompt — 3 blocos slot1/slot2/slot3 + 3 dialogue_cuts montados em string. Mesma fatura.

## NSFW handling

Cada job de board/clip checa flag NSFW. Os sinais diferem por provider:

- **Lumalabs**: `state == "failed"` AND `failure_code == "content_moderated"`. Refund automático — retry é cost-safe.
- **Wavespeed**: `data.status == "failed"` AND keyword no `data.error` (exato UNKNOWN — probar). Refund não é automático.

Retry automático em até 3 tiers progressivamente mais conservadores: (1) suffix safe no prompt, (2) regenerar board com pose simplificada, (3) regenerar personagem (Luma) OU falhar (Wavespeed — não regenera personagem). Após a 3ª falha, aborta e loga em `state.nsfw_log[]`. Se a falha ocorreu em board K e personagem foi regenerada, **rebuild de prior boards** acontece sse `K ≤ floor(N/3)` (override `NSFW_REBUILD_THRESHOLD`) — Decisão 11. Protocolo completo em `references/nsfw-handling.md` + `references/specs/contracts.md` (`detect_nsfw`).

## Calibração — por onde começar

Três fases sequenciais, cada uma depende da anterior estar "graduada" (Decisão 7):

1. **Personagem (30 gerações Luma)** — `--briefing briefings/<slug>.yaml --only-character`, varia phrasing/refs/repeat editando o `briefing.personagem`. Custo: ~$3.00. Graduação: identidade consistente em 3+ gerações back-to-back, idade 55+ crível, outfit modesto. Ver `references/character-calibration.md`.
2. **Boards (50 gerações Luma)** — `--briefing briefings/<slug>.yaml --only-boards`, calibra framing 9:16 (TIGHT/MID/WIDE band coverage **entre** boards), ANGLE LOCK do produto, ref handoff (face). Custo: ~$5.75. Graduação: 80% usáveis sem regeneração. Ver `references/boards-calibration.md`.
3. **Clips (30 Fast + 5 Standard sanity)** — briefing com `video.duration_s: 15` (N=1 clip cadenced), calibra prompts Seedance, POV cadence entre slot1/2/3, áudio PT-BR sincronizado, beats silenciosos. Custo: ~$90 (fast) + ~$18 (standard sanity) = ~$108. Graduação: PT-BR claro, lip-sync aceitável, energia consistente. Ver `references/clips-calibration.md` + `references/speech-quality.md`.

Ordem importa — calibrar boards antes de personagem desperdiça créditos.

## Briefing — single source of truth

Todo input do pipeline mora em **um único arquivo YAML** em `briefings/<slug>.yaml`. Não há defaults invisíveis: campo faltando aborta com `[ABORT 0.X]` na etapa 0, listando exatamente o que faltou.

**Top-level (todos obrigatórios):**

- `personagem`: `age` (18-99), `ethnicity`, `hair`, `outfit`, `distinctive_features`, `vibe`.
- `local`: `tipo`, `paleta`, `ancoras_visuais`, `hora_do_dia`.
- `produto`: `nome`, `formato`, `imagem` (path relativo ao briefing, resolve para arquivo em `briefings/assets/<file>.jpg`).
- `video`: `duration_s` (15-220), `brief`, `language` (default `pt-BR`).
- `camera_strategy`: `clip_mode` (único valor v1: `cadenced`), `band_coverage` (`enforce` | `warn` | `off`), `prev_board_ref` (único valor v1: `off` — anti-aging, Decisão 8).

**Como criar:**

1. Copiar `briefings/example-cristina-creatina.yaml` como `briefings/<slug>.yaml`.
2. Colocar a imagem do produto em `briefings/assets/<produto>.jpg` (qualquer subpath de `briefings/`).
3. Ajustar campos. Schema canônico em `references/specs/briefing-schema.yaml`.
4. Rodar `MOCK_MODE=true python scripts/skill.py --briefing briefings/<slug>.yaml` para validar antes de queimar crédito.

Snapshot integral do briefing fica em `state.briefing` no `pipeline_state.json` — `--resume` aborta se o briefing.yaml mudou desde a run anterior (`[ABORT 0.7]`).

## Hosting (catbox.moe)

Host estável adotado: **catbox.moe** (Decisão 6). O asset host interno avaliado originalmente foi descartado por estar OAuth-gated, sem API pública. Mecânica do catbox:

- **Endpoint**: `POST https://catbox.moe/user/api.php` (HTTPS, sem auth).
- **Payload**: multipart form-data com `reqtype=fileupload` + `fileToUpload=@<file>`. Opcional `userhash=<CATBOX_USERHASH>` para tie-a-conta.
- **Response**: 200 OK com **corpo plain-text** = a URL (`https://files.catbox.moe/abc123.png`). Não é JSON.
- **Limites**: até 200MB por arquivo; permanente até deletar manualmente. Sobra de folga sobre PNGs 9:16 (~1-3MB) e clips Seedance 15s 720p (~5-20MB).
- **Fluxo**: download presigned (Luma/Wavespeed) → upload imediato em catbox.moe → URL catbox vira `state.boards[k].public_url` / `state.clips[k].public_url` (Decisão 6).
- **Trade-off**: arquivos viram **públicos permanentes**. IP da Douravita (refs de personagem, boards, clips finais) fica acessível por qualquer um com a URL. Aceitar como custo interino; migrar pra R2/S3 com presigned URLs quando virar bloqueante.
- **Fallback secundário**: base64 inline `{"data": "<b64>", "media_type": "image/png"}` no `image_ref` Luma — usar se catbox estiver down. Não funciona pro campo `image` do Wavespeed (URL obrigatória).

## Glossário canônico

Vocabulário fixo (Decisão 3 — drop em definitivo dos termos legados):

| Termo | Definição | Status |
|---|---|---|
| **Board** / **Frame** | 1 PNG 9:16, output Luma, input de 1 clip Seedance. | Ativo |
| **Clip** | 1 MP4 ≤15s com áudio sincronizado, output Wavespeed. | Ativo |
| **Cut** | Hard cut **interno** a um clip. | Deprecated — default off; opcional avançado |
| **Slot** / **Sheet** | Subdivisão 9:16 dentro de canvas 16:9 (era 3-slot). | Deprecated — não usar |

**Regra dura**: 1 board = 1 PNG 9:16 = 1 clip. Variação tight/mid/wide acontece **entre** boards, não dentro. Detalhes em `references/specs/decisions.md` Decisão 3.

## Troubleshooting rápido

| Sintoma | Ação |
|---------|------|
| `LUMA_AGENTS_API_KEY não definida` / `WAVESPEED_KEY não definida` | Checar Infisical (SessionStart hook). Em dev, use `MOCK_MODE=true`. |
| `ffmpeg: command not found` | `apt install ffmpeg` (Linux) / `brew install ffmpeg` (macOS). |
| `Job timeout após 900s` | Job travado no provider. Checar dashboard, rodar `--resume` quando completar. |
| `content_moderated` após 3 retries | Revisar outfit + poses nos refs. Ver `references/nsfw-handling.md`. |
| Clip corrompido na montagem | `ffprobe -v quiet output/clip_<k>.mp4` para identificar; deletar e `--resume`. |
| `validate_monologue` falha 2x | Logar violations, revisar `references/monologue-writing.md` e prompt em `references/prompts/monologue.md`. |
| URL ref 404 mid-pipeline | URL Luma presigned expirou (>1h). Fallback base64 inline ou re-host. |
| `[ABORT 0.X]` em qualquer mensagem | Checar `briefing.yaml` — `--briefing` aponta para arquivo certo? `produto.imagem` existe? Campos do schema todos presentes? Ver `references/specs/briefing-schema.yaml`. |
| `[ABORT 5.1] band_coverage=enforce: ...` | Distribuição ruim de bands na sequência de arc_roles. Opções: (a) trocar `briefing.camera_strategy.band_coverage` para `warn`, (b) ajustar `video.duration_s` pra mudar N de boards e re-distribuir. |
| `gpt-image-2` retorna 4xx no `/edit` | Conferir formato do `images` no payload: lista de **URL strings** (`["https://...", "https://..."]`), nunca objetos `{url: ...}`. Endpoint aceita 1-4 refs. |
| `BriefingError` (exit 6) ou `BandCoverageError` (exit 7) | Ler stderr; a mensagem `[ABORT 0.X]` / `[ABORT 5.1]` indica exatamente o campo problemático. |

## Exit codes

`scripts/skill.py` retorna:

| Código | Significado |
|---|---|
| 0 | Sucesso — pipeline completou as 10 etapas. |
| 1 | Erro genérico (fallback). |
| 2 | NSFW após 3 tiers (board ou clip). Estado em `state.nsfw_log`. |
| 3 | `APIError` — falha não-NSFW de Luma/Wavespeed (5xx, rate-limit, malformed response). |
| 4 | `PollTimeoutError` — job travado no provider além de `JOB_TIMEOUT`. |
| 5 | `MissingSecretError` — `LUMA_AGENTS_API_KEY` / `WAVESPEED_KEY` ausente. |
| **6** | **`BriefingError`** — `briefing.yaml` inválido (etapa 0). Mensagem `[ABORT 0.X]`. |
| **7** | **`BandCoverageError`** — distribuição de bands viola `enforce` (etapa 5). Mensagem `[ABORT 5.1]`. |
| 130 | `KeyboardInterrupt` (Ctrl+C). State preservado, rode `--resume`. |

## Arquivos do skill

```
.claude/skills/douravita-ugc/
├── SKILL.md                          # este arquivo
├── MIGRATION.md                      # plano Higgsfield → Luma+Wavespeed
├── references/
│   ├── INDEX.md
│   ├── pipeline-overview.md
│   ├── orchestrator-spec.md
│   ├── camera-playbook.md            # vocab canônico de câmera
│   ├── speech-quality.md             # naturalidade de fala
│   ├── seedance-prompt-craft.md      # construção de prompt Seedance (importado)
│   ├── prompt-discipline.md          # disciplinas cross-cutting (importado)
│   ├── monologue-writing.md
│   ├── nsfw-handling.md
│   ├── character-calibration.md
│   ├── boards-calibration.md
│   ├── clips-calibration.md
│   ├── opening-examples.md
│   ├── pipeline-decisions.md         # log histórico
│   ├── production-gaps.md
│   ├── reference-files-guide.md
│   ├── calibration-log-template.md
│   ├── claude-code-guide.md
│   ├── prompts/                      # templates versionados
│   │   ├── character.md
│   │   ├── boards.md
│   │   ├── clips.md
│   │   └── monologue.md
│   └── specs/                        # fontes canônicas
│       ├── decisions.md              # vocab + processo + gates (11 decisões)
│       ├── contracts.md              # assinaturas tipadas
│       └── ffmpeg-contracts.md       # ops ffmpeg
├── scripts/                          # skill.py + módulos
│   ├── skill.py
│   ├── config.py
│   ├── state.py
│   ├── api/                          # lumalabs.py, wavespeed.py, mock.py
│   ├── steps/                        # 1 módulo por etapa
│   └── lint/
│       └── seedance_lint.py          # pre-flight linter para prompts de clip
└── source/                           # docs-fonte (histórico, pré-migração)
```
