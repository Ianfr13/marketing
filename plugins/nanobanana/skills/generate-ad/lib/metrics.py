"""Read-only metrics derived from .log/<phase>.jsonl. Spec §6.5.

NEVER mutates state, NEVER takes locks.
"""
from __future__ import annotations

from collections import defaultdict
from decimal import Decimal
from pathlib import Path

from .logger import tail


PHASES = ["research", "copy_build", "design_build", "prompt_build", "generation", "foundation"]


def compute(workspace: Path) -> dict:
    rows_by_phase = {p: tail(workspace, phase=p) for p in PHASES}

    completed = [r for rows in rows_by_phase.values() for r in rows if r.get("event") == "cell_completed"]
    total = len(completed)
    discrepant = sum(1 for r in completed
                     if r.get("self_validation_passed") != r.get("external_validation_passed"))
    discrepancy_rate = (discrepant / total) if total else 0.0
    retry_rate = (sum(int(r.get("retries", 0)) for r in completed) / total) if total else 0.0

    fallback = sum(1 for rows in rows_by_phase.values() for r in rows
                   if r.get("event") == "cell_manual_fallback")
    fallback_rate = (fallback / total) if total else 0.0

    cost_per_phase: dict[str, str] = {}
    for phase, rows in rows_by_phase.items():
        total_cost = Decimal("0.0000")
        for r in rows:
            if r.get("event") == "cell_completed":
                total_cost += Decimal(r.get("cost_usd", "0.0000"))
        cost_per_phase[phase] = f"{total_cost:.4f}"

    latency: dict[str, dict[str, float]] = {}
    for phase, rows in rows_by_phase.items():
        durs = sorted(float(r.get("duration_sec", 0)) for r in rows if r.get("event") == "cell_completed")
        if durs:
            def pct(p, _durs=durs):
                idx = max(0, min(len(_durs) - 1, int(round(p / 100 * (len(_durs) - 1)))))
                return _durs[idx]
            latency[phase] = {"p50": pct(50), "p95": pct(95), "p99": pct(99)}

    external_cost_per_provider: dict[str, str] = {}
    foundation_rows = rows_by_phase.get("foundation", [])
    acc: dict[str, Decimal] = defaultdict(lambda: Decimal("0.0000"))
    for r in foundation_rows:
        if r.get("event") == "external_budget.charged":
            try:
                acc[r["provider"]] += Decimal(r.get("amount_usd", "0.0000"))
            except (KeyError, ValueError):
                continue
    for provider, total in acc.items():
        external_cost_per_provider[provider] = f"{total:.4f}"

    return {
        "discrepancy_rate": discrepancy_rate,
        "retry_rate": retry_rate,
        "fallback_rate": fallback_rate,
        "cost_per_phase": cost_per_phase,
        "latency": latency,
        "external_cost_per_provider": external_cost_per_provider,
    }
