"""Phase 9.6-03: copy_lock_confirmer two-step PT-BR text rendering pre-pass.

Locks the contract on `lib.copy_lock_confirmer`:

- `confirm_pt_br_strings(strings, *, workspace, gemini_factory=None)` returns
  a list of strings parallel to the input.
- When no factory + no GEMINI key → pass-through (return input verbatim).
- Diacritic preservation: Ô / é / í / ç / ã / etc. survive round-trip when
  factory mock returns the same characters.
- Cache file at `<workspace>/.cache/copy_lock_confirmation.json`, keyed by
  SHA-256 of the normalized input list. Cache hit → no factory call.
- Malformed factory response → fallback to input verbatim, no raise.
- Empty input → empty output, no factory call.
- Cache file uses atomic write (no partial JSON if interrupted).
- Captured prompt to factory mentions "Portuguese (Brazil)" + "diacritics".

Source: /tmp/designer-research-2026-05-08.md (help.apiyi.com two-step
text-rendering technique citing Google official).
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest


# Import surface tolerant of RED window.
def _confirm(*args, **kwargs):
    from lib.copy_lock_confirmer import confirm_pt_br_strings
    return confirm_pt_br_strings(*args, **kwargs)


class _MockFactory:
    """Mimics the genai chat shim. Records prompt, returns canned JSON."""

    def __init__(self, *, response: str = '{"confirmed": []}',
                 raise_exc: Exception | None = None):
        self.captured_prompt: str | None = None
        self.calls = 0
        self.response = response
        self.raise_exc = raise_exc

    def confirm(self, prompt: str) -> str:
        self.captured_prompt = prompt
        self.calls += 1
        if self.raise_exc:
            raise self.raise_exc
        return self.response


# ---------------------------------------------------------------------------
# Core behaviour
# ---------------------------------------------------------------------------
def test_pass_through_when_no_api_key(tmp_path: Path, monkeypatch):
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    monkeypatch.delenv("GEMINI_KEY", raising=False)
    out = _confirm(["ÔMEGA-3", "Quero o meu"], workspace=tmp_path)
    assert out == ["ÔMEGA-3", "Quero o meu"]


def test_diacritics_preserved_in_round_trip(tmp_path: Path):
    inp = ["ÔMEGA-3 PURO", "creatina é fácil", "ação de saúde", "máximo até o fim"]
    factory = _MockFactory(
        response=json.dumps({"confirmed": inp}, ensure_ascii=False)
    )
    out = _confirm(inp, workspace=tmp_path, gemini_factory=factory)
    assert out == inp
    # Each diacritic listed below appears in at least one of the input
    # strings — round-trip must surface them all unmodified.
    full = "".join(out)
    for ch in "Ôéáçãú":
        assert ch in full, f"diacritic {ch!r} dropped from round-trip"


def test_cache_hit_skips_factory_call(tmp_path: Path):
    factory = _MockFactory(
        response=json.dumps({"confirmed": ["X", "Y"]}, ensure_ascii=False)
    )
    _confirm(["X", "Y"], workspace=tmp_path, gemini_factory=factory)
    assert factory.calls == 1
    # Second invocation with same input — cache hit, factory NOT called again
    out2 = _confirm(["X", "Y"], workspace=tmp_path, gemini_factory=factory)
    assert factory.calls == 1, "cache hit must skip factory call"
    assert out2 == ["X", "Y"]


def test_cache_miss_writes_new_entry(tmp_path: Path):
    f1 = _MockFactory(
        response=json.dumps({"confirmed": ["X"]}, ensure_ascii=False)
    )
    f2 = _MockFactory(
        response=json.dumps({"confirmed": ["Y"]}, ensure_ascii=False)
    )
    _confirm(["X"], workspace=tmp_path, gemini_factory=f1)
    _confirm(["Y"], workspace=tmp_path, gemini_factory=f2)
    cache = json.loads(
        (tmp_path / ".cache" / "copy_lock_confirmation.json").read_text()
    )
    assert len(cache) == 2, "cache must hold two distinct entries"


def test_factory_returning_invalid_json_falls_back_to_input(tmp_path: Path):
    factory = _MockFactory(response="not-json-at-all 🚫")
    out = _confirm(["ÔMEGA-3"], workspace=tmp_path, gemini_factory=factory)
    assert out == ["ÔMEGA-3"], "fallback to input on invalid JSON"


def test_factory_called_with_pt_br_prompt(tmp_path: Path):
    factory = _MockFactory(
        response=json.dumps({"confirmed": ["X"]}, ensure_ascii=False)
    )
    _confirm(["X"], workspace=tmp_path, gemini_factory=factory)
    prompt = (factory.captured_prompt or "").lower()
    assert "portuguese" in prompt and "brazil" in prompt
    assert "diacritic" in prompt


def test_empty_input_returns_empty(tmp_path: Path):
    factory = _MockFactory()
    out = _confirm([], workspace=tmp_path, gemini_factory=factory)
    assert out == []
    assert factory.calls == 0, "empty input must skip factory call"


def test_cache_file_atomic_write(tmp_path: Path):
    """Atomic write ⇒ no `.tmp` artifact left on disk after a successful
    write and the JSON is fully parseable."""
    factory = _MockFactory(
        response=json.dumps({"confirmed": ["A"]}, ensure_ascii=False)
    )
    _confirm(["A"], workspace=tmp_path, gemini_factory=factory)
    cache_path = tmp_path / ".cache" / "copy_lock_confirmation.json"
    assert cache_path.exists()
    # No .tmp leftovers (atomic_write_text uses .tmp + rename).
    leftovers = list((tmp_path / ".cache").glob("*.tmp*"))
    assert leftovers == [], f"atomic write left tempfile(s): {leftovers}"
    # File is valid JSON (not partial).
    data = json.loads(cache_path.read_text())
    assert isinstance(data, dict)
