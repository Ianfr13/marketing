"""Real-API smoke test — gemini-embedding-001 contract.

Phase 8.4 SC#6. Skipped when GEMINI_API_KEY is unset (CI default).
When set, performs ONE live call and asserts the model exists and returns
a 3072-dim vector. Guards against silent model deprecation.
"""
from __future__ import annotations

import os
from pathlib import Path

import pytest

pytestmark = pytest.mark.smoke


def test_smoke_test_targets_gemini_embedding_001() -> None:
    """Static guard: this file references the migrated model name, not the deprecated one.

    The deprecated literal is reconstructed at runtime so this assertion does not
    self-trip via `__file__` containing its own check string.
    """
    src = Path(__file__).read_text(encoding="utf-8")
    deprecated = "gemini-embedding-" + "004"  # split avoids self-reference in source
    assert "gemini-embedding-001" in src, "smoke test must reference current model"
    assert deprecated not in src, "smoke test must not reference deprecated model"


@pytest.mark.skipif(
    not os.getenv("GEMINI_API_KEY"),
    reason="GEMINI_API_KEY not set — skipping live API smoke test",
)
def test_gemini_embedding_001_returns_3072_dim_vector() -> None:
    """Live call: confirm gemini-embedding-001 is current production and returns 3072 dims."""
    from google import genai  # type: ignore[import-not-found]

    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents="ping",
    )

    assert response.embeddings, "embed_content returned empty embeddings list"
    assert len(response.embeddings) == 1, f"expected 1 embedding, got {len(response.embeddings)}"
    values = response.embeddings[0].values
    assert len(values) == 3072, f"expected 3072-dim vector, got {len(values)}"
