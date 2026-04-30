"""CLI tests for scripts/external_budget_guard.py (Phase 08-02)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

_SKILL_DIR = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
if str(_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(_SKILL_DIR))

from lib.pipeline_state import PipelineState  # noqa: E402
from lib.workspace import bootstrap  # noqa: E402


def workspace(tmp_path: Path) -> Path:
    return bootstrap(tmp_path, "phase8-budget", day="2026-04-30")


def set_cost(ws: Path, phase: str, cost: str) -> None:
    with PipelineState.transaction(ws, holder_label="phase8-budget-test") as txn:
        txn.set(f"phases.{phase}.status", "in_progress")
        txn.set(f"phases.{phase}.cost_usd", cost)


def test_budget_guard_blocks_above_120pct(tmp_path: Path, capsys) -> None:
    from scripts.external_budget_guard import main

    ws = workspace(tmp_path)
    set_cost(ws, "phase_1_research", "12.0100")
    rc = main([
        "--workspace", str(ws), "--provider", "gemini", "--phase", "phase_1_research",
        "--amount-usd", "0", "--target-usd", "10", "--hard-cap-usd", "20",
    ])
    out = json.loads(capsys.readouterr().out)

    assert rc == 3
    assert out["status"] == "block"
    assert out["reason"] == "target_120pct"


def test_budget_guard_accepts_allow_overrun(tmp_path: Path, capsys) -> None:
    from scripts.external_budget_guard import main

    ws = workspace(tmp_path)
    set_cost(ws, "phase_1_research", "12.5000")
    rc = main([
        "--workspace", str(ws), "--provider", "gemini", "--phase", "phase_1_research",
        "--amount-usd", "0", "--target-usd", "10", "--hard-cap-usd", "20",
        "--allow-overrun", "gemini:13",
    ])
    out = json.loads(capsys.readouterr().out)

    assert rc == 0
    assert out["status"] == "warn"
    assert out["reason"] == "allow_overrun"


def test_budget_guard_ignores_subagent_invocation(tmp_path: Path, capsys) -> None:
    from scripts.external_budget_guard import main

    ws = workspace(tmp_path)
    rc = main([
        "--workspace", str(ws), "--provider", "anthropic", "--phase", "phase_3a_copy",
        "--amount-usd", "999", "--target-usd", "1", "--hard-cap-usd", "1",
        "--event-type", "subagent_invocation",
    ])
    out = json.loads(capsys.readouterr().out)

    assert rc == 0
    assert out["status"] == "ignored"
    assert out["reason"] == "anthropic_out_of_scope"
