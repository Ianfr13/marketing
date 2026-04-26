# tests/test_pipeline_state.py
import json
from pathlib import Path

import pytest

from lib.pipeline_state import (
    canonical_json_bytes,
    compute_checksum,
    atomic_write,
)

_REQUIRED_PHASES = {
    "phase_1_research": {"status": "pending"},
    "phase_2_briefing": {"status": "pending"},
    "phase_3_matriz": {"status": "pending"},
    "phase_3a_copy": {"status": "pending"},
    "phase_3b_design": {"status": "pending"},
    "phase_4_validate": {"status": "pending"},
    "phase_5_generate": {"status": "pending"},
}

# Celula key must match ^[a-z0-9][a-z0-9-]*(_[a-z0-9][a-z0-9-]*){5}$ (6 segments).
_CELULA_KEY = "creatina_dv_1_v1_st_cp"
_CELULA_FULL = {
    "status": "drafted",
    "trace_id": "creatina-douravita-1",
    "cost_so_far_usd": "0.0000",
    "retries": 0,
    "last_error": None,
    "lock": None,
}


def _make_valid_base(**overrides) -> dict:
    """Return a schema-valid pipeline_state dict (checksum NOT yet set)."""
    base = {
        "_warning": "do not edit by hand",
        "_checksum_sha256": "",
        "campanha_slug": "creatina-douravita",
        "pipeline_version": "2.0",
        "context_hash": None,
        "trace_id_root": "creatina-douravita-2026-04-25",
        "created_at": "2026-04-25T14:00:00.000Z",
        "updated_at": "2026-04-25T14:00:00.000Z",
        "phases": dict(_REQUIRED_PHASES),
        "celulas": {},
        "alerts": [],
    }
    base.update(overrides)
    return base


def _write_valid_base(path: Path, **overrides) -> dict:
    """Write a valid base state to path / pipeline_state.json, return the dict."""
    state = _make_valid_base(**overrides)
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(path / "pipeline_state.json", state)
    return state


def test_canonical_json_is_deterministic():
    a = {"b": 2, "a": 1}
    b = {"a": 1, "b": 2}
    assert canonical_json_bytes(a) == canonical_json_bytes(b)


def test_canonical_json_has_no_extra_whitespace_and_utf8():
    out = canonical_json_bytes({"k": "ç"})
    assert out == b'{"k":"\xc3\xa7"}'  # UTF-8 é-bytes, no spaces


def test_compute_checksum_excludes_checksum_field():
    s1 = {"_checksum_sha256": "old", "x": 1}
    s2 = {"_checksum_sha256": "different", "x": 1}
    assert compute_checksum(s1) == compute_checksum(s2)


def test_atomic_write_appends_trailing_newline_and_succeeds(tmp_path: Path):
    target = tmp_path / "state.json"
    payload = {"a": 1, "_checksum_sha256": "abc"}
    atomic_write(target, payload)
    raw = target.read_bytes()
    assert raw.endswith(b"\n")
    parsed = json.loads(raw)
    assert parsed["a"] == 1


def test_atomic_write_no_temp_files_left(tmp_path: Path):
    target = tmp_path / "state.json"
    atomic_write(target, {"_checksum_sha256": "x"})
    leftovers = [p for p in tmp_path.iterdir() if p.name.startswith("state.json.tmp.")]
    assert leftovers == []


def test_read_returns_state_when_checksum_valid(tmp_path: Path):
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum

    state = {
        "_warning": "x",
        "campanha_slug": "creatina-douravita",
        "pipeline_version": "2.0",
        "celulas": {},
    }
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(tmp_path / "pipeline_state.json", state)
    out = PipelineState.read(tmp_path)
    assert out.data["campanha_slug"] == "creatina-douravita"


def test_read_raises_on_corrupted_checksum(tmp_path: Path):
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum
    from lib.errors import PipelineStateCorrupted

    state = {"_warning": "x", "campanha_slug": "creatina-douravita", "pipeline_version": "2.0", "celulas": {}}
    state["_checksum_sha256"] = "0" * 64  # wrong
    atomic_write(tmp_path / "pipeline_state.json", state)
    with pytest.raises(PipelineStateCorrupted):
        PipelineState.read(tmp_path)


def test_read_raises_when_file_missing(tmp_path: Path):
    from lib.pipeline_state import PipelineState

    with pytest.raises(FileNotFoundError):
        PipelineState.read(tmp_path)


def test_transaction_writes_committed_state(tmp_path: Path):
    from lib.pipeline_state import PipelineState

    _write_valid_base(tmp_path)

    with PipelineState.transaction(tmp_path, holder_label="test") as txn:
        txn.data["celulas"][_CELULA_KEY] = dict(_CELULA_FULL)

    after = PipelineState.read(tmp_path)
    assert after.data["celulas"][_CELULA_KEY]["status"] == "drafted"
    # checksum must now reflect new content
    assert after.data["_checksum_sha256"] == compute_checksum(after.data)


def test_transaction_rolls_back_on_exception(tmp_path: Path):
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum

    state = {"_warning": "x", "campanha_slug": "creatina-douravita", "pipeline_version": "2.0", "celulas": {}, "_checksum_sha256": ""}
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(tmp_path / "pipeline_state.json", state)

    class Boom(Exception):
        pass

    with pytest.raises(Boom):
        with PipelineState.transaction(tmp_path, holder_label="test") as txn:
            txn.data["celulas"]["x"] = {"status": "drafted"}
            raise Boom()

    after = PipelineState.read(tmp_path)
    assert after.data["celulas"] == {}


def test_transaction_serializes_concurrent_writers(tmp_path: Path):
    """Two threads in transactions on same workspace must serialize."""
    import threading
    from lib.pipeline_state import PipelineState

    state = _make_valid_base()
    state["phases"]["phase_1_research"]["n_total"] = 0
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(tmp_path / "pipeline_state.json", state)

    def bump():
        for _ in range(50):
            with PipelineState.transaction(tmp_path, holder_label="t") as txn:
                txn.increment("phases.phase_1_research.n_total", 1)

    threads = [threading.Thread(target=bump) for _ in range(4)]
    for t in threads: t.start()
    for t in threads: t.join()

    after = PipelineState.read(tmp_path)
    assert after.data["phases"]["phase_1_research"]["n_total"] == 200


def test_patch_set_writes_nested_path(tmp_path: Path):
    from lib.pipeline_state import PipelineState

    state = _make_valid_base(celulas={_CELULA_KEY: dict(_CELULA_FULL)})
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(tmp_path / "pipeline_state.json", state)

    with PipelineState.transaction(tmp_path, holder_label="t") as txn:
        txn.set(f"celulas.{_CELULA_KEY}.status", "copy_emitted")
        txn.set(f"celulas.{_CELULA_KEY}.copy_id", "COPY_001")

    after = PipelineState.read(tmp_path)
    assert after.data["celulas"][_CELULA_KEY]["status"] == "copy_emitted"
    assert after.data["celulas"][_CELULA_KEY]["copy_id"] == "COPY_001"


def test_patch_increment_int_field(tmp_path: Path):
    from lib.pipeline_state import PipelineState

    phases = dict(_REQUIRED_PHASES)
    phases["phase_3a_copy"] = {"status": "in_progress", "n_done": 5}
    state = _make_valid_base(phases=phases)
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(tmp_path / "pipeline_state.json", state)

    with PipelineState.transaction(tmp_path, holder_label="t") as txn:
        txn.increment("phases.phase_3a_copy.n_done", 3)

    after = PipelineState.read(tmp_path)
    assert after.data["phases"]["phase_3a_copy"]["n_done"] == 8


def test_patch_increment_rejects_non_int_field(tmp_path: Path):
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum
    base = {"_warning": "x", "campanha_slug": "creatina-douravita", "pipeline_version": "2.0",
            "celulas": {}, "phases": {"phase_3a_copy": {"status": "in_progress", "cost_usd": "1.0000"}},
            "_checksum_sha256": ""}
    base["_checksum_sha256"] = compute_checksum(base)
    atomic_write(tmp_path / "pipeline_state.json", base)

    with pytest.raises(TypeError):
        with PipelineState.transaction(tmp_path, holder_label="t") as txn:
            txn.increment("phases.phase_3a_copy.cost_usd", 1)


def test_patch_add_decimal_canonical_4_places(tmp_path: Path):
    from decimal import Decimal
    from lib.pipeline_state import PipelineState

    phases = dict(_REQUIRED_PHASES)
    phases["phase_3a_copy"] = {"status": "in_progress", "cost_usd": "14.2700"}
    state = _make_valid_base(phases=phases)
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(tmp_path / "pipeline_state.json", state)

    with PipelineState.transaction(tmp_path, holder_label="t") as txn:
        txn.add_decimal("phases.phase_3a_copy.cost_usd", Decimal("0.0723"))

    after = PipelineState.read(tmp_path)
    assert after.data["phases"]["phase_3a_copy"]["cost_usd"] == "14.3423"


def test_patch_append_to_alerts(tmp_path: Path):
    from lib.pipeline_state import PipelineState

    _write_valid_base(tmp_path)

    with PipelineState.transaction(tmp_path, holder_label="t") as txn:
        txn.append("alerts", {"ts": "2026-04-25T14:00:00.000Z", "level": "info", "msg": "hi"})

    after = PipelineState.read(tmp_path)
    assert len(after.data["alerts"]) == 1
    assert after.data["alerts"][0]["msg"] == "hi"


def test_backup_rotates_through_5_copies(tmp_path: Path):
    from lib.pipeline_state import PipelineState

    state = _make_valid_base()
    state["phases"]["phase_1_research"]["n_total"] = 0
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(tmp_path / "pipeline_state.json", state)

    for i in range(7):
        with PipelineState.transaction(tmp_path, holder_label="t") as txn:
            txn.set("phases.phase_1_research.n_total", i + 1)

    backups = sorted([p.name for p in tmp_path.iterdir() if p.name.startswith("pipeline_state.backup.") and p.name.endswith(".json")])
    assert len(backups) == 5
    # latest symlink exists and points to one of them
    latest = tmp_path / "pipeline_state.backup.latest"
    assert latest.is_symlink()


def test_restore_from_backup(tmp_path: Path):
    from lib.pipeline_state import PipelineState

    state = _make_valid_base()
    state["phases"]["phase_1_research"]["n_total"] = 0
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(tmp_path / "pipeline_state.json", state)

    with PipelineState.transaction(tmp_path, holder_label="t") as txn:
        txn.set("phases.phase_1_research.n_total", 1)
    with PipelineState.transaction(tmp_path, holder_label="t") as txn:
        txn.set("phases.phase_1_research.n_total", 2)

    # Latest backup should hold n_total=1 (the state before the second commit)
    PipelineState.restore_backup(tmp_path, slot="latest")
    after = PipelineState.read(tmp_path)
    assert after.data["phases"]["phase_1_research"]["n_total"] == 1


def test_version_mismatch_major_raises(tmp_path: Path):
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum
    from lib.errors import PipelineStateVersionMismatch
    state = {
        "_warning": "x", "_checksum_sha256": "",
        "campanha_slug": "creatina-douravita",
        "pipeline_version": "1.0",
        "context_hash": None,
        "trace_id_root": "creatina-douravita-x",
        "created_at": "2026-04-25T14:00:00.000Z",
        "updated_at": "2026-04-25T14:00:00.000Z",
        "phases": {f"phase_{n}": {"status": "pending"} for n in [
            "1_research","2_briefing","3_matriz","3a_copy","3b_design","4_validate","5_generate"
        ]},
        "celulas": {}, "alerts": [],
    }
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(tmp_path / "pipeline_state.json", state)

    with pytest.raises(PipelineStateVersionMismatch):
        PipelineState.read(tmp_path)


def test_cleanup_tmp_orphans_removes_old_files(tmp_path: Path):
    import os, time
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum, cleanup_tmp_orphans
    state = {"_warning": "x", "campanha_slug": "creatina-douravita", "pipeline_version": "2.0", "celulas": {}, "_checksum_sha256": ""}
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(tmp_path / "pipeline_state.json", state)

    # Plant an "old" .tmp orphan
    orphan = tmp_path / "pipeline_state.json.tmp.host.aaaaaaaa"
    orphan.write_bytes(b"{}")
    old = time.time() - 25 * 3600
    os.utime(orphan, (old, old))

    # And a fresh .tmp that should be kept
    fresh = tmp_path / "pipeline_state.json.tmp.host.bbbbbbbb"
    fresh.write_bytes(b"{}")

    removed = cleanup_tmp_orphans(tmp_path)
    assert orphan.name in removed
    assert fresh.exists()


def test_commit_rejects_invalid_state(tmp_path: Path):
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum
    from jsonschema import ValidationError

    # bootstrap a minimally-valid state
    state = {
        "_warning": "x",
        "_checksum_sha256": "",
        "campanha_slug": "creatina-douravita",
        "pipeline_version": "2.0",
        "context_hash": None,
        "trace_id_root": "creatina-douravita-2026-04-25",
        "created_at": "2026-04-25T14:00:00.000Z",
        "updated_at": "2026-04-25T14:00:00.000Z",
        "phases": {f"phase_{n}": {"status": "pending"} for n in [
            "1_research","2_briefing","3_matriz","3a_copy","3b_design","4_validate","5_generate"
        ]},
        "celulas": {}, "alerts": [],
    }
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(tmp_path / "pipeline_state.json", state)

    with pytest.raises(ValidationError):
        with PipelineState.transaction(tmp_path, holder_label="t") as txn:
            # set a status outside the enum
            txn.set("celulas.bad", {
                "status": "not_a_real_status",
                "trace_id": "creatina-douravita-1",
                "cost_so_far_usd": "0.0000",
                "retries": 0,
                "last_error": None,
                "lock": None,
            })


# ---------------------------------------------------------------------------
# Task 12: reconcile helpers and tests
# ---------------------------------------------------------------------------

def _bootstrap_minimal_state(tmp_path: Path, cells: dict) -> dict:
    """Write a valid pipeline_state.json with the given celulas dict."""
    from lib.pipeline_state import atomic_write, compute_checksum

    state = _make_valid_base(celulas=cells)
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(tmp_path / "pipeline_state.json", state)
    return state


def test_reconcile_case_a_rolls_back_when_artifact_missing(tmp_path: Path):
    """state says copy_emitted but copy_bank/cell_x.yaml is missing → demote one step to copy_in_progress."""
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum, reconcile

    cell = "p1_h_f_fa_bofu_ig-feed"
    state = _bootstrap_minimal_state(tmp_path, cells={cell: {
        "status": "copy_emitted", "copy_id": "COPY_001", "design_id": None, "criativo_id": None,
        "trace_id": "creatina-douravita-p1-h-f-fa-bofu-ig-feed-1",
        "cost_so_far_usd": "0.0000", "retries": 0, "last_error": None, "lock": None,
    }})
    # No copy_bank file exists.

    summary = reconcile(tmp_path, dry_run=False)
    after = PipelineState.read(tmp_path)
    # copy_emitted's predecessor is copy_in_progress (one step back, not all the way to drafted)
    assert after.data["celulas"][cell]["status"] == "copy_in_progress"
    assert summary[cell]["case"] == "A"
    assert summary[cell]["to"] == "copy_in_progress"


def test_reconcile_case_b_adopts_valid_artifact(tmp_path: Path):
    """artifact exists and is valid → state advances without re-running."""
    import yaml
    from lib.pipeline_state import PipelineState, reconcile

    cell = "p1_h_f_fa_bofu_ig-feed"
    state = _bootstrap_minimal_state(tmp_path, cells={cell: {
        "status": "drafted", "copy_id": None, "design_id": None, "criativo_id": None,
        "trace_id": "creatina-douravita-p1-h-f-fa-bofu-ig-feed-1",
        "cost_so_far_usd": "0.0000", "retries": 0, "last_error": None, "lock": None,
    }})
    cb = tmp_path / "copy_bank"
    cb.mkdir()
    (cb / f"cell_{cell}.yaml").write_text(yaml.safe_dump({"trace_id": "creatina-douravita-p1-h-f-fa-bofu-ig-feed-1", "copy": "..."}))

    summary = reconcile(tmp_path, dry_run=False)
    after = PipelineState.read(tmp_path)
    # Adopted to copy_emitted (the lowest status whose expected artifact matches)
    assert after.data["celulas"][cell]["status"] == "copy_emitted"
    assert summary[cell]["case"] == "B-adopted"


def test_reconcile_dry_run_does_not_mutate(tmp_path: Path):
    from lib.pipeline_state import PipelineState, reconcile
    cell = "p1_h_f_fa_bofu_ig-feed"
    _bootstrap_minimal_state(tmp_path, cells={cell: {
        "status": "copy_emitted", "copy_id": "COPY_001", "design_id": None, "criativo_id": None,
        "trace_id": "creatina-douravita-p1-h-f-fa-bofu-ig-feed-1",
        "cost_so_far_usd": "0.0000", "retries": 0, "last_error": None, "lock": None,
    }})
    summary = reconcile(tmp_path, dry_run=True)
    after = PipelineState.read(tmp_path)
    assert after.data["celulas"][cell]["status"] == "copy_emitted"  # unchanged
    assert summary[cell]["case"] == "A"


def test_reconcile_case_b_quarantined_moves_orphan_when_trace_mismatch(tmp_path: Path):
    """artifact exists with mismatched trace_id → quarantine to .orphans and remain drafted."""
    import yaml
    from lib.pipeline_state import PipelineState, reconcile

    cell = "p1_h_f_fa_bofu_ig-feed"
    cell_trace_id = "creatina-douravita-p1-h-f-fa-bofu-ig-feed-1"
    artifact_trace_id = "creatina-douravita-p1-h-f-fa-bofu-ig-feed-DIFFERENT"

    # Bootstrap cell with one trace_id
    state = _bootstrap_minimal_state(tmp_path, cells={cell: {
        "status": "drafted", "copy_id": None, "design_id": None, "criativo_id": None,
        "trace_id": cell_trace_id,
        "cost_so_far_usd": "0.0000", "retries": 0, "last_error": None, "lock": None,
    }})

    # Create copy_bank with DIFFERENT trace_id (mismatch)
    cb = tmp_path / "copy_bank"
    cb.mkdir()
    artifact_path = cb / f"cell_{cell}.yaml"
    artifact_path.write_text(yaml.safe_dump({"trace_id": artifact_trace_id, "copy": "mismatched content"}))

    # Verify artifact exists before reconcile
    assert artifact_path.exists()

    # Reconcile with mutations enabled
    summary = reconcile(tmp_path, dry_run=False)

    # Assert: summary shows B-quarantined case
    assert summary[cell]["case"] == "B-quarantined"
    assert summary[cell]["from"] == "drafted"
    assert summary[cell]["to"] == "drafted"
    assert summary[cell]["artifact_path"] == f"copy_bank/cell_{cell}.yaml"

    # Assert: cell status unchanged (still drafted)
    after = PipelineState.read(tmp_path)
    assert after.data["celulas"][cell]["status"] == "drafted"

    # Assert: original artifact no longer exists
    assert not artifact_path.exists()

    # Assert: artifact was moved to .orphans with any timestamp structure
    orphans_dir = tmp_path / ".orphans"
    assert orphans_dir.exists()
    # Look for the file recursively under .orphans
    orphaned_files = list(orphans_dir.rglob(f"cell_{cell}.yaml"))
    assert len(orphaned_files) == 1
    # Verify content is preserved
    orphaned_content = yaml.safe_load(orphaned_files[0].read_text())
    assert orphaned_content["trace_id"] == artifact_trace_id


def test_reconcile_does_not_reopen_manual_fallback(workspace: Path):
    """reconcile must NOT advance a cell in manual_fallback even if a matching artifact exists."""
    import yaml
    from lib.pipeline_state import PipelineState, reconcile

    cell = "p1_h_f_fa_bofu_ig-feed"
    cell_trace_id = "creatina-douravita-p1-h-f-fa-bofu-ig-feed-1"

    # Bootstrap state with cell already in terminal manual_fallback.
    state = _bootstrap_minimal_state(workspace, cells={cell: {
        "status": "manual_fallback",
        "copy_id": None, "design_id": None, "criativo_id": None,
        "trace_id": cell_trace_id,
        "cost_so_far_usd": "0.0000", "retries": 3, "last_error": "too many retries",
        "lock": None,
    }})

    # Create a copy_bank artifact that matches the trace_id — reconcile must ignore it.
    cb = workspace / "copy_bank"
    cb.mkdir()
    (cb / f"cell_{cell}.yaml").write_text(
        yaml.safe_dump({"trace_id": cell_trace_id, "copy": "some copy"})
    )

    summary = reconcile(workspace, dry_run=False)

    # The cell must remain in manual_fallback — not reopened to copy_emitted.
    after = PipelineState.read(workspace)
    assert after.data["celulas"][cell]["status"] == "manual_fallback"
    assert summary[cell]["case"] == "C"
    assert summary[cell]["to"] == "manual_fallback"


# ---------------------------------------------------------------------------
# Task 7 (C3): restore_backup must go through transaction
# ---------------------------------------------------------------------------

def test_restore_backup_runs_under_flock_and_validates_schema(tmp_path):
    """Restoring a backup with structurally invalid state must fail validation."""
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum, BACKUP_PATTERN
    from jsonschema import ValidationError
    # Bootstrap a valid state
    from lib.workspace import bootstrap
    ws = bootstrap(tmp_path, "creatina-douravita")

    # Forge a "backup" file that has a valid checksum but is schema-invalid (missing required field)
    bogus = {
        "_warning": "x",
        "campanha_slug": "creatina-douravita",
        "pipeline_version": "2.0",
        "context_hash": None,
        "trace_id_root": "x",
        "created_at": "2026-04-25T14:00:00.000Z",
        "updated_at": "2026-04-25T14:00:00.000Z",
        "phases": {  # missing required phases
            "phase_1_research": {"status": "pending"},
        },
        "celulas": {},
        "alerts": [],
    }
    bogus["_checksum_sha256"] = compute_checksum(bogus)
    backup_path = ws / BACKUP_PATTERN.format(n=1)
    backup_path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write(backup_path, bogus)

    with pytest.raises(ValidationError, match="phases"):
        PipelineState.restore_backup(ws, slot=1)


def test_restore_backup_rejects_version_mismatch(tmp_path):
    """A backup from pipeline_version 1.x must NOT restore over a 2.x workspace."""
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum, BACKUP_PATTERN
    from lib.errors import PipelineStateVersionMismatch
    from lib.workspace import bootstrap
    ws = bootstrap(tmp_path, "creatina-douravita")

    # Forge a v1.0 backup (otherwise valid)
    v1 = json.loads((ws / "pipeline_state.json").read_text())
    v1["pipeline_version"] = "1.0"
    v1["_checksum_sha256"] = compute_checksum(v1)
    backup_path = ws / BACKUP_PATTERN.format(n=1)
    backup_path.parent.mkdir(parents=True, exist_ok=True)
    atomic_write(backup_path, v1)

    with pytest.raises(PipelineStateVersionMismatch, match=r"1\.0"):
        PipelineState.restore_backup(ws, slot=1)


def test_transaction_writes_lock_audit_on_touched_cells(tmp_path):
    from lib.pipeline_state import PipelineState
    from lib.workspace import bootstrap
    ws = bootstrap(tmp_path, "creatina-douravita")

    # Seed a cell first
    with PipelineState.transaction(ws, holder_label="seed_test") as txn:
        txn.set("celulas.p1_h_pas_f1_bofu_ig-feed", {
            "status": "drafted", "trace_id": "creatina-douravita-x-1",
            "cost_so_far_usd": "0.0000", "retries": 0, "last_error": None, "lock": None,
            "copy_id": None, "design_id": None, "criativo_id": None,
        })

    # Now mutate the cell — lock audit must appear
    with PipelineState.transaction(ws, holder_label="copy-writer-agent") as txn:
        txn.set("celulas.p1_h_pas_f1_bofu_ig-feed.status", "copy_emitted")

    state = PipelineState.read(ws)
    cell = state.data["celulas"]["p1_h_pas_f1_bofu_ig-feed"]
    assert cell["lock"] is not None
    assert cell["lock"]["holder_label"] == "copy-writer-agent"
    assert cell["lock"]["hostname"]      # non-empty
    assert cell["lock"]["ts_iso"]        # ISO timestamp
    import re
    assert re.fullmatch(r"^[0-9a-f]{8}$", cell["lock"]["nonce"])

    # A second transaction not touching the cell should NOT change its lock
    with PipelineState.transaction(ws, holder_label="other_holder") as txn:
        # Touch a different path (alerts append)
        txn.append("alerts", {"ts": "2026-04-26T00:00:00Z", "level": "info", "msg": "x"})
    state = PipelineState.read(ws)
    cell = state.data["celulas"]["p1_h_pas_f1_bofu_ig-feed"]
    assert cell["lock"]["holder_label"] == "copy-writer-agent"  # unchanged


def test_reconcile_rolls_back_done_cell_when_png_missing(tmp_path):
    """DONE cell whose output PNG is missing must trigger Case A rollback."""
    from lib.pipeline_state import PipelineState, reconcile
    from lib.workspace import bootstrap
    ws = bootstrap(tmp_path, "creatina-douravita")
    cid = "p1_h_pas_f1_bofu_ig-feed"

    with PipelineState.transaction(ws, holder_label="seed") as txn:
        txn.set(f"celulas.{cid}", {
            "status": "DONE", "trace_id": "creatina-douravita-x-1",
            "cost_so_far_usd": "0.1000", "retries": 0, "last_error": None, "lock": None,
            "copy_id": "COPY_001", "design_id": "DESIGN_001", "criativo_id": "F1-v1",
        })

    # PNG is NOT on disk (we never created it). reconcile should demote one step to image_validated.
    summary = reconcile(ws, dry_run=False)
    assert summary[cid]["case"] == "A"
    assert summary[cid]["from"] == "DONE"
    # DONE's predecessor is image_validated (one step back, not all the way to drafted)
    assert summary[cid]["to"] == "image_validated"

    state = PipelineState.read(ws)
    assert state.data["celulas"][cid]["status"] == "image_validated"


# ---------------------------------------------------------------------------
# Task 11 (I4): reconcile Case A demotes to previous status (not always drafted)
# ---------------------------------------------------------------------------

def test_reconcile_case_a_demotes_to_previous_status_not_drafted(tmp_path):
    """A `built` cell with missing prompt must demote to `design_approved`, not all the way to drafted."""
    from lib.pipeline_state import PipelineState, reconcile
    from lib.workspace import bootstrap
    ws = bootstrap(tmp_path, "creatina-douravita")
    cid = "p1_h_pas_f1_bofu_ig-feed"

    # Seed cell at "built"
    with PipelineState.transaction(ws, holder_label="seed") as txn:
        txn.set(f"celulas.{cid}", {
            "status": "built", "trace_id": "creatina-douravita-x-1",
            "cost_so_far_usd": "0.0500", "retries": 0, "last_error": None, "lock": None,
            "copy_id": "COPY_001", "design_id": "DESIGN_001", "criativo_id": "F1-v1",
        })

    # No artifacts on disk → reconcile finds prompt missing for `built`
    summary = reconcile(ws, dry_run=False)
    assert summary[cid]["case"] == "A"
    assert summary[cid]["from"] == "built"
    # Should demote to the previous status (design_approved), NOT drafted
    assert summary[cid]["to"] == "design_approved", \
        f"Case A should demote one step, got {summary[cid]['to']}"


# ---------------------------------------------------------------------------
# Task 10 (I1): _transaction_cm refreshes updated_at on commit
# ---------------------------------------------------------------------------

def test_transaction_updates_updated_at_on_commit(tmp_path):
    import time
    from lib.pipeline_state import PipelineState
    from lib.workspace import bootstrap
    ws = bootstrap(tmp_path, "creatina-douravita")
    s0 = PipelineState.read(ws).data
    initial = s0["updated_at"]

    time.sleep(0.05)  # ensure different ms timestamp
    with PipelineState.transaction(ws, holder_label="t") as txn:
        txn.append("alerts", {"ts": "2026-04-26T00:00:00Z", "level": "info", "msg": "x"})

    s1 = PipelineState.read(ws).data
    assert s1["updated_at"] > initial, f"updated_at not refreshed: {initial} → {s1['updated_at']}"


# ---------------------------------------------------------------------------
# Task 12 (I7): LockTimeout must NOT be a subclass of PipelineStateCorrupted
# ---------------------------------------------------------------------------

def test_lock_timeout_is_not_pipeline_state_corrupted():
    """Catching PipelineStateCorrupted must NOT also catch LockTimeout."""
    from lib.errors import PipelineStateCorrupted, LockTimeout, FoundationError
    e = LockTimeout("boom")
    assert isinstance(e, FoundationError)
    assert not isinstance(e, PipelineStateCorrupted)
