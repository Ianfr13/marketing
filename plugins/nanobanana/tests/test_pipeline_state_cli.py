# tests/test_pipeline_state_cli.py
"""CLI integration tests for pipeline_state.py (Task 13).

Tests exercise the CLI via subprocess so the full argparse + main() path is hit.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest


PS_CLI = Path(__file__).resolve().parent.parent / "skills" / "generate-ad" / "lib" / "pipeline_state.py"


def _bootstrap(tmp_path: Path):
    from lib.pipeline_state import atomic_write, compute_checksum
    state = {
        "_warning": "x", "_checksum_sha256": "",
        "campanha_slug": "creatina-douravita", "pipeline_version": "2.0",
        "context_hash": None, "trace_id_root": "creatina-douravita-x",
        "created_at": "2026-04-25T14:00:00.000Z",
        "updated_at": "2026-04-25T14:00:00.000Z",
        "phases": {f"phase_{n}": {"status": "pending"} for n in [
            "1_research", "2_briefing", "3_matriz", "3a_copy", "3b_design", "4_validate", "5_generate"
        ]},
        "celulas": {}, "alerts": [],
    }
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(tmp_path / "pipeline_state.json", state)


def test_cli_update_status(tmp_path: Path):
    _bootstrap(tmp_path)
    # Seed a cell via a Python transaction (CLI doesn't support arbitrary cell creation in v1)
    from lib.pipeline_state import PipelineState
    cell = "p1_h_f_fa_bofu_ig-feed"
    with PipelineState.transaction(tmp_path, holder_label="seed") as txn:
        txn.set(f"celulas.{cell}", {
            "status": "drafted",
            "copy_id": None, "design_id": None, "criativo_id": None,
            "trace_id": "creatina-douravita-p1-h-f-fa-bofu-ig-feed-1",
            "cost_so_far_usd": "0.0000", "retries": 0, "last_error": None, "lock": None,
        })
    res = subprocess.run([
        sys.executable, str(PS_CLI), "update",
        "--workspace", str(tmp_path),
        "--path", f"celulas.{cell}.status",
        "--value", "copy_emitted",
        "--holder-label", "test",
    ], capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
    after = PipelineState.read(tmp_path)
    assert after.data["celulas"][cell]["status"] == "copy_emitted"


def test_cli_batch_atomic(tmp_path: Path):
    _bootstrap(tmp_path)
    from lib.pipeline_state import PipelineState
    cell = "p1_h_f_fa_bofu_ig-feed"
    with PipelineState.transaction(tmp_path, holder_label="seed") as txn:
        txn.set(f"celulas.{cell}", {
            "status": "drafted",
            "copy_id": None, "design_id": None, "criativo_id": None,
            "trace_id": "creatina-douravita-p1-h-f-fa-bofu-ig-feed-1",
            "cost_so_far_usd": "0.0000", "retries": 0, "last_error": None, "lock": None,
        })
    batch = f'set celulas.{cell}.status "copy_emitted"\nset celulas.{cell}.copy_id "COPY_001"\n'
    res = subprocess.run([
        sys.executable, str(PS_CLI), "batch",
        "--workspace", str(tmp_path),
        "--holder-label", "test",
    ], input=batch, capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
    after = PipelineState.read(tmp_path)
    assert after.data["celulas"][cell]["copy_id"] == "COPY_001"


def test_cli_increment(tmp_path: Path):
    _bootstrap(tmp_path)
    from lib.pipeline_state import PipelineState
    cell = "p1_h_f_fa_bofu_ig-feed"
    with PipelineState.transaction(tmp_path, holder_label="seed") as txn:
        txn.set(f"celulas.{cell}", {
            "status": "drafted",
            "copy_id": None, "design_id": None, "criativo_id": None,
            "trace_id": "creatina-douravita-p1-h-f-fa-bofu-ig-feed-1",
            "cost_so_far_usd": "0.0000", "retries": 0, "last_error": None, "lock": None,
        })
    res = subprocess.run([
        sys.executable, str(PS_CLI), "increment",
        "--workspace", str(tmp_path),
        "--path", f"celulas.{cell}.retries",
        "--by", "2",
        "--holder-label", "test",
    ], capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
    after = PipelineState.read(tmp_path)
    assert after.data["celulas"][cell]["retries"] == 2


def test_cli_reconcile_dry_run(tmp_path: Path):
    _bootstrap(tmp_path)
    from lib.pipeline_state import PipelineState
    cell = "p1_h_f_fa_bofu_ig-feed"
    with PipelineState.transaction(tmp_path, holder_label="seed") as txn:
        txn.set(f"celulas.{cell}", {
            "status": "drafted",
            "copy_id": None, "design_id": None, "criativo_id": None,
            "trace_id": "creatina-douravita-p1-h-f-fa-bofu-ig-feed-1",
            "cost_so_far_usd": "0.0000", "retries": 0, "last_error": None, "lock": None,
        })
    res = subprocess.run([
        sys.executable, str(PS_CLI), "reconcile",
        "--workspace", str(tmp_path),
        "--dry-run",
    ], capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
    summary = json.loads(res.stdout)
    assert cell in summary


def test_cli_restore(tmp_path: Path):
    _bootstrap(tmp_path)
    from lib.pipeline_state import PipelineState
    cell = "p1_h_f_fa_bofu_ig-feed"
    # Create a backup via a transaction
    with PipelineState.transaction(tmp_path, holder_label="seed") as txn:
        txn.set(f"celulas.{cell}", {
            "status": "drafted",
            "copy_id": None, "design_id": None, "criativo_id": None,
            "trace_id": "creatina-douravita-p1-h-f-fa-bofu-ig-feed-1",
            "cost_so_far_usd": "0.0000", "retries": 0, "last_error": None, "lock": None,
        })
    # Do another transaction to create backup-1 (the seed state) and advance
    with PipelineState.transaction(tmp_path, holder_label="advance") as txn:
        txn.set(f"celulas.{cell}.status", "copy_emitted")
    # Now restore latest (which is the state before "advance")
    res = subprocess.run([
        sys.executable, str(PS_CLI), "restore",
        "--workspace", str(tmp_path),
        "--slot", "latest",
    ], capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
    after = PipelineState.read(tmp_path)
    assert after.data["celulas"][cell]["status"] == "drafted"


def test_cli_migrate_stub(tmp_path: Path):
    """migrate is a stub — must exit nonzero with an informative message."""
    _bootstrap(tmp_path)
    res = subprocess.run([
        sys.executable, str(PS_CLI), "migrate",
        "--workspace", str(tmp_path),
        "--from-version", "1.0",
        "--to-version", "2.0",
    ], capture_output=True, text=True)
    assert res.returncode != 0
    assert "migration not implemented" in res.stderr.lower() or "migration not implemented" in res.stdout.lower()


def test_cli_batch_comment_and_blank_lines(tmp_path: Path):
    """batch subcommand ignores comment lines and blank lines in stdin."""
    _bootstrap(tmp_path)
    from lib.pipeline_state import PipelineState
    cell = "p1_h_f_fa_bofu_ig-feed"
    with PipelineState.transaction(tmp_path, holder_label="seed") as txn:
        txn.set(f"celulas.{cell}", {
            "status": "drafted",
            "copy_id": None, "design_id": None, "criativo_id": None,
            "trace_id": "creatina-douravita-p1-h-f-fa-bofu-ig-feed-1",
            "cost_so_far_usd": "0.0000", "retries": 0, "last_error": None, "lock": None,
        })
    batch = (
        "# this is a comment\n"
        "\n"
        f'set celulas.{cell}.status "copy_emitted"\n'
        "\n"
        f'set celulas.{cell}.copy_id "COPY_042"\n'
    )
    res = subprocess.run([
        sys.executable, str(PS_CLI), "batch",
        "--workspace", str(tmp_path),
        "--holder-label", "test",
    ], input=batch, capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
    after = PipelineState.read(tmp_path)
    assert after.data["celulas"][cell]["copy_id"] == "COPY_042"
    assert after.data["celulas"][cell]["status"] == "copy_emitted"


def test_cli_batch_null_coercion(tmp_path: Path):
    """batch set with 'null' value stores None in JSON."""
    _bootstrap(tmp_path)
    from lib.pipeline_state import PipelineState
    cell = "p1_h_f_fa_bofu_ig-feed"
    with PipelineState.transaction(tmp_path, holder_label="seed") as txn:
        txn.set(f"celulas.{cell}", {
            "status": "drafted",
            "copy_id": "COPY_999", "design_id": None, "criativo_id": None,
            "trace_id": "creatina-douravita-p1-h-f-fa-bofu-ig-feed-1",
            "cost_so_far_usd": "0.0000", "retries": 0, "last_error": None, "lock": None,
        })
    batch = f"set celulas.{cell}.copy_id null\n"
    res = subprocess.run([
        sys.executable, str(PS_CLI), "batch",
        "--workspace", str(tmp_path),
        "--holder-label", "test",
    ], input=batch, capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
    after = PipelineState.read(tmp_path)
    assert after.data["celulas"][cell]["copy_id"] is None


@pytest.fixture
def _ws_with_state(tmp_path: Path):
    """Workspace bootstrapped with default pipeline state (alerts=[])."""
    _bootstrap(tmp_path)
    return tmp_path


def test_cli_batch_value_with_spaces(_ws_with_state):
    cli = Path(__file__).resolve().parent.parent / "skills" / "generate-ad" / "lib" / "pipeline_state.py"
    ws = _ws_with_state
    # Use a quoted path and a value containing spaces; trace_id_root is a free-form string field.
    batch = 'set "trace_id_root" "hello world with spaces"\n'
    res = subprocess.run([sys.executable, str(cli), "batch",
                          "--workspace", str(ws), "--holder-label", "test"],
                         input=batch, capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
    state = json.loads((ws / "pipeline_state.json").read_text())
    assert state["trace_id_root"] == "hello world with spaces"


def test_cli_batch_json_value(_ws_with_state):
    cli = Path(__file__).resolve().parent.parent / "skills" / "generate-ad" / "lib" / "pipeline_state.py"
    ws = _ws_with_state
    # set a list value via JSON literal
    batch = 'append "alerts" {"ts":"2026-04-26T00:00:00Z","level":"info","msg":"x y z"}\n'
    res = subprocess.run([sys.executable, str(cli), "batch",
                          "--workspace", str(ws), "--holder-label", "test"],
                         input=batch, capture_output=True, text=True)
    assert res.returncode == 0, res.stderr
    state = json.loads((ws / "pipeline_state.json").read_text())
    assert state["alerts"][-1]["msg"] == "x y z"


def test_cli_batch_increment_rejects_float(_ws_with_state):
    cli = Path(__file__).resolve().parent.parent / "skills" / "generate-ad" / "lib" / "pipeline_state.py"
    ws = _ws_with_state
    from lib.pipeline_state import PipelineState
    cell = "p1_h_f_fa_bofu_ig-feed"
    with PipelineState.transaction(ws, holder_label="seed") as txn:
        txn.set(f"celulas.{cell}", {
            "status": "drafted",
            "copy_id": None, "design_id": None, "criativo_id": None,
            "trace_id": "creatina-douravita-p1-h-f-fa-bofu-ig-feed-1",
            "cost_so_far_usd": "0.0000", "retries": 0, "last_error": None, "lock": None,
        })
    batch = f'increment celulas.{cell}.retries 1.0\n'
    res = subprocess.run([sys.executable, str(cli), "batch",
                          "--workspace", str(ws), "--holder-label", "test"],
                         input=batch, capture_output=True, text=True)
    assert res.returncode != 0
    assert "increment delta must be integer" in (res.stderr + res.stdout)


def test_cli_batch_missing_value_clear_error(_ws_with_state):
    cli = Path(__file__).resolve().parent.parent / "skills" / "generate-ad" / "lib" / "pipeline_state.py"
    ws = _ws_with_state
    batch = 'set foo \n'  # no value
    res = subprocess.run([sys.executable, str(cli), "batch",
                          "--workspace", str(ws), "--holder-label", "test"],
                         input=batch, capture_output=True, text=True)
    assert res.returncode != 0
    output = res.stderr + res.stdout
    # message should mention missing value or malformed line — NOT a bare JSONDecodeError
    assert "missing value" in output or "malformed" in output
