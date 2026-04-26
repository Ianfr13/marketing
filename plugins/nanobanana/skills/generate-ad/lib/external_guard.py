"""External API budget + rate limit + circuit breaker.

Spec §8 (budget) and §9 (rate limit + breaker). Async-native core; sync wrapper (§8.2/§9.2) and
Bash CLI included.
"""
from __future__ import annotations

import asyncio
import contextlib
import sys
import time as _t
from dataclasses import dataclass, field
from decimal import Decimal
from pathlib import Path
from typing import Any

# Support both `python -m lib.external_guard` (package) and `python external_guard.py` (direct).
if __name__ == "__main__" and __package__ is None:
    # Insert the parent dir (lib's parent = skill root) so absolute imports work.
    _HERE = Path(__file__).resolve().parent
    _SKILL_ROOT = str(_HERE.parent)
    if _SKILL_ROOT not in sys.path:
        sys.path.insert(0, _SKILL_ROOT)
    from lib.conventions import assert_valid_pipeline_phase
    from lib.errors import BudgetExceeded, CircuitBreakerOpen
    from lib.logger import log_event
    from lib.pipeline_state import PipelineState
else:
    from .conventions import assert_valid_pipeline_phase
    from .errors import BudgetExceeded, CircuitBreakerOpen
    from .logger import log_event
    from .pipeline_state import PipelineState


@dataclass
class _BreakerState:
    failures: list[float] = field(default_factory=list)
    opened_at: float | None = None          # monotonic
    opened_at_iso: str | None = None        # wall-clock ISO 8601


@dataclass
class AsyncExternalGuard:
    workspace: Path
    config: dict
    _provider_caps: dict[str, dict] = field(init=False)
    _semaphores: dict[str, asyncio.Semaphore] = field(init=False)
    _breakers: dict[str, _BreakerState] = field(init=False)
    _cb_failures: int = field(init=False)
    _cb_window: float = field(init=False)
    _cb_open_for: float = field(init=False)

    def __post_init__(self):
        self._provider_caps = {p: {
            "target": Decimal(str(v["target"])),
            "hard_cap": Decimal(str(v["hard_cap"])),
        } for p, v in self.config["per_provider"].items()}
        conc = self.config.get("concorrencia_externa", {})
        self._semaphores = {
            p: asyncio.Semaphore(int(conc.get(p, 1))) for p in self._provider_caps
        }
        self._breakers = {p: _BreakerState() for p in self._provider_caps}
        cb = self.config.get("circuit_breaker", {"failures": 5, "window_sec": 60, "open_for_sec": 300})
        self._cb_failures = int(cb["failures"])
        self._cb_window = float(cb["window_sec"])
        self._cb_open_for = float(cb["open_for_sec"])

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

        # Validate phase against the pipeline_state namespace (not the logger namespace).
        # See conventions.PIPELINE_PHASE_KEYS for the allowlist.
        assert_valid_pipeline_phase(phase)

        cap = self._provider_caps[provider]

        # Phase argument is a pipeline_state phase key (e.g., "phase_1_research"),
        # NOT a logger topic. See lib/README.md and conventions.PIPELINE_PHASE_KEYS.
        #
        # Per-provider hard caps are enforced against per-phase cost.
        # This works correctly when each provider charges to a unique phase
        # (the intended use case: apify→phase_1_research, gemini→phase_1_research,
        # wavespeed→phase_5_generate). If two providers ever charge to the same
        # phase, the cap check uses the combined phase cost and may falsely raise
        # BudgetExceeded for the second provider even though it is under its
        # individual cap. Future work: track cost per (phase, provider) in
        # pipeline_state.
        def _do_transaction():
            with PipelineState.transaction(self.workspace, holder_label="external_guard.charge") as txn:
                phase_data = txn.data["phases"][phase]
                current = Decimal(phase_data["cost_usd"]) if "cost_usd" in phase_data else Decimal("0")
                would_be = current + amount_usd
                if would_be > cap["hard_cap"]:
                    # Raise inside the transaction — triggers rollback (no commit).
                    raise BudgetExceeded(
                        provider=provider,
                        used=f"{would_be:.4f}",
                        cap=f"{cap['hard_cap']:.4f}",
                    )
                if "cost_usd" in phase_data:
                    txn.add_decimal(f"phases.{phase}.cost_usd", amount_usd)
                else:
                    txn.set(f"phases.{phase}.cost_usd", f"{amount_usd:.4f}")

        await asyncio.to_thread(_do_transaction)

        # Commit succeeded — emit log event.
        log_event(self.workspace, phase="foundation", event="external_budget.charged",
                  provider=provider, amount_usd=f"{amount_usd:.4f}",
                  call_phase=phase, trace_id=trace_id or "")

        # Warn if approaching target threshold.
        state = PipelineState.read(self.workspace)
        used = Decimal(state.data["phases"][phase].get("cost_usd", "0"))
        if used >= cap["target"] * Decimal(self.config.get("alerta_humano_em_pct", 80)) / Decimal(100):
            log_event(self.workspace, phase="foundation",
                      event="external_budget.warn_80pct",
                      provider=provider, used=f"{used:.4f}",
                      target=f"{cap['target']:.4f}")

    @contextlib.asynccontextmanager
    async def rate_limit(self, provider: str):
        if provider not in self._semaphores:
            raise ValueError(f"unknown provider: {provider!r}")
        # Fast-path check (saves a permit if breaker is already open).
        self._check_breaker(provider)
        async with self._semaphores[provider]:
            # Re-check after acquire — the breaker may have opened during the wait.
            self._check_breaker(provider)
            yield

    async def report_failure(self, provider: str) -> None:
        st = self._breakers[provider]
        now = _t.monotonic()
        st.failures = [t for t in st.failures if now - t <= self._cb_window]
        st.failures.append(now)
        if len(st.failures) >= self._cb_failures and st.opened_at is None:
            st.opened_at = now
            import datetime as _dt
            st.opened_at_iso = _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
            log_event(self.workspace, phase="foundation",
                      event="external_rate_limiter.circuit_breaker_open",
                      provider=provider, opened_at=st.opened_at_iso)

    def _check_breaker(self, provider: str) -> None:
        st = self._breakers[provider]
        if st.opened_at is None:
            return
        now = _t.monotonic()
        if now - st.opened_at >= self._cb_open_for:
            st.opened_at = None
            st.opened_at_iso = None
            st.failures = []
            log_event(self.workspace, phase="foundation",
                      event="external_rate_limiter.circuit_breaker_closed",
                      provider=provider)
            return
        seconds_left = max(0, int(self._cb_open_for - (now - st.opened_at)))
        retries_until = f"{seconds_left}s"
        raise CircuitBreakerOpen(provider=provider, opened_at=st.opened_at_iso or "", retries_until=retries_until)


class SyncExternalGuard:
    """Synchronous wrapper around AsyncExternalGuard for shell-callable use.

    Each method creates a fresh AsyncExternalGuard to avoid stale event-loop state
    across asyncio.run() boundaries.

    NOTE: Circuit breaker state is in-memory and per-process. SyncExternalGuard
    creates a fresh AsyncExternalGuard per call (via _new_async()), so breaker
    state DOES NOT persist across sync invocations. If you need cross-invocation
    breaker enforcement, use AsyncExternalGuard directly within a long-lived
    async process (e.g., the orchestrator). Subagents invoking the CLI on each
    charge will not benefit from the circuit breaker.
    """

    def __init__(self, workspace: Path, config: dict) -> None:
        self.workspace = workspace
        self.config = config

    def _new_async(self) -> AsyncExternalGuard:
        return AsyncExternalGuard(workspace=self.workspace, config=self.config)

    def charge(self, *, provider: str, amount_usd: Decimal, phase: str,
               trace_id: str | None) -> None:
        asyncio.run(self._new_async().charge(
            provider=provider, amount_usd=amount_usd, phase=phase, trace_id=trace_id,
        ))

    @contextlib.contextmanager
    def rate_limit_sync(self, provider: str):
        """Sync context manager — no-op semaphore (cross-run semantics undefined); checks breaker."""
        guard = self._new_async()
        guard._check_breaker(provider)
        yield


def main(argv=None) -> int:
    import argparse
    import json as _json

    parser = argparse.ArgumentParser(prog="external_guard.py")
    sub = parser.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("charge")
    c.add_argument("--workspace", type=Path, required=True)
    c.add_argument("--config", type=Path, required=True)
    c.add_argument("--provider", required=True)
    c.add_argument("--amount-usd", required=True)
    c.add_argument("--phase", required=True)
    c.add_argument("--trace-id", default=None)

    args = parser.parse_args(argv)
    if args.cmd == "charge":
        config = _json.loads(Path(args.config).read_text())
        g = SyncExternalGuard(workspace=args.workspace, config=config)
        g.charge(
            provider=args.provider,
            amount_usd=Decimal(args.amount_usd),
            phase=args.phase,
            trace_id=args.trace_id,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
