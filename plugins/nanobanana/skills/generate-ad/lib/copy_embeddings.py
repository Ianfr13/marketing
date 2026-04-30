"""Copy embeddings — Gemini embedding-004 cosine + batching (D6-10..D6-12, D6-31).

Reused for:
  - intra-célula anti-redundância (cosine ≤ 0.85 inside the agent batch)
  - cross-batch anti-redundância (cosine ≤ 0.85 vs copy_bank_global.yaml)
  - score_aderencia.valor (cosine vs centroide of persona quotes — D6-11)

Caveat #5 (06-PATTERNS.md): threshold is 0.85 — strictly tighter than the
Phase 5 dedup threshold. The DEDUP_THRESHOLD constant from
classify_quotes.py is intentionally NOT imported.

Caveat #7 (06-PATTERNS.md): the external validator NEVER calls Gemini — it
reads embeddings already stored in cell_*.yaml by the agent. The production
code path is: agent computes & stores; validator reads & re-checks.
"""
from __future__ import annotations

import math
from decimal import Decimal
from typing import Any, Sequence


# ---------------------------------------------------------------------------
# Module constants — D6-10/D6-11/D6-12
# ---------------------------------------------------------------------------

EMBED_BATCH: int = 50
"""D6-12 — copy embeddings use 50 texts per cost-charge boundary (more
conservative than Phase 5's 100; copy is generated on-demand by cell, not
in mass)."""

THRESHOLD_INTRA: float = 0.85
"""Anti-redundância intra-célula. Caveat #5: NOT the Phase 5 dedup value."""

THRESHOLD_GLOBAL: float = 0.85
"""Anti-redundância cross-batch (vs copy_bank_global.yaml). Same as INTRA per
spec §3.10 / §6.5."""

EMBED_BATCH_COST: Decimal = Decimal("0.0050")
"""Approximate USD cost per Gemini embed_content batch (matches Phase 5
classify_quotes accounting; D6-31 hard-cap at $30 for the whole copy phase
gives a 400× margin)."""

MODEL_ID: str = "gemini-embedding-004"
"""D6-10/D6-11 — corrects spec §5 stale reference to
'paraphrase-multilingual-MiniLM-L12-v2'. Metadata tag the agent writes into
``score_aderencia.modelo`` (schema const at agent-tools.json#/copy_writer.
score_aderencia.modelo and copy_candidate.schema.json). NOT a valid
google-generativeai SDK identifier — see ``SDK_MODEL_ID`` below."""

SDK_MODEL_ID: str = "models/embedding-004"
"""BL-N11 — actual identifier passed to ``genai.embed_content``. The Google
generative-AI SDK requires the ``models/`` prefix (e.g. ``models/embedding-004``,
``models/gemini-embedding-001``); calls with the bare nickname raise 404 from
the API. Phase 5 ``classify_quotes.embed_batch`` uses the same string
(``models/embedding-004``) on its own SDK call — keeping that idiom here
ensures both phases address the same physical model."""


# ---------------------------------------------------------------------------
# Pure helpers (stdlib math only — no numpy, no sklearn)
# ---------------------------------------------------------------------------


def cosine(a: Sequence[float], b: Sequence[float]) -> float:
    """Cosine similarity. Returns 0.0 when either vector has zero norm.

    Stdlib-math implementation matching ``classify_quotes.cosine`` (Phase 5
    idiom). For 130 cells × ~5 candidates the loop is more than sufficient.
    """
    dot = 0.0
    na = 0.0
    nb = 0.0
    for x, y in zip(a, b):
        dot += x * y
        na += x * x
        nb += y * y
    if na == 0.0 or nb == 0.0:
        return 0.0
    return dot / (math.sqrt(na) * math.sqrt(nb))


def score_aderencia(
    headline_embedding: Sequence[float],
    centroide: Sequence[float],
) -> float:
    """Cosine clamped to [0, 1] — negative similarity floors at 0.

    D6-11 — score_aderencia.valor é cosine entre embedding(headline +
    sub_headline) e centroide das embeddings de quotes_relacionadas da
    persona-alvo. Negativo significa "fala oposto da persona"; nesse caso o
    candidato é descartado upstream — score 0 deixa explícito.
    """
    return max(0.0, cosine(headline_embedding, centroide))


def cosine_similar_pairs(
    embeddings: Sequence[Sequence[float]],
    *,
    threshold: float = THRESHOLD_INTRA,
) -> list[tuple[int, int, float]]:
    """All ``(i, j, sim)`` pairs with ``sim >= threshold`` and ``i < j``.

    Sorted ascending by ``(i, j)`` for deterministic output. Used for
    intra-célula anti-redundância: pass embeddings of the candidates inside
    a single agent batch; any returned pair is a duplicate to drop or merge.
    """
    pairs: list[tuple[int, int, float]] = []
    n = len(embeddings)
    for i in range(n):
        for j in range(i + 1, n):
            sim = cosine(embeddings[i], embeddings[j])
            if sim >= threshold:
                pairs.append((i, j, sim))
    pairs.sort(key=lambda t: (t[0], t[1]))
    return pairs


# ---------------------------------------------------------------------------
# Batched Gemini embedding (mock-friendly, like classify_quotes.embed_batch)
# ---------------------------------------------------------------------------


def embed_batch(
    texts: Sequence[str],
    *,
    gemini_client: Any,
    guard: Any,
    trace_id: str,
) -> list[list[float]]:
    """Embed ``texts`` via Gemini in batches of ``EMBED_BATCH``.

    Returns a list of vectors with the same length and order as ``texts``.

    Cost accounting (D6-12): the guard is charged ONCE per batch with
    ``provider='gemini'``, ``amount_usd=EMBED_BATCH_COST``,
    ``phase='phase_3a_copy'`` (a ``PIPELINE_PHASE_KEYS`` value, NOT a logger
    topic — see ``lib/conventions.assert_valid_pipeline_phase``).

    The Gemini ``embed_content(*, model, content)`` surface used here matches
    Phase 5 ``MockGeminiClient`` and ``classify_quotes.embed_batch``: a
    single call per text, with the *batch* as a budget-charge boundary
    (not a multi-input API call).

    BL-N11: the ``model`` kwarg passes ``SDK_MODEL_ID`` (``models/embedding-004``),
    NOT ``MODEL_ID`` (``gemini-embedding-004``). The latter is the schema-const
    metadata tag the agent declares on ``score_aderencia.modelo``; the SDK
    rejects it as 404. See ``SDK_MODEL_ID`` docstring for the contract.
    """
    out: list[list[float]] = []
    for start in range(0, len(texts), EMBED_BATCH):
        batch = list(texts[start : start + EMBED_BATCH])
        for t in batch:
            resp = gemini_client.embed_content(model=SDK_MODEL_ID, content=t)
            out.append(list(resp["embedding"]))
        guard.charge(
            provider="gemini",
            amount_usd=EMBED_BATCH_COST,
            phase="phase_3a_copy",
            trace_id=trace_id,
        )
    return out
