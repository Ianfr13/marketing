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
