"""E2E-style regression for Phase 8 generate-ad orchestration."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml

_SKILL_DIR = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
if str(_SKILL_DIR) not in sys.path:
    sys.path.insert(0, str(_SKILL_DIR))

from lib.atomic import atomic_write_text  # noqa: E402
from lib.pipeline_state import PipelineState  # noqa: E402
from lib.workspace import bootstrap  # noqa: E402


def workspace(tmp_path: Path) -> Path:
    return bootstrap(tmp_path, "phase8-e2e", day="2026-04-30")


def set_phase(ws: Path, phase: str, status: str, **fields: object) -> None:
    with PipelineState.transaction(ws, holder_label="phase8-e2e-test") as txn:
        txn.set(f"phases.{phase}.status", status)
        for key, value in fields.items():
            txn.set(f"phases.{phase}.{key}", value)


def write_yaml(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(path, yaml.safe_dump(payload, allow_unicode=True, sort_keys=False))


def complete_pipeline_until(ws: Path, last_phase: str) -> None:
    order = [
        "phase_1_research",
        "phase_2_briefing",
        "phase_3_matriz",
        "phase_3a_copy",
        "phase_3b_design",
        "phase_4_validate",
        "phase_5_generate",
    ]
    for phase in order:
        set_phase(ws, phase, "completed")
        if phase == last_phase:
            break


def test_copy_without_research_is_blocked_and_offers_pesquisar(tmp_path: Path, capsys) -> None:
    from scripts.orchestrate import main

    ws = workspace(tmp_path)
    rc = main(["preflight", "--workspace", str(ws), "--subcommand", "copy"])
    payload = json.loads(capsys.readouterr().out)

    assert rc == 3
    assert payload["blocked_by"] == "missing_prerequisite"
    assert payload["missing"][0] == "phase_1_research"
    assert payload["offers"] == ["pesquisar"]


def test_dag_order_and_human_gates_are_enforced(tmp_path: Path, capsys) -> None:
    from scripts.orchestrate import main

    ws = workspace(tmp_path)
    set_phase(ws, "phase_1_research", "completed")

    rc = main(["preflight", "--workspace", str(ws), "--subcommand", "copy"])
    blocked_copy = json.loads(capsys.readouterr().out)
    assert rc == 3
    assert blocked_copy["missing"] == ["phase_2_briefing"]

    complete_pipeline_until(ws, "phase_3a_copy")
    rc = main(["preflight", "--workspace", str(ws), "--subcommand", "design"])
    blocked_design = json.loads(capsys.readouterr().out)
    assert rc == 3
    assert blocked_design["blocked_by"] == "human_gate"
    assert blocked_design["missing"] == ["copy_bank.aprovado_por"]

    rc = main([
        "preflight", "--workspace", str(ws), "--subcommand", "design", "--skip-review"
    ])
    bypassed_design = json.loads(capsys.readouterr().out)
    assert rc == 0
    assert bypassed_design["warnings"] == ["copy review gate bypassed by --skip-review"]

    write_yaml(ws / "copy_bank.yaml", {"aprovado_por": "ana", "entries": []})
    rc = main(["preflight", "--workspace", str(ws), "--subcommand", "design"])
    approved_design = json.loads(capsys.readouterr().out)
    assert rc == 0
    assert approved_design["ok"] is True

    set_phase(ws, "phase_3b_design", "completed")
    rc = main(["preflight", "--workspace", str(ws), "--subcommand", "validar"])
    blocked_validate = json.loads(capsys.readouterr().out)
    assert rc == 3
    assert blocked_validate["missing"] == ["design_bank.aprovado_por"]


def test_copy_fallback_alert_keeps_healthy_cells_visible(tmp_path: Path, capsys) -> None:
    from scripts.orchestrate import main

    ws = workspace(tmp_path)
    healthy = [{"id": f"COPY_{i:03d}"} for i in range(1, 9)]
    write_yaml(
        ws / "copy_bank.yaml",
        {
            "entries": healthy,
            "fallbacks_pendentes": [{"cell_id": "bad-a"}, {"cell_id": "bad-b"}],
        },
    )

    rc = main(["fallback-report", "--workspace", str(ws)])
    payload = json.loads(capsys.readouterr().out)

    assert rc == 3
    assert payload["copy"]["human_alert"] is True
    assert payload["copy"]["entry_count"] == 8
    assert payload["copy"]["fallback_count"] == 2


def test_revoked_copy_id_marks_design_for_rerun(tmp_path: Path) -> None:
    from lib.orchestration import revoked_copy_design_invalidations

    ws = workspace(tmp_path)
    write_yaml(
        ws / "copy_bank.yaml",
        {
            "entries": [
                {"id": "COPY_001", "aprovado": True},
                {"id": "COPY_002", "aprovado": False, "revogado": True},
            ]
        },
    )
    write_yaml(
        ws / "design_bank.yaml",
        {
            "entries": [
                {"id": "DESIGN_KEEP", "cell": {"copy_id": "COPY_001"}},
                {"id": "DESIGN_RERUN", "cell": {"copy_id": "COPY_002"}},
            ]
        },
    )

    assert revoked_copy_design_invalidations(ws) == [
        {"copy_id": "COPY_002", "design_id": "DESIGN_RERUN", "reason": "copy_revoked"}
    ]


def test_retomar_resumes_first_incomplete_phase_without_targeting_completed_work(
    tmp_path: Path, capsys
) -> None:
    from scripts.orchestrate import main

    ws = workspace(tmp_path)
    complete_pipeline_until(ws, "phase_3b_design")
    set_phase(ws, "phase_4_validate", "pending")

    rc = main(["retomar", "--workspace", str(ws)])
    payload = json.loads(capsys.readouterr().out)

    assert rc == 0
    assert payload["subcommand"] == "validar"
    assert payload["phase_key"] == "phase_4_validate"
    assert payload["phase_key"] != "phase_3b_design"


def test_status_renders_phase_counts_fallback_and_cost(tmp_path: Path, capsys) -> None:
    from scripts.orchestrate import main

    ws = workspace(tmp_path)
    set_phase(ws, "phase_3a_copy", "in_progress", n_done=4, n_failed=1, n_pending=5, cost_usd="8.0000")
    write_yaml(ws / "copy_bank.yaml", {"entries": [{"id": "COPY_001"}], "fallbacks_pendentes": [{"cell_id": "bad"}]})

    rc = main(["status", "--workspace", str(ws)])
    table = capsys.readouterr().out

    assert rc == 0
    assert "phase_3a_copy" in table
    assert "in_progress" in table
    assert "8.0000" in table
    assert "fallback" in table
    assert "pending" in table


def test_budget_guard_warns_blocks_allows_override_and_ignores_anthropic(
    tmp_path: Path, capsys
) -> None:
    from scripts.external_budget_guard import main

    ws = workspace(tmp_path)
    set_phase(ws, "phase_1_research", "in_progress", cost_usd="8.0000")
    rc = main([
        "--workspace", str(ws), "--provider", "gemini", "--phase", "phase_1_research",
        "--amount-usd", "0", "--target-usd", "10", "--hard-cap-usd", "20",
    ])
    warn = json.loads(capsys.readouterr().out)
    assert rc == 0
    assert warn["status"] == "warn"
    assert warn["reason"] == "target_80pct"

    set_phase(ws, "phase_1_research", "in_progress", cost_usd="12.0100")
    rc = main([
        "--workspace", str(ws), "--provider", "gemini", "--phase", "phase_1_research",
        "--amount-usd", "0", "--target-usd", "10", "--hard-cap-usd", "20",
    ])
    blocked = json.loads(capsys.readouterr().out)
    assert rc == 3
    assert blocked["reason"] == "target_120pct"

    rc = main([
        "--workspace", str(ws), "--provider", "gemini", "--phase", "phase_1_research",
        "--amount-usd", "0", "--target-usd", "10", "--hard-cap-usd", "20",
        "--allow-overrun", "gemini:13",
    ])
    allowed = json.loads(capsys.readouterr().out)
    assert rc == 0
    assert allowed["reason"] == "allow_overrun"

    rc = main([
        "--workspace", str(ws), "--provider", "anthropic", "--phase", "phase_3a_copy",
        "--amount-usd", "999", "--target-usd", "1", "--hard-cap-usd", "1",
        "--event-type", "subagent_invocation",
    ])
    ignored = json.loads(capsys.readouterr().out)
    assert rc == 0
    assert ignored["status"] == "ignored"
