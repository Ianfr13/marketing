"""Phase 8.6 / BUG-9 — TDD coverage for `_make_embedding_client` new SDK shape.

Locks the migration of `scripts/validate_copy_external.py:_make_embedding_client`
from `google.generativeai` (legacy) to `google.genai` (new). Patching is at
the `google.genai` module level (lazy import inside the function).

Surface contract preserved:
  * `(client, guard)` tuple returned (or `(None, None)` on missing key /
    import failure / guard construction failure)
  * `client.embed_content(*, model, content) -> {"embedding": [float, ...]}`
  * `embedding_client_unavailable` log_event emitted on the unavailable path
"""
from __future__ import annotations

import json
import sys
import types
from pathlib import Path
from unittest.mock import MagicMock

import pytest

# Make scripts/ + lib/ importable.
SKILL_ROOT = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
SCRIPTS_DIR = SKILL_ROOT / "scripts"
for p in (str(SKILL_ROOT), str(SCRIPTS_DIR)):
    if p not in sys.path:
        sys.path.insert(0, p)


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


@pytest.fixture
def ws(tmp_path: Path) -> Path:
    """Workspace with `.log/` ready so log_event writes don't crash."""
    (tmp_path / ".log").mkdir(parents=True, exist_ok=True)
    return tmp_path


def _install_fake_genai(monkeypatch, *, client: MagicMock) -> types.ModuleType:
    fake_genai = types.ModuleType("google.genai")
    fake_genai.Client = MagicMock(return_value=client)  # type: ignore[attr-defined]
    monkeypatch.setitem(sys.modules, "google.genai", fake_genai)
    return fake_genai


def _make_embed_response(values: list[float]) -> MagicMock:
    inner = MagicMock()
    inner.values = values
    resp = MagicMock()
    resp.embeddings = [inner]
    return resp


def _read_log_events(workspace: Path) -> list[dict]:
    """Reads the copy_build phase log, including unmerged process fragments
    (lib.logger writes to `.log/copy-build.jsonl.<proc_id>` fragments by
    default and only merges on demand)."""
    log_dir = workspace / ".log"
    if not log_dir.is_dir():
        return []
    out: list[dict] = []
    for fp in sorted(log_dir.glob("copy-build.jsonl*")):
        try:
            text = fp.read_text(encoding="utf-8")
        except OSError:
            continue
        for line in text.splitlines():
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return out


# ---------------------------------------------------------------------------
# Test A — GEMINI_KEY unset → (None, None) + audit log
# ---------------------------------------------------------------------------


def test_a_returns_none_when_gemini_key_unset(monkeypatch, ws: Path):
    monkeypatch.delenv("GEMINI_KEY", raising=False)

    import validate_copy_external as vce

    out = vce._make_embedding_client(ws, trace_id="t-noclient")

    assert out == (None, None)
    events = _read_log_events(ws)
    matches = [
        e for e in events if e.get("event") == "embedding_client_unavailable"
    ]
    assert matches, f"expected embedding_client_unavailable; got {events}"
    assert "GEMINI_KEY" in matches[-1].get("reason", "")


# ---------------------------------------------------------------------------
# Test B — new SDK shape + bare model name
# ---------------------------------------------------------------------------


def test_b_returns_client_with_new_sdk_shape_and_bare_model(monkeypatch, ws: Path):
    monkeypatch.setenv("GEMINI_KEY", "fake-key-for-test")

    fake_inner = MagicMock()
    fake_inner.models.embed_content.return_value = _make_embed_response(
        [0.4, 0.5, 0.6]
    )
    _install_fake_genai(monkeypatch, client=fake_inner)

    import validate_copy_external as vce

    client, guard = vce._make_embedding_client(ws, trace_id="t-newsdk")

    assert client is not None
    assert guard is not None

    # Surface contract
    out = client.embed_content(model="anything", content="oi")
    assert out == {"embedding": [0.4, 0.5, 0.6]}

    # Bare model name forced at API boundary
    fake_inner.models.embed_content.assert_called_once()
    call = fake_inner.models.embed_content.call_args
    assert call.kwargs.get("model") == "gemini-embedding-001"


# ---------------------------------------------------------------------------
# Test C — new SDK import path (legacy SDK absent)
# ---------------------------------------------------------------------------


def test_c_uses_new_sdk_import_path_not_legacy(monkeypatch, ws: Path):
    """Even when `google.generativeai` is unavailable, `_make_embedding_client`
    must succeed via `from google import genai`."""
    monkeypatch.setenv("GEMINI_KEY", "fake-key-for-test")

    # Block legacy SDK.
    class _RaisingModule:
        def __getattr__(self, name):
            raise ImportError("legacy google.generativeai is banned")

    monkeypatch.setitem(sys.modules, "google.generativeai", _RaisingModule())

    fake_inner = MagicMock()
    fake_inner.models.embed_content.return_value = _make_embed_response([0.0])
    _install_fake_genai(monkeypatch, client=fake_inner)

    import validate_copy_external as vce

    client, guard = vce._make_embedding_client(ws, trace_id="t-newsdk-only")

    assert client is not None and guard is not None
    # Embed call still routes through new SDK
    client.embed_content(model="ignored", content="ping")
    assert fake_inner.models.embed_content.called
