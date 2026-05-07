"""Plan 08.3-01 / WIRING_GAP-7: lib.trace_id.resolve_default(workspace, phase).

Single source of truth for orchestrator-script `--trace-id` defaults.
Returns `<trace_id_root>-<phase>` when readable, legacy literal otherwise.
Never raises on workspace I/O errors. Raises ValueError on invalid phase tag.

Covers 7 branches:
  1. Happy path — pipeline_state.json carries trace_id_root → root-phase
  2. Fallback when state missing
  3. Fallback when state corrupted (invalid JSON / checksum)
  4. Fallback when trace_id_root missing/empty
  5. Fallback when trace_id_root is not a string
  6. ValueError on unknown phase tag (BEFORE I/O)
  7. Fallback on PipelineStateVersionMismatch
"""
from __future__ import annotations

from pathlib import Path

import pytest

import json

from lib.pipeline_state import (
    PIPELINE_STATE_FILENAME,
    PipelineState,
    compute_checksum,
)
from lib.trace_id import (
    _ALLOWED_PHASES,
    _LEGACY_FALLBACK,
    resolve_default,
)
from lib.workspace import bootstrap as ws_bootstrap


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _bootstrap_ws(tmp_path: Path, slug: str = "myslug",
                  day: str = "2026-05-07") -> Path:
    """Bootstrap a real workspace with a populated trace_id_root."""
    return ws_bootstrap(workspace_root=tmp_path / "ws", slug=slug, day=day)


def _overwrite_state_raw(ws: Path, mutate) -> None:
    """Read pipeline_state.json, mutate dict, recompute checksum, write raw.

    Bypasses PipelineState.transaction's schema validation — used to seed
    states that violate the schema (empty/non-string trace_id_root) so we
    can verify resolve_default's fallback path catches the resulting
    PipelineStateCorrupted from the next read.
    """
    path = ws / PIPELINE_STATE_FILENAME
    data = json.loads(path.read_text(encoding="utf-8"))
    mutate(data)
    data["_checksum_sha256"] = compute_checksum(data)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2),
                    encoding="utf-8")


# ---------------------------------------------------------------------------
# Test 1: happy path
# ---------------------------------------------------------------------------


def test_resolve_default_returns_root_with_phase_suffix(tmp_path: Path):
    ws = _bootstrap_ws(tmp_path)
    root = PipelineState.read(ws).data["trace_id_root"]
    assert root, "bootstrap must populate trace_id_root"

    # Every canonical phase should yield "<root>-<phase>"
    assert resolve_default(ws, "research") == f"{root}-research"
    assert resolve_default(ws, "copy") == f"{root}-copy"
    assert resolve_default(ws, "design") == f"{root}-design"
    assert resolve_default(ws, "build") == f"{root}-build"
    assert resolve_default(ws, "generate") == f"{root}-generate"
    assert resolve_default(ws, "validate") == f"{root}-validate"
    assert resolve_default(ws, "validar") == f"{root}-validar"
    assert resolve_default(ws, "iniciar") == f"{root}-iniciar"


# ---------------------------------------------------------------------------
# Test 2: legacy fallback when state file missing
# ---------------------------------------------------------------------------


def test_resolve_default_legacy_fallback_when_state_missing(tmp_path: Path):
    ws = tmp_path / "broken"
    ws.mkdir()
    # No pipeline_state.json present.

    for phase in _ALLOWED_PHASES:
        assert resolve_default(ws, phase) == _LEGACY_FALLBACK[phase], (
            f"phase {phase!r}: expected legacy literal {_LEGACY_FALLBACK[phase]!r}"
        )

    # Spot-check the historical literals byte-for-byte (drift sentinels).
    assert resolve_default(ws, "research") == "research-orchestrator"
    assert resolve_default(ws, "generate") == "gerar-orchestrator"  # Portuguese
    assert resolve_default(ws, "validar") == "validar-orchestrator"
    assert resolve_default(ws, "iniciar") == "iniciar-orchestrator"


# ---------------------------------------------------------------------------
# Test 3: legacy fallback on corrupted JSON
# ---------------------------------------------------------------------------


def test_resolve_default_legacy_fallback_when_state_corrupted(tmp_path: Path):
    ws = _bootstrap_ws(tmp_path)
    # Truncate to invalid JSON — PipelineState.read raises on json decode.
    (ws / "pipeline_state.json").write_text("{not json", encoding="utf-8")

    assert resolve_default(ws, "research") == "research-orchestrator"
    # No exception even though file is corrupt.


# ---------------------------------------------------------------------------
# Test 4: legacy fallback when trace_id_root is empty string
# ---------------------------------------------------------------------------


def test_resolve_default_legacy_fallback_when_trace_id_root_empty(tmp_path: Path):
    ws = _bootstrap_ws(tmp_path)

    # Bypass transaction-level schema validation: empty string violates
    # `minLength: 1` on trace_id_root. PipelineState.read will raise
    # PipelineStateCorrupted on the schema check; resolve_default must swallow.
    _overwrite_state_raw(ws, lambda d: d.update(trace_id_root=""))

    assert resolve_default(ws, "research") == "research-orchestrator"
    assert resolve_default(ws, "design") == "design-orchestrator"


# ---------------------------------------------------------------------------
# Test 5: legacy fallback when trace_id_root is not a string
# ---------------------------------------------------------------------------


def test_resolve_default_legacy_fallback_when_trace_id_root_not_string(
    tmp_path: Path,
):
    ws = _bootstrap_ws(tmp_path)

    # Same bypass as above — int violates schema `type: string`.
    _overwrite_state_raw(ws, lambda d: d.update(trace_id_root=42))

    assert resolve_default(ws, "research") == "research-orchestrator"


# ---------------------------------------------------------------------------
# Test 6: ValueError on unknown phase tag — BEFORE any I/O
# ---------------------------------------------------------------------------


def test_resolve_default_rejects_unknown_phase(tmp_path: Path):
    # Use a non-existent path: if guard fired AFTER I/O, FileNotFoundError or
    # similar would surface instead of (or before) ValueError. The fact that
    # ValueError is raised against a non-existent path proves the guard is
    # ahead of the read.
    nonexistent = tmp_path / "does-not-exist"

    with pytest.raises(ValueError, match="unknown phase tag"):
        resolve_default(nonexistent, "unknown")

    with pytest.raises(ValueError, match="unknown phase tag"):
        resolve_default(nonexistent, "")

    # Case-sensitive: uppercase variant is rejected.
    with pytest.raises(ValueError, match="unknown phase tag"):
        resolve_default(nonexistent, "RESEARCH")

    with pytest.raises(ValueError, match="unknown phase tag"):
        resolve_default(nonexistent, "pesquisar")  # not in canonical set


# ---------------------------------------------------------------------------
# Test 7: legacy fallback on version mismatch (or any read exception)
# ---------------------------------------------------------------------------


def test_resolve_default_does_not_raise_on_version_mismatch(
    tmp_path: Path, monkeypatch
):
    ws = _bootstrap_ws(tmp_path)

    # Force PipelineState.read to raise PipelineStateVersionMismatch.
    from lib.pipeline_state import PipelineStateVersionMismatch

    def _raise(_workspace):
        raise PipelineStateVersionMismatch(found="99.0", expected="2.0")

    monkeypatch.setattr(PipelineState, "read", classmethod(lambda cls, ws_: _raise(ws_)))

    # Must NOT raise — falls back to legacy literal.
    assert resolve_default(ws, "research") == "research-orchestrator"
    assert resolve_default(ws, "build") == "build-orchestrator"
