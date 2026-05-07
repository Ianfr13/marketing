"""Shared fixtures for research tests (Phase 5).

Drop-in mocks for the apify-client and google-generativeai SDKs (D5-04, D5-06).
No network access. Fixture-driven, deterministic.

The mock surface mirrors what production code in research_voice.py and
classify_quotes.py will actually call:

    apify_client.ApifyClient(token=...).actor("trudax/reddit-scraper").call(run_input)
    apify_client.ApifyClient(...).dataset(ds_id).list_items().items
    google.generativeai.embed_content(model=..., content=...)
    google.generativeai.GenerativeModel(...).generate_content(...).text

Real Apify/Gemini calls happen only in Phase 9 (E2E real). Within Phases 5-8
every test injects these mocks via the `mock_apify_client` and
`mock_gemini_client` fixtures.
"""
from __future__ import annotations

import hashlib
import json
import sys
from decimal import Decimal
from pathlib import Path
from typing import Any

import pytest

# Make `lib` importable as `lib.<module>` from research tests.
SKILL_ROOT = Path(__file__).resolve().parents[2] / "skills" / "generate-ad"
if str(SKILL_ROOT) not in sys.path:
    sys.path.insert(0, str(SKILL_ROOT))

FIXTURE_ROOT = Path(__file__).parent / "fixtures"


# ---------------------------------------------------------------------------
# Mock Apify client
# ---------------------------------------------------------------------------

# Actor ID → fixture path (relative to fixtures/apify_responses/).
# Both reddit ids are mapped: legacy "trudax/reddit-scraper" stays for
# fixtures/voz_cliente_*.yaml that still reference it as historical metadata
# while "trudax/reddit-scraper-lite" is the canonical id consumed by ACTORS
# post Phase 8.5-01 (BUG-1 closure).
_APIFY_FIXTURE_MAP: dict[str, str] = {
    "trudax/reddit-scraper":             "reddit/standard_subreddit.json",
    "trudax/reddit-scraper-lite":        "reddit/standard_subreddit.json",
    "viralanalyzer/reclameaqui-scraper": "reclame_aqui/growth_complaints.json",
    "streamers/youtube-scraper":         "youtube/comments_sample.json",
    "epctex/mercadolibre-scraper":       "mercado_livre/extremes_sample.json",
    "apify/instagram-scraper":           "instagram/comments_sample.json",
}

# Approximate per-call cost in USD. Production code derives this from
# run["usage"]["ACTOR_COMPUTE_UNITS"] × actor_unit_price; the mock surfaces
# both pre-computed cost_usd and matching ACTOR_COMPUTE_UNITS so tests can
# exercise either path. Values approximate lib.research_sources defaults.
_APIFY_COST_MAP: dict[str, Decimal] = {
    "trudax/reddit-scraper":             Decimal("0.30"),
    "trudax/reddit-scraper-lite":        Decimal("0.30"),
    "viralanalyzer/reclameaqui-scraper": Decimal("2.50"),
    "streamers/youtube-scraper":         Decimal("0.20"),
    "epctex/mercadolibre-scraper":       Decimal("0.15"),
    "apify/instagram-scraper":           Decimal("0.40"),
}


class _MockListItemsResponse:
    """Mirrors the apify-client return type: an object with `.items` attr."""

    def __init__(self, items: list[dict]) -> None:
        self.items = items


class _MockDataset:
    def __init__(self, items: list[dict]) -> None:
        self._items = items

    def list_items(self) -> _MockListItemsResponse:
        return _MockListItemsResponse(self._items)


class _MockActor:
    def __init__(self, parent: "MockApifyClient", actor_id: str) -> None:
        self._parent = parent
        self._actor_id = actor_id

    def call(self, run_input: dict[str, Any] | None = None) -> dict[str, Any]:
        if self._actor_id not in _APIFY_FIXTURE_MAP:
            raise ValueError(
                f"MockApifyClient: no fixture for actor {self._actor_id!r}. "
                f"Add a JSON file to tests/research/fixtures/apify_responses/ "
                f"and register it in _APIFY_FIXTURE_MAP."
            )
        fixture_path = FIXTURE_ROOT / "apify_responses" / _APIFY_FIXTURE_MAP[self._actor_id]
        data = json.loads(fixture_path.read_text(encoding="utf-8"))
        run_idx = len(self._parent._datasets)
        run_id = f"mock-run-{self._actor_id.replace('/', '-')}-{run_idx}"
        self._parent._datasets[run_id] = data["items"]
        cost = _APIFY_COST_MAP[self._actor_id]
        self._parent.charged_total_usd += cost
        return {
            "id":               run_id,
            "status":           "SUCCEEDED",
            "defaultDatasetId": run_id,
            # ACTOR_COMPUTE_UNITS proportional to cost; production code uses
            # this × actor_unit_price to recompute cost_usd.
            "usage":            {"ACTOR_COMPUTE_UNITS": float(cost) * 10},
            "cost_usd":         cost,
        }


class MockApifyClient:
    """Drop-in mock for `apify_client.ApifyClient` (D5-04 surface)."""

    def __init__(self) -> None:
        self._datasets: dict[str, list[dict]] = {}
        self.charged_total_usd: Decimal = Decimal("0.0000")

    def actor(self, actor_id: str) -> _MockActor:
        return _MockActor(self, actor_id)

    def dataset(self, dataset_id: str) -> _MockDataset:
        return _MockDataset(self._datasets.get(dataset_id, []))


@pytest.fixture
def mock_apify_client() -> MockApifyClient:
    return MockApifyClient()


# ---------------------------------------------------------------------------
# Mock Gemini client
# ---------------------------------------------------------------------------

class MockGeminiClient:
    """Drop-in mock for `google.generativeai` (D5-06 surface).

    Exposes:
      - embed_content(*, model, content) → {"embedding": list[float] of length 768}
      - classify(text) → one of dor|desejo|objecao|prova-social|mito

    Both are deterministic per-input. embed_content falls back to a hash-based
    vector for texts not in the fixture (so tests on synthetic edge cases
    don't crash).
    """

    EMBEDDING_DIM = 768

    def __init__(self) -> None:
        embeds_path = FIXTURE_ROOT / "gemini_responses" / "embeddings_batch_a.json"
        cls_path = FIXTURE_ROOT / "gemini_responses" / "classifications_batch_a.json"

        embeds_data = json.loads(embeds_path.read_text(encoding="utf-8"))
        self._emb_lookup: dict[str, list[float]] = {
            e["text"]: list(e["embedding"]) for e in embeds_data["entries"]
        }

        cls_data = json.loads(cls_path.read_text(encoding="utf-8"))
        self._cls_lookup: dict[str, str] = {
            c["text"]: c["sentimento"] for c in cls_data["entries"]
        }

    def embed_content(self, *, model: str, content: str) -> dict:
        if content in self._emb_lookup:
            return {"embedding": list(self._emb_lookup[content])}
        # Fallback: deterministic hash → 768-dim vector in [-1, 1]
        h = hashlib.sha256(content.encode("utf-8")).digest()
        vec = [(b - 128) / 128.0 for b in h]
        # Repeat-extend to 768 (deterministic). 32 bytes × 24 = 768.
        repeats: list[float] = []
        while len(repeats) < self.EMBEDDING_DIM:
            repeats.extend(vec)
        return {"embedding": repeats[: self.EMBEDDING_DIM]}

    def classify(self, text: str) -> str:
        if text in self._cls_lookup:
            return self._cls_lookup[text]
        # Neutral default for unseen text — tests on synthetic data still get
        # a valid bucket so downstream classification logic doesn't crash.
        return "dor"


@pytest.fixture
def mock_gemini_client() -> MockGeminiClient:
    return MockGeminiClient()


# ---------------------------------------------------------------------------
# Helper fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def sample_briefing() -> dict:
    """Phase-1 input matching ORCHESTRATION.md §2 schema."""
    return {
        "nicho": "creatina suplementacao 50+",
        "produto": {
            "nome": "Creatina DouraVita 300g",
            "categoria": "suplemento",
            "marca": "Douravita",
        },
        "publico_alvo": "homens 50+ ativos",
        "concorrentes_conhecidos": {
            "diretos": ["Growth", "Max Titanium"],
            "importados": [],
        },
        "idiomas": ["pt-BR"],
        "profundidade": "standard",
        "campanha_slug": "creatina-test",
    }


@pytest.fixture
def mock_workspace(tmp_path):
    from lib.workspace import bootstrap
    ws = bootstrap(tmp_path, "creatina-test", day="2026-04-29")
    return ws
