"""Phase 8.2-03: finalize hook for phase_5_generate in run_tasks.py.

Pins behavior of `_maybe_finalize_generate(workspace)`:

  • Promotes `phases.phase_5_generate.status` to "completed" exactly when every
    cell in `celulas` has status `image_validated` (or downstream `DONE`).
  • Stays put when any cell is below `image_validated`.
  • Idempotent: re-running with phase already "completed" preserves
    `started` (sticky) and rolls `ended` forward.
  • No-op when `celulas` is empty (avoid vacuous-truth promotion).
  • Treats `DONE` as ≥image_validated.
  • Invoked from `run_tasks.main()` after the executor loop returns.
"""
from __future__ import annotations

import json
import sys
import time
from decimal import Decimal
from pathlib import Path

import pytest


SKILLS = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
sys.path.insert(0, str(SKILLS))

from lib.pipeline_state import PipelineState  # noqa: E402
from lib.workspace import bootstrap  # noqa: E402


# ---------------------------------------------------------------------------
# Fixture helpers
# ---------------------------------------------------------------------------

_REQUIRED_CELL_FIELDS = {
    "trace_id": "test-trace",
    "cost_so_far_usd": "0.0000",
    "retries": 0,
    "last_error": None,
    "lock": None,
}


def _make_cell_id(idx: int) -> str:
    """Synthesize a 6-dim snake-of-kebab cell id for tests."""
    # CELL_ID_RE: ^[a-z0-9][a-z0-9-]*(_[a-z0-9][a-z0-9-]*){5}$  (6 dimensions)
    return f"cellid{idx}_persona_hook_framework_format_placement"


def _seed_workspace_with_cells(tmp_path: Path, *, statuses: list[str]) -> Path:
    """Bootstrap a workspace + write `celulas` with the given statuses via a
    PipelineState transaction (so checksum + schema stay valid)."""
    ws = bootstrap(tmp_path, "creatina-douravita")
    with PipelineState.transaction(ws, holder_label="test-seed") as txn:
        for i, st in enumerate(statuses):
            cid = _make_cell_id(i)
            cell = {"status": st, **_REQUIRED_CELL_FIELDS}
            txn.data["celulas"][cid] = cell
    return ws


# ---------------------------------------------------------------------------
# Unit tests for _maybe_finalize_generate
# ---------------------------------------------------------------------------


def test_finalize_promotes_phase_5_when_all_cells_image_validated(tmp_path: Path):
    from scripts.run_tasks import _maybe_finalize_generate

    ws = _seed_workspace_with_cells(tmp_path, statuses=[
        "image_validated", "image_validated", "image_validated",
    ])

    _maybe_finalize_generate(ws)

    state = PipelineState.read(ws)
    p5 = state.data["phases"]["phase_5_generate"]
    assert p5["status"] == "completed"
    assert "started" in p5 and p5["started"]
    assert "ended" in p5 and p5["ended"]


def test_finalize_skips_when_any_cell_below_image_validated(tmp_path: Path):
    from scripts.run_tasks import _maybe_finalize_generate

    ws = _seed_workspace_with_cells(tmp_path, statuses=[
        "image_validated", "image_validated", "generated",
    ])
    prior_status = PipelineState.read(ws).data["phases"]["phase_5_generate"]["status"]

    _maybe_finalize_generate(ws)

    p5 = PipelineState.read(ws).data["phases"]["phase_5_generate"]
    assert p5["status"] == prior_status  # not promoted
    assert p5["status"] != "completed"


def test_finalize_idempotent_when_already_completed(tmp_path: Path):
    from scripts.run_tasks import _maybe_finalize_generate

    ws = _seed_workspace_with_cells(tmp_path, statuses=[
        "image_validated", "image_validated",
    ])

    # Run once → promotes
    _maybe_finalize_generate(ws)
    first = PipelineState.read(ws).data["phases"]["phase_5_generate"]
    assert first["status"] == "completed"
    started_first = first["started"]
    ended_first = first["ended"]

    # Sleep a tick so timestamps are distinguishable
    time.sleep(0.01)
    _maybe_finalize_generate(ws)
    second = PipelineState.read(ws).data["phases"]["phase_5_generate"]

    assert second["status"] == "completed"
    assert second["started"] == started_first  # sticky
    assert second["ended"] >= ended_first  # rolls forward (>= because clock granularity)


def test_finalize_handles_zero_cells(tmp_path: Path):
    from scripts.run_tasks import _maybe_finalize_generate

    ws = bootstrap(tmp_path, "creatina-douravita")
    # celulas is {} — bootstrap default
    assert PipelineState.read(ws).data["celulas"] == {}
    prior = PipelineState.read(ws).data["phases"]["phase_5_generate"]["status"]

    _maybe_finalize_generate(ws)

    p5 = PipelineState.read(ws).data["phases"]["phase_5_generate"]
    assert p5["status"] == prior  # no vacuous-truth promotion
    assert p5["status"] != "completed"


def test_finalize_treats_DONE_as_at_or_above_image_validated(tmp_path: Path):
    from scripts.run_tasks import _maybe_finalize_generate

    ws = _seed_workspace_with_cells(tmp_path, statuses=[
        "image_validated", "DONE", "image_validated", "DONE",
    ])

    _maybe_finalize_generate(ws)

    p5 = PipelineState.read(ws).data["phases"]["phase_5_generate"]
    assert p5["status"] == "completed"


def test_run_tasks_main_invokes_finalize_after_loop(tmp_path: Path):
    """End-to-end: pre-seed celulas as all image_validated, run run_tasks(),
    assert phase_5_generate ends 'completed' (proves the hook wires from main)."""
    from scripts.run_tasks import run_tasks
    from lib.tasks_md import write_tasks_md  # noqa: F401 - reused
    from lib.image_provider import MockImageProvider

    # Build a minimal seeded workspace: bootstrap + cells image_validated +
    # an empty tasks.md (no pending generate tasks needed for finalize check).
    ws = _seed_workspace_with_cells(tmp_path, statuses=[
        "image_validated", "image_validated",
    ])
    # tasks.md must exist for run_tasks() to run; an empty body is valid.
    (ws / "tasks.md").write_text("", encoding="utf-8")
    # context.yaml is required by _load_validated_context. Minimal valid shape:
    import yaml
    (ws / "context.yaml").write_text(yaml.safe_dump({
        "campanha_slug": "creatina-douravita",
        "pipeline_version": "1.0",
        "copy_bank_ref": "copy_bank.yaml",
        "design_bank_ref": "design_bank.yaml",
        "criativos": [],
    }), encoding="utf-8")

    config = {
        "target_total_usd": 25, "hard_cap_total_usd": 50,
        "per_provider": {"mock": {"target": 1, "hard_cap": 100}},
        "concorrencia_externa": {"mock": 1}, "alerta_humano_em_pct": 80,
    }
    summary = run_tasks(workspace=ws, provider=MockImageProvider(),
                        config=config, provider_name="mock", validate=False)
    # No tasks → nothing generated, nothing failed.
    assert summary["generated"] == 0
    assert summary["failed"] == 0

    # The finalize hook should have promoted phase_5_generate.
    p5 = PipelineState.read(ws).data["phases"]["phase_5_generate"]
    assert p5["status"] == "completed", (
        f"expected phase_5_generate=completed after run_tasks() with all "
        f"cells image_validated; got {p5}"
    )
