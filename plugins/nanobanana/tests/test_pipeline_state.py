# tests/test_pipeline_state.py
import json
from pathlib import Path

import pytest

from lib.pipeline_state import (
    canonical_json_bytes,
    compute_checksum,
    atomic_write,
)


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
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum

    state = {
        "_warning": "x", "campanha_slug": "creatina-douravita",
        "pipeline_version": "2.0", "celulas": {}, "_checksum_sha256": "",
    }
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(tmp_path / "pipeline_state.json", state)

    with PipelineState.transaction(tmp_path, holder_label="test") as txn:
        txn.data["celulas"]["x"] = {"status": "drafted"}

    after = PipelineState.read(tmp_path)
    assert after.data["celulas"]["x"]["status"] == "drafted"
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
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum

    state = {"_warning": "x", "campanha_slug": "creatina-douravita", "pipeline_version": "2.0", "celulas": {}, "counter": 0, "_checksum_sha256": ""}
    state["_checksum_sha256"] = compute_checksum(state)
    atomic_write(tmp_path / "pipeline_state.json", state)

    def bump():
        for _ in range(50):
            with PipelineState.transaction(tmp_path, holder_label="t") as txn:
                txn.data["counter"] = txn.data.get("counter", 0) + 1

    threads = [threading.Thread(target=bump) for _ in range(4)]
    for t in threads: t.start()
    for t in threads: t.join()

    after = PipelineState.read(tmp_path)
    assert after.data["counter"] == 200


def test_patch_set_writes_nested_path(tmp_path: Path):
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum
    base = {"_warning": "x", "campanha_slug": "creatina-douravita", "pipeline_version": "2.0",
            "celulas": {"c1": {"status": "drafted"}}, "_checksum_sha256": ""}
    base["_checksum_sha256"] = compute_checksum(base)
    atomic_write(tmp_path / "pipeline_state.json", base)

    with PipelineState.transaction(tmp_path, holder_label="t") as txn:
        txn.set("celulas.c1.status", "copy_emitted")
        txn.set("celulas.c1.copy_id", "COPY_001")

    after = PipelineState.read(tmp_path)
    assert after.data["celulas"]["c1"]["status"] == "copy_emitted"
    assert after.data["celulas"]["c1"]["copy_id"] == "COPY_001"


def test_patch_increment_int_field(tmp_path: Path):
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum
    base = {"_warning": "x", "campanha_slug": "creatina-douravita", "pipeline_version": "2.0",
            "celulas": {}, "phases": {"phase_3a_copy": {"status": "in_progress", "n_done": 5}},
            "_checksum_sha256": ""}
    base["_checksum_sha256"] = compute_checksum(base)
    atomic_write(tmp_path / "pipeline_state.json", base)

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
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum
    base = {"_warning": "x", "campanha_slug": "creatina-douravita", "pipeline_version": "2.0",
            "celulas": {}, "phases": {"phase_3a_copy": {"status": "in_progress", "cost_usd": "14.2700"}},
            "_checksum_sha256": ""}
    base["_checksum_sha256"] = compute_checksum(base)
    atomic_write(tmp_path / "pipeline_state.json", base)

    with PipelineState.transaction(tmp_path, holder_label="t") as txn:
        txn.add_decimal("phases.phase_3a_copy.cost_usd", Decimal("0.0723"))

    after = PipelineState.read(tmp_path)
    assert after.data["phases"]["phase_3a_copy"]["cost_usd"] == "14.3423"


def test_patch_append_to_alerts(tmp_path: Path):
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum
    base = {"_warning": "x", "campanha_slug": "creatina-douravita", "pipeline_version": "2.0",
            "celulas": {}, "alerts": [], "_checksum_sha256": ""}
    base["_checksum_sha256"] = compute_checksum(base)
    atomic_write(tmp_path / "pipeline_state.json", base)

    with PipelineState.transaction(tmp_path, holder_label="t") as txn:
        txn.append("alerts", {"ts": "2026-04-25T14:00:00.000Z", "level": "info", "msg": "hi"})

    after = PipelineState.read(tmp_path)
    assert len(after.data["alerts"]) == 1
    assert after.data["alerts"][0]["msg"] == "hi"


def test_backup_rotates_through_5_copies(tmp_path: Path):
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum
    base = {"_warning": "x", "campanha_slug": "creatina-douravita", "pipeline_version": "2.0",
            "celulas": {}, "counter": 0, "_checksum_sha256": ""}
    base["_checksum_sha256"] = compute_checksum(base)
    atomic_write(tmp_path / "pipeline_state.json", base)

    for i in range(7):
        with PipelineState.transaction(tmp_path, holder_label="t") as txn:
            txn.set("counter", i + 1)

    backups = sorted([p.name for p in tmp_path.iterdir() if p.name.startswith("pipeline_state.backup.") and p.name.endswith(".json")])
    assert len(backups) == 5
    # latest symlink exists and points to one of them
    latest = tmp_path / "pipeline_state.backup.latest"
    assert latest.is_symlink()


def test_restore_from_backup(tmp_path: Path):
    from lib.pipeline_state import PipelineState, atomic_write, compute_checksum
    base = {"_warning": "x", "campanha_slug": "creatina-douravita", "pipeline_version": "2.0",
            "celulas": {}, "counter": 0, "_checksum_sha256": ""}
    base["_checksum_sha256"] = compute_checksum(base)
    atomic_write(tmp_path / "pipeline_state.json", base)

    with PipelineState.transaction(tmp_path, holder_label="t") as txn:
        txn.set("counter", 1)
    with PipelineState.transaction(tmp_path, holder_label="t") as txn:
        txn.set("counter", 2)

    # Latest backup should hold counter=1 (the state before the second commit)
    PipelineState.restore_backup(tmp_path, slot="latest")
    after = PipelineState.read(tmp_path)
    assert after.data["counter"] == 1
