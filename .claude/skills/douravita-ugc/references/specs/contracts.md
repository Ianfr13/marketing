# Contracts — Função-nível

> Specs canônicos pra todo helper chamado pelo orquestrador. Implementação em `scripts/` deve bater 1-1 com este doc.
>
> Escopo: este arquivo fecha 4 gaps HIGH-severity identificados na auditoria do `orchestrator-spec.md` (994L) — funções referenciadas no orquestrador mas nunca declaradas. Cada seção traz signature, comportamento, inputs/outputs, edge cases e exemplo.
>
> **Stack:** Lumalabs `uni-1-max` (imagens, etapas 3 e 5) + Wavespeed Seedance 2.0 i2v (clips, etapa 6). Histórico Higgsfield em `MIGRATION.md`.

---

## Sumário

| Função | Módulo proposto | Gap fechado |
|---|---|---|
| `detect_nsfw` | `scripts/api/__init__.py` | GAP 1 — sinal NSFW unificado |
| `host_public_url` | `scripts/api/catbox.py` | BONUS — hosting público |
| `poll_luma` | `scripts/api/lumalabs.py` | GAP 4 — polling por provider |
| `poll_wavespeed` | `scripts/api/wavespeed.py` | GAP 4 — polling por provider |
| `_load_prompt_template` | `scripts/steps/_prompts.py` | GAP 3 — loader de templates |
| `build_character_prompt` | `scripts/steps/character.py` | GAP 3 — build prompts |
| `build_board_prompt` | `scripts/steps/boards.py` | GAP 3 — build prompts |
| `build_clip_prompt` | `scripts/steps/clips.py` | GAP 3 — build prompts |
| `build_board_image_refs` | `scripts/steps/boards.py` | GAP 6 — refs ordenados |
| `role_labels_text` | `scripts/steps/boards.py` | GAP 6 — labels inline |
| `build_clip_payload` | `scripts/steps/clips.py` | GAP 3 — payload Wavespeed |
| `replace_outfit_in_prompt` | `scripts/steps/nsfw_retry.py` | GAP 3 — Tier-1 NSFW |
| `simplify_poses_in_prompt` | `scripts/steps/nsfw_retry.py` | GAP 3 — Tier-2 NSFW |
| `regenerate_character_conservative` | `scripts/steps/nsfw_retry.py` | GAP 3 — Tier-3 NSFW |

---

## Convenções globais

- **Python 3.11+**. Type hints com `str | None`, `Literal[...]`, `TypedDict`.
- **`PipelineState`** = a classe definida em `scripts/state.py` (ver `orchestrator-spec.md`).
- **Strings de prompt** sempre em inglês (provider responde melhor); explanatory text neste doc em pt-BR.
- **Erros**: `NSFWError` (declarada em `references/nsfw-handling.md`, código em `scripts/api/__init__.py`) sobe a stack quando provider rejeita por moderação. Shape: `NSFWError(provider, item_id, tier, raw_signal, request_id)`. Outros erros → `RuntimeError` com contexto.
- **Logging**: print prefixado por etapa (`[ 5/9 ]`), seguir padrão do orquestrador.
- **Vocabulário "ref_position N"**: o termo `slot` aplicado a composição de canvas (era 3-slot dentro de canvas 16:9) foi deprecated pela Decisão 8 (`references/specs/decisions.md`). O termo canônico para indexar a posição de um `image_ref` no payload Luma é **`ref_position N`** (N=1 face, N=2 prev_board, N=3 product). Toda referência a "slot N" neste arquivo e em `references/prompts/boards.md` significa ref_position N — não canvas slot.

---

## `detect_nsfw(provider, response)`

**Módulo:** `scripts/api/__init__.py` (ou `scripts/api/_nsfw.py` se preferir isolar).
**Gap fechado:** GAP 1 — sinal NSFW unificado entre Luma e Wavespeed.

### Signature

```python
from typing import Literal

def detect_nsfw(
    provider: Literal["lumalabs", "wavespeed"],
    response: dict,
) -> tuple[bool, str | None]:
    """Return (is_nsfw, raw_error_signal).

    raw_error_signal é o trecho exato (failure_code ou data.error) que disparou
    a detecção — vai pro log pra calibrar a heurística do Wavespeed depois.
    """
```

### Comportamento

Inspeciona o JSON de resposta do provider e retorna `(True, signal)` se for moderação NSFW. Para Luma o sinal é determinístico (campo `failure_code`); para Wavespeed é heurístico (substring na `data.error`, porque os códigos exatos são UNKNOWN até o primeiro hit real). Não levanta exceção — é função pura de classificação, o caller decide se converte em `NSFWError`.

### Inputs

- `provider`: enum literal. Erro de programação se receber outro valor → `ValueError`.
- `response`: dict cru do `requests.Response.json()`, formatado pelo provider:
  - **Luma:** `{"id": ..., "state": "failed", "failure_code": "content_moderated", "failure_reason": "..."}`
  - **Wavespeed:** `{"code": 200, "data": {"id": ..., "status": "failed", "error": "..."}}`

### Outputs

- `(True, "content_moderated")` para Luma quando bate.
- `(True, "<lowercased error substring>")` para Wavespeed quando bate.
- `(False, None)` em todos os outros casos — inclusive jobs `completed` e jobs `failed` por motivo não-NSFW.

### Lógica por provider

**Lumalabs** (paths JSON):
- `response["state"] == "failed"` AND `response.get("failure_code") == "content_moderated"` → NSFW.
- Refund: automático (cost-safe pra retry).

**Wavespeed** (paths JSON):
- `response.get("data", {}).get("status") == "failed"` AND keyword presente em `response["data"].get("error", "").lower()`.
- **Keyword set inicial** (heurística — refinar após primeira rejeição real):
  ```python
  WAVESPEED_NSFW_KEYWORDS = ("moderat", "nsfw", "safety", "content polic", "unsafe", "inappropriate")
  ```
- Refund: UNKNOWN — provavelmente NÃO automático. Cada retry conta no budget guard.
- TODO de produção: ao receber a primeira `data.error` real de NSFW, gravar literal em `references/nsfw-handling.md` e ajustar a tupla.

### Edge cases

- `response` vazio ou sem chaves esperadas → `(False, None)`. Não é nossa responsabilidade levantar — caller já vai detectar via status code.
- Wavespeed com `data.error` `None` ou vazio → `(False, None)`.
- Luma com `failure_code` diferente (`generation_failed`, `budget_exhausted`, `output_not_found`) → `(False, None)`. Caller eleva pra `RuntimeError`.
- `provider` desconhecido → `ValueError("provider must be 'lumalabs' or 'wavespeed'")`.

### Exemplo

```python
luma_resp = {"id": "gen_x", "state": "failed", "failure_code": "content_moderated",
             "failure_reason": "skin coverage policy"}
is_nsfw, sig = detect_nsfw("lumalabs", luma_resp)
# (True, "content_moderated")

ws_resp = {"code": 200, "data": {"id": "ws_y", "status": "failed",
                                  "error": "Request rejected: content moderation policy violation"}}
is_nsfw, sig = detect_nsfw("wavespeed", ws_resp)
# (True, "request rejected: content moderation policy violation")

ws_ok = {"code": 200, "data": {"id": "ws_z", "status": "completed", "outputs": ["http://..."]}}
is_nsfw, sig = detect_nsfw("wavespeed", ws_ok)
# (False, None)
```

### Uso pelo caller (padrão recomendado)

```python
resp = requests.get(url, headers=HEADERS, timeout=30).json()
is_nsfw, sig = detect_nsfw("lumalabs", resp)
if is_nsfw:
    raise NSFWError(
        provider="luma",
        item_id=f"board_{k}",
        tier=1,
        raw_signal=sig,
        request_id=resp.get("id"),
    )
```

---

## `host_public_url(local_path, filename_hint=None)`

**Módulo:** `scripts/api/catbox.py`.
**Gap fechado:** BONUS — Luma exige URL pública (ou base64 inline ≤ 50MB); Wavespeed exige URL pública pro campo `image`.

### Histórico — host interno descartado

Probe original avaliou o asset host interno da Douravita. Resultado: Google-OAuth-gated a `@douravita.com.br` sem endpoint público de upload — todo path retorna `302 → /auth/login`. Tornaria a skill dependente de cookie de sessão exportado ou de mudança de produto. Descartado.

### Estado atual — catbox.moe é o host canônico (Decisão 6)

API aberta, sem auth obrigatória, URLs **permanentes** (sem TTL), max 200MB por arquivo. Custo: arquivos viram públicos pra sempre (IP da Douravita exposto). Aceito como interino — migrar pra R2/S3 com presigned URLs quando virar bloqueante.

**Endpoint:** `POST https://catbox.moe/user/api.php`
**Auth:** opcional via `userhash` (env `CATBOX_USERHASH`). Vazio = anônimo.
**Body:** `multipart/form-data`
  - `reqtype=fileupload` (literal)
  - `fileToUpload=@<local_path>` (arquivo binário)
  - `userhash=<CATBOX_USERHASH>` (opcional)
**Response:** `200 OK` com corpo **plain-text** = a URL final, ex: `https://files.catbox.moe/abc123.png`. **Não é JSON** — usar `r.text.strip()`.

### Signature

```python
from pathlib import Path

def upload_to_catbox(
    local_path: str | Path,
    userhash: str | None = None,
) -> str:
    """Upload local file → URL catbox.moe (permanente, pública).

    Form-data POST a https://catbox.moe/user/api.php. Sem auth se userhash=None;
    com userhash, arquivo fica tied à conta. Retorna URL plain-text do response body.

    Raises:
        FileNotFoundError: local_path não existe.
        UploadError: arquivo > 200MB ou 5xx após 3 retries com backoff.
    """


def host_public_url(
    local_path: str | Path,
    filename_hint: str | None = None,
) -> str:
    """Alias semântico mantido para compatibilidade com orchestrator-spec.

    Delega para upload_to_catbox(local_path, userhash=os.getenv("CATBOX_USERHASH")).
    `filename_hint` é ignorado — catbox renomeia para `<random_id>.<ext>`.
    """
```

### Implementação de referência

```python
import os
import requests
from pathlib import Path

class UploadError(RuntimeError):
    pass

MAX_BYTES = 200 * 1024 * 1024   # 200MB hard limit do catbox

def upload_to_catbox(local_path: str | Path, userhash: str | None = None) -> str:
    p = Path(local_path)
    if not p.exists():
        raise FileNotFoundError(p)
    if p.stat().st_size > MAX_BYTES:
        raise UploadError(f"{p} excede 200MB (catbox limit)")

    data = {"reqtype": "fileupload"}
    if userhash:
        data["userhash"] = userhash

    last_err: Exception | None = None
    for attempt, delay in enumerate([1, 2, 4], start=1):
        try:
            with p.open("rb") as fh:
                r = requests.post(
                    "https://catbox.moe/user/api.php",
                    data=data,
                    files={"fileToUpload": fh},
                    timeout=120,
                )
            if 500 <= r.status_code < 600:
                last_err = UploadError(f"catbox 5xx: {r.status_code}")
                time.sleep(delay)
                continue
            r.raise_for_status()
            url = r.text.strip()
            if not url.startswith("https://files.catbox.moe/"):
                raise UploadError(f"catbox response inesperado: {url!r}")
            return url
        except requests.RequestException as e:
            last_err = e
            time.sleep(delay)
    raise UploadError(f"catbox upload falhou após 3 tentativas: {last_err}")
```

### Inputs

- `local_path`: caminho de arquivo PNG/MP4 existente. `FileNotFoundError` se não existe.
- `userhash`: opcional. Vazio = anonymous upload (sem dono). Preenchido = tied à conta catbox da Douravita (permite delete via painel).

### Output

- `str` URL HTTPS pública, ex: `https://files.catbox.moe/abc123.png`. Permanente até delete manual.

### Edge cases

- Arquivo > 200MB → `UploadError` imediato.
- 5xx do catbox → retry com backoff exponencial 3× (1s, 2s, 4s) antes de levantar `UploadError`.
- Network error (timeout, connection refused) → mesmo retry policy.
- Response body que não começa com `https://files.catbox.moe/` → `UploadError` (catbox às vezes retorna mensagens de erro em plain-text em vez de URL).
- catbox.moe down (raro mas possível — serviço gratuito) → caller deve cair em fallback base64 para Luma; pra Wavespeed, bloqueia.

### Fallback: `inline_base64_ref(local_path)` — só para Luma

```python
def inline_base64_ref(local_path: str | Path) -> dict:
    """Para Luma image_ref: retorna {"data": "<b64>", "media_type": "image/png"}.

    Usar quando catbox.moe está indisponível. NÃO funciona para Wavespeed
    (campo `image` do i2v exige URL).
    """
    import base64, mimetypes
    p = Path(local_path)
    mt, _ = mimetypes.guess_type(str(p))
    return {
        "data": base64.b64encode(p.read_bytes()).decode("ascii"),
        "media_type": mt or "image/png",
    }
```

### Tradeoff catbox vs base64

| Critério | catbox.moe | base64 inline |
|---|---|---|
| Dependência externa | sim (serviço gratuito) | não |
| Payload Luma | ✅ leve (só URL) | ❌ +33% sobre PNG, limite 50MB total |
| Wavespeed support | ✅ funciona | ❌ não suporta |
| URL pública permanente | ✅ sim — IP exposto | n/a |
| Survives `--resume` em sessão nova | ✅ sim | n/a (refs reconstruídos) |

### Exemplo de uso

```python
# Caminho canônico — catbox para Luma e Wavespeed:
url = host_public_url("/tmp/board-04.png")
luma.submit(prompt=..., image_ref=[{"url": url}])
wavespeed.submit(image_url=url, prompt=..., generate_audio=True)

# Fallback Luma (catbox down):
ref = inline_base64_ref("/tmp/character.png")
luma.submit(prompt=..., image_ref=[ref])
```

---

## `poll_luma(gen_id, timeout=120, interval=2.0)`

**Módulo:** `scripts/api/lumalabs.py`.
**Gap fechado:** GAP 4 — polling separado por provider.

### Signature

```python
import time, requests

def poll_luma(
    gen_id: str,
    timeout: int = 120,
    interval: float = 2.0,
) -> dict:
    """Poll Luma GET /v1/generations/{gen_id} até state ∈ {completed, failed}.

    Retorna o response JSON final. TimeoutError se ultrapassar `timeout` segundos.
    """
```

### Comportamento

Loop síncrono que faz `GET` a cada `interval` segundos no endpoint Luma até o `state` virar terminal (`completed` ou `failed`). Retorna o último JSON. Não interpreta `failure_code` — o caller faz isso via `detect_nsfw` + lógica de retry.

### Endpoint

- URL: `https://agents.lumalabs.ai/v1/generations/{gen_id}`
- Headers: `Authorization: Bearer ${LUMA_AGENTS_API_KEY}`, `Content-Type: application/json`
- Request timeout (HTTP): 30s por chamada.

### Status enum

- Em movimento: `queued`, `processing`
- Terminal: `completed`, `failed`

### Backoff e erros transientes

- **Default constante** `interval=2.0` (LUMA_POLL_INTERVAL). Suficiente — geração média 30-90s ≈ 15-45 polls.
- **Future:** exponential backoff `min(interval * 1.5, 10)` — flag pra implementar depois se rate limits aparecerem. Não fazer agora.
- **5xx / 429:** retry com jitter +0.5s sem contar como conclusão. Máximo 3 5xx consecutivos antes de levantar `RuntimeError`. 429 respeita `Retry-After` header se presente.
- **ConnectionError / TimeoutError per-request:** mesma política dos 5xx (3 tries).
- Toda janela transiente CONTA pro `timeout` global da função.

### Timeout rationale

- Image jobs Luma típicos: 30-90s. Worst-case observado em benchmarks de uni-1-max: ~110s.
- Default 120s cobre p99. Override via param para boards complexos (multi-ref) ou personagem com regen.

### Edge cases

- `gen_id` inválido (404) → `RuntimeError("Luma gen_id not found: ...")` imediato, não conta retry.
- Resposta sem campo `state` → `RuntimeError` (resposta corrompida).
- `state == "failed"` é **retorno normal** — quem decide se é NSFW vs outra falha é o caller.
- Network preso > timeout → `TimeoutError(f"Luma poll timeout after {timeout}s")`.

### Exemplo

```python
sub = luma_client.submit(prompt=..., image_ref=[...])
final = poll_luma(sub["id"], timeout=120, interval=2.0)
is_nsfw, sig = detect_nsfw("lumalabs", final)
if is_nsfw:
    raise NSFWError(
        provider="luma",
        item_id="board_2",
        tier=1,
        raw_signal=sig,
        request_id=sub["id"],
    )
if final["state"] != "completed":
    raise RuntimeError(f"Luma failed: {final.get('failure_code')}")
url = final["output"][0]["url"]   # baixar imediato — TTL 1h
```

### Referência

O padrão de polling vivo está em `briefing/meta-ads/creatina/generate_wavespeed_batch.py` (função `poll()` linha 137). Reaproveitar o shape de `request_json()` + retry mas trocar URL/auth/headers.

---

## `poll_wavespeed(pred_id, timeout=600, interval=8.0)`

**Módulo:** `scripts/api/wavespeed.py`.
**Gap fechado:** GAP 4 — polling separado por provider.

### Signature

```python
def poll_wavespeed(
    pred_id: str,
    timeout: int = 600,
    interval: float = 8.0,
) -> dict:
    """Poll Wavespeed GET /api/v3/predictions/{pred_id} até status ∈ {completed, failed}.

    Retorna o response JSON final. TimeoutError se ultrapassar `timeout` segundos.
    """
```

### Comportamento

Idêntico ao `poll_luma` em estrutura — só muda endpoint, header, status enum e cadência. Espera `data.status` (não `state` plano).

### Endpoint

- URL: `https://api.wavespeed.ai/api/v3/predictions/{pred_id}`
- Headers: `Authorization: Bearer ${WAVESPEED_KEY}`, `Content-Type: application/json`
- Request timeout (HTTP): 75s por chamada (alinhado com `generate_wavespeed_batch.py`).

### Status enum

- Em movimento: `created`, `processing`
- Terminal: `completed`, `failed`

Campo acessado: `response["data"]["status"]` — **não** `response["status"]`.

### Backoff e erros transientes

- **Default constante** `interval=8.0` (WAVESPEED_POLL_INTERVAL). Seedance 15s 720p costuma demorar 3-5min — poll mais espaçado evita queimar rate limit.
- **Future:** exponential backoff opcional, mesmo flag do Luma.
- **5xx / 429:** 3 retries com jitter +1s antes de levantar.
- **Tier Bronze do WAVESPEED_KEY** = 2 jobs concorrentes (insuficiente — confirmar Silver antes de produção).

### Timeout rationale

- Seedance 2.0 i2v 15s 720p 9:16: tipicamente 3-5min (180-300s). Worst-case observado: ~8min em fila cheia.
- Default 600s = 10min, cobre p99 + retries internos. Override pra Seedance 2.0-fast (~20% mais rápido) → 480s seguro.

### Edge cases

- `pred_id` 404 → `RuntimeError`.
- `data` ausente (resposta API quebrada) → `RuntimeError("Wavespeed response missing data field")`.
- `data.outputs` vazio mas status `completed` → `RuntimeError` (não confiar — Wavespeed às vezes flutua).
- Network preso > timeout → `TimeoutError(f"Wavespeed poll timeout after {timeout}s")`.

### Exemplo

```python
sub = wavespeed_client.submit(image_url=board_url, prompt=..., duration=15, generate_audio=True)
pred_id = sub["data"]["id"]
final = poll_wavespeed(pred_id, timeout=600, interval=8.0)
is_nsfw, sig = detect_nsfw("wavespeed", final)
if is_nsfw:
    raise NSFWError(
        provider="wavespeed",
        item_id="clip_3",
        tier=1,
        raw_signal=sig,
        request_id=pred_id,
    )
if final["data"]["status"] != "completed":
    raise RuntimeError(f"Wavespeed failed: {final['data'].get('error')}")
video_url = final["data"]["outputs"][0]   # baixar imediato — TTL UNKNOWN, tratar <24h
```

### Referência

`briefing/meta-ads/creatina/generate_wavespeed_batch.py` linha 137 (`poll()`) é o padrão validado em produção da Douravita para Wavespeed. Reaproveitar diretamente — só ajustar URL pra `/predictions/` (era usado pra nano banana lá).

---

## `_load_prompt_template(kind)` — loader interno

**Módulo:** `scripts/steps/_prompts.py`.
**Gap fechado:** GAP 3 — pattern de carregamento de templates.

### Decisão

Templates em `references/prompts/*.md` são carregados **uma vez na import time** do módulo `_prompts.py`. Vantagens vs re-read per call:

- Performance: I/O zero no hot path.
- Imutabilidade: garante que dentro de um pipeline run, o template não muda mid-flight.
- Trade-off: hot-edit precisa restart do script. Aceitável — desenvolvimento usa MOCK_MODE rápido.

Se no futuro quisermos hot-edit, basta trocar o `_TEMPLATES` por `@functools.lru_cache(maxsize=8)` sobre a função — sem mudar contratos.

### Signature

```python
from pathlib import Path
from typing import Literal
import re

PromptKind = Literal["character", "boards", "clips", "monologue"]

_PROMPTS_DIR = Path(__file__).parent.parent.parent / "references" / "prompts"

def _load_prompt_template(kind: PromptKind) -> str:
    """Lê references/prompts/{kind}.md e extrai o primeiro fenced code block.

    Cacheável uma vez por import (módulo). Levanta FileNotFoundError ou
    ValueError se o markdown não tiver code block fenced.
    """
```

### Implementação de referência

```python
_FENCE_RE = re.compile(r"```(?:\w+)?\n(.*?)\n```", re.DOTALL)

def _load_prompt_template(kind: PromptKind) -> str:
    path = _PROMPTS_DIR / f"{kind}.md"
    text = path.read_text(encoding="utf-8")
    m = _FENCE_RE.search(text)
    if not m:
        raise ValueError(f"No fenced code block in {path}")
    return m.group(1).strip()

# Carrega uma vez na import:
_TEMPLATES: dict[PromptKind, str] = {
    "character": _load_prompt_template("character"),
    "boards":    _load_prompt_template("boards"),
    "clips":     _load_prompt_template("clips"),
    # monologue não usa fence — é prompt para LLM em PT-BR, ver build_monologue_prompt
}
```

### Notas

- **`monologue.md`** é estruturado em duas seções (System prompt + User prompt) — não cabe no mesmo extrator. `steps/monologue.py` lê e monta o pair separadamente. Documentar lá.
- Path resolução `Path(__file__).parent.parent.parent / "references/prompts"` assume `scripts/steps/_prompts.py`. Se layout mudar, ajustar.

---

## `build_character_prompt(template_vars)`

**Módulo:** `scripts/steps/character.py`.
**Gap fechado:** GAP 3.

### Signature

```python
from typing import TypedDict

class CharacterVars(TypedDict, total=False):
    age: int                # default 65
    ethnicity: str          # default "Brazilian"
    hair: str               # default "salt-and-pepper shoulder-length"
    outfit: str             # default modesty-safe (ver character.md)
    setting: str            # default warm neutral kitchen
    style_anchor: str       # default iPhone front-facing

def build_character_prompt(template_vars: CharacterVars) -> str:
    """Renderiza references/prompts/character.md interpolando placeholders.

    Defaults seguem `references/prompts/character.md` (tabela de variáveis).
    Sempre injeta a Universal Safety Triplet, mesmo se outfit for override
    customizado — reduz NSFW retries.
    """
```

### Comportamento

Lê o template carregado por `_load_prompt_template("character")`, faz `.format(**merged_vars)` com defaults aplicados pros placeholders faltantes. Resultado é um prompt em inglês pronto pra mandar ao Luma `uni-1-max`. Não adiciona `SAFE_OUTFIT_SUFFIX` automaticamente — isso é responsabilidade do `replace_outfit_in_prompt` nos retries NSFW.

### Inputs (do `template_vars`)

| Chave | Tipo | Default | Lido onde |
|---|---|---|---|
| `age` | int | 65 | `character.md` placeholder `{age}` |
| `ethnicity` | str | `"Brazilian"` | `{ethnicity}` |
| `hair` | str | `"salt-and-pepper shoulder-length"` | `{hair}` |
| `outfit` | str | (ver character.md, modest default) | `{outfit}` |
| `setting` | str | (ver character.md, kitchen default) | `{setting}` |
| `style_anchor` | str | (iPhone front-facing) | `{style_anchor}` |

Pode ser construído via `--target` flag (extrai age) + heurística simples no `steps/character.py` ou passado explicitamente em modo `--only-character`.

### Output

- `str` com o prompt completo em inglês, sem trailing newline, pronto pra `luma.submit(prompt=..., ...)`.

### Edge cases

- Chave não presente em `template_vars` → usar default. Não levantar.
- Chave a mais (não no template) → ignorar silenciosamente (`.format` levanta `KeyError` só pra placeholder ausente; chave extra no dict é tolerada).
- Placeholder no template não preenchido por default → `KeyError` no `.format` → erro de programação, fail-fast.

### Exemplo

```python
prompt = build_character_prompt({
    "age": 67,
    "outfit": "a closed crewneck linen shirt in soft beige, three-quarter sleeves",
})
# "A photorealistic phone-selfie portrait of a 67-year-old Brazilian woman..."

submission = luma.submit(prompt=prompt, aspect_ratio="9:16", image_ref=[])
```

### Validação invented behavior

Os defaults exatos não estão centralizados no template — `character.md` lista numa tabela markdown. Inventei a derivação no `total=False` TypedDict + merge com `_DEFAULTS` constant. **Flagged** — se o user prefere ler dinamicamente da tabela do markdown, considerar parser dedicado (não recomendado: frágil). Atual aprovação tácita: os defaults ficam codificados em `steps/character.py` como constant `_CHARACTER_DEFAULTS: CharacterVars`.

---

## `build_board_prompt(template_vars)`

**Módulo:** `scripts/steps/boards.py`.
**Gap fechado:** GAP 3.

### Signature

```python
class BoardVars(TypedDict, total=False):
    k: int                       # 1-based índice do board
    n: int                       # total de boards no pipeline
    arc_role: str                # HOOK | MAIN | REVEAL | APPLY | CLOSER | etc.
    duration: int                # segundos do clip downstream (informativo)
    character_description: str   # 1-frase derivada do character keyframe
    shot_type: str               # SELFIE | TRIPOD | MACRO
    angle: str                   # camera angle phrase
    product_pose: str            # como o produto é segurado
    action: str                  # ação física da personagem
    emotional_beat: str          # do vocabulário em boards.md
    setting_continuity: str      # default "same kitchen, same window light..."
    refs: list[dict]             # passado para role_labels_text — não vai no .format

def build_board_prompt(template_vars: BoardVars) -> str:
    """Renderiza references/prompts/boards.md + role_labels_text(refs) appendado.

    O prompt sai já com os role labels inline (ref_position 1 = face,
    ref_position 2 = prev, ref_position 3 = product) na ordem do `refs`
    array. Caller passa o mesmo `refs` pra `luma.submit(image_ref=refs)`
    pra manter a ordem coerente.
    """
```

### Comportamento

Dois passos:
1. `.format(**vars)` sobre o template fenced de `boards.md`.
2. Anexa `\n\n` + `role_labels_text(refs)` ao final, gerando as instruções inline ("The first reference is the character's face...").

A ordem dos refs em `template_vars["refs"]` define qual label cada ref_position recebe — ref_position 1 sempre face, ref_position 2 sempre prev_board (se K>1), ref_position 3 sempre product (se presente). Convencionado por `build_board_image_refs`.

### Inputs

Todos vêm do orquestrador (ver `orchestrator-spec.md` linhas 511-583). `refs` vem de `build_board_image_refs(state, board_idx)`. Mapeamento arc_role → shot_type/emotional_beat é heurística do `steps/boards.py`, não está neste contrato.

### Output

- `str` em inglês, com role labels já anexados na ordem correta.

### Edge cases

- `refs` vazio (K=1 sem produto) → ainda anexa label do ref_position 1 (face) — o pipeline garante que face sempre existe.
- `refs` com mais que 3 entradas → labels só pros primeiros 3; warning no log porque Luma aceita 9 mas convencionamos máx 3 (ver `build_board_image_refs`).
- `arc_role` desconhecido → caller já normalizou pelo `calculate_pipeline`. Se chegar lixo: usar `"MAIN"` como fallback + warning.

### Exemplo

```python
refs = build_board_image_refs(state, board_idx=4)
prompt = build_board_prompt({
    "k": 4, "n": 6, "arc_role": "REVEAL", "duration": 15,
    "character_description": "65-year-old Brazilian woman, salt-and-pepper hair",
    "shot_type": "TRIPOD", "angle": "phone on countertop at chest height",
    "product_pose": "label faces the lens fully, no tilt away from camera",
    "action": "tipping a single capsule into her open palm",
    "emotional_beat": "pleasantly surprised",
    "setting_continuity": "same warm kitchen, same window light from the left",
    "refs": refs,
})
luma.submit(prompt=prompt, aspect_ratio="9:16", image_ref=refs, web_search=False)
```

---

## `build_clip_prompt(template_vars)`

**Módulo:** `scripts/steps/clips.py`.
**Gap fechado:** GAP 3 — inclui diálogo PT-BR inline.

### Signature

```python
class ClipVars(TypedDict, total=False):
    k: int
    n: int
    visual_action: str           # do POV cadence vocabulary em clips.md
    character_action: str        # ação física durante a fala
    tone: str                    # warm | confiding | etc.
    dialogue_pt_br: str          # 1-2 linhas, ≤25 palavras (validar antes)
    ambient_audio: str           # ex: "soft kitchen ambience"

def build_clip_prompt(template_vars: ClipVars) -> str:
    """Renderiza references/prompts/clips.md com diálogo PT-BR inline.

    `dialogue_pt_br` é injetado entre aspas duplas no padrão validado:
        She speaks in Brazilian Portuguese with a warm natural accent: "..."
    Não escapa aspas internas — assume que o monologue.md não as gera.
    """
```

### Comportamento

`.format(**vars)` sobre o template fenced de `clips.md`. O placeholder `{dialogue_pt_br}` já está rodeado por aspas no template — só interpola direto. **Não modifica o diálogo**; validação de comprimento (≤25 palavras, ≤10s estimados) é responsabilidade de `steps/monologue.py` antes de chamar.

### Inputs

Mesmo padrão dos outros builds. `dialogue_pt_br` vem do segmento do monólogo já validado (`monologue_segments[k-1]["dialogue_pt_br"]`).

### Output

- `str` em inglês, com 1 substring entre aspas duplas em PT-BR. Pronto pra `wavespeed.submit(image_url=..., prompt=...)`.

### Edge cases

- Aspas duplas dentro do diálogo → `monologue.md` proíbe. Se aparecer mesmo assim, substituir por aspas simples antes de injetar (defensive). Documentar como warning.
- Diálogo > 25 palavras → `ValueError("dialogue exceeds Seedance lip-sync limit (25 words)")` ANTES de submeter. Custo Wavespeed é alto pra deixar passar.
- Diálogo vazio → fallback pra silent clip não é suportado pelo Seedance com `generate_audio=True` → `ValueError`.

### Exemplo

```python
prompt = build_clip_prompt({
    "k": 2, "n": 4,
    "visual_action": "subtle handheld sway, breathing wobble only",
    "character_action": "holding the bottle at chest height, label facing the lens",
    "tone": "confiding",
    "dialogue_pt_br": "Minha filha, com sessenta e cinco anos eu achei que cansaço era normal.",
    "ambient_audio": "soft kitchen ambience, faint refrigerator hum",
})
wavespeed.submit(image_url=board_url, prompt=prompt, duration=15,
                 aspect_ratio="9:16", resolution="720p", generate_audio=True)
```

---

## `build_board_image_refs(state, board_idx)`

**Módulo:** `scripts/steps/boards.py`.
**Gap fechado:** GAP 6 — refs ordenados (sem `@ImageN`).

### Signature

```python
def build_board_image_refs(
    state: "PipelineState",
    board_idx: int,
) -> list[dict]:
    """Build Luma image_ref array para geração de board.

    Retorna lista ordenada de {"url": "..."} dicts:
    - ref_position 1 (sempre): URL do character keyframe (face/identity ref)
    - ref_position 2 (se board_idx > 1): URL do board anterior (continuidade visual)
    - ref_position 3 (se state.state.get("product")): URL do produto (label/packaging)

    1-3 entradas dependendo da posição e da presença do produto.
    Máximo 3 — Luma aceita até 9 mas convencionamos teto baixo (cada ref a
    mais aumenta payload e dilui a influência do ref_position 1).
    """
```

### Comportamento

Pura — só lê do `state` e compõe a lista. Não faz I/O. Garante ordem determinística pros labels gerados por `role_labels_text` baterem.

### Inputs (lidos do state)

- `state.state["character"]["public_url"]` — obrigatório, levantar se ausente.
- `state.state["boards"][str(board_idx - 1)]["public_url"]` — usado se `board_idx > 1`.
- `state.state["product"]["public_url"]` — usado se presente.

### Output

```python
[
    {"url": "https://.../character.png"},                     # ref_position 1 — face
    {"url": "https://.../board-03.png"},                       # ref_position 2 — prev (opcional)
    {"url": "https://.../product.png"},                        # ref_position 3 — produto (opcional)
]
```

Entre 1 e 3 entradas. Cada dict pode também ser `{"data": "<b64>", "media_type": "image/png"}` se vier de `inline_base64_ref` em vez de URL pública — Luma aceita os dois formatos misturados.

### Edge cases

- `state` sem character → `RuntimeError("build_board_image_refs called before character keyframe")`. Pipeline está fora de ordem.
- `board_idx == 1` → retorna `[face]` (+ product se presente). Sem prev.
- `board_idx > 1` mas `boards[str(board_idx - 1)]` ausente → `RuntimeError`. Caller errado.
- Product opcional: se `state.state.get("product")` é `None`, ref_position 3 omitido. **Mas:** boards conceituais sempre mostram produto a partir do board 2 — alguns produtos não têm imagem dedicada (ex: foco em personagem). Decisão: omitir ref_position 3 sem warning, prompt cuida disso.

### Exemplo

```python
refs = build_board_image_refs(state, board_idx=4)
# [
#     {"url": "https://files.catbox.moe/char01.png"},
#     {"url": "https://files.catbox.moe/board03.png"},
#     {"url": "https://files.catbox.moe/prod01.png"},
# ]
labels = role_labels_text(refs)
prompt = build_board_prompt({..., "refs": refs}) + "\n\n" + labels
# (já feito por build_board_prompt — não duplicar)
```

---

## `role_labels_text(refs)`

**Módulo:** `scripts/steps/boards.py`.
**Gap fechado:** GAP 6 — labels prose inline.

### Signature

```python
def role_labels_text(refs: list[dict]) -> str:
    """Produz o texto inline injetado no prompt, descrevendo o papel
    semântico de cada ref. Ordem do array determina qual label cada
    ref_position recebe — função pura, não acessa state.
    """
```

### Comportamento

Concatena 1-3 strings fixas baseadas no comprimento do `refs`. Labels vêm direto de `boards.md` seção "Ref-image role labels". Texto idêntico ao validado lá.

### Output

Para `len(refs) == 1`:
```
The first reference image is the character's face — preserve her identity exactly: same eyes, nose, mouth, hairstyle, skin tone, age, and overall facial structure.
```

Para `len(refs) == 2`:
```
The first reference image is the character's face — preserve her identity exactly: same eyes, nose, mouth, hairstyle, skin tone, age, and overall facial structure.

The second reference image is the previous storyboard frame — preserve the kitchen lighting, wardrobe, props on the countertop, window position, and overall visual continuity. Compose a fresh shot that flows narratively from this one without copying the framing.
```

Para `len(refs) == 3`:
```
[ref_position 1 e 2 como acima]

The third reference image is the product packaging — match the label colors, typography, bottle shape, and cap exactly. The label must remain readable and unobscured (angle lock).
```

### Edge cases

- `len(refs) == 0` → `""` (empty string). Caller decide se isso é erro.
- `len(refs) > 3` → emite labels só pros 3 primeiros + log warning. Luma aceita refs extras mas o prompt fica diluído.
- **Convenção rígida:** ordem é Face / Previous / Product. Se o caller passar refs em outra ordem (ex: produto primeiro), os labels VÃO MENTIR pro Luma. Documentar como responsabilidade do `build_board_image_refs`.

### Exemplo

```python
refs = [{"url": "char.png"}, {"url": "prev.png"}, {"url": "prod.png"}]
print(role_labels_text(refs))
# "The first reference image is the character's face — preserve..."
# "...The third reference image is the product packaging..."
```

---

## `build_clip_payload(state, board_idx)`

**Módulo:** `scripts/steps/clips.py`.
**Gap fechado:** GAP 3 — payload Wavespeed completo.

### Signature

```python
def build_clip_payload(
    state: "PipelineState",
    board_idx: int,
) -> dict:
    """Monta o POST body completo para Wavespeed Seedance 2.0 i2v.

    Reúne: URL do board (input), prompt (com diálogo PT-BR inline),
    duração e flags. NÃO submete — só retorna o dict pronto.
    """
```

### Comportamento

Recupera URL do board, segmento do monólogo, arc_role, duração — chama `build_clip_prompt` — empacota no shape do POST body do Wavespeed. Inclui defaults (resolution=720p, generate_audio=True).

### Inputs (lidos do state)

- `state.state["boards"][str(board_idx)]["public_url"]` — input image.
- `state.state["monologue"][board_idx - 1]` — dict com `dialogue_pt_br`, `tone`, `arc_role`, `estimated_seconds`.
- `state.state["product"]` — opcional, informativo pro `ambient_audio` (não vai no payload diretamente).

### Output (dict — shape do POST body)

```python
{
    "image": "https://.../board-04.png",
    "prompt": "<rendered by build_clip_prompt>",
    "duration": 15,
    "aspect_ratio": "9:16",
    "resolution": "720p",
    "generate_audio": True,
}
```

Endpoint alvo: `POST https://api.wavespeed.ai/api/v3/bytedance/seedance-2.0/image-to-video`. Variante fast: trocar URL pra `bytedance/seedance-2.0-fast/image-to-video` (-17% custo). Decisão de variante NÃO está neste payload — fica no client `WavespeedAPI(...).submit(use_fast=False)`.

### Edge cases

- Board ainda não gerado → `RuntimeError`.
- Monólogo segment ausente → `RuntimeError`.
- `duration` calculado em `calculate_pipeline()` — sempre múltiplo válido pro Seedance (5, 10, 15s). Se cair 4s (último clip de 19s pipeline), validar Seedance suporta. **TODO:** Seedance pode rejeitar < 5s — confirmar no smoke teste; se rejeitar, padding com still frame ou redistribuir no `calculate_pipeline`.

### Exemplo

```python
payload = build_clip_payload(state, board_idx=2)
resp = requests.post(
    "https://api.wavespeed.ai/api/v3/bytedance/seedance-2.0/image-to-video",
    json=payload, headers={"Authorization": f"Bearer {WAVESPEED_KEY}"}, timeout=75,
)
```

---

## `replace_outfit_in_prompt(prompt, safe_suffix)`

**Módulo:** `scripts/steps/nsfw_retry.py`.
**Gap fechado:** GAP 3 — Tier-1 NSFW retry.

### Signature

```python
def replace_outfit_in_prompt(prompt: str, safe_suffix: str) -> str:
    """Substitui o segmento de outfit do prompt por uma versão safe.

    Se o segmento `wearing {outfit}` é encontrável (heurística regex), troca
    in-place. Caso contrário, anexa `safe_suffix` ao final do prompt como
    fallback aditivo. Sempre retorna um prompt que adiciona ou força modéstia.
    """
```

### Comportamento

Estratégia em duas fases:

1. **Substituição:** regex `r"wearing\s+[^.]+?(?=,\s+standing|\.\s|,\s+in)"` localiza o trecho de outfit no template renderizado de `character.md`. Se hit, substitui pelo `safe_suffix` em si (que já inclui "wearing ...").
2. **Append fallback:** se regex não bate (template customizado, prompt já é board com outfit embutido em outro lugar), anexa `"\n\n" + safe_suffix` ao final. Aditivo sempre funciona porque o modelo respeita instruções tardias.

### Inputs

- `prompt`: prompt original (character ou board).
- `safe_suffix`: texto safe pronto pra inserir. Defaults em `references/prompts/character.md` (`SAFE_OUTFIT_SUFFIX`) e `references/nsfw-handling.md` (`CONSERVATIVE_OUTFIT`).

### Output

- `str` prompt modificado, garantindo conteúdo de modéstia.

### Edge cases

- Outfit substring não encontrado → fallback append, sem warning (caso comum em prompts de board que não tem `wearing` literal).
- `safe_suffix` vazio → retorna `prompt` inalterado + warning no log.
- Múltiplos matches de `wearing` (improvável) → substitui só o primeiro.

### Exemplo

```python
from references.prompts import SAFE_OUTFIT_SUFFIX  # constant copy
new_prompt = replace_outfit_in_prompt(
    original_prompt,
    safe_suffix="wearing a long-sleeve crewneck top, fabric covers the collarbones fully, no skin exposed below the neckline, modest grandmother-of-Brazil aesthetic",
)
```

### Invented behavior flagged

A regex pra capturar "wearing {outfit}" é **inventada** — `character.md` não declara um pattern parseável formalmente. O risco é baixo porque o fallback append sempre roda; mas se quisermos garantir substituição vs append, melhor é manter `outfit` como variável separada e re-renderizar via `build_character_prompt({..., "outfit": SAFE_OUTFIT})`. Recomendação: **preferir re-render** sobre regex quando o caller tem acesso ao `template_vars` original. Documentar isso na docstring real.

---

## `simplify_poses_in_prompt(prompt)`

**Módulo:** `scripts/steps/nsfw_retry.py`.
**Gap fechado:** GAP 3 — Tier-2 NSFW retry.

### Signature

```python
def simplify_poses_in_prompt(prompt: str) -> str:
    """Substitui frases de ação física por versões neutras / passivas.

    Aplica série de substituições string fixas para neutralizar gestos
    interpretados como NSFW-adjacent pelo classificador. Não toca outfit,
    setting ou identity — só verbos de ação.
    """
```

### Comportamento

Aplica uma série de substituições string-based (não regex complexa) pra trocar ações dinâmicas por estáticas. Lista derivada de `boards.md` e `nsfw-handling.md`:

```python
_POSE_SIMPLIFICATIONS = [
    # (substring → replacement)
    ("opening the bottle cap with her right thumb",
     "holding the product calmly at chest height"),
    ("tipping a single capsule into her open palm",
     "holding the product calmly at chest height"),
    ("pointing at the label with her left index finger",
     "holding the product calmly at chest height"),
    ("gesturing softly with her free hand",
     "keeping her hands still and visible"),
    ("leaning in",
     "sitting straight"),
    ("arm extended in selfie pose",
     "phone steady at eye level"),
    # Pattern genérico de fallback (regex):
    # qualquer "{action}" agressivo → "holding the product calmly"
]
```

Se nenhuma substituição bate, anexa `"\n\nCalm, restrained body language. Minimal hand gestures, hands visible at chest height. No dynamic actions, no leaning, no reaching."` ao final.

### Inputs

- `prompt`: prompt em inglês (character ou board).

### Output

- `str` prompt simplificado.

### Edge cases

- Nenhum match → anexa boilerplate. Não levanta.
- Substring match parcial dentro de outra frase (raro) → tolerar; risco de over-replace é baixo dado o vocabulário curado do `boards.md`.

### Exemplo

```python
simplified = simplify_poses_in_prompt(original)
# "...She is holding the product calmly at chest height, with..."
```

### Invented behavior flagged

A lista de substituições é **derivada manualmente** de `boards.md` — não há um catálogo formal. O usuário pode querer expandir/calibrar conforme o histórico real do `nsfw_log[]`. Recomendação: armazenar `_POSE_SIMPLIFICATIONS` como constant editável no módulo + log de qual substituição bateu pra calibração futura.

---

## `regenerate_character_conservative(state)`

**Módulo:** `scripts/steps/nsfw_retry.py`.
**Gap fechado:** GAP 3 — Tier-3 NSFW retry (raro).

### Signature

```python
def regenerate_character_conservative(state: "PipelineState") -> dict:
    """Regenera o character keyframe com outfit ultra-conservador.

    Substitui o `outfit` default por `CONSERVATIVE_OUTFIT` (do nsfw-handling.md),
    submete ao Luma, atualiza state, retorna o novo character entry.
    Raro — usado só quando boards consecutivos falham por NSFW mesmo após
    Tier-1 e Tier-2 retries, e suspeita-se que o character-base disparou
    o classificador.
    """
```

### Comportamento

1. Lê `state.state["character"]["template_vars"]` se persistido (recomendado adicionar ao state pra suportar este caso); senão usa defaults do `character.md`.
2. Sobrescreve `outfit` com `CONSERVATIVE_OUTFIT`:
   ```python
   CONSERVATIVE_OUTFIT = (
       "navy button-down shirt fully buttoned to the collar, layered over a "
       "fitted cream camisole base, tucked into high-waisted dark trousers. "
       "Top fully closed at the front, fabric meeting at the collarbone, "
       "classic high-coverage fit. No exposed skin beyond neck, hands, and face."
   )
   ```
3. Chama `build_character_prompt({**old_vars, "outfit": CONSERVATIVE_OUTFIT})`.
4. Submete ao Luma (1 candidato só, sem over-generate — emergência).
5. Polla; se falhar de novo por NSFW, anexa `"\n\nIMPORTANT: fully clothed in conservative professional attire. No skin visible beyond neck, hands, face."` e retry × 2 (total 3 attempts).
6. Atualiza `state.set_character(...)` com novo URL + custo acumulado.
7. Retorna `{"gen_id": ..., "public_url": ..., "cost_usd": ...}`.

### Inputs

- `state`: PipelineState ativo. Lê `state.state["character"]` se existe (pra reusar vars); senão template_vars vão pro default.

### Output

- `dict` `{"gen_id": str, "public_url": str, "cost_usd": str}` igual ao retorno de uma geração normal de character.

### Edge cases

- 3 tentativas falham → `RuntimeError("character regen tier-3 failed — manual review")`.
- Mid-pipeline character regen invalida boards 1..K-1 já gerados → caller decide entre:
  - Opção A: regenerar boards afetados (cara mas consistente).
  - Opção B: aceitar inconsistência (vídeo final terá personagem mudando).
  Detalhe em `references/nsfw-handling.md` "O problema de consistência após regeneração".
- Budget guard pode bloquear se hard cap atingido → propagar a exception, não swallow.

### Exemplo

```python
new_char = regenerate_character_conservative(state)
print(f"Character regen: {new_char['gen_id']} (${new_char['cost_usd']})")
# Caller decide o que fazer com boards downstream.
```

### Invented behavior flagged

- **Persistência de `template_vars`** no state não está em `orchestrator-spec.md` — adicionei aqui porque sem isso o regen não consegue preservar `age`/`ethnicity`/`hair` originais. Recomendação: incluir `state.state["character"]["template_vars"]: CharacterVars` no schema do state.
- **Limite de 3 attempts internas** é convenção minha alinhada com `NSFW_RETRY_LIMITS["character"] = 3` de `nsfw-handling.md`. Confirmar se conta com o que já queimou no Tier-1/Tier-2 anterior ou se reseta. Recomendação: reseta — Tier-3 é "tentativa fresca".

---

## Resumo: chamadas dependentes

```
orquestrador (skill.py)
├── etapa 3 (character)
│   ├── build_character_prompt(template_vars)        ← GAP 3
│   ├── luma.submit(...) + poll_luma(...)            ← GAP 4
│   ├── detect_nsfw("lumalabs", resp)                ← GAP 1
│   └── on NSFW: regenerate_character_conservative   ← GAP 3 (Tier-3)
│
├── etapa 5 (boards × N)
│   ├── build_board_image_refs(state, k)             ← GAP 6
│   ├── role_labels_text(refs)                       ← GAP 6
│   ├── build_board_prompt({..., "refs": refs})      ← GAP 3
│   ├── luma.submit(image_ref=refs) + poll_luma      ← GAP 4
│   ├── detect_nsfw("lumalabs", resp)                ← GAP 1
│   └── on NSFW:
│       ├── tier-1: replace_outfit_in_prompt         ← GAP 3
│       ├── tier-2: simplify_poses_in_prompt         ← GAP 3
│       └── tier-3: regenerate_character_conservative ← GAP 3
│
├── etapa 6 (clips × N)
│   ├── build_clip_prompt(template_vars)             ← GAP 3
│   ├── build_clip_payload(state, k)                 ← GAP 3
│   ├── wavespeed.submit(...) + poll_wavespeed       ← GAP 4
│   ├── detect_nsfw("wavespeed", resp)               ← GAP 1
│   └── on NSFW:
│       ├── tier-1: build_clip_prompt + safe suffix
│       ├── tier-2: regen board (volta etapa 5)
│       └── tier-3: fail pipeline + log
│
└── hosting transversal:
    └── host_public_url(local_path) ou inline_base64_ref ← BONUS
```

---

## Open items (não bloqueantes — flag pra rounds futuros)

1. **IP exposure via catbox.moe**: arquivos hospedados ficam públicos permanentes. Refs de personagem, boards intermediários e clip final acessíveis por qualquer um com a URL. Migrar pra R2/S3 com presigned URLs (TTL curto + auth) quando virar bloqueante. Decisão atual: aceitar como interino.
2. **Wavespeed NSFW keywords**: heurística atual baseada em palavras genéricas. Primeira rejeição real vai revelar literal exato → atualizar `WAVESPEED_NSFW_KEYWORDS` em `detect_nsfw`.
3. **`template_vars` no state**: schema do state precisa ganhar `state.state["character"]["template_vars"]` pra suportar Tier-3 regen sem perder identidade.
4. **Seedance min duration**: confirmar suporte a clips < 5s (último clip de pipelines 19s/29s).
5. **`monologue.md` loader**: ainda precisa de `build_monologue_prompt(system, user, vars)` — não está aqui porque é prompt LLM (Anthropic SDK), não API de mídia. Especificar em contracts separado se quiser.

---

*Contracts spec — fecha GAP 1, 3, 4, 6 e bonus do hosting. Implementação em `scripts/` deve bater 1-1 com este doc; divergências viram patch aqui antes do código.*
