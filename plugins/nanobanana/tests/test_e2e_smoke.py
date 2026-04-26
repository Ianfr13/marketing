# tests/test_e2e_smoke.py
"""End-to-end: bootstrap → state ops → reconcile → metrics."""
from decimal import Decimal
from pathlib import Path

import pytest


def test_full_lifecycle(tmp_path: Path):
    from lib.workspace import bootstrap
    from lib.pipeline_state import PipelineState, reconcile
    from lib.logger import log_event, merge
    from lib.external_guard import SyncExternalGuard
    from lib.metrics import compute

    ws = bootstrap(tmp_path, "creatina-douravita", day="2026-04-25")

    # Seed two cells
    cells = ["p1_h1_pas_f1xx-price_bofu_ig-feed", "p2_h2_pas_f1xx-price_bofu_ig-feed"]
    with PipelineState.transaction(ws, holder_label="seed") as txn:
        for cid in cells:
            txn.set(f"celulas.{cid}", {
                "status": "drafted",
                "copy_id": None, "design_id": None, "criativo_id": None,
                "trace_id": f"creatina-douravita-{cid.replace('_', '-')}-1",
                "cost_so_far_usd": "0.0000", "retries": 0, "last_error": None, "lock": None,
            })
        txn.set("phases.phase_3a_copy.status", "in_progress")
        txn.set("phases.phase_3a_copy.cost_usd", "0.0000")

    # Simulate work: charge external, log events, advance state
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"wavespeed": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"wavespeed": 1},
        "alerta_humano_em_pct": 80,
    }
    g = SyncExternalGuard(workspace=ws, config=config)
    g.charge(provider="wavespeed", amount_usd=Decimal("0.05"),
             phase="phase_5_generate", trace_id=None)

    for cid in cells:
        log_event(ws, phase="copy_build", event="cell_completed",
                  trace_id=f"creatina-douravita-{cid.replace('_','-')}-1",
                  cost_usd="0.0700", self_validation_passed=True,
                  external_validation_passed=True, retries=0, duration_sec=10)
        with PipelineState.transaction(ws, holder_label="copy_build") as txn:
            txn.set(f"celulas.{cid}.status", "copy_emitted")
            txn.set(f"celulas.{cid}.copy_id", "COPY_001" if cid.startswith("p1") else "COPY_002")

    # Without copy_bank files, reconcile should demote one step (copy_emitted → copy_in_progress)
    summary = reconcile(ws, dry_run=False)
    after = PipelineState.read(ws)
    for cid in cells:
        assert after.data["celulas"][cid]["status"] == "copy_in_progress"
        assert summary[cid]["case"] == "A"
        assert summary[cid]["to"] == "copy_in_progress"

    # Metrics work
    merge(ws, phase="copy_build")
    m = compute(ws)
    assert m["cost_per_phase"]["copy_build"] == "0.1400"


def test_e2e_post_remediation_invariants(tmp_path):
    """Smoke test that verifies the remediated invariants in one flow."""
    from decimal import Decimal
    from lib.workspace import bootstrap
    from lib.pipeline_state import PipelineState
    from lib.external_guard import SyncExternalGuard
    from lib.logger import log_event, merge, tail
    from lib.metrics import compute
    from lib.errors import (
        ConventionViolation, BudgetExceeded, CircuitBreakerOpen,
        PipelineStateCorrupted,
    )

    ws = bootstrap(tmp_path, "creatina-douravita")

    # T2: external_guard validates phase
    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"wavespeed": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"wavespeed": 1},
        "circuit_breaker": {"failures": 5, "window_sec": 60, "open_for_sec": 300},
        "alerta_humano_em_pct": 80,
    }
    g = SyncExternalGuard(workspace=ws, config=config)
    with pytest.raises(ConventionViolation):
        g.charge(provider="wavespeed", amount_usd=Decimal("0.01"),
                 phase="research",  # logger-style; rejected
                 trace_id=None)

    # T4: log_event rejects bad phase
    with pytest.raises(ConventionViolation):
        log_event(ws, phase="../../escape", event="x")

    # T8: lock audit field appears after a transaction touches a cell
    with PipelineState.transaction(ws, holder_label="seed") as txn:
        txn.set("celulas.p1_h_pas_f1_bofu_ig-feed", {
            "status": "drafted", "trace_id": "creatina-douravita-x-1",
            "cost_so_far_usd": "0.0000", "retries": 0, "last_error": None, "lock": None,
            "copy_id": None, "design_id": None, "criativo_id": None,
        })
    with PipelineState.transaction(ws, holder_label="copy-writer") as txn:
        txn.set("celulas.p1_h_pas_f1_bofu_ig-feed.status", "copy_in_progress")
    state = PipelineState.read(ws)
    assert state.data["celulas"]["p1_h_pas_f1_bofu_ig-feed"]["lock"]["holder_label"] == "copy-writer"

    # T10: updated_at refreshes
    assert state.data["updated_at"] != state.data["created_at"]

    # T18: metrics surface external_cost_per_provider after a charge
    g.charge(provider="wavespeed", amount_usd=Decimal("0.05"),
             phase="phase_5_generate", trace_id=None)
    merge(ws, phase="foundation")
    out = compute(ws)
    assert out["external_cost_per_provider"]["wavespeed"] == "0.0500"

    # T19: persisted breaker — 5 failures + next call raises
    for _ in range(5):
        g.report_failure("wavespeed")
    with pytest.raises(CircuitBreakerOpen):
        with g.rate_limit_sync("wavespeed"):
            pass
