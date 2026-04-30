"""CLI tests for scripts/orchestrate.py (Phase 08-02)."""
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
    return bootstrap(tmp_path, "phase8-cli", day="2026-04-30")


def set_phase(ws: Path, phase: str, status: str, **fields: object) -> None:
    with PipelineState.transaction(ws, holder_label="phase8-cli-test") as txn:
        txn.set(f"phases.{phase}.status", status)
        for key, value in fields.items():
            txn.set(f"phases.{phase}.{key}", value)


def write_yaml(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(path, yaml.safe_dump(payload, allow_unicode=True, sort_keys=False))


def complete_copy_prereqs(ws: Path) -> None:
    set_phase(ws, "phase_1_research", "completed")
    set_phase(ws, "phase_2_briefing", "completed")
    set_phase(ws, "phase_3_matriz", "completed")
    set_phase(ws, "phase_3a_copy", "completed")


def test_preflight_blocked_prints_json_and_exit_3(tmp_path: Path, capsys) -> None:
    from scripts.orchestrate import main

    ws = workspace(tmp_path)
    rc = main(["preflight", "--workspace", str(ws), "--subcommand", "copy"])
    out = json.loads(capsys.readouterr().out)

    assert rc == 3
    assert out["ok"] is False
    assert out["blocked_by"] == "missing_prerequisite"
    assert out["offers"] == ["pesquisar"]


def test_preflight_skip_review_returns_ok_warning(tmp_path: Path, capsys) -> None:
    from scripts.orchestrate import main

    ws = workspace(tmp_path)
    complete_copy_prereqs(ws)
    rc = main([
        "preflight", "--workspace", str(ws), "--subcommand", "design", "--skip-review"
    ])
    out = json.loads(capsys.readouterr().out)

    assert rc == 0
    assert out["ok"] is True
    assert out["warnings"] == ["copy review gate bypassed by --skip-review"]


def test_status_prints_readable_table(tmp_path: Path, capsys) -> None:
    from scripts.orchestrate import main

    ws = workspace(tmp_path)
    set_phase(ws, "phase_3a_copy", "in_progress", n_done=7, n_failed=1, n_pending=2, cost_usd="3.2100")
    write_yaml(ws / "copy_bank.yaml", {"entries": [{"id": "COPY_001"}], "fallbacks_pendentes": [{"cell_id": "x"}]})

    rc = main(["status", "--workspace", str(ws)])
    out = capsys.readouterr().out

    assert rc == 0
    assert "phase_3a_copy" in out
    assert "in_progress" in out
    assert "3.2100" in out
    assert "fallback" in out


def test_retomar_prints_next_target_json(tmp_path: Path, capsys) -> None:
    from scripts.orchestrate import main

    ws = workspace(tmp_path)
    set_phase(ws, "phase_1_research", "completed")
    set_phase(ws, "phase_2_briefing", "completed")
    set_phase(ws, "phase_3_matriz", "completed")
    set_phase(ws, "phase_3a_copy", "failed")

    rc = main(["retomar", "--workspace", str(ws)])
    out = json.loads(capsys.readouterr().out)

    assert rc == 0
    assert out["subcommand"] == "copy"
    assert out["phase_key"] == "phase_3a_copy"


def test_fallback_report_exits_3_when_copy_alert(tmp_path: Path, capsys) -> None:
    from scripts.orchestrate import main

    ws = workspace(tmp_path)
    write_yaml(
        ws / "copy_bank.yaml",
        {
            "entries": [{"id": f"COPY_{i:03d}"} for i in range(1, 9)],
            "fallbacks_pendentes": [{"cell_id": "a"}, {"cell_id": "b"}],
        },
    )

    rc = main(["fallback-report", "--workspace", str(ws)])
    out = json.loads(capsys.readouterr().out)

    assert rc == 3
    assert out["copy"]["human_alert"] is True
