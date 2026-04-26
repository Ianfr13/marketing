"""Tests for lib/metrics.py — read-only derived metrics. Spec §6.5."""
from pathlib import Path
import pytest


def test_discrepancy_rate(tmp_path: Path):
    from lib.workspace import bootstrap
    from lib.logger import log_event
    from lib.metrics import compute

    ws = bootstrap(tmp_path, "creatina-douravita", day="2026-04-25")
    for sv, ev in [(True, True), (True, True), (True, False), (False, True)]:
        log_event(ws, phase="copy_build", event="cell_completed",
                  trace_id="t-x", self_validation_passed=sv, external_validation_passed=ev,
                  duration_sec=1, retries=0, cost_usd="0.0100")

    m = compute(ws)
    assert m["discrepancy_rate"] == pytest.approx(0.5)


def test_cost_per_phase(tmp_path: Path):
    from lib.workspace import bootstrap
    from lib.logger import log_event
    from lib.metrics import compute

    ws = bootstrap(tmp_path, "creatina-douravita", day="2026-04-25")
    log_event(ws, phase="copy_build", event="cell_completed", trace_id="x",
              cost_usd="0.0500", self_validation_passed=True,
              external_validation_passed=True, retries=0, duration_sec=1)
    log_event(ws, phase="copy_build", event="cell_completed", trace_id="y",
              cost_usd="0.0700", self_validation_passed=True,
              external_validation_passed=True, retries=0, duration_sec=1)
    m = compute(ws)
    assert m["cost_per_phase"]["copy_build"] == "0.1200"


def test_retry_rate(tmp_path: Path):
    from lib.workspace import bootstrap
    from lib.logger import log_event
    from lib.metrics import compute

    ws = bootstrap(tmp_path, "creatina-douravita", day="2026-04-25")
    log_event(ws, phase="research", event="cell_completed", trace_id="a",
              cost_usd="0.0100", self_validation_passed=True,
              external_validation_passed=True, retries=2, duration_sec=3)
    log_event(ws, phase="research", event="cell_completed", trace_id="b",
              cost_usd="0.0100", self_validation_passed=True,
              external_validation_passed=True, retries=0, duration_sec=1)
    m = compute(ws)
    assert m["retry_rate"] == pytest.approx(1.0)  # (2+0)/2


def test_fallback_rate(tmp_path: Path):
    from lib.workspace import bootstrap
    from lib.logger import log_event
    from lib.metrics import compute

    ws = bootstrap(tmp_path, "creatina-douravita", day="2026-04-25")
    log_event(ws, phase="generation", event="cell_completed", trace_id="c",
              cost_usd="0.0100", self_validation_passed=True,
              external_validation_passed=True, retries=0, duration_sec=1)
    log_event(ws, phase="generation", event="cell_manual_fallback", trace_id="d")
    m = compute(ws)
    assert m["fallback_rate"] == pytest.approx(1.0)  # 1 fallback / 1 completed


def test_latency_percentiles(tmp_path: Path):
    from lib.workspace import bootstrap
    from lib.logger import log_event
    from lib.metrics import compute

    ws = bootstrap(tmp_path, "creatina-douravita", day="2026-04-25")
    for dur in [1.0, 2.0, 3.0, 4.0, 5.0]:
        log_event(ws, phase="prompt_build", event="cell_completed", trace_id="e",
                  cost_usd="0.0100", self_validation_passed=True,
                  external_validation_passed=True, retries=0, duration_sec=dur)
    m = compute(ws)
    lat = m["latency"]["prompt_build"]
    assert lat["p50"] == pytest.approx(3.0)
    assert "p95" in lat
    assert "p99" in lat


def test_empty_workspace(tmp_path: Path):
    from lib.workspace import bootstrap
    from lib.metrics import compute

    ws = bootstrap(tmp_path, "creatina-douravita", day="2026-04-25")
    m = compute(ws)
    assert m["discrepancy_rate"] == 0.0
    assert m["retry_rate"] == 0.0
    assert m["fallback_rate"] == 0.0
    # All phases present, all zero cost
    for phase in ["research", "copy_build", "design_build", "prompt_build", "generation", "foundation"]:
        assert m["cost_per_phase"][phase] == "0.0000"
    assert m["latency"] == {}


def test_metrics_includes_external_cost_per_provider(tmp_path):
    from decimal import Decimal
    from lib.workspace import bootstrap
    from lib.external_guard import AsyncExternalGuard
    from lib.logger import merge
    from lib.metrics import compute
    import asyncio

    ws = bootstrap(tmp_path, "creatina-douravita")
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {
            "wavespeed": {"target": 1, "hard_cap": 100},
            "gemini":    {"target": 1, "hard_cap": 100},
        },
        "concorrencia_externa": {"wavespeed": 1, "gemini": 1},
        "alerta_humano_em_pct": 80,
    }
    g = AsyncExternalGuard(workspace=ws, config=config)
    asyncio.run(g.charge(provider="wavespeed", amount_usd=Decimal("0.05"),
                          phase="phase_5_generate", trace_id=None))
    asyncio.run(g.charge(provider="gemini", amount_usd=Decimal("0.02"),
                          phase="phase_1_research", trace_id=None))
    merge(ws, phase="foundation")

    out = compute(ws)
    assert "external_cost_per_provider" in out
    assert out["external_cost_per_provider"]["wavespeed"] == "0.0500"
    assert out["external_cost_per_provider"]["gemini"]    == "0.0200"
