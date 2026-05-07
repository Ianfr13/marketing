"""Phase 8.6 / BUG-8 + BUG-11 — TDD coverage for `_real_gemini()` factory.

Locks the new google.genai SDK migration + 3-model fallback chain on
`scripts/classify_quotes.py`. Tests patch `sys.modules['google.genai']`
BEFORE the lazy import inside `_real_gemini()` so the factory uses our
fake Client, not the real network.

Surface contract preserved:
  * `embed_content(*, model, content) -> {"embedding": [float, ...]}`
  * `classify(text) -> str` ∈ VALID_BUCKETS ∪ {UNCATEGORIZED_BUCKET}
  * `_real_gemini()` raises MissingSecretError when GEMINI_KEY unset
"""
from __future__ import annotations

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


def _install_fake_genai(monkeypatch, *, client: MagicMock) -> types.ModuleType:
    """Install a fake `google.genai` module so the lazy
    `from google import genai` inside `_real_gemini()` returns our spy."""
    fake_genai = types.ModuleType("google.genai")
    fake_genai.Client = MagicMock(return_value=client)  # type: ignore[attr-defined]
    # Ensure parent package "google" exposes the attribute too (the
    # `from google import genai` form looks up `google.genai` on the
    # `google` package; setitem on sys.modules covers that case for
    # subsequent imports).
    monkeypatch.setitem(sys.modules, "google.genai", fake_genai)
    return fake_genai


def _make_embed_response(values: list[float]) -> MagicMock:
    """Mirror new SDK shape: resp.embeddings[0].values = [...]."""
    inner = MagicMock()
    inner.values = values
    resp = MagicMock()
    resp.embeddings = [inner]
    return resp


def _make_generate_response(text: str) -> MagicMock:
    resp = MagicMock()
    resp.text = text
    return resp


# ---------------------------------------------------------------------------
# Test A — MissingSecretError when GEMINI_KEY unset
# ---------------------------------------------------------------------------


def test_a_real_gemini_raises_missing_secret_when_gemini_key_unset(monkeypatch):
    monkeypatch.delenv("GEMINI_KEY", raising=False)
    from lib.api_secrets import MissingSecretError
    from classify_quotes import _real_gemini

    with pytest.raises(MissingSecretError):
        _real_gemini()


# ---------------------------------------------------------------------------
# Test B + C — embed_content shape + bare model name
# ---------------------------------------------------------------------------


def test_b_embed_content_normalizes_new_sdk_response(monkeypatch):
    monkeypatch.setenv("GEMINI_KEY", "fake-key-for-test")

    fake_client = MagicMock()
    fake_client.models.embed_content.return_value = _make_embed_response(
        [0.1, 0.2, 0.3]
    )
    _install_fake_genai(monkeypatch, client=fake_client)

    from classify_quotes import _real_gemini

    shim = _real_gemini()
    out = shim.embed_content(model="gemini-embedding-001", content="hello")

    assert out == {"embedding": [0.1, 0.2, 0.3]}


def test_c_embed_content_uses_bare_model_name(monkeypatch):
    """Phase 8.4 lock — bare 'gemini-embedding-001', NOT 'models/embedding-001'."""
    monkeypatch.setenv("GEMINI_KEY", "fake-key-for-test")

    fake_client = MagicMock()
    fake_client.models.embed_content.return_value = _make_embed_response([0.0] * 4)
    _install_fake_genai(monkeypatch, client=fake_client)

    from classify_quotes import _real_gemini

    shim = _real_gemini()
    # Caller passes ANY model arg — the boundary forces the bare name.
    shim.embed_content(model="models/embedding-001", content="anything")

    fake_client.models.embed_content.assert_called_once()
    call = fake_client.models.embed_content.call_args
    assert call.kwargs.get("model") == "gemini-embedding-001", (
        f"expected bare 'gemini-embedding-001'; got {call.kwargs.get('model')!r}"
    )


# ---------------------------------------------------------------------------
# Test D — fallback chain success on first model
# ---------------------------------------------------------------------------


def test_d_classify_success_on_first_model_one_call(monkeypatch):
    monkeypatch.setenv("GEMINI_KEY", "fake-key-for-test")

    fake_client = MagicMock()
    fake_client.models.generate_content.return_value = _make_generate_response("dor")
    _install_fake_genai(monkeypatch, client=fake_client)

    from classify_quotes import _real_gemini

    shim = _real_gemini()
    out = shim.classify("Sinto cansaço constante depois dos cinquenta.")

    assert out == "dor"
    assert fake_client.models.generate_content.call_count == 1
    first_call = fake_client.models.generate_content.call_args_list[0]
    assert first_call.kwargs.get("model") == "gemini-2.5-flash"


# ---------------------------------------------------------------------------
# Test E — fallback chain on 503 (audit visible on stderr)
# ---------------------------------------------------------------------------


def test_e_fallback_on_503_logs_audit_and_succeeds_on_second_model(
    monkeypatch, capsys
):
    monkeypatch.setenv("GEMINI_KEY", "fake-key-for-test")

    fake_client = MagicMock()
    # First call (gemini-2.5-flash) raises 503 UNAVAILABLE; second wins.
    fake_client.models.generate_content.side_effect = [
        Exception("503 UNAVAILABLE: model overloaded"),
        _make_generate_response("desejo"),
    ]
    _install_fake_genai(monkeypatch, client=fake_client)

    from classify_quotes import _real_gemini

    shim = _real_gemini()
    out = shim.classify("Quero recuperar minha disposição.")

    assert out == "desejo"
    assert fake_client.models.generate_content.call_count == 2

    # Audit trail visible on stderr — operator's `2>&1 | tee log` captures it.
    err = capsys.readouterr().err
    assert "gemini_classify_model_fallback" in err
    assert "gemini-2.5-flash" in err  # the model that failed
    # The error type should appear (Exception class name).
    assert "Exception" in err or "503" in err


# ---------------------------------------------------------------------------
# Test F — fallback exhausted re-raises last error
# ---------------------------------------------------------------------------


def test_f_fallback_exhausted_reraises_last_exception(monkeypatch):
    monkeypatch.setenv("GEMINI_KEY", "fake-key-for-test")

    fake_client = MagicMock()
    last_err = RuntimeError("404 NOT_FOUND: gemini-2.5-flash-lite is the last")
    fake_client.models.generate_content.side_effect = [
        Exception("503 UNAVAILABLE: first"),
        Exception("503 UNAVAILABLE: second"),
        last_err,
    ]
    _install_fake_genai(monkeypatch, client=fake_client)

    from classify_quotes import _real_gemini

    shim = _real_gemini()

    with pytest.raises(RuntimeError) as excinfo:
        shim.classify("texto qualquer")

    assert excinfo.value is last_err
    assert fake_client.models.generate_content.call_count == 3


# ---------------------------------------------------------------------------
# Test G — uncategorized fallback (WR-03 contract)
# ---------------------------------------------------------------------------


def test_g_stray_token_returns_uncategorized(monkeypatch):
    """WR-03: stray model output → uncategorized, NOT silently coerced to 'dor'."""
    monkeypatch.setenv("GEMINI_KEY", "fake-key-for-test")

    fake_client = MagicMock()
    fake_client.models.generate_content.return_value = _make_generate_response(
        "talvez-dor"
    )
    _install_fake_genai(monkeypatch, client=fake_client)

    from classify_quotes import _real_gemini, UNCATEGORIZED_BUCKET, VALID_BUCKETS

    shim = _real_gemini()
    out = shim.classify("ambíguo")

    assert out == UNCATEGORIZED_BUCKET
    assert out not in VALID_BUCKETS


# ---------------------------------------------------------------------------
# Test H — fallback chain constant lock (BUG-11)
# ---------------------------------------------------------------------------


def test_h_fallback_chain_constant_locked():
    """Constants pinned at module top so audit greps catch model drift."""
    from classify_quotes import (
        CLASSIFY_FALLBACK_CHAIN,
        EMBEDDING_MODEL,
    )

    assert EMBEDDING_MODEL == "gemini-embedding-001"
    assert CLASSIFY_FALLBACK_CHAIN == (
        "gemini-2.5-flash",
        "gemini-flash-latest",
        "gemini-2.5-flash-lite",
    )
