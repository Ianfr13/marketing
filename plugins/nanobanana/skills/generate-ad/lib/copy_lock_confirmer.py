"""Phase 9.6-03 — Two-step PT-BR text rendering pre-pass.

Helps Nano Banana Pro render diacritics correctly by first asking a
text-only Gemini chat (gemini-2.5-flash-lite) to confirm the spelling of
each PT-BR copy string. The confirmed strings are then injected verbatim
in double quotes into the narrative paragraph emitted by Phase 9.6-01,
giving NB2 an explicit anchor before image generation.

Source: ``/tmp/designer-research-2026-05-08.md`` (help.apiyi.com
two-step text-rendering technique citing Google official).

Public API (kept tiny — caller-injected factory makes testing trivial):

    confirm_pt_br_strings(strings, *, workspace, gemini_factory=None)
        -> list[str]

Behaviour:

- Empty input → empty output, factory never invoked.
- Cache file at ``<workspace>/.cache/copy_lock_confirmation.json`` keyed
  by SHA-256 of normalized input list. Cache hit → factory never invoked.
- Factory injection (testing) takes precedence. When None and
  ``GEMINI_API_KEY`` / ``GEMINI_KEY`` is set, a real Gemini Flash Lite
  factory is constructed lazily. Both unset → pass-through (return input
  verbatim) so the pipeline never blocks on missing credentials.
- Malformed factory output (non-JSON, missing ``confirmed`` key, length
  mismatch, etc.) → fallback to input verbatim. Never raise.
- Cache file written atomically via :func:`lib.atomic.atomic_write_text`.

Cost: ~$0.001 per cell on cache miss (Gemini Flash Lite text-only call).
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
from typing import Any, Callable, Protocol

from .atomic import atomic_write_text


class _GeminiFactory(Protocol):
    """Minimal surface the confirm pre-pass needs from a Gemini chat shim.

    A factory is anything callable as ``factory.confirm(prompt) -> str``.
    The real implementation wraps ``google.genai`` Flash Lite; tests inject
    a recording mock that returns a canned JSON string.
    """

    def confirm(self, prompt: str) -> str: ...


# ---------------------------------------------------------------------------
# Cache key — deterministic, normalized
# ---------------------------------------------------------------------------
def _cache_key(strings: list[str]) -> str:
    payload = json.dumps(list(strings), ensure_ascii=False, sort_keys=False)
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def _cache_path(workspace: Path) -> Path:
    return workspace / ".cache" / "copy_lock_confirmation.json"


def _load_cache(workspace: Path) -> dict[str, list[str]]:
    p = _cache_path(workspace)
    if not p.exists():
        return {}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            # Defensive shape check — only keep list[str] values.
            return {
                k: list(v) for k, v in data.items()
                if isinstance(v, list) and all(isinstance(x, str) for x in v)
            }
    except (OSError, json.JSONDecodeError):
        return {}
    return {}


def _save_cache(workspace: Path, cache: dict[str, list[str]]) -> None:
    p = _cache_path(workspace)
    p.parent.mkdir(parents=True, exist_ok=True)
    atomic_write_text(p, json.dumps(cache, ensure_ascii=False, indent=2) + "\n")


# ---------------------------------------------------------------------------
# Prompt builder for the chat call
# ---------------------------------------------------------------------------
def _build_chat_prompt(strings: list[str]) -> str:
    """Compose the Gemini Flash Lite prompt.

    Mentions Portuguese (Brazil) AND diacritics explicitly so the model
    preserves Ô / é / í / ç / ã etc. Returns JSON shape:
    ``{"confirmed": [...]}`` — same length, same order.
    """
    indexed = "\n".join(
        f"  {i+1}. {s}" for i, s in enumerate(strings)
    )
    return (
        "You are a Portuguese (Brazil) copy proofreader. Confirm the EXACT "
        "spelling of the following Portuguese (Brazil) text strings, "
        "including diacritics (Ô, é, í, ç, ã, etc.). Do NOT translate, "
        "rephrase, or change capitalization. If a string is already "
        "correct, return it verbatim. Return ONLY a JSON object of the "
        'shape {"confirmed": [...]} with the same length and order as '
        "the input list.\n\n"
        f"INPUT STRINGS:\n{indexed}\n\n"
        'OUTPUT JSON: {"confirmed": [...]}'
    )


# ---------------------------------------------------------------------------
# Default factory (only constructed when caller doesn't inject)
# ---------------------------------------------------------------------------
def _default_factory_or_none() -> _GeminiFactory | None:
    """Lazy real Gemini factory. Returns None when no key OR SDK absent.

    Mirrors classify_quotes._real_gemini defensive style — we never crash
    the pipeline on missing keys; we just pass through.
    """
    api_key = os.environ.get("GEMINI_API_KEY") or os.environ.get("GEMINI_KEY")
    if not api_key:
        return None
    try:
        from google import genai  # type: ignore[import-not-found]
    except ImportError:
        return None
    client = genai.Client(api_key=api_key)

    class _RealGemini:
        def confirm(self, prompt: str) -> str:
            try:
                resp = client.models.generate_content(
                    model="gemini-2.5-flash-lite",
                    contents=prompt,
                )
                return (resp.text or "").strip()
            except Exception:  # noqa: BLE001 — defensive net for 503/404/etc.
                return ""

    return _RealGemini()


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------
def confirm_pt_br_strings(
    strings: list[str],
    *,
    workspace: Path,
    gemini_factory: _GeminiFactory | None = None,
) -> list[str]:
    """Confirm PT-BR string spellings; cache by hash of input list.

    Returns a list parallel to ``strings`` (same length, same order). Falls
    back to verbatim input on any failure mode (no key, no SDK, malformed
    response). Pipeline never raises.
    """
    if not strings:
        return []

    cache = _load_cache(workspace)
    key = _cache_key(strings)
    cached = cache.get(key)
    if isinstance(cached, list) and len(cached) == len(strings):
        return list(cached)

    factory = gemini_factory or _default_factory_or_none()
    if factory is None:
        # Pass-through — neither test factory nor real Gemini available.
        return list(strings)

    prompt = _build_chat_prompt(strings)
    try:
        raw = factory.confirm(prompt)
    except Exception:  # noqa: BLE001 — never raise, always degrade
        return list(strings)

    confirmed: list[str] | None = _parse_factory_response(raw, len(strings))
    if confirmed is None:
        # Malformed → fallback to input verbatim (no cache write so a
        # later good response gets a fresh chance).
        return list(strings)

    # Cache hit policy — write through.
    cache[key] = confirmed
    try:
        _save_cache(workspace, cache)
    except OSError:
        # Disk-full / permission errors must not break the prompt build.
        pass
    return confirmed


def _parse_factory_response(raw: str, expected_len: int) -> list[str] | None:
    """Strict JSON shape check: {"confirmed": [str, ...]} of expected_len."""
    if not raw or not isinstance(raw, str):
        return None
    raw = raw.strip()
    # Tolerant of code-fence wrapping (some Gemini outputs wrap JSON in ```).
    if raw.startswith("```"):
        # Strip leading fence + optional language tag, and trailing fence.
        lines = raw.splitlines()
        # Drop first line (```... )
        lines = lines[1:]
        # Drop trailing ``` if present.
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]
        raw = "\n".join(lines).strip()
    try:
        data: Any = json.loads(raw)
    except json.JSONDecodeError:
        return None
    if not isinstance(data, dict):
        return None
    arr = data.get("confirmed")
    if not isinstance(arr, list) or len(arr) != expected_len:
        return None
    if not all(isinstance(s, str) for s in arr):
        return None
    return list(arr)
