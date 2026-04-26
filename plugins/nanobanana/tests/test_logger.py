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


def test_log_event_rejects_path_traversal_in_phase(tmp_path):
    from lib.logger import log_event
    from lib.errors import ConventionViolation
    with pytest.raises(ConventionViolation, match="log_phase"):
        log_event(tmp_path, phase="../../escape", event="x")
    with pytest.raises(ConventionViolation, match="log_phase"):
        log_event(tmp_path, phase="research/x", event="x")
    with pytest.raises(ConventionViolation, match="log_phase"):
        log_event(tmp_path, phase="", event="x")
