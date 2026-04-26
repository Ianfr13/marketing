# tests/test_logger.py
import json
from pathlib import Path

import pytest


def test_log_event_writes_fragment_with_required_fields(tmp_path: Path):
    from lib.logger import log_event
    log_event(tmp_path, phase="copy_build", event="cell_started",
              trace_id="creatina-douravita-x-y-z-fa-bofu-ig-feed-1", duration_sec=0)
    fragments = list((tmp_path / ".log").glob("copy-build.jsonl.*"))
    assert len(fragments) == 1
    line = fragments[0].read_text().strip()
    rec = json.loads(line)
    assert rec["phase"] == "copy_build"
    assert rec["event"] == "cell_started"
    assert rec["trace_id"].startswith("creatina-douravita")
    assert rec["ts"].endswith("Z")


def test_merge_orders_by_ts_and_removes_fragments(tmp_path: Path):
    from lib.logger import log_event, merge
    log_event(tmp_path, phase="copy_build", event="a", trace_id="t-1")
    log_event(tmp_path, phase="copy_build", event="b", trace_id="t-2")

    merge(tmp_path, phase="copy_build")

    consolidated = tmp_path / ".log" / "copy-build.jsonl"
    assert consolidated.exists()
    lines = [json.loads(l) for l in consolidated.read_text().strip().splitlines()]
    assert [l["event"] for l in lines] == ["a", "b"]
    assert list((tmp_path / ".log").glob("copy-build.jsonl.*")) == []


def test_tail_returns_unmerged_plus_consolidated(tmp_path: Path):
    from lib.logger import log_event, merge, tail
    log_event(tmp_path, phase="copy_build", event="a", trace_id="t-1")
    merge(tmp_path, phase="copy_build")
    log_event(tmp_path, phase="copy_build", event="b", trace_id="t-2")

    rows = tail(tmp_path, phase="copy_build")
    assert [r["event"] for r in rows] == ["a", "b"]


def test_log_event_handles_short_writes(tmp_path: Path, monkeypatch):
    """If os.write returns < len(buf), the rest is retried."""
    import os as _os
    from lib.logger import log_event

    real_write = _os.write
    write_calls: list[int] = []

    def fake_write(fd, buf):
        # Simulate short write: write half on first call, the rest on next.
        n = max(1, len(buf) // 2)
        write_calls.append(n)
        return real_write(fd, buf[:n])

    monkeypatch.setattr("lib.logger.os.write", fake_write)
    log_event(tmp_path, phase="foundation", event="x", trace_id=None, payload="data")

    # The fragment file should contain a single complete line, not a truncated one.
    log_dir = tmp_path / ".log"
    frags = list(log_dir.glob("foundation.jsonl.*"))
    assert len(frags) == 1
    content = frags[0].read_text()
    # JSON line is well-formed
    import json
    rec = json.loads(content.strip())
    assert rec["event"] == "x"
    assert rec["payload"] == "data"
    # And os.write was called more than once (proving the loop ran)
    assert len(write_calls) >= 2


def test_log_event_rejects_path_traversal_in_phase(tmp_path):
    from lib.logger import log_event
    from lib.errors import ConventionViolation
    with pytest.raises(ConventionViolation, match="log_phase"):
        log_event(tmp_path, phase="../../escape", event="x")
    with pytest.raises(ConventionViolation, match="log_phase"):
        log_event(tmp_path, phase="research/x", event="x")
    with pytest.raises(ConventionViolation, match="log_phase"):
        log_event(tmp_path, phase="", event="x")


def test_tail_does_not_crash_when_fragment_unlinks_concurrently(workspace, monkeypatch):
    """tail() must skip fragments that disappear between glob and read."""
    from lib.logger import log_event, tail
    log_event(workspace, phase="foundation", event="a")
    log_event(workspace, phase="foundation", event="b")
    log_dir = workspace / ".log"
    frags = list(log_dir.glob("foundation.jsonl.*"))
    assert len(frags) == 1
    frag = frags[0]

    real_read_text = type(frag).read_text

    def flaky_read(self, *a, **kw):
        # On first read attempt, unlink to simulate concurrent merge.
        if self == frag and frag.exists():
            frag.unlink()
        return real_read_text(self, *a, **kw)

    monkeypatch.setattr("pathlib.Path.read_text", flaky_read)

    # Should not raise FileNotFoundError; should return whatever is in the consolidated.
    rows = tail(workspace, phase="foundation")
    assert isinstance(rows, list)


def test_merge_does_not_lose_concurrent_appends(workspace):
    """Writer appending while merge runs: append must land in consolidated, not be lost."""
    import threading
    from lib.logger import log_event, merge
    # Pre-populate one fragment
    log_event(workspace, phase="foundation", event="pre")

    started = threading.Event()
    finished = threading.Event()

    def appender():
        started.wait()
        for i in range(20):
            log_event(workspace, phase="foundation", event=f"during_{i}")
        finished.set()

    t = threading.Thread(target=appender, daemon=True)
    t.start()
    started.set()
    # Run merge concurrently
    merge(workspace, phase="foundation")
    finished.wait(timeout=5)
    t.join(timeout=5)

    # Run a second merge to flush remaining fragments
    merge(workspace, phase="foundation")
    consolidated = (workspace / ".log" / "foundation.jsonl").read_text()
    events = [json.loads(line) for line in consolidated.splitlines() if line.strip()]
    seen = {e["event"] for e in events}
    assert "pre" in seen
    # All 20 "during_*" must appear (zero loss)
    for i in range(20):
        assert f"during_{i}" in seen, f"merge lost during_{i}"
