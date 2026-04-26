"""Shared fixtures for Foundation tests."""
from __future__ import annotations

import os
import sys
from pathlib import Path

import pytest

# Make `lib` importable as `lib.<module>` from tests.
SKILL_ROOT = Path(__file__).resolve().parent.parent / "skills" / "generate-ad"
sys.path.insert(0, str(SKILL_ROOT))


@pytest.fixture
def workspace(tmp_path: Path) -> Path:
    """Empty workspace dir on a real filesystem (tmp_path = pytest's tmp)."""
    ws = tmp_path / "2026-04-25" / "creatina-douravita"
    ws.mkdir(parents=True)
    return ws


@pytest.fixture
def now_iso() -> str:
    return "2026-04-25T14:00:00.000Z"
