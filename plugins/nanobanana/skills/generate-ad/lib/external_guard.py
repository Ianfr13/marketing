"""External API budget + rate limit + circuit breaker.

Spec §8 (budget) and §9 (rate limit + breaker). Async-native core; sync wrapper in next task.
"""
from __future__ import annotations

import asyncio
from dataclasses import dataclass, field
from decimal import Decimal
from pathlib import Path
from typing import Any

from .errors import BudgetExceeded
from .logger import log_event
from .pipeline_state import PipelineState


@dataclass
class AsyncExternalGuard:
    workspace: Path
    config: dict
    _provider_caps: dict[str, dict] = field(init=False)

    def __post_init__(self):
        self._provider_caps = {p: {
            "target": Decimal(str(v["target"])),
            "hard_cap": Decimal(str(v["hard_cap"])),
        } for p, v in self.config["per_provider"].items()}

    @classmethod
    def from_context(cls, workspace: Path) -> "AsyncExternalGuard":
        # Production loader will read context.md defaults; for tests we accept explicit config.
        raise NotImplementedError("from_context: implement once context.md schema is finalized in #4")

    async def charge(self, *, provider: str, amount_usd: Decimal, phase: str,
                     trace_id: str | None) -> None:
        if provider not in self._provider_caps:
            raise ValueError(f"unknown provider: {provider!r}")
        if not isinstance(amount_usd, Decimal):
            raise TypeError(f"amount_usd must be Decimal, got {type(amount_usd).__name__}")

        # Update phase cost atomically; reject if past hard_cap for this provider after charge.
        def _do_transaction():
            with PipelineState.transaction(self.workspace, holder_label="external_guard") as txn:
                if "cost_usd" in txn.data["phases"][phase]:
                    txn.add_decimal(f"phases.{phase}.cost_usd", amount_usd)
                else:
                    txn.set(f"phases.{phase}.cost_usd", f"{amount_usd:.4f}")

        await asyncio.to_thread(_do_transaction)

        # Compute provider cumulative from foundation.jsonl (charges always log)
        log_event(self.workspace, phase="foundation", event="external_budget.charged",
                  provider=provider, amount_usd=f"{amount_usd:.4f}",
                  call_phase=phase, trace_id=trace_id or "")
        used = self._provider_used(provider)
        cap = self._provider_caps[provider]
        if used >= cap["hard_cap"]:
            log_event(self.workspace, phase="foundation",
                      event="external_budget.hard_cap_hit",
                      provider=provider, used=f"{used:.4f}", cap=f"{cap['hard_cap']:.4f}")
            raise BudgetExceeded(provider=provider, used=f"{used:.4f}",
                                 cap=f"{cap['hard_cap']:.4f}")
        if used >= cap["target"] * Decimal(self.config.get("alerta_humano_em_pct", 80)) / Decimal(100):
            log_event(self.workspace, phase="foundation",
                      event="external_budget.warn_80pct",
                      provider=provider, used=f"{used:.4f}",
                      target=f"{cap['target']:.4f}")

    def _provider_used(self, provider: str) -> Decimal:
        # Sum all foundation.jsonl charge events for this provider.
        from .logger import tail
        rows = tail(self.workspace, phase="foundation")
        total = Decimal("0.0000")
        for r in rows:
            if r.get("event") == "external_budget.charged" and r.get("provider") == provider:
                total += Decimal(r.get("amount_usd", "0.0000"))
        return total.quantize(Decimal("0.0001"))
