"""Emite eventos de progresso estruturados em `<state>.progress.jsonl`.

Cada chamada de `emit(state_path, step, status, **extra)` adiciona uma linha JSON
no arquivo de progress (sibling do state). Permite monitor externo (claude code,
dashboards, scripts) consumir o stream sem parsear logs de texto.

Schema da linha:
    {"ts": <unix-int>, "step": "<nome>", "status": "<nome>", **extra}

Status convencionais:
    - "start"      : etapa iniciou
    - "progress"   : sub-evento (board K/N pronto, clip K submitted, etc)
    - "ok"         : etapa concluiu com sucesso
    - "fail"       : etapa falhou (incluir field "error")
    - "done"       : pipeline completo (somente no final)

Extras úteis: url, gen_id, idx, cost_usd, duration_s.
"""
from __future__ import annotations
import json
import logging
import time
from pathlib import Path

logger = logging.getLogger(__name__)


def emit(state_path: str | Path, step: str, status: str, **extra: object) -> None:
    """Append 1 linha JSON em `<state_path>.progress.jsonl`. Silencioso em falha."""
    try:
        path = Path(f"{state_path}.progress.jsonl")
        record: dict[str, object] = {"ts": int(time.time()), "step": step, "status": status}
        record.update(extra)
        with path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
    except Exception as exc:  # noqa: BLE001 — progress nunca deve quebrar pipeline
        logger.debug("progress.emit falhou (não-fatal): %s", exc)
