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
