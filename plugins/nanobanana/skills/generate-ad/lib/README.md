# Foundation libs

Sub-projeto #1 do generate-ad pipeline. Implementa toda infraestrutura transversal (`pipeline_state`, `trace_id`, `workspace`, `logger`, `external_guard`, `metrics`, `conventions`, `errors`).

Spec: `docs/superpowers/specs/2026-04-25-foundation-design.md`.

## Uso rápido (Python)

```python
from lib.workspace import bootstrap
from lib.pipeline_state import PipelineState
from decimal import Decimal

ws = bootstrap("workspace", "creatina-douravita")

with PipelineState.transaction(ws, holder_label="my_script") as txn:
    txn.set("celulas.cell_x.status", "copy_emitted")
    txn.add_decimal("phases.phase_3a_copy.cost_usd", Decimal("0.0500"))
```

## Uso via Bash (subagentes)

```bash
python lib/pipeline_state.py update \
  --workspace workspace/2026-04-25/creatina-douravita \
  --path "celulas.cell_x.status" \
  --value "copy_emitted" \
  --holder-label "copy-writer-agent"

python lib/external_guard.py charge \
  --workspace workspace/2026-04-25/creatina-douravita \
  --config /path/to/guard_config.json \
  --provider wavespeed \
  --amount-usd 0.05 \
  --phase phase_5_generate

# Register a provider failure from a shell subagent (trips the circuit breaker)
python lib/external_guard.py report-failure \
  --workspace workspace/2026-04-25/creatina-douravita \
  --config /path/to/guard_config.json \
  --provider wavespeed

python lib/logger.py emit \
  --workspace workspace/2026-04-25/creatina-douravita \
  --phase copy_build \
  --event cell_completed \
  --trace-id "creatina-douravita-..." \
  --payload '{"duration_sec": 47, "cost_usd": "0.0720"}'
```

## API surface (Foundation Remediation — T12/T17/T19)

### `SyncExternalGuard` (`lib/external_guard.py`)

Companion to `AsyncExternalGuard` for shell-callable subagents. Persists breaker state to
`<workspace>/.lock/breaker_state.json` so failures survive across process boundaries.

```python
from lib.external_guard import SyncExternalGuard
import json

config = json.load(open("guard_config.json"))
guard = SyncExternalGuard(workspace="workspace/2026-04-25/creatina-douravita", config=config)

# Check breaker before calling provider; raises CircuitBreakerOpen if open
with guard.rate_limit_sync("wavespeed"):
    result = call_wavespeed(...)

# Record a failure (increments failure count; opens breaker when threshold reached)
guard.report_failure("wavespeed")
```

| Method | Description |
|--------|-------------|
| `rate_limit_sync(provider)` | Context manager — checks persisted breaker state; raises `CircuitBreakerOpen` if open. |
| `report_failure(provider)` | Records a provider failure into persisted state. Available on both `SyncExternalGuard` and `AsyncExternalGuard`. |

### `LockTimeout` (`lib/errors.py`)

**Breaking change for legacy handlers.** `LockTimeout` is a direct subclass of `FoundationError`,
NOT of `PipelineStateCorrupted`. Any code that relied on:

```python
except PipelineStateCorrupted:   # WRONG — does NOT catch LockTimeout
    ...
```

must be updated to catch `LockTimeout` directly (or `FoundationError` to catch both):

```python
from lib.errors import LockTimeout, PipelineStateCorrupted, FoundationError

except LockTimeout:              # correct — lock contention
    ...
except PipelineStateCorrupted:   # correct — corrupt state
    ...
# or, to catch both:
except FoundationError:
    ...
```

### Breaker timestamp format duality

`CircuitBreakerOpen.opened_at` carries an ISO 8601 string whose precision depends on which guard
produced it:

| Guard | Format | Example |
|-------|--------|---------|
| `AsyncExternalGuard` (in-memory) | `%Y-%m-%dT%H:%M:%S.%fZ` (microseconds) | `2026-04-26T14:03:22.418731Z` |
| `SyncExternalGuard` (persisted) | `%Y-%m-%dT%H:%M:%SZ` (seconds) | `2026-04-26T14:03:22Z` |

Callers that compare or parse `opened_at` across guard variants must handle both formats.

## Como testar

```bash
cd plugins/nanobanana
python3.11 -m pytest tests/ -v
```

## Não cobre

Ver §13 do spec ("Não-escopo"). Schemas polimórficos, validators de copy/design, agents, etc. são sub-projetos separados.

## Limitações conhecidas

- Per-provider hard cap is enforced against per-phase cost. Works correctly when each provider charges to a unique phase (`apify→phase_1_research`, `gemini→phase_1_research`, `wavespeed→phase_5_generate`). Future work: track cost per (phase, provider).
- `warn_80pct` re-reads state outside the transaction. TOCTOU is benign (alert-only).

## Two phase namespaces

The Foundation has two parallel phase namespaces that must NOT be conflated:

1. **pipeline_state phase keys** (`phase_1_research`, `phase_3a_copy`, `phase_5_generate`, ...): lifecycle states that live in `pipeline_state.json` and the schema. Validated by `conventions.assert_valid_pipeline_phase`. Used by `external_guard.charge`, `pipeline_state.transaction.set("phases.<key>...")`, etc.

2. **logger phase topics** (`research`, `copy_build`, `design_build`, `prompt_build`, `generation`, `foundation`): event channels that route to `.log/<topic>.jsonl`. Validated by `conventions.assert_valid_log_phase`. Used by `logger.log_event`, `merge`, `tail`.

The mapping between the two is loose — multiple lifecycle phases may emit events to the same logger topic. The split is intentional.

## Debt list (deferred minor issues from 2026-04-26 review)

- `_Transaction._patches` is a dead field; spec §4.4.5 mentions registered patch ops but implementation mutates the dict directly.
- `reconcile()` does not emit the `reconciliation_rollback` / `orphan_artifact_*` events spec §4.4.9 lists.
- `metrics.py` Decimal conversion has no try/except; a malformed log entry crashes metrics.
- `assert_valid_relative_path` rejects trailing-slash paths (`"a/"`); spec §11 doesn't explicitly forbid this.
- `except Exception` in YAML reconcile swallows the underlying cause.
- Some CLI/API paths leak `ValueError`/`KeyError`/`jsonschema.ValidationError` instead of typed Foundation errors.
- `external_guard` log_event hardcodes `phase="foundation"`; could be the call_phase for richer filtering.
- `merge`/`tail` load all events into memory; consider streaming merge-sort if event volume grows past ~100k.

## Deterministic pipeline (scripts/)

After `copy_bank.yaml` and `design_bank.yaml` are populated (currently provided
as fixtures; eventually by `build_copy.py` / `build_design.py`), the deterministic
pipeline runs in 4 sequential CLI invocations:

```bash
WS=workspace/2026-04-26/creatina-douravita
CTX=$WS/context.yaml
SKILL=plugins/nanobanana/skills/generate-ad

# 1. Build prompts (zero LLM, byte-deterministic)
python $SKILL/scripts/build_prompts.py --context $CTX --workspace $WS

# 2. Generate tasks.md (idempotent; preserves [x] state on re-run)
python $SKILL/scripts/build_tasks.py --context $CTX --workspace $WS

# 3. Run executor (resumable; halts on CircuitBreakerOpen)
python $SKILL/scripts/run_tasks.py \
    --workspace $WS \
    --config $WS/external_guard.config.json \
    --provider nano-banana-pro \
    --validate \
    --max-retries 3

# 4. (optional) per-image validation outside the executor
python $SKILL/scripts/validate_image.py \
    --image $WS/output/F121-v1.png \
    --expected-pixels 1080x1350 \
    --expected-text "creatina" --expected-text "Click"
```

### Modules added (lib/)

- **format_loader** — parses `references/formats/<ID>.md` into `(frontmatter, body_md)` plus `recommended_aspect_ratio()` / `pixels_for(ar)` helpers.
- **prompt_builder** — pure function `build_prompt(criativo, copy_entry, design_entry, fmt)` → final prompt text. Deterministic: same inputs → byte-identical output.
- **tasks_md** — checkbox state machine: `parse_tasks_md(text) → list[Task]`, `write_tasks_md(tasks) → text`. Three statuses: PENDING (`[ ]`), DONE (`[x]`), FAILED (`[!] ... — error`).
- **image_provider** — `ImageProvider` Protocol; `NanoBananaProvider` wraps `scripts/generate.py`; `MockImageProvider` for tests.

### State files (per workspace)

- `tasks.md` — durable executor state, atomic-write per task.
- `prompts/<criativo_id>.txt` — generated prompt (byte-stable).
- `output/<criativo_id>.png` — rendered image.
- `.lock/breaker_state.json` — persisted circuit breaker (Foundation, T19).
- `.log/generation.jsonl` — per-task event log (Foundation logger).
