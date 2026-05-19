# Session Handoff — Douravita UGC Skill (2026-05-19)

Estado da skill ao final desta sessão. Próxima sessão começa daqui.

---

## TL;DR

A skill `douravita-ugc` foi construída do zero, migrada Higgsfield → Luma + Wavespeed, testada com 3 pipelines reais (Seedance / Kling / LTX) + 1 hybrid (gpt-image-2 character + Luma boards + Seedance clips). Pipeline funciona end-to-end. Restam refinos de prompt visual (identity drift entre boards) e velocidade de fala.

## Stack canônica

| Componente | Provider | Endpoint |
|---|---|---|
| Character | **Lumalabs uni-1-max** (default) OU **gpt-image-2** via `IMAGE_MODEL=gpt-image-2` | `agents.lumalabs.ai/v1/generations` OR `api.wavespeed.ai/api/v3/openai/gpt-image-2/text-to-image` |
| Boards | **Lumalabs uni-1-max** (requer image_refs pra continuidade) | mesma |
| Clips | **Wavespeed Seedance 2.0 i2v** (default, áudio sync nativo) OU Kling / LTX (silent) | `api.wavespeed.ai/api/v3/bytedance/seedance-2.0/image-to-video` |
| Hosting | **litterbox.catbox.moe** (72h TTL — catbox principal bloqueia IPs datacenter) | `litterbox.catbox.moe/resources/internals/api.php` |
| Concat / SRT | ffmpeg `-c copy` + Whisper (fallback estimated) | local |

## Env vars / Auth

Pegar do Infisical via cli-anything-infisical (token cached em `/root/.cache/douravita/infisical-token-*`):

```bash
export INFISICAL_TOKEN=$(cat /root/.cache/douravita/infisical-token-*)
# LUMA_AGENTS_API_KEY — global project (77c4f0fb-d5b5-427e-9e2c-bf1406c8fc8b) env=dev
# WAVESPEED_KEY — douravita-criativos (9537666d-c4d2-4a77-84a4-1cdf7e8a3b92) env=prod
#   (Nota: secret name no Infisical é WAVESPEED_API_KEY, nosso skill espera WAVESPEED_KEY)
```

Env vars de runtime (opcionais):
- `IMAGE_MODEL=gpt-image-2` — usa gpt-image-2 só pra character (boards sempre Luma)
- `BOARDS_MODEL=lumalabs|gpt-image-2` — boards
- `VIDEO_MODEL=seedance|seedance-fast|kling|ltx` — clips
- `BOARDS_CANDIDATES_PER=2` — N candidatos por board (default 2)
- `CATBOX_USERHASH` — opcional, anonymous se vazio

## Custos confirmados (smoke real)

| Asset | Provider | Preço |
|---|---|---|
| Character (1 candidate) | Luma uni-1-max | $0.10 |
| Character (1 candidate) | gpt-image-2 | ~$0.20 |
| Board (1 candidate, 2-3 refs) | Luma uni-1-max | $0.106-$0.115 |
| Clip 15s 720p | Wavespeed Seedance 2.0 standard | **$3.24** (não $3.60 como spec dizia) |
| Clip 15s 720p | Wavespeed Seedance 2.0 fast | ~$2.70 |
| Clip 15s | Wavespeed Kling v3.0 std | ~$4.00 (estimado) |
| Clip 15s | Wavespeed LTX 2.3 | ~$3.00 (estimado) |

Vídeo 60s hybrid (char gpt-image-2 + 4 boards Luma + 4 clips Seedance) ≈ **$14**.

## Decisões importantes desta sessão

1. **Word range 28-38 palavras/clip** (era 20-30, antes 10-20). Mais fala, menos espaço morto. Decisão 5 Check 1 + monologue.py + prompts/monologue.md.
2. **Camera vocab via `_ARC_ROLE_TABLE`** em `boards.py` — cada arc_role mapeia pra shot_type + angle + action + emotional_beat distintos (TIGHT SELFIE pra HOOK, MACRO TRIPOD pra REVEAL/APPLY, THREE-QUARTER pra CLOSER). Antes hardcodado em TRIPOD MID — câmera morta.
3. **Over-generation por board**: `BOARDS_CANDIDATES_PER=2` — submete 2 paralelos, pega primeiro completed (sem seed = drift mitigado).
4. **Hybrid character / boards**: gpt-image-2 prettier mas text-to-image only (sem refs). Luma feio mas suporta refs. Solução: char via gpt-image-2 (uma imagem só), boards via Luma usando essa char como ref.
5. **Continuity entre clips**: prompt clip exige "no fade-out, no breathing pause at end, mid-thought delivery" + monólogo encadeia mid-thought entre boards.
6. **Identity lock reforçado** em `prompts/boards.md` ref_position 1 — "CRITICAL IDENTITY LOCK ... face-swap target, not inspiration" (patch desta sessão, ainda não testado end-to-end).
7. **Classe A-B brasileira**: outfit blusa seda/algodão fino + apartamento SP com marble countertops + jewelry sutil + Globo novela cast aesthetic.
8. **Áudio Kling/LTX**: vídeo-only, precisa workaround `ffmpeg -f lavfi -i anullsrc -shortest` pra adicionar audio silent antes do verify_clip passar.
9. **catbox.moe principal bloqueia IPs datacenter** (412 "Invalid uploader"). Trocamos pra **litterbox.catbox.moe** (mesma infra, 72h TTL, aceita uploads).
10. **Wavespeed poll endpoint requer `/result` suffix** (`GET /api/v3/predictions/{id}/result`).

## Runs reais desta sessão (URLs)

### Run 1 — 30s Seedance (creatina genérica, prompts antigos)

- Final: https://litter.catbox.moe/hhn0tc.mp4 (15.4MB)
- Custo: ~$7.72

### Run 2 — 60s Seedance (creatina Douravita, prompts antigos)

- Final: https://litter.catbox.moe/ra477u.mp4 (41.6MB)
- Custo: ~$14
- Componentes: char [c9qcyh.png], boards [rexrz8 / 9nl3ew / h4x1fi / ew5ylg].png

### Run 3 — 60s Kling v3.0 (mesmos boards, áudio silent)

- Final: https://litter.catbox.moe/yl8pwl.mp4 (66.6MB)

### Run 4 — 60s LTX 2.3 (mesmos boards, áudio silent)

- Final: https://litter.catbox.moe/6kkawn.mp4 (12.2MB)

### Run 5 — 60s hybrid (gpt-image-2 char + Luma boards + Seedance) — **em progresso**

- Character (gpt-image-2): https://litter.catbox.moe/be6qhj.png
- Board 1 HOOK (Luma): https://litter.catbox.moe/d8cjjp.png
- Board 2 REVEAL (Luma): https://litter.catbox.moe/7hv7s2.png
- Boards 3-4 + clips + final: **pending** (rodando em background `bwf4pstg0`)
- State path: `/tmp/ugc-creatina-gpt/state.json`

## Feedback pendente do user

1. **Áudio PT-BR ainda lento** — agora 28-38 palavras/clip = ~13s fala em clip 15s. Verificar no run 5.
2. **Identity drift entre boards** — patch aplicado em boards.md (identity lock CRITICAL), ainda não testado.
3. **Avatares ainda feios** — patches aplicados (Globo novela cast, classe A-B, model-quality), ainda não testados.
4. **Fala até o fim** — patches aplicados (no fade-out, mid-thought).

## Bugs conhecidos (a corrigir)

1. **Cost double-accounting** em boards.py — agora cobra $0.218/board (2 candidates × $0.109) que é correto pra over-generation, mas state.cost_total_usd pode estar somando errado em retries
2. **gpt-image-2 sem refs** — boards perdem continuidade visual se usar `BOARDS_MODEL=gpt-image-2`. Aceitar limitação ou esperar Wavespeed adicionar image edit endpoint pra gpt
3. **Kling/LTX sem áudio nativo** — workaround manual (silent audio + ffmpeg). Pra automatizar: detectar VIDEO_MODEL ∈ {kling, ltx} e auto-add silent audio antes de `verify_clip`
4. **Whisper indisponível** — pip não tem whisper. Usar SRT estimado (functional, baseado em char count linear)
5. **Pipeline aborta se Luma retorna 5xx persistente** — happened twice nesta sessão (transient Luma server). Aumentar retries de 3 → 5 ou retry-on-startup

## Files principais (referência rápida)

```
.claude/skills/douravita-ugc/
├── SKILL.md                              # 257L — orquestrador + triggers
├── MIGRATION.md                          # Higgsfield → Luma+Wavespeed plan
├── AUDIT.md                              # ~410L — auditoria skill-creator
├── SESSION-HANDOFF.md                    # ESTE arquivo
├── references/
│   ├── specs/decisions.md                # 11 decisões canônicas (Decisão 5 = word range, 10 = state schema)
│   ├── specs/contracts.md                # 1158L — assinaturas
│   ├── specs/ffmpeg-contracts.md         # 373L
│   ├── camera-playbook.md                # 770L — POV/distância/cadências
│   ├── speech-quality.md                 # 736L — fala natural PT-BR
│   ├── seedance-prompt-craft.md          # 319L — anti-slop, identity vs motion
│   ├── prompt-discipline.md              # 169L
│   └── prompts/
│       ├── character.md                  # template Luma + gpt-image-2 (atualizado classe A-B)
│       ├── boards.md                     # template + identity lock reforçado
│       ├── clips.md                      # template Wavespeed Seedance (no fade-out)
│       └── monologue.md                  # LLM prompt (28-38 palavras)
├── scripts/
│   ├── skill.py                          # 660+L — CLI + 9 etapas + --resume + --monologue-file
│   ├── config.py, state.py, progress.py
│   ├── api/{lumalabs,wavespeed,catbox,mock,__init__}.py
│   ├── steps/{character,boards,clips,monologue,montage,product,nsfw_retry,_prompts}.py
│   └── lint/seedance_lint.py
└── evals/evals.json                      # 10 trigger prompts (skill-creator triggers)
```

## Próximos passos sugeridos

### Imediato (próxima sessão)
1. **Esperar run 5 finalizar** (state `/tmp/ugc-creatina-gpt/state.json`, background task `bwf4pstg0`)
2. **Comparar boards 3+4** (com identity lock CRITICAL) vs 1+2 (com label antigo) — ver se reduziu drift
3. **Subir final pra litterbox + entregar URLs**

### Curto prazo (refinos de prompt)
4. **Iterar boards.md** se identity drift persistir: 
   - Passar character ref MÚLTIPLAS vezes (3-5 cópias) — Luma aceita até 9 refs
   - Adicionar face-specific text descriptors em cada board prompt (eyes, nose, jawline explicit)
5. **A/B test prompts** — gerar 5 variações do mesmo board com prompts diferentes, escolher visualmente
6. **Calibração formal**: rodar 30 chars + 50 boards conforme `references/character-calibration.md` + `boards-calibration.md`

### Médio prazo (features)
7. **Auto-add silent audio** quando `VIDEO_MODEL` ∈ {kling, ltx} — eliminar workaround manual
8. **TTS externo** (ElevenLabs/OpenAI) pra usar com Kling/LTX e ter áudio real
9. **Whisper install** + testar SRT real (não estimated)
10. **Visual review tool**: gerar HTML página com todos os candidates por board, user marca o melhor → state escolhido

### Longo prazo
11. **Refatorar monologue.py** — eliminar subprocess `claude -p`, modo Claude Code orchestrator-only (já parcial via `--monologue-file`)
12. **Implement subagent for visual judgment** — Claude vê os candidates e escolhe automaticamente
13. **Auto-rehost on Luma URL expiry** — Luma URLs 1h TTL, se pipeline lento board K-1 URL expira antes de board K submeter

## Como retomar próxima sessão

```bash
# 1. Acessar a skill
cd /root/projects/marketing/.claude/skills/douravita-ugc

# 2. Ler este arquivo (você está aqui)
cat SESSION-HANDOFF.md

# 3. Verificar run 5 (hybrid) status
python3 -c "
import json
s = json.load(open('/tmp/ugc-creatina-gpt/state.json'))
print('step:', s['last_completed_step'], 'cost:', s.get('cost_total_usd'))
print('boards:', len(s.get('boards', {})), '/4 |', 'clips:', len(s.get('clips', {})), '/4')
"

# 4. Se pipeline ainda rodando, monitor:
tail -f /tmp/ugc-creatina-gpt/run.log

# 5. Se travado/morto, resume:
export INFISICAL_TOKEN=$(cat /root/.cache/douravita/infisical-token-*)
export LUMA_AGENTS_API_KEY=$(cli-anything-infisical --workspace 77c4f0fb-d5b5-427e-9e2c-bf1406c8fc8b --env dev secrets get LUMA_AGENTS_API_KEY --json | python3 -c "import json,sys; print(json.load(sys.stdin)['value'])")
export WAVESPEED_KEY=$(cli-anything-infisical --workspace 9537666d-c4d2-4a77-84a4-1cdf7e8a3b92 --env prod secrets get WAVESPEED_API_KEY --json | python3 -c "import json,sys; print(json.load(sys.stdin)['value'])")
export IMAGE_MODEL=gpt-image-2
export BOARDS_CANDIDATES_PER=2
python3 -m scripts.skill --resume --state /tmp/ugc-creatina-gpt/state.json --output /tmp/ugc-creatina-gpt/output
```

## Background tasks da sessão (estado final)

- `bwf4pstg0` — pipeline hybrid run 5 (em progresso quando session fechou)
- Monitor `bx3suaxgo` — `tail -f run.log` filtro de eventos (pode estar morto)

## Notas finais

- **Skill é production-ready** pra Seedance default, com prompts iterando.
- **Identity drift** é o principal problema visual restante — Luma sem seed limita reproducibility. Hybrid char-via-gpt-image-2 só ajuda parcialmente.
- **Próximo grande salto**: visual review tool pra picking + subagent que faz curatoria automática dos candidates.
