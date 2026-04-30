"""Tests for lib.copy_embeddings — Gemini embedding-004 cosine + batching.

Cobre:
- cosine math (orthogonal/identical/zero-norm/negative)
- cosine_similar_pairs threshold detection + i<j ordering + sort estável
- score_aderencia clamp em [0, 1] (D6-11)
- module constants (EMBED_BATCH=50, THRESHOLD_INTRA=THRESHOLD_GLOBAL=0.85, MODEL_ID)
- regression guard contra Caveat #5 (NÃO acidentalmente importar 0.92 de Phase 5)
- embed_batch: charge per batch (D6-12) com phase='phase_3a_copy'
- embed_batch: 1-1 mapping input texts → output embeddings
"""
from __future__ import annotations

import math
from decimal import Decimal


# ---------------------------------------------------------------------------
# cosine — math primitives
# ---------------------------------------------------------------------------


def test_cosine_orthogonal() -> None:
    from lib.copy_embeddings import cosine

    assert cosine([1.0, 0.0], [0.0, 1.0]) == 0.0


def test_cosine_identical() -> None:
    from lib.copy_embeddings import cosine

    sim = cosine([1.0, 2.0, 3.0], [1.0, 2.0, 3.0])
    assert math.isclose(sim, 1.0, abs_tol=1e-9)


def test_cosine_zero_vec() -> None:
    from lib.copy_embeddings import cosine

    # Zero-norm input → 0.0 (avoid div-by-zero, no NaN leakage)
    assert cosine([0.0, 0.0, 0.0], [1.0, 2.0, 3.0]) == 0.0
    assert cosine([1.0, 2.0, 3.0], [0.0, 0.0, 0.0]) == 0.0


def test_cosine_negative() -> None:
    from lib.copy_embeddings import cosine

    sim = cosine([1.0, 0.0], [-1.0, 0.0])
    assert math.isclose(sim, -1.0, abs_tol=1e-9)


# ---------------------------------------------------------------------------
# cosine_similar_pairs — threshold detection + ordering
# ---------------------------------------------------------------------------


def test_cosine_similar_pairs_above_threshold() -> None:
    from lib.copy_embeddings import cosine_similar_pairs

    # Three vectors: 0 and 1 are highly similar; 2 is orthogonal.
    embeddings = [
        [1.0, 0.0, 0.0],
        [0.99, 0.05, 0.0],   # cosine vs [0]: ~0.9988 → > 0.85
        [0.0, 0.0, 1.0],     # orthogonal to both
    ]
    pairs = cosine_similar_pairs(embeddings, threshold=0.85)

    # Only (0, 1) should be flagged
    assert len(pairs) == 1
    i, j, sim = pairs[0]
    assert i == 0 and j == 1
    assert i < j
    assert sim >= 0.85


def test_cosine_similar_pairs_threshold_param() -> None:
    from lib.copy_embeddings import cosine_similar_pairs

    embeddings = [
        [1.0, 0.0],
        [0.95, 0.05],   # cosine ~0.998 — passes 0.85 but also 0.95
        [0.5, 0.5],     # cosine vs [0] ~0.707 — fails both
    ]
    pairs_default = cosine_similar_pairs(embeddings, threshold=0.85)
    pairs_strict = cosine_similar_pairs(embeddings, threshold=0.999)

    assert len(pairs_default) >= 1
    assert len(pairs_strict) < len(pairs_default)


def test_cosine_similar_pairs_sorted_i_lt_j() -> None:
    from lib.copy_embeddings import cosine_similar_pairs

    # 4 near-identical vectors → 6 pairs total, all should pass 0.85.
    embeddings = [
        [1.0, 0.0],
        [0.99, 0.01],
        [0.98, 0.02],
        [0.97, 0.03],
    ]
    pairs = cosine_similar_pairs(embeddings, threshold=0.85)
    # All C(4,2)=6 pairs detected and i<j and sorted ascending
    assert len(pairs) == 6
    for i, j, _sim in pairs:
        assert i < j
    # Sorted ascending by (i, j)
    keys = [(i, j) for i, j, _ in pairs]
    assert keys == sorted(keys)


# ---------------------------------------------------------------------------
# score_aderencia — D6-11 (cosine clamped to [0, 1])
# ---------------------------------------------------------------------------


def test_score_aderencia_clamped() -> None:
    from lib.copy_embeddings import score_aderencia

    # Anti-correlated vectors → cosine = -1; score must clamp to 0.0
    score = score_aderencia([1.0, 0.0], [-1.0, 0.0])
    assert score == 0.0


def test_score_aderencia_max() -> None:
    from lib.copy_embeddings import score_aderencia

    score = score_aderencia([1.0, 2.0], [1.0, 2.0])
    assert math.isclose(score, 1.0, abs_tol=1e-9)


# ---------------------------------------------------------------------------
# Module constants — D6-10/D6-11/D6-12 + Caveat #5 regression guard
# ---------------------------------------------------------------------------


def test_module_constants() -> None:
    from lib import copy_embeddings as ce

    assert ce.EMBED_BATCH == 50
    assert ce.THRESHOLD_INTRA == 0.85
    assert ce.THRESHOLD_GLOBAL == 0.85
    # MODEL_ID is the schema-const metadata tag the agent declares on
    # score_aderencia.modelo; SDK_MODEL_ID is the actual identifier passed to
    # genai.embed_content (BL-N11 — Google API requires the 'models/' prefix).
    assert ce.MODEL_ID == "gemini-embedding-004"
    assert ce.SDK_MODEL_ID == "models/embedding-004"
    assert ce.SDK_MODEL_ID.startswith("models/"), (
        "SDK_MODEL_ID must use the SDK-required 'models/' prefix; "
        "see lib/copy_embeddings.py docstring."
    )
    assert ce.EMBED_BATCH_COST == Decimal("0.0050")


def test_module_constants_NOT_phase5_threshold() -> None:
    """Regression guard: copy uses 0.85 (intra & global), Phase 5 dedup uses 0.92.

    PATTERNS.md Caveat #5 — não acidentalmente importar/colar DEDUP_THRESHOLD
    de classify_quotes.
    """
    from lib import copy_embeddings as ce

    assert ce.THRESHOLD_INTRA != 0.92
    assert ce.THRESHOLD_GLOBAL != 0.92


# ---------------------------------------------------------------------------
# embed_batch — D6-12 (50 texts/batch, charge per batch)
# ---------------------------------------------------------------------------


def test_embed_batch_charges_per_batch(mock_gemini, mock_guard) -> None:
    """75 texts → 2 batches (50 + 25) → 2 charges."""
    from lib.copy_embeddings import EMBED_BATCH_COST, embed_batch

    texts = [f"headline {i}" for i in range(75)]
    out = embed_batch(
        texts,
        gemini_client=mock_gemini,
        guard=mock_guard,
        trace_id="copy-test-trace",
    )

    # 75 texts → 75 embeddings (1:1 input → output)
    assert len(out) == 75

    # ceil(75 / 50) = 2 batches → 2 charges
    assert len(mock_guard.calls) == 2

    # Every charge has correct shape — provider, amount, phase, trace_id
    for call in mock_guard.calls:
        assert call["provider"] == "gemini"
        assert call["amount_usd"] == EMBED_BATCH_COST
        assert call["phase"] == "phase_3a_copy"
        assert call["trace_id"] == "copy-test-trace"


def test_embed_batch_returns_one_embedding_per_input(mock_gemini, mock_guard) -> None:
    from lib.copy_embeddings import embed_batch

    texts = ["hello", "world", "foo"]
    out = embed_batch(
        texts,
        gemini_client=mock_gemini,
        guard=mock_guard,
        trace_id="copy-test-trace",
    )

    assert len(out) == 3
    for vec in out:
        assert isinstance(vec, list)
        assert all(isinstance(x, float) for x in vec)
        # Mock returns 768-dim embeddings (D5-06 surface)
        assert len(vec) == 768


def test_embed_batch_single_batch_one_charge(mock_gemini, mock_guard) -> None:
    """≤50 texts → exactly 1 charge."""
    from lib.copy_embeddings import embed_batch

    texts = [f"h{i}" for i in range(10)]
    embed_batch(
        texts,
        gemini_client=mock_gemini,
        guard=mock_guard,
        trace_id="t",
    )
    assert len(mock_guard.calls) == 1


def test_embed_batch_empty_input(mock_gemini, mock_guard) -> None:
    """Empty list → no calls, no charges."""
    from lib.copy_embeddings import embed_batch

    out = embed_batch(
        [],
        gemini_client=mock_gemini,
        guard=mock_guard,
        trace_id="t",
    )
    assert out == []
    assert mock_guard.calls == []


def test_embed_batch_passes_sdk_valid_model_arg(mock_guard) -> None:
    """BL-N11 regression guard — embed_batch MUST call gemini_client.embed_content
    with ``model="models/embedding-004"`` (the SDK-required form), NOT the
    bare ``gemini-embedding-004`` schema nickname.

    Every prior mock (`MockGeminiClient`, `_IdenticalEmbeddingsClient`, the
    `mock_gemini` fixture) accepts any model string — the bug hid across two
    iterations because no test enforced the SDK contract. This recording mock
    closes that gap: any future regression to ``model=MODEL_ID`` (or any
    string lacking the ``models/`` prefix) will fail this test.
    """
    from lib.copy_embeddings import SDK_MODEL_ID, embed_batch

    recorded_calls: list[dict] = []

    class _RecordingMock:
        def embed_content(self, *, model: str, content: str) -> dict:
            recorded_calls.append({"model": model, "content": content})
            assert model.startswith("models/"), (
                f"Google generative-AI SDK requires the 'models/' prefix; "
                f"got {model!r}. This is the BL-N11 regression: do not pass "
                f"the schema-const nickname (lib.copy_embeddings.MODEL_ID) "
                f"as the SDK arg — pass SDK_MODEL_ID instead."
            )
            return {"embedding": [0.1] * 768}

    out = embed_batch(
        ["headline 1", "headline 2", "headline 3"],
        gemini_client=_RecordingMock(),
        guard=mock_guard,
        trace_id="bl-n11-trace",
    )

    assert len(out) == 3
    assert len(recorded_calls) == 3
    for call in recorded_calls:
        assert call["model"] == SDK_MODEL_ID
        assert call["model"] == "models/embedding-004"
