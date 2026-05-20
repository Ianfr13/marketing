# Run REAL — Dona Rosa Leitão Feijoada (146s)

> **Status overnight 2026-05-20:** código v2 pronto e commitado em `ugc/dynamic-prompts` (10 commits novos). Blocker: secrets Infisical não exportadas na sessão (login expirou). Smoke MOCK parcial validado (48/48 testes v2 passam).

## Pré-requisitos pra rodar REAL

### 1. Re-login Infisical (interativo)

A sessão noturna não tinha sessão válida no Infisical, então `WAVESPEED_KEY`, `LUMA_AGENTS_API_KEY` e `CATBOX_USERHASH` ficaram MISSING. Faça login antes:

```bash
infisical login
# segue prompt: Self-Hosted Instance → https://sec.douravita.com.br → email/senha
```

Depois exporte pra sessão atual:

```bash
eval "$(infisical export --projectId 77c4f0fb-d5b5-427e-9e2c-bf1406c8fc8b --env dev --format dotenv | sed 's/^/export /')"
echo "WAVESPEED_KEY=${WAVESPEED_KEY:0:8}... LUMA=${LUMA_AGENTS_API_KEY:0:8}..."
```

### 2. Trocar placeholder do leitão por foto real

O asset atual `briefings/assets/leitao-cru.jpg` é só uma cópia de `creatina-frente.jpg` pro smoke MOCK não quebrar.

**Opção A — gerar via gpt-image-2** (preferido — Ian pediu):

```bash
cd .claude/skills/douravita-ugc
python3 - <<'PY'
import sys, requests
sys.path.insert(0, "scripts")
from api import wavespeed

prompt = (
    "Photorealistic close-up of a whole raw suckling pig (leitão) about 15 kg, "
    "freshly slaughtered, pink skin, ears intact, lying on its side on a "
    "rustic concrete preparation table outdoors. Brazilian countryside chácara "
    "context, midday natural light, dappled shade from a mango tree. "
    "Sharp focus on the pig, slightly blurred background. Vertical 9:16."
)
pred_id = wavespeed.submit_text_to_image(
    prompt=prompt, aspect_ratio="9:16",
    model_variant="openai/gpt-image-2/text-to-image",
)
print(f"submitted: {pred_id}")
result = wavespeed.poll(pred_id, timeout=120)
url = result["data"]["outputs"][0]
print(f"image_url: {url}")
r = requests.get(url, timeout=60)
r.raise_for_status()
with open("briefings/assets/leitao-cru.jpg", "wb") as f:
    f.write(r.content)
print(f"saved: briefings/assets/leitao-cru.jpg ({len(r.content)} bytes)")
PY
```

**Opção B — manual:** baixar uma foto de banco de imagens / google e salvar como `briefings/assets/leitao-cru.jpg`.

### 3. Rodar pipeline REAL

```bash
cd .claude/skills/douravita-ugc
MOCK_MODE=false UGC_DYNAMIC_PROMPTS=false \
  python3 scripts/skill.py \
    --briefing briefings/dona-rosa-leitao-feijoada.yaml \
    --output /tmp/dona-rosa-real \
    --state /tmp/dona-rosa-real/state.json \
    2>&1 | tee /tmp/dona-rosa-real.log
```

Estado em `/tmp/dona-rosa-real/state.json`. `--resume` retoma se interromper.

## O que esperar no log

| Sinal | Significado |
|---|---|
| `[ 2/9 ] ... [extra_ref] leitao uploaded` | Etapa 2 subiu o leitão pra catbox uma vez (deduped) |
| `[ 5/9 ] board 1/18 ... arc_role=HOOK` | Boards rodando (cap 4 refs gpt-image-2/edit) |
| `[clip N] reference-to-video falhou ... fallback para image-to-video` | Endpoint multi-ref retornou 4xx → fallback automático (não fatal) |
| `state.warnings[]` populado | Algum clip caiu no fallback. Vê `state.json` pra ler `code: multiref_fallback` |
| `endpoint_used: "reference-to-video"` em `state.clips[K]` | Multi-ref funcionou pra esse clip |
| `endpoint_used: "image-to-video"` em `state.clips[K]` | Board sem extras (legacy path) ou fallback |

## Custo estimado

| Item | N | Unit | Total |
|---|---|---|---|
| Boards (gpt-image-2/edit) | 18 | ~$0.15 | ~$2.70 |
| Clips Seedance reference-to-video | 9 (boards 1-9) | UNKNOWN | ? |
| Clips Seedance image-to-video | 9 (boards 10-18) | $0.60 | $5.40 |
| Character (gpt-image-2/text-to-image) | 3 candidates | ~$0.15 | ~$0.45 |
| Leitão geração (se usar Opção A) | 1 | ~$0.15 | $0.15 |
| **Total estimado** | | | **~$10-15** + custo multi-ref incógnito |

Budget guard hard-cap configurado em `external_guard.py`. Não vai estourar.

## Riscos conhecidos

1. **Endpoint multi-ref Seedance não validado.** Se retornar 4xx, fallback automático pra i2v single-ref. Pipeline completa mesmo assim — refs extras do leitão ignoradas naqueles clips.
2. **tracking_shot lip-sync não testado em REAL.** Camera handheld follow pode degradar sync — primeiro clip do log vai mostrar.
3. **Monologue mock chunks bug pré-existente** (32 palavras > 22 max). Não afeta REAL (LLM gera os chunks via Claude API e valida normalmente). Bug isolado em `_mock_chunks`.

## Se algo der errado

- **`MissingSecretError`** → Infisical export não rodou. Faça step 1.
- **`BriefingError [ABORT 0.X]`** → schema do briefing. Cheque `references/specs/briefing-schema.yaml`.
- **NSFW após 3 tiers** → revisar outfit + poses, restart.
- **Pipeline trava em `--resume`** → state corrupted, apague `/tmp/dona-rosa-real/state.json` e roda do zero.

## Como reverter v2 se precisar

```bash
git checkout main
# ou pra branch pre-v2:
git checkout 1f236f6
```

A branch `ugc/dynamic-prompts` está 10 commits à frente de `main`. O spec e plan vivem só na branch.

---

*Gerado overnight 2026-05-20. Para detalhes: `docs/superpowers/specs/2026-05-20-...design.md` e `docs/superpowers/plans/2026-05-20-...plan.md`.*
