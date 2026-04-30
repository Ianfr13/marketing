"""Shared fixtures for tests/copy — reuses MockGeminiClient from tests/research.

D6-26: copy embedding tests reutilize MockGeminiClient já existente em
tests/research/conftest.py para evitar duplicação de fixture-driven mock surface.

Também garante que `lib.*` (skills/generate-ad/lib) seja importável a partir
de tests/copy/ — mesmo idioma usado no conftest research.
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

# Make skills/generate-ad/lib importable as `lib.<module>` from copy tests.
SKILL_ROOT = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
if str(SKILL_ROOT) not in sys.path:
    sys.path.insert(0, str(SKILL_ROOT))

# Re-export MockGeminiClient from tests/research/conftest by adding tests/ to
# sys.path and importing the research conftest as a regular module.
_TESTS_DIR = Path(__file__).resolve().parent.parent
if str(_TESTS_DIR) not in sys.path:
    sys.path.insert(0, str(_TESTS_DIR))

from research.conftest import MockGeminiClient  # noqa: E402  re-export for tests


@pytest.fixture
def mock_gemini() -> MockGeminiClient:
    """MockGeminiClient instance — drop-in for embed_content calls in copy tests."""
    return MockGeminiClient()


@pytest.fixture
def mock_guard():
    """Lightweight stub matching SyncExternalGuard.charge signature.

    Records every charge call; tests assert per-batch invocation count and
    field shape (provider, amount_usd, phase, trace_id).
    """
    class _Guard:
        def __init__(self) -> None:
            self.calls: list[dict] = []

        def charge(self, *, provider, amount_usd, phase, trace_id) -> None:
            self.calls.append(
                {
                    "provider": provider,
                    "amount_usd": amount_usd,
                    "phase": phase,
                    "trace_id": trace_id,
                }
            )

    return _Guard()
