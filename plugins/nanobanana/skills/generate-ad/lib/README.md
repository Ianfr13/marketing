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

python lib/logger.py emit \
  --workspace workspace/2026-04-25/creatina-douravita \
  --phase copy_build \
  --event cell_completed \
  --trace-id "creatina-douravita-..." \
  --payload '{"duration_sec": 47, "cost_usd": "0.0720"}'
```

## Como testar

```bash
cd plugins/nanobanana
python3.11 -m pytest tests/ -v
```

## Não cobre

Ver §13 do spec ("Não-escopo"). Schemas polimórficos, validators de copy/design, agents, etc. são sub-projetos separados.
