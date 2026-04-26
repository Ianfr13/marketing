# tests/test_external_guard.py
import asyncio
from decimal import Decimal
from pathlib import Path

import pytest


def _bootstrap_with_budget(tmp_path: Path):
    """Create a workspace with a state that has phase_5_generate populated."""
    from lib.workspace import bootstrap
    ws = bootstrap(tmp_path, "creatina-douravita", day="2026-04-25")
    return ws


@pytest.mark.asyncio
async def test_async_charge_updates_phase_cost(tmp_path: Path):
    from lib.external_guard import AsyncExternalGuard
    from lib.pipeline_state import PipelineState

    ws = _bootstrap_with_budget(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {
            "wavespeed": {"target": 11, "hard_cap": 25},
            "apify":     {"target": 14, "hard_cap": 25},
            "gemini":    {"target": Decimal("0.30"), "hard_cap": 1},
        },
        "alerta_humano_em_pct": 80,
    }
    guard = AsyncExternalGuard(workspace=ws, config=config)
    await guard.charge(provider="wavespeed", amount_usd=Decimal("0.05"),
                       phase="phase_5_generate", trace_id=None)

    state = PipelineState.read(ws)
    assert state.data["phases"]["phase_5_generate"]["cost_usd"] == "0.0500"


@pytest.mark.asyncio
async def test_async_charge_raises_on_hard_cap(tmp_path: Path):
    from lib.external_guard import AsyncExternalGuard
    from lib.errors import BudgetExceeded
    from lib.pipeline_state import PipelineState

    ws = _bootstrap_with_budget(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"wavespeed": {"target": 1, "hard_cap": 2}},
        "alerta_humano_em_pct": 80,
    }
    guard = AsyncExternalGuard(workspace=ws, config=config)
    # First charge: 1.5 — succeeds (1.5 <= 2.0)
    await guard.charge(provider="wavespeed", amount_usd=Decimal("1.5"),
                       phase="phase_5_generate", trace_id=None)
    # Second charge: 1.0 — would bring total to 2.5 > 2.0, must raise
    with pytest.raises(BudgetExceeded):
        await guard.charge(provider="wavespeed", amount_usd=Decimal("1.0"),
                           phase="phase_5_generate", trace_id=None)

    # Assert the rejected charge was NOT persisted — state must remain at 1.5000
    state = PipelineState.read(ws)
    assert state.data["phases"]["phase_5_generate"]["cost_usd"] == "1.5000"


@pytest.mark.asyncio
async def test_async_charge_commits_successful_increment(tmp_path: Path):
    """Two successful charges accumulate correctly in pipeline_state."""
    from lib.external_guard import AsyncExternalGuard
    from lib.pipeline_state import PipelineState

    ws = _bootstrap_with_budget(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"wavespeed": {"target": 10, "hard_cap": 20}},
        "alerta_humano_em_pct": 80,
    }
    guard = AsyncExternalGuard(workspace=ws, config=config)

    await guard.charge(provider="wavespeed", amount_usd=Decimal("0.30"),
                       phase="phase_5_generate", trace_id="trace-a")
    await guard.charge(provider="wavespeed", amount_usd=Decimal("0.45"),
                       phase="phase_5_generate", trace_id="trace-b")

    state = PipelineState.read(ws)
    assert state.data["phases"]["phase_5_generate"]["cost_usd"] == "0.7500"


@pytest.mark.asyncio
async def test_rate_limit_serializes_to_concurrency(tmp_path: Path):
    """semaphore=2 → at most 2 in flight."""
    from lib.external_guard import AsyncExternalGuard
    ws = _bootstrap_with_budget(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"wavespeed": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"wavespeed": 2},
        "alerta_humano_em_pct": 80,
    }
    guard = AsyncExternalGuard(workspace=ws, config=config)

    in_flight = 0
    peak = 0

    async def call():
        nonlocal in_flight, peak
        async with guard.rate_limit("wavespeed"):
            in_flight += 1
            peak = max(peak, in_flight)
            await asyncio.sleep(0.05)
            in_flight -= 1

    await asyncio.gather(*[call() for _ in range(8)])
    assert peak <= 2


@pytest.mark.asyncio
async def test_circuit_breaker_opens_after_5_failures(tmp_path: Path):
    from lib.external_guard import AsyncExternalGuard
    from lib.errors import CircuitBreakerOpen

    ws = _bootstrap_with_budget(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"wavespeed": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"wavespeed": 8},
        "circuit_breaker": {"failures": 5, "window_sec": 60, "open_for_sec": 300},
        "alerta_humano_em_pct": 80,
    }
    guard = AsyncExternalGuard(workspace=ws, config=config)
    for _ in range(5):
        await guard.report_failure("wavespeed")

    with pytest.raises(CircuitBreakerOpen):
        async with guard.rate_limit("wavespeed"):
            pass


def test_sync_guard_charges(tmp_path: Path):
    from decimal import Decimal
    from lib.external_guard import SyncExternalGuard
    from lib.pipeline_state import PipelineState

    ws = _bootstrap_with_budget(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"wavespeed": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"wavespeed": 1},
        "alerta_humano_em_pct": 80,
    }
    g = SyncExternalGuard(workspace=ws, config=config)
    g.charge(provider="wavespeed", amount_usd=Decimal("0.10"),
             phase="phase_5_generate", trace_id=None)
    state = PipelineState.read(ws)
    assert state.data["phases"]["phase_5_generate"]["cost_usd"] == "0.1000"


def test_cli_charge(tmp_path: Path):
    import subprocess, sys, json as _j
    cli = Path(__file__).resolve().parent.parent / "skills" / "generate-ad" / "lib" / "external_guard.py"
    ws = _bootstrap_with_budget(tmp_path)
    config_path = tmp_path / "guard_config.json"
    config_path.write_text(_j.dumps({
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"wavespeed": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"wavespeed": 1},
        "alerta_humano_em_pct": 80,
    }))
    res = subprocess.run([
        sys.executable, str(cli), "charge",
        "--workspace", str(ws),
        "--config", str(config_path),
        "--provider", "wavespeed",
        "--amount-usd", "0.05",
        "--phase", "phase_5_generate",
    ], capture_output=True, text=True)
    assert res.returncode == 0, res.stderr


@pytest.mark.asyncio
async def test_async_charge_rejects_unknown_phase(tmp_path: Path):
    from decimal import Decimal
    from lib.external_guard import AsyncExternalGuard
    from lib.errors import ConventionViolation

    ws = _bootstrap_with_budget(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"wavespeed": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"wavespeed": 1},
        "alerta_humano_em_pct": 80,
    }
    g = AsyncExternalGuard(workspace=ws, config=config)

    with pytest.raises(ConventionViolation, match="pipeline_phase"):
        await g.charge(provider="wavespeed",
                       amount_usd=Decimal("0.05"),
                       phase="research",            # logger-style name; should be phase_1_research
                       trace_id=None)
    with pytest.raises(ConventionViolation, match="pipeline_phase"):
        await g.charge(provider="wavespeed",
                       amount_usd=Decimal("0.05"),
                       phase="phase_99_bogus",
                       trace_id=None)


@pytest.mark.asyncio
async def test_circuit_breaker_open_carries_real_opened_at(tmp_path: Path):
    import asyncio
    from datetime import datetime, timezone
    from lib.external_guard import AsyncExternalGuard
    from lib.errors import CircuitBreakerOpen

    ws = _bootstrap_with_budget(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"wavespeed": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"wavespeed": 8},
        "circuit_breaker": {"failures": 5, "window_sec": 60, "open_for_sec": 300},
        "alerta_humano_em_pct": 80,
    }
    g = AsyncExternalGuard(workspace=ws, config=config)
    for _ in range(4):
        await g.report_failure("wavespeed")
    open_moment = datetime.now(timezone.utc)
    await g.report_failure("wavespeed")   # 5th failure: breaker opens here
    await asyncio.sleep(1.1)  # ensure ≥1s difference

    try:
        async with g.rate_limit("wavespeed"):
            pass
        raise AssertionError("expected CircuitBreakerOpen")
    except CircuitBreakerOpen as e:
        opened_at = datetime.strptime(e.opened_at, "%Y-%m-%dT%H:%M:%S.%fZ").replace(tzinfo=timezone.utc)
        delta_to_open = abs((open_moment - opened_at).total_seconds())
        delta_to_now  = abs((datetime.now(timezone.utc) - opened_at).total_seconds())
        # opened_at must reflect the moment the breaker opened, not now (≥1s ago)
        assert delta_to_open < 0.5, f"opened_at off by {delta_to_open}s from real open time"
        assert delta_to_now  > 1.0, f"opened_at appears to be 'now'; delta={delta_to_now}s"


@pytest.mark.asyncio
async def test_rate_limit_rechecks_breaker_after_acquire(tmp_path: Path):
    """A request that has already passed the fast-path check but is blocked on the
    semaphore must see the breaker open after acquire.

    Sequence:
      1. first_holder acquires the only semaphore permit.
      2. second_caller enters rate_limit — passes fast-path check (breaker closed) —
         blocks on semaphore.
      3. first_holder opens the breaker (report_failure) then releases the permit.
      4. second_caller wakes up with the permit; post-acquire check must raise.
    """
    from lib.external_guard import AsyncExternalGuard
    from lib.errors import CircuitBreakerOpen

    ws = _bootstrap_with_budget(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"wavespeed": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"wavespeed": 1},
        "circuit_breaker": {"failures": 1, "window_sec": 60, "open_for_sec": 300},
        "alerta_humano_em_pct": 80,
    }
    g = AsyncExternalGuard(workspace=ws, config=config)

    body_executed = False

    async def first_holder():
        async with g.rate_limit("wavespeed"):
            # Hold the permit long enough for second_caller to block on the semaphore,
            # then open the breaker before releasing.
            await asyncio.sleep(0.05)
            await g.report_failure("wavespeed")
            # Context-manager exit releases the semaphore permit.

    async def second_caller():
        nonlocal body_executed
        try:
            # Brief delay so first_holder acquires the permit first.
            await asyncio.sleep(0.01)
            # At this point the breaker is still CLOSED → fast-path passes.
            # second_caller then blocks on the semaphore until first_holder releases.
            async with g.rate_limit("wavespeed"):
                body_executed = True
        except CircuitBreakerOpen:
            pass

    await asyncio.gather(first_holder(), second_caller())
    assert body_executed is False, (
        "post-acquire breaker re-check failed: body executed despite open breaker"
    )


def test_sync_guard_breaker_persists_across_calls(tmp_path: Path):
    """5 failures via SyncExternalGuard must open the breaker for the next sync call."""
    from decimal import Decimal
    from lib.external_guard import SyncExternalGuard
    from lib.errors import CircuitBreakerOpen

    ws = _bootstrap_with_budget(tmp_path)
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"wavespeed": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"wavespeed": 1},
        "circuit_breaker": {"failures": 5, "window_sec": 60, "open_for_sec": 300},
        "alerta_humano_em_pct": 80,
    }
    g = SyncExternalGuard(workspace=ws, config=config)
    for _ in range(5):
        g.report_failure("wavespeed")
    # Next call must see the breaker open
    with pytest.raises(CircuitBreakerOpen):
        with g.rate_limit_sync("wavespeed"):
            pass


def test_persisted_breakers_atomic_save(tmp_path):
    """_save_persisted_breakers must use atomic rename, not in-place write."""
    from lib.external_guard import _save_persisted_breakers, _breaker_state_path, _load_persisted_breakers
    ws = tmp_path
    (ws / ".lock").mkdir(parents=True, exist_ok=True)
    data = {"wavespeed": {"failures": [1.0, 2.0], "opened_at": None, "opened_at_iso": None}}
    _save_persisted_breakers(ws, data)
    # The .json.tmp file should NOT remain after a successful save (rename moves it)
    p = _breaker_state_path(ws)
    tmp = p.with_suffix(".json.tmp")
    assert p.exists()
    assert not tmp.exists()
    # Round-trip
    loaded = _load_persisted_breakers(ws)
    assert loaded["wavespeed"]["failures"] == [1.0, 2.0]
