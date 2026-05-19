# MIGRATION — Higgsfield → Lumalabs + Wavespeed

Documento de transição. Substitui as decisões de provider do spec original.
Quando a implementação landar e estabilizar, partes úteis migram para
`references/api-clients.md` e este arquivo é arquivado.

---

## TL;DR — confirmações da pesquisa

- ✅ **Wavespeed Seedance 2.0 i2v faz vídeo + áudio sincronizado numa chamada só**, lip-sync com diálogo em PT-BR (param `generate_audio: true`, default true). Pipeline 9-etapas se mantém — não precisa adicionar etapa de TTS.
- ✅ **Lumalabs `uni-1-max`** é image-only, aceita até 9 ref images, suporta `9:16`, async via polling. Sem seed e sem `character_id` — consistência só via ref images.
- ✅ **`WAVESPEED_KEY` já existe** no projeto (Infisical → SessionStart hook). Padrão de cliente sync HTTP já validado em `briefing/meta-ads/creatina/generate_wavespeed_batch.py`. Reaproveitar.
- ⚠️ **Custo sobe**. 220s pipeline ≈ **~US$ 56** (vs ~US$ 27 estimado na Higgsfield). Ver tabela abaixo.

---

## Mapping por etapa (cerne do pipeline)

| # | Etapa | Era (Higgsfield) | Agora |
|---|---|---|---|
| 1 | Saldo | Higgsfield `/balance` | **N/A** — Wavespeed e Luma cobram por chamada, sem saldo pré-pago consultável de forma uniforme. Substituir por **budget guard** (`lib/external_guard.py`) com hard cap em USD por phase. |
| 2 | Upload produto | Higgsfield upload → `media_input` id | **Hospedar em `catbox.moe`** — `POST https://catbox.moe/user/api.php` com form-data `reqtype=fileupload` + `fileToUpload=@file.png`. Sem auth (anônimo) ou `userhash=<CATBOX_USERHASH>` tied a conta. Retorna URL `https://files.catbox.moe/<id>.<ext>` permanente, max 200MB. Mesmo padrão pra refs entre etapas (character keyframe, board N-1 → board N). |
| 3 | Personagem | Higgsfield Soul 2.0 + variety roll | **Lumalabs `uni-1-max`** text-to-image, 9:16, sem refs (ou com 1 ref se reusar personagem prévia). Gera **2-3 candidatos** e escolhe melhor (sem seed = sem reprodutibilidade). |
| 4 | Monólogo | Claude LLM (igual) | **Sem mudança.** Continua escrita por LLM, mas adaptar limites: **5-10 palavras por linha × 2 linhas por clip de 15s** (audio lip-sync degrada >10s de fala contínua). |
| 5 | Boards | Higgsfield `imagegen_2_0` + `@Image3` ref ao board anterior | **Lumalabs `uni-1-max`** image, 9:16, com 2-3 ref images: (a) face do personagem fixa, (b) board anterior pra continuidade visual. Prompt deve **rotular roles dos refs** ("First ref is the character's face — preserve identity exactly. Second is the previous frame for visual continuity."). |
| 6 | Clips | Higgsfield Seedance 2.0 + `generate_audio:true` | **Wavespeed Seedance 2.0 i2v** (`bytedance/seedance-2.0/image-to-video`), 9:16, 720p, duration=15s, `generate_audio:true`. Diálogo inline no prompt em PT-BR. Considerar `seedance-2.0-fast` (~17% mais barato). |
| 7 | Download | Higgsfield URLs | Wavespeed/Luma URLs são **efêmeros** (Luma TTL=1h, Wavespeed UNKNOWN <24h). Baixar imediatamente após `completed`. |
| 8 | Montagem | `ffmpeg -c copy` concat | **Sem mudança.** |
| 9 | SRT | Whisper ou estimado | **Sem mudança.** (Audio vem dentro do .mp4 do Seedance — pode rodar Whisper no clip final.) |

---

## Camada API — clientes a implementar

```
scripts/api/
├── __init__.py
├── lumalabs.py      ← novo: cliente Luma uni-1-max (etapas 3, 5)
├── wavespeed.py     ← novo: cliente Seedance 2.0 i2v (etapa 6)
├── mock.py          ← atualizar: mockar Luma + Wavespeed (não mais Higgsfield)
└── higgsfield.py    ← deletar ou deixar como dead code documentado
```

### `lumalabs.py`

- Endpoint submit: `POST https://agents.lumalabs.ai/v1/generations`
- Endpoint poll: `GET https://agents.lumalabs.ai/v1/generations/{id}`
- Auth: `Authorization: Bearer ${LUMA_AGENTS_API_KEY}`
- Env var: **`LUMA_AGENTS_API_KEY`** (novo — adicionar ao Infisical global project)
- Request body mínimo:
  ```json
  {
    "model": "uni-1-max",
    "type": "image",
    "prompt": "...",
    "aspect_ratio": "9:16",
    "output_format": "png",
    "image_ref": [{"url": "https://..."}]
  }
  ```
- Response: `{id, state, output: [{type, url}], failure_code, failure_reason}`
- State enum: `queued | processing | completed | failed`
- Failure codes a tratar: `content_moderated`, `generation_failed`, `budget_exhausted`, `output_not_found`
- Headers úteis: `X-Request-Id` (echo), rate-limit headers
- Quirks:
  - **Sem seed** → planejar drift visual entre boards
  - URL TTL = **1h** — download imediato obrigatório
  - 2K output sempre (não tem 1K)
  - `web_search: false` para boards (evita contaminar identidade)
  - Refs por URL devem ser publicamente acessíveis OU passar base64 inline

### `wavespeed.py`

- Endpoint submit: `POST https://api.wavespeed.ai/api/v3/bytedance/seedance-2.0/image-to-video`
- Endpoint poll: `GET https://api.wavespeed.ai/api/v3/predictions/{id}`
- Auth: `Authorization: Bearer ${WAVESPEED_KEY}` (já existe)
- Request body mínimo:
  ```json
  {
    "image": "https://cdn.../board-01.png",
    "prompt": "...She speaks in Portuguese: \"...\"",
    "duration": 15,
    "aspect_ratio": "9:16",
    "resolution": "720p",
    "generate_audio": true
  }
  ```
- Response: `{code, data: {id, status, urls: {get}, outputs, error}}`
- State enum: `created | processing | completed | failed`
- Webhook: suportado via `webhook_url` no body (ignorar por enquanto — usar polling)
- Quirks:
  - Diálogo PT-BR vai inline no `prompt` (não é param separado): `She speaks in Portuguese: "..."`
  - Audio sync degrada após ~10s de fala — quebrar em 2 linhas curtas por clip
  - PT-BR não é benchmarked publicamente → **gerar 2-3 testes de QA antes de bater nos 220s**
  - Até 4 ref images suportadas (param name UNKNOWN — verificar na primeira chamada real)
  - Output URL TTL UNKNOWN — tratar como <24h, baixar imediato
  - Variante `seedance-2.0-fast` ≈ 17% mais barata, mesma qualidade aparente — vale testar

### `mock.py`

Adaptar pra simular Luma + Wavespeed:
- Endpoints sintéticos com IDs `[MOCK-LUMA] abc12345` / `[MOCK-WS] xyz67890`
- Simular states (`queued` → `processing` → `completed`) com delay artificial
- Simular 5% `content_moderated` (Luma) + 2% `failed` genérico
- Retornar URLs placeholder válidas (file:// pra um asset local de teste)

---

## Auth & env vars

```bash
# .env.example (scripts/)
LUMA_AGENTS_API_KEY=lk_xxx          # novo, criar no Infisical global
WAVESPEED_KEY=wsk_xxx               # já existe no Infisical
MOCK_MODE=false

# Opcionais (defaults razoáveis)
LUMA_POLL_INTERVAL=2                # segundos entre polls
WAVESPEED_POLL_INTERVAL=8           # segundos entre polls
MAX_CONCURRENT_IMAGES=4             # Luma — conservador (rate limits UNKNOWN)
MAX_CONCURRENT_VIDEOS=8             # Wavespeed — já usado em generate-ad
JOB_TIMEOUT=900                     # segundos
```

Antes da primeira chamada real:
1. Confirmar conta Lumalabs criada e API key ativa
2. Confirmar que `WAVESPEED_KEY` no Infisical tem tier ≥ Silver (Bronze = 2 concurrent, insuficiente)
3. Adicionar `LUMA_AGENTS_API_KEY` ao Infisical project global

---

## Custos atualizados

### Por chamada (estimativa)

| Operação | Modelo | Preço |
|---|---|---|
| Personagem (image, 0-2 refs) | Luma `uni-1-max` | $0.10 – $0.106 |
| Board (image, 2-3 refs) | Luma `uni-1-max` | $0.106 – $0.115 |
| Clip 15s 720p 9:16 | Wavespeed Seedance 2.0 | ~$3.24 |
| Clip 15s 720p 9:16 (fast) | Wavespeed Seedance 2.0 Fast | ~$2.70 |

### Por vídeo (Seedance 2.0 standard)

| Duração | Boards | Clips | Subtotal Luma | Subtotal Wavespeed | **Total** |
|---|---|---|---|---|---|
| 15s | 1 | 1 | $0.22 | $3.24 | **~$3.46** |
| 30s | 2 | 2 | $0.33 | $6.48 | **~$6.81** |
| 60s | 4 | 4 | $0.56 | $12.96 | **~$13.52** |
| 120s | 8 | 8 | $1.02 | $25.92 | **~$26.94** |
| 220s | 15 | 15 | $1.83 | $48.60 | **~$50.43** |

*Inclui 1 character + N boards + N clips. Não inclui retries por NSFW/drift.*
*Custo Seedance standard atualizado para $3.24/clip a partir do smoke test real 2026-05-18 (antes era estimado em $3.60).*
*Com Seedance 2.0 Fast: aprox −17% no clip → 220s ≈ $42.83.*

**Comparação com original**: Higgsfield 220s = 270 créditos. Conversão exata UNKNOWN, mas a estimativa era ~US$ 27. A nova stack roda **~1.9x mais cara** (standard) ou **~1.6x mais cara** (fast). Vale calibrar agressivamente em **mock mode** antes de qualquer execução real.

### Budget guard recomendado

Reaproveitar `plugins/nanobanana/skills/generate-ad/lib/external_guard.py`:

```python
DEFAULT_PROVIDER_TARGETS = {
    "lumalabs":  (Decimal("2.00"),  Decimal("5.00")),   # target $2, hard cap $5 por phase
    "wavespeed": (Decimal("60.00"), Decimal("120.00")), # target $60, hard cap $120 por phase
}
```

---

## NSFW handling per provider

A lógica original do Higgsfield (3 tiers progressivos: outfit → board → personagem) era **provider-agnostic na intenção** mas usava endpoints específicos da Higgsfield. Manter a estratégia, adaptar os hooks:

### Lumalabs
- Sinal: `state == "failed"` AND `failure_code == "content_moderated"`
- **Refund automático** — retry é cost-safe
- Estratégia: 3 tiers como antes
  1. Adicionar `SAFE_OUTFIT_SUFFIX` ao prompt (camisa fechada, etc.)
  2. Regenerar com prompt simplificado (sem pose explícita)
  3. Regenerar personagem do zero (raro — só se Luma rejeita o personagem-base)
- Logging: `state.nsfw_log[]` com `{phase, item_id, tier, failure_code, request_id}`

### Wavespeed Seedance
- Sinal: `data.status == "failed"` AND `data.error` contém palavra-chave (UNKNOWN exato — probar)
- Refund: UNKNOWN — provavelmente não automático, confirmar
- Estratégia: 3 tiers
  1. Adicionar suffix safe ao prompt do clip
  2. Regenerar board (etapa 5) com pose simplificada, depois re-submeter clip
  3. Falhar pipeline e logar — não regenera personagem (Seedance não rejeita personagem, só o conteúdo do clip)

---

## Open questions (probar com API real antes de lockar)

1. **Lumalabs dashboard URL** pra criar API key — site estava 503 durante research
2. **Lumalabs RPM/concurrency** defaults — só revelados em headers de response
3. **Wavespeed tier ativo** do `WAVESPEED_KEY` no Infisical (Bronze é insuficiente)
4. **Wavespeed Seedance error codes** específicos pra NSFW (vs falha genérica)
5. **Wavespeed param name** para refs adicionais 2-4 (provavelmente `reference_images: []`, confirmar)
6. **Wavespeed output URL TTL** — assumir 24h e baixar imediato
7. **Qualidade do PT-BR no Seedance** — sotaque, naturalidade. **Bloqueante** — gerar 2-3 clips de teste e validar antes de commitar nos 220s
8. **Lumalabs face consistency** com ref image — testar com 3-5 boards do mesmo personagem antes de calibrar
9. **Seedance Fast vs Standard** — gerar par lado a lado pra ver se Fast é "good enough"
10. **Acceptable IP exposure?** — catbox.moe deixa arquivos **públicos permanentes**: refs de personagem, boards intermediários e clip final ficam acessíveis por qualquer um com a URL. Se virar sensível (campanhas de produto não-lançado, criadora reutilizável, etc.), migrar pra R2/S3 com presigned URLs (TTL curto + auth). Por ora, aceitar.

> Item antigo sobre endpoint de hosting interno foi **resolvido**: adotamos `catbox.moe` (POST form-data, sem auth, max 200MB, URL permanente). Ver linha 23 e `references/specs/decisions.md` Decisão 6.

---

## Ordem de execução (proposta)

1. **Smoke teste (manual, 1 hora):** rodar 1 cURL pra cada provider — Luma personagem, Luma board com 2 refs, Wavespeed clip 15s com áudio PT-BR. Validar que credenciais funcionam e os outputs são plausíveis.
2. **Atualizar `references/orchestrator-spec.md`** — patch dos endpoints/payloads, manter estrutura de state/args.
3. **Atualizar `SKILL.md`** — fixes da auditoria + nova API (mencionar Luma+Wavespeed em vez de Higgsfield).
4. **Implementar clients** `api/lumalabs.py`, `api/wavespeed.py`, `api/mock.py`.
5. **Implementar `steps/`** seguindo orchestrator-spec atualizado.
6. **MOCK_MODE end-to-end** — pipeline 9 etapas roda sem créditos.
7. **Primeira geração real 30s** — 2 boards + 2 clips, ~$7.50, validar QA.
8. **Calibração** seguindo `references/character-calibration.md`, `boards-calibration.md`, `clips-calibration.md`.

---

## Arquivos `references/` afetados pela migração

| Arquivo | Impacto | Ação |
|---|---|---|
| `orchestrator-spec.md` | Alto — endpoints, payloads, env vars, state | Patch completo após approval do MIGRATION.md |
| `pipeline-overview.md` | Médio — etapas 3, 5, 6 mudam de provider | Anotar provider novo em cada etapa |
| `nsfw-handling.md` | Médio — sinais e refunds mudam por provider | Adicionar seções por provider |
| `character-calibration.md` | Médio — variety roll era Higgsfield-specific, agora é prompt + refs | Reescrever fase 1 com nova abordagem |
| `boards-calibration.md` | Baixo — slots e ângulos são conceito visual, valem | Trocar exemplos de payload |
| `clips-calibration.md` | Baixo — POV cadence, audio sync continuam válidos | Trocar exemplos de payload |
| `monologue-writing.md` | Baixo — só ajustar limite de palavras/linha pro Seedance | Adicionar nota sobre limite de 5-10 palavras × 2 linhas/clip |
| Outros 6 | Mínimo | Mantém |
